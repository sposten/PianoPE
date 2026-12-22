"""Diagrams for the "Pro Enough" Guide to Beginner Piano (hand-written SVG, no dependencies).

Right hand is always a filled blue circle, left hand an outlined orange square, so the two
never depend on color alone. Engraved music is made by code/engrave.py instead.
Run:  python3 figures/make_figures.py
"""
from math import cos, sin, radians
from pathlib import Path
OUT = Path(__file__).resolve().parent
BLUE, ORANGE, INK, GRAY, PALE = "#2563eb", "#ea580c", "#0f172a", "#64748b", "#e2e8f0"
W, B = "CDEFGAB", {"C": "C#", "D": "D#", "F": "F#", "G": "G#", "A": "A#"}

def T(x, y, s, size=13, fill=INK, anchor="middle", weight="normal", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" {extra}>{s}</text>'
def L(x1, y1, x2, y2, c=INK, w=1.5, dash=""):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def R(x, y, w, h, fill="#fff", c=INK, sw=1.2, rx=0):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>'
def save(name, w, h, body):
    (OUT / f"{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Helvetica, Arial, sans-serif"><rect width="{w}" height="{h}" fill="#fff"/>' + "".join(body) + "</svg>\n")
ARROW = f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>'
def curve(d, c=INK, w=1.8, dash="", arrow=True):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else "") + (' marker-end="url(#a)"' if arrow else "") + "/>"

def keyboard(x, y, start, n, kw=34, kh=130, labels=True, lsize=12):
    """n white keys from start ('C4'); returns svg parts and {note: (cx, y for a marker)}"""
    p, black, pos = [], [], {}
    i, o = W.index(start[0]), int(start[1])
    for k in range(n):
        nm, oc, kx = W[(i + k) % 7], o + (i + k) // 7, x + k * kw
        p.append(R(kx, y, kw, kh, sw=1))
        pos[f"{nm}{oc}"] = (kx + kw / 2, y + kh * .72)
        if labels: p.append(T(kx + kw / 2, y + kh - 7, nm, lsize))
        if nm in B and k < n - 1:
            bw = kw * .58; black.append(R(kx + kw - bw / 2, y, bw, kh * .6, INK, INK, 1))
            pos[f"{nm}#{oc}"] = (kx + kw, y + kh * .44)
    return p + black, pos
def RH(p, f, r=11):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{BLUE}" stroke="#fff" stroke-width="1.5"/>' + T(p[0], p[1] + r * .42, f, r * 1.25, "#fff", weight="bold")
def LH(p, f, r=10.5):
    return R(p[0] - r, p[1] - r, 2 * r, 2 * r, "#fff", ORANGE, 2.6, 2) + T(p[0], p[1] + r * .45, f, r * 1.25, INK, weight="bold")

def fig_keyboard():
    kw, x, y = 13.2, 10, 46
    p, pos = keyboard(x, y, "A0", 52, kw, 84, labels=False)
    for o in range(1, 9):
        cx = pos[f"C{o}"][0]
        p += [T(cx, y + 80, "C", 9.5, weight="bold"), T(cx, y + 99, f"C{o}", 11)]
    cx = pos["C4"][0]
    p += [L(cx, y + 104, cx, y + 118, INK, 2), T(cx, y + 133, "middle C", 13, weight="bold")]
    a, b = pos["C2"][0] - kw / 2, pos["C7"][0] + kw / 2
    p += [L(a, 34, b, 34, BLUE, 2.5), L(a, 28, a, 40, BLUE, 2.5), L(b, 28, b, 40, BLUE, 2.5), T((a + b) / 2, 24, "a 61-key keyboard usually covers C2 to C7", 12.5)]
    p += [T(x, y + 133, "A0: lowest key", 12, anchor="start"), T(x + 52 * kw, y + 133, "C8: highest key", 12, anchor="end")]
    save("fig_keyboard", 707, 190, p)

def fig_black_groups():
    p, pos = keyboard(20, 50, "C4", 14, 45, 140, lsize=16)
    for a, b, t in (("C#4", "D#4", "group of 2"), ("F#4", "A#4", "group of 3"), ("C#5", "D#5", "group of 2"), ("F#5", "A#5", "group of 3")):
        x1, x2 = pos[a][0] - 14, pos[b][0] + 14
        p += [L(x1, 42, x2, 42, INK, 2), L(x1, 42, x1, 48, INK, 2), L(x2, 42, x2, 48, INK, 2), T((x1 + x2) / 2, 32, t, 13.5)]
    for n in ("C4", "C5"):
        q = pos[n]; p.append(f'<circle cx="{q[0]}" cy="{q[1]-5}" r="7" fill="{BLUE}"/>')
    for n in ("F4", "F5"):
        q = pos[n]; p.append(R(q[0] - 7, q[1] - 12, 14, 14, "#fff", ORANGE, 2.6))
    p += [f'<circle cx="150" cy="212" r="7" fill="{BLUE}"/>', T(165, 217, "C: just left of every group of 2", 13.5, anchor="start"),
          R(403, 205, 14, 14, "#fff", ORANGE, 2.6), T(426, 217, "F: just left of every group of 3", 13.5, anchor="start")]
    save("fig_black_groups", 670, 232, p)

def hand(cx, base, mirror, mark):
    """simple hand outline, palm down, fingers pointing up. mirror=True draws the right hand"""
    s = 1 if mirror else -1          # right hand: thumb on the left
    fing = [(-62, 52, 60, -38, 24), (-34, 0, 100, -7, 23), (-6, -8, 114, 0, 23), (22, -4, 102, 5, 22), (48, 10, 76, 13, 20)]
    p = [f'<path d="M{cx-s*46} {base-8} Q{cx-s*58} {base+70} {cx-s*30} {base+112} L{cx+s*34} {base+112} Q{cx+s*62} {base+60} {cx+s*58} {base} Z" fill="#f1f5f9" stroke="{INK}" stroke-width="1.6"/>']
    lab = []
    for n, (dx, dy, ln, rot, w) in enumerate(fing, 1):
        x, y = cx + s * dx, base + dy
        p.append(f'<g transform="rotate({s*rot} {x} {y})">' + f'<rect x="{x-w/2}" y="{y-ln}" width="{w}" height="{ln+14}" rx="{w/2}" fill="#f1f5f9" stroke="{INK}" stroke-width="1.6"/></g>')
        a = radians(s * rot); lab.append(mark((x + sin(a) * (ln - 14), y - cos(a) * (ln - 14)), n))
    p.append(f'<ellipse cx="{cx+s*3}" cy="{base+44}" rx="50" ry="52" fill="#f1f5f9"/>')
    return p + lab
def fig_hands():
    p = hand(165, 150, False, LH) + hand(445, 150, True, RH)
    p += [T(165, 292, "Left hand", 16, weight="bold"), T(445, 292, "Right hand", 16, weight="bold"), T(305, 78, "Both thumbs", 14), T(305, 96, "are finger 1", 14)]
    save("fig_hands", 610, 305, p)

def fig_posture():
    p = [ARROW, L(20, 330, 620, 330, INK, 2)]
    p += [R(420, 178, 165, 26, "#f1f5f9"), R(420, 176, 72, 8, "#fff"), R(560, 204, 16, 126, "#f1f5f9"), R(500, 60, 60, 118, "#f1f5f9"), R(447, 318, 40, 7, INK, INK)]
    p += [R(150, 236, 120, 13, "#cbd5e1"), L(165, 249, 165, 330, INK, 4), L(255, 249, 255, 330, INK, 4)]
    body = f'fill="none" stroke="{INK}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"'
    p += [f'<path d="M238 224 L254 104" {body}/>', f'<circle cx="262" cy="62" r="25" fill="#fff" stroke="{INK}" stroke-width="5"/>',
          f'<path d="M238 226 L356 232 L372 318 L408 320" {body}/>', f'<path d="M254 112 L292 178 L396 172" {body}/>', f'<path d="M396 172 Q420 160 434 174" {body.replace("13", "9")}/>']
    p += [L(276, 178, 470, 170, BLUE, 2, "6 4")]
    for x, y, tx, ty, s in ((254, 104, 90, 96, "Shoulders loose, down"), (240, 180, 90, 172, "Back tall, not stiff"), (190, 240, 72, 232, "Front half of bench"), (345, 178, 368, 128, "Forearm level"), (400, 326, 330, 356, "Feet flat, or right foot at the pedal")):
        p += [T(tx, ty, s, 13.5)]
    p += [L(166, 100, 240, 108, GRAY, 1.2), L(152, 174, 236, 174, GRAY, 1.2), L(368, 134, 356, 166, GRAY, 1.2)]
    p += [T(530, 122, "piano", 14), T(300, 24, "Eyes on the music", 13.5), curve("M292 56 Q400 30 494 74", GRAY, 1.4, "4 4")]
    save("fig_posture", 640, 368, p)

def fig_c_position():
    p, pos = keyboard(20, 30, "C3", 15, 44, 150, lsize=15)
    for n, f in zip("C3 D3 E3 F3 G3".split(), "54321"): p.append(LH(pos[n], f, 13))
    for n, f in zip("C4 D4 E4 F4 G4".split(), "12345"): p.append(RH(pos[n], f, 13.5))
    p += [T(20 + 2.5 * 44, 20, "Left hand (squares)", 14, weight="bold"), T(20 + 9.5 * 44, 20, "Right hand (circles)", 14, weight="bold"), T(pos["C4"][0], 200, "middle C", 13), T(pos["C3"][0], 200, "C3", 13)]
    save("fig_c_position", 700, 212, p)

def fig_scale():
    p, pos = keyboard(130, 56, "C4", 8, 60, 140, lsize=16)
    p.insert(0, ARROW)
    ns = "C4 D4 E4 F4 G4 A4 B4 C5".split()
    for n, f in zip(ns, "12312345"): p.append(RH(pos[n], f, 14))
    a, b = pos["E4"][0], pos["F4"][0]
    p += [curve(f"M{a} 50 Q{(a+b)/2} 22 {b} 50"), T((a + b) / 2, 20, "thumb passes under 3", 14)]
    q, pos2 = keyboard(130, 280, "C3", 8, 60, 140, lsize=16); p += q
    for n, f in zip([x.replace("4", "3").replace("5", "4") for x in ns], "54321321"): p.append(LH(pos2[n], f, 13.5))
    a, b = pos2["G3"][0], pos2["A3"][0]
    p += [curve(f"M{a} 274 Q{(a+b)/2} 246 {b} 274"), T((a + b) / 2, 244, "3 crosses over the thumb", 14)]
    p += [T(66, 120, "Right", 16, weight="bold"), T(66, 140, "going up", 13), T(66, 345, "Left", 16, weight="bold"), T(66, 365, "going up", 13)]
    save("fig_scale_c", 630, 432, p)

def fig_chords():
    p = []
    for k, (nm, ns) in enumerate([("C", "C4 E4 G4"), ("F", "F4 A4 C5"), ("G", "G4 B4 D5"), ("Am", "A4 C5 E5"), ("Dm", "D4 F4 A4"), ("Em", "E4 G4 B4")]):
        x, y = 14 + (k % 3) * 226, 34 + (k // 3) * 150
        q, pos = keyboard(x, y, "C4", 10, 20.5, 92, lsize=10); p += q
        for n, f in zip(ns.split(), "135"): p.append(RH((pos[n][0], pos[n][1] - 3), f, 8.8))
        p.append(T(x, y - 10, f"{nm}  =  {'  '.join(n[0] for n in ns.split())}", 14.5, anchor="start", weight="bold", extra='xml:space="preserve"'))
    save("fig_chords", 686, 292, p)

def fig_steps():
    p, pos = keyboard(40, 88, "C4", 8, 70, 130, lsize=16)
    ns = "C4 D4 E4 F4 G4 A4 B4 C5".split()
    for a, b, s in zip(ns, ns[1:], "WWHWWWH"):
        x1, x2 = pos[a][0], pos[b][0]; c = BLUE if s == "W" else ORANGE
        p += [f'<path d="M{x1+4} 82 Q{(x1+x2)/2} {40} {x2-4} 82" fill="none" stroke="{c}" stroke-width="3"' + (' stroke-dasharray="5 4"' if s == "H" else "") + "/>", T((x1 + x2) / 2, 48, "whole" if s == "W" else "half", 14, weight="normal" if s == "W" else "bold")]
    p.append(T(320, 22, "C major: whole, whole, half, whole, whole, whole, half", 15, weight="bold"))
    save("fig_steps", 640, 230, p)

def fig_circle():
    cx, cy, p = 240, 222, []
    maj = "C G D A E B F# Db Ab Eb Bb F".split(); mi = "Am Em Bm F#m C#m G#m D#m Bbm Fm Cm Gm Dm".split()
    sig = ["none", "1 sharp", "2 sharps", "3 sharps", "4 sharps", "5 sharps", "6 sharps", "5 flats", "4 flats", "3 flats", "2 flats", "1 flat"]
    first = {"C", "G", "D", "F"}
    p += [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{PALE}" stroke-width="1.5"/>' for r in (150, 98)]
    for k in range(12):
        a = radians(30 * k); X = lambda r: (cx + r * sin(a), cy - r * cos(a))
        x, y = X(150)
        if maj[k] in first: p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="23" fill="{BLUE}"/>' + T(x, y + 6, maj[k], 18, "#fff", weight="bold"))
        else: p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="23" fill="#fff" stroke="{GRAY}" stroke-width="1.5"/>' + T(x, y + 6, maj[k], 17))
        x, y = X(98); hot = mi[k] == "Am"
        p.append(R(x - 21, y - 13, 42, 26, "#fff", ORANGE if hot else GRAY, 2.8 if hot else 1.1, 4) + T(x, y + 5, mi[k], 13.5, weight="bold" if hot else "normal"))
        x, y = X(196 + 14 * abs(sin(a))); p.append(T(x, y + 4, sig[k], 12.5, GRAY))
    p += [T(cx, cy - 6, "outer: major", 13), T(cx, cy + 12, "inner: minor", 13)]
    x = 498
    p += [f'<circle cx="{x}" cy="120" r="12" fill="{BLUE}"/>', T(x + 20, 125, "major scales in this guide", 13, anchor="start"), R(x - 12, 146, 24, 20, "#fff", ORANGE, 2.8, 4), T(x + 20, 161, "minor scale in this guide", 13, anchor="start"),
          T(x - 12, 210, "Clockwise: add a sharp", 13, anchor="start"), T(x - 12, 230, "Counterclockwise: add a flat", 13, anchor="start"), T(x - 12, 262, "F#/D#m is also written", 13, anchor="start"), T(x - 12, 280, "Gb/Ebm, with 6 flats", 13, anchor="start")]
    save("fig_circle", 710, 446, p)

def fig_pedal():
    p, x0, w = [], 110, 180
    for k, c in enumerate(("C", "Am", "F")):
        x = x0 + k * w
        p += [R(x, 40, w - 6, 30, "#dbeafe", BLUE, 1.6, 4), T(x + w / 2, 60, f"hold {c} chord", 14), L(x, 26, x, 150, GRAY, 1.1, "4 4"), T(x, 20, "beat 1", 12)]
    d = f"M{x0-20} 100 L{x0+14} 100 L{x0+26} 134"
    for k in (1, 2):
        x = x0 + k * w; d += f" L{x-2} 134 L{x+8} 100 L{x+24} 100 L{x+36} 134"
    d += f" L{x0+3*w-6} 134"
    p += [f'<path d="{d}" fill="none" stroke="{ORANGE}" stroke-width="3.5"/>', T(58, 60, "Hands", 14, weight="bold"), T(58, 122, "Foot", 14, weight="bold"), T(x0 - 26, 98, "up", 12.5, anchor="end"), T(x0 - 26, 140, "down", 12.5, anchor="end")]
    x = x0 + w
    p += [L(x + 10, 97, x + 40, 90, INK, 1.2), T(x + 44, 93, "up with the chord", 13, anchor="start"), L(x + 32, 130, x + 48, 118, INK, 1.2), T(x + 52, 121, "down just after", 13, anchor="start")]
    save("fig_pedal", 660, 165, p)

def fig_weeks():
    x0, w, p = 172, 41, []
    for k in range(12):
        p += [R(x0 + k * w, 30, w, 24, "#f1f5f9", GRAY, .8), T(x0 + (k + .5) * w, 47, str(k + 1), 13, weight="bold")]
    p.append(T(x0 - 10, 47, "Week", 13, anchor="end", weight="bold"))
    rows = [("Reading, C position", 1, 3, "plain"), ("Two hands", 3, 5, "plain"), ("1. Ode to Joy", 4, 6, "learn"), ("1. Ode to Joy", 7, 12, "keep"), ("Scales, G position", 5, 7, "plain"), ("2. Minuet in G", 6, 9, "learn"), ("2. Minuet in G", 10, 12, "keep"),
            ("Chords, pedal", 7, 9, "plain"), ("3. Greensleeves", 8, 11, "learn"), ("3. Greensleeves", 12, 12, "keep"), ("Performance practice", 11, 12, "plain")]
    order = []
    for n, *_ in rows:
        if n not in order: order.append(n)
    for n, a, b, k in rows:
        y = 64 + order.index(n) * 30; x, ww = x0 + (a - 1) * w, (b - a + 1) * w
        if k == "plain": p.append(R(x + 1, y, ww - 2, 20, "#e2e8f0", GRAY, 1.2, 4))
        if k == "learn": p += [R(x + 1, y, ww - 2, 20, BLUE, BLUE, 1.5, 4), T(x + ww / 2, y + 15, "learn", 12.5, "#fff", weight="bold")]
        if k == "keep": p += [R(x + 1, y, ww - 2, 20, "#fff", ORANGE, 2, 4), T(x + ww / 2, y + 15, "keep" if ww < 60 else "keep warm", 12, INK)]
        p.append(T(x0 - 10, y + 15, n, 13, anchor="end")) if rows.index((n, a, b, k)) == [r[0] for r in rows].index(n) else None
    x = x0 + 12 * w - 2; p += [L(x, 26, x, 64 + len(order) * 30, INK, 2.5), T(x, 18, "recital", 13, anchor="end", weight="bold")]
    save("fig_weeks", 680, 64 + len(order) * 30 + 10, [q for q in p if q])

for f in (fig_keyboard, fig_black_groups, fig_hands, fig_posture, fig_c_position, fig_scale, fig_chords, fig_steps, fig_circle, fig_pedal, fig_weeks): f()
print("wrote 11 figures")
