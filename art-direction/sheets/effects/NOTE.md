# Effects

One folder per sheet. Each has `grid.png` (rows and columns of equal cells), `grid.json` (cell size, anchor, times in sixtieths, loop, layer, what it is for), `frames/` and the labelled `sheet_….png`.

Sheets: hits, swings (the heroes' weapon arcs), foe-swings, ground, flying, sound-and-shock, elements, pages-and-light, stopped-time, healing-and-states, field (weather, finds, level up, marks for talk).

Added after those: status-on-body (what a state looks like on the whole figure), spell-marks (the mark cut into the air before a spell), spells-fire-frost-storm, spells-stone-wind-water-light-dusk, and one skill sheet for each hero (skills-caz, skills-severine, skills-zenobia, skills-briska, skills-evariste, skills-torquil).

Spells and skills
- A spell is: the school's casting mark (hold its fourth drawing while the caster speaks), then the spell.
- Skill rows carry the move's game name and Verve cost. Times follow the hit ticks in `game/src/code/data.gd`. Each row's `use` line says where its anchor goes: the hero's feet, the foe, or the middle of the party.
- Hold moves play their own opening, then the stopped time sheet. Spells that chant play their row when the chant ends.
- The casting marks and the look of each spell and skill are new designs, not approved yet.

How to use them
- Put the anchor on the place named in `anchor_is`, or in the row's `use` line. Weapon arcs use the hero's own ground point, so they drop straight onto the hero's drawing; `start_on_drawing` says when to begin.
- `layer`: front is over the figures, behind is behind them, ground lies on the floor. `blend: add` means brighten the floor with it at about 60%.
- Rows named "far side" and "near side" play together, one behind the figure and one in front.
- Weather "tiles" are 128 by 96, centred on the anchor, laid edge to edge.
- Draw at whole pixels, never scaled, turned or faded. To turn something, use the row drawn for that angle. Mirroring is fine.
- Freeze the picture 7 ticks on heavy and last hits only. The foe, its warning and the hero stay readable above effects.
- Heroes' arcs have four lines, foes' three. Amber means stopped time.
- Everything flies and points to the right. Mirror it for foes.
- Nothing here is music themed, and none of it needs today's story. Some `use` lines name foes from the current sheets.
- `NEXT.md` says what is still to draw.
