# Zenobia, sprite sheet (first full version)

- `sheet_zenobia_in_battle.png` and `sheet_zenobia_in_town.png` are for people to look at. `grid.png` with `grid.json` is for the engine. `frames/` holds every drawing on its own, `layers/` the same drawings split into body and weapon.
- 190 drawings: 24 battle rows, 26 town rows. Cells are 192 by 168, feet at 84 across and 20 up from the bottom (Caz's cells are 160 by 152, feet at 70 and 16; the scale is the same).
- Times are in sixtieths of a second. An asterisk marks where the next button press can cut in. In battle she faces right; the engine flips her.
- Every drawing is posed and rendered from one 3D model, then coloured from a fixed set of colours. No image generator, no art from other games.
- How she moves: short steps, sharp jabs like someone using an umbrella, and big conductor's arms when she casts. Her waiting habit in battle is reading a verse and throwing it away.
- The last town rows are the version without the staff.
- `grid_effects.png` holds the flying pages in the same cells, apart from her drawing.
- To change her: `../tools-heroes/zen.py` is the model, `zen_acts.py` the poses. `python3 zen_acts.py make` writes the sheet.

## Rough, for the polish pass
- Paper, sparks and light are plain shapes. They still need proper effects drawings of their own.
- Fingers are simple at this size; pointing and open hands need hand retouching.
- From straight side on, the staff ring is only a thin edge.
- In the side walk the coat hides most of the legs, so her stride reads small.
- The battle walk back and the guard walk are not drawn.
