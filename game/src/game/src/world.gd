extends Node3D
# The overworld: simple 3D ground in flat colours, with drawn people walking on it.
var M
var d = {}
var W = 160
var H = 112
var hg: Array = []
var x = 14.0
var z = 60.0
var y = 0.0
var dir = 0
var anim = 0.0
var walking = false
var yaw = 0
var yawf = 0.0
var cam: Camera3D
var ground: MeshInstance3D
var caz: Sprite3D
var pot: Sprite3D
var shad: MeshInstance3D
var domes: Array = []
var marks: Array = []
var lamp: MeshInstance3D
var cool = 0
var next = 1800
var warn = 0
var near = null
var over = false
var built = false
var trail: Array = []
var name_t = 0
var still = 0
var grace = 0
const COL := {"h": Color(.50, .60, .32), "w": Color(.69, .64, .47), "k": Color(.60, .56, .53), "s": Color(.80, .73, .46), "n": Color(.47, .45, .52), "a": Color(.93, .64, .24)}
const REG := {"w": "west", "h": "hills", "k": "karst", "s": "coast", "n": "north", "a": "amber"}
const SH := """shader_type spatial; render_mode unshaded, cull_disabled, shadows_disabled;
uniform vec3 fog = vec3(.70,.80,.90); uniform sampler2D nz : repeat_enable, filter_linear_mipmap; varying vec3 c; varying float f; varying vec3 w;
void vertex(){ c=COLOR.rgb; w=VERTEX; vec4 v=MODELVIEW_MATRIX*vec4(VERTEX,1.0); f=smoothstep(15.0,46.0,-v.z); }
void fragment(){ float n=texture(nz,vec2(w.x+w.z,w.y*1.3)*.32).r-.5; float n2=texture(nz,vec2(w.x-w.z,w.y*.4)*1.1).r-.5; ALBEDO=mix(c*(1.0+n*.42+n2*.22),fog,f); }"""
const SHG := """shader_type spatial; render_mode unshaded, cull_disabled, shadows_disabled;
uniform sampler2D ground : repeat_disable, filter_linear_mipmap_anisotropic; uniform sampler2D nz : repeat_enable, filter_linear_mipmap; uniform vec3 fog = vec3(.70,.80,.90); uniform float t; uniform vec2 size; varying vec3 w; varying float f;
void vertex(){ w=VERTEX; vec4 v=MODELVIEW_MATRIX*vec4(VERTEX,1.0); f=smoothstep(15.0,46.0,-v.z); }
void fragment(){ vec2 u=w.xz/size; vec3 g=texture(ground,u).rgb; float wet=smoothstep(.02,.12,g.b-g.r)*step(w.y,.1);
 vec2 q=vec2(texture(nz,w.xz*.11+vec2(t*.012,t*.007)).r,texture(nz,w.xz*.09-vec2(t*.009,-t*.011)).r)-.5; if(wet>.0) g=mix(g,texture(ground,u+q*.9/size).rgb,wet);
 float d=texture(nz,w.xz*.62).r-.5; g*=1.0+d*.22*(1.0-wet)*(1.0-f); float gl=smoothstep(.60,.70,texture(nz,w.xz*vec2(.35,.9)+q).r)*wet; g+=gl*.16;
 float cl=smoothstep(.50,.62,texture(nz,w.xz*.013+vec2(t*.0022,t*.0012)).r); g*=1.0-.17*cl; ALBEDO=mix(g,fog,f); }"""
const SHT := """shader_type spatial; render_mode unshaded, cull_disabled, shadows_disabled;
uniform sampler2D tx : filter_nearest_mipmap; uniform vec3 fog = vec3(.70,.80,.90); uniform float t; varying float f;
void vertex(){ vec3 r=normalize(vec3(INV_VIEW_MATRIX[0].x,0.0,INV_VIEW_MATRIX[0].z)); float sway=UV2.y>.6?sin(t*1.3+VERTEX.x*.7+VERTEX.z)*.03:0.0; VERTEX+=r*(UV2.x+sway)+vec3(0.0,UV2.y,0.0); vec4 v=MODELVIEW_MATRIX*vec4(VERTEX,1.0); f=smoothstep(15.0,46.0,-v.z); }
void fragment(){ vec4 a=texture(tx,UV); if(a.a<.5) discard; ALBEDO=mix(a.rgb,fog,f); }"""
var gmat: ShaderMaterial
var tmat: ShaderMaterial
func smat(code: String) -> ShaderMaterial:
	var sh = Shader.new()
	sh.code = code
	var q = ShaderMaterial.new()
	q.shader = sh
	return q
func mipped(n: String) -> Texture2D:
	var i: Image = M.tex(n).get_image()
	i.generate_mipmaps()
	return ImageTexture.create_from_image(i)
var mat: ShaderMaterial
func _ready():
	visible = false
	d = M.json("world")
	W = int(d.w)
	H = int(d.h)
	hg = d.hgt
func build():
	built = true
	mat = smat(SH)
	gmat = smat(SHG)
	gmat.set_shader_parameter("ground", mipped("worldground"))
	gmat.set_shader_parameter("nz", mipped("worldnoise"))
	gmat.set_shader_parameter("size", Vector2(W, H))
	tmat = smat(SHT)
	tmat.set_shader_parameter("tx", mipped("worldtrees"))
	cam = Camera3D.new()
	cam.fov = 38
	cam.far = 90
	add_child(cam)
	var env = WorldEnvironment.new()
	var e = Environment.new()
	e.background_mode = Environment.BG_COLOR
	e.background_color = Color(.70, .80, .90)
	env.environment = e
	add_child(env)
	env.name = "Env"
	mat.set_shader_parameter("nz", mipped("worldnoise"))
	var sq = SurfaceTool.new()
	sq.begin(Mesh.PRIMITIVE_TRIANGLES)
	quad(sq, Vector3(-60, -.24, -60), Vector3(W + 60, -.24, -60), Vector3(W + 60, -.24, H + 60), Vector3(-60, -.24, H + 60), Color.WHITE)
	add_mesh(sq, gmat)
	for cz in range(0, H - 1, 16):
		for cx in range(0, W - 1, 16):
			chunk(cx, cz)
	var st = SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for t in d.trees:
		tree(st, t[0] + .5, ht(t[0] + .5, t[1] + .5), t[1] + .5, t[2])
	add_mesh(st, tmat)
	st = SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for p in d.places:
		place_shape(st, p[5], p[2], ht(p[2], p[3]), p[3])
	add_mesh(st)
	for b in d.blocks:
		st = SurfaceTool.new()
		st.begin(Mesh.PRIMITIVE_TRIANGLES)
		dome(st, b[2])
		var m = add_mesh(st)
		m.position = Vector3(b[0], ht(b[0], b[1]) - .2, b[1])
		domes.append(m)
	st = SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	prism(st, Vector3.ZERO, 1.3, .5, .4, 6, Color(1, .82, .42))
	quad(st, Vector3(0, .4, 0), Vector3(0, 2.2, 0), Vector3(1.0, 1.2, 0), Vector3(.9, .6, 0), Color(1, .92, .7))
	lamp = add_mesh(st)
	caz = spr("f_caz", 48, 56)
	pot = spr("f_pottle", 36, 36)
	shad = MeshInstance3D.new()
	st = SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	prism(st, Vector3.ZERO, .3, .3, .01, 8, Color(.2, .2, .15))
	shad.mesh = st.commit()
	shad.material_override = mat
	add_child(shad)
func spr(n, w, h) -> Sprite3D:
	var s = Sprite3D.new()
	s.texture = M.tex(n)
	s.region_enabled = true
	s.region_rect = Rect2(0, 0, w, h)
	s.pixel_size = .028
	s.billboard = BaseMaterial3D.BILLBOARD_FIXED_Y
	s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	s.shaded = false
	s.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	add_child(s)
	return s
func add_mesh(st, mt = null) -> MeshInstance3D:
	var m = MeshInstance3D.new()
	m.mesh = st.commit()
	m.material_override = mt if mt else mat
	add_child(m)
	return m
func hv(ix: int, iz: int) -> float:
	return float(hg[clampi(iz, 0, H - 1) * W + clampi(ix, 0, W - 1)])
func ht(px: float, pz: float) -> float:
	var i = int(floor(px))
	var j = int(floor(pz))
	var u = px - i
	var v = pz - j
	return lerpf(lerpf(hv(i, j), hv(i + 1, j), u), lerpf(hv(i, j + 1), hv(i + 1, j + 1), u), v)
func tri(st, a: Vector3, b: Vector3, c: Vector3, col: Color):
	for p in [a, b, c]:
		st.set_color(col)
		st.add_vertex(p)
func quad(st, a, b, c, e, col):
	tri(st, a, b, c, col)
	tri(st, a, c, e, col)
func shade_(a: Vector3, b: Vector3, c: Vector3) -> float:
	var n = (c - a).cross(b - a).normalized()
	if n.y < 0:
		n = -n
	return .74 + .34 * clampf(n.dot(Vector3(-.5, .75, -.42).normalized()), 0, 1)
func chunk(cx, cz):
	var st = SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for j in range(cz, mini(cz + 16, H - 1)):
		for i in range(cx, mini(cx + 16, W - 1)):
			var a = Vector3(i, hv(i, j), j)
			var b = Vector3(i + 1, hv(i + 1, j), j)
			var c = Vector3(i + 1, hv(i + 1, j + 1), j + 1)
			var e = Vector3(i, hv(i, j + 1), j + 1)
			a.y = maxf(a.y, -.2)
			b.y = maxf(b.y, -.2)
			c.y = maxf(c.y, -.2)
			e.y = maxf(e.y, -.2)
			quad(st, a, b, c, e, Color.WHITE)
	add_mesh(st, gmat)
func prism(st, p: Vector3, r0: float, r1: float, h: float, n: int, col: Color, rot := 0.0):
	for i in n:
		var a = rot + i * TAU / n
		var b = rot + (i + 1) * TAU / n
		var A = Vector3(cos(a), 0, sin(a))
		var B = Vector3(cos(b), 0, sin(b))
		var k = .72 + .3 * clampf((A + B).normalized().dot(Vector3(-.75, 0, -.65)) * .5 + .5, 0, 1)
		quad(st, p + A * r0, p + A * r1 + Vector3(0, h, 0), p + B * r1 + Vector3(0, h, 0), p + B * r0, col * k)
		tri(st, p + Vector3(0, h, 0), p + A * r1 + Vector3(0, h, 0), p + B * r1 + Vector3(0, h, 0), col * 1.05)
func tree(st, px, py, pz, r):  # one upright drawing that always faces the camera
	var i: int = "hwksna".find(r) * 2 + (int(px * 7 + pz * 3) % 2)
	var s = .62 + fmod(px * 3.7 + pz * 1.3, .36)
	var jx = fmod(px * 5.3 + pz * 2.1, .7) - .35
	var o = Vector3(px + jx, py - .06, pz + fmod(px * 2.37 + pz * 4.61, .8) - .4)
	for q in [[-.5, 1], [-.5, 0], [.5, 0], [-.5, 1], [.5, 0], [.5, 1]]:
		st.set_uv(Vector2((i + .01 + (q[0] + .5) * .98) / 12.0, .005 + .99 * q[1]))
		st.set_uv2(Vector2(q[0] * 1.6 * s, (1 - q[1]) * 2.25 * s))
		st.add_vertex(o)
func house(st, p: Vector3, w: float, wall: Color, roof: Color, rot := .785):
	prism(st, p, w, w, w * .9, 4, wall, rot)
	prism(st, p + Vector3(0, w * .9, 0), w * 1.2, .05, w * .9, 4, roof, rot)
func place_shape(st, k: String, px, py, pz):
	var p = Vector3(px, py - .1, pz)
	var wood = Color(.66, .52, .38)
	var red = Color(.70, .32, .24)
	var wh = Color(.94, .92, .86)
	var blu = Color(.35, .47, .62)
	var br = Color(.72, .56, .28)
	match k:
		"hut":
			for q in [[-1, -.6], [.9, -1], [0, .4 - 1.6]]:
				house(st, p + Vector3(q[0], 0, q[1]), .55, wood, Color(.42, .46, .48))
				prism(st, p + Vector3(-2.2, 0, -.8), .5, .25, 2.4, 5, br)
		"foot":
			prism(st, p + Vector3(0, 1.2, -1.2), 2.0, 1.6, .7, 8, br)
			prism(st, p + Vector3(0, 1.9, -1.6), .8, .6, 4.2, 6, br)
			prism(st, p + Vector3(.2, 6, -2.2), 1.1, .8, 1.1, 6, br)
			for q in [[-1.1, -.6], [1.2, -.8]]:
				house(st, p + Vector3(q[0], 0, q[1]), .45, wood, red)
		"castle":
			prism(st, p + Vector3(0, 0, -1), 2.3, 2.3, .9, 6, Color(.66, .64, .64))
			for q in [[-1.5, -1.6], [1.5, -1.6], [0, -2.2]]:
				prism(st, p + Vector3(q[0], .5, q[1]), .5, .45, 2.6, 6, Color(.7, .68, .68))
				prism(st, p + Vector3(q[0], 3.1, q[1]), .6, .02, 1.0, 6, blu)
			house(st, p + Vector3(0, .8, -.8), .7, wh, blu)
		"white":
			for q in [[-1.6, -1, .6], [0, -1.6, .8], [1.6, -1.1, .6], [-.8, -.3, .4], [.9, -.2, .4]]:
				house(st, p + Vector3(q[0], 0, q[1]), q[2], wh, Color(.86, .5, .32))
			prism(st, p + Vector3(.2, 0, -2.6), .45, .3, 4.6, 6, wh)
		"town":
			for q in [[-1, -.7], [.9, -.9], [0, -1.7]]:
				house(st, p + Vector3(q[0], 0, q[1]), .55, wh, blu)
		"mine":
			prism(st, p + Vector3(0, 0, -.6), 1.0, .7, 1.0, 5, Color(.5, .47, .46))
			quad(st, p + Vector3(-.4, 0, .4), p + Vector3(-.4, .8, .3), p + Vector3(.4, .8, .3), p + Vector3(.4, 0, .4), Color(.12, .1, .12))
		"house":
			prism(st, p + Vector3(0, 0, -1), 1.5, 1.5, 1.2, 4, Color(.86, .87, .88), .785)
			prism(st, p + Vector3(0, 1.2, -1), 1.7, .8, .6, 4, Color(.42, .45, .5), .785)
		"quay":
			prism(st, p + Vector3(0, 0, -1), 1.6, 1.3, .6, 8, br)
			prism(st, p + Vector3(.9, .5, -1.4), .2, .15, 2.6, 5, wood)
			house(st, p + Vector3(-1, .4, -.8), .5, wood, red)
		"ring":
			for i in 7:
				var a = i * TAU / 7
				prism(st, p + Vector3(cos(a) * 1.5, 0, sin(a) * 1.5 - 1.4), .16, .1, 1.1, 4, Color(1, .84, .46))
		"tree":
			prism(st, p + Vector3(0, 0, -1), .16, .14, .8, 5, Color(.42, .32, .24))
			prism(st, p + Vector3(0, .6, -1), .8, .3, 1.1, 7, Color(.44, .6, .28))
func dome(st, r):
	for k in 48:
		var i: int = k % 12
		var j: int = k / 12
		var a0 = i * TAU / 12
		var a1 = (i + 1) * TAU / 12
		var b0 = j * PI / 8
		var b1 = (j + 1) * PI / 8
		var P = func(a, b): return Vector3(cos(a) * cos(b), sin(b) * .8, sin(a) * cos(b)) * r
		if (i + j) % 2:
			quad(st, P.call(a0, b0), P.call(a0, b1), P.call(a1, b1), P.call(a1, b0), Color(1, .74, .32) * (.8 + .08 * j))

# ---------- coming and going
func pl(id: String) -> Variant:
	for p in d.places:
		if p[0] == id:
			return p
	return null
func place(id: String):
	var p = pl(id)
	if p:
		x = p[2]
		z = p[3] + 1.7
		dir = 0
func enter(id := ""):
	if not built and DisplayServer.get_name() != "headless":
		build()
	if id != "":
		place(id)
	else:
		x = M.S.wx
		z = M.S.wz
	if x == 0 and z == 0:
		place("strand")
	y = ht(x, z)
	M.S.onmap = true
	save_pos()
	cool = 0
	next = randi_range(1500, 2400)
	warn = 0
	trail.clear()
	grace = 40
	name_t = 0
	M.music("road")
	M.mel_to = 1
	for i in domes.size():
		domes[i].visible = not M.flag(d.blocks[i][3])
func save_pos():
	M.S.wx = x
	M.S.wz = z
func back():
	M.music("road")
	grace = 60
	cool = 0
	warn = 0
func show_it(v: bool):
	visible = v
	if built:
		cam.current = v
func ok(px, pz) -> bool:
	if px < 1 or pz < 1 or px >= W - 1 or pz >= H - 1 or d.walk[int(pz)][int(px)] == "0":
		return false
	for b in d.blocks:
		if not M.flag(b[3]) and Vector2(px - b[0], pz - b[1]).length() < b[2] + .2:
			return false
	return true
func region() -> String:
	return REG[d.reg[int(z)][int(x)]]
func tick():
	var s = M.field.story
	if s.run:
		s.tick()
		return
	s.over = false
	if grace > 0:
		grace -= 1
	if M.hit.men or M.hit.start:
		M.eat()
		M.sfx("ok")
		save_pos()
		M.push(M.menu)
		return
	if M.hit.l1:
		yaw += 1
		M.eat()
	if M.hit.r1:
		yaw -= 1
		M.eat()
	if M.hit.sel:
		M.eat()
		M.setf("bigmap", 0 if M.flag("bigmap") else 1)
		M.sfx("card")
	s.aside_tick()
	if still == 100 and warn == 0:
		s.try_aside()
	yawf = lerpf(yawf, yaw * PI / 4, .14)
	var v = Vector2(int(M.held.right) - int(M.held.left), int(M.held.down) - int(M.held.up))
	walking = v != Vector2.ZERO
	if walking:
		still = 0
		dir = int(round(atan2(v.x, v.y) / (PI / 4))) & 7
		var w = v.normalized().rotated(-yaw * PI / 4) * .052
		var ox = x
		var oz = z
		if ok(x + w.x, z + w.y):
			x += w.x
			z += w.y
		elif ok(x + w.x, z):
			x += w.x
		elif ok(x, z + w.y):
			z += w.y
		if ox != x or oz != z:
			anim += .16
			M.S.steps += 1
			encounter()
			if M.top() != self:
				return
		if trail.is_empty() or Vector2(trail[-1].x - x, trail[-1].y - z).length() > .12:
			trail.append(Vector2(x, z))
			if trail.size() > 10:
				trail.pop_front()
	else:
		still += 1
		if warn > 0 and still == 45:
			warn = 0
			cool = 0
			next = randi_range(900, 1600)
			M.toast("It went the other way.")
	y = ht(x, z)
	near = null
	for p in d.places:
		if Vector2(p[2] - x, p[3] - z).length() < 1.5:
			near = p
	if name_t > 0:
		name_t -= 1
	if near != null and M.hit.ok:
		M.eat()
		go_in(near)
func encounter():
	if M.flag("noaxe"):
		return
	var L: Array = M.D.ENC[region()]
	cool += 1
	var k: float = [.6, 1.0, 5.0][int(M.opts.lid)]
	if warn > 0:
		warn -= 1
		if warn % 16 == 0:
			M.sfx("lid", randf_range(.9, 1.1))
		if warn == 0:
			var f: Array = L[randi() % L.size()]
			cool = 0
			next = randi_range(1500, 2400)
			save_pos()
			M.sfx("clash")
			M.battle.begin({"foes": f, "bg": {"west": "beach", "hills": "field", "karst": "field", "coast": "field", "north": "border", "amber": "amber"}[region()]})
	elif cool > next * k and grace == 0:
		var top = 0
		for f in L:
			for i in f:
				top = maxi(top, int(M.D.FOE[i].lv))
		if M.S.heroes.caz.lv >= top + 5:
			cool = 0
			return
		warn = 80
		M.sfx("lid")
func go_in(p):
	if not M.field.R.has(p[4]):
		M.toast("Not yet built.")
		return
	M.sfx("door")
	save_pos()
	M.stack.erase(self)
	M.push(M.field)
	if M.stack.size() > 1 and M.stack[0] == M.field:
		M.stack.pop_front()
	M.fade = 1
	M.fade_col = Color.BLACK
	M.fade_to = 0
	M.fade_sp = .05
	M.field.load_room(p[4])

# ---------- drawing
func sync():
	if not built:
		return
	for q in [gmat, tmat]:
		q.set_shader_parameter("t", M.tick / 60.0)
	var c = Vector3(x, y, z)
	var back = Vector3(sin(yawf), 0, cos(yawf))
	cam.position = c + back * 9.0 + Vector3(0, 6.6, 0)
	cam.look_at(c + Vector3(0, 1.0, 0) - back * 1.2)
	caz.position = c + Vector3(0, .69, 0)
	frame(caz, dir, 48, 56, (3 + int(anim) % 6) if walking else (M.tick / 34) % 2)
	shad.position = c + Vector3(0, .04, 0)
	if M.flag("pottle") and trail.size():
		var q: Vector2 = trail[0]
		pot.visible = true
		pot.position = Vector3(q.x, ht(q.x, q.y) + .42 + (.05 * (M.tick % 4 / 2) if warn > 0 else 0.0), q.y)
		frame(pot, dir, 36, 36, 1 + int(anim) % 4 if walking else 0)
	else:
		pot.visible = false
	lamp.position = Vector3(138, 5.4 - .35 * M.ch(), 46)
	lamp.rotation.y = .4
func frame(s: Sprite3D, dd: int, w: int, h: int, i: int):
	var r: int = dd if dd <= 4 else 8 - dd
	s.flip_h = dd > 4
	s.region_rect = Rect2(i * w, r * h, w, h)
func draw_ui(u):
	if M.top() != self:
		return
	if built and M.field.story.aside != null:
		M.field.story.draw_aside(u, cam.unproject_position(caz.position - Vector3(0, .6, 0)) * 2)
	var big: bool = M.flag("bigmap")
	if big:
		u.menu_mode()
	else:
		u.mode(3, 304, 18)
	var s = 1.75 if big else .5
	var ox = 160 - 80 * s if big else 236.0
	var oy = 116 - 56 * s if big else 6.0
	u.slip(ox - 4, oy - 4, W * s + 9, H * s + 9, false, false)
	u.texr(M.tex("worldmap" if big else "worldmini"), Rect2(ox, oy, W * s, H * s))
	for b in d.blocks:
		if not M.flag(b[3]):
			u.rect(Rect2(ox + b[0] * s - 2, oy + b[1] * s - 2, 4, 4), Color(1, .7, .2))
	for p in d.places:
		if M.flag("seen_" + p[0]) or big:
			u.rect(Rect2(ox + p[2] * s - 1, oy + p[3] * s - 1, 2, 2), u.INK)
			if big and (M.flag("seen_" + p[0]) or p[0] == goal()):
				u.text(ox + p[2] * s + 4, oy + p[3] * s - 5, p[1], u.PALE, true)
	var g = pl(goal())
	if g != null and M.tick / 20 % 2:
		u.rect(Rect2(ox + g[2] * s - 2, oy + g[3] * s - 2, 5, 5), u.RED)
	u.rect(Rect2(ox + x * s - 1, oy + z * s - 1, 3, 3), Color.WHITE)
	u.rect(Rect2(ox + x * s, oy + z * s, 1, 1), u.RED)
	u.menu_mode()
	if near != null:
		M.setf("seen_" + near[0])
		var w: int = u.tw(near[1]) + 40
		u.slip(160 - w / 2, 30, w, 19, false, false)
		u.key(166 - w / 2, 34, "ok")
		u.text(186 - w / 2, 36, near[1])
	if warn > 0 and warn % 20 > 6:
		u.text(150, 90, "clink!", u.PALE, true)
	u.mode(3)
	var h: String = M.S.get("hint", "")
	if h != "" and still > 60:
		u.slip(8, 216, u.tw(h) + 18, 17, false, false)
		u.text(16, 221, h)
func goal() -> String:
	return M.S.get("next", "")
