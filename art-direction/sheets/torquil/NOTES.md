# Torquil, sprite sheets

- This folder: style 1, Careful (188 drawings). `style-2/`: Trusting (50). `style-3/`: Together (51). `clothes-2/`: all 289 again in spring clothes. Each folder has its own notes.
- `torquil_three_styles.png` shows the three stances side by side.

## Style 1

- `sheet_torquil_in_battle.png` and `sheet_torquil_in_town.png` are for people to look at. `grid.png` with `grid.json` is for the engine, and `grid_effects.png` holds the flying arrows in the same cells. `frames/` holds every drawing on its own, `layers/` the same drawings split into body, weapon and effect.
- 188 drawings: 24 battle rows, 23 town rows. Cells are 192 by 168, feet at 84 across and 20 up from the bottom.
- Times are in sixtieths of a second. An asterisk marks where the next button press can cut in. In battle he faces right; the engine flips him.
- Every drawing is posed and rendered from one 3D model, then coloured from a fixed set of colours. No image generator, no art from other games.
- How he moves: as little as possible. Feet planted, back straight, only the arms work, and the coat moves for him. Every shot has a held full draw and a held follow-through. His waiting habit is smoothing the feathers of an arrow.
- His look is my design: long charcoal coat with a tall open collar, white shirt, grey hair tied back, short beard, tired eyes, and one red glove on the string hand, the only red on him. The bow is pale wood with silver leaves, an amber heart and a yellow flower on a string of beads. He is drawn as a man in his late thirties who went grey early.
- In town the bow is on his back and his hands are free. The last town rows are the version without the bow.
- To change him: `../tools-heroes/tor.py` is the model, `tor_acts.py` the poses. `python3 tor_styles.py 1` writes the sheet. Don't use `tor_acts.py make`: it brings back the sliding feet described below.

## Rough, for the polish pass
- The letter is only a few pixels in battle, so "Letters to Elodie" needs a glow or a trail of its own.
- The arrow in flight is one drawing. A hit spark, a trail and an arrow stuck in the ground are not drawn.
- Seen exactly side on, his nose is a little sharp.
- The gloved hand hides part of his face when he laughs and thinks.
- The battle walk back is not drawn.

## Feet (31 December 2026)
- Every row of all three styles was measured drawing by drawing. Where both feet used to shuffle at once, one now stays down while the other steps. In fast turns he leaves the ground. The corrections are in `../tools-heroes/tor_styles.py`, on top of the first poses.
- So that his feet don't skate: move him 3 pixels every sixtieth of a second when he runs, and 7 pixels per drawing when he walks sideways (5 when half turned).
- Left as they are: being hit pushes him back a few pixels, and in style 1's Attack 3 he turns on the spot, so both feet change places.

## What comes next
- Nothing is started. Checked by numbers and still pictures, not yet as a film: a short clip like `../caz/caz_moving.mp4` would be the next check.
- Then the rough points above, and a battle walk backwards.
- Arrow trails, sparks and stuck arrows belong to the battle effects sheets.
