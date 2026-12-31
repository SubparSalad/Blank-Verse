extends Node2D
# Towns and dungeons: one painted room, drawn people in it, and the things you can touch.
const Story = preload("res://src/story.gd")
const T := 26.0
const SI := 16.7
const CO := 19.9
var M
var R: Dictionary
var room: Dictionary = {}
var story
var bg: Sprite2D
var act: Node2D
var front: Node2D
var actors: Array = []
var hero = null
var pottle = null
var solid: Array = []
var kind: Array = []
var W = 0
var H = 0
var top = 88.0
var ents: Array = []
var rests: Array = []
var cam = Vector2.ZERO
var cam_to = null
var cam_t = 0.0
var cam_from = Vector2.ZERO
var near = null
var grace = 0
var stand = 0
var loc_t = 0
var parts: Array = []
var trail: Array = []
var swim = false
var gone = {}
var tintc = Color.WHITE

class A:
	var id = ""
	var look = ""
	var x = 0.0
	var y = 0.0
	var h = 0.0
	var dir = 0
	var pose = ""
	var anim = 0.0
	var walk = false
	var path = null
	var sp = 0.075
	var held = false
	var vis = true
	var a = 1.0
	var ent = null
	var emo = ""
	var emot = 0
	var hop = 0
	var kindf = ""
	var home = Vector2.ZERO
	var t = 0
	var flip = false
	var white = 0.0
	var fix = false
	var big = false

func _ready():
	R = M.json("rooms")
	story = Story.new()
	story.M = M
	story.F = self
	story.load_all()
	bg = Sprite2D.new()
	bg.centered = false
	add_child(bg)
	act = Node2D.new()
	add_child(act)
	act.draw.connect(_draw_act)
	front = Node2D.new()
	add_child(front)
	front.draw.connect(_draw_front)
	var sh = Shader.new()
	sh.code = BGSH
	var m = ShaderMaterial.new()
	m.shader = sh
	bg.material = m
	sh = Shader.new()
	sh.code = ACSH
	m = ShaderMaterial.new()
	m.shader = sh
	act.material = m

const HEAD := """shader_type canvas_item;
uniform sampler2D dep : filter_nearest; uniform vec2 size; uniform float top; uniform vec4 rest[8]; uniform float tm; uniform vec4 tint = vec4(1.0);
float row(vec4 d){ return (d.r*255.0*256.0+d.g*255.0)/256.0-64.0; }
vec3 amber(vec3 c){ float l=dot(c,vec3(.35,.5,.15)); return mix(vec3(.30,.13,.06),vec3(1.0,.80,.42),l*1.15)+vec3(.05,.02,.0); }
"""
const BGSH := HEAD + """
void fragment(){ vec2 px=UV*size; vec4 d=texture(dep,UV); vec2 u=UV; int id=int(d.b*255.0+.5);
 float z=row(d); vec2 w=vec2(px.x/26.0,z); float inr=0.0; float edge=0.0;
 for(int i=0;i<8;i++){ if(rest[i].z>0.0){ float q=length((w-rest[i].xy)*vec2(1.0,1.15)); if(id<200 && q<rest[i].z){ inr=1.0; } if(id<200 && abs(q-rest[i].z)<.07) edge=1.0; } }
 float s=step(inr,.5);
 if(id==120) u.x+=floor(sin(tm*1.3+px.y*.07+z)*1.2)*s/size.x;
 vec3 c=texture(TEXTURE,u).rgb;
 if(id==40){ float k=sin(px.x*.21+tm*1.1*s+sin(px.y*.33+tm*.8*s)*2.0)*sin(px.y*.4-tm*.9*s); c+=vec3(.55,.7,.75)*step(.86,k)*.32; }
 if(id==80) c*=1.0+.10*sin(tm*5.0+px.x*.05)*s;
 c*=tint.rgb; if(inr>.5) c=amber(c); if(edge>.5) c=mix(c,vec3(1.0,.88,.5),.75);
 COLOR=vec4(c,1.0); }"""
const ACSH := HEAD + """
varying vec2 wp; varying vec4 vc;
void vertex(){ wp=VERTEX; vc=COLOR; }
void fragment(){ vec4 c=texture(TEXTURE,UV); if(c.a<.5) discard; float z=vc.r*128.0;
 if(vc.r>=0.0 && wp.x>=0.0 && wp.y>=0.0 && wp.x<size.x && wp.y<size.y){ vec4 d=texture(dep,wp/size); int id=int(d.b*255.0+.5); if(id<200 && row(d)>z+.42) discard; }
 vec3 q=c.rgb*tint.rgb; if(vc.g>.5) q=amber(c.rgb); q=mix(q,vec3(1.0,.95,.8),vc.b); if(vc.a<.99){ if(mod(floor(wp.x)+floor(wp.y),2.0)<1.0 && vc.a<.7) discard; } COLOR=vec4(q,1.0); }"""

# ---------- loading
func room_name() -> String:
	return room.get("name", "")
func load_room(id: String, x = null, y = null, dir := 0):
	if not R.has(id):
		push_error("no room " + id)
		return
	room = R[id]
	M.S.room = id
	M.S.onmap = false
	W = int(room.w)
	H = int(room.h)
	kind = room.kind
	gone.clear()
	actors.clear()
	ents.clear()
	parts.clear()
	trail.clear()
	near = null
	cam_to = null
	var t = M.tex("bg/" + room.bg)
	bg.texture = t
	var dt = M.tex("bg/" + room.bg + "_d")
	top = float(room.get("top", 88))
	for m in [bg.material, act.material]:
		m.set_shader_parameter("dep", dt)
		m.set_shader_parameter("size", Vector2(t.get_width(), t.get_height()))
		m.set_shader_parameter("top", top)
	var tc = room.get("tint", "")
	tintc = Color.WHITE
	if tc != "":
		var q = tc.split(",")
		tintc = Color(float(q[0]), float(q[1]), float(q[2]))
	solid = []
	for i in W * H:
		solid.append(0)
	for s in room.solid:
		for yy in range(int(floor(s[1] + .3)), int(ceil(s[1] + s[3] - .3))):
			for xx in range(int(floor(s[0] + .3)), int(ceil(s[0] + s[2] - .3))):
				if xx >= 0 and yy >= 0 and xx < W and yy < H:
					solid[yy * W + xx] = 1
	rests = []
	swim = room.has("swim")
	for e in room.E:
		if e.c != "" and not M.cond(e.c):
			continue
		add_ent(e)
	if x == null:
		var p = spot("a")
		x = p.x
		y = p.y
	hero = add_actor("caz" if not room.has("lead") else room.lead, "caz" if not room.has("lead") else room.lead, x, y, dir)
	if M.flag("pottle") and not room.has("nopottle"):
		pottle = add_actor("pottle", "pottle", x, y, dir)
	else:
		pottle = null
	if room.has("music") and not story.run:
		M.music(room.music)
	center_cam()
	grace = 60
	loc_t = 150 if room.has("name") and M.S.get("lastname", "") != room.name else 0
	M.S.lastname = room.get("name", "")
	for e in room.E:
		if e.t == "enter" and (e.c == "" or M.cond(e.c)):
			story.play(e.a[0])
			break

func resync():  # after a scene: people the story no longer needs leave, and those it now needs arrive
	for a in actors.duplicate():
		if a.ent == null and a != hero and a != pottle:
			actors.erase(a)
	for o in ents.duplicate():
		if o.e.c != "" and not M.cond(o.e.c):
			ents.erase(o)
			if o.has("a"):
				actors.erase(o.a)
	for e in room.E:
		if e.t in ["rest", "enter"] or gone.has(e) or (e.c != "" and not M.cond(e.c)):
			continue
		var has = false
		for o in ents:
			if is_same(o.e, e):
				has = true
		if not has:
			add_ent(e)
	if pottle:
		pottle.vis = true
		pottle.held = false
	hero.vis = true
func add_ent(e):
	var k: String = e.t
	if k == "rest":
		rests.append([e.x, e.y, float(e.a[0]), float(e.a[0])])
		return
	if k == "enter":
		return
	var o = {"e": e, "k": k, "x": e.get("x", 0.0), "y": e.get("y", 0.0), "t": 0, "on": false, "h": 0.0}
	if k in ["npc", "shop"]:
		var a = add_actor(e.a[0], e.a[1], e.x, e.y, int(e.a[2]) if e.a.size() > 2 else 0)
		a.held = e.kv.has("held")
		a.pose = e.kv.get("pose", "")
		a.ent = o
		a.fix = true
		o.a = a
		a.big = e.kv.has("big")
		if k == "npc" and not e.kv.has("ghost"):
			pass
	elif k == "foe":
		if M.S.flags.has("beat_" + room.id + "_" + e.a[0]) and e.kv.has("once"):
			return
		var fk: String = e.a[1]
		var lk: String = {"late": "sai", "lateb": "grd", "torb": "tor", "kar": "grd", "kare": "grd", "sola": "sol", "solb": "sol", "thief": "mer", "bellm": "man"}.get(fk, M.D.FOE[fk].look)
		var a = add_actor(e.a[0], lk, e.x, e.y, 6)
		a.kindf = fk
		a.ent = o
		a.home = Vector2(e.x, e.y)
		o.a = a
	elif k == "guard":
		var a = add_actor(e.a[0], e.a[1], e.x, e.y, int(e.a[2]))
		a.ent = o
		o.a = a
		o.path = [Vector2(e.x, e.y)]
		o.i = 0
		if e.kv.has("path"):
			for q in e.kv.path.split(";"):
				var z = q.split(",")
				o.path.append(Vector2(float(z[0]) + .5, float(z[1]) + .5))
	elif k == "chest":
		o.on = M.S.chests.has(room.id + e.a[0])
	elif k == "piston":
		o.lo = float(e.a[1])
		o.hi = float(e.a[2])
		o.per = float(e.a[3]) * 60
		o.ph = float(e.a[4]) * 60
		o.t = int(o.ph)
		o.id = e.a[0]
		o.stop = 0
		o.h = o.lo
	elif k == "gate":
		o.id = e.a[0]
		o.w = float(e.a[1])
		o.on = M.flag(e.a[2]) != 0
	elif k == "lever":
		o.id = e.a[0]
		o.on = M.flag(e.a[1]) != 0
	elif k == "push":
		o.id = e.a[0]
		o.spr = e.a[1] if e.a.size() > 1 else "crate"
		o.x0 = o.x
		o.y0 = o.y
		if M.S.flags.has("px_" + room.id + o.id):
			var p = M.S.flags["px_" + room.id + o.id]
			o.x = p[0]
			o.y = p[1]
	ents.append(o)

func add_actor(id, look, x, y, dir := 0) -> A:
	var a = A.new()
	a.id = id
	a.look = look
	a.x = x
	a.y = y
	a.dir = dir
	a.h = height(x, y)
	actors.append(a)
	return a
func actor(id: String) -> A:
	if id == "me":
		return hero
	for a in actors:
		if a.id == id:
			return a
	return null
func drop_actor(id):
	for a in actors:
		if a.id == id:
			actors.erase(a)
			if a.ent:
				ents.erase(a.ent)
				return
func spot(s: String) -> Vector2:
	if room.pos.has(s):
		return Vector2(room.pos[s][0], room.pos[s][1])
	var a = actor(s)
	if a:
		return Vector2(a.x, a.y)
	return Vector2(W / 2.0, H / 2.0)

# ---------- ground
func cell(x, y) -> String:
	if x < 0 or y < 0 or x >= W or y >= H:
		return "#"
	return kind[y][x]
func height(x: float, y: float) -> float:
	for o in ents:
		if o.k == "piston" and abs(x - o.x) <= 1.0 and abs(y - o.y) <= 1.0:
			return o.h
	var c = cell(int(floor(x)), int(floor(y)))
	return int(c) * .5 if c.is_valid_int() else 0.0
func blocked(x: float, y: float, h: float, who = null) -> bool:
	var cx = int(floor(x))
	var cy = int(floor(y))
	var c = cell(cx, cy)
	if c in ["#", " ", "~", "-"] and not on_piston(x, y):
		return true
	if solid[cy * W + cx] and not on_piston(x, y):
		return true
	if not swim and abs(height(x, y) - h) > .56:
		return true
	for o in ents:
		if o.k == "gate" and not o.on and abs(y - o.y) < .5 and abs(x - o.x) < o.w / 2:
			return true
		if o.k in ["push", "chest"] and o != who and abs(x - o.x) < .55 and abs(y - o.y) < .55:
			return true
		if o.k == "lever" and abs(x - o.x) < .4 and abs(y - o.y) < .35:
			return true
	return false
func on_piston(x, y) -> bool:
	for o in ents:
		if o.k == "piston" and abs(x - o.x) <= 1.0 and abs(y - o.y) <= 1.0:
			return true
	return false
func bodyblock(a, x, y) -> bool:
	for b in actors:
		if b == a or b == pottle or b.kindf != "" or not b.vis or (b.ent == null and not b.fix):
			continue
		if abs(b.x - x) < .62 and abs(b.y - y) < .5 and Vector2(b.x - a.x, b.y - a.y).length() > Vector2(b.x - x, b.y - y).length():
			return true
	return false
func can(a, x, y) -> bool:
	var r = .27
	return not (blocked(x - r, y - .12, a.h) or blocked(x + r, y - .12, a.h) or blocked(x - r, y + .16, a.h) or blocked(x + r, y + .16, a.h) or bodyblock(a, x, y))
func scr(x, y, h := 0.0) -> Vector2:
	return Vector2(x * T, top + y * SI - h * CO)

static func dir_of(v: Vector2) -> int:
	return int(round(atan2(v.x, v.y) / (PI / 4))) & 7

# ---------- each tick
func tick():
	for o in ents:
		ent_tick(o)
	for r in rests:
		r[2] = move_toward(r[2], r[3], .03)
	for a in actors:
		actor_tick(a)
	for i in range(parts.size() - 1, -1, -1):
		var p = parts[i]
		p.t += 1
		p.x += p.vx
		p.y += p.vy
		if p.t > p.n:
			parts.remove_at(i)
	if loc_t > 0:
		loc_t -= 1
	if grace > 0:
		grace -= 1
	if story.run:
		story.tick()
	elif M.top() == self:
		control()
	cam_tick()

func control():
	var v = Vector2(int(M.held.right) - int(M.held.left), int(M.held.down) - int(M.held.up))
	var sp = .042 if M.held.no else .085
	if swim:
		sp *= .8
	hero.walk = false
	hero.sp = sp
	if v != Vector2.ZERO:
		stand = 0
		hero.dir = dir_of(Vector2(v.x, v.y))
		var n = v.normalized() * sp
		n.y *= 1.15
		var ox: float = hero.x
		var oy: float = hero.y
		if can(hero, hero.x + n.x, hero.y):
			hero.x += n.x
		elif v.y == 0:  # slide round corners
			for s in [-.06, .06]:
				if can(hero, hero.x + n.x, hero.y + s * 7) and can(hero, hero.x, hero.y + s):
					hero.y += s
					break
		if can(hero, hero.x, hero.y + n.y):
			hero.y += n.y
		elif v.x == 0:
			for s in [-.06, .06]:
				if can(hero, hero.x + s * 7, hero.y + n.y) and can(hero, hero.x + s, hero.y):
					hero.x += s
					break
		hero.walk = true
		if ox == hero.x and oy == hero.y:
			try_push(v)
		M.S.steps += 1
	else:
		stand += 1
	near = find_near()
	if M.hit.ok and near != null:
		M.eat()
		touch(near)
		return
	if M.hit.men or M.hit.start:
		M.eat()
		M.sfx("ok")
		M.push(M.menu)
		return
	for o in ents:
		if o.k == "door" and hero.x > o.x and hero.x < o.x + o.e.w and hero.y > o.y and hero.y < o.y + o.e.h:
			go_door(o.e)
			return
		if o.k == "trig" and hero.x > o.x and hero.x < o.x + o.e.w and hero.y > o.y and hero.y < o.y + o.e.h:
			if not o.e.kv.has("again"):
				ents.erase(o)
				gone[o.e] = 1
			story.play(o.e.a[0])
			return
	story.aside_tick()
	if stand == 70:
		story.try_aside()

func go_door(e):
	var d: String = e.a[0]
	M.sfx("door")
	if d == "map":
		story.cmds([["fadeout"], ["map", e.a[1] if e.a.size() > 1 else ""]])
		return
	var q = d.split(":")
	var dr: String = e.a[1] if e.a.size() > 1 else "0"
	story.cmds([["fadeout"], ["room", q[0], ":" + (q[1] if q.size() > 1 else "a"), dr], ["fadein"]])

func find_near():
	var best = null
	var bd = 99.0
	var f = Vector2(sin(hero.dir * PI / 4), cos(hero.dir * PI / 4))
	for o in ents:
		if not (o.k in ["npc", "shop", "obj", "chest", "well", "lever", "piston"]):
			continue
		if o.k == "chest" and o.on:
			continue
		var x: float = o.a.x if o.has("a") else o.x
		var y: float = o.a.y if o.has("a") else o.y
		var d = Vector2(x - hero.x, (y - hero.y) * 1.1)
		var l = d.length()
		var rch = 1.5
		if o.k == "well":
			rch = 1.9
		if o.k == "piston":
			rch = 1.9
			if l < 1.0:
				l = 1.45
		if o.k == "npc" and o.e.kv.has("far"):
			rch = 2.7
		if l < rch and (l < .7 or d.normalized().dot(f) > .35 or o.k == "piston") and l < bd:
			bd = l
			best = o
	return best

func touch(o):
	var k: String = o.k
	if k in ["npc", "shop"]:
		var a = o.a
		var lab: String = o.e.kv.get("label", "t_" + o.e.a[0])
		if not a.held and not o.e.kv.has("stay") and a.pose == "":
			a.dir = dir_of(Vector2(hero.x - a.x, hero.y - a.y))
		if k == "shop":
			story.cmds([["call", story.stage(lab)], ["shop", o.e.a[3]]])
		else:
			story.play(story.stage(lab))
	elif k == "obj":
		story.play(story.stage(o.e.a[0]))
	elif k == "chest":
		open_chest(o)
	elif k == "well":
		story.play("well")
	elif k == "lever":
		o.on = not o.on
		M.setf(o.e.a[1], 1 if o.on else 0)
		M.sfx("lever")
		refresh()
		if o.e.kv.has("then"):
			story.play(o.e.kv.then)
	elif k == "piston":
		if o.stop > 0:
			o.stop = 0
			M.sfx("letgo")
			M.mel_to = 1
		else:
			o.stop = 60 * 9
			M.sfx("hold")
			M.mel_to = 0
			burst(o.x, o.y, o.h, 10)
func refresh():
	for o in ents:
		if o.k == "gate":
			var n = M.flag(o.e.a[2]) != 0
			if n != o.on:
				o.on = n
				M.sfx("gate")
func open_chest(o):
	o.on = true
	M.S.chests[room.id + o.e.a[0]] = 1
	M.sfx("chest")
	var q = o.e.a[1].split("*")
	var n = int(q[1]) if q.size() > 1 else 1
	if q[0] == "gold":
		M.S.gold += n
		story.cmds([["note", "%d marks." % n]])
	elif q[0] == "stores":
		M.S.stores += n
		story.cmds([["note", "Things for the pot. (%d)" % n]])
	else:
		M.give(q[0], n)
		story.cmds([["note", M.iname(q[0]) + (" x%d" % n if n > 1 else "") + "."]])
	burst(o.x, o.y, .4, 6)

func try_push(v: Vector2):
	if v.x != 0 and v.y != 0:
		return
	for o in ents:
		if o.k != "push":
			continue
		var d = Vector2(o.x - hero.x, o.y - hero.y)
		if d.length() < 1.05 and d.normalized().dot(v) > .75:
			o.t += 1
			if o.t < 14:
				return
			o.t = 0
			var nx: float = o.x + v.x
			var ny: float = o.y + v.y
			if blocked(nx, ny, height(o.x, o.y), o) or cell(int(floor(nx)), int(floor(ny))) == "_" :
				return
			for a in actors:
				if a != hero and a != pottle and abs(a.x - nx) < .7 and abs(a.y - ny) < .7:
					return
			o.x = nx
			o.y = ny
			M.S.flags["px_" + room.id + o.id] = [nx, ny]
			M.sfx("push")
			if o.e.kv.has("goal"):
				var g = spot(o.e.kv.goal)
				if Vector2(g.x - nx, g.y - ny).length() < .8:
					M.setf(o.e.kv.set, 1)
					M.sfx("good")
					refresh()
			return

func ent_tick(o):
	match o.k:
		"piston":
			if o.stop > 0:
				o.stop -= 1
				if o.stop == 0:
					M.sfx("letgo")
					M.mel_to = 1
			else:
				o.t += 1
				var k: float = fmod(o.t, o.per) / o.per
				var z = .5 - .5 * cos(k * TAU)
				z = clampf((z - .5) * 1.5 + .5, 0, 1)
				var nh: float = o.lo + (o.hi - o.lo) * z
				for a in actors:
					if abs(a.x - o.x) <= 1.0 and abs(a.y - o.y) <= 1.0:
						a.h = nh
				o.h = nh
		"belt":
			if hero and M.top() == self and not story.run and hero.x > o.x and hero.x < o.x + o.e.w and hero.y > o.y and hero.y < o.y + o.e.h:
				var s = -1.0 if o.e.kv.has("rev") and M.flag(o.e.kv.rev) else 1.0
				var nx: float = hero.x + float(o.e.a[0]) * s * .045
				var ny: float = hero.y + float(o.e.a[1]) * s * .045
				if can(hero, nx, ny):
					hero.x = nx
					hero.y = ny
		"foe":
			var a = o.a
			if story.run or M.top() != self or grace > 0:
				a.walk = false
				return
			var d = Vector2(hero.x - a.x, hero.y - a.y)
			var l = d.length()
			a.t += 1
			var see = l < 4.6 and M.S.heroes.caz.lv < M.D.FOE[a.kindf].lv + 5
			var v = Vector2.ZERO
			var sp = .03
			if see and a.t > 40:
				v = d.normalized()
				sp = .05
			else:
				if a.t % 130 == 0:
					o.go = a.home + Vector2(randf_range(-2.2, 2.2), randf_range(-1.6, 1.6))
				if o.has("go"):
					v = o.go - Vector2(a.x, a.y)
					v = v.normalized() if v.length() > .2 else Vector2.ZERO
			if v != Vector2.ZERO:
				a.dir = dir_of(v)
				a.walk = true
				if can(a, a.x + v.x * sp, a.y):
					a.x += v.x * sp
				if can(a, a.x, a.y + v.y * sp):
					a.y += v.y * sp
			else:
				a.walk = false
			if l < .8 and abs(a.h - hero.h) < .6:
				var behind = Vector2(sin(a.dir * PI / 4), cos(a.dir * PI / 4)).dot(d.normalized()) < -.3
				start_foe(o, behind)
		"guard":
			var a = o.a
			if story.run or M.top() != self:
				a.walk = false
				return
			if o.path.size() > 1:
				var g: Vector2 = o.path[o.i]
				var v = g - Vector2(a.x, a.y)
				if v.length() < .08:
					o.t += 1
					a.walk = false
					if o.t > 45:
						o.t = 0
						o.i = (o.i + 1) % o.path.size()
				else:
					v = v.normalized()
					a.x += v.x * .032
					a.y += v.y * .032
					a.dir = dir_of(v)
					a.walk = true
			else:
				o.t += 1
				if o.t > int(o.e.kv.get("turn", "150")):
					o.t = 0
					a.dir = (a.dir + 2) % 8
			var d = Vector2(hero.x - a.x, hero.y - a.y)
			var f = Vector2(sin(a.dir * PI / 4), cos(a.dir * PI / 4))
			if d.length() < 4.2 and (d.normalized().dot(f) > .86 or d.length() < .75) and grace <= 0 and sight(a, hero):
				story.play("caught")

func sight(a, b) -> bool:
	for i in range(1, 8):
		var k = i / 8.0
		var x = int(floor(lerp(a.x, b.x, k)))
		var y = int(floor(lerp(a.y, b.y, k)))
		if cell(x, y) == "#" or solid[clampi(y, 0, H - 1) * W + clampi(x, 0, W - 1)]:
			return false
	return true

func start_foe(o, behind := false):
	var e = o.e
	var enc: String = e.kv.get("enc", e.a[1])
	M.sfx("clash")
	M.battle.begin({"foes": enc.split(","), "bg": room.get("bt", "beach"), "music": e.kv.get("music", ""), "first": behind, "after": foe_done.bind(o)})
func foe_done(win, o):
	if win and o.e.kv.has("once"):
		M.setf("beat_" + room.id + "_" + o.e.a[0])
	if win:
		actors.erase(o.a)
		ents.erase(o)
		gone[o.e] = 1
	grace = 45 if win else 150

func actor_tick(a):
	a.t += 0 if a.kindf != "" else 1
	if a.emot > 0:
		a.emot -= 1
		if a.emot == 0:
			a.emo = ""
	if a.hop > 0:
		a.hop -= 1
	if a.path != null:
		var g: Vector2 = a.path
		var v = g - Vector2(a.x, a.y)
		if v.length() <= a.sp * 1.2:
			a.x = g.x
			a.y = g.y
			a.path = null
			a.walk = false
		else:
			v = v.normalized()
			a.x += v.x * a.sp
			a.y += v.y * a.sp
			a.dir = dir_of(v)
			a.walk = true
	elif a != hero and a != pottle and a.ent == null:
		a.walk = false
	elif a == hero and story.run:
		a.walk = false
	if a.walk:
		a.anim += a.sp * 2.1
	var hh = height(a.x, a.y)
	if on_piston(a.x, a.y):
		a.h = hh
	else:
		a.h = move_toward(a.h, hh, .07) if not swim else lerpf(a.h, hh, .08)
	if a == hero and pottle and not story.run:
		if trail.is_empty() or Vector2(trail[-1].x - a.x, trail[-1].y - a.y).length() > .15:
			trail.append(Vector2(a.x, a.y))
		if trail.size() > 9:
			var g: Vector2 = trail[0]
			trail.pop_front()
			var v = g - Vector2(pottle.x, pottle.y)
			if v.length() > .02:
				pottle.dir = dir_of(v)
			pottle.x = g.x
			pottle.y = g.y
			pottle.anim += .3
	if a == pottle and a.t % 700 == 699:  # Pottle is suddenly a foot to the left
		a.x += -.45 if a.x > 1.5 else .45
		M.sfx("skip", 1, .4)

func burst(x, y, h, n := 8, c := Color(1, .85, .45)):
	var p = scr(x, y, h)
	for i in n:
		parts.append({"x": p.x, "y": p.y - 8, "vx": randf_range(-1, 1), "vy": randf_range(-1.2, .3), "t": 0, "n": randi_range(15, 40), "c": c})

func center_cam():
	cam = cam_goal()
func view_size() -> Vector2:
	return bg.texture.get_size() if bg.texture else Vector2(320, 180)
func clampcam(c: Vector2) -> Vector2:
	var s = view_size()
	c.x = clampf(c.x, 0, s.x - 320) if s.x > 320 else (s.x - 320) / 2
	c.y = clampf(c.y, 0, s.y - 180) if s.y > 180 else (s.y - 180) / 2
	return c
func cam_goal() -> Vector2:
	var p = scr(hero.x, hero.y, hero.h)
	return clampcam(p - Vector2(160, 106))
func cam_tick():
	if cam_to != null:
		cam_t = min(1.0, cam_t + cam_to[1])
		var k = cam_t * cam_t * (3 - 2 * cam_t)
		cam = cam_from.lerp(clampcam(cam_to[0]), k)
	else:
		cam = cam.lerp(cam_goal(), .16)

# ---------- drawing
func sync():
	var o = -(cam * 2).round() / 2
	if M.shake > 0:
		o += Vector2(randf_range(-1, 1), randf_range(-1, 1)) * M.shake
	bg.position = o
	act.position = o
	front.position = o
	var ra: Array = []
	for i in 8:
		ra.append(Vector4(rests[i][0], rests[i][1], rests[i][2], 0) if i < rests.size() else Vector4(0, 0, 0, 0))
	for m in [bg.material, act.material]:
		m.set_shader_parameter("rest", ra)
		m.set_shader_parameter("tm", M.tick / 60.0)
		m.set_shader_parameter("tint", tintc)
	act.queue_redraw()
	front.queue_redraw()

func in_rest(x, y) -> bool:
	for r in rests:
		if Vector2(x - r[0], (y - r[1]) * 1.15).length() < r[2]:
			return true
	return false

func _draw_act():
	var L: Array = []
	for a in actors:
		if a.vis:
			L.append([a.y, a, 0])
	for o in ents:
		if o.k in ["piston", "gate", "lever", "push", "chest"]:
			L.append([o.y - (.9 if o.k == "piston" else 0.0), o, 1])
	L.sort_custom(func(p, q): return p[0] < q[0])
	for q in L:
		if q[2]:
			draw_ent(q[1])
		else:
			draw_actor(q[1])

func col(row, amb := 0.0, white := 0.0, a := 1.0) -> Color:
	return Color(row / 128.0, amb, white, a)
func draw_actor(a):
	var p = scr(a.x, a.y, a.h).round()
	var hop = 0
	if a.hop > 0:
		hop = int(sin(a.hop / 16.0 * PI) * 9)
	var still: bool = a.held
	var c = col(a.y, 1.0 if still or (in_rest(a.x, a.y) and a.id != "caz" and a.ent and a.held) else 0.0, a.white, a.a)
	if swim and not still:
		hop += int(3 + sin((a.t + a.x * 9) * .05) * 2.5)
	if not still or true:
		act.draw_texture_rect_region(M.tex("shadow"), Rect2(p.x - 10, p.y - 4, 20, 8), Rect2(0, 0, 20, 8), Color(a.y / 128.0, 0, 0, .5))
	if M.D.FOE.has(a.look) and not a.look in M.D.PEOPLE and M.tex("g_" + a.look) != null:
		var i = int(a.t / 16) % 2
		var fl: bool = a.dir > 4
		act.draw_texture_rect_region(M.tex("g_" + a.look), Rect2(p.x - 40, p.y - 64 - hop, -80 if fl else 80, 72), Rect2(i * 80, 0, 80, 72), c)
		return
	if a.look == "pottle":
		var d0: int = a.dir if a.dir <= 4 else 8 - a.dir
		act.draw_texture_rect_region(M.tex("f_pottle"), Rect2(p.x - 18, p.y - 30 - hop, -36 if a.dir > 4 else 36, 36), Rect2((1 + int(a.anim) % 4 if a.walk or fmod(a.anim, 1.0) > .5 else 0) * 36, d0 * 36, 36, 36), c)
		return
	var d: int = a.dir if a.dir <= 4 else 8 - a.dir
	var fl: bool = a.dir > 4
	var r = Rect2(0, d * 56, 48, 56)
	if a.pose != "":
		var i: int = EM.find(a.pose)
		if i >= 0:
			r = Rect2(i * 48, (5 if a.dir in [0, 1, 7, 4] else 6) * 56, 48, 56)
	elif a.walk:
		r.position.x = (3 + int(a.anim) % 6) * 48
	elif not still:
		var k: int = (a.t + int(a.x * 37)) % 200
		r.position.x = 96 if k < 7 else 48 if (a.t / 34 + int(a.x)) % 2 else 0
	act.draw_texture_rect_region(M.tex("f_" + a.look), Rect2(p.x - 24, p.y - 52 - hop, -48 if fl else 48, 56), r, c)
const EM := ["nod", "shake", "jump", "slump", "laugh", "point", "cheer", "hips", "think", "sit", "kneel", "lie", "reach", "shout"]

func osp(n, o, h, row, amb := 0.0):
	var q = M.D.OB[n]
	var p = scr(o.x, o.y, h).round()
	act.draw_texture(M.tex("o_" + n), Vector2(p.x - q[2], p.y - q[3]), col(row, amb))
func draw_ent(o):
	match o.k:
		"chest":
			osp("chest1" if o.on else "chest0", o, height(o.x, o.y), o.y)
		"piston":
			osp("pistonb" if o.e.kv.has("b") else "piston", o, o.h, o.y + .8, 1.0 if o.stop > 0 else 0.0)
		"gate":
			if not o.on:
				osp("gate3" if o.w > 2.5 else "gate2", o, height(o.x, o.y), o.y)
		"lever":
			osp("lever1" if o.on else "lever0", o, height(o.x, o.y), o.y)
		"push":
			osp(o.spr, o, height(o.x, o.y), o.y, 1.0 if o.spr in ["ball", "arrow"] else 0.0)

func _draw_front():
	for p in parts:
		front.draw_rect(Rect2(int(p.x), int(p.y), 2 if p.t < p.n / 2 else 1, 2 if p.t < p.n / 2 else 1), p.c)
	if room.has("sparks"):  # sparks that never land
		var s = room.sparks.split(",")
		for i in 24:
			var a = i * 2.4
			var q = scr(float(s[0]), float(s[1]), float(s[2])) + Vector2(cos(a) * (6 + i * 1.3), sin(a * 1.7) * (5 + i))
			front.draw_rect(Rect2(int(q.x), int(q.y), 1 + i % 2, 1 + i % 2), Color(1, .72 + .2 * (i % 2), .3))
	for r in rests:
		if r[2] > 0:
			for i in 14:
				var a = i * 2.399
				var q = scr(r[0] + cos(a) * r[2] * sqrt((i + .5) / 14.0), r[1] + sin(a) * r[2] * .85 * sqrt((i + .5) / 14.0), .4 + i % 5 * .5)
				front.draw_rect(Rect2(int(q.x), int(q.y), 1, 1), Color(1, .9, .55, .9))
	for o in ents:
		if o.k == "guard" and M.top() == self:
			var a = o.a
			var p = scr(a.x, a.y, a.h) - Vector2(0, 4)
			var P = PackedVector2Array([p])
			for i in 7:
				var an: float = a.dir * PI / 4 + (i - 3) * .17
				P.append(p + Vector2(sin(an) * 4.2 * T, cos(an) * 4.2 * SI))
			front.draw_colored_polygon(P, Color(1, .95, .6, .22))

func on(p: Vector2) -> Vector2:  # a place in the room, on the 1280x720 screen
	return (p - (cam * 2).round() / 2) * 4
func draw_ui(u):
	for a in actors:
		if a.emo != "":
			var p = on(scr(a.x, a.y, a.h) - Vector2(0, 52))
			u.card(p.x - 24, p.y - 58, 48, 48)
			u.tail(p.x - 4, p.y - 12)
			u.put(p.x, p.y - 22, a.emo, 36, u.RED if a.emo == "!" else u.INK, "bold", 1)
	if M.top() == self and not story.run:
		if near != null:
			var x: float = near.a.x if near.has("a") else near.x
			var y: float = near.a.y if near.has("a") else near.y
			var hh: float = (1.9 if near.has("a") else 1.2) + (near.h if near.k == "piston" else height(x, y))
			var p = on(scr(x, y, hh + (.8 if near.has("a") else 0.4))) + Vector2(0, sin(M.tick * .1) * 4)
			u.card(p.x - 31, p.y - 44, 62, 40)
			u.tail(p.x - 4, p.y - 6)
			for i in 3:
				u.draw_circle(Vector2(p.x - 15 + i * 15, p.y - 24 - max(0.0, sin(M.tick * .12 - i * .9)) * 5), 4, u.INK, true, -1, true)
			var w: String = {"npc": "Talk", "shop": "Talk", "chest": "Open", "well": "Lean over", "lever": "Pull", "piston": "Let go" if near.k == "piston" and near.stop > 0 else "Stop it"}.get(near.k, "Look")
			u.mode(3)
			u.hint(9, 224, ["ok", w], true)
			u.mode()
	if loc_t > 0 and (M.top() == self or story.run) and not (M.battle in M.stack):
		var k: float = clampf(min((150 - loc_t) / 14.0, loc_t / 14.0), 0, 1)
		k = 1 - (1 - k) * (1 - k)
		var w: float = u.wd(room.name, 32, "caps") + 56
		u.card(-w - 20 + (w + 44) * k, 26, w, 58)
		u.put(-w - 20 + (w + 44) * k + 28, 65, room.name, 32, u.INK, "caps")
	story.draw_ui(u)
