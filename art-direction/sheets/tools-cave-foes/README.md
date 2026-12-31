# Cave foe tools (31 December 2026)
New foes of caves and the underground, insects, fungi and plants. Eight are finished. What comes next is in `NEXT.md`.

Set up (never render from the shared folder):
`mkdir -p ~/foes ~/cave && cp -r art-direction/sheets/tools-foes/. ~/foes/ && cp -r art-direction/sheets/tools-cave-foes/. ~/cave/ && cd ~/cave && python3 plumb.py x`, then look at `scratch/plumb-spider.png`. Needs numpy, scipy, Pillow and ffmpeg.

- `cave.py` shared helpers: `limb` (two bones), `lathe` (turned shapes), `BigN` (one part drawn larger), `HELD(pose)`, drawing on four cores, and `main(..., effects=[...])`, which writes the effects list into NOTE.md.
- `plumb.py` Plumb Spider, `inkcap.py` Weeping Inkcap, `cricket.py` Cart Cricket, `stonewake.py` Stonewake, `lily.py` Welcome Lily, `roller.py` Geode Roller, `garland.py` Bat Garland, `mould.py` Lacemould, `lineup.py` the line-up. `python3 X.py x` quick look, `python3 X.py x 0 3` only those rows, `python3 X.py` full sheet and clip in `out/<key>/` (under half a minute).
- To save a finished foe: copy `out/<key>/` to `sheets/<key>/`.

Learned
- Thin sheets (`sheet`) and thin cones catch far too much light, so a dark colour comes out pale. Clip the level in the material's own `pat`, and paint dark areas on a sheet with a few flat tones (see `FLAT` in `inkcap.py`).
- A small face among many legs disappears: draw the head about a third larger and bring it forward.
- The spider's thread touches the top edge of its cell on purpose. `check.py` in tools-wild-foes reports that as "edge"; nothing else touches.
- To cut a foe off at floor level, see `floorcut` in `stonewake.py`: it goes in `n.S.fn`, so the shared kit stays as it is.
