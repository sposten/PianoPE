"""Tiny music notation toolchain for the "Pro Enough" Guide to Beginner Piano.

Reads the pieces in music.py and, for each one:
  1. checks that every bar adds up and every fingering is physically sensible,
  2. writes MEI (code/mei), engraves SVG with Verovio (figures/mus_*.svg),
  3. writes a MIDI file (code/midi) and cross-checks it against Verovio's own MIDI.

Run from the repo root:
  uv run --no-project --with verovio --with mido python code/engrave.py

Note syntax, one string per bar, tokens separated by spaces:
  E4/4@3      E above middle C (C4), quarter note, finger 3 printed
  E4/4_3      the same, but the finger number is checked and not printed
  C3+E3+G3/1@531   a chord, fingers listed from the lowest note up
  r/2         half rest;   /4. = dotted quarter;  no /N = same length as the last token
  (  )        slur start (before) and end (after);  ~ after a note = tie to the next
  '  >  -     staccato, accent, tenuto (after the finger)
"""
import base64, io, re, sys
from fractions import Fraction as F
from pathlib import Path
import mido, verovio
from music import PIECES

ROOT = Path(__file__).resolve().parent.parent
STEP = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
SHARPS, FLATS = "FCGDAEB", "BEADGCF"
TOK = re.compile(r"^(\()?(r|[A-G][#bn]?\d(?:\+[A-G][#bn]?\d)*)(?:/(\d+\.?))?(?:([@_])(\d+))?([-'>]*)(\))?(~)?$")
# widest comfortable reach in semitones between two different fingers of one hand
REACH = {(1,2):8,(1,3):9,(1,4):10,(1,5):12,(2,3):4,(2,4):6,(2,5):8,(3,4):4,(3,5):6,(4,5):4}


def midi(name):
    m = re.match(r"([A-G])([#b]?)(\d)", name)
    return STEP[m[1]] + {"#": 1, "b": -1, "": 0}[m[2]] + 12 * (int(m[3]) + 1)


def parse(bars, pid):
    """-> list of bars; each bar is a list of event dicts with exact start/length in whole notes"""
    out, dur = [], "4"
    for n, bar in enumerate(bars):
        evs, t = [], F(0)
        for tok in bar.split():
            m = TOK.match(tok)
            if not m:
                sys.exit(f"{pid} bar {n+1}: cannot read {tok!r}")
            dur = m[3] or dur
            length = F(1, int(dur.rstrip("."))) * (F(3, 2) if dur.endswith(".") else 1)
            notes = [] if m[2] == "r" else m[2].split("+")
            fingers = [int(c) for c in m[5] or ""]
            if fingers and len(fingers) != len(notes):
                sys.exit(f"{pid} bar {n+1}: {tok!r} has {len(notes)} notes, {len(fingers)} fingers")
            evs.append(dict(t=t, len=length, dur=dur, notes=notes, fing=fingers, show=m[4] == "@",
                            art=m[6], s1=bool(m[1]), s2=bool(m[7]), tie=bool(m[8]), tok=tok))
            t += length
        out.append(evs)
    return out


def check(pid, p, hands):
    errs, warns = [], []
    full = F(*p["meter"])
    pickup = p.get("pickup", F(0))
    nb = {h: len(b) for h, b in hands.items()}
    if len(set(nb.values())) != 1:
        errs.append(f"hands have different bar counts {nb}")
    for h, bars in hands.items():
        for i, evs in enumerate(bars):
            want = full
            if pickup and i == 0: want = pickup
            if pickup and i == len(bars) - 1: want = full - pickup
            if sum(e["len"] for e in evs) != want:
                errs.append(f"{h} bar {i+1}: adds up to {sum(e['len'] for e in evs)}, want {want}")
        flat = [(i, e) for i, evs in enumerate(bars) for e in evs]
        depth = 0
        for k, (i, e) in enumerate(flat):
            depth += e["s1"]; depth -= e["s2"]
            if depth not in (0, 1): errs.append(f"{h} bar {i+1}: slur nesting")
            if e["tie"] and (k + 1 == len(flat) or flat[k+1][1]["notes"] != e["notes"]):
                errs.append(f"{h} bar {i+1}: tie goes nowhere")
            if e["notes"] and not e["fing"]:
                (warns if p.get("nofing") else errs).append(f"{h} bar {i+1}: {e['tok']} has no fingering")
            ps = [midi(x) for x in e["notes"]]
            if ps != sorted(ps): errs.append(f"{h} bar {i+1}: chord not low to high")
            if e["fing"] and not all(1 <= f <= 5 for f in e["fing"]): errs.append(f"{h} bar {i+1}: finger number")
            if len(e["fing"]) > 1:
                fs = e["fing"] if h == "rh" else e["fing"][::-1]
                if fs != sorted(set(fs)): errs.append(f"{h} bar {i+1}: crossed fingers in chord {e['tok']}")
                if ps[-1] - ps[0] > REACH[tuple(sorted((e["fing"][0], e["fing"][-1])))]:
                    errs.append(f"{h} bar {i+1}: chord too wide {e['tok']}")
        if depth: errs.append(f"{h}: slur never closed")
        # melodic fingering: consecutive single notes
        for (i, a), (j, b) in zip(flat, flat[1:]):
            if not (len(a["fing"]) == len(b["fing"]) == 1): continue
            d = midi(b["notes"][0]) - midi(a["notes"][0])
            fa, fb = a["fing"][0], b["fing"][0]
            up = d if h == "rh" else -d          # positive = away from the thumb side
            where = f"{h} bar {i+1}->{j+1}: {a['notes'][0]}({fa}) {b['notes'][0]}({fb})"
            if d == 0: continue
            if fa == fb: warns.append("hop    " + where)
            elif (fb > fa) == (up > 0):
                if abs(d) > REACH[tuple(sorted((fa, fb)))]: warns.append("reach  " + where)
            elif 1 in (fa, fb):
                if abs(d) > 4: warns.append("shift  " + where)
                elif max(fa, fb) == 5: warns.append("5-1!   " + where)
                else: warns.append("cross  " + where)
                if len(a["notes"][0 if fa == 1 else 0]) == 3 and fa == 1 or (fb == 1 and len(b["notes"][0]) == 3):
                    warns.append("THUMB ON BLACK KEY " + where)
            else: warns.append("shift  " + where)
    return errs, warns


def key_alter(p):
    k = p.get("key", 0)
    return {s: "s" for s in SHARPS[:k]} if k >= 0 else {s: "f" for s in FLATS[:-k]}


def beams(evs, p):
    """group eighths (and shorter) that share a beaming window"""
    num, den = p["meter"]
    win = F(1, 2) if (num, den) == (4, 4) else F(num, den)
    groups, cur = [], []
    for k, e in enumerate(evs):
        short = e["notes"] and e["len"] < F(1, 4)
        if short and cur and evs[cur[-1]]["t"] // win == e["t"] // win and cur[-1] == k - 1: cur.append(k)
        else:
            if len(cur) > 1: groups.append(cur)
            cur = [k] if short else []
    if len(cur) > 1: groups.append(cur)
    return {g[0]: g[-1] for g in groups}


def to_mei(pid, p, hands, lo=0, hi=None):
    """whole piece, or bars lo..hi (0-based) for a figure that would not fit one page"""
    alter = key_alter(p)
    num, den = p["meter"]
    staves = list(hands)
    clef = {"rh": ("G", 2), "lh": ("F", 4)}
    sd = "".join(f'<staffDef n="{n}" lines="5" clef.shape="{clef[h][0]}" clef.line="{clef[h][1]}"/>' for n, h in enumerate(staves, 1))
    k = p.get("key", 0)
    ks = "0" if k == 0 else f"{abs(k)}{'s' if k > 0 else 'f'}"
    grp = (f'<staffGrp symbol="brace" bar.thru="true">{sd}</staffGrp>' if len(staves) > 1 else f"<staffGrp>{sd}</staffGrp>")
    body, nid, openslur, slurs = [], 0, {}, {}
    nbars = len(next(iter(hands.values())))
    tstamp = lambda t: float(t * den + 1)
    lasttie = {h: {} for h in staves}
    hi = hi or nbars
    for i in range(lo, hi):
        ctl, st = [], []
        for n, h in enumerate(staves, 1):
            evs, state, x = hands[h][i], {}, []
            bm = beams(evs, p); ends = set(bm.values())
            for kx, e in enumerate(evs):
                if kx in bm: x.append("<beam>")
                d = e["dur"].rstrip("."); dots = ' dots="1"' if e["dur"].endswith(".") else ""
                eid = f"{pid}-{nid}"; nid += 1; e["id"] = eid
                arts = "".join(f'<artic artic="{a}"/>' for a in [{"'": "stacc", ">": "acc", "-": "ten"}[c] for c in e["art"]])
                if not e["notes"]:
                    x.append(f'<rest xml:id="{eid}" dur="{d}"{dots}/>')
                else:
                    ns = []
                    for q, name in enumerate(e["notes"]):
                        m = re.match(r"([A-G])([#b]?)(\d)", name)
                        want = {"#": "s", "b": "f", "": "n"}[m[2]]
                        cur = state.get((m[1], m[3]), alter.get(m[1], "n"))
                        tied = lasttie[h].get(name)
                        if want == cur or tied: acc = f' accid.ges="{want}"' if want != "n" else ""
                        else: acc = f' accid="{want}"'
                        if not tied: state[(m[1], m[3])] = want
                        tie = ' tie="m"' if tied and e["tie"] else ' tie="i"' if e["tie"] else ' tie="t"' if tied else ""
                        nn = f'{eid}n{q}'
                        base = f'<note xml:id="{nn}" pname="{m[1].lower()}" oct="{m[3]}"{acc}{tie}'
                        if len(e["notes"]) == 1: ns.append(f'{base} dur="{d}"{dots}>{arts}</note>')
                        else: ns.append(base + "/>")
                        if e["fing"] and e["show"] and not tied:
                            ctl.append(f'<fing staff="{n}" startid="#{nn}" place="{"above" if h == "rh" else "below"}">{e["fing"][q]}</fing>')
                    lasttie[h] = {nm: True for nm in e["notes"]} if e["tie"] else {}
                    if len(ns) == 1: x.append(ns[0]); anchor = f"{eid}n0"
                    else:
                        x.append(f'<chord xml:id="{eid}" dur="{d}"{dots}>{"".join(ns)}{arts}</chord>'); anchor = eid
                    if e["s1"]: openslur[h] = (anchor, i)
                    if e["s2"]:
                        a, bi = openslur.pop(h)
                        slurs.setdefault(bi, []).append(f'<slur staff="{n}" startid="#{a}" endid="#{anchor}" curvedir="{"above" if h == "rh" and not p.get("slurs_below") else "below"}"/>')
                if kx in ends: x.append("</beam>")
            st.append(f'<staff n="{n}"><layer n="1">{"".join(x)}</layer></staff>')
        total = sum(e["len"] for e in hands[staves[0]][i])
        if p.get("count"):
            unit = F(1, 8) if p["count"] == 8 else F(1, 4)
            t = F(0); off = F(num, den) - total if (p.get("pickup") and i == 0) else F(0)
            while t < total:
                b = (t + off) / F(1, 4)
                lab = str(int(b) + 1) if b.denominator == 1 else "+"
                ctl.append(f'<dir staff="{p.get("countstaff", 1)}" place="below" tstamp="{tstamp(t)}"><rend fontsize="9pt" fontstyle="normal">{lab}</rend></dir>')
                t += unit
        for bar, ts, txt in p.get("chords", []):
            if bar == i + 1: ctl.append(f'<harm staff="1" place="above" tstamp="{ts}">{txt}</harm>')
        for bar, ts, txt in p.get("dyn", []):
            if bar == i + 1: ctl.append(f'<dynam staff="1" place="below" tstamp="{ts}">{txt}</dynam>')
        for bar, ts, ts2, form in p.get("hairpin", []):
            if bar == i + 1: ctl.append(f'<hairpin staff="1" place="below" form="{form}" tstamp="{ts}" tstamp2="{ts2}"/>')
        for bar, ts, txt in p.get("text", []):
            if bar == i + 1: ctl.append(f'<dir staff="1" place="above" tstamp="{ts}">{txt}</dir>')
        for bar, ts, d in p.get("pedal", []):
            if bar == i + 1: ctl.append(f'<pedal staff="{len(staves)}" place="below" dir="{d}" form="line" tstamp="{ts}"/>')
        if i == lo: ctl.append(f'<tempo staff="1" place="above" tstamp="1" midi.bpm="{p["bpm"]}">{p["tempo"]}</tempo>' if p.get("tempo") and lo == 0 else f'<tempo staff="1" tstamp="1" midi.bpm="{p["bpm"]}"/>')
        right = "end" if i == nbars - 1 else ("dbl" if i + 1 in p.get("dbl", []) else "single")
        num_ = i if p.get("pickup") else i + 1
        met = ' metcon="false"' if p.get("pickup") and i in (0, nbars - 1) else ""
        brk = "<sb/>" if i > lo and i + 1 in p.get("breaks", []) else ""
        body.append((brk + f'<measure n="{num_}" right="{right}"{met}>' + "".join(st), ctl, i))
    ms = "".join(b + "".join(c + slurs.get(i, [])) + "</measure>" for b, c, i in body)
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<mei xmlns="http://www.music-encoding.org/ns/mei" meiversion="5.0"><meiHead><fileDesc><titleStmt><title>{p["title"]}</title></titleStmt><pubStmt><availability><useRestrict>CC BY-SA 4.0, ProEnough LLC (proenough.com)</useRestrict></availability></pubStmt></fileDesc></meiHead>
<music><body><mdiv><score><scoreDef keysig="{ks}" meter.count="{num}" meter.unit="{den}">{grp}</scoreDef><section>{ms}</section></score></mdiv></body></music></mei>
'''


def tidy(svg):
    """two small layout fixes: slide finger numbers off note stems, and line up the beat counts"""
    out = []
    for sysm in re.split(r'(?=<g [^>]*class="system")', svg):
        stems = [(int(a), *sorted((int(b), int(c)))) for a, b, c in
                 re.findall(r'class="stem"[^>]*>\s*<path d="M(\d+) (-?\d+) L\d+ (-?\d+)"', sysm)]
        def finger(m):
            x, y = int(m[2]), int(m[3])
            for sx, top, bot in stems:
                if abs(x - sx) < 150 and top < y + 20 and bot > y - 230: x = sx + (150 if x >= sx else -150)
            return f'{m[1]}<text x="{x}" y="{y}"'
        sysm = re.sub(r'(class="fing"[^>]*>\s*)<text x="(\d+)" y="(-?\d+)"', finger, sysm)
        count = re.compile(r'(class="dir"[^>]*>\s*<text x="\d+" y=")(-?\d+)("(?:(?!</text>).)*?font-size="318px">)', re.S)
        ys = [int(m[2]) for m in count.finditer(sysm)]
        if ys: sysm = count.sub(lambda m: f"{m[1]}{max(ys)}{m[3]}", sysm)
        out.append(sysm)
    return "".join(out)


def onsets_from_source(p, hands):
    """(start beat, pitch, length) with ties merged"""
    res = []
    for h, bars in hands.items():
        t0, live = F(0), {}
        for evs in bars:
            for e in evs:
                for nm in e["notes"]:
                    if nm in live: res[live[nm]][2] += e["len"]
                    else: res.append([t0 + e["t"], midi(nm), e["len"], h, e]); live[nm] = len(res) - 1
                live = {nm: live[nm] for nm in e["notes"]} if e["tie"] else {}
            t0 += sum(e["len"] for e in evs)
    return res


def write_midi(path, p, notes):
    mf = mido.MidiFile(ticks_per_beat=480)
    meta = mido.MidiTrack(); mf.tracks.append(meta)
    meta.append(mido.MetaMessage("track_name", name=p["title"]))
    meta.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(p["bpm"])))
    meta.append(mido.MetaMessage("time_signature", numerator=p["meter"][0], denominator=p["meter"][1]))
    lead = p.get("lead", 0)
    for h in ("rh", "lh"):
        ev = []
        for t, pit, ln, hh, e in notes:
            if hh != h: continue
            a = int(t * 1920); L = int(ln * 1920)
            L = L // 2 if "'" in e["art"] else L - 20
            v = (74 if h == "rh" else 60) + (14 if ">" in e["art"] else 0)
            ev += [(a, 1, pit, v), (a + L, 0, pit, 0)]
        if h == "lh":
            for bar, ts, d in p.get("pedal", []):
                bl = F(*p["meter"]); st = (bar - 1) * bl - (bl - p["pickup"] if p.get("pickup") and bar > 1 else 0)
                at = int((st + F(str(ts)) / p["meter"][1] - F(1, p["meter"][1])) * 1920)
                if d in ("up", "bounce"): ev.append((at, 2, 64, 0))
                if d in ("down", "bounce"): ev.append((at + 120, 2, 64, 127))   # foot goes down just after the notes
        if not ev: continue
        tr = mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.MetaMessage("track_name", name={"rh": "Right hand", "lh": "Left hand"}[h]))
        now = 0
        for t, k, a, v in sorted(ev, key=lambda z: (z[0], z[1], z[3])):
            kind = dict(type="control_change", control=a, value=v) if k == 2 else dict(type="note_on" if k else "note_off", note=a, velocity=v)
            kind["channel"] = 0 if h == "rh" else 1
            typ = kind.pop("type"); tr.append(mido.Message(typ, time=t - now, **kind)); now = t
    mf.save(path)


def midi_onsets(data):
    mf = mido.MidiFile(file=io.BytesIO(data)); res = []
    for tr in mf.tracks:
        t = 0
        for m in tr:
            t += m.time
            if m.type == "note_on" and m.velocity: res.append((round(t / mf.ticks_per_beat, 3), m.note))
    return sorted(res)


def main(only=None):
    verovio.enableLog(verovio.LOG_WARNING)
    bad = total_bars = total_notes = 0
    for pid, p in PIECES.items():
        if only and pid not in only: continue
        hands = {h: parse(p[h], pid) for h in ("rh", "lh") if h in p}
        errs, warns = check(pid, p, hands)
        mei = to_mei(pid, p, hands)
        (ROOT / "code/mei" / f"{pid}.mei").write_text(mei)
        cuts = p.get("split") or []
        parts = list(zip([0] + cuts, cuts + [None])) if cuts else []
        w = p.get("width", 1560)
        def engrave(xml, name):
            tk = verovio.toolkit()
            tk.setOptions(dict(pageWidth=w, pageHeight=60000, adjustPageHeight=True, adjustPageWidth=bool(p.get("shrink")),
                breaks="encoded" if p.get("breaks") else "auto", header="none", footer="none", scale=100, svgViewBox=True,
                pageMarginLeft=20, pageMarginRight=20, pageMarginTop=30, pageMarginBottom=30, spacingSystem=p.get("sys", 9),
                spacingStaff=p.get("staffgap", 10), minLastJustification=0.5, dynamDist=1.5, harmDist=1.5, mnumInterval=0, xmlIdSeed=7))
            tk.loadData(xml)
            if tk.getPageCount() != 1: errs.append("more than one page")
            if not name: return tk, ""
            svg = tk.renderToSVG(1)
            vb = re.search(r'viewBox="0 0 (\d+) (\d+)"', svg); W, H = int(vb[1]), int(vb[2])
            px = 690 / 1560                       # one scale for every example, so staves match in the guide
            svg = re.sub(r'<svg [^>]*?>', lambda m: re.sub(r'\s(width|height)="[^"]*"', "", m[0]), svg, count=1)
            svg = svg.replace("<svg ", f'<svg width="{W*px:.0f}" height="{H*px:.0f}" ', 1)
            svg = re.sub(r'<(title|desc)[^>]*>.*?</\1>', '', svg, flags=re.S)
            svg = tidy(svg)
            (ROOT / "figures" / f"mus_{name}.svg").write_text(svg)
            return tk, f"{W*px:.0f}x{H*px:.0f}px"
        if parts:
            size = " ".join(engrave(to_mei(pid, p, hands, lo, hi), f"{pid}_{k}")[1] for k, (lo, hi) in enumerate(parts, 1))
            tk, _ = engrave(mei, None)
        else: tk, size = engrave(mei, pid)
        src = onsets_from_source(p, hands)
        write_midi(ROOT / "code/midi" / f"{pid}.mid", p, src)
        mine = sorted((round(float(t * 4), 3), n) for t, n, *_ in src)
        vrv = midi_onsets(base64.b64decode(tk.renderToMIDI()))
        disk = midi_onsets((ROOT / "code/midi" / f"{pid}.mid").read_bytes())
        if mine != vrv: errs.append(f"engraved MIDI differs from source: {sorted(set(mine) ^ set(vrv))[:6]}")
        if mine != disk: errs.append("saved MIDI differs from source")
        bars = len(next(iter(hands.values()))); total_bars += bars; total_notes += len(src)
        bad += len(errs)
        print(f"{'FAIL' if errs else 'ok  '} {pid:24} {bars:3} bars {len(src):4} notes  {size}")
        for e in errs: print("     ERROR", e)
        if "-v" in sys.argv:
            for x in warns: print("     check", x)
    print(f"{len(PIECES)} pieces, {total_bars} bars, {total_notes} notes, {bad} errors")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main([a for a in sys.argv[1:] if a != "-v"]) else 0)
