# Torquil, style 2: Trusting
- He carries the bow behind him, out of his own sight, and fights with an arrow in the red glove like a light sword. He trusts her to be there when he needs her.
- 50 drawings, 11 rows: Entrance, Ready, Waiting, Run, Attack 1 to 3, Air attack, Post Haste (this style's own Flourish), Guard and struck, Victory. Everything else (dash, jump, hurt, town) comes from his first sheet.
- `sheet_torquil_style_2_trusting.png` is for people. `grid.png`, `grid_effects.png` (arrows in flight) and `grid.json` are for the engine. Cells 192 by 168, feet at 84 across and 20 up.
- Post Haste: he runs past the foe, stops, and shoots back over his shoulder without looking. The engine has to carry him past the foe during drawings 2 and 3. His arrow then flies to the left. Afterwards flip him to face the foe: his feet are already in the right places for that.
- To change it: `../../tools-heroes/tor_styles.py`, then `python3 tor_styles.py 2`.
- The style's name, the Flourish's name and the row names are suggestions.
