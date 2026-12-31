# World map: PAUSED 31 December 2026, 10:56 UTC
The person: "Don't build anything on our game yet, lets just study". Make nothing more here until they say so. Nothing below is approved.

## What exists (all made before the stop)
- draft_first_3d_test.png: the first 3D test of the whole map, 1280x720, low quality settings, straight from the renderer. No paint pass, no names on it.
- draft_flat_layout.png: the same land seen flat, with working names on every place.
- source/: everything needed to rebuild it. No credits spent.

## Rebuild
1. `python3 -m venv scratch/v; scratch/v/bin/pip install bpy scipy opencv-python-headless` (Blender 5.3.1 as a Python package, free).
2. Copy source/ to scratch/w/map, then `gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC -o libnz.so nz.c -lm`.
3. `python gen.py` draws the flat map (6 s). `python scene.py map_lo.json` draws the 3D test (about 35 s on 4 cores).
layout.py holds the coastline, ridges, rivers, roads and places. gen.py makes ground and colours. marks.py holds towns and landmarks. scene.py holds trees, light and camera.

## Faults seen in the test
- The Standing Wave shows see-through at the edge, its back is flat and its foam looks like beads.
- Moss covers the giants almost completely, so they read as green lumps, not machines.
- The camera cuts off the left and right edges (the wreck beach and some islands).
- The two armies in the Amberwold read as brown rows. Tor Kessel is all roofs, with no castle standing out.
- The river out of the Mantlewood passes through dark trees and is lost.

## Next, only on the person's word
Fix the faults, paint pass, names and a clean version without names, one overworld view with Caz walking, region guide. The story is to be revamped, so names and places can all change.

## Names
No music theme anywhere (the person, 31 December 10:50 UTC). Renamed on this draft only, for that reason: Sennet Strand to Saltbreak, Vesperine to Gloamwater, the First Bell to the First Forge. New working names: Mantlewood, Glasswell, Coldhearth, Farmooring, Mount Cindral. None has been searched for clashes.
