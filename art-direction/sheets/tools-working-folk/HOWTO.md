# Working townspeople: how these sheets were made
26 people by trade, no names and no plot: carpenter, mason, potter, tailor, glassblower, clock mender, apothecary, healer, clerk, postal carrier, chimney sweep, cobbler, miller, miner, farmer, shipwright, beekeeper, flower seller, weaver, barber, cooper, rope maker, bookbinder, candle maker, gravedigger, dyer. Group picture: `../working-folk/working-folk.png`.

Same method as `../tools-townspeople/HOWTO.md`: a posed 3D model rendered to small pixels, a new drawing for every pose, held. Nothing slides. Cell 160 x 152, feet at (70,136). Free, all our own designs, not judged by the person yet.

## Rebuild
1. `cd kit && sh setup.sh` (`kit/` is the exact copy of the townspeople kit used here, unchanged).
2. `mkdir -p scratch/w/wf && cp ../*.py scratch/w/wf && cd scratch/w/wf`
3. `python3 wsheet.py makers carpenter,mason` draws sheets into scratch/w/out/sheets/ (about 8 seconds each) and prints EDGE if a drawing touches the cell border.
4. `python3 look.py land miner 5` shows four sides enlarged. `python3 zoom.py out 4 "miner:Swings"` enlarges rows.

## Files
- `makers.py`: carpenter, mason, potter, tailor, glassblower, clock mender, and shared props (bench, stool, wall, wheel, chips).
- `services.py`: apothecary, healer, clerk, postal carrier, chimney sweep, cobbler. Builds on makers.py.
- `land.py`: miller, miner, farmer, shipwright, beekeeper, flower seller. Builds on services.py.
- `trades.py`: weaver, barber, cooper, rope maker. Builds on land.py.
- `trades2.py`: bookbinder, candle maker, gravedigger, dyer. Builds on trades.py.
- `motion.py`: `python3 motion.py miner farmer` lists places where the feet or head jump between drawings.

## Weak spots
- Rows were checked as still drawings, small and enlarged, and by measuring jumps (`motion.py`). They have not been watched as moving pictures.
- Beekeeper: the face behind the veil is small and simple.
- Miller: the hand on the sack sits close to his face from the side.
- Weaver: in "Works the loom" the loom hides her hands in part.
- Bookbinder: the stack of books covers her mouth (kept, it is the joke).
- `motion.py` still lists the clerk's "Oh no", the sweep's "Rooftop dance" and the farmer's "Prize turnip". Those are meant: dropped papers, a dance, a turnip coming out of the ground.

## Ideas not drawn
Wheelwright, tanner, basket maker, saddler, fishmonger, greengrocer, water carrier, rat catcher, street sweeper, librarian, toy maker, mapmaker. Nothing music-themed (the person, 2026-12-31).
