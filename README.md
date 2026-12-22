# PianoPE — The "Pro Enough" Guide to Beginner Piano

A friendly, practical, zero-gatekeeping guide to playing the piano from absolute zero: reading, rhythm, two hands, chords, pedal and practice, building up to a three-piece recital in twelve weeks, for adults and teens (with notes for kids).

## Files in This Repository

- **[`pro-enough-piano-guide.md`](pro-enough-piano-guide.md)** — Full Markdown source (with engraved music, Mermaid diagrams, tables, and exercises).
- **[`pro-enough-piano-guide.html`](pro-enough-piano-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-piano-guide.pdf`](pro-enough-piano-guide.pdf)** — Ready-to-share PDF version.
- **[`figures/`](figures/)** — SVG diagrams and engraved music examples, plus `make_figures.py`, the script that regenerates the diagrams.
- **[`code/`](code/)** — The music itself: `music.py` (every piece as plain text), `engrave.py` (checks, engraves and exports it), `midi/` (a MIDI file of every example to listen to) and `mei/` (standard notation files).

## What's Inside

1. **Part 1: Getting Set Up** — Why piano (and a 90-second history), choosing an instrument, how the music works, bench and hand shape, tension and pain, the keyboard map and finger numbers.
2. **Part 2: Reading and Rhythm** — Staff and clefs, reading by landmarks and intervals, counting out loud, rests, ties, dots and the metronome, and first five-finger tunes.
3. **Part 3: Two Hands and a Bit of Expression** — Four steps to two hands, "Jingle Bells," dynamics, articulation and phrasing, scales in C, G, D and F, key signatures and the circle of fifths, and A minor.
4. **Part 4: Harmony, Ears and Eyes** — Triads, inversions and chord loops, left-hand patterns, lead sheets with "Amazing Grace," the sustain pedal, ear training and sight-reading.
5. **Part 5: Priya's Twelve Weeks to a Three-Piece Recital** — A session-by-session running scenario with "Ode to Joy," Minuet in G and "Greensleeves" printed in full beginner arrangements, plus how to practice and how to handle nerves.
6. **Part 6: Beyond the Twelve Weeks** — Improvising, composing, apps and MIDI, teachers, kids vs adults, piano care, what to play next, and the "I'm stuck, now what?" troubleshooting playbook.
7. **Appendix A:** The "Pro Enough" Piano Cheat Sheet.
8. **Appendix B:** A–Z Glossary.
9. **Appendix C:** Where to Learn More.
10. **Appendix D:** Answers to the Try It Yourself Problems.

All tunes are in the public domain or original to this guide.

## Build

```bash
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-piano-guide.md
```

Regenerate the diagrams with `python3 figures/make_figures.py` (no dependencies). Check and re-engrave the music with:

```bash
uv run --no-project --with verovio --with mido python code/engrave.py
```

## Read It Online

The latest edition of every guide in the series is at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome, and wrong notes most of all. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-piano-guide.md` (the HTML and PDF are rebuilt after merging). Music fixes go in `code/music.py`. See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
