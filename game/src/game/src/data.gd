extends RefCounted
# Tables: heroes, Flourishes, foes, things to buy, wear and cook.
const HEROES := {
	"caz":
		{"name": "Caz", "full": "Cazimir Hallowmast", "graver": "Galliard", "wpn": "axe", "rng": 44, "order": "attack", "armor": "yardcoat", "grow": [1.05, 1.05, 1.0, .85, 1.0], "touch": "Let Go", "fl": ["split", "stop", "swing", "cast", "torch", "keel", "hands", "home"]},
	"sev":
		{"name": "Severine", "full": "Severine Valcroft", "graver": "Ottoline", "wpn": "spear", "rng": 62, "order": "attack", "armor": "uniform", "grow": [.98, 1.0, 1.08, .95, 1.05], "touch": "Shift", "fl": ["lunge", "stand", "rank", "getup", "gallop", "charge"]},
	"zen":
		{"name": "Zenobia", "full": "Zenobia Quaverley", "graver": "Fennimore", "wpn": "staff", "rng": 38, "order": "support", "armor": "bigcoat", "grow": [.8, .7, .85, 1.3, .85], "touch": "Weave", "fl": ["knee", "hush", "kettle", "hands2", "counted", "table", "versions"]},
	"bri":
		{"name": "Briska", "full": "Briska Mudd", "graver": "Pell and Mell", "wpn": "dagger", "rng": 34, "order": "attack", "armor": "ropevest", "grow": [.86, .9, .85, .95, 1.3], "touch": "Pocket", "fl": ["quick", "off", "cross", "rope", "smoke", "bell"]},
	"eva":
		{"name": "Evariste", "full": "Prince Evariste", "graver": "Dagmara", "wpn": "hammer", "rng": 48, "order": "defend", "armor": "halfcape", "grow": [1.25, 1.12, 1.2, .8, .75], "touch": "Turn", "fl": ["tap", "tools", "wall", "bend0", "square", "bend"]},
	"tor": {"name": "Torquil", "full": "Torquil Ravenel", "graver": "Celandine", "wpn": "bow", "rng": 170, "order": "loadup", "armor": "huntcoat", "grow": [.92, 1.02, .9, 1.05, 1.0], "touch": "Pin", "fl": ["pair", "breath", "forgive", "rain", "grace", "elodie"]}}
const BOND := ["Strangers", "Acquainted", "Company", "Friends", "Old Friends"]
const BOND_AT := [30, 80, 150, 240]
# kind: hit, hold, shot, area, heal, wall, raise, plant, call, sigh (holds all then lets go), buff
const FL := {
	"split":
		{"name": "Hullsplitter", "cost": 15, "kind": "hit", "w": 14, "len": 38, "hits": [[15, 0, 58, 2.1, 5, 0]], "p": [[0, "a1"], [11, "a2"], [15, "a3"]], "step": 2.2, "d": "A heavy overhead chop."},
	"stop":
		{"name": "Dead Stop", "cost": 25, "kind": "hold", "flag": "canhold", "w": 10, "len": 28, "hits": [[12, -10, 66, .2, 0, 0]], "p": [[0, "c1"], [10, "c2"]], "step": 2.6, "d": "Stops one foe in the middle of whatever it was doing."},
	"swing":
		{"name": "Crane Swing", "cost": 20, "lv": 6, "kind": "hit", "w": 12, "len": 48, "hits": [[13, -60, 60, .8, -4, 0], [22, -60, 60, .8, -4, 0], [31, -60, 60, 1.1, -3, 3]], "p": [[0, "c1"], [12, "c2"], [18, "b1"], [23, "c2"], [30, "b2"]], "d": "A spinning sweep that drags foes into one heap."},
	"cast":
		{"name": "Cast Off", "cost": 18, "lv": 10, "bond": 2, "kind": "shot", "spr": "axe", "w": 14, "len": 54, "pow": .9, "pierce": 1, "back": 1, "p": [[0, "a1"], [12, "c2"]], "say": "WAAAAAAGH!", "d": "Throws the axe and catches it. Galliard screams the whole way."},
	"torch":
		{"name": "Cutting Torch", "cost": 25, "lv": 16, "kind": "hit", "el": "fire", "w": 10, "len": 44, "hits": [[11, 0, 52, 1.0, 1, 4], [20, 0, 56, 1.5, 2, 5]], "p": [[0, "b1"], [10, "b2"], [28, "fall"]], "jump": 4.5, "d": "A rising strike, white hot."},
	"keel":
		{"name": "Keelpost", "cost": 25, "lv": 22, "bond": 3, "kind": "plant", "w": 18, "len": 36, "p": [[0, "a1"], [16, "a3"]], "d": "Plants the axe. Foes cannot pass for four seconds."},
	"hands":
		{"name": "All Hands", "cost": 30, "lv": 30, "bond": 4, "kind": "call", "w": 12, "len": 34, "p": [[0, "cast1"]], "d": "A yard whistle. Every friend goes for your target at once."},
	"home":
		{"name": "Bring Them Home", "cost": 100, "bond": 5, "kind": "sig", "w": 30, "len": 120, "pow": 7.5, "p": [[0, "cast0"], [20, "cast1"], [80, "a1"], [95, "a3"]], "d": "Holds every foe, then lets them all go."},
	"lunge":
		{"name": "Good Posture", "cost": 15, "kind": "hit", "w": 10, "len": 34, "hits": [[12, 10, 92, 1.9, 6, 0]], "p": [[0, "a1"], [9, "a2"], [12, "a3"]], "step": 3.4, "d": "A long, correct thrust."},
	"stand":
		{"name": "Stand Fast", "cost": 25, "kind": "hold", "w": 12, "len": 30, "hits": [[14, 0, 88, .2, 0, 0]], "p": [[0, "b1"], [12, "a3"]], "step": 2, "d": "Orders one foe to stop. It does."},
	"rank":
		{"name": "Close Ranks", "cost": 20, "lv": 8, "kind": "hit", "w": 10, "len": 46, "hits": [[12, 0, 80, .7, 2, 0], [20, 0, 80, .7, 2, 0], [28, 0, 84, 1.2, 7, 1]], "p": [[0, "a1"], [11, "a3"], [16, "a2"], [19, "a3"], [24, "a2"], [27, "a3"]], "d": "Three thrusts that push a line back."},
	"getup":
		{"name": "Get Up, My Dear", "cost": 40, "lv": 12, "kind": "raise", "chant": 80, "len": 100, "say": "Get up, my dear. We are not finished yet.", "p": [[0, "cast0"], [78, "cast1"]], "d": "A Verse. Brings back a fallen friend."},
	"gallop":
		{"name": "Cavalry Manners", "cost": 28, "lv": 20, "bond": 2, "kind": "hit", "w": 8, "len": 46, "hits": [[10, -10, 70, .9, 3, 2], [18, -10, 70, .9, 3, 2], [26, -10, 74, 1.3, 6, 3]], "p": [[0, "run0"], [9, "a3"]], "step": 5.2, "d": "Straight through, with an apology to follow."},
	"charge":
		{"name": "The Charge Nobody Ordered", "cost": 100, "bond": 5, "kind": "sig", "w": 26, "len": 110, "pow": 7.2, "p": [[0, "cast1"], [30, "run0"], [70, "a3"]], "d": "Ottoline remembers a field. So does everyone in it."},
	"knee":
		{"name": "Let Me See That Knee", "cost": 20, "kind": "heal", "chant": 55, "len": 72, "pow": 2.6, "say": "Come in, sit down, and let me see that knee.", "p": [[0, "cast0"], [53, "cast1"]], "d": "A Verse. Heals one friend."},
	"hush":
		{"name": "Hush Now", "cost": 25, "kind": "hold", "w": 16, "len": 36, "rng": 190, "p": [[0, "cast0"], [15, "cast1"]], "d": "Hushes one foe, even far away."},
	"kettle":
		{"name": "The Kettle Sang", "cost": 22, "lv": 6, "kind": "area", "el": "fire", "chant": 60, "len": 78, "pow": 2.3, "one": 1, "say": "The kettle sang before the house burned down.", "p": [[0, "cast0"], [58, "cast1"]], "d": "A Verse. Fire on one foe."},
	"hands2":
		{"name": "Small Hands", "cost": 25, "lv": 9, "kind": "area", "el": "frost", "chant": 65, "len": 82, "pow": 1.5, "say": "Small hands can hold the door against the snow.", "p": [[0, "cast0"], [63, "cast1"]], "d": "A Verse. Frost across the front."},
	"counted":
		{"name": "I Counted One", "cost": 30, "lv": 15, "bond": 2, "kind": "area", "el": "storm", "chant": 75, "len": 94, "pow": 2.2, "say": "I counted one. I never got to two.", "p": [[0, "cast0"], [73, "cast1"]], "d": "A Verse. Storm from above, on everyone."},
	"table":
		{"name": "Everybody Sit", "cost": 40, "lv": 22, "bond": 3, "kind": "heal", "all": 1, "chant": 90, "len": 108, "pow": 2.0, "say": "There’s soup for eight. I only counted six.", "p": [[0, "cast0"], [88, "cast1"]], "d": "A Verse. Heals the whole party."},
	"versions":
		{"name": "Sixty-Four Versions", "cost": 100, "bond": 5, "kind": "sig", "el": "storm", "w": 40, "len": 120, "pow": 7.0, "p": [[0, "cast0"], [38, "cast1"]], "d": "Every version of the song, all at once."},
	"quick":
		{"name": "Both Pockets", "cost": 12, "kind": "hit", "w": 6, "len": 32, "hits": [[7, 0, 44, .6, 1, 0], [12, 0, 44, .6, 1, 0], [18, 0, 48, .9, 4, 1]], "p": [[0, "a1"], [6, "a3"], [11, "c2"], [17, "b2"]], "step": 2.6, "d": "Three cuts and a step back."},
	"off":
		{"name": "Hands Off", "cost": 25, "kind": "hold", "w": 6, "len": 24, "hits": [[8, -10, 50, .2, 0, 0]], "p": [[0, "c1"], [7, "c2"]], "step": 4.2, "d": "Touches one foe where it least expects."},
	"cross":
		{"name": "Family Argument", "cost": 20, "lv": 8, "kind": "hit", "w": 6, "len": 48, "hits": [[8, 0, 46, .5, 0, 0], [14, 0, 46, .5, 0, 0], [20, 0, 46, .5, 0, 0], [26, 0, 46, .5, 0, 0], [34, 0, 52, 1.3, 5, 3]], "p": [[0, "c1"], [7, "c2"], [13, "a3"], [19, "c2"], [25, "a3"], [32, "b2"]], "step": 1.5, "d": "Pell, then Mell, then Pell, then Mell."},
	"rope":
		{"name": "Rope Trick", "cost": 18, "lv": 13, "kind": "shot", "spr": "knife", "w": 9, "len": 30, "pow": .8, "n": 3, "p": [[0, "c1"], [8, "a3"]], "d": "Three small knives on one long string."},
	"smoke":
		{"name": "Not Here", "cost": 20, "lv": 19, "bond": 2, "kind": "buff", "w": 8, "len": 24, "p": [[0, "back"]], "d": "Smoke. Nobody in the party can be hit for two seconds."},
	"bell":
		{"name": "Out Before the Bell", "cost": 100, "bond": 5, "kind": "sig", "w": 16, "len": 110, "pow": 7.2, "p": [[0, "back"], [20, "c2"], [40, "a3"], [60, "c2"], [80, "b2"]], "d": "She is already gone."},
	"tap":
		{"name": "Good Wall", "cost": 18, "kind": "hit", "el": "stone", "w": 20, "len": 48, "hits": [[22, 0, 62, 2.6, 6, 0]], "p": [[0, "a1"], [17, "a2"], [21, "a3"]], "step": 1.6, "d": "Slow. Worth it. Breaks a guard."},
	"tools":
		{"name": "Down Tools", "cost": 25, "kind": "hold", "w": 18, "len": 38, "hits": [[20, -20, 74, .2, 0, 0]], "p": [[0, "a1"], [18, "a3"]], "step": 1.4, "d": "Everybody stops for tea. One foe, anyway."},
	"wall":
		{"name": "Meant to Stay", "cost": 25, "lv": 14, "kind": "wall", "chant": 45, "len": 64, "say": "Whoever built this meant for it to stay.", "p": [[0, "cast0"], [43, "a3"]], "d": "A Verse. A stone wall that halves all harm for a while."},
	"bend0":
		{"name": "Plumb Line", "cost": 24, "lv": 18, "kind": "hit", "el": "stone", "w": 16, "len": 52, "hits": [[18, -70, 80, 1.2, 4, 4], [30, -80, 90, 1.2, 4, 3]], "p": [[0, "b2"], [16, "a3"], [26, "b2"], [30, "a3"]], "d": "Hits the floor. The floor passes it on."},
	"square":
		{"name": "Foundation", "cost": 28, "lv": 24, "bond": 2, "kind": "heal", "all": 1, "chant": 50, "len": 70, "pow": 1.1, "guard": 1, "say": "Put down the roof. You’re in the way of the light.", "p": [[0, "cast0"], [48, "cast1"]], "d": "A Verse. Steadies everyone and mends a little."},
	"bend":
		{"name": "Bend Your Knees", "cost": 100, "bond": 5, "kind": "sig", "el": "stone", "w": 40, "len": 120, "pow": 7.8, "p": [[0, "b1"], [38, "a1"], [60, "a3"]], "d": "He lifts it properly. Once."},
	"pair":
		{"name": "Two, to Be Sure", "cost": 14, "kind": "shot", "spr": "arrow", "w": 16, "len": 40, "pow": 1.0, "n": 2, "p": [[0, "a1"], [8, "a2"], [15, "a3"]], "d": "Two arrows, one breath apart."},
	"breath":
		{"name": "One Breath", "cost": 25, "kind": "hold", "w": 20, "len": 40, "rng": 330, "p": [[0, "a1"], [10, "a2"], [19, "a3"]], "d": "Stops one foe from any distance."},
	"forgive":
		{"name": "Forgive the Arrow", "cost": 30, "lv": 24, "kind": "area", "one": 1, "chant": 60, "len": 80, "pow": 3.0, "say": "Forgive the arrow. It was only told.", "p": [[0, "a2"], [58, "a3"]], "d": "A Verse. One heavy shot that cannot miss."},
	"rain":
		{"name": "Weather Report", "cost": 28, "lv": 28, "kind": "area", "chant": 40, "len": 64, "pow": 1.7, "p": [[0, "b1"], [38, "b2"]], "d": "Dry, with arrows later."},
	"grace":
		{"name": "Grace Before Meals", "cost": 30, "lv": 32, "bond": 2, "kind": "heal", "all": 1, "chant": 80, "len": 100, "pow": 1.5, "say": "For what is coming, let us not be late.", "p": [[0, "cast0"], [78, "cast1"]], "d": "A Verse. Heals the whole party."},
	"elodie": {"name": "Letters to Elodie", "cost": 100, "bond": 5, "kind": "sig", "w": 30, "len": 120, "pow": 7.4, "p": [[0, "a1"], [20, "a2"], [28, "a3"], [50, "a2"], [58, "a3"]], "d": "Every one he never sent."}}
# foe moves: w(ind), len, hits [t,x0,x1,pow,kb,up], shot, r(ange), tag
const MV := {
	"claw":
		{"w": 26, "len": 56, "hits": [[28, 0, 48, .9, 3, 0]], "r": 44}, "bite": {"w": 22, "len": 50, "hits": [[24, 0, 50, .8, 2, 0]], "r": 46, "step": 1.8},
	"rush":
		{"w": 34, "len": 84, "hits": [[36, -10, 44, .9, 5, 1], [48, -10, 44, .5, 5, 1]], "r": 150, "step": 4.4, "line": 1}, "horn": {"w": 30, "len": 70, "hits": [[33, 0, 56, 1.2, 7, 3]], "r": 90, "step": 3.0},
	"dive":
		{"w": 28, "len": 72, "hits": [[32, -20, 40, .8, 2, 0], [42, -20, 40, .5, 2, 0]], "r": 130, "step": 3.6, "low": 1}, "dust": {"w": 36, "len": 74, "hits": [[40, -50, 60, .5, 0, 0]], "r": 60, "el": "storm", "st": "shaken"},
	"club":
		{"w": 52, "len": 104, "hits": [[56, 4, 78, 1.7, 8, 3]], "r": 66, "big": 1}, "stomp": {"w": 44, "len": 92, "hits": [[48, -60, 66, 1.3, 5, 4]], "r": 60, "big": 1},
	"heat":
		{"w": 40, "len": 90, "hits": [[44, 0, 90, .7, 1, 0], [54, 0, 96, .7, 1, 0]], "r": 80, "el": "fire", "st": "burn"}, "bolt": {"w": 38, "len": 66, "shot": "bolt", "pow": 1.0, "r": 260, "line": 1},
	"ring":
		{"w": 60, "len": 96, "hits": [[62, -110, 110, .5, 3, 0]], "r": 110, "ring": 1}, "toll": {"w": 40, "len": 80, "hits": [[44, -40, 56, 1.1, 6, 2]], "r": 52},
	"spit":
		{"w": 34, "len": 64, "shot": "drop", "pow": .8, "r": 230, "el": "frost", "st": "slow", "line": 1}, "sting": {"w": 30, "len": 70, "hits": [[34, -40, 44, .8, 1, 0]], "r": 46, "el": "storm", "st": "shaken"},
	"flail":
		{"w": 24, "len": 66, "hits": [[26, 0, 46, .5, 1, 0], [34, 0, 46, .5, 1, 0], [42, 0, 52, .7, 4, 1]], "r": 44}, "lie": {"w": 40, "len": 80, "hits": [[44, -30, 60, .9, 2, 0]], "r": 60, "st": "skip"},
	"pillow":
		{"w": 34, "len": 72, "hits": [[38, 0, 60, .8, 6, 0]], "r": 56, "st": "quiet"}, "thrust": {"w": 24, "len": 54, "hits": [[27, 0, 74, 1.0, 4, 0]], "r": 68, "line": 1},
	"thrust3":
		{"w": 28, "len": 92, "hits": [[30, 0, 84, .7, 2, 0], [44, 0, 84, .7, 2, 0], [60, 0, 90, 1.1, 7, 1]], "r": 78, "step": .9, "line": 1}, "steam": {"w": 46, "len": 96, "hits": [[50, -30, 96, .6, 2, 0], [60, -30, 104, .6, 2, 0], [70, -30, 110, .6, 3, 0]], "r": 90, "st": "burn", "line": 1, "big": 1},
	"chop":
		{"w": 28, "len": 60, "hits": [[31, 0, 58, 1.2, 5, 1]], "r": 54}, "arrow": {"w": 34, "len": 60, "shot": "arrow", "pow": .9, "r": 300, "line": 1}, "stab": {"w": 16, "len": 40, "hits": [[18, 0, 42, .7, 2, 0]], "r": 38, "step": 2.4},
	"lever":
		{"w": 150, "len": 170, "hits": [], "r": 9999, "lever": 1}, "fist": {"w": 22, "len": 60, "hits": [[24, 0, 50, .7, 2, 0], [36, 0, 54, 1.0, 6, 2]], "r": 48, "step": 1.6},
	"hook":
		{"w": 40, "len": 86, "hits": [[44, -30, 92, 1.3, 7, 3]], "r": 84, "big": 1}, "walk3": {"w": 20, "len": 90, "hits": [[24, -30, 40, .8, 5, 2], [44, -30, 40, .8, 5, 2], [64, -30, 40, .8, 5, 2]], "r": 220, "step": 3.0},
	"seat":
		{"w": 50, "len": 80, "hits": [[54, -20, 80, .2, 0, 0]], "r": 76, "seat": 1, "big": 1}, "toast": {"w": 44, "len": 92, "hits": [[48, 0, 94, 1.3, 6, 2]], "r": 84, "big": 1}, "speech": {"w": 70, "len": 110, "hits": [[74, -170, 170, .6, 2, 0]], "r": 170, "ring": 1},
	"hang":
		{"w": 26, "len": 46, "hang": 1, "r": 400}, "volley": {"w": 40, "len": 70, "volley": 1, "r": 400}, "pinshot": {"w": 40, "len": 66, "shot": "arrow", "pow": 1.4, "r": 320, "line": 1}, "kick": {"w": 14, "len": 40, "hits": [[16, 0, 44, .7, 9, 1]], "r": 40},
	"leap":
		{"w": 40, "len": 130, "hits": [[62, -50, 50, 1.2, 6, 3], [84, -50, 50, 1.2, 6, 3], [106, -50, 60, 1.5, 7, 3]], "r": 400, "step": 4.6, "leap": 1, "big": 1}, "brinespit": {"w": 40, "len": 80, "shot": "drop", "n": 3, "pow": .8, "r": 330, "el": "frost", "st": "slow", "line": 1}, "tail": {"w": 34, "len": 76, "hits": [[38, -60, 84, 1.2, 9, 3]], "r": 74},
	"tuck":
		{"w": 44, "len": 92, "hits": [[48, 0, 90, 1.0, 3, 0]], "r": 80, "st": "quiet", "big": 1}, "quiet": {"w": 80, "len": 120, "hits": [[84, -400, 400, .3, 0, 0]], "r": 400, "st": "quiet"}, "spoon": {"w": 36, "len": 84, "hits": [[40, 0, 86, 1.2, 6, 2], [58, 0, 86, .9, 6, 2]], "r": 78},
	"step":
		{"w": 60, "len": 120, "hits": [[64, -80, 100, 1.9, 9, 5]], "r": 96, "big": 1}, "gun": {"w": 44, "len": 80, "shot": "shell", "n": 2, "pow": 1.0, "r": 400, "el": "fire", "line": 1}, "order": {"w": 50, "len": 80, "hits": [], "r": 400, "cheer": 1},
	"sword":
		{"w": 24, "len": 60, "hits": [[27, 0, 56, 1.0, 4, 1]], "r": 52}, "sword3": {"w": 26, "len": 96, "hits": [[28, 0, 60, .8, 1, 0], [44, 0, 60, .8, 1, 0], [62, 0, 66, 1.2, 7, 2]], "r": 56, "step": 1.2}, "leak": {"w": 60, "len": 100, "leak": 1, "r": 400},
	"split": {"w": 24, "len": 60, "hits": [[27, 0, 62, 1.5, 6, 1]], "r": 56, "step": 2.0}, "swing": {"w": 22, "len": 72, "hits": [[24, -64, 64, .7, -3, 0], [36, -64, 64, .7, -3, 0], [48, -64, 64, 1.0, 5, 2]], "r": 58}, "castoff": {"w": 24, "len": 66, "shot": "axe", "pow": 1.1, "r": 360, "line": 1}, "freeze": {"w": 40, "len": 70, "freeze": 1, "r": 400}}
# look, level, health x, attack x, speed, size w,h, moves
const FOE := {
	"crab":
		{"name": "Skip Crab", "look": "crab", "lv": 1, "hp": .55, "atk": .8, "sp": .8, "w": 22, "h": 30, "mv": ["claw"], "skip": 1, "cash": 8, "drop": "bread"},
	"crane":
		{"name": "The Crane", "look": "crane", "lv": 2, "hp": 4.2, "atk": .95, "sp": 1.0, "w": 34, "h": 100, "mv": ["hook", "walk3", "stomp"], "boss": 1, "cash": 60, "poise": 1},
	"dog":
		{"name": "Skip Dog", "look": "dog", "lv": 2, "hp": .8, "atk": .9, "sp": 1.5, "w": 24, "h": 32, "mv": ["bite", "rush"], "skip": 1, "cash": 10, "drop": "bread"},
	"gull":
		{"name": "Wreck Gull", "look": "gull", "lv": 2, "hp": .55, "atk": .8, "sp": 1.4, "w": 18, "h": 30, "fly": 34, "mv": ["dive"], "cash": 9, "drop": "tea"},
	"goat":
		{"name": "Hill Goat", "look": "goat", "lv": 3, "hp": .95, "atk": 1.0, "sp": 1.2, "w": 24, "h": 34, "mv": ["horn", "rush"], "cash": 12, "drop": "cheese"},
	"moth":
		{"name": "Lamp Moth", "look": "moth", "lv": 4, "hp": .65, "atk": .9, "sp": 1.2, "w": 20, "h": 30, "fly": 40, "mv": ["dust", "dive"], "cash": 14, "drop": "oil"},
	"walker":
		{"name": "Lamp Walker", "look": "walker", "lv": 4, "hp": 1.1, "atk": 1.0, "sp": .8, "w": 26, "h": 46, "mv": ["stomp", "bolt"], "cash": 16, "drop": "oil", "metal": 1},
	"sentry":
		{"name": "Lamp Sentry", "look": "sentry", "lv": 5, "hp": 1.7, "atk": 1.25, "sp": .6, "w": 30, "h": 74, "mv": ["club"], "cash": 24, "drop": "plaster", "metal": 1, "poise": 1},
	"brask":
		{"name": "Captain Brask", "look": "brask", "lv": 4, "hp": 7.6, "atk": .56, "sp": 1.1, "w": 22, "h": 66, "mv": ["thrust3", "steam", "thrust"], "boss": 1, "cash": 250, "poise": 1},
	"wolf":
		{"name": "Stone Wolf", "look": "wolf", "lv": 7, "hp": 1.0, "atk": 1.05, "sp": 1.6, "w": 26, "h": 36, "mv": ["bite", "rush"], "cash": 22, "drop": "cheese"},
	"boar":
		{"name": "Tusker", "look": "boar", "lv": 8, "hp": 1.4, "atk": 1.15, "sp": 1.1, "w": 28, "h": 38, "mv": ["horn", "rush"], "cash": 26, "drop": "pie"},
	"crow":
		{"name": "Rook of Kessel", "look": "crow", "lv": 7, "hp": .7, "atk": 1.0, "sp": 1.5, "w": 18, "h": 30, "fly": 36, "mv": ["dive"], "cash": 20, "drop": "tea"},
	"bell":
		{"name": "Handbell", "look": "bell", "lv": 8, "hp": 1.1, "atk": 1.0, "sp": .8, "w": 24, "h": 48, "mv": ["ring", "toll"], "cash": 28, "drop": "oil", "metal": 1},
	"straw":
		{"name": "Somebody’s Coat", "look": "straw", "lv": 9, "hp": 1.0, "atk": 1.05, "sp": 1.0, "w": 20, "h": 60, "mv": ["flail", "lie"], "skip": 1, "cash": 28, "drop": "plaster"},
	"toast":
		{"name": "The Grand Toastmaster", "look": "toast", "lv": 10, "hp": 7, "atk": .95, "sp": .7, "w": 34, "h": 110, "mv": ["toast", "seat", "speech"], "boss": 1, "cash": 420, "poise": 1, "metal": 1},
	"late":
		{"name": "Late Lampman", "look": "late", "lv": 11, "hp": 1.1, "atk": 1.05, "sp": 1.1, "w": 18, "h": 60, "mv": ["thrust", "thrust3"], "late": 1, "cash": 34, "drop": "bread"},
	"lateb":
		{"name": "Late Boarder", "look": "lateb", "lv": 13, "hp": 1.3, "atk": 1.15, "sp": 1.0, "w": 18, "h": 60, "mv": ["chop"], "late": 1, "cash": 40, "drop": "pie"},
	"bellb":
		{"name": "Low Bell", "look": "bellb", "lv": 14, "hp": 1.4, "atk": 1.1, "sp": .8, "w": 26, "h": 54, "mv": ["ring", "toll"], "cash": 44, "drop": "oil", "metal": 1},
	"torb":
		{"name": "Torquil Ravenel", "look": "torb", "lv": 16, "hp": 12, "atk": .95, "sp": 1.4, "w": 18, "h": 70, "mv": ["hang", "hang", "volley", "pinshot", "kick"], "boss": 1, "cash": 500, "poise": 1},
	"pike":
		{"name": "Wave Pike", "look": "pike", "lv": 18, "hp": .95, "atk": 1.1, "sp": 1.5, "w": 24, "h": 30, "fly": 24, "mv": ["dive", "bite"], "cash": 48, "drop": "tea"},
	"jelly":
		{"name": "Slow Jelly", "look": "jelly", "lv": 18, "hp": 1.1, "atk": 1.05, "sp": .6, "w": 24, "h": 40, "fly": 26, "mv": ["sting"], "cash": 50, "drop": "plaster"},
	"crabb":
		{"name": "Tide Crab", "look": "crabb", "lv": 17, "hp": 1.3, "atk": 1.1, "sp": .8, "w": 26, "h": 34, "mv": ["claw", "spit"], "cash": 48, "drop": "pie"},
	"eel":
		{"name": "Rope Eel", "look": "eel", "lv": 20, "hp": 1.2, "atk": 1.15, "sp": 1.4, "w": 26, "h": 34, "fly": 20, "mv": ["dive", "sting"], "cash": 56, "drop": "oil"},
	"brine":
		{"name": "Mother Brine", "look": "brine", "lv": 22, "hp": 6.8, "atk": .68, "sp": 1.0, "w": 58, "h": 70, "mv": ["leap", "brinespit", "tail"], "boss": 1, "cash": 700, "poise": 1},
	"kar":
		{"name": "Karstholm Guard", "look": "kar", "lv": 25, "hp": 1.1, "atk": 1.05, "sp": 1.1, "w": 18, "h": 60, "mv": ["thrust", "thrust3"], "man": 1, "cash": 60, "drop": "pie"},
	"kare":
		{"name": "Karstholm Sergeant", "look": "kare", "lv": 27, "hp": 1.6, "atk": 1.2, "sp": .8, "w": 20, "h": 64, "mv": ["club", "chop"], "man": 1, "cash": 72, "drop": "cake", "poise": 1},
	"sola":
		{"name": "Harbour Guard", "look": "sola", "lv": 25, "hp": 1.1, "atk": 1.05, "sp": 1.1, "w": 18, "h": 60, "mv": ["thrust"], "man": 1, "cash": 60, "drop": "pie"},
	"solb":
		{"name": "Harbour Archer", "look": "solb", "lv": 25, "hp": .85, "atk": 1.05, "sp": 1.1, "w": 18, "h": 60, "mv": ["arrow"], "man": 1, "cash": 60, "drop": "tea"},
	"pad":
		{"name": "Orderly", "look": "pad", "lv": 26, "hp": 1.4, "atk": 1.05, "sp": .8, "w": 26, "h": 60, "mv": ["pillow"], "cash": 70, "drop": "plaster", "poise": 1},
	"padb":
		{"name": "Night Orderly", "look": "padb", "lv": 29, "hp": 1.6, "atk": 1.1, "sp": .9, "w": 28, "h": 66, "mv": ["pillow", "stomp"], "cash": 76, "drop": "cake", "poise": 1},
	"hush":
		{"name": "Matron Hush", "look": "hush", "lv": 27, "hp": 8, "atk": 1.0, "sp": .7, "w": 40, "h": 100, "mv": ["tuck", "quiet", "spoon"], "boss": 1, "cash": 1100, "poise": 1},
	"furn":
		{"name": "Furnace Hand", "look": "furn", "lv": 32, "hp": 1.3, "atk": 1.05, "sp": .7, "w": 32, "h": 80, "mv": ["club", "heat"], "cash": 90, "drop": "oil", "metal": 1, "poise": 1},
	"mothb":
		{"name": "Welding Moth", "look": "mothb", "lv": 31, "hp": .9, "atk": 1.1, "sp": 1.3, "w": 20, "h": 30, "fly": 40, "mv": ["dive", "heat"], "cash": 78, "drop": "tea"},
	"sentryb":
		{"name": "Old Sentry", "look": "sentryb", "lv": 33, "hp": 1.5, "atk": 1.1, "sp": .7, "w": 32, "h": 80, "mv": ["club", "bolt"], "cash": 96, "drop": "cake", "metal": 1, "poise": 1},
	"dreyf":
		{"name": "General Drey", "look": "dreyf", "lv": 31, "hp": 2.3, "atk": .72, "sp": 1.0, "w": 18, "h": 62, "mv": ["gun", "sword", "order"], "boss": 1, "cash": 400, "poise": 1, "man": 1},
	"half":
		{"name": "Halfstride", "look": "half", "lv": 31, "hp": 3.0, "atk": .63, "sp": .6, "w": 48, "h": 130, "mv": ["step", "gun", "step"], "boss": 1, "cash": 900, "poise": 1, "metal": 1},
	"elk":
		{"name": "Amber Elk", "look": "elk", "lv": 37, "hp": 1.6, "atk": 1.2, "sp": 1.3, "w": 34, "h": 60, "mv": ["horn", "rush"], "skip": 1, "cash": 110, "drop": "cake"},
	"strawb":
		{"name": "Nobody’s Uniform", "look": "strawb", "lv": 38, "hp": 1.3, "atk": 1.15, "sp": 1.1, "w": 20, "h": 62, "mv": ["flail", "lie"], "skip": 1, "cash": 110, "drop": "plaster"},
	"lull":
		{"name": "Ambrosius Lull", "look": "lull", "lv": 37, "hp": 10.5, "atk": .92, "sp": 1.2, "w": 18, "h": 66, "mv": ["sword3", "sword", "leak"], "boss": 1, "cash": 0, "poise": 1},
	"jellyb":
		{"name": "Glass Jelly", "look": "jellyb", "lv": 40, "hp": 1.4, "atk": 1.15, "sp": .7, "w": 26, "h": 44, "fly": 26, "mv": ["sting", "spit"], "cash": 120, "drop": "cake"},
	"thief":
		{"name": "Rest Robber", "look": "thief", "lv": 9, "hp": .9, "atk": 1.0, "sp": 1.5, "w": 16, "h": 58, "mv": ["stab"], "man": 1, "cash": 60, "drop": "tea"},
	"steer":
		{"name": "The Steersman", "look": "steer", "lv": 41, "hp": 12, "atk": .86, "sp": 1.4, "w": 18, "h": 66, "mv": ["split", "swing", "castoff", "split"], "boss": 1, "cash": 0, "poise": 1},
	"bellbig": {"name": "The First Bell", "look": "bellb", "lv": 50, "hp": 14, "atk": 1.15, "sp": .8, "w": 26, "h": 54, "mv": ["ring", "toll", "speech"], "boss": 1, "cash": 3000, "poise": 1, "metal": 1}}
const PEOPLE := ["brask", "late", "lateb", "torb", "kar", "kare", "sola", "solb", "dreyf", "lull", "steer", "thief", "bellm"]
const ITEM := {
	"bread":
		{"name": "Heel of Bread", "fx": "hp", "n": .35, "cost": 20, "d": "Mends a third of one friend’s health."}, "pie": {"name": "Underfoot Pie", "fx": "hp", "n": .7, "cost": 70, "d": "Mends most of one friend’s health. Gravy included."},
	"cake":
		{"name": "Wedding Cake", "fx": "hpall", "n": .5, "cost": 180, "d": "Mends half the health of everybody."}, "tea": {"name": "Pocket Tea", "fx": "verve", "n": 50, "cost": 45, "d": "Two full notes of Verve for one friend."},
	"cheese":
		{"name": "Hill Cheese", "fx": "atk", "n": 1200, "cost": 60, "d": "Hits harder for twenty seconds."}, "plaster": {"name": "Sticking Plaster", "fx": "cure", "n": 0, "cost": 30, "d": "Ends burning, slowness, shaking and skipping."},
	"oil": {"name": "Lamp Oil", "fx": "bomb", "n": 1.6, "cost": 50, "d": "Throw it. Fire on every foe."}, "smelling": {"name": "Smelling Salts", "fx": "raise", "n": .5, "cost": 120, "d": "Gets a fallen friend up again."}}
const KEYS := {"log": {"name": "The Harbour Log", "d": "Four lines and a long stroke of the pen."}, "button": {"name": "A Coat Button", "d": "Severine’s. She said not to ask."}, "letter": {"name": "Letters for the Held", "d": "To be left at people’s feet."}, "pass": {"name": "Map House Pass", "d": "Signed A. Lull, with a small drawing of a duck."}, "wheel": {"name": "Barge Plans", "d": "It steers. It always steered."}, "candle": {"name": "Renzo’s Candlestick", "d": "Still warm from his hand."}}
const ARMOR := {
	"yardcoat":
		{"name": "Yard Coat", "def": 3, "cost": 0, "who": "caz"}, "uniform": {"name": "Survey Uniform", "def": 5, "cost": 0, "who": "sev"}, "bigcoat": {"name": "Coat of Papers", "def": 8, "spi": 4, "cost": 0, "who": "zen"}, "ropevest": {"name": "Rope Vest", "def": 9, "cost": 0, "who": "bri"}, "halfcape": {"name": "Half a Cape", "def": 24, "cost": 0, "who": "eva"}, "huntcoat": {"name": "Charcoal Coat", "def": 44, "cost": 0, "who": "tor"},
	"leather": {"name": "Smith’s Leather", "def": 7, "cost": 140}, "padded": {"name": "Padded Jacket", "def": 13, "cost": 320}, "scale": {"name": "Kessel Scale", "def": 20, "cost": 700}, "lakecoat": {"name": "Lakeman’s Coat", "def": 26, "hp": 80, "cost": 1100}, "sail": {"name": "Sailcloth Mail", "def": 34, "cost": 1700}, "court": {"name": "Court Dress", "def": 38, "spi": 16, "cost": 2300}, "bronze": {"name": "Bell Bronze", "def": 48, "cost": 3200}, "border": {"name": "Border Plate", "def": 56, "hp": 160, "cost": 4400}, "ember": {"name": "Ember Apron", "def": 64, "atk": 8, "cost": 5600}, "wait": {"name": "Waiting Coat", "def": 74, "hp": 260, "cost": 7000}, "sennet": {"name": "Sennet’s Coat", "def": 90, "atk": 14, "spi": 14, "cost": 0}}
const EDGE := {
	"": {"name": "As she came"}, "ground": {"name": "Ground Edge", "atk": 8, "cost": 160}, "ashgrip": {"name": "Ash Grip", "atk": 13, "cost": 380}, "kessel": {"name": "Kessel Steel", "atk": 22, "cost": 800}, "lake": {"name": "Lake Iron", "atk": 30, "cost": 1300}, "whale": {"name": "Whalebone Grip", "atk": 38, "spi": 10, "cost": 2000}, "white": {"name": "White Enamel", "atk": 50, "cost": 3000}, "hand": {"name": "Bell-Founder’s Edge", "atk": 62, "spi": 16, "cost": 4400}, "sun": {"name": "Sunrise Steel", "atk": 76, "cost": 6000}, "long": {"name": "The Long Edge", "atk": 92, "spi": 24, "cost": 8000}}
const KEEP := {
	"gear":
		{"name": "Loft Cog", "fx": "atk", "cost": 400, "d": "Strikes harder."}, "tooth": {"name": "A Lost Tooth", "fx": "hp", "cost": 400, "d": "More health."}, "turnip": {"name": "Lucky Turnip", "fx": "cash", "cost": 300, "d": "Half as much money again from every fight."},
	"button2":
		{"name": "Brass Button", "fx": "def", "cost": 500, "d": "Takes less harm."}, "spoon": {"name": "Wooden Spoon", "fx": "mend", "cost": 800, "d": "Mends a little after every fight."}, "whistle": {"name": "Yard Whistle", "fx": "start", "cost": 900, "d": "Starts every fight with one more note of Verve."},
	"feather":
		{"name": "Gull Feather", "fx": "pace", "cost": 700, "d": "Quicker on the Line."}, "candleend": {"name": "Candle End", "fx": "long", "cost": 1200, "d": "Holds last half a second longer."}, "thimble": {"name": "Thimble", "fx": "guard", "cost": 1000, "d": "Guarding gives back more Verve."},
	"string":
		{"name": "Waxed String", "fx": "spi", "cost": 900, "d": "Verses do more."}, "coin": {"name": "Change from a Bakery", "fx": "drops", "cost": 1000, "d": "Foes drop things more often."}, "shoe": {"name": "Horseshoe", "fx": "steady", "cost": 1500, "d": "Verses are not broken by one hit."},
	"bellseed": {"name": "Bell Seed", "fx": "hitverve", "cost": 1800, "d": "Landing a hit gives one more Verve."}, "glove": {"name": "Odd Red Glove", "fx": "kept", "cost": 2200, "d": "Room for four more Kept hits."}, "puddle": {"name": "Small Wet Boot", "fx": "once", "cost": 0, "d": "Once a fight, a killing blow leaves one health."}}
const DISH := {
	"soup":
		{"name": "Gran’s Soup", "fx": "hp", "n": 2, "ch": 1, "d": "Health +12%", "say": "It tastes like being told to sit down."}, "tins": {"name": "Tinned Anything", "fx": "def", "n": 1, "ch": 1, "d": "Guard +12%", "say": "Like a wall that means well."}, "porridge": {"name": "Tide Porridge", "fx": "atk", "n": 2, "ch": 1, "d": "Strength +12%", "say": "Hot, grey, and on your side."},
	"stew":
		{"name": "Hill Stew", "fx": "atk", "n": 3, "ch": 2, "d": "Strength +12%", "say": "Like a fight you win by leaning."}, "libpie": {"name": "Library Pie", "fx": "spi", "n": 3, "ch": 2, "d": "Spirit +12%", "say": "Dusty at first. Then it explains itself."}, "lakefish": {"name": "Lake Fish in Paper", "fx": "pace", "n": 3, "ch": 2, "d": "Pace +12%", "say": "Cold water that has forgiven you."},
	"burnt":
		{"name": "Evariste’s Water", "fx": "hp", "n": 1, "ch": 3, "d": "Health +12%. Somehow.", "say": "Like water that has seen things."}, "paella": {"name": "Harbour Rice", "fx": "hp", "n": 4, "ch": 3, "d": "Health +12%", "say": "Like shouting across a harbour and being answered."}, "lemon": {"name": "Lemon Terrace Cake", "fx": "spi", "n": 4, "ch": 3, "d": "Spirit +12%", "say": "Yellow. It tastes yellow."},
	"royal": {"name": "The Prince’s Soup", "fx": "atk", "n": 4, "ch": 4, "d": "Strength +12%", "say": "Like somebody clever stopped pretending."}, "campb": {"name": "Border Bread", "fx": "def", "n": 4, "ch": 4, "d": "Guard +12%", "say": "Like waiting, but with butter."}, "long": {"name": "Long Table Supper", "fx": "hp", "n": 5, "ch": 4, "d": "Health +12%", "say": "Like there is a chair for me."}}
const SHOP := {
	"yard":
		["bread", "tea", "plaster"], "under": ["bread", "pie", "tea", "smelling", "plaster", "oil", "cheese", "leather", "ground", "ashgrip", "turnip", "tooth"], "kessel": ["pie", "tea", "plaster", "smelling", "cheese", "oil", "padded", "scale", "kessel", "gear", "button2"],
	"lake": ["pie", "tea", "smelling", "plaster", "lakecoat", "lake", "spoon", "feather"], "sol": ["pie", "cake", "tea", "smelling", "oil", "sail", "court", "whale", "white", "string", "thimble", "whistle"], "tarr": ["cake", "tea", "smelling", "plaster", "bronze", "border", "hand", "coin", "candleend", "shoe"], "ember": ["cake", "tea", "smelling", "oil", "ember", "wait", "sun", "long", "bellseed", "glove"], "pedlar": ["pie", "cake", "tea", "smelling", "padded", "kessel", "feather"]}
const ENC := {   # overworld fights by region
	"west":
		[["crab", "crab"], ["dog", "gull"], ["gull", "gull"], ["dog", "dog"], ["goat"]], "hills": [["goat", "goat"], ["dog", "goat", "gull"], ["wolf"]], "karst": [["wolf", "wolf"], ["boar"], ["crow", "wolf"], ["crow", "crow", "crow"], ["boar", "crow"]], "lake": [["boar", "wolf"], ["straw", "crow"], ["straw", "straw"], ["bell", "crow"], ["thief", "thief"]],
	"coast": [["crabb", "crabb"], ["jelly", "crabb"], ["boar", "boar", "crow"], ["eel", "crabb"]], "north": [["furn"], ["mothb", "mothb"], ["wolf", "wolf", "wolf"], ["sentryb"]], "amber": [["elk"], ["strawb", "strawb"], ["elk", "strawb"], ["sentryb", "mothb"]]}
const CAST := {
	"CAZ":
		["Caz", "caz"], "GALLIARD": ["Galliard", "gal", 1], "VOICE": ["???", "gal", 1], "SEVERINE": ["Severine", "sev"], "OTTOLINE": ["Ottoline", "ott", 1], "ZENOBIA": ["Zenobia", "zen"], "FENNIMORE": ["Fennimore", "fen", 1], "BRISKA": ["Briska", "bri"], "PELL": ["Pell", "pel", 1], "MELL": ["Mell", "mel", 1], "EVARISTE": ["Evariste", "eva"], "DAGMARA": ["Dagmara", "dag", 1], "TORQUIL": ["Torquil", "tor"], "CELANDINE": ["Celandine", "cel", 1], "ISAVETH": ["Isaveth", "isa", 1],
	"LULL": ["Warden Lull", "lul"], "BRASK": ["Captain Brask", "bra"], "GRAN": ["Gran Grizzel", "gra"], "ROSALVA": ["Rosalva", "mum"], "MIRABEL": ["Mirabel", "mir"], "QUEEN": ["Queen Orianthe", "que"], "KING": ["King Haldemar", "kin"], "DREY": ["General Drey", "dre"], "BASTIEN": ["The Ferryman", "bas"], "BASTIEN2": ["Bastien", "bas"], "SENNET": ["Sennet", "sen"], "RENZO": ["Renzo", "ren"], "ELODIE": ["Elodie", "elo"], "STEERSMAN": ["The Steersman", "gil"], "GILLY": ["Gilly", "gil"], "ALL": ["Everybody", ""], "YARD": ["The Yard", ""], "LARS": ["Yardhand", "man"], "WELL": ["The Well", ""], "MILKMAID": ["Milkmaid", "gir"], "GUARD": ["Guard", "grd"], "SOL": ["Harbour Guard", "sol"], "FENBOY": ["Fen", "fen"]}
const LOOK := {"lull": "lul", "gran": "gra", "mum": "mum", "brask": "bra", "queen": "que", "king": "kin", "drey": "dre", "bastien": "bas", "mirabel": "mir", "renzo": "ren", "elodie": "elo", "gilly": "gil", "steer": "gil", "isaveth": "isa", "ott": "ott", "fen": "fen", "dag": "dag", "pell": "pel", "mell": "mel", "cel": "cel"}
const COL := {"CAZ": Color(.75, .27, .2), "SEVERINE": Color(.2, .3, .62), "ZENOBIA": Color(.78, .58, .16), "BRISKA": Color(.16, .42, .3), "EVARISTE": Color(.93, .88, .74), "TORQUIL": Color(.3, .3, .34), "GALLIARD": Color(.62, .36, .14), "OTTOLINE": Color(.5, .42, .58), "WARDEN LULL": Color(.46, .33, .24), "???": Color(.3, .22, .24)}
const OB := {"chest0": [40, 40, 20, 30], "chest1": [40, 44, 20, 32], "piston": [56, 100, 28, 24], "pistonb": [56, 100, 28, 24], "gate2": [64, 64, 32, 56], "gate3": [92, 64, 46, 56], "lever0": [40, 40, 20, 32], "lever1": [40, 40, 20, 32], "ball": [32, 32, 16, 22], "arrow": [48, 40, 24, 34], "drum": [32, 40, 16, 30], "plank": [60, 36, 30, 16], "sack": [32, 36, 16, 28], "crate": [34, 46, 17, 34]}
const ORDERS := {"attack": ["Attack", "Fight the nearest foe."], "defend": ["Defend", "Guard, and stand between foes and the back."], "support": ["Support", "Heal first, then cast."], "follow": ["Follow me", "Go for the leader’s target."], "holdme": ["Hold for me", "Save Verve. Freeze whatever is about to hit the leader."], "loadup": ["Load up", "Rush to any held foe and pile on hits."]}
const JOKES := [["caz", "sev", "Two tons. Easily.", "Please stop weighing people."], ["caz", "", "Did you see that?", ""], ["caz", "zen", "Are you writing this down?", "I am drawing a map to lunch."], ["sev", "caz", "That was adequate.", "She means brilliant."], ["zen", "sev", "In my day we ran away.", "You did run away. I saw you."], ["bri", "caz", "Anybody missing a watch?", "...That’s my watch."], ["bri", "sev", "I found these.", "Put them back."], ["eva", "caz", "I broke a nail.", "You broke a wall!"], ["eva", "bri", "Did I look heroic?", "From behind, a bit."], ["tor", "caz", "That will do.", "He’s thrilled. That’s him thrilled."], ["tor", "zen", "Hm.", "Quite."], ["zen", "eva", "Carry my bag, Highness.", "Which of us is the servant?"]]
const REMARK := {"caz": ["One more, lad!", "Mind the paintwork!", "I was magnificent.", "Left! Your other left!", "Is it over? I had my eyes shut."], "sev": ["Tally-ho, darling!", "Elbows!", "Oh, he’s handsome.", "I knew his grandmother."], "zen": ["Technically that’s a crab.", "Can I do the next one?", "Mind your tea!"], "bri": ["Got him! —Did not!", "Go left! —Go right!", "Mine! —Ours!"], "eva": ["Knees.", "Again.", "Good wall.", "Lift. Don’t throw."], "tor": ["Nicely, dear.", "Breathe out.", "Sit up straight."]}
const ERR := {"under": [{"id": "pie", "d": "Hallowmast: fetch one pie.", "one": "caz", "two": ["caz"], "c": "err_pie"}, {"id": "bolt", "d": "One bolt, loose.", "one": "sev", "two": ["caz"], "play": 1}, {"id": "swing", "d": "One swing, too low.", "one": "sev", "two": ["caz"], "play": 1}, {"id": "saying", "d": "One saying, out of date.", "one": "sev", "two": ["caz"], "play": 1}], "kessel": [{"id": "goat", "d": "One goat, on the library roof.", "one": "bri", "two": ["caz", "zen"], "play": 1}, {"id": "book", "d": "One library book, thirty-four years overdue.", "one": "zen", "two": ["sev", "bri"], "play": 1}, {"id": "pump", "d": "One pump, public. It groans.", "one": "caz", "two": ["sev", "zen"], "play": 1}], "vesp": [{"id": "plates", "d": "Forty-one plates, to be returned.", "one": "sev", "two": ["bri", "zen"], "play": 1}, {"id": "race", "d": "One crew of two, for the regatta.", "one": "caz", "two": ["bri", "sev"], "play": 1}, {"id": "lotte", "d": "One letter, for the island. Not urgent.", "one": "zen", "two": ["caz", "bri"], "play": 1}], "sol": [{"id": "bag", "d": "One bag, to be carried by its owner.", "one": "eva", "two": ["sev", "bri"], "play": 1}, {"id": "hand", "d": "One ferry, short of a hand.", "one": "caz", "two": ["bri", "zen"], "play": 1}, {"id": "judge", "d": "One judge, for the children’s singing.", "one": "zen", "two": ["eva", "caz"], "play": 1}], "ember": [{"id": "glass", "d": "One lamp globe, to be moved without breaking.", "one": "tor", "two": ["zen", "eva"], "play": 1}, {"id": "sing", "d": "One work song, for the night shift.", "one": "bri", "two": ["caz", "sev"], "play": 1}, {"id": "barley", "d": "One general, sitting on a wall.", "one": "eva", "two": ["zen", "caz"], "play": 1}], "tarr": [{"id": "chairs", "d": "Chairs. As many as there are.", "one": "caz", "two": ["bri", "eva"], "play": 1}, {"id": "names", "d": "Names, to be read aloud.", "one": "sev", "two": ["tor", "zen"], "play": 1}, {"id": "kite", "d": "One kite, over the wall.", "one": "zen", "two": ["caz", "tor"], "play": 1}]}
const SONGS := {"strand": "Sennet Strand: the hum is the yard’s come-in call", "kessel_maids": "Kessel kitchens: “down with the barrels, the third from the wall”", "orrin": "Saint Orrin’s choir: one held note where the words should be", "vesper_band": "Vesperine wedding band: the hum, played by five", "solanterre": "Solanterre: “when the lamp was kindled”, not “when the sky was falling”", "sol_fishers": "Solanterre fishermen: still “falling”, and they touch wood", "skipping": "Skipping rhyme: “Seven went down and one stayed high. Gilly, Gilly, up in the sky”", "tarriance": "Tarriance: names, called out all at once in the gap", "kessel_court": "Kessel court: no hum, and a verse about the king"}
