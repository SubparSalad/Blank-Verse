# New foes of forest, mountain and swamp
Read this first if you carry on with these foes. Work carried on the same day (31 December 2026), on the Sonnet model at the person's request. Save to the project folder after each step.

## Finished (each has its own folder in `sheets/`)
| Foe | Place | Script | How it fights |
|---|---|---|---|
| Coneback | forest | coneback.py | Shuts like a pine cone and rolls; tail slap |
| Falsetwig | forest | mantis.py | Hides as a sapling; very fast snatch; leap with both arms |
| Cairn Marmot | mountain | cairn.py | Balances a pile of stones, throws one, or slams the pile |
| Kitetail | mountain | kite.py | Hangs out of reach, swoops low, turns and lashes with its tail |
| Bellows Toad | swamp | toad.py | Tongue, croak, belly flop |
| Marsh Romp | swamp | romp.py | Three otters as one: swings the others like a flail, stacks three high and topples |
| Casque Runner | forest | cass.py | A cassowary: charges behind its helmet; two kicks with the dagger claw |
| Scree Lynx | mountain | lynx.py | Stalks flat, wiggles and pounces; rears and swipes twice |
| Snagjaw | swamp | snap.py | A snapping turtle that sits like a mossy rock and wriggles its tongue; neck snap; heaves up and crashes down |

The person has not judged any of them yet. `sheets/wild-foes-lineup/finished.png` shows all nine side by side (`mk_lineup.py` makes it).

## Next
Wait for the person's view of these nine. If more are wanted: any mammal, bird, reptile or amphibian of forest, mountain or swamp; insects, fungi and plants belong to "Design new cave foes".

## Names
A quick web search (31 December) found no game creature called Casque Runner, Snagjaw or Scree Lynx. Several games have a "Snapjaw", so rename Snagjaw if that is too close. Not a trademark check.

## Not for use
Parasol Heron, in `sheets/not-for-use/`. An umbrella bird is too close to Aknosom from Monster Hunter Rise.

## How to run
`python3 kite.py x` makes a quick look at scratch/s.png. `python3 kite.py` makes the labelled sheet, transparent grid, single drawings, json with hold times, note and clip in `out/` (or set FOE_OUT). `python3 check.py kitetail` looks for empty drawings, drawings that touch the cell's edge and feet far under the ground. `lineup.py` makes the group picture. It needs numpy, scipy, Pillow and ffmpeg, and reads `sheets/tools-foes/` without changing it. Copy both folders to a local disk first, because the shared folder is slow.

## Effects these foes need, on their own layer
Thrown stone and stone chips (Cairn Marmot), croak rings (Bellows Toad), mud spray for the crash and ripples round the lure (Snagjaw), dust and a kick arc (Casque Runner), scree spray and claw arcs (Scree Lynx), dust for the roll, tail slap and belly flop, a swipe arc (Falsetwig), a short wind streak for the swoop and an arc for the tail lash (Kitetail), splash and dust for the flail and the topple (Marsh Romp).

## Learned on the way
- Check a new idea against other games by its design, not only by its name.
- A negative yaw shows the back of a foe that still moves left; yaw past 90 shows the front of one that has turned round.
- A flat creature needs yaw 50 to 65 and a raised chest, or it reads as a line.
- `SN` in wild.py is a frame that draws everything inside it larger or smaller.
