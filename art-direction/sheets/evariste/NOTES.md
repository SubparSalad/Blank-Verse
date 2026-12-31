# Evariste, sprite sheet, style 1 (first full version)

- `sheet_evariste_in_battle.png` and `sheet_evariste_in_town.png` are for people to look at. `grid.png` with `grid.json` is for the engine. `frames/` holds every drawing on its own, `layers/` the same drawings split into body and weapon.
- 185 drawings: 24 battle rows, 23 town rows. Cells are 192 by 168, feet at 84 across and 20 up from the bottom.
- Times are in sixtieths of a second. An asterisk marks where the next button press can cut in. In battle he faces right; the engine flips him.
- Every drawing is posed and rendered from one 3D model, then coloured from a fixed set of colours. No image generator, no art from other games.
- How he moves: the hammer leads and he follows. It rests on the ground whenever it can, drags him when he dashes, holds him down when he is hit, and stays standing when he is knocked flat. Between swings he poses. His waiting habit is polishing a button.
- His look is my design: white coat with gold braid, two rows of buttons, a half cape lined in blue, a thin crown that never sits straight. He is drawn as a slim grown man.
- The last town rows are the version without the hammer.
- To change him: `../tools-heroes/eva.py` is the model, `eva_acts.py` the poses, `eva_steps.py` the footwork. `python3 eva_steps.py 1 make` writes the sheet.

## Rough, for the polish pass
- Flying stone chips are plain lumps. Dust, the wall itself and light need effects drawings of their own.
- When the cape streams flat behind him it looks a little stiff.
- In the far-side views some of the hammer's handle disappears behind his head.
- The battle walk back is not drawn.

# Styles 2 and 3, and the second clothes (2026-12-31)

- `evariste_three_styles.png` shows the three ways he stands ready, `evariste_styles_moving.mp4` shows styles 2 and 3 moving, `evariste_two_sets_of_clothes.png` shows both outfits side by side.
- `style-2/` Trusting, 48 drawings: he stands up straight and carries the hammer like a herald's mace. Attacks: knocks at the door, the boot, a deep bow. In the air he rides her down. Own Flourish: First Stone.
- `style-3/` Together, 50 drawings: he and the hammer dance. Attacks: a low sweep, changes hands, the full turn. In the air he goes head over heels. Own Flourish: Keystone.
- Dash, jump, being hit and the town rows are shared with style 1, as `../HOWTO.md` says.
- `clothes-2/` holds the second outfit, for work: short blue jacket over a cream shirt, sleeves rolled, leather apron, dark trousers, an orange scarf, and a brass plumb bob on the belt. `style-1/` has all 47 rows, town included (185 drawings); `style-2/` and `style-3/` have the same rows as above (48 and 50).
- Each folder is laid out like the first sheet. `grid_effects.png` holds the stone chips, the block and the arch on their own.
- Footwork: in several rows both planted feet moved at once and he skated a few pixels. `eva_steps.py` now holds one foot still in every change of drawing, in all three styles and both sets of clothes. The dash (dragged by the hammer), jumps and spins are left free. The first sheet above was remade the same way: same rows, same times.
- How far the engine should move him, in pixels for each drawing, so his feet grip the ground: run 13 in style 1, 14 in style 2, 17 in style 3; town walk 8.4. The entrances of styles 2 and 3 already step in from the left inside the cell, so don't move him there.
- To rebuild, set up `../tools-heroes/` as its README says, then: `python3 eva_steps.py 1 make`, `2 make` or `3 make` for the first clothes (not `eva_acts.py`, which has the old feet); `python3 eva_clothes2.py 1 make`, `2 make` or `3 make` for the second; then `python3 eva_show.py styles clothes` for the labelled sheets, the pictures and the clip.

## Rough, for the polish pass
- The stone block and the arch are plain shapes, and the chips are plain lumps. Battle effects drawings can replace them.
- In style 3, attack 1, second drawing, the hammer points at us and its head looks boxy.
- From behind, the scarf turns a pale yellow instead of orange.

## What comes next (paused 2026-12-31, research comes first)
- The person has not seen or commented on styles 2 and 3 or the second outfit yet.
- Then: battle effects drawings in place of the plain stone block, arch and chips, a walk backwards in battle, and the rough points above.
