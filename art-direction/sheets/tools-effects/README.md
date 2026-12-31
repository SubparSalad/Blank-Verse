# Battle effects tools

Copy this folder and `../tools-foes` to your own disk side by side first; never draw from the shared folder. Needs numpy, scipy, pillow.

- `fx.py`: the kit. `Fx(w,h,ax,ay)` is one drawing; x right, y up, (0,0) the anchor. `lines`, `star`, `poly`, `puffs`, `dots`, `solid` draw on it. Every drawing is built afresh, then settled on game pixels in a short fixed ramp. No see-through edges, no blur.
- `book.py`: turns rows of drawings into `grid.png`, `grid.json`, `frames/` and the labelled sheet.
- `hits.py`, `ground.py`, `swings.py` and the rest: one file per sheet, as are `paper.py`, `held.py`, `heal.py` and `field.py`. Run one to build it into `out/`. `status.py` builds the states on the body; `spells.py cast`, `spells.py a` and `spells.py b` the casting marks and spells; `skills.py <hero>` a hero's skill sheet (`skills2.py` holds the last four heroes).
- `stagecheck.py`: puts effects and heroes on the beach at game size, only for checking by eye.
- `tips.py`: a hero's drawings with a ruler, to read where a weapon is.

House rules: a hero's swing falls apart into four fine lines, a foe's into three. Amber is only for stopped time. Fire is red orange with smoke, storm is sea green. Verve is a blue drop. Nothing music themed: no notes, staves or song sheets. No plain red crescents, no purple orbs, no glow.
