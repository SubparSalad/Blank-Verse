# What comes next for the cave foes
Finished: Plumb Spider, Weeping Inkcap, Cart Cricket, Stonewake, Welcome Lily, Geode Roller, Bat Garland, Lacemould (sheets in sheets/<name>/, line-up in sheets/cave-foes-lineup/lineup-2.png). None judged by the person yet. All are Claude's picks.

Next, in this order (ideas only, nothing drawn)
1. The Handful: an ant swarm that forms shapes.
2. Offered by "Design new wilderness foes": a star-nosed digger with big pink hands that tunnels under the fight and pops up behind, and a long-legged harvestman with a tiny body high overhead that stabs down with its feet.

Keep insects clear of the Falsetwig (stick mantis) outline, and flyers clear of Eavesdrop (the big bat with a roof). Rebuild the line-up with `python3 lineup.py` after each new foe.

Lessons: small flying things need big heads and eyes to read at game size (the Garland went from six to four bats). Parts put in one group (`g=n.grp()` with a k of 2 or more) run together into slime (see `mould.py`).
