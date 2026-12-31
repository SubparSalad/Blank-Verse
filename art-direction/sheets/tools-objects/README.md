# Tools for objects (chests, doors, lamps and other things that are used)
Copy this folder to your own disk first; never draw from the shared folder. Needs numpy, scipy, pillow, ffmpeg.
Build the renderer: `gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC -o libsdfo.so sdfo.c -lm`. Then `python3 sheet_chests.py` writes everything to scratch/w/out/objects (or `OBJ_OUT`).

- `core.py`, `sdfo.c`: a copy of the heroes' renderer with two more shapes: `turn` (a side profile turned round, for pots, bells, barrels, wells) and `shard` (a pointed crystal). Light, tones and outline are the heroes' own.
- `okit.py`: colours, patterns (planks, blocks, staves, stripes), `Obj` (a scene with a moving frame, so a lid is built flat and then turned on its hinge), shared parts `lantern`, `flame`, `rivets`, and `look()` for enlarged proofs.
- `chests.py`: the eight chests. Each is a function of a few numbers (`o` 0 shut to 1 open, `full`, `lamp` 1 / .5 / 0, `jolt`, `sway`).
- `book.py`: `page()` writes one folder per object (grid.png, grid.json, frames/) and the labelled sheet; `film()` writes the plain clip.
- Seen 20 degrees from above (`PITCH`), front on, turned left and turned right. Never mirror a picture: the light would be wrong. Ask for another angle.
- `grid.json` also gives the ground point, the solid footprint in pixels, and for every drawing where its lamp burns, so the game can light the room.
- To put a hero inside or behind something, build the near parts with `S.on('front')`: `page()` then also writes `layers/`.

House rules: polished brass is the part you touch. A burning lamp means there is still something here for you. It goes out when it is done. Amber only for stopped time.

## Second round
Models: doors.py, works.py, breaks.py, lamps.py, town.py (chests.py from the first round). Each has a sheet_*.py that writes its sheet, clip and object folders to $OBJ_OUT; each runs in under a minute after compiling sdfo.c. gamesize.py makes the at-game-size check pictures.
