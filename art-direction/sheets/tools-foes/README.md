# Foe sprite tools (refreshed 31 December 2026, 09:55 UTC)
Self-contained. Same renderer and light as Caz, but foes face left, and the MODEL is mirrored, never the picture.

Set up on your own machine (never render from the shared folder):
`mkdir -p ~/foes && cp -r art-direction/sheets/tools-foes/. ~/foes/ && cd ~/foes && python3 pad.py x` then look at `scratch/s.png`. If the library does not load, build it: `gcc -O3 -ffast-math -march=native -fopenmp -shared -fPIC -o lib/libsdf.so lib/sdf.c -lm`.

- `kit.py` shapes and renderer. `pal.py` shared materials, `show()`. `quad.py` four legs. `man.py` two legs (hooks: leg, torso, head, arm, weapon, extra). `folk.py` clothed adults and a pose library. `folk2.py` the same people with changeable build (thickness, height, belly, hands) and faster quick looks. `tight.py` packs a quick look at three times size. `NEXT.md` what to draw next. `bell.py`, `walker.py`, `sentry.py` machine parts.
- `sheet.py`: `go(key,title,sub,rows,C,rough=...,spoiler=...)` makes the sheet, grid, frames, timing file, note and clip in `out/`; `ship(key)` copies them to `sheets/<key>/`. `relabel(key)` lays a sheet out again without rendering.
- One script per foe: `python3 pad.py x` quick look, `python3 pad.py` full sheet. `./runq.sh "pad.py|orderly" "sea.py eel|rope-eel"` renders and ships several, one after another.
- Good ones to copy from: flying `gull.py`, `moth.py`; swimming, coiled, see-through `sea.py`; many legs `crabb.py`; four legs `wolf.py`, `boar.py`; people `thief.py`, `guards.py`; big machine `furnace.py`; soft machine `pad.py`; empty clothes `straw.py`.

Learned the hard way
- Models face RIGHT: x toward the heroes, y up, z to the viewer. Caz is 90 px tall; the header of each sheet puts the foe beside him.
- `cone` has round ends that swell past the end. For flat faces, lenses and eyes use `disc` or `plate`. Pattern coordinates start at the frame the part was added in.
- Eyes: a pale disc plus `stamp` pixels, on a dark face. Pale on pale vanishes at this size.
- Big shapes first. If a pattern reads as camouflage, use fewer, larger marks. Keep the lightest tone for a few spots only (`bias` near 0).
- Hands or weapons must not cross the face in idle and warning. Every heavy swing has one drawing where the back or shoulder faces us.
- Rows: idle, move, a warning before each attack, attacks, hit (one strong drawing), held in time, staggered, defeated. Hold times in 1/60 second.
- Effects (sparks, arrows, rings, sprays, arcs) are never drawn into the body: the "Draw battle effects" thread makes them.
- Please add new functions in new files and leave the existing ones behaving as they do now: finished sheets are rebuilt from them.
