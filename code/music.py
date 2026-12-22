"""Every engraved example in the guide, as data. Syntax: see engrave.py.

Tunes are public domain (sources are listed in the guide, section 3); the arrangements,
exercises and fingerings are original to this guide, CC BY-SA 4.0.
Bars are numbered from 1 in the lists below; a pickup bar counts as bar 1 here.
"""
from fractions import Fraction as F

PIECES = {}
def add(pid, title, **k): PIECES[pid] = dict(title=title, meter=k.pop("meter", (4, 4)), bpm=k.pop("bpm", 72), **k)

# ---------------------------------------------------------------- reading
add("landmarks", "Landmark notes", nofing=True, bpm=60, staffgap=12,
    rh=["r/1", "r/1", "C4/1", "G4/1", "C5/1"], lh=["C3/1", "F3/1", "C4/1", "r/1", "r/1"],
    text=[(1,1,"Bass C"), (2,1,"F line"), (3,1,"Middle C"), (4,1,"G line"), (5,1,"Treble C")])
_t = "C4 D4 E4 F4 G4 A4 B4 C5 D5 E5 F5 G5".split()
add("names_rh", "Treble clef note names", nofing=True, rh=[" ".join(_t[i:i+4]) for i in (0,4,8)],
    text=[(b+1, i+1, _t[b*4+i][0]) for b in range(3) for i in range(4)])
_b = "F2 G2 A2 B2 C3 D3 E3 F3 G3 A3 B3 C4".split()
add("names_lh", "Bass clef note names", nofing=True, lh=[" ".join(_b[i:i+4]) for i in (0,4,8)],
    text=[(b+1, i+1, _b[b*4+i][0]) for b in range(3) for i in range(4)])
add("intervals", "Intervals from middle C", nofing=True,
    rh=["C4/2 D4", "C4 E4", "C4 F4", "C4 G4", "C4 A4", "C4 C5"],
    text=[(1,1,"2nd"), (2,1,"3rd"), (3,1,"4th"), (4,1,"5th"), (5,1,"6th"), (6,1,"octave")])
# ---------------------------------------------------------------- rhythm
add("values", "Note values", count=8, rh=["G4/1@2", "G4/2@2 G4_2", "G4/4@2 G4_2 G4_2 G4_2", "G4/8@2 G4_2 G4_2 G4_2 G4_2 G4_2 G4_2 G4_2"])
add("rests", "Rests are notes", count=8, rh=["G4/4@2 r G4_2 r", "G4/2@2 r/2", "r/4 G4@2 G4_2 r", "G4/8@2 G4_2 r/4 G4/2_2"])
add("dotted", "The dotted quarter", count=8, rh=["E4/4@3 E4/8_3 D4@2 D4/2_2", "E4/4.@3 D4/8@2 D4/2_2"])
# ---------------------------------------------------------------- first notes
add("five_rh", "Right hand, C position", rh=["C4/4@1 D4@2 E4@3 F4@4", "G4@5 F4@4 E4@3 D4@2", "C4/1@1"])
add("five_lh", "Left hand, C position", lh=["C3/4@5 D3@4 E3@3 F3@2", "G3@1 F3@2 E3@3 D3@4", "C3/1@5"])
add("buns", "Hot Cross Buns", bpm=76, count=4, rh=["E4/4@3 D4@2 C4/2@1", "E4/4@3 D4@2 C4/2@1", "C4/8@1 C4_1 C4_1 C4_1 D4@2 D4_2 D4_2 D4_2", "E4/4@3 D4@2 C4/2@1"])
add("mary", "Mary Had a Little Lamb", bpm=84, breaks=[5],
    rh=["E4/4@3 D4@2 C4@1 D4@2", "E4@3 E4_3 E4/2_3", "D4/4@2 D4_2 D4/2_2", "E4/4@3 G4@5 G4/2_5",
        "E4/4@3 D4@2 C4@1 D4@2", "E4@3 E4_3 E4_3 E4_3", "D4@2 D4_2 E4@3 D4@2", "C4/1@1"])
add("clair", "Au clair de la lune", bpm=80,
    lh=["C3/4@5 C3_5 C3_5 D3@4", "E3/2@3 D3@4", "C3/4@5 E3@3 D3@4 D3_4", "C3/1@5"])
# ---------------------------------------------------------------- two hands
add("hands", "Four steps to two hands", bpm=60, breaks=[5, 8], dbl=[4, 7, 9], staffgap=11,
    rh=["C4/4@1 D4@2 E4/2@3", "r/1", "G4/4@5 E4@3 C4/2@1", "r/1",
        "C4/4@1 D4@2 E4@3 F4@4", "G4@5 F4@4 E4@3 D4@2", "C4/1@1",
        "C4/4@1 E4@3 G4@5 E4@3", "F4@4 D4@2 C4/2@1",
        "C4/4@1 D4@2 E4@3 F4@4", "G4@5 F4@4 E4@3 D4@2", "C4/1@1"],
    lh=["r/1", "C3/4@5 D3@4 E3/2@3", "r/1", "G3/4@1 E3@3 C3/2@5",
        "G3/4@1 F3@2 E3@3 D3@4", "C3@5 D3@4 E3@3 F3@2", "G3/1@1",
        "C3/1@5", "G3/2@1 C3@5",
        "C3/4@5 D3@4 E3@3 F3@2", "G3@1 F3@2 E3@3 D3@4", "C3/1@5"],
    text=[(1,1,"1. Trade"), (5,1,"2. Mirror"), (8,1,"3. Hold"), (10,1,"4. Parallel")])
add("jingle", "Jingle Bells (chorus)", bpm=100, breaks=[5, 9, 13], staffgap=8,
    rh=["E4/4@3 E4_3 E4/2_3", "E4/4@3 E4_3 E4/2_3", "E4/4@3 G4@5 C4/4.@1 D4/8@2", "E4/1@3",
        "F4/4@4 F4_4 F4/4._4 F4/8_4", "F4/4@4 E4@3 E4_3 E4/8_3 E4_3", "E4/4@3 D4@2 D4_2 E4@3", "D4/2@2 G4@5",
        "E4/4@3 E4_3 E4/2_3", "E4/4@3 E4_3 E4/2_3", "E4/4@3 G4@5 C4/4.@1 D4/8@2", "E4/1@3",
        "F4/4@4 F4_4 F4/4._4 F4/8_4", "F4/4@4 E4@3 E4_3 E4/8_3 E4_3", "G4/4@5 G4_5 F4@4 D4@2", "C4/1@1"],
    lh=["C3/1@5", "C3@5", "C3@5", "C3@5", "F3@2", "C3@5", "D3@4", "G3@1",
        "C3/1@5", "C3@5", "C3@5", "C3@5", "F3@2", "C3@5", "G3@1", "C3@5"],
    chords=[(1,1,"C"), (5,1,"F"), (6,1,"C"), (7,1,"D7"), (8,1,"G"), (9,1,"C"), (13,1,"F"), (14,1,"C"), (15,1,"G"), (16,1,"C")])
# ---------------------------------------------------------------- expression
add("weather", "Weather Report", bpm=80, breaks=[5], staffgap=12,
    rh=["(C4/4@1 D4@2 E4@3 C4@1", "E4@3 F4@4 G4/2@5)", "(G4/4@5 F4@4 E4@3 F4@4", "G4/1@5)",
        "G4/4@5' E4@3' C4@1' E4@3'", "G4@5' G4_5' G4/2_5>", "(F4/4@4 E4@3 D4/2@2", "C4/1@1)"],
    lh=["C3/1@5", "E3@3", "C3@5", "E3@3", "C3@5", "E3@3", "G3@1", "C3@5"],
    dyn=[(1,1,"p"), (4,1,"f"), (5,1,"mf"), (8,1,"p")], hairpin=[(3,1,"0m+4.5","cres"), (7,1,"0m+4.5","dim")])
# ---------------------------------------------------------------- scales
def scale(pid, title, key, rnotes, lnotes, rf="12312345", lf="54321321", **k):
    def bars(ns, f):
        n = ns.split(); up = [f"{a}@{b}" for a, b in zip(n, f)]; seq = up + up[-2::-1]
        seq[0] = seq[0].replace("@", "/4@"); seq[14] = seq[14].replace("@", "/2@")
        return [" ".join(seq[i:i+4]) for i in (0, 4, 8)] + [" ".join(seq[12:15])]
    add(pid, title, key=key, bpm=66, rh=bars(rnotes, rf), lh=bars(lnotes, lf), staffgap=11, **k)
scale("scale_c", "C major scale", 0, "C4 D4 E4 F4 G4 A4 B4 C5", "C3 D3 E3 F3 G3 A3 B3 C4")
scale("scale_g", "G major scale", 1, "G4 A4 B4 C5 D5 E5 F#5 G5", "G2 A2 B2 C3 D3 E3 F#3 G3")
scale("scale_d", "D major scale", 2, "D4 E4 F#4 G4 A4 B4 C#5 D5", "D3 E3 F#3 G3 A3 B3 C#4 D4")
scale("scale_f", "F major scale", -1, "F4 G4 A4 Bb4 C5 D5 E5 F5", "F2 G2 A2 Bb2 C3 D3 E3 F3", rf="12341234")
scale("scale_am", "A minor scale (natural)", 0, "A4 B4 C5 D5 E5 F5 G5 A5", "A2 B2 C3 D3 E3 F3 G3 A3")
scale("scale_amh", "A minor scale (harmonic)", 0, "A4 B4 C5 D5 E5 F5 G#5 A5", "A2 B2 C3 D3 E3 F3 G#3 A3")
add("scale_c2", "C major scale, two octaves", bpm=60,
    rh=["C4/8@1 D4@2 E4@3 F4@1 G4@2 A4@3 B4@4 C5@1", "D5@2 E5@3 F5@1 G5@2 A5@3 B5@4 C6/4@5"])
add("thumb", "Thumb-under drill", bpm=60, rh=["E4/4@3 F4@1 E4@3 F4@1", "D4@2 E4@3 F4@1 G4@2", "F4@1 E4@3 D4@2 C4@1", "C4/1_1"],
    )
PIECES["thumb"]["rh"] = ["E4/4@3 F4@1 E4@3 F4@1", "C4@1 D4@2 E4@3 F4@1", "G4@2 F4@1 E4@3 D4@2", "C4/1@1"]
# ---------------------------------------------------------------- chords
add("triads", "Six triads that share the white keys", bpm=60, staffgap=11,
    rh=["C4+E4+G4/2@135 D4+F4+A4@135", "E4+G4+B4@135 F4+A4+C5@135", "G4+B4+D5@135 A4+C5+E5@135"],
    lh=["C3+E3+G3/2@531 D3+F3+A3@531", "E3+G3+B3@531 F3+A3+C4@531", "G3+B3+D4@531 A3+C4+E4@531"],
    chords=[(1,1,"C"), (1,3,"Dm"), (2,1,"Em"), (2,3,"F"), (3,1,"G"), (3,3,"Am")])
add("inversions", "C major and its inversions", bpm=60, staffgap=11,
    rh=["C4+E4+G4/2@135 E4+G4+C5@125", "G4+C5+E5@135 C5+E5+G5@135"],
    lh=["C3+E3+G3/2@531 E3+G3+C4@531", "G3+C4+E4@521 C4+E4+G4@531"],
    chords=[(1,1,"C"), (1,3,"C/E"), (2,1,"C/G"), (2,3,"C")])
add("progs", "Two chord loops", bpm=66, staffgap=11, dbl=[2],
    rh=["C4+E4+G4/2@135 C4+F4+A4@135", "B3+D4+G4@125 C4+E4+G4@135", "A3+C4+E4@135 A3+C4+F4@125", "G3+C4+E4@135 G3+B3+D4@135"],
    lh=["C3/2@1 F2@5", "G2@4 C3@1", "A2@3 F2@5", "C3@1 G2@4"],
    chords=[(1,1,"C"), (1,3,"F"), (2,1,"G"), (2,3,"C"), (3,1,"Am"), (3,3,"F"), (4,1,"C"), (4,3,"G")])
add("lh_patterns", "Left-hand patterns on C", bpm=66,
    lh=["C3+E3+G3/1@531", "C3/4@5 E3@3 G3@1 E3@3", "C3/8@5 G3@1 E3@3 G3@1 C3_5 G3_1 E3_3 G3_1", "C3/4@5 G3@2 C4@1 G3@2"],
    text=[(1,1,"Block"), (2,1,"Broken"), (3,1,"Alberti"), (4,1,"Root, fifth, octave")])
add("waltz", "Waltz left hand", meter=(3,4), key=1, bpm=96,
    lh=["G2/4@5 B2+D3@31 B2+D3_31", "C3@5 E3+G3@31 E3+G3_31", "D3@5 F#3+C4@31 F#3+C4_31", "G2@5 B2+D3@31 B2+D3_31"],
    chords=[(1,1,"G"), (2,1,"C"), (3,1,"D7"), (4,1,"G")])
add("twinkle", "Twinkle, Twinkle, Little Star", bpm=76, breaks=[5, 9], staffgap=8,
    rh=["C4/4@1 C4_1 G4@4 G4_4", "A4@5 A4_5 G4/2@4", "F4/4@4 F4_4 E4@3 E4_3", "D4@2 D4_2 C4/2@1",
        "G4/4@5 G4_5 F4@4 F4_4", "E4@3 E4_3 D4/2@2", "G4/4@5 G4_5 F4@4 F4_4", "E4@3 E4_3 D4/2@2",
        "C4/4@1 C4_1 G4@4 G4_4", "A4@5 A4_5 G4/2@4", "F4/4@4 F4_4 E4@3 E4_3", "D4@2 D4_2 C4/2@1"],
    lh=(lambda C, FF, G: [C+C, FF+C, FF+C, G+C, C+FF, C+G, C+FF, C+G, C+C, FF+C, FF+C, G+"C3/2@5"])(
        "C3/8@5 G3@1 E3@3 G3@1 ", "C3/8@5 A3@1 F3@2 A3@1 ", "B2/8@5 G3@1 D3@3 G3@1 "),
    chords=[(1,1,"C"), (2,1,"F/C"), (2,3,"C"), (3,1,"F/C"), (3,3,"C"), (4,1,"G/B"), (4,3,"C"),
            (5,1,"C"), (5,3,"F/C"), (6,1,"C"), (6,3,"G/B"), (7,1,"C"), (7,3,"F/C"), (8,1,"C"), (8,3,"G/B"),
            (9,1,"C"), (10,1,"F/C"), (10,3,"C"), (11,1,"F/C"), (11,3,"C"), (12,1,"G/B"), (12,3,"C")])
add("grace", "Amazing Grace (lead sheet)", meter=(3,4), key=1, pickup=F(1,4), bpm=84, breaks=[6, 10, 14],
    rh=["D4/4@1", "G4/2@3 B4/8@5 G4@3", "B4/2@5 A4/4@4", "G4/2@3 E4/4@2", "D4/2@1 D4/4_1",
        "G4/2@1 B4/8@3 G4@1", "B4/2@3 A4/4@2", "D5/2.@5~", "D5/2_5 B4/4@3",
        "D5/4.@5 B4/8@3 D5@5 B4@3", "G4/2@1 D4/4@1", "E4/4.@2 G4/8@3 G4_3 E4@2", "D4/2@1 D4/4_1",
        "G4/2@3 B4/8@5 G4@3", "B4/2@5 A4/4@4", "G4/2.@3~", "G4/2_3"],
    chords=[(2,1,"G"), (4,1,"C"), (5,1,"G"), (8,1,"D"), (9,1,"D7"), (10,1,"G"), (12,1,"C"), (13,1,"G"), (15,3,"D7"), (16,1,"G")])
# ---------------------------------------------------------------- pedal
add("pedal", "Slow Elevator (pedal study)", bpm=56, staffgap=11,
    rh=["C4+E4+G4/1@135", "C4+E4+A4@125", "C4+F4+A4@135", "B3+D4+G4@125", "C4+E4+G4@135"],
    lh=["C3/1@1", "A2@3", "F2@5", "G2@4", "C3@1"],
    chords=[(1,1,"C"), (2,1,"Am"), (3,1,"F"), (4,1,"G"), (5,1,"C")],
    pedal=[(1,1,"down"), (2,1,"bounce"), (3,1,"bounce"), (4,1,"bounce"), (5,1,"bounce"), (5,4.5,"up")])
# ---------------------------------------------------------------- sight reading (original)
add("sight1", "Sight-reading line 1", rh=["C4/4_1 D4_2 E4/2_3", "E4/4_3 F4_4 G4/2_5", "G4/4_5 F4_4 E4_3 D4_2", "C4/1_1"])
add("sight2", "Sight-reading line 2", lh=["C3/4_5 E3_3 G3/2_1", "F3/4_2 E3_3 D3/2_4", "E3/4_3 G3_1 F3_2 D3_4", "C3/1_5"])
add("sight3", "Sight-reading line 3", rh=["G4/2_5 E4_3", "F4/4_4 E4_3 D4/2_2", "E4/4._3 F4/8_4 G4/4_5 E4_3", "D4/2_2 C4_1"],
    lh=["C3/1_5", "G3/1_1", "C3/1_5", "G3/2_1 C3_5"], staffgap=8)
add("sight4", "Sight-reading line 4", meter=(3,4), key=1, bpm=84, rh=["G4/4_1 A4_2 B4_3", "C5/2_4 A4/4_2", "D5_5 B4_3 A4_2", "G4/2._1"],
    lh=["G3/2._1", "D3/2._4", "D3/2._4", "G3/2._1"], staffgap=8)
# ---------------------------------------------------------------- making things up
add("improv", "One chorus over Am, F, C, G", bpm=72, staffgap=8,
    rh=["A4/4@1 C5@2 D5/2@3", "C5/4@2 D5@3 E5/2@4", "G5/4@5 E5@4 D5/8@3 C5@2 D5/4@3", "E5/4@4 D5@3 r/2"],
    lh=["A2+E3/1@51", "F2+C3@51", "C3+G3@51", "G2+D3@51"], chords=[(1,1,"Am"), (2,1,"F"), (3,1,"C"), (4,1,"G")])
add("porch", "Porch Light", bpm=80, breaks=[5], staffgap=8,
    rh=["(E4/4@3 G4@5 E4/2@3", "C4/4.@1 D4/8@2 E4/2@3)", "(F4/4@4 E4@3 D4@2 C4@1", "D4/1@2)",
        "(E4/4@3 G4@5 E4/2@3", "C4/4.@1 D4/8@2 E4/2@3)", "(F4/4@4 D4@2 E4@3 D4@2", "C4/1@1)"],
    lh=["C3/2@5 G3@1", "A2@5 E3@1", "F2@5 C3@1", "G2@5 D3@1", "C3@5 G3@1", "A2@5 E3@1", "F2@5 G2@4", "C2+G2/1@51"],
    chords=[(1,1,"C"), (2,1,"Am"), (3,1,"F"), (4,1,"G"), (5,1,"C"), (6,1,"Am"), (7,1,"F"), (7,3,"G"), (8,1,"C")])
# ---------------------------------------------------------------- recital
add("ode", "Ode to Joy", bpm=92, tempo="Bright and steady", breaks=[5, 9, 13], staffgap=9,
    rh=["(E4/4@3 E4_3 F4@4 G4@5", "G4_5 F4@4 E4@3 D4@2)", "(C4@1 C4_1 D4@2 E4@3", "E4/4._3 D4/8@2 D4/2_2)",
        "(E4/4@3 E4_3 F4@4 G4@5", "G4_5 F4@4 E4@3 D4@2)", "(C4@1 C4_1 D4@2 E4@3", "D4/4.@2 C4/8@1 C4/2_1)",
        "(D4/4@2 D4_2 E4@3 C4@1", "D4@2 E4/8@3 F4@4 E4/4@3 C4@1)", "(D4@2 E4/8@3 F4@4 E4/4@3 D4@2", "C4@1 D4@2) r/2",
        "(E4/4@3 E4_3 F4@4 G4@5", "G4_5 F4@4 E4@3 D4@2)", "(C4@1 C4_1 D4@2 E4@3", "D4/4.@2 C4/8@1 C4/2_1)"],
    lh=["C3/1@5", "G3@1", "C3@5", "C3/2_5 G3@1", "C3/1@5", "G3@1", "C3@5", "G3/2@1 C3@5",
        "G3/2@1 C3@5", "G3@1 C3@5", "G3@1 C3@5", "F3@2 G3@1",
        "C3+G3/1@51", "D3+G3@41", "C3+G3@51", "D3+G3/2@41 C3+G3@51"],
    dyn=[(1,1,"mf"), (9,1,"p"), (13,1,"f")], hairpin=[(11,1,"1m+2.5","cres")])
add("minuet", "Minuet in G", meter=(3,4), key=1, bpm=108, tempo="Lightly, like a dance", slurs_below=True, breaks=[5, 9, 13], staffgap=9,
    rh=["D5/4@5 (G4/8@1 A4@2 B4@3 C5@4", "D5/4@5) G4@1' G4_1'", "E5@3 (C5/8@1 D5@2 E5@3 F#5@4", "G5/4@5) G4@1' G4_1'",
        "C5@4 (D5/8@5 C5@4 B4@3 A4@2", "B4/4@3) (C5/8@4 B4@3 A4@2 G4@1", "F#4/4@2) (G4/8@1 A4@2 B4@3 G4@1", "A4/2.@2)",
        "D5/4@5 (G4/8@1 A4@2 B4@3 C5@4", "D5/4@5) G4@1' G4_1'", "E5@3 (C5/8@1 D5@2 E5@3 F#5@4", "G5/4@5) G4@1' G4_1'",
        "C5@4 (D5/8@5 C5@4 B4@3 A4@2", "B4/4@3) (C5/8@4 B4@3 A4@2 G4@1", "A4/4@2) (B4/8@3 A4@2 G4@1 F#4@2", "G4/2.@1)"],
    lh=["G3/2@5 A3/4@4", "B3/2.@3", "C4@2", "B3@3", "A3@4", "G3@5", "D4/4@1 B3@3 G3@5", "D4@1 C4@2 A3@4",
        "B3/2@3 A3/4@4", "G3@5 B3@3 G3@5", "C4/2.@1", "B3/2@2 G3/4@4", "A3/2@3 F#3/4@5", "G3/2@5 B3/4@3", "C4@2 D4@1 D3@5", "G3/2.@2"],
    dyn=[(1,1,"mf"), (9,1,"p"), (13,1,"mf")])
_Am, _G, _E, _C = "A2/4@5 E3@2 A3@1", "G2/4@5 D3@2 G3@1", "E2/4@5 B2@2 E3@1", "C3/4@5 G3@2 C4@1"
_ch = lambda b, seq: [(b+i, 1, c) for i, c in enumerate(seq) if i == 0 or seq[i-1] != c]
add("greensleeves", "Greensleeves", meter=(3,4), pickup=F(1,4), bpm=104, tempo="Flowing", slurs_below=True, split=[17], breaks=[6, 10, 14, 22, 26, 30], staffgap=8,
    rh=["(A4/4@1", "C5/2@2 D5/4@3", "E5/4.@4 F5/8@5 E5/4@4)", "(D5/2@4 B4/4@2", "G4/4.@1 A4/8@2 B4/4@3)",
        "(C5/2@4 A4/4@2", "A4/4.@3 G#4/8@2 A4/4@3)", "(B4/2@4 G#4/4@2", "E4/2@1) (A4/4@1",
        "C5/2@2 D5/4@3", "E5/4.@4 F5/8@5 E5/4@4)", "(D5/2@4 B4/4@2", "G4/4.@1 A4/8@2 B4/4@3)",
        "(C5/4.@4 B4/8@3 A4/4@1", "G#4/4.@3 F#4/8@2 G#4/4@3", "A4/2.@4)~", "A4_4",
        "(G5/2.@5", "G5/4._5 F5/8@4 E5/4@3)", "(D5/2@2 B4/4@1)", "(G4/4.@1 A4/8@2 B4/4@3)",
        "(C5/2@4 A4/4@2", "A4/4.@3 G#4/8@2 A4/4@3)", "(B4/2@4 G#4/4@2", "E4/2.@1)",
        "(G5/2.@5", "G5/4._5 F5/8@4 E5/4@3)", "(D5/2@2 B4/4@1)", "(G4/4.@1 A4/8@2 B4/4@3)",
        "(C5/4.@4 B4/8@3 A4/4@1", "G#4/4.@3 F#4/8@2 G#4/4@3", "A4/2.@4)~", "A4/2_4"],
    lh=["r/4", _Am, _Am, _G, _G, _Am, _Am, _E, _E, _Am, _Am, _G, _G, _Am, _E, _Am, "A2/2.@5",
        _C, _C, _G, _G, _Am, _Am, _E, _E, _C, _C, _G, _G, _Am, _E, _Am, "A2+E3/2@51"],
    chords=[(2,1,"Am"), (4,1,"G"), (6,1,"Am"), (8,1,"E"), (10,1,"Am"), (12,1,"G"), (14,1,"Am"), (15,1,"E"), (16,1,"Am"),
            (18,1,"C"), (20,1,"G"), (22,1,"Am"), (24,1,"E"), (26,1,"C"), (28,1,"G"), (30,1,"Am"), (31,1,"E"), (32,1,"Am")],
    dyn=[(1,1,"p"), (18,1,"f"), (26,1,"mf"), (31,1,"p")],
    pedal=[(2,1,"down")] + [(b,1,"bounce") for b in range(3,18)] + [(17,3.8,"up"), (18,1,"down")] + [(b,1,"bounce") for b in range(19,33)] + [(33,1,"bounce"), (33,2.8,"up")])
add("shape", "One left-hand shape, four places", meter=(3,4), bpm=84, lh=[_Am, _G, _E, _C],
    chords=[(1,1,"Am"), (2,1,"G"), (3,1,"E"), (4,1,"C")])
