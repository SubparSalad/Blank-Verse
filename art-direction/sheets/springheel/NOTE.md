# Springheel
- `springheel_sheet.png` labelled sheet, twice game size (big bosses at game size). `springheel_grid.png` transparent grid, one row per action. `frames/` single drawings. `springheel.json` cell size, ground point, rows and hold times. `springheel_moving.mp4` game-speed clip on a stand-in stage.
- Faces left, as foes do in battle, lit from the upper left like Caz. Do not mirror the picture for the other side: ask for a right-facing render, the model can do it.
- One 3D model, posed afresh for each of the 27 drawings. Same light, scale and outline as Caz. No credits spent.


## How it fights
- A small jumper that comes in threes. It sits on its own coiled tail and waits.
- **Kick (Attack 1):** the coil winds down, then it springs in feet first.
- **Drop (Attack 2):** looks straight up, then leaps off the top of the screen. After the first drawing of `Attack 2` the game moves it out of sight, shows a mark where it will land, and brings it down on the second drawing.
- **The opening:** hit it while the spring is wound or right after it lands. Staggered, the spring has sprung and it cannot jump.
- Holding one in time breaks the rhythm of the three.

## Effects it needs, on their own layer (for "Draw battle effects")
- A puff of sand when it takes off and a bigger one when it lands.
- A shadow or ring marking where it will come down.
- Speed lines on the kick.
