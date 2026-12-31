# People of far-off places

Everyday townspeople of a cold north, a desert, high mountains and islands. Clothes are our own inventions, each with a weather reason; no real culture's dress is copied. They stand, walk, talk, have a few habits and three feelings. No battle rows.

**State, 31 December 2026: all sixteen drawn, saved and checked as still drawings (637 drawings). Not watched in motion or seen in a town, and not yet judged by the person.**

Line-ups: `sheets/region-folk/all-sixteen.png`, `what-they-do.png`, `north-lineup.png`. Each person has `sheets/<name>/` (sheet.png, grid.png, grid.json, frames/).

## People and habits
| Place | Person (folder) | Habits |
|---|---|---|
| North | stove-keeper, ice-boat-builder, net-knitter, sledge-child | see north_rows.py |
| Desert | well-keeper | Draws water, measures one cup, listens to the ground, offers the cup |
| Desert | sun-cook | Angles the mirror, flips the bread, burns her fingers, a cloud comes |
| Desert | shade-seller | Calls his price, counts his coppers, naps under his shade, the wind takes it |
| Desert | doorstep-child | Sweeps the step, the wind sweeps it back, pushes up the visor, draws in the sand |
| Mountains | terrace-farmer | Hoes, calls across the valley, tosses out a stone, wipes her brow |
| Mountains | cheese-carrier | Cuts you a slice, the wheel gets away, smells the rind, sets the load down |
| Mountains | bridge-mender | Ties a knot, tests the plank, walks a tightrope, peers over the edge |
| Mountains | weather-watcher | Tries the wind, reads the ribbon, says it will rain, it does, nods off |
| Islands | reef-diver | Shows a shell, shakes water from an ear, holds her breath, looks under the water |
| Islands | fish-griller | Fans the coals, turns the skewers, tastes one, calls you over |
| Islands | hull-carver | Shapes the hull, blows off shavings, sights along the keel, pats the boat |
| Islands | tide-child | Counts finds, runs from a crab, listens to a shell, splashes |

## Clothes for each place
Shared with the fifteen regional people in `sheets/tools-far-folk/`, so they read as one people.

| Place | Idea | Signs |
|---|---|---|
| North | Rolls and coils | Padded tube coats, coiled felt hats, chimney collars, big felt boots, loud colours |
| Desert | Shade you wear | Visors of smoked amber glass, shade collars, loose open panels, bone, clay and mint. No new head wraps |
| Mountains | Roofs | Gable hats, slate capes, contour-line stitching, wound leg bands |
| Islands | Things that float | Net collars with glass floats, wave-edged bands, sea greens, coral and white, bare feet, hull-shaped hats for two trades |

The other thread's desert-man and desert-elder wear wound head cloths. Left as they are.

## Rebuild
1. `sh setup.sh` in `sheets/tools-townspeople/` (needs numpy, scipy, pillow). It installs to `scratch/w/folk`.
2. Copy the `.py` files from this folder to `scratch/w/folk`, and those from `sheets/tools-far-folk/` to `scratch/w/far` (the desert, mountain and island files import them; do not edit them there).
3. Quick look: `python3 look.py isle reef_diver,tide_child 4`. Sheets: `python3 isle_rows.py reef_diver` (same pattern for `north`, `desert`, `mountain`; 20 to 40 seconds each, run several side by side). Checks: `quick.py`, `compact.py`, `crop4.py`, `lineup.py`.
4. Copy the result from `scratch/w/out/sheets/<name_with_underscores>/` to `sheets/<name-with-hyphens>/`. Do not run the townspeople kit's `save.sh`.

## Could be polished
- The north stove keeper's poker is hard to read at game size, and the sledge child rides the sledge where a snow angel was planned.
- The reef diver's ear-shaking drops barely show.
- The weather watcher's rain sits well above the hat.
