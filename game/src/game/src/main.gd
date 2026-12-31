extends Node2D
# Blank Verse. Core: assets, input, sound, saved state, and the stack of modes.
const D = preload("res://src/data.gd")
const Field = preload("res://src/field.gd")
const Battle = preload("res://src/battle.gd")
const World = preload("res://src/world.gd")
const UI = preload("res://src/ui.gd")
const Menu = preload("res://src/menu.gd")
const Title = preload("res://src/title.gd")
const Bot = preload("res://src/bot.gd")

var ui: Node2D
var layer: CanvasLayer
var view: SubViewport  # rooms, figures and battles: 640x360, shown at twice the size with square pixels
var field
var battle
var world
var menu
var title
var stack: Array = []
var S: Dictionary = {}
var tick = 0
var bot = null
var fade = 0.0
var fade_to = 0.0
var fade_sp = 0.03
var fade_col = Color.BLACK
var shake = 0.0
var toast_q: Array = []
var toast_t = 0
var opts = {"music": 0.8, "sfx": 0.8, "text": 1, "diff": 1, "control": 0, "full": false, "lid": 1}

# ---------- input
const BTN := ["up", "down", "left", "right", "ok", "no", "atk", "men", "l1", "r1", "l2", "r2", "start", "sel"]
const KEYS := {
	"up":
		[KEY_UP, KEY_W], "down": [KEY_DOWN, KEY_S], "left": [KEY_LEFT, KEY_A], "right": [KEY_RIGHT, KEY_D],
	"ok":
		[KEY_K, KEY_X, KEY_ENTER, KEY_SPACE], "no": [KEY_L, KEY_C, KEY_ESCAPE, KEY_BACKSPACE], "atk": [KEY_J, KEY_Z],
	"men": [KEY_I, KEY_V], "l1": [KEY_Q], "r1": [KEY_E], "l2": [KEY_U, KEY_SHIFT], "r2": [KEY_O, KEY_TAB], "start": [KEY_P], "sel": [KEY_T, KEY_F]}
const PADS := {"up": JOY_BUTTON_DPAD_UP, "down": JOY_BUTTON_DPAD_DOWN, "left": JOY_BUTTON_DPAD_LEFT, "right": JOY_BUTTON_DPAD_RIGHT,
	"ok":
		JOY_BUTTON_A, "no": JOY_BUTTON_B, "atk": JOY_BUTTON_X, "men": JOY_BUTTON_Y, "l1": JOY_BUTTON_LEFT_SHOULDER, "r1": JOY_BUTTON_RIGHT_SHOULDER,
	"start": JOY_BUTTON_START, "sel": JOY_BUTTON_BACK}
var held = {}
var hit = {}
var held_t = {}
var pad = false
var keyq = {}  # taps that came and went between two ticks

func kn(b: String) -> String:  # the name of a button, for prompts
	if pad:
		return {"ok": "A", "no": "B", "atk": "X", "men": "Y", "l1": "LB", "r1": "RB", "l2": "LT", "r2": "RT", "sel": "Back", "start": "Start"}[b]
	return {"ok": "K", "no": "L", "atk": "J", "men": "I", "l1": "Q", "r1": "E", "l2": "U", "r2": "O", "sel": "T", "start": "P"}[b]

func _input(e):
	if e is InputEventKey and e.pressed and not e.echo:
		pad = false
		if e.keycode == KEY_F11:
			opts.full = not opts.full
			apply_opts()
			save_opts()
			return
		for b in BTN:
			if e.physical_keycode in KEYS[b] or e.keycode in KEYS[b]:
				keyq[b] = 1
	elif e is InputEventJoypadButton and e.pressed:
		pad = true
		for b in PADS:
			if PADS[b] == e.button_index:
				keyq[b] = 1

func poll():
	for b in BTN:
		var d = false
		for k in KEYS[b]:
			if Input.is_physical_key_pressed(k):
				d = true
		if PADS.has(b) and Input.is_joy_button_pressed(0, PADS[b]):
			d = true
		if b == "l2" and Input.get_joy_axis(0, JOY_AXIS_TRIGGER_LEFT) > .5:
			d = true
		if b == "r2" and Input.get_joy_axis(0, JOY_AXIS_TRIGGER_RIGHT) > .5:
			d = true
		if b == "left" and Input.get_joy_axis(0, JOY_AXIS_LEFT_X) < -.45:
			d = true
		if b == "right" and Input.get_joy_axis(0, JOY_AXIS_LEFT_X) > .45:
			d = true
		if b == "up" and Input.get_joy_axis(0, JOY_AXIS_LEFT_Y) < -.45:
			d = true
		if b == "down" and Input.get_joy_axis(0, JOY_AXIS_LEFT_Y) > .45:
			d = true
		if keyq.has(b):
			d = true
		set_btn(b, d)
	keyq.clear()

func set_btn(b, d: bool):
	hit[b] = d and not held.get(b, false)
	held[b] = d
	held_t[b] = held_t.get(b, 0) + 1 if d else 0

func rep(b) -> bool:  # pressed, or repeating while held
	return hit[b] or (held_t[b] > 18 and held_t[b] % 5 == 0)

func eat():
	for b in BTN:
		hit[b] = false

# ---------- assets
var texs = {}
func tex(n: String) -> Texture2D:
	if texs.has(n):
		return texs[n]
	var p = "res://art/" + n + ".png"
	var t: Texture2D = null
	if FileAccess.file_exists(p):
		var i = Image.new()
		i.load_png_from_buffer(FileAccess.get_file_as_bytes(p))
		t = ImageTexture.create_from_image(i)
	elif bot == null or bot.slow:
		push_warning("no art " + n)
	texs[n] = t
	return t
func img(n: String) -> Image:
	var i = Image.new()
	i.load_png_from_buffer(FileAccess.get_file_as_bytes("res://art/" + n + ".png"))
	return i
func json(n: String):
	return JSON.parse_string(FileAccess.get_file_as_string("res://data/" + n + ".json"))
func txt(n: String) -> String:
	return FileAccess.get_file_as_string("res://data/" + n)

# ---------- sound: two players for music (backing and melody) and a pool for effects
var mA: AudioStreamPlayer
var mB: AudioStreamPlayer
var pool: Array = []
var pooli = 0
var song = ""
var mel = 1.0
var mel_to = 1.0
var mvol = 1.0
var mvol_to = 1.0
var next_song = ""
var snds = {}
func ogg(n: String, lp := false):
	if snds.has(n):
		return snds[n]
	var p = "res://snd/" + n + ".ogg"
	var s = null
	if FileAccess.file_exists(p):
		s = AudioStreamOggVorbis.load_from_buffer(FileAccess.get_file_as_bytes(p))
		s.loop = lp
	snds[n] = s
	return s
func music(n: String):
	if n == song and next_song == "":
		return
	next_song = n
	if song == "" or mA.stream == null:
		_swap()
	else:
		mvol_to = 0.0
func _swap():
	song = next_song
	next_song = ""
	mvol = 1.0
	mvol_to = 1.0
	mA.stop()
	mB.stop()
	if song in ["", "-"]:
		mA.stream = null
		return
	mA.stream = ogg("m_" + song, true)
	mB.stream = ogg("m_" + song + "_mel", true)
	if bot == null or bot.slow:
		if mA.stream:
			mA.play()
		if mB.stream:
			mB.play()
func sfx(n: String, pitch := 1.0, vol := 1.0):
	if bot != null and not bot.slow:
		return
	var s = ogg("s_" + n)
	if s == null:
		return
	var p = pool[pooli]
	pooli = (pooli + 1) % pool.size()
	p.stream = s
	p.pitch_scale = pitch
	p.volume_db = linear_to_db(max(.001, opts.sfx * vol))
	p.play()
func _audio():
	mel = move_toward(mel, mel_to, .07)
	mvol = move_toward(mvol, mvol_to, .035)
	if mvol_to == 0.0 and mvol <= 0.01:
		_swap()
	mA.volume_db = linear_to_db(max(.0005, opts.music * mvol * .8))
	mB.volume_db = linear_to_db(max(.0005, opts.music * mvol * mel * .8))

# ---------- state
func new_game():
	S = {"v": 1, "flags": {}, "party": ["caz"], "roster": ["caz"], "heroes": {}, "inv": {"bread": 3}, "gold": 120, "stores": 4, "room": "strand", "x": 5.0, "y": 5.0, "dir": 0,
		"time": 0, "day": 1, "goal": 0, "dish": "", "kills": 0, "steps": 0, "chests": {}, "wx": 0.0, "wz": 0.0, "songs": [], "letters": [], "met": {}, "asides": {}, "mail": 0, "battles": 0}
	for h in D.HEROES:
		S.heroes[h] = {"lv": 1, "xp": 0, "hp": 9999, "armor": D.HEROES[h].armor, "keep": ["", ""], "edge": "", "bond": 0, "uses": {}, "off": {}, "order": D.HEROES[h].order, "slots": {}, "wear": {}, "know": []}
	for h in D.HEROES:
		auto_slots(h)
		S.heroes[h].hp = stat(h, "hp")

func flag(f: String):
	return S.flags.get(f, 0)
func setf(f: String, v = 1):
	S.flags[f] = v
func ch() -> int:
	return int(S.flags.get("ch", 1))
func cond(c: String) -> bool:
	for t in c.split(" ", false):
		var ok: bool
		if t.begins_with("!"):
			ok = float(flag(t.substr(1))) == 0
		elif ">=" in t:
			var a = t.split(">=")
			ok = float(val(a[0])) >= float(a[1])
		elif "<" in t:
			var a = t.split("<")
			ok = float(val(a[0])) < float(a[1])
		elif "=" in t:
			var a = t.split("=")
			ok = float(val(a[0])) == float(a[1])
		elif t.begins_with("in:"):
			ok = t.substr(3) in S.party
		elif t.begins_with("has:"):
			ok = S.inv.get(t.substr(4), 0) > 0
		else:
			ok = float(flag(t)) != 0
		if not ok:
			return false
	return true
func val(n: String):
	if n == "gold":
		return S.gold
	if n == "battles":
		return S.battles
	if n == "ch":
		return ch()
	if n.begins_with("bond:"):
		return bond(n.substr(5))
	return flag(n)

func lvup_stats(h: String, lv: int) -> Dictionary:
	var g = D.HEROES[h].grow
	return {"hp": int((170 + 27 * lv) * g[0]), "atk": int((18.4 + 4.6 * lv) * g[1]), "def": int((9 + 2.3 * lv) * g[2]), "spi": int((17 + 4.4 * lv) * g[3]), "pace": g[4]}
func keeps(h: String) -> Array:  # effects worn and effects learnt for good
	var r = []
	for k in S.heroes[h].keep:
		if k != "":
			r.append(D.KEEP[k].fx)
	for k in S.heroes[h].know:
		if not (k in S.heroes[h].keep):
			r.append(D.KEEP[k].fx)
	return r
func has_fx(h, f) -> bool:
	return f in keeps(h)
func stat(h: String, s: String):
	var H = S.heroes[h]
	var b = lvup_stats(h, H.lv)
	var v = b[s]
	var a = D.ARMOR.get(H.armor, {})
	var e = D.EDGE.get(H.edge, {})
	v += a.get(s, 0) + e.get(s, 0)
	var k = keeps(h)
	if s == "hp" and "hp" in k:
		v = int(v * 1.12)
	if s == "atk" and "atk" in k:
		v = int(v * 1.08)
	if s == "def" and "def" in k:
		v = int(v * 1.12)
	if s == "spi" and "spi" in k:
		v = int(v * 1.1)
	if s == "pace" and "pace" in k:
		v *= 1.12
	var ds = D.DISH.get(S.dish, {}).get("fx", "")
	if ds == s:
		v = v * 1.12 if s == "pace" else int(v * 1.12)
	return v
func bond(h: String) -> int:
	var b = S.heroes[h].bond
	var r = 1
	for t in D.BOND_AT:
		if b >= t:
			r += 1
	return r
func add_bond(h: String, n: int):
	var o = bond(h)
	var H = S.heroes[h]
	if n < 0 or true:
		H.bond += n
	if bond(h) > o:
		toast("%s and %s: %s" % [D.HEROES[h].name, D.HEROES[h].graver, D.BOND[bond(h) - 1]])
		sfx("bond")
		learn_check(h)
func known(h: String) -> Array:
	var r = []
	for f in D.HEROES[h].fl:
		var q = D.FL[f]
		if S.heroes[h].lv >= q.get("lv", 1) and bond(h) >= q.get("bond", 1) and (not q.has("flag") or flag(q.flag)):
			r.append(f)
	return r
func learn_check(h: String) -> Array:
	var nw = []
	for f in known(h):
		if not S.heroes[h].uses.has(f):
			S.heroes[h].uses[f] = 0
			nw.append(f)
	if nw.size():
		auto_slots(h)
	return nw
func auto_slots(h: String):  # put new moves in empty places, never move what the player chose
	var H = S.heroes[h]
	for f in known(h):
		if not H.uses.has(f):
			H.uses[f] = 0
		if f in H.slots.values() or D.FL[f].get("kind", "") == "sig":
			continue
		for s in ["n", "s", "u", "d", "l", "r"]:
			if not H.slots.has(s):
				H.slots[s] = f
				break
func xp_need(lv: int) -> int:
	return int((1.7 + lv * .045) * 3 * (10 + 4 * lv))
func give_xp(h: String, n: int) -> int:
	var H = S.heroes[h]
	var up = 0
	H.xp += n
	while H.xp >= xp_need(H.lv) and H.lv < 60:
		H.xp -= xp_need(H.lv)
		H.lv += 1
		up += 1
	if up:
		H.hp = stat(h, "hp")
	return up
func give(it: String, n := 1):
	S.inv[it] = S.inv.get(it, 0) + n
	if S.inv[it] <= 0:
		S.inv.erase(it)
func iname(it: String) -> String:
	for T in [D.ITEM, D.ARMOR, D.KEEP, D.EDGE, D.KEYS]:
		if T.has(it):
			return T[it].name
	return it
func heal_all():
	for h in S.heroes:
		S.heroes[h].hp = stat(h, "hp")
func toast(t: String):
	toast_q.append(t)

# ---------- saving
func spath(i) -> String:
	return "user://song%s.json" % str(i)
func save(i):
	if not S.get("onmap", false) and field.hero:
		S.x = field.hero.x
		S.y = field.hero.y
		S.dir = field.hero.dir
	S.savedesc = "Day %d. %s." % [S.day, field.room_name() if stack.size() else ""]
	var f = FileAccess.open(spath(i), FileAccess.WRITE)
	f.store_string(JSON.stringify(S))
	f.close()
func peek(i):
	if not FileAccess.file_exists(spath(i)):
		return null
	return JSON.parse_string(FileAccess.get_file_as_string(spath(i)))
func load_game(i) -> bool:
	var d = peek(i)
	if d == null:
		return false
	new_game()
	for k in d:
		S[k] = d[k]
	for h in S.heroes:
		for k in ["lv", "xp", "hp", "bond"]:
			S.heroes[h][k] = int(S.heroes[h][k])
	for k in S.inv:
		S.inv[k] = int(S.inv[k])
	stack.clear()
	field.story.stop()
	push(field)
	if S.get("onmap", false):
		push(world)
		world.enter()
	else:
		field.load_room(S.room, S.x, S.y, int(S.dir))
	fade = 1.0
	fade_to = 0.0
	return true
func save_opts():
	var f = FileAccess.open("user://options.json", FileAccess.WRITE)
	f.store_string(JSON.stringify(opts))
	f.close()
func apply_opts():
	if DisplayServer.get_name() != "headless":
		DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_FULLSCREEN if opts.full else DisplayServer.WINDOW_MODE_WINDOWED)

# ---------- modes
func push(m):
	stack.append(m)
	if m.has_method("shown"):
		m.shown()
func pop():
	var m = stack.pop_back()
	if m.has_method("hid"):
		m.hid()
func top():
	return stack.back() if stack.size() else null
func fade_out(t := .045, c := Color.BLACK):
	fade_to = 1.0
	fade_sp = t
	fade_col = c
func fade_in(t := .045):
	fade_to = 0.0
	fade_sp = t

func _ready():
	for b in BTN:
		held[b] = false
		hit[b] = false
		held_t[b] = 0
	mA = AudioStreamPlayer.new()
	mB = AudioStreamPlayer.new()
	add_child(mA)
	add_child(mB)
	for i in 10:
		var p = AudioStreamPlayer.new()
		add_child(p)
		pool.append(p)
	if FileAccess.file_exists("user://options.json"):
		var o = JSON.parse_string(FileAccess.get_file_as_string("user://options.json"))
		if o:
			for k in o:
				opts[k] = o[k]
	for a in OS.get_cmdline_user_args():
		if a.begins_with("bot"):
			bot = Bot.new()
			bot.M = self
			bot.setup(a)
	if bot == null:
		apply_opts()
	view = SubViewport.new()
	view.size = Vector2i(640, 360)
	view.own_world_3d = true
	view.render_target_update_mode = SubViewport.UPDATE_ALWAYS
	view.snap_2d_transforms_to_pixel = true
	view.canvas_item_default_texture_filter = Viewport.DEFAULT_CANVAS_ITEM_TEXTURE_FILTER_NEAREST
	add_child(view)
	var tr = TextureRect.new()
	tr.texture = view.get_texture()
	tr.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	tr.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	tr.size = Vector2(1280, 720)
	add_child(tr)
	world = World.new()
	world.M = self
	view.add_child(world)
	field = Field.new()
	field.M = self
	field.scale = Vector2(2, 2)
	view.add_child(field)
	battle = Battle.new()
	battle.M = self
	battle.scale = Vector2(2, 2)
	view.add_child(battle)
	layer = CanvasLayer.new()
	add_child(layer)
	ui = UI.new()
	ui.M = self
	layer.add_child(ui)
	menu = Menu.new()
	menu.M = self
	title = Title.new()
	title.M = self
	new_game()
	if bot != null and bot.start():
		return
	push(title)

func _physics_process(_d):
	var n = 1
	if bot != null:
		n = bot.rate
	for i in n:
		do_tick()
	if bot != null:
		bot.after()

func do_tick():
	tick += 1
	if bot != null:
		bot.drive()
	else:
		poll()
	fade = move_toward(fade, fade_to, fade_sp)
	shake = move_toward(shake, 0, .2)
	if stack.size():
		stack.back().tick()
	if S.has("time") and stack.size() and stack.back() != title:
		S.time += 1
	if toast_q.size():
		toast_t += 1
		if toast_t > 150:
			toast_t = 0
			toast_q.pop_front()
	_audio()

func _process(_d):
	field.visible = field in stack and not (world in stack) and not (battle in stack)
	battle.visible = battle in stack
	world.show_it(world in stack and not (battle in stack))
	if field.visible:
		field.sync()
	if battle.visible:
		battle.sync()
	if world in stack:
		world.sync()
	ui.queue_redraw()
