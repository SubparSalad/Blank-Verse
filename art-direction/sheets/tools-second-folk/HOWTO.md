# Second versions of the common townspeople
Same trade, somebody else: another face, build, age, skin, hair, clothes and head shape, and one habit of their own. Built on `../tools-townspeople/`, which stays unchanged.

**To run:** `sh setup.sh` in `../tools-townspeople/`, copy this folder to `scratch/w/second`, then
- `python3 run.py second3 look` shows everyone in the file from the front, side, back and talking (seconds)
- `python3 run.py second3 cook-2` draws that sheet to `scratch/w/out/sheets/` (about 20 seconds each; several can run at once with `OMP_NUM_THREADS=1`)
- `python3 one.py second3 'cook-2:Perfect:0'` draws single poses, enlarged
- `python3 relabel.py second1` rewrites the labels only
- `python3 check.py` checks every saved sheet (cut-off drawings, held drawings that do not change, walk feet off the floor line)
- `python3 pairs.py` remakes `../townspeople/second-versions-all.png`

**Finished (31 December 2026): all sixteen, 664 drawings.** Sheets are in `../<name>-2/`. Code: `second1.py` (innkeeper, baker, smith, fisher), `second2.py` (guard, merchant, scholar, traveller), `second3.py` (dock worker, maid, cook, milkmaid), `second4.py` (elder woman, elder man, boy, girl).

**Checked:** the sheets and many enlarged drawings were looked at, and `check.py` passes. The rows have not been watched in motion. Each sheet's "Still rough" line names its weakest point. The person has not judged any of them.

## Who they are
| Who | The second one | Habit |
|---|---|---|
| innkeeper-2, baker-2, smith-2, fisher-2 | first four, see their sheets and `second1.py` | |
| guard-2 | tall lean young woman, open helmet, spear and round shield | too keen: salutes everyone, drops the spear |
| merchant-2 | lean man, black topknot, indigo coat full of pockets | opens the coat to show the goods |
| scholar-2 | short round old woman, white hair with pencils in it, violet robe | writes on her sleeve |
| traveller-2 | sturdy woman, tall tied hair, striped poncho | a stone in her boot |
| dock-worker-2 | strong woman, gold bandana, teal shirt, brown overalls | flips her cargo hook; a keg under each arm |
| maid-2 | small stout woman of 45, white kerchief, moss green dress, feather duster | runs a finger along things |
| cook-2 | small wiry older woman, spoons through her topknot, tomato red dress | salt from a great height |
| milkmaid-2 | broad woman of 40, short dark curls, straw hat, rose dress | milk on her head; milk moustache |
| elder-woman-2 | tall and straight, silver hair piled high, plum dress, saffron shawl | ear trumpet; dances when alone; gives out sweets |
| elder-man-2 | short and round, bobble hat, moustache, zigzag jumper, slippers | the one that got away; a sneeze that takes his hat off |
| boy-2 | freckled, ginger, green jumper, scarf too long | a frog in his pocket |
| girl-2 | chestnut hair in a sprout, red dungarees, striped shirt | a hobby horse everywhere |
