extends Node2D
# Side-on, real-time battles on the Battle Line. Stop a foe, load it with hits, move, let go.
const LEN := 800.0
const GY := 168.0
const YO := -30.0
const Px := {"idle0": 0, "idle1": 1, "run0": 2, "run1": 3, "run2": 4, "run3": 5, "run4": 6, "run5": 7, "back": 8, "a1": 9, "a2": 10, "a3": 11, "b1": 12, "b2": 13, "c1": 14, "c2": 15, "jump": 16, "fall": 17, "guard": 18, "hurt": 19, "kneel": 20, "cast0": 21, "cast1": 22, "win0": 23, "win1": 24, "down": 25}
var M
var D
var F: Array = []
var shots: Array = []
var nums: Array = []
var fxs: Array = []
var slips: Array = []
var cfg = {}
var cam = 0.0
var stop = 0
var slow = 0
var snds: Array = []
var buf = {}
var dim = 0
var t = 0
var state = ""
var st = 0
var ctl = null
var wall_t = 0
var smoke_t = 0
var plant = null
var menu_on = false
var msel = 0
var mpage = ""
var msel2 = 0
var item = ""
var verse = ""
var verse_t = 0
var joke = null
var spoils = {}
var intro = 0
var pulls = 0
var over_sel = 0
var phase = 0
var tip = ""
var tip_t = 0
var turnhits = 0
var bosses = 0
var holdsused = 0
var hud = {}
var stats = {"dealt": 0, "taken": 0, "rel": 0}

class B:
	var id = ""
	var name = ""
	var team = 0
	var x = 0.0
	var y = 0.0
	var z = 0.0
	var vx = 0.0
	var vy = 0.0
	var dir = 1
	var st = "idle"
	var t = 0
	var hp = 1
	var mhp = 1
	var atk = 10.0
	var def = 1.0
	var spi = 10.0
	var pace = 1.0
	var verve = 30.0
	var w = 18
	var h = 60
	var look = ""
	var people = true
	var mv = null
	var mt = 0
	var hits = {}
	var tgt = null
	var hold = 0
	var hmax = 1
	var kept: Array = []
	var kel = ""
	var ks = {}
	var think = 0
	var cd = 60
	var order = "attack"
	var combo = 0
	var queued = false
	var inv = 0
	var brk = 0
	var brkcd = 0
	var gt = 0
	var fly = 0.0
	var f = null
	var lv = 1
	var white = 0
	var anim = 0.0
	var dead = false
	var deadt = 0
	var poise = 0
	var immune = 0
	var fin = false
	var rng = 44.0
	var wpn = ""
	var flid = ""
	var hero = false
	var goal = null
	var skipt = 0
	var bufs = {}
	var once = false
	var face = "base"
	var facet = 0
	var touched = false
	var spd = 1.0
	var sat = 0
	var rest = 0
	var sat2 = 0
	var pend: Array = []
	var idle_n = 0
	var lvl_up = 0
	var stolen = false
	func on_line() -> bool:
		return abs(z) < .45

var view: Node2D
func _ready():
	D = M.D
	view = Node2D.new()
	add_child(view)
	view.draw.connect(_draw_view)
	var sh := Shader.new(); sh.code = """shader_type canvas_item; varying vec4 vc; void vertex(){ vc=COLOR; }
void fragment(){ vec4 c=texture(TEXTURE,UV); if(c.a<.35) discard; vec3 q=c.rgb; if(vc.r>.5){ float l=dot(q,vec3(.35,.5,.15)); q=mix(vec3(.38,.18,.05),vec3(1.0,.88,.50),l*1.15); } q=mix(q,vec3(1.0),vc.g); q*=1.0-vc.b*.55; COLOR=vec4(q,vc.a*c.a); }"""
	var m = ShaderMaterial.new()
	m.shader = sh
	view.material = m

func begin(c: Dictionary):
	cfg = c
	F.clear()
	shots.clear()
	nums.clear()
	fxs.clear()
	slips.clear()
	snds.clear()
	buf.clear()
	slow = 0
	stop = 0
	dim = 0
	t = 0
	wall_t = 0
	smoke_t = 0
	plant = null
	menu_on = false
	verse_t = 0
	joke = null
	pulls = 0
	phase = 0
	tip_t = 0
	intro = 50
	stats = {"dealt": 0, "taken": 0, "rel": 0}
	turnhits = 0
	holdsused = 0
	hud = {}
	var n = 0
	var party: Array = c.party.split(",") if c.has("party") else M.S.party
	for h in party:
		var H = M.S.heroes[h]
		var b = B.new()
		b.id = h
		b.name = D.HEROES[h].name
		b.hero = true
		b.look = h
		b.mhp = M.stat(h, "hp")
		b.hp = clampi(int(H.hp), 1, b.mhp)
		b.atk = M.stat(h, "atk")
		b.def = M.stat(h, "def")
		b.spi = M.stat(h, "spi")
		b.pace = M.stat(h, "pace")
		b.lv = H.lv
		b.wpn = D.HEROES[h].wpn
		b.rng = D.HEROES[h].rng
		b.order = H.order
		b.x = 270 - n * 34 - (30 if h in ["zen", "tor"] else 0)
		b.verve = 30.0 + (25 if M.has_fx(h, "start") else 0) + (20 if c.get("first", false) else 0)
		b.h = 58
		b.w = 14
		F.append(b)
		n += 1
	ctl = F[0]
	n = 0
	var amb: bool = not c.has("story") and not c.get("first", false) and c.foes.size() > 2 and M.ch() > 1 and randf() < .18
	for f in c.foes:
		var q = D.FOE[f]
		var b = B.new()
		b.id = f
		b.f = q
		b.name = q.name
		b.team = 1
		b.look = q.look
		b.people = f in D.PEOPLE
		var lv: float = q.lv + float(c.get("lv", 0))
		b.lv = int(lv)
		b.mhp = int((100 + 22 * lv + .8 * lv * lv) * q.hp * (4.0 if q.has("boss") else 2.1 if c.has("story") and lv < 3 else 2.9) * (1.0 + .32 * maxi(0, party.size() - 2)))
		if M.opts.diff == 2:
			b.mhp = int(b.mhp * 1.25)
		b.hp = b.mhp
		b.atk = (20 + 4.0 * lv) * q.atk * [.65, 1.0, 1.25][int(M.opts.diff)]
		b.def = 6 + 1.9 * lv
		b.spi = b.atk
		b.pace = q.sp
		b.w = q.w
		b.h = q.h
		b.fly = q.get("fly", 0)
		b.y = b.fly
		b.x = 440 + n * 52 + (20 if q.has("boss") else 0)
		b.dir = -1
		b.cd = 50 + n * 34 + randi() % 30
		if amb and n % 2:
			b.x = 90 - n * 10
			b.dir = 1
		F.append(b)
		n += 1
	state = "fight"
	cam = clampf(ctl.x - 130, 0, LEN - 320)
	M.S.battles += 1
	var mus: String = c.get("music", "")
	if mus == "":
		mus = "battle%d" % [1 if M.ch() < 3 else 2 if M.ch() < 4 else 3]
	M.music(mus)
	M.push(self)
	M.fade = 1.0
	M.fade_to = 0
	M.fade_sp = .06
	M.fade_col = Color(1, .97, .86)
	if M.S.battles == 1:
		show_tip("%s attacks. Hold %s to guard. Arrows move." % [M.kn("atk"), M.kn("no")])

func show_tip(s):
	tip = s
	tip_t = 420
func heroes(alive := true) -> Array:
	return F.filter(func(b): return b.team == 0 and (not alive or not b.dead))
func foes() -> Array:
	return F.filter(func(b): return b.team == 1 and not b.dead)
func held_foe():
	for b in F:
		if b.team == 1 and b.hold > 0 and not b.dead:
			return b
	return null
func held_friend():
	for b in F:
		if b.team == 0 and b.hold > 0 and not b.dead:
			return b
	return null
func say(b, s, n := 100):
	slips.append([b, s, n])

# ================= the clock
func later(n: int, s: String, p := 1.0, v := 1.0):  # a sound that comes n ticks from now
	snds.append([n, s, p, v])
func pause(n: int, a = null, e = null):  # a hit pause; shorter when it isn't yours
	stop = maxi(stop, n if a == null or a == ctl or e == ctl else n / 3)
func bits(x, y, dir, n: int, sp := 3.0, amb := false, low := false):  # chips that fly off a blow, or dust along the floor
	for i in n:
		var a = randf_range(-.5, 1.1) if not low else randf_range(.1, .5)
		var v = sp * randf_range(.5, 1.2)
		fxs.append({"k": "dust" if low else "bit", "x": x, "y": y, "vx": cos(a) * v * (dir if randf() < .8 else -dir), "vy": sin(a) * v + (.8 if not low else .2), "t": 0, "n": randi_range(12, 22) if not low else randi_range(14, 24), "d": 1, "c": Color(1, .85, .45) if amb else Color.WHITE})
func tick():
	for i in range(snds.size() - 1, -1, -1):
		snds[i][0] -= 1
		if snds[i][0] <= 0:
			M.sfx(snds[i][1], snds[i][2], snds[i][3])
			snds.remove_at(i)
	if tip_t > 0:
		tip_t -= 1
	for i in range(nums.size() - 1, -1, -1):
		var q = nums[i]
		q.t += 1
		if q.t > 0:
			q.y += q.vy
			q.vy += .09
			if q.t > q.n:
				nums.remove_at(i)
	for i in range(fxs.size() - 1, -1, -1):
		fxs[i].t += 1
		if fxs[i].t >= fxs[i].n:
			fxs.remove_at(i)
	for i in range(slips.size() - 1, -1, -1):
		slips[i][2] -= 1
		if slips[i][2] <= 0:
			slips.remove_at(i)
	if state == "win":
		win_tick()
		return
	if state == "lose":
		lose_tick()
		return
	if state == "end":
		st += 1
		return
	if menu_on:
		menu_tick()
		return
	if M.hit.men or M.hit.start:
		menu_on = true
		msel = 0
		mpage = ""
		M.sfx("ok")
		M.eat()
		return
	if intro > 0:
		intro -= 1
	if stop > 0:  # nothing pressed during a hit pause is lost
		stop -= 1
		for k in ["atk", "ok", "l1", "r1", "up"]:
			if M.hit[k]:
				buf[k] = true
		return
	for k in buf:
		M.hit[k] = true
	buf.clear()
	if slow > 0:
		slow -= 1
		if slow % 2:
			return
	t += 1
	if dim > 0:
		dim -= 1
	if verse_t > 0:
		verse_t -= 1
	if wall_t > 0:
		wall_t -= 1
	if smoke_t > 0:
		smoke_t -= 1
	if plant != null:
		plant[1] -= 1
		if plant[1] <= 0:
			plant = null
	for b in F.duplicate():
		body_tick(b)
	shot_tick()
	separate()
	boss_tick()
	var hf = held_foe()
	M.mel_to = 0.0 if hf != null or held_friend() != null else 1.0
	var tx: float = ctl.x
	var tg = ctl.tgt if ctl.tgt != null and not ctl.tgt.dead else null
	if tg != null:
		tx = lerpf(ctl.x, tg.x, .42)
	cam = lerpf(cam, clampf(clampf(tx - 160, ctl.x - 262, ctl.x - 58), 0, LEN - 320), .08)
	if cfg.has("until") and (heroes().is_empty() or F.any(func(q): return q.team == 1 and q.hp < q.mhp * float(cfg.until))):
		cut_short()
		return
	if foes().is_empty():
		if slow == 0:
			win()
	elif heroes().is_empty():
		state = "lose"
		st = 0
		over_sel = 0
		M.music("-")
		M.mel_to = 1

func cut_short():  # a fight the story ends early, whoever was ahead
	if heroes().size():
		win()
		M.music("-")
	leave(true)

func body_tick(b):
	if b.dead:
		b.deadt += 1
		b.y = max(0.0, b.y - 3)
		return
	if b.white > 0:
		b.white -= 1
	if b.facet > 0:
		b.facet -= 1
		if b.facet == 0:
			b.face = "base"
	if b.immune > 0:
		b.immune -= 1
	if b.hold > 0:
		b.hold -= 1
		if b.hold == 0:
			release(b, false)
		return
	for k in b.ks.keys():
		b.ks[k] -= 1
		if b.ks[k] <= 0:
			b.ks.erase(k)
	for k in b.bufs.keys():
		b.bufs[k] -= 1
		if b.bufs[k] <= 0:
			b.bufs.erase(k)
	if b.ks.has("burn") and t % 40 == 0:
		hurt_plain(b, max(1, int(b.mhp * (.012 if b.team == 0 else .02 if not b.f.has("boss") else .003))), "fire")
	if b.ks.has("skip") and randi() % 90 == 0:
		b.x = clampf(b.x + 26 * b.dir, 20, LEN - 20)
		M.sfx("skip")
	if b.inv > 0:
		b.inv -= 1
	if b.brkcd > 0:
		b.brkcd -= 1
	if b.sat2 > 0:
		b.sat2 -= 1
	var sl = .55 if b.ks.has("slow") else 1.0
	b.sat = 0
	b.t += 1
	if b.brk > 0:
		b.brk -= 1
		var k: float = 1.0 - abs(b.brk - 20) / 20.0
		b.z = b.goal_z() * min(1.0, k * 2.2) if false else (b.get_meta("bz", 1.0)) * min(1.0, k * 2.2)
		if b.brk == 0:
			b.z = 0
	# gravity
	if b.fly == 0 or b.st in ["hurt", "down"]:
		if b.y > 0 or b.vy > 0:
			b.vy -= .32
			b.y += b.vy
			if b.y <= 0:
				b.y = 0
				land(b)
				b.vy = 0
				if b.st == "jump":
					set_st(b, "idle")
	elif b.mv == null:
		b.y = lerpf(b.y, b.fly + sin(t * .06 + b.x) * 4, .08)
	b.x += b.vx
	if b.y <= 0:
		b.vx *= .8
	if b.x < 16 or b.x > LEN - 16:
		b.x = clampf(b.x, 16, LEN - 16)
	match b.st:
		"hurt":
			if b.t > 20 and b.y <= 0:
				set_st(b, "idle")
		"down":
			if b.t > 55 and b.y <= 0:
				set_st(b, "idle")
				b.inv = 30
		"mv":
			move_tick(b, sl)
		_:
			if b.team == 0 and foes().is_empty():
				b.t = 0 if b.st == "run" else b.t
				set_st(b, "idle" if b.y <= 0 else b.st)
			elif b.team == 0 and b == ctl:
				control(b)
			elif b.team == 0:
				friend_ai(b)
			else:
				foe_ai(b, sl)
func land(b):
	if b.vy > -2:
		return
	bits(b.x, 1, 1, 3, 1.6, false, true)
	bits(b.x, 1, -1, 3, 1.6, false, true)
	M.sfx("land", randf_range(.9, 1.1), .5 if b.st == "jump" else .9)
	if b.st == "down" and b.f != null and b.f.has("boss"):
		M.shake = max(M.shake, 3)
func set_st(b, s):
	if b.st == s:
		return
	if s == "run" and b.y <= 0:
		bits(b.x, 1, -b.dir, 3, 1.4, false, true)
		if b == ctl:
			M.sfx("step", randf_range(.9, 1.1), .35)
	b.st = s
	b.t = 0
func busy(b) -> bool:
	return b.st in ["mv", "hurt", "down"] or b.hold > 0 or b.dead

func separate():
	for i in F.size():
		for j in range(i + 1, F.size()):
			var a = F[i]
			var b = F[j]
			if a.dead or b.dead or a.brk > 0 or b.brk > 0 or abs(a.y - b.y) > 34:
				continue
			var need: float = (a.w + b.w) * (.95 if a.team != b.team else 1.25 if a.st != "mv" and b.st != "mv" else .7)
			var d: float = b.x - a.x
			if abs(d) < need:
				var s = 1.0 if d >= 0 else -1.0
				var push: float = (need - abs(d)) * .25
				if a.team != b.team:
					push = (need - abs(d)) * .5
				var ma: float = 0.0 if a.hold > 0 or (a.team == 1 and a.f.has("boss")) else 1.0
				var mb: float = 0.0 if b.hold > 0 or (b.team == 1 and b.f.has("boss")) else 1.0
				if ma + mb == 0:
					continue
				a.x -= s * push * ma * 2 / (ma + mb)
				b.x += s * push * mb * 2 / (ma + mb)
	if plant != null:
		for b in foes():
			if abs(b.x - plant[0]) < b.w + 6:
				b.x = plant[0] + (b.w + 6) * (1 if b.x > plant[0] else -1)

# ================= moves
func start(b, mv: Dictionary, id := ""):
	b.mv = mv
	b.mt = 0
	b.hits = {}
	b.flid = id
	b.fin = false
	set_st(b, "mv")
	b.t = 0
func hero_swing(b, kind: String):
	var r: float = b.rng
	if b.wpn == "bow":
		start(b, {"w": 12, "len": 26, "shot": "arrow", "pow": .8, "p": [[0, "a1"], [5, "a2"], [12, "a3"]], "basic": 1})
		return
	var fast: float = clampf(b.pace, .75, 1.3)
	var P: Array
	var h: Array
	var L = int(22 / fast)
	var a = int(9 / fast)
	match kind:
		"1":
			P = [[0, "a1"], [a - 3, "a2"], [a, "a3"]]
			h = [[a, -4, r, .55, 1.2, 0]]
		"2":
			P = [[0, "c1"], [a, "c2"]]
			h = [[a, -4, r, .55, 1.2, 0]]
		"3":
			P = [[0, "b1"], [a + 2, "b2"]]
			h = [[a + 2, -4, r + 4, .85, 5, 2.6]]
			L += 8
		"up":
			P = [[0, "b1"], [a, "b2"]]
			h = [[a, -4, r, .6, .6, 5]]
			L += 4
		"side":
			P = [[0, "c1"], [a, "c2"]]
			h = [[a, 0, r + 10, .75, 4, 0]]
			L += 4
		"air":
			P = [[0, "a1"], [a - 4, "a3"]]
			h = [[a - 3, -8, r, .6, 1, -2]]
	start(b, {"w": a, "len": L, "hits": h, "p": P, "basic": 1, "step": 2.6 if kind == "side" else 1.1})
func use_fl(b, id: String) -> bool:
	if b.ks.has("quiet"):
		say(b, "...", 50)
		return false
	var q = D.FL[id]
	var c: float = q.cost
	if M.S.flags.get("tune_" + b.id + id, 0) == 1:
		c = int(c * .75)
	if b.verve < c or busy(b):
		return false
	b.verve -= c
	M.S.heroes[b.id].uses[id] = M.S.heroes[b.id].uses.get(id, 0) + 1
	start(b, q, id)
	M.sfx("fl")
	if q.has("say") and not q.has("chant"):
		say(b, q.say, 60)
	if q.has("chant"):
		verse = q.get("say", "")
		verse_t = q.chant + 40
		M.sfx("chant")
	if q.kind == "sig":
		dim = 30
		say(b, q.name + "!", 90)
	if b.tgt != null and not b.tgt.dead:
		b.dir = 1 if b.tgt.x > b.x else -1
	return true

func move_tick(b, sl):
	var m = b.mv
	if m == null:
		set_st(b, "idle")
		b.cd = 30
		return
	var was: int = b.mt
	b.mt += 1
	if sl < 1.0 and t % 2 == 0 and b.mt < m.get("w", 0):
		b.mt -= 1
	if b.mt == was:
		return
	var k: int = b.mt
	var w: int = m.get("w", 10)
	if b.hero and not m.has("basic"):
		var L: Array = b.get_meta("tr", [])
		L.append([round(b.x), round(GY - b.y + b.z * 13), Px[pose(b)], b.dir < 0])
		if L.size() > 9:
			L.pop_front()
		b.set_meta("tr", L)
	if m.has("step") and k > w - 6 and k < w + (30 if m.get("step") > 3.5 and b.team == 1 else 12):
		b.x = clampf(b.x + m.step * b.dir, 16, LEN - 16)
	if m.has("low") and k > w - 8:
		b.y = lerpf(b.y, 6, .16)
	if m.has("leap"):
		b.y = max(0.0, sin(clampf((k - w) / float(m.len - w - 14), 0, 1) * PI) * 78)
	if m.has("jump") and k == w:
		b.vy = m.jump
		b.y = 1
	if m.has("hits"):
		for i in m.hits.size():
			var h = m.hits[i]
			if k == h[0]:
				strike(b, m, h, i)
	if m.has("shot") and (k == w or (m.has("n") and k > w and (k - w) % 8 == 0 and (k - w) / 8 < m.n)):
		fire(b, m)
	if b.hero and m.has("kind"):
		hero_fx(b, m, k)
	if m.has("lever") and k == w:
		lever(b)
	if m.has("hang") and k == w:
		for i in 3:
			var tx: float = pick(heroes()).x + randf_range(-60, 60)
			shots.append({"x": b.x + 20 * b.dir, "y": 40.0 + randf_range(0, 40), "vx": 0.0, "vy": 0.0, "spr": "arrow", "own": b, "pow": .55, "hang": 1, "tx": clampf(tx + (90 if randf() < .5 else -90), 20, 780), "ty": randf_range(16, 60), "n": 9999, "hit": {}, "line": 1})
	if m.has("volley") and k == w:
		M.sfx("letgo")
		for s in shots:
			if s.has("hang") and s.own == b:
				s.erase("hang")
				var tg = pick(heroes())
				s.vx = 6.0 * (1 if tg.x > s.x else -1)
				s.n = 90
	if m.has("leak") and k == w:
		leak(b)
	if m.has("freeze") and k == w:
		freeze_one(b)
	if m.has("cheer") and k == w:
		for q in foes():
			q.bufs.atk = 400
			q.cd = min(q.cd, 20)
	if k >= m.len:
		b.set_meta("tr", [])
		b.mv = null
		b.fin = false
		set_st(b, "idle")
		b.cd = int(randf_range(50, 110) / (1.0 if M.opts.diff < 2 else 1.25)) if b.team == 1 else 0
		if b.hero and b.queued and b == ctl:
			b.queued = false

func strike(b, m, h, i):
	M.sfx("swish", randf_range(.9, 1.1), .6)
	var x0: float = b.x + h[1] * b.dir
	var x1: float = b.x + h[2] * b.dir
	if x0 > x1:
		var q = x0
		x0 = x1
		x1 = q
	if h[2] - h[1] < 100 and b.y < 40:
		fxs.append({"k": "arc", "x": b.x + (h[2] * .55) * b.dir, "y": b.y + 30, "t": 0, "n": 10, "d": b.dir, "c": elc(m.get("el", ""))})
	if m.has("big") or b.fin:
		M.shake = 3
		M.sfx("stomp", 1.2, .5)
		bits(b.x + h[2] * .7 * b.dir, 1, b.dir, 6, 2.4, false, true)
		fxs.append({"k": "puff", "x": b.x + h[2] * .7 * b.dir, "y": 2, "t": 0, "n": 24, "d": 1, "c": Color.WHITE})
	if m.has("ring"):
		fxs.append({"k": "ringbig", "x": b.x, "y": 30, "t": 0, "n": 30, "d": 1, "c": Color(.7, .95, .85)})
		M.sfx("bell")
	for e in F.duplicate():
		if e.dead or e == b:
			continue
		if e.team == b.team and not b.fin:
			continue
		if e.x + e.w < x0 or e.x - e.w > x1:
			continue
		if m.has("line") and not e.on_line():
			continue
		if e.brk > 6 and e.brk < 36 and not m.has("ring"):
			continue
		if e.y > 62 and not b.fly > 0 and not m.has("ring") and e.fly == 0:
			continue
		if abs(e.y - b.y) > 70:
			continue
		if b.team == 1 and b.id == "lull" and e.id == "sev":
			continue
		if m.has("ring") and b.team == 1:
			var hf = held_foe()
			if hf != null:
				say(b, "The ring breaks the Hold!", 80)
				release(hf, false)
		if m.has("seat") and e.team == 0:
			seat(b, e)
			continue
		if m.get("kind", "") == "hold":
			do_hold(b, e)
			break
		var pw: float = h[3]
		if b.fin and e.team == b.team:
			pw *= 2.6
		elif b.fin and e.team == 1 and b.team == 0:
			pw *= 1.0
		hit(b, e, pw, h[4], h[5], m.get("el", ""), m)
func fire(b, m):
	var y: float = b.y + (34 if b.h > 40 else 18)
	var sp: float = {"arrow": 7.5, "axe": 6.0, "knife": 8.0, "bolt": 6.0, "drop": 4.2, "shell": 5.0}.get(m.shot if m.has("shot") else m.spr, 6)
	M.sfx("shot")
	var k: String = m.shot if m.has("shot") else m.spr
	shots.append({"x": b.x + 16 * b.dir, "y": y, "vx": sp * b.dir, "vy": 0.0, "spr": k, "own": b, "pow": m.pow, "n": 80, "hit": {}, "el": m.get("el", ""), "st": m.get("st", ""), "line": 1, "pierce": m.has("pierce"), "back": m.has("back"), "fin": b.fin, "m": m})
func shot_tick():
	for i in range(shots.size() - 1, -1, -1):
		var s = shots[i]
		if s.has("hang"):
			s.x = lerpf(s.x, s.tx, .07)
			s.y = lerpf(s.y, s.ty, .07)
			continue
		if s.has("pin"):
			s.pin -= 1
			if s.pin <= 0:
				s.erase("pin")
				continue
		s.n -= 1
		s.x += s.vx
		s.y += s.vy
		if s.get("back", false) and s.n == 48:
			s.vx = -s.vx
			s.hit = {}
		if s.n <= 0 or s.x < -20 or s.x > LEN + 20:
			shots.remove_at(i)
			continue
		for e in F:
			if e.dead or s.hit.has(e):
				continue
			if e.team == s.own.team and not s.get("fin", false):
				continue
			if e == s.own or abs(e.x - s.x) > e.w + 6 or s.y > e.y + e.h + 4 or s.y < e.y - 6 or not e.on_line():
				continue
			if s.own.id == "lull" and e.id == "sev":
				continue
			s.hit[e] = 1
			hit(s.own, e, s.pow * (2.6 if e.team == s.own.team else 1.0), 2.5, 0, s.get("el", ""), s.get("m", {"st": s.get("st", "")}))
			if not s.get("pierce", false):
				shots.remove_at(i)
				break

func hero_fx(b, m, k):
	var kind: String = m.kind
	var at: int = m.chant if m.has("chant") else m.w
	if k != at and kind != "sig":
		return
	match kind:
		"hold":
			if m.has("rng"):
				var e = b.tgt if b.tgt != null and not b.tgt.dead else near_foe(b)
				if e != null and abs(e.x - b.x) < m.rng:
					fxs.append({"k": "ring", "x": e.x, "y": e.y + e.h / 2, "t": 0, "n": 20, "d": 1, "c": Color(1, .85, .45)})
					do_hold(b, e)
		"shot":
			pass
		"heal":
			var L: Array = heroes() if m.has("all") else [weakest()]
			for e in L:
				heal(e, int(b.spi * m.pow * (1.0 + .0 * k)))
				if m.has("guard"):
					e.bufs.wall = 420
					e.ks.clear()
			M.sfx("heal")
		"raise":
			for e in heroes(false):
				if e.dead:
					raise(e, .4)
					return
			heal(weakest(), int(b.spi * 1.5))
		"wall":
			wall_t = 420
			M.sfx("stone")
			for i in 5:
				fxs.append({"k": "rock", "x": b.x + (20 + i * 9) * b.dir, "y": 0, "t": -i * 3, "n": 60, "d": 1, "c": Color.WHITE})
		"plant":
			plant = [b.x + 34 * b.dir, 240]
			M.sfx("stone")
			for e in foes():
				if abs(e.x - plant[0]) < 60:
					hit(b, e, .8, 7, 2, "stone", m)
		"call":
			M.sfx("whistle")
			for e in heroes():
				if e != b:
					e.verve = min(100.0, e.verve + 15)
					e.bufs.rush = 420
					e.tgt = b.tgt
		"buff":
			smoke_t = 120
			M.sfx("smoke")
			for i in 6:
				fxs.append({"k": "puff", "x": b.x + randf_range(-60, 60), "y": randf_range(0, 30), "t": -i * 2, "n": 40, "d": 1, "c": Color(.85, .85, .9)})
		"area":
			var L: Array = foes()
			dim = 26
			if m.has("one"):
				var e = b.tgt if b.tgt != null and not b.tgt.dead and b.tgt.team == 1 else near_foe(b)
				L = [e] if e != null else []
			elif m.get("el", "") == "frost":
				L = L.filter(func(e): return abs(e.x - b.x) < 260)
			for e in L:
				spellfx(e, m.get("el", ""))
				var o: float = b.atk
				b.atk = b.spi if b.id != "tor" else b.atk
				hit(b, e, m.pow, 1, 1.5, m.get("el", ""), m)
				b.atk = o
			M.sfx({"fire": "fire", "frost": "frost", "storm": "storm"}.get(m.get("el", ""), "shot"))
		"sig":
			if k == m.w:
				M.sfx("hold")
				for e in foes():
					if not e.f.has("boss") or e.immune == 0:
						e.hold = 95
						e.hmax = 95
						e.kept.clear()
			if k > m.w and k < m.len - 24 and k % 6 == 0:
				for e in foes():
					e.hold = max(e.hold, 30)
					keep(e, dmg(b, e, m.pow / 9.0, "") , b)
					fxs.append({"k": "star", "x": e.x + randf_range(-14, 14), "y": e.y + randf_range(8, e.h), "t": 0, "n": 10, "d": 1, "c": Color.WHITE})
				M.sfx("hit", randf_range(.9, 1.4))
			if k == m.len - 22:
				for e in foes():
					e.kel = m.get("el", "")
					release(e, true)

func spellfx(e, el):
	match el:
		"fire":
			for i in 4:
				fxs.append({"k": "flame", "x": e.x + (i - 1.5) * 12, "y": 0, "t": -i * 3, "n": 34, "d": 1, "c": Color.WHITE})
		"frost":
			for i in 3:
				fxs.append({"k": "shard", "x": e.x + (i - 1) * 16, "y": 0, "t": -i * 3, "n": 40, "d": 1, "c": Color.WHITE})
		"storm":
			for i in 5:
				fxs.append({"k": "bolt", "x": e.x, "y": i * 28, "t": 0, "n": 16, "d": 1, "c": Color.WHITE})
		_:
			fxs.append({"k": "star", "x": e.x, "y": 30, "t": 0, "n": 14, "d": 1, "c": Color.WHITE})
func elc(el) -> Color:
	return {"fire": Color(1, .7, .35), "frost": Color(.7, .92, 1), "storm": Color(1, .97, .6), "stone": Color(.85, .74, .6)}.get(el, Color.WHITE)

# ================= harm
func dmg(a, e, pw: float, el) -> int:
	var d: float = max(a.atk * .22, a.atk - e.def * .5) * pw * randf_range(.95, 1.05)
	if a.bufs.has("atk"):
		d *= 1.25
	if a.bufs.has("rush"):
		d *= 1.2
	return int(max(1, d))
func hit(a, e, pw, kb, up, el, m):
	if e.inv > 0 or e.dead:
		return
	if e.team == 0 and smoke_t > 0:
		num(e, "miss", Color(.8, .8, .9))
		return
	if phase == 3 and e.id == "steer":
		num(e, "0", Color(.8, .8, .8))
		M.sfx("clank")
		return
	var d = dmg(a, e, pw, el)
	if a.hero:
		a.verve = min(100.0, a.verve + (2 + (1 if M.has_fx(a.id, "hitverve") else 0)) * (1.0 if m.has("basic") else .5))
		if a == ctl:
			hud.combo = hud.get("combo", 0) + 1
			hud.ct = 90
	if e.hold > 0:
		if el != "":
			e.kel = el
			if el == "frost" and not e.get_meta("fr", false):
				e.hold += 90
				e.hmax = max(e.hmax, e.hold)
				e.set_meta("fr", true)
		keep(e, d, a)
		bits(e.x - e.w * .6 * sign(e.x - a.x), e.y + e.h * randf_range(.3, .7), -sign(e.x - a.x), 3, 2.0, true)
		pause(4, a, e)
		return
	var guard: bool = e.st == "guard" and (a.x - e.x) * e.dir > 0 and el != "stone"
	if guard:
		if e.gt < 12:
			num(e, "Clean!", Color(1, .95, .6))
			M.sfx("parry")
			e.verve = min(100.0, e.verve + (9 if e.hero and M.has_fx(e.id, "guard") else 5))
			pause(9, a, e)
			M.shake = 1.5
			fxs.append({"k": "ring", "x": e.x + e.w * e.dir, "y": e.y + e.h * .55, "t": 0, "n": 14, "d": 1, "c": Color.WHITE})
			bits(e.x + e.w * e.dir, e.y + e.h * .55, e.dir, 8, 3.4)
			e.gt = 0
			return
		d = int(max(1, d * .25))
		kb *= .5
		up = 0
		M.sfx("guard", randf_range(.95, 1.08))
	var heavy: bool = not guard and (d >= e.mhp * .12 or m.has("big") or a.fin or up > 2.4)
	if not guard:
		M.sfx("hitbig" if heavy else "hit", randf_range(.92, 1.08), 1.0 if a == ctl or e == ctl else .6)
	if e.team == 0 and (wall_t > 0 or e.bufs.has("wall")):
		d = int(max(1, d * .5))
	if e.id == "crane" and e.get_meta("dead_stop", 0) > 0:
		d = int(d * 1.7)
	if e.team == 1 and e.st == "down":
		d = int(d * 1.1)
	pause(4 if guard else 10 if heavy else 6, a, e)
	if heavy and (a == ctl or e == ctl):
		M.shake = max(M.shake, 2.0)
	e.white = 5
	bits((e.x + clampf(a.x, e.x - e.w, e.x + e.w)) / 2, e.y + e.h * .5, 1 if e.x >= a.x else -1, 3 if guard else 9 if heavy else 5, 3.8 if heavy else 2.8, el == "fire")
	fxs.append({"k": "star", "x": (e.x + clampf(a.x, e.x - e.w, e.x + e.w)) / 2, "y": e.y + e.h * .5 + randf_range(-8, 8), "t": 0, "n": 12, "d": 1, "c": elc(el)})
	take(e, d, a, el)
	if e.dead:
		return
	var s: String = m.get("st", "")
	if el == "fire" and s == "":
		s = "burn"
		if el == "frost" and s == "":
			s = "slow"
	if s != "" and not guard and randf() < (.5 if a.hero else .4):
		afflict(e, s)
	if guard:
		e.vx += kb * .5 * sign(e.x - a.x)
		return
	var dirk: float = sign(e.x - a.x)
	if dirk == 0:
		dirk = 1
	if e.team == 1 and e.f.has("poise"):
		e.poise += 1 + (3 if el == "storm" else 0)
		if e.poise < (9 if e.f.has("boss") else 4):
			return
		e.poise = 0
		if e.f.has("boss"):
			e.vx = dirk * 2
			e.immune = 0
	elif e.team == 1:
		if e.sat2 > 0:
			return
		e.poise += 1
		if e.poise >= 5:
			e.poise = 0
			e.sat2 = 95
			e.cd = 4
	if e.st == "mv" and e.mv != null and e.mv.has("chant"):
		if e.hero and M.has_fx(e.id, "steady") and not e.once:
			e.once = true
			return
		num(e, "Broken off", Color(.8, .8, .9))
		verse_t = 0
	if e.st == "mv" and e.hero and e.mv.get("kind", "") == "sig":
		return
	e.mv = null
	e.vx += kb * dirk
	if up > 0:
		e.vy = up
		e.y = max(e.y, 1)
		set_st(e, "down" if up > 2.4 else "hurt")
	else:
		set_st(e, "hurt")
	e.t = 0
	e.face = "shut"
	e.facet = 30
func afflict(e, s):
	if e.team == 1 and e.f.has("boss") and s in ["skip", "quiet", "shaken"]:
		return
	if s == "quiet" and e.team == 1:
		return
	if not e.ks.has(s):
		num(e, {"burn": "Burning", "slow": "Slowed", "shaken": "Shaken", "skip": "Skipping", "quiet": "Quiet"}[s], Color(1, .85, .6), -12)
	e.ks[s] = {"burn": 240, "slow": 300, "shaken": 360, "skip": 600, "quiet": 900}[s]
	if s == "quiet" and e == ctl and M.S.party.size() > 1:
		show_tip("Quiet: a friend’s Call wakes your Graver (%s with %s)." % [M.kn("l2"), M.kn("atk")])
func hurt_plain(e, d, el):
	e.hp -= d
	num(e, str(d), Color(1, .7, .4))
	if e.hp <= 0:
		if e.team == 0:
			e.hp = 1
		else:
			die(e, null)
func take(e, d, a, el := ""):
	if a != null and a.hero:
		stats.dealt += d
	if e.team == 0:
		stats.taken += d
		e.verve = min(100.0, e.verve + 2)
	e.hp -= d
	num(e, str(d), Color(1, .45, .38) if e.team == 0 else elc(el) if el != "" else Color(1, .98, .9))
	if e.hp <= 0:
		if e.hero and M.has_fx(e.id, "once") and not e.has_meta("used"):
			e.hp = 1
			e.set_meta("used", 1)
			say(e, "Not yet!", 80)
			return
		die(e, a)
func die(e, a):
	if e.id == "steer" and phase < 3:
		e.hp = 1
		return
	e.hp = 0
	e.dead = true
	e.deadt = 0
	e.mv = null
	e.hold = 0
	e.st = "down"
	e.y = max(0, e.y)
	if e.team == 1:
		if foes().is_empty() and state == "fight" and not cfg.has("until"):  # the last one falls slowly
			stop = 20
			slow = 44
			M.shake = 4
			later(20, "drum", .7, 1.0)
		M.sfx("fell")
		fxs.append({"k": "puff", "x": e.x, "y": 8, "t": 0, "n": 30, "d": 1, "c": Color.WHITE})
		if (e.f.has("late") or e.f.has("man")) and randf() < .6:
			say(e, ["All right! All right!", "I give up!", "Is it... over?", "I’d like to go home."][randi() % 4], 90)
	else:
		M.sfx("down")
		e.face = "shut"
		say(e, "...", 60)
		if e == ctl:
			for h in heroes():
				ctl = h
				show_tip("You are now %s." % h.name)
				break
func num(e, s, c, dy := 0):
	nums.append({"x": e.x + randf_range(-8, 8), "y": -(e.y + e.h + 4) + dy, "vy": -1.5, "t": 0, "n": 44, "s": s, "c": c})
func heal(e, n):
	if e == null or e.dead:
		return
	e.hp = min(e.mhp, e.hp + n)
	num(e, "+%d" % n, Color(.6, 1, .62))
	fxs.append({"k": "ring", "x": e.x, "y": 26, "t": 0, "n": 20, "d": 1, "c": Color(.6, 1, .7)})
	e.face = "smile"
	e.facet = 50
func raise(e, k):
	e.dead = false
	e.hp = int(e.mhp * k)
	e.st = "idle"
	e.inv = 90
	e.y = 0
	M.sfx("heal")
	num(e, "Up!", Color(1, .95, .6))

# ================= stop, load, let go
func cap(b) -> int:
	var r: int = M.bond(b.id)
	return (24 if r >= 5 else 18 if r >= 4 else 12) + (4 if M.has_fx(b.id, "kept") else 0)
func do_hold(b, e):
	var mx = 2 if M.flag("twoholds") else 1
	if e.immune > 0:
		num(e, "It shrugs it off", Color(.9, .85, .7))
		return
	if foes().filter(func(q): return q.hold > 0).size() >= mx and e.hold == 0:
		num(e, "Only one Hold", Color(.9, .85, .7))
		return
	var n = 180 + (30 if M.bond(b.id) >= 3 else 0) + (30 if M.has_fx(b.id, "long") else 0) + (60 if M.opts.diff == 0 else 0)
	if e.f.has("boss"):
		n = int(n * .8)
	e.hold = n
	e.hmax = n
	e.kept.clear()
	e.kel = ""
	e.touched = false
	e.set_meta("fr", false)
	e.vx = 0
	stop = 8
	M.sfx("hold")
	fxs.append({"k": "ringbig", "x": e.x, "y": e.h / 2, "t": 0, "n": 24, "d": 1, "c": Color(1, .85, .45)})
	holdsused += 1
	if holdsused == 1 and not M.flag("t_let"):
		show_tip("Pile on hits, then step clear and press %s to Let Go." % M.kn("r1"))
		M.setf("t_let")
func keep(e, d, a):
	var c = cap(a) if a.hero else 12
	if e.kept.size() >= c:
		M.sfx("clank", 1.3, .5)
		return
	e.kept.append([d, randf_range(-e.w * .8, e.w * .8), randf_range(e.h * .2, e.h * .95)])
	M.sfx("tick", .8 + e.kept.size() * .05)
	e.white = 3
func kept_total(e, full := true) -> int:
	var s = 0.0
	for k in e.kept:
		s += k[0]
	return int(s * (1 + .06 * e.kept.size()) * (1.2 if e.kel == "fire" else 1.0) * (1.0 if full else .5))
func release(e, full):
	var n = kept_total(e, full)
	var c: int = e.kept.size()
	e.hold = 0
	e.immune = 240 if e.team == 1 and e.f.has("boss") else 20
	if full:
		M.sfx("letgo")
		stop = 15
	if e.team == 0:
		e.kept.clear()
		set_st(e, "idle")
		e.inv = 40
		return
	for i in c:
		var k = e.kept[i]
		nums.append({"x": e.x + k[1], "y": -(e.y + k[2]), "vy": -2.4 - i * .05, "t": -14 - i * 3, "n": 40, "s": str(k[0]), "c": Color(1, .9, .55)})
		fxs.append({"k": "star", "x": e.x + k[1], "y": e.y + k[2], "t": -14 - i * 3, "n": 10, "d": 1, "c": elc(e.kel)})
	if c > 0 and full:
		M.shake = min(6.0, 2 + c * .3)
		stats.rel = max(stats.rel, n)
		for i in min(c, 14):
			later(15 + i * 3, "drum", .85 + i * .035, .7)
	e.kept.clear()
	if e.mv != null and e.kel != "stone":  # the swing still comes
		e.fin = true
		e.mt = max(e.mt, e.mv.get("w", 10) - 7)
	elif e.kel == "stone":
		e.mv = null
		e.vy = 3
		e.y = 1
		set_st(e, "down")
	if n > 0:
		if e.kel == "storm":
			for q in foes():
				if q != e and abs(q.x - e.x) < 120:
					spellfx(q, "storm")
					take(q, int(n / 3.0), ctl, "storm")
		num(e, str(n), Color(1, .8, .3), -14)
		nums[-1].t = -14 - c * 3
		if full:
			later(16 + c * 3, "hitbig", .8)
			bits(e.x, e.h * .5, 1, 8, 4.5, true)
			bits(e.x, e.h * .5, -1, 8, 4.5, true)
		e.hp -= n
		stats.dealt += n
		if e.hp <= 0:
			if e.mv != null and full:
				e.hp = 1
				e.set_meta("doomed", 1) if false else die(e, ctl)
			else:
				die(e, ctl)
		elif e.f.has("boss") and c >= 5:
			e.vx = 4.0 * (1 if e.x > ctl.x else -1)
func touch(b, e):  # each Graver does something different to a held foe
	if e == null:
		return
	M.sfx("touch")
	match b.id:
		"caz":
			release(e, true)
		"sev":
			var away: float = 1.0 if e.x > b.x else -1.0
			var nb = null
			for q in foes():
				if q != e and (nb == null or abs(q.x - e.x) < abs(nb.x - e.x)):
					nb = q
			if nb != null:
				away = sign(nb.x - e.x) if abs(nb.x - e.x) > 30 else away
			e.x = clampf(e.x + 64 * away, 30, LEN - 30)
			num(e, "Shift", Color(.7, .85, 1))
		"zen":
			var o = ["fire", "frost", "storm", "stone"]
			e.kel = o[(o.find(e.kel) + 1) % 4]
			if e.kel == "frost":
				e.hold += 60
				e.hmax = max(e.hmax, e.hold)
			spellfx(e, e.kel)
			num(e, e.kel.capitalize(), elc(e.kel))
		"bri":
			keep(e, dmg(b, e, .8, ""), b)
			keep(e, dmg(b, e, .8, ""), b)
			if not e.stolen and e.f.has("drop"):
				e.stolen = true
				M.give(e.f.drop)
				num(e, M.iname(e.f.drop), Color(.7, 1, .8))
		"eva":
			e.dir = -e.dir
			num(e, "Turn", Color(1, .95, .8))
		"tor":
			for s in shots:
				if s.own.team == 1:
					s.pin = 200
			keep(e, dmg(b, e, .9, ""), b)
			num(e, "Pin", Color(.8, .85, .95))
func outline(e):  # where a big or held swing will land
	if e.dead or e.mv == null or not e.mv.has("hits") or e.mv.hits.is_empty():
		return null
	if e.hold == 0 and not e.fin and not (e.mv.has("big") and e.mt < e.mv.hits[0][0]):
		return null
	var h = null
	for q in e.mv.hits:
		if e.mt < q[0] or e.hold > 0:
			h = q
			break
	if h == null:
		return null
	var a: float = e.x + h[1] * e.dir
	var b: float = e.x + h[2] * e.dir + e.mv.get("step", 0) * 10 * e.dir
	return [min(a, b), max(a, b)]

# ================= who does what
func pick(L: Array):
	return L[randi() % L.size()] if L.size() else ctl
func near_foe(b):
	var r = null
	for e in foes():
		if r == null or abs(e.x - b.x) < abs(r.x - b.x):
			r = e
	return r
func weakest():
	var r = null
	for e in heroes():
		if r == null or float(e.hp) / e.mhp < float(r.hp) / r.mhp:
			r = e
	return r
func walk_to(b, x: float, gap := 4.0) -> bool:
	var d = x - b.x
	if abs(d) <= gap:
		return true
	var v: float = (2.5 if b.hero else 1.25 * b.pace) * (clampf(b.pace, .8, 1.25) if b.hero else 1.0) * (.55 if b.ks.has("slow") else 1.0)
	b.x += clampf(d, -v, v)
	b.dir = 1 if d > 0 else -1
	b.anim += v * .075
	set_st(b, "run")
	return false
func line_break(b):
	if b.brk > 0 or b.brkcd > 0 or b.verve < 5 or busy(b):
		return
	b.verve -= 5
	b.brk = 40
	b.brkcd = 70
	b.set_meta("bz", -1.0 if M.held.up and b == ctl else 1.0)
	b.ks.erase("burn")
	M.sfx("swish", .7)

func control(b):
	if hud.get("ct", 0) > 0:
		hud.ct -= 1
		if hud.ct == 0:
			hud.combo = 0
	if b.tgt == null or b.tgt.dead:
		b.tgt = near_foe(b)
	if b.tgt == null:
		return
	if M.opts.control == 2:
		auto_hero(b)
		return
	if M.hit.r2:
		var L = foes()
		L.sort_custom(func(p, q): return p.x < q.x)
		b.tgt = L[(L.find(b.tgt) + 1) % L.size()]
		M.sfx("cur")
	if M.held.l2:
		var fr = F.filter(func(q): return q.team == 0 and q != b)
		var i = 0
		for k in ["atk", "ok", "no"]:
			if M.hit[k] and i < fr.size():
				call_friend(fr[i])
				M.eat()
				i += 1
		return
	if M.hit.r1:
		var hf = held_friend()
		var he = held_foe()
		if hf != null and (he == null or b.id == "caz") and "caz" == b.id:
			release(hf, true)
			say(hf, "Thank you!", 60)
			return
		if he != null:
			touch(b, he if b.tgt.hold == 0 else b.tgt)
			return
	if M.hit.l1:
		line_break(b)
	var assist: bool = M.opts.control == 1
	var mvx = int(M.held.right) - int(M.held.left)
	if M.hit.ok and b.y < 20:
		var s = "n"
		if M.held.l1:
			s = "l"
		elif M.held.r1:
			s = "r"
		elif M.held.up:
			s = "u"
		elif M.held.down:
			s = "d"
		elif mvx != 0:
			s = "s"
		var id = M.S.heroes[b.id].slots.get(s, M.S.heroes[b.id].slots.get("n", ""))
		if id != "":
			b.dir = 1 if b.tgt.x > b.x else -1
			if not use_fl(b, id):
				M.sfx("no")
				if b.verve < D.FL[id].cost:
					hud.low = 30
			else:
				return
	if M.hit.atk:
		b.queued = true
		b.set_meta("qt", t)
	if b.queued:
		if t - int(b.get_meta("qt", 0)) > 40:
			b.queued = false
		var gap: float = abs(b.tgt.x - b.x) - b.tgt.w
		if assist and gap > b.rng - 8 and b.y <= 0:
			walk_to(b, b.tgt.x - (b.tgt.w + b.rng - 12) * sign(b.tgt.x - b.x))
			b.set_meta("qt", t)
			return
		b.queued = false
		if mvx == 0 or b.y > 0 or assist:
			b.dir = 1 if b.tgt.x > b.x else -1
		var kd = "air" if b.y > 4 else "up" if M.held.up else "side" if mvx != 0 and not assist else ["1", "2", "3"][b.combo % 3]
		b.combo = b.combo + 1 if t - int(b.get_meta("ct", -99)) < 40 else 1
		b.set_meta("ct", t + 20)
		hero_swing(b, kd)
		return
	if M.held.no and b.y <= 0 and not b.ks.has("shaken"):
		if b.st != "guard":
			b.gt = 0
		b.gt += 1
		set_st(b, "guard")
		if mvx != 0:
			b.dir = mvx
		return
	if assist and b.y <= 0:
		for e in foes():
			var o = outline(e)
			if e.mv != null and e.hold == 0 and e.mt > e.mv.get("w", 9) - 8 and e.mt < e.mv.len - 20 and abs(e.x - b.x) < 110 and mvx == 0:
				b.gt += 1
				set_st(b, "guard")
				b.dir = 1 if e.x > b.x else -1
				return
	if M.hit.up and b.y <= 0 and not M.held.l1:
		b.vy = 5.4
		b.y = 1
		set_st(b, "jump")
		M.sfx("jump")
	if mvx != 0:
		var v: float = (2.0 if b.y <= 0 else 1.7) * clampf(b.pace, .8, 1.25) * (.55 if b.ks.has("slow") else 1.0)
		if M.held_t.right > 14 or M.held_t.left > 14:
			v *= 1.35
		b.x += v * mvx
		b.dir = mvx
		b.anim += v * .075
		if b.y <= 0:
			set_st(b, "run")
	elif b.y <= 0:
		set_st(b, "idle")
		b.dir = 1 if b.tgt.x > b.x else -1

func call_friend(f):
	if f == null or f.dead:
		return
	if f.ks.has("quiet"):
		f.ks.erase("quiet")
		say(f, D.HEROES[f.id].graver + "! Wake up!", 80)
		M.sfx("heal")
		return
	var id = M.S.heroes[f.id].slots.get("n", "")
	if id == "":
		return
	if D.FL[id].kind == "heal" and weakest().hp > weakest().mhp * .8:
		for q in M.S.heroes[f.id].slots.values():
			if D.FL[q].kind in ["area", "hit", "shot"]:
				id = q
				break
	f.verve = min(100.0, f.verve + 5)
	if f.st in ["hurt", "guard", "run"]:
		set_st(f, "idle")
	f.tgt = ctl.tgt
	if not use_fl(f, id):
		say(f, "Not yet!", 40)
	else:
		M.sfx("whistle", 1.3, .5)
	if phase == 3:
		finish_call()

func can_fl(b, id) -> bool:
	return b.verve >= D.FL[id].cost and not M.S.heroes[b.id].off.has(id) and not b.ks.has("quiet")
func has_kind(b, kinds: Array) -> String:
	for id in M.known(b.id):
		if D.FL[id].kind in kinds and can_fl(b, id):
			return id
	return ""
func friend_ai(b):
	b.think -= 1
	if b.think > 0 and b.goal == null and b.st != "guard":
		return
	if b.think <= 0:
		b.think = 10
	if b.y > 0:
		return
	# step out of any white outline
	for e in foes():
		var o = outline(e)
		if o != null and b.x > o[0] - 12 and b.x < o[1] + 12 and (e.hold > 0 and e.hold < 60 or e.hold == 0) :
			var go: float = o[0] - 22 if b.x < (o[0] + o[1]) / 2 or e.hold == 0 and e.dir == 1 and o[0] > 60 else o[1] + 22
			if go < 24:
				go = o[1] + 22
			if e.hold == 0 and abs(go - b.x) > 40 and b.verve >= 5 and b.brkcd == 0 and e.mv.hits[0][0] - e.mt < 10:
				line_break(b)
				return
			walk_to(b, clampf(go, 20, LEN - 20))
			b.think = 0
			return
	if M.S.heroes[b.id].order != b.order:
		b.order = M.S.heroes[b.id].order
	var w = weakest()
	if w != null and w.hp < w.mhp * (.35 if b.order != "support" else .62):
		var hl = has_kind(b, ["heal"])
		if hl != "" and use_fl(b, hl):
			return
	for e in heroes(false):
		if e.dead:
			var rz = has_kind(b, ["raise"])
			if rz != "" and use_fl(b, rz):
				return
	var hf = held_foe()
	var tg = b.tgt
	if b.order in ["attack", "defend", "follow"] or tg == null or tg.dead:
		tg = ctl.tgt if b.order != "defend" and ctl.tgt != null and not ctl.tgt.dead and (b.order == "follow" or b.order == "attack" and t % 400 < 330) else near_foe(b)
	if hf != null:
		tg = hf
	if tg == null:
		return
	if hf == null:
		tg = in_way(b, tg)
	b.tgt = tg
	var d: float = abs(tg.x - b.x) - tg.w
	var back: bool = b.order == "support" or b.wpn == "bow"
	if hf != null and not hf.touched and b.id != "caz" and d < 130 and hf.kept.size() >= 2:
		hf.touched = true
		touch(b, hf)
		b.think = 20
		return
	if b.order == "holdme" and hf == null and tg.immune == 0:
		for e in foes():
			if e.mv != null and e.mt < e.mv.get("w", 10) and abs(e.x - ctl.x) < 110:
				var ho = has_kind(b, ["hold"])
				if ho != "":
					b.tgt = e
					if D.FL[ho].has("rng") or abs(e.x - b.x) < 80:
						use_fl(b, ho)
						return
		if b.verve < 50:
			pass
	elif b.verve >= 45 and randi() % 5 == 0 or b.bufs.has("rush") and b.verve >= 20:
		var L: Array = M.known(b.id).filter(func(i): return D.FL[i].kind in ["hit", "shot", "area", "wall", "sig"] and can_fl(b, i) and not (D.FL[i].kind == "wall" and (wall_t > 0 or not tg.f.has("boss"))))
		if L.size():
			var id: String = L[randi() % L.size()]
			if "sig" in L.map(func(i): return D.FL[i].kind) and tg.f.has("boss"):
				for i in L:
					if D.FL[i].kind == "sig":
						id = i
			if D.FL[id].kind != "hit" or d < b.rng + 6:
				if use_fl(b, id):
					return
	if back and hf == null:
		var want: float = tg.x - (150 if b.wpn == "bow" else 120) * (1 if tg.x > ctl.x - 40 else -1)
		want = clampf(want, 26, LEN - 26)
		if abs(b.x - want) > 46:
			walk_to(b, want, 20)
			b.goal = 1
			return
		b.goal = null
		b.dir = 1 if tg.x > b.x else -1
		if b.wpn == "bow":
			hero_swing(b, "1")
			b.think = 26
			return
		if d < b.rng + 60:
			pass
		elif b.verve < 45 or true:
			set_st(b, "idle")
			b.verve = min(100.0, b.verve + .5)
			if b.idle_n > 5:
				b.idle_n = 0
				b.x += randf_range(-1, 1)
			else:
				b.idle_n += 1
		if d >= b.rng + 60:
			return
	if b.order == "defend":
		for e in foes():
			if e.mv != null and e.hold == 0 and e.mt > e.mv.get("w", 9) - 12 and e.mt < e.mv.len - 18 and abs(e.x - b.x) < 100:
				set_st(b, "guard")
				b.gt = 5 if randf() < .3 else 20
				b.dir = 1 if e.x > b.x else -1
				b.think = 14
				return
	if b.rest > 0:  # give the others room between combinations
		b.rest -= 1
		b.goal = 1
		var ix: int = F.find(b)
		var hx: float = clampf(tg.x - (tg.w + 44 + 30 * ix) * sign(tg.x - b.x), 24, LEN - 24)
		if walk_to(b, hx, 8):
			set_st(b, "idle")
			b.dir = 1 if tg.x > b.x else -1
		if hf == null:
			return
	if d > b.rng - 10:
		walk_to(b, tg.x - (tg.w + b.rng - 14) * sign(tg.x - b.x), 3)
		b.goal = 1
		return
	b.goal = null
	b.dir = 1 if tg.x > b.x else -1
	b.combo += 1
	hero_swing(b, ["1", "2", "3"][b.combo % 3])
	b.think = 14 if b.combo % 3 else 24
	if b.combo % 3 == 0:
		b.rest = 45 + randi() % 40

func auto_hero(b):  # full assistance: also what the test player uses
	if b.y > 0:
		return
	b.think -= 1
	if b.think > 0:
		return
	b.think = 6
	var hf = held_foe()
	var hh = held_friend()
	if b.id == "caz" and hh != null:
		release(hh, true)
		return
	for e in foes():
		var o = outline(e)
		if o != null and e.hold == 0 and b.x > o[0] - 10 and b.x < o[1] + 10:
			var n: int = e.mv.hits[0][0] - e.mt
			if n < 12 and b.brkcd == 0 and b.verve >= 5:
				line_break(b)
				return
			if n < 30:
				b.gt = 0 if n < 10 else 20
				set_st(b, "guard")
				b.dir = 1 if e.x > b.x else -1
				b.think = 8
				return
		if e.mv != null and e.hold == 0 and e.mt < e.mv.len - 24 and e.mt > e.mv.get("w", 9) - 9 and abs(e.x - b.x) < 100 and randf() < .7:
			b.gt = 3
			set_st(b, "guard")
			b.dir = 1 if e.x > b.x else -1
			b.think = 10
			return
	if hf != null and b.id == "caz" and (hf.kept.size() >= 9 or hf.hold < 26):
		var o = outline(hf)
		if o != null and b.x > o[0] and b.x < o[1]:
			line_break(b)
		touch(b, hf)
		return
	if phase == 3:
		for q in heroes():
			if q != b:
				call_friend(q)
				return
	if hf != null:
		b.tgt = hf
	elif b.tgt != null:
		b.tgt = in_way(b, b.tgt)
	var tg = b.tgt
	if b.hp < b.mhp * .35 and M.S.inv.get("pie", 0) + M.S.inv.get("bread", 0) > 0:
		use_item("pie" if M.S.inv.has("pie") else "bread", b)
		b.think = 60
		return
	var d: float = abs(tg.x - b.x) - tg.w
	if hf == null and b.verve >= 40 and M.known(b.id).has("stop") and tg.immune == 0 and d < 50 and (tg.mv != null or randi() % 3 == 0):
		use_fl(b, "stop")
		return
	if hf == null and b.verve >= 65 or b.verve >= 99:
		for id in M.known(b.id):
			if D.FL[id].kind == "sig" and b.verve >= 100:
				use_fl(b, id)
				return
		var L: Array = M.known(b.id).filter(func(i): return D.FL[i].kind in ["hit", "shot"])
		if L.size() and d < 40:
			use_fl(b, L[randi() % L.size()])
			return
	if d > b.rng - 10:
		walk_to(b, tg.x - (tg.w + b.rng - 14) * sign(tg.x - b.x), 3)
		b.think = 0
		return
	b.dir = 1 if tg.x > b.x else -1
	b.combo += 1
	hero_swing(b, ["1", "2", "3"][b.combo % 3])
	b.think = 10

func foe_start(b, m, id):
	start(b, m, id)
	if m.has("big") or m.w > 40:
		M.sfx("warn", 1.0, .6)
		fxs.append({"k": "glint", "x": b.x + 8 * b.dir, "y": b.y + b.h, "t": 0, "n": 20, "d": 1, "c": Color(1, 1, .8)})
func in_way(b, tg):  # a foe standing between b and the one b is after
	for e in foes():
		if e != tg and e.y < 50 and sign(e.x - b.x) == sign(tg.x - b.x) and abs(e.x - b.x) < abs(tg.x - b.x) and abs(e.x - b.x) - e.w < b.rng - 4:
			return e
	return tg
func foe_ai(b, sl):
	if intro > 0:
		set_st(b, "idle")
		return
	b.cd -= 1
	if b.id == "crane":
		var ds: int = b.get_meta("dead_stop", 0)
		if ds > 0:
			b.set_meta("dead_stop", ds - 1)
			set_st(b, "idle")
			return
	if b.tgt == null or b.tgt.dead or randi() % 300 == 0:
		b.tgt = pick(heroes().filter(func(h): return not (b.id == "lull" and h.id == "sev")) if heroes().size() > 1 else heroes())
		if randf() < .4:
			var n = null
			for h in heroes():
				if n == null or abs(h.x - b.x) < abs(n.x - b.x):
					n = h
	if b.tgt == null:
		return
	var d: float = abs(b.tgt.x - b.x)
	if b.f.has("skip"):
		b.skipt += 1
		if b.skipt > 110 and d < 200:
			b.skipt = 0
			if randf() < .5:
				b.x = clampf(b.x + (34 if b.tgt.x > b.x else -34) * (1 if randf() < .7 else -1), 20, LEN - 20)
				fxs.append({"k": "ring", "x": b.x, "y": b.h / 2, "t": 0, "n": 12, "d": 1, "c": Color(1, .85, .5)})
				M.sfx("skip")
	if b.cd <= 0:
		var L: Array = b.get_meta("mv", b.f.mv)
		var id: String = L[randi() % L.size()]
		var m = D.MV[id]
		if d - b.tgt.w <= m.r:
			b.dir = 1 if b.tgt.x > b.x else -1
			foe_start(b, m, id)
			return
		if L.size() > 1 and randf() < .02:
			b.cd = 0
	var want: float = 40.0 + b.w if b.cd > 0 else 20.0 + b.w
	if b.f.mv[0] in ["arrow", "hang"]:
		want = 170
	if b.id == "half":
		want = 90
	if d > want + 6:
		walk_to(b, b.tgt.x - want * sign(b.tgt.x - b.x))
	elif d < want - 34:
		var s: float = -sign(b.tgt.x - b.x)
		b.x += s * .8 * b.pace
		b.anim += .05
		b.dir = 1 if b.tgt.x > b.x else -1
		set_st(b, "run")
	else:
		set_st(b, "idle")
		b.dir = 1 if b.tgt.x > b.x else -1

# ================= bosses
func boss_tick():
	for b in foes():
		var k = float(b.hp) / b.mhp
		match b.id:
			"crane":
				if b.st == "mv" and b.mt == b.mv.len - 1:
					b.set_meta("dead_stop", 100)
					num(b, "It stops dead", Color(1, .95, .7))
				if t == 90:
					show_tip("It moves in jerks, then stops dead. Hit it while it is stopped.")
			"brask":
				if phase == 0:
					phase = 1
				if phase == 1 and k < .72:
					phase = 2
					b.mv = null
					set_st(b, "idle")
					b.set_meta("lv", 60)
					say(b, "The step WILL be finished!", 130)
					show_tip("Stop him before he pulls the lever!" if M.known("caz").has("stop") else "Hit him before he pulls the lever!")
				if phase == 2:
					var n: int = b.get_meta("lv", 300) - 1
					b.set_meta("lv", n)
					if n <= 0 and b.st in ["idle", "run"] and b.hold == 0:
						if walk_to(b, 640, 6):
							b.dir = 1
							start(b, D.MV.lever, "lever")
							b.set_meta("lv", 560)
							say(b, "Down! Bring her DOWN!", 110)
							M.sfx("alarm")
						else:
							b.cd = max(b.cd, 20)
					if b.st == "mv" and b.mv.has("lever") and b.hold == 0 and b.white > 0 and b.poise >= 3:
						b.mv = null
						b.vx = -5
						set_st(b, "hurt")
						num(b, "Knocked off the lever!", Color(1, .95, .6))
					if k < .36:
						phase = 3
						b.mv = null
						b.set_meta("mv", ["fist", "steam", "fist"])
						b.pace = 1.4
						say(b, "Crew! To me! ...Crew?", 140)
			"toast":
				if t == 60:
					show_tip("If he seats a friend, press %s: Let Go works on friends too." % M.kn("r1"))
			"torb":
				if t == 80:
					show_tip("Arrows left hanging will fly all at once. Remember where they are.")
			"brine":
				if t == 80:
					show_tip("Stop her in mid-leap, then let go when she faces the open sea.")
			"hush":
				if t == 80:
					show_tip("When a Graver goes Quiet, Call that friend: hold %s, then a button." % M.kn("l2"))
			"half":
				if t == 80:
					show_tip("Two of them. Make one hit the other.")
			"lull":
				if t == 80:
					say(b, "I’m sorry about this, lad.", 150)
				if k < .5 and phase == 0:
					phase = 1
					b.set_meta("mv", ["sword3", "leak", "leak", "sword"])
					say(b, "Please. Go home.", 150)
			"steer":
				if phase == 0:
					phase = 1
					say(b, "I have my orders!", 120)
				if phase == 1 and k < .55:
					phase = 2
					b.set_meta("mv", ["freeze", "split", "freeze", "swing"])
					say(b, "Stay where you are. All of you!", 130)
					show_tip("He can hold you. Let Go of your friends with %s." % M.kn("r1"))
				if phase == 2 and b.hp <= b.mhp * .06:
					phase = 3
					b.hp = max(b.hp, 1)
					b.mv = null
					b.set_meta("mv", [])
					b.cd = 999999
					b.set_meta("gt", t)
					M.music("-")
					for q in heroes():
						q.hold = 0
				if phase == 3:
					b.cd = 999
					b.st = "idle"
					b.x = lerpf(b.x, 560, .05)
					b.hp = max(1, b.hp)
					if t - int(b.get_meta("gt", 0)) == 420:
						say(ctl, "Hitting him does nothing.", 160)
					if t - int(b.get_meta("gt", 0)) == 800:
						show_tip("Stop. Call to him: hold %s and press %s." % [M.kn("l2"), M.kn("atk")])
	# hits leaking out of the broken sword
	for h in heroes():
		if h.pend.size():
			h.pend[0] -= 1
			if h.pend[0] <= 0:
				var n: int = h.pend[1]
				h.pend = []
				if h.brk > 0 or h.st == "guard":
					num(h, "Shaken off", Color(1, .95, .6))
					continue
				take(h, n, null)
				h.vy = 3
				h.y = 1
				if not h.dead:
					set_st(h, "down")
					M.sfx("letgo")
func lever(b):
	pulls += 1
	M.shake = 9
	M.sfx("stomp")
	hud.drop = 100
	for h in heroes():
		h.vy = 2.5
		h.y = 1
	if pulls >= 5:
		pulls = 0
		M.fade = 1
		M.fade_to = 0
		M.fade_sp = .012
		M.fade_col = Color.WHITE
		b.hp = int(b.mhp * .72)
		for h in heroes(false):
			h.dead = false
			h.hp = h.mhp
			h.st = "idle"
	show_tip("The foot dropped! %d more and the market is gone." % (5 - pulls))
func seat(b, e):
	if e.hold > 0:
		return
	e.hold = 300
	e.hmax = 300
	e.mv = null
	num(e, "Seated", Color(1, .85, .5))
	M.sfx("hold")
	if e == ctl:
		for h in heroes():
			if h != e and h.hold == 0:
				e.hold = 110
func freeze_one(b):
	var L = heroes().filter(func(h): return h.id != "caz" and h.hold == 0)
	if L.is_empty():
		L = [ctl]
	var e = pick(L)
	e.hold = 420 if e.id != "caz" else 70
	e.hmax = e.hold
	e.mv = null
	M.sfx("hold")
	fxs.append({"k": "ringbig", "x": e.x, "y": 30, "t": 0, "n": 24, "d": 1, "c": Color(1, .85, .45)})
func leak(b):
	M.sfx("hold")
	say(b, "", 1)
	for h in heroes():
		if h.id != "sev":
			h.pend = [130, int(max(4, dmg(b, h, .9, "")))]
	show_tip("Kept hits are pinned to you. Guard or break the Line before they land.")
func finish_call():
	state = "end"
	st = 0
	M.setf("called")
	M.stack.erase(self)
	after(true)

# ================= winning and losing
func win():
	state = "win"
	st = 0
	M.mel_to = 1
	M.music("win")
	M.eat()
	var xp = 0
	var cash = 0
	var got = []
	for b in F.filter(func(q): return q.team == 1):
		var dl: float = clampf(1.0 + (b.lv - M.S.heroes.caz.lv) * .25, .15, 4.0)
		xp += int((10 + 4 * b.lv) * dl * (3.4 if b.f.has("boss") else 1.0))
		cash += int(b.f.cash)
		if b.f.has("drop") and randf() < (.55 if M.S.party.any(func(h): return M.has_fx(h, "drops")) else .3):
			got.append(b.f.drop)
			M.give(b.f.drop)
	if M.S.party.any(func(h): return M.has_fx(h, "cash")):
		cash = int(cash * 1.5)
	M.S.gold += cash
	M.S.kills += 1
	spoils = {"xp": xp, "cash": cash, "got": got, "up": [], "new": []}
	for h in M.S.roster:
		var b = null
		for q in F:
			if q.id == h and q.hero:
				b = q
		if b != null:
			M.S.heroes[h].hp = max(1, b.hp) + (int(b.mhp * .15) if M.has_fx(h, "mend") else 0)
		var up: int = M.give_xp(h, xp if h in M.S.party else int(xp * .75))
		if up:
			spoils.up.append([h, M.S.heroes[h].lv])
		for f in M.learn_check(h):
			spoils.new.append([h, f])
		if h in M.S.party:
			M.add_bond(h, 1)
			for k in M.S.heroes[h].keep:
				if k != "":
					var w = M.S.heroes[h].wear
					w[k] = int(w.get(k, 0)) + 1
					if w[k] == 20 and not k in M.S.heroes[h].know:
						M.S.heroes[h].know.append(k)
						M.toast("%s learned a Habit: %s" % [D.HEROES[h].name, D.KEEP[k].name])
	var L: Array = D.JOKES.filter(func(j): return j[0] in M.S.party and (j[1] == "" or j[1] in M.S.party))
	joke = L[randi() % L.size()] if L.size() else null
	for b in heroes():
		set_st(b, "win")
		b.mv = null
		b.hold = 0
		b.kept = []
	shots.clear()
func win_tick():
	st += 1
	for b in F:
		b.t += 1
		if b.dead:
			b.deadt += 1
	var need = 170 if spoils.new.is_empty() and spoils.up.is_empty() else 260
	if (st > 20 and (M.hit.ok or M.hit.atk or M.hit.no)) or st > need:
		M.eat()
		leave(true)
func leave(w):
	M.stack.erase(self)
	state = "end"
	M.fade = 1.0
	M.fade_to = 0
	M.fade_sp = .06
	M.fade_col = Color.BLACK
	M.mel_to = 1
	after(w)
func after(w):
	if M.world in M.stack:
		M.world.back()
	else:
		M.music(M.field.room.get("music", "-"))
	if cfg.has("after"):
		cfg.after.call(w)
	if M.bot:
		M.bot.fought(self, w)
func lose_tick():
	st += 1
	for b in F:
		b.t += 1
		if b.dead:
			b.deadt += 1
	if st < 70:
		return
	if M.hit.up or M.hit.down:
		over_sel = (over_sel + (1 if M.hit.down else 2)) % 3
		M.sfx("cur")
	if M.hit.ok:
		M.eat()
		if over_sel == 2:
			M.stack.clear()
			M.field.story.stop()
			M.push(M.title)
			M.title.shown()
			return
		if over_sel == 1:
			M.opts.diff = 0
		for h in M.S.party:
			M.S.heroes[h].hp = M.stat(h, "hp")
		if M.bot:
			M.bot.lost(self)
		M.stack.erase(self)
		begin(cfg)

# ================= the pause menu
func menu_tick():
	var top = ["Items", "Orders", "Flourishes", "Control: " + ["By hand", "Assisted", "Hands off"][int(M.opts.control)], "Run away"]
	if mpage == "":
		if M.rep("down"):
			msel = (msel + 1) % 5
			M.sfx("cur")
		if M.rep("up"):
			msel = (msel + 4) % 5
			M.sfx("cur")
		if M.hit.no or M.hit.men:
			menu_on = false
			M.eat()
			return
		if M.hit.ok:
			M.eat()
			M.sfx("ok")
			msel2 = 0
			if msel == 3:
				M.opts.control = (int(M.opts.control) + 1) % 3
				M.save_opts()
			elif msel == 4:
				if cfg.has("story") or F.any(func(q): return q.team == 1 and q.f.has("boss")):
					M.sfx("no")
					show_tip("There is no running from this one.")
				else:
					menu_on = false
					for b in heroes():
						M.S.heroes[b.id].hp = max(1, b.hp)
					leave(false)
			else:
				mpage = ["items", "orders", "fl"][msel]
		return
	var L = page_list()
	var n = L.size()
	if M.rep("down") and n:
		msel2 = (msel2 + 1) % n
		M.sfx("cur")
	if M.rep("up") and n:
		msel2 = (msel2 - 1 + n) % n
		M.sfx("cur")
	if M.hit.no:
		M.eat()
		mpage = "items" if mpage == "who" else ""
		msel2 = 0
		return
	if not M.hit.ok or n == 0:
		return
	M.eat()
	M.sfx("ok")
	match mpage:
		"items":
			item = L[msel2]
			if D.ITEM[item].fx in ["hpall", "bomb"]:
				use_item(item, ctl)
				menu_on = false
			else:
				mpage = "who"
				msel2 = 0
		"who":
			use_item(item, L[msel2])
			menu_on = false
		"orders":
			var h: String = L[msel2].id
			var K: Array = D.ORDERS.keys()
			M.S.heroes[h].order = K[(K.find(M.S.heroes[h].order) + 1) % K.size()]
		"fl":
			var s = L[msel2]
			var K: Array = M.known(ctl.id)
			var sl = M.S.heroes[ctl.id].slots
			sl[s] = K[(K.find(sl.get(s, "")) + 1) % K.size()]
func page_list() -> Array:
	match mpage:
		"items":
			return M.S.inv.keys().filter(func(i): return D.ITEM.has(i))
		"who":
			return heroes(false)
		"orders":
			return heroes(false).filter(func(b): return b != ctl)
		"fl":
			return ["n", "s", "u", "d", "l", "r"]
	return []
func use_item(it, b):
	if M.S.inv.get(it, 0) < 1:
		return
	var q = D.ITEM[it]
	M.give(it, -1)
	M.sfx("heal")
	match q.fx:
		"hp":
			if b.dead:
				M.give(it, 1)
			else:
				heal(b, int(b.mhp * q.n))
		"hpall":
			for h in heroes():
				heal(h, int(h.mhp * q.n))
		"verve":
			b.verve = min(100.0, b.verve + q.n)
		"atk":
			b.bufs.atk = q.n
		"cure":
			b.ks.clear()
		"raise":
			if b.dead:
				raise(b, q.n)
			else:
				heal(b, int(b.mhp * .5))
		"bomb":
			for e in foes():
				spellfx(e, "fire")
				take(e, int((30 + 9 * ctl.lv) * q.n), ctl, "fire")

# ================= drawing
func sync():
	var o = Vector2(-round(cam * 2) / 2, YO)
	if M.shake > 0:
		o += Vector2(randf_range(-1, 1), randf_range(-1, 1)) * M.shake
	view.position = o
	view.queue_redraw()
	queue_redraw()
func pose(b) -> String:
	if b.dead:
		return "hurt" if b.deadt < 12 else "down"
	if b.st == "mv" and b.mv != null:
		if b.hero:
			var r = "idle0"
			for q in b.mv.p:
				if b.mt >= q[0]:
					r = q[1]
			return r
		var m = b.mv
		var w: int = m.get("w", 10)
		if m.has("lever"):
			return "cast1"
		var first: int = m.hits[0][0] if m.has("hits") and m.hits.size() else w
		if b.mt < first - 5:
			return "a1"
		if b.mt < first:
			return "a2"
		if m.has("hits") and m.hits.size() > 1:
			var i = 0
			for h in m.hits:
				if b.mt >= h[0]:
					i += 1
			return ["a3", "c2", "b2"][(i - 1) % 3]
		return "a3"
	match b.st:
		"run":
			return "run%d" % (int(b.anim) % 6)
		"guard":
			return "guard"
		"hurt":
			return "hurt"
		"down":
			return "hurt" if b.y > 0 else "kneel" if b.t > 34 else "down"
		"jump":
			return "jump" if b.vy > 0 else "fall"
		"win":
			return "win%d" % (int(b.t / 26) % 2)
	if b.hp < b.mhp * .2 and b.hero:
		return "kneel" if (t / 60) % 3 == 0 else "guard"
	return "idle%d" % (int((t + b.x) / 24) % 2)
func tag(a := 0.0, w := 0.0, d := 0.0, al := 1.0) -> Color:
	return Color(a, w, d, al)
func _draw_view():
	var dk: float = clampf(dim / 20.0, 0, 1) * .8
	var n: String = "bt_" + cfg.get("bg", "beach")
	var tx = M.tex("bg/" + n)
	var fr = M.tex("bg/" + n + "_far")
	if fr:
		view.draw_texture_rect(fr, Rect2(round(cam * .52), -YO, 550, 180), false, tag(0, 0, dk))
	if tx:
		view.draw_texture_rect(tx, Rect2(0, -YO, LEN, 180), false, tag(0, 0, dk))
	for b in F:
		if not (b.team == 1 and b.dead and b.deadt > 40):
			var s: float = b.w * 1.5
			view.draw_texture_rect_region(M.tex("shadow"), Rect2(b.x - s / 2 - 4, GY - 4 + b.z * 13, s + 8, 9), Rect2(0, 0, 20, 8), tag(0, 0, 0, .45))
	for e in foes():
		var o = outline(e)
		if o != null:
			ring(Vector2((o[0] + o[1]) / 2, GY + 1), (o[1] - o[0]) / 2, 9, Color.WHITE if e.hold > 0 or e.fin else Color(1, .97, .9, .75))
	if ctl != null and state == "fight" and ctl.tgt != null and not ctl.tgt.dead:
		var e = ctl.tgt
		var yy: float = GY - e.y - e.h - 12 + sin(t * .12) * 2
		view.draw_rect(Rect2(e.x - 3, yy, 7, 2), tag(0, 1))
		view.draw_rect(Rect2(e.x - 2, yy + 2, 5, 2), tag(0, 1))
		view.draw_rect(Rect2(e.x - 1, yy + 4, 3, 2), tag(0, 1))
	if plant != null:
		osp("o_drum", plant[0], 0)
	var L = F.duplicate()
	L.sort_custom(func(p, q): return p.z * 10 - (1 if p == ctl else 0) * -.5 < q.z * 10 - (1 if q == ctl else 0) * -.5)
	for b in L:
		draw_b(b, dk)
	for s in shots:
		var p = Vector2(s.x, GY - s.y).round()
		var A = 1.0 if s.has("hang") or s.has("pin") else 0.0
		var d: float = -1.0 if s.vx < 0 or s.has("hang") and s.x > ctl.x else 1.0
		match s.spr:
			"arrow", "knife", "bolt":
				var l = 14 if s.spr == "arrow" else 8
				view.draw_rect(Rect2(p.x - l / 2, p.y, l, 2), tag(A, .5, 0))
				view.draw_rect(Rect2(p.x + (l / 2 - 1 if d > 0 else -l / 2 - 1), p.y - 1, 3, 4), tag(A, 1))
			"axe":
				var a: float = t * .5
				for i in 9:
					var v = Vector2(cos(a), sin(a)) * (i * 2.4 - 6)
					view.draw_rect(Rect2(p + v, Vector2(3, 3)), tag(0, .9 if i > 5 else .25))
			_:
				fx_reg(p.x, p.y + 6, Rect2(32 * (int(t / 5) % 3), 32, 32, 32), tag(0, .6), 1)
	for f in fxs:
		if f.t >= 0:
			draw_fx(f)
func blank(dk):  # plain bands until a backdrop exists
	var w = Vector2(0, 0)
	var q = M.tex("white")
	for i in 14:
		var c = Color(.55, .68, .8).lerp(Color(.9, .84, .7), i / 13.0)
		draw_rect(Rect2(cam_off() + w + Vector2(0, i * 9), Vector2(320, 9)), c.darkened(dk * .5))
	draw_rect(Rect2(cam_off() + Vector2(0, 126), Vector2(320, 114)), Color(.72, .65, .5).darkened(dk * .5))
	for i in 20:
		draw_rect(Rect2(i * 40 - cam, 150 + YO + i % 5 * 9, 14, 1), Color(.6, .53, .4))
func _draw():
	if M.tex("bg/bt_" + cfg.get("bg", "beach")) == null:
		blank(0.0)
func cam_off() -> Vector2:
	return Vector2(0, YO)
func osp(n2, x, y):
	var tt = M.tex(n2)
	view.draw_texture(tt, Vector2(x - 16, GY - 30 - y), tag())
func ring(c: Vector2, rx, ry, col: Color):
	for i in 40:
		if (i + t / 6) % 5 < 4:
			var a = i * TAU / 40
			view.draw_rect(Rect2((c + Vector2(cos(a) * rx, sin(a) * ry)).round(), Vector2(2, 1)), tag(0, 1, 0, col.a))
func fx_reg(x, y, r: Rect2, c, d):
	view.draw_texture_rect_region(M.tex("fx"), Rect2(x - 16, y - 16, 32 * d, 32), r, c)
func draw_fx(f):
	var i = clampi(int(f.t * 4 / f.n), 0, 3)
	var y: float = GY - f.y
	var c = tag(0, .35 if f.c == Color.WHITE else 0.0)
	match f.k:
		"star":
			fx_reg(f.x, y, Rect2(128 + i * 32, 0, 32, 32), tag(0, 1 if f.t < 4 else 0), 1)
		"ring":
			fx_reg(f.x, y, Rect2(i * 32, 0, 32, 32), tag(1 if f.c.b < .6 else 0), 1)
		"ringbig":
			var r: float = 10 + f.t * 4.0
			for j in 36:
				var a = j * TAU / 36
				view.draw_rect(Rect2(f.x + cos(a) * r, y + sin(a) * r * .7, 2, 2), tag(1 if f.c.b < .6 else 0, .8 if f.c.b > .6 else 0.0))
		"puff":
			fx_reg(f.x, y - 4, Rect2(i * 32, 32, 32, 32), tag(), 1)
		"arc":
			fx_reg(f.x, y, Rect2(128 + i * 32, 32, 32, 32), tag(0, 1), -f.d)
		"flame":
			fx_reg(f.x, y - 14, Rect2((int(f.t / 4) % 4) * 32, 64, 32, 32), tag(), 1)
		"shard":
			fx_reg(f.x, y - 14, Rect2(128 + min(3, int(f.t / 4)) * 32, 64, 32, 32), tag(), 1)
		"bolt":
			fx_reg(f.x, y - 14, Rect2((int(f.t / 3) % 4) * 32, 96, 32, 32), tag(), 1)
		"rock":
			fx_reg(f.x, y - 14, Rect2(128 + min(3, int(f.t / 3)) * 32, 96, 32, 32), tag(), 1)
		"bit":
			var yy: float = max(0.0, f.y + f.vy * f.t - .11 * f.t * f.t)
			var z = 2 if f.t < f.n * .6 else 1
			view.draw_rect(Rect2(round(f.x + f.vx * f.t), GY - yy, z, z), tag(1 if f.c.b < .6 else 0, 1.0 if f.t < 8 else .7))
		"dust":
			var k: float = 1.0 - pow(1.0 - float(f.t) / f.n, 2)
			var z = 3 - int(3.0 * f.t / f.n)
			view.draw_rect(Rect2(round(f.x + f.vx * k * 9), GY - round(f.y + f.vy * k * 8), z + 1, z), tag(0, .75, 0, .7 * (1 - float(f.t) / f.n)))
		"glint":
			fx_reg(f.x, y, Rect2(128 + (i * 2) % 4 * 32, 0, 32, 32), tag(0, 1), 1)
func draw_b(b, dk):
	if b.team == 1 and b.dead and b.deadt > 40:
		return
	if b.team == 1 and b.dead and (b.deadt / 3) % 2 and b.deadt > 14:
		return
	var al = .45 if b.inv > 0 and (t / 3) % 2 and b.hold == 0 and state == "fight" else 1.0
	var A = 1.0 if b.hold > 0 else 0.0
	var c = tag(A, .55 if b.white > 0 else 0.0, 0 if b.hold > 0 or b.st == "mv" else dk * .5, al)
	var fl: bool = b.dir < 0
	var x: float = round(b.x)
	var y: float = round(GY - b.y + b.z * 13)
	if stop > 0 and b.white > 0:
		x += 1.5 if stop % 4 < 2 else -1.5
	if b.f != null and b.f.has("skip") or b.ks.has("skip"):
		x = round(b.x / 5) * 5
	if b.hero or b.people:
		var i: int = Px[pose(b)]
		if b.has_meta("tr"):
			var L2: Array = b.get_meta("tr")
			for q in L2.size():
				var g = L2[q]
				if q % 3 == 0 and abs(g[0] - x) > 5:
					view.draw_texture_rect_region(M.tex("b_" + b.look), Rect2(g[0] - 64, g[1] - 102, -128 if g[3] else 128, 112), Rect2(g[2] % 7 * 128, g[2] / 7 * 112, 128, 112), tag(1, .3, 0, .12 + .05 * q))
		view.draw_texture_rect_region(M.tex("b_" + b.look), Rect2(x - 64, y - 102, -128 if fl else 128, 112), Rect2(i % 7 * 128, i / 7 * 112, 128, 112), c)
	else:
		var tt = M.tex("e_" + b.look)
		if tt == null:
			tt = M.tex("e_half")
		var w: int = tt.get_width() / 5
		var h: int = tt.get_height()
		var i = int((t + b.x) / (22 if not b.f.has("skip") else 12)) % 2
		if b.st in ["hurt", "down"] or b.dead:
			i = 4
		elif b.mv != null:
			var first: int = b.mv.hits[0][0] if b.mv.has("hits") and b.mv.hits.size() else b.mv.get("w", 10)
			i = 2 if b.mt < first else 3 if b.mt < b.mv.len - 14 else 0
		view.draw_texture_rect_region(tt, Rect2(x - w / 2, y - h + 14, -w if fl else w, h), Rect2(i * w, 0, w, h), c)

func on(x, y) -> Vector2:  # a place on the Battle Line, on the 1280x720 screen
	return Vector2((x - round(cam * 2) / 2) * 4, (y + YO) * 4)
func draw_ui(u):
	for b in F:
		if b.hold > 0 and not b.dead:
			for k in b.kept:
				var q = on(b.x + k[1], GY - b.y - k[2])
				u.num(q.x, q.y + 26, str(k[0]), 34, Color(1, .9, .55), .95)
			var p = on(b.x + b.w + 12, GY - b.y - b.h - 2)
			u.draw_circle(p + Vector2(0, 4), 37, Color(.1, .06, .15, .35), true, -1, true)
			u.draw_circle(p, 37, u.EDGE, true, -1, true)
			u.draw_circle(p, 34, u.CREAM, true, -1, true)
			u.draw_arc(p, 28, -PI / 2, -PI / 2 + TAU * b.hold / b.hmax, 40, u.AMBL, 7, true)
			u.put(p.x, p.y + 10, str(b.kept.size()), 30, u.INK, "bold", 1)
		if b.pend.size():
			for i in 5:
				var p = on(b.x - 8 + i * 4, GY - b.y - 30 - i % 2 * 8)
				u.draw_circle(p, 6, u.AMBP, true, -1, true)
	for q in nums:
		if q.t > 0:
			var p = on(q.x, GY + q.y)
			var big: bool = q.s.is_valid_int() and int(q.s) >= 60
			u.num(p.x, p.y + 30, q.s, (74 if big else 54) * (1.0 + max(0.0, 6 - q.t) * .09), q.c, clampf((q.n - q.t) / 8.0, 0, 1), -.08)
	for s in slips:
		if s[1] == "":
			continue
		var w: float = u.wd(s[1], 27) + 48
		var a = on(s[0].x, GY - s[0].y - s[0].h)
		var x: float = clampf(a.x - w * .6, 16, 1264 - w)
		var y: float = max(100.0, a.y - 92)
		u.card(x, y, w, 52)
		u.tail(clampf(a.x, x + 40, x + w - 40), y + 51)
		u.put(x + 24, y + 36, s[1], 27)
	if ctl != null and state == "fight":
		var e = ctl.tgt
		if e != null and not e.dead:
			var boss: bool = e.f.has("boss")
			var w: float = 444.0 if boss else max(270.0, u.wd(e.name, 25, "caps") + 48)
			var x = 1262 - w
			var k = float(e.hp) / e.mhp
			if hud.get("te") != e:
				hud.te = e
				hud.tk = k
			hud.tk = max(k, lerpf(hud.tk, k, .05))
			u.card(x, 22, w, 62)
			u.put(x + 20, 53, e.name, 27 if boss else 25, u.INK, "caps")
			if phase != 3:
				u.gauge(x + 22, 63, w - 42, k, 0, 15, hud.tk)
		if hud.get("combo", 0) > 2:
			u.num(1190, 156, str(hud.combo), 62, Color.WHITE)
			u.put(1250, 184, "hits", 26, u.PALE, "ital", 2, 8)
		if pulls > 0 or phase == 2 and foes().any(func(q): return q.id == "brask"):
			u.card(1180, 204, 78, 116)
			u.draw_rect(Rect2(1201, 222, 36, 14 + pulls * 9), Color(.72, .6, .4))
			u.draw_rect(Rect2(1196, 296, 46, 5), u.RED)
	if verse_t > 0 and verse != "":
		var w: float = u.wd(verse, 32, "ital") + 80
		u.card(640 - w / 2, 108, w, 60, "amber")
		u.put(640, 149, verse, 32, Color("4a2412"), "ital", 1)
	if state == "fight" and tip_t > 0:
		var L: Array = u.wrap(tip, 700, 27)
		var w = 0.0
		for i in L:
			w = max(w, u.wd(i, 27))
		var k: float = clampf(min((420 - tip_t) / 12.0, tip_t / 12.0), 0, 1)
		u.card(24, 24 - 200 * (1 - k), w + 56, 28 + L.size() * 34)
		for i in L.size():
			u.put(52, 60 + i * 34 - 200 * (1 - k), L[i], 27)
	ribbon(u)
	if menu_on:
		draw_menu(u)
		u.mode()
	if state == "win":
		draw_win(u)
		u.mode()
	if state == "lose" and st > 40:
		u.dimall(.5, 628)
		u.card(400, 190, 480, 280, "big")
		u.put(640, 256, "The song stops here.", 36, u.INK, "caps", 1)
	if state == "lose" and st > 40:
		for i in 3:
			var y = 322 + i * 46
			if i == over_sel:
				u.lid(468, y - 28)
			u.put(524, y, ["Try again", "Try again, gently", "Put the book down"][i], 30, u.INK if i == over_sel else u.DIM)
func ribbon(u):  # one long strip of music paper along the foot of the screen; the fighters lean on its top edge
	u.draw_texture(M.tex("ui/strip"), Vector2(-20, 604))
	var hs = heroes(false)
	var few: bool = hs.size() < 3
	var cw = 432.0 if few else 243.0
	for i in hs.size():
		var b = hs[i]
		var x = (20.0 if few else 10.0) + i * cw
		var k = float(b.hp) / b.mhp
		var ex: String = "shut" if b.dead else b.face if b.facet > 0 else "smile" if state == "win" else "sad" if k < .3 else "angry" if b.st == "mv" else "base"
		var dm: bool = b.dead or b.ks.has("quiet")
		var lead: bool = b == ctl
		var up = 6.0 if lead else 0.0
		var ht = hud.get("k" + b.id, k) as float
		ht = max(k, lerpf(ht, k, .05))
		hud["k" + b.id] = ht
		var low: bool = k < .3
		var hc: Color = u.RED if low else u.INK
		var nc: Color = u.RED if lead else u.NAVY
		if hud.get("low", 0) > 0 and lead:
			hud.low -= 1
			if hud.low % 6 < 3:
				u.draw_rect(Rect2(x + (140 if few else 92), 640, 270 if few else 138, 40), Color(.85, .25, .2, .3))
		if few:
			u.bust(x, 578 - up, 166, b.look, ex, dm)
			var X = x + 146
			u.put(X, 665, b.name, 27, nc, "caps")
			var e: float = u.put(X, 704, str(max(0, b.hp)), 34, hc, "bold")
			u.put(e + 6, 704, "/ %d" % b.mhp, 18, u.SOFT)
			u.gauge(X + 134, 688, 118, k, 1 if low else 0, 16, ht)
			u.notes(X + 130, 636, b.verve)
		else:
			u.bust(x - 2, 594 - up, 134, b.look, ex, dm, Rect2(34, 10, 228, 330))
			var X = x + 98
			u.put(X, 657, b.name, 23, nc, "caps")
			var e: float = u.put(X, 689, str(max(0, b.hp)), 27, hc, "bold")
			u.put(e + 3, 689, "/%d" % b.mhp, 15, u.SOFT)
			u.gauge(X + 4, 698, 128, k, 1 if low else 0, 15, ht)
			u.notes(X + 66, 655, b.verve, .78, 18)
			if i:
				u.draw_line(Vector2(x - 4, 648), Vector2(x - 4, 712), Color(.65, .46, .25, .45), 1.5)
		var j = 0
		for s in b.ks:
			var p = Vector2(x + (150 if few else 98) + j * 15, 632)
			u.draw_circle(p, 7, u.EDGE, true, -1, true)
			u.draw_circle(p, 5, {"burn": Color(.95, .45, .1), "slow": Color(.35, .65, .95), "shaken": Color(.85, .72, .15), "skip": Color(.7, .35, .85), "quiet": Color(.35, .32, .38)}[s], true, -1, true)
			j += 1
	var X = 992.0 if not few else 930.0 if hs.size() > 1 else 520.0
	var hf = held_foe()
	if hf == null:
		hf = held_friend()
	if hf != null and state == "fight":
		var kw: float = u.cap(X, 654, "r1")
		u.put(X + kw + 14, 682, D.HEROES[ctl.id].touch, 27, u.INK, "caps")
		u.put(X + kw + 14, 706, "%d Kept hits" % hf.kept.size() if hf.kept.size() != 1 else "1 Kept hit", 20, u.SOFT)
func draw_menu(u):
	u.dimall(.5, 628)
	u.menu_mode()
	var top = ["Items", "Orders", "Flourishes", "Control: " + ["By hand", "Assisted", "Hands off"][int(M.opts.control)], "Run away"]
	u.slip(10, 30, 128, 86)
	for i in 5:
		u.text(30, 38 + i * 15, top[i], u.INK if i == msel else u.DIM)
		if i == msel:
			u.cursor(17, 37 + i * 15)
	if mpage == "":
		u.slip(10, 122, 300, 40)
		u.text(18, 128, "%s attack   %s Flourish (with a direction)   %s guard" % [M.kn("atk"), M.kn("ok"), M.kn("no")])
		u.text(18, 141, "%s Line Break   %s %s   %s target   %s+button Call" % [M.kn("l1"), M.kn("r1"), D.HEROES[ctl.id].touch, M.kn("r2"), M.kn("l2")])
		return
	var L = page_list()
	u.slip(144, 30, 166, 132)
	if L.is_empty():
		u.text(156, 40, "Nothing here.")
	var from: int = max(0, msel2 - 7)
	for j in range(from, min(L.size(), from + 8)):
		var yy = 38 + (j - from) * 13
		var s = ""
		var r = ""
		match mpage:
			"items":
				s = D.ITEM[L[j]].name
				r = "x%d" % M.S.inv[L[j]]
			"who":
				s = L[j].name
				r = "%d/%d" % [max(0, L[j].hp), L[j].mhp]
			"orders":
				s = L[j].name
				r = D.ORDERS[M.S.heroes[L[j].id].order][0]
			"fl":
				s = {"n": "No direction", "s": "Side", "u": "Up", "d": "Down", "l": "With " + M.kn("l1"), "r": "With " + M.kn("r1")}[L[j]]
				var q = M.S.heroes[ctl.id].slots.get(L[j], "")
				r = D.FL[q].name if q != "" else "-"
		u.text(162, yy, s, u.INK if j == msel2 else u.DIM)
		if mpage == "fl":
			u.text(162, yy + 0, "", u.INK)
			u.rtext(302, yy, r, u.INK if j == msel2 else u.DIM)
		else:
			u.rtext(302, yy, r, u.INK if j == msel2 else u.DIM)
		if j == msel2:
			u.cursor(149, yy - 1)
	if L.size() and mpage == "items":
		u.slip(10, 166, 300, 17, false, false)
		u.text(18, 171, D.ITEM[L[msel2]].d)
	if L.size() and mpage == "orders":
		u.slip(10, 166, 300, 17, false, false)
		u.text(18, 171, D.ORDERS[M.S.heroes[L[msel2].id].order][1])
func draw_win(u):
	u.mode(3)
	var k: float = min(1.0, st / 14.0)
	var rows: Array = spoils.up.map(func(q): return "%s is level %d" % [D.HEROES[q[0]].name, q[1]]) + spoils.new.map(func(q): return "%s: %s" % [D.HEROES[q[0]].name, D.FL[q[1]].name])
	rows = rows.slice(0, 6)
	u.slip(-150 + 158 * k, 36, 146, 34 + rows.size() * 11)
	u.text(-150 + 168 * k, 42, "%d experience" % spoils.xp)
	u.text(-150 + 168 * k, 54, "%d marks" % spoils.cash + ("  " + M.iname(spoils.got[0]) if spoils.got.size() else ""))
	for i in rows.size():
		u.text(-150 + 168 * k, 67 + i * 11, rows[i], u.AMB)
	if joke != null and st > 24:
		for i in 2:
			if joke[i] != "" and st > 24 + i * 50:
				for b in heroes(false):
					if b.id == joke[i]:
						var s: String = joke[i + 2]
						var w: float = u.wd(s, 27) + 48
						var p = on(b.x, 0)
						var x: float = clampf(p.x - w / 2, 16, 1264 - w)
						u.card(x, 262 + i * 66, w, 52)
						u.tail(clampf(p.x, x + 40, x + w - 40), 313 + i * 66)
						u.put(x + 24, 298 + i * 66, s, 27)
func all_txt() -> String:
	var s = ""
	for b in F:
		s += "%s team%d x%d st=%s hp%d dead%s hold%d cd%d think%d mv=%s tgt=%s y%d | " % [str(b.get("id")) + str(b.get("k")), b.team, int(b.x), str(b.st), int(b.hp), str(b.dead), int(b.hold), b.cd, b.think, str(b.mv).left(60), (b.tgt.id if b.tgt != null else "-"), int(b.y)]
	return s
