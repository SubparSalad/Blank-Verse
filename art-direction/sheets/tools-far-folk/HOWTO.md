# Far folk kit (performers, wanderers, people from elsewhere)
Imports the townspeople kit; never changes it. Read `../tools-townspeople/HOWTO.md` first, then `far.py` here.

- Install: `sh ../tools-townspeople/setup.sh` (from its own folder), then copy this folder to scratch/w/far.
- `far.py`: regional clothes, cloth patterns, fringes, ribbons. One cast file per group: `cast_perform.py`, `cast_road.py`, `cast_cold.py`, `cast_sand.py`, `cast_peak.py`, `cast_isle.py`.
- `python3 lookf.py cast_cold mother,man 5 scratch/w/out/x.png` shows front, three-quarter, side, back and a step, enlarged and at game size.
- `python3 rowsf.py cast_cold mother "Row name" 4 scratch/w/out/x.png` shows one row's drawings enlarged.
- `python3 makef.py cast_cold mother,man` writes the sheets to scratch/w/out/sheets/. `sh savef.sh cold_country_mother ...` copies finished ones to the project.

## The four invented places (nobody real; keep to these so a person reads as "from there" at a glance)
| Place | The one garment | Colours | Small things |
|---|---|---|---|
| Cold | Rolled-quilt coat, tall round collar, soft ear cap | Dark blue, plum, wine or spruce outside, warm orange lining at every edge | Mittens on a cord, little hand-warmer lamp, white fleece cuffs |
| Desert | The sun sail: a striped shade on two ribs worn on the back. Men and elders may wear it rolled across the back, with a slant-wound head cloth | Bone cloth, clay, mint | Gourds, loose sash, trousers tied at the shin |
| Mountain | The slate cape (felt tiles laid like a roof) and the gable hat (felt folded over a ridge like a small house) | Moss, slate, lichen yellow, rust | Contour lines stitched on everything, wrapped shins |
| Island | The net collar: knotted cord with glass floats | Sea greens, coral, white | Wave-edged bands, bare feet, anklets, shells |

## Limits and lessons
- The renderer shades only the first 512 pieces of a drawing; later ones come out flat and too bright. Nets, tiles and fringes eat pieces fast, so keep the count down.
- A knee needs the whole coat ring round it, not only its middle point (see `rollcoat`).
- Lines under 2 pixels turn to noise. Hands over hair and brass on yellow get lost.

## Done (31 December 2026): 28 people, 1,147 drawings
5 on the road (`cast_road.py`), 4 cold (`cast_cold.py`), 3 mountain (`cast_peak.py`), 4 desert (`cast_sand.py`), 4 island (`cast_isle.py`), and 8 street performers (`cast_perform.py`, 325 drawings). Line-ups in `../townspeople/`: far-places.png, on-the-road.png, performers.png.

| Performer | Body | Own rows |
|---|---|---|
| Juggler | young woman | Three balls, spinning a plate, where did the fourth one go, bonk |
| Puppeteer | big man | Showtime, they argue, they turn on him, puts them to bed |
| Storyteller | old woman | Opens the painted coat, once long ago, the beast, a pause for tea |
| Stilt walker | lean, fair | Good morning upstairs, a sudden gust, a flower from on high, stepping over |
| Tumbler | child | Cartwheel, headstand, meant to do that, takes a bow |
| Conjuror | lean older man | Three cups, scarves without end, the dove, pick a card |
| Strongwoman | big woman | Lifts the barbell, ties a heart in iron, a dainty cup of tea, shows her arm |
| Living statue | man, stone grey | Holds very still, a coin in the bowl, ah-choo, tea break |

No musicians or music acts: the person dropped the music theme.

- A whole drawing can be turned in the plane of the screen (`spin`), for cartwheels and headstands, and lifted onto a block the same way.
- A block or prop that stays with a person goes on a pose flag, so standing and walking do not carry it.

## Next, not started
Nothing is owed on this share's list. Ideas only: a second sailor, a returning pilgrim, a map maker.
