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

## Added on 31 December, 10:10 UTC
- Checks: `python3 quick.py out slug ...` shows people in colour, grey, black and at half size. `python3 crop4.py out slug:RowName:frame ...` shows single drawings at four times the size. The pictures land in scratch/w/out/.
- Pose keys: `sit=1` keeps long clothes above the floor when someone sits, `open=60` opens a coat for one pose, `bare=1` takes the hat off. Person key: `sidex=.3` carries a staff or pole clear of the face in the side view.
- Someone seated in a long skirt: give `seat` and the stockings the colour of the skirt's front panel, or the knees show through as dots.
- Wide sleeves with a wide cuff hide small hands. Use `hand=1.15` in `bodyx`, or a plain sleeve.
- Things to borrow. cast3: cloak, robe, chair, staff, satchel, map, fan, books. cast4: tray, broom, barrel, fiddle, whip, lantern pole, ladder, kite. cast5: cards, cake, puddle. cast6: throne, sceptre, scroll, trumpet with banner, tabard, goblet, wigs (h_wig, h_tower, h_fullwig), tiara, candles, covered dish, judge's desk and gavel, bench, dice on a barrel.
- Keep a held thing in the far hand (`-1`) at a three-quarter angle, so it does not cover the face.

## Added with families (cast7.py)
- `merge(F, C)` puts a second figure (and its face) into the same scene: see `rider` for a child on shoulders.
- `Fig.stamps` holds extra face drawings; folk.render_fig applies them.
- `baby(F, arm)` draws a swaddled baby in the arms. `bouquet`, `veil`, `rope`, `blocks`, `tinyshirt` are also there.

## cast8.py (gatherings) and cast9.py (everyday people)
- cast8: bridesmaid, best man, lantern bearer, reveller, patient, mourner, town gossip, idler.
- cast9: suitor, sweetheart, hoop child, kite child, beggar, draughts player, bird feeder, bookworm.
- Things to borrow: blanket_ (quilt), plantern, hoop, kite, table and chairw, bird, stack.
- `F.W(x,y,z)` is measured from the hips, not the ground; `G_(F,x,y,z)` is measured from the ground.
- `python3 check.py slug ...` flags clipped or empty drawings and feet that jump. All 75 sheets passed on 31 December.

## cast10.py (young and old)
- noble child, street urchin, veteran, great-grandmother, pipe grandfather, twins, hermit, market shopper.
- Things to borrow: rocker (rocking chair), crutch, pipe with smoke rings, rock, shopbag, melon. `twin` puts two figures side by side in one cell.

## State (31 December, about 12:20 UTC)
Finished and stopped: the coordinator had this thread end after this batch. Not done: rows watched at real speed; named story people (they wait for the new outline); small faults (Fennimore's staff hides a bell from the side, Mirabel's hair could lift more in a jump, the queen's collar looks a little like a veil).

