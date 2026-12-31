# Tools for the ruin and haunted foes
Made by the thread "Design new ruin and sea foes" (now ruins, haunted places and old technology). Nothing in `tools-foes` was changed.

## How to run
1. Copy everything in `../tools-foes/` and then everything here into one folder on your own machine.
2. `pip install scipy`
3. `python3 arch.py x` one drawing per row, `a` every drawing, `z 0.0 3.1` chosen drawings enlarged (row.drawing, counted from 0). Pictures go to `/tmp`.
4. `python3 arch.py` makes the sheet, grid, frames, clip and notes in `out/`. Add `ship` to copy them to `sheets/<name>/`.
5. `./shipq.sh "arch.py" "halves.py low"` does several one after another.

## Files
- `ruin.py`: shared parts. Stone, moss, gilt and wax colours, cut stones with joints (`bx`, `block`), leaves (`sprig`), and `drawer` + `run`, which draw all poses side by side in 2 to 17 seconds.
- `arch.py` stray-arch, `jar.py` sour-vintage, `peacock.py` tile-peacock, `halves.py low` lower-half, `halves.py up` upper-half, `chandelier.py` ballroom-sting, `portrait.py` disapproving-portrait, `supper.py` cold-supper, `letters.py` dead-letters, `wheel.py` runaway-wheel, `cock.py` weathercock, `press.py` hot-press, `clock.py` late-hour, `brolly.py` lost-property, `ride.py` one-more-turn.

## Lessons
- A `cone` is rounded at both ends: a short fat one swallows what sits in front of it. Use `disc` for a drum.
- A glow tints whatever is near it, eyes included.
- Turn a face about 25 degrees more toward the viewer than the body, or it sits at the edge.
- A clip needs a Move or Run row by that exact name, and `move` times the row's length must stop short of Caz.
- Keep raised hands in front of or above the head, never across the eyes.

## Second batch, finished 2026-12-31 (not judged yet): runaway-wheel (wheel.py), weathercock (cock.py), hot-press (press.py), late-hour (clock.py), lost-property (brolly.py), one-more-turn (ride.py), well-wisher (well.py), gargle (gargle.py). Picture: eight-new-foes.png.

What comes next, ideas only: Old Squeezebox (pleated bellows that inch along); Upper Half's discus in flight as its own four drawings. Keep them clear of any music theme. Names had no trademark search.
