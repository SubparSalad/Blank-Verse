# The Standard (working title)

A new fighter who fits any story: ally, rival or villain. A standard-bearer whose greatsword is also the flagstaff. The sword talks: the amber stone under the crossguard is its eye. Adult. No name, no backstory, so the story revamp can give them both.

- 193 drawings, battle and town. Cells 192 by 168, feet at 84 across and 20 up. Hold times in grid.json, in sixtieths of a second; `*` marks where the next button press can cut in.
- Run speed for the engine: 16.5 sprite pixels per drawing.
- frames/ has every drawing; layers/ keeps effects and weapon apart from the body; grid.png and grid_effects.png are the engine sheets.
- Waiting habit and one town gesture: they ask the sword something and it answers (a sparkle at the eye).
- Attacks: a lance-like lunge, a turning sweep, a rise and chop. Flourishes "Rally the line" (the banner planted and unfurled) and "Last colours". These names are placeholders.

## Rough, on paper
- From the front in town the slung sword hides behind them; only the pommel and the tip show.
- Waiting habit: the banner tucks behind the arms and reads only faintly.
- Knocked down: the sword lies across the legs.
- The Standard's and the sword's voices, names and reasons are not written.
- Not judged by the person yet.

## Redo
tools-heroes/std_acts.py (model in cast.py, shared rows in kit.py): `OMP_NUM_THREADS=1 python3 std_acts.py make`
Planted feet: kit.steady (tools/plant.py plus one step at a time) is applied to every battle row.
