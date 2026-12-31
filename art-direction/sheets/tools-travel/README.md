# Boats, carts and riding animals: tools and what comes next
Paused 31 December 2026, 10:11 UTC: research comes before sprites. Start nothing new here until the person or the coordinator says so.

## Done
- Rowing boat: `../travel/rowing-boat/` (41 drawings).

## How it works
- `tk.py` parts, planking, light and renderer. It imports the foes kit (`../tools-foes`) without changing it. `Hull` makes any boat from a short table of cross-sections.
- `shot()` draws with depth. `done()` adds the outline. `front()` cuts out what stands nearer than the people aboard. `lap()` draws the line of light water. `water=0` hides everything under the water.
- `crew.py` seats a townsperson in a boat or cart, hands on oars or reins. First run `sh ../tools-townspeople/setup.sh`.
- `skiff.py` is the worked example. `tsheet.py` writes the sheet, grids, layers, `sheet.json`, note and film: `python3 tsheet.py skiff ship`.
- If the library does not load: `cd lib && gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC -o libsdf3.so sdf3.c -lm`.
- Camera tilt 15. Side view at a turn of 10, down 90, up -90. About 52 pixels to a metre.

## Next, in this order
1. Fishing boat: one mast, rust-red sail (full, slack, rolled up), net and baskets, loading. The fisher fits aboard.
2. Ferry: flat deck, rails, a ramp at each end (up, down), cargo. The ferryman stands and poles.
3. Small sailing ship: about 440 pixels long and 330 tall, so hull, sails and flag go on separate layers. Sails full, slack and rolled up, gangplank, lamps.
4. Handcart, then farm cart (hay, sacks, empty, tipped), then coach in the coachman's green and brass (door, step, lamps). Wheels need 4 to 6 drawings a turn.
5. Saddled horse and pack donkey: the horse is ready in `../tools-farm-animals/horse.py` (class `Horse`, 72 to the shoulder; bay, chestnut, dapple, black; needs `equine.py` and `critter.py` beside it, setup in the README there). Subclass it and hang the harness in the empty hook `tack(n, q)`. Its row "Pulls a load" leans into a collar: reuse it for the cart and the coach. The donkey (about 54) is not started; that thread draws it first when sprites resume.
6. Overworld: the ship and the walking party marker, small, in eight directions.
