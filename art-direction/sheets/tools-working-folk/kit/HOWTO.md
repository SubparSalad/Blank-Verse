# Townspeople kit (everyone who never fights)
Built on a copy of the art thread's renderer (`base/`, taken 31 December 2026). The shared tools in `../tools/` are untouched.

- `sh setup.sh` installs it in scratch/w. Then `python3 sheetf.py cast1 gran,lars` writes the sheets to scratch/w/out/sheets/.
- `folk.py`: ten body types (man, lean, big, stout, woman, matron, old man, gran, child, small child), hands, boots, noses, eyes, brows and mouths.
- `parts.py`: hair, hats, beards, skirts, aprons, coats, shawls, scarves, belts. `props.py`: things to hold.
- `moves.py`: poses that fit every body, because hands are given in arm lengths and feet in leg lengths.
- `cast1.py` and on: one entry per person (body, colours, clothes, face) and the rows only they have.
- `look.py`: one pose from several sides, enlarged. `zoom.py`: chosen frames, enlarged. `town.py`: films people in the town painting.
- Frames match Caz's sheet: 160 by 152, feet at 70 across and 136 down, times in sixtieths of a second. Side views face right; mirror them for left.
- Rows for everyone: stand and walk (down, side, up), talk, something they do for a living, and feelings for named people. No battle rows.
