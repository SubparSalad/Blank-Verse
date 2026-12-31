extends RefCounted
# A test player. bot=script:<file> runs steps from a text file; bot=fight:party:level:foes[:diff] plays one battle hands off.
var M
var rate = 1
var slow = true
var steps: Array = []
var ip = 0
var wait = 0
var hold = {}
var shots = []
var mode = ""
var A: Array = []
var res = []
var idle = 0
var tcount = 0
var out = "scratch/shots"
var skip_say = false
var deaths = 0
var last = ""
var quit_in = -1
var path: Array = []
var maxt = 0
var tap_t = 0
var until = ""
func setup(a: String):
	var q = a.split("=", true, 1)[1].split(":")
	mode = q[0]
	A = Array(q).slice(1)
	if mode == "fight":
		rate = 400
		slow = false
	if mode == "script":
		steps = Array(FileAccess.get_file_as_string(A[0]).split("\n")).map(func(l): return l.strip_edges()).filter(func(l): return l != "" and l[0] != "#")
		slow = false
func start() -> bool:
	M.opts.lid = 1
	if mode == "fight":
		fight()
		return true
	return false
func gear(P: Array, lv: int):  # what a player would sensibly have by this level
	var a = ["ground", "ashgrip", "kessel", "lake", "whale", "white", "hand", "sun", "long"]
	var r = ["leather", "padded", "scale", "lakecoat", "sail", "court", "bronze", "border", "ember", "wait"]
	for h in P:
		var H = M.S.heroes[h]
		H.lv = lv
		H.bond = 0 if lv < 6 else 90 if lv < 25 else 160
		M.learn_check(h)
	if lv > 4:
		for h in P:
			M.S.heroes[h].edge = a[clampi(lv / 5 - 1, 0, 8)]
			M.S.heroes[h].armor = r[clampi(lv / 5 - 1, 0, 9)]
	for h in P:
		M.S.heroes[h].hp = M.stat(h, "hp")
func fight():
	M.new_game()
	var P: Array = Array(A[0].split(","))
	M.S.party = P
	M.S.roster = P.duplicate()
	M.S.flags = {"canhold": 1, "ch": 1 if int(A[1]) < 8 else 3}
	if A.size() > 3:
		M.opts.diff = int(A[3])
	gear(P, int(A[1]))
	M.opts.control = 2
	tcount = 0
	M.battle.begin({"foes": A[2].split(","), "bg": "beach"})
func fought(b, w):
	if mode == "fight":
		print("FIGHT %s lv%s vs %s: %s in %.1fs, dealt %d taken %d, best release %d, holds %d, hp %s" % [A[0], A[1], A[2], "WIN" if w else "LOSS", b.t / 60.0, b.stats.dealt, b.stats.taken, b.stats.rel, b.holdsused, str(b.heroes(false).map(func(h): return int(100.0 * h.hp / h.mhp)))])
		quit_in = 1
	else:
		print("battle over: ", "won" if w else "left", " at %.1fs" % (M.tick / 60.0))
func lost(b):
	deaths += 1
	if mode == "fight":
		print("FIGHT %s lv%s vs %s: LOSS after %.1fs, foes left %s" % [A[0], A[1], A[2], b.t / 60.0, str(b.foes().map(func(h): return int(100.0 * h.hp / h.mhp)))])
		quit_in = 1
	elif deaths > 12:
		print("STUCK losing")
		quit_in = 1
func note_scene():
	pass
func drive():
	tcount += 1
	var on = {}
	if M.battle in M.stack:
		btk += 1
		if btk % 7200 == 0:
			print("LONG FIGHT ", btk / 60, "s state ", M.battle.state, " ", M.battle.all_txt())
	else:
		btk = 0
	if mode == "fight":
		if M.battle.state in ["win", "lose"] and tcount % 20 == 0:
			on["ok"] = true
		if tcount > 60 * 900 and quit_in < 0:
			print("FIGHT %s vs %s: TIMEOUT foes %s" % [A[0], A[2], str(M.battle.foes().map(func(h): return int(100.0 * h.hp / h.mhp)))])
			quit_in = 1
	else:
		script(on)
	for b in M.BTN:
		M.set_btn(b, on.has(b))
func script(on):
	for k in hold.keys():
		on[k] = true
		hold[k] -= 1
		if hold[k] <= 0:
			hold.erase(k)
	if skip_say and tcount % 2 and ((M.field.story.run and not (M.battle in M.stack) and M.top() in [M.field, M.world]) or (M.top() == M.menu and M.menu.pg in ["morning", "save"] and tcount % 8 == 1)):
		on["ok"] = true
	if wait > 0:
		wait -= 1
		return
	if until != "win" and M.battle in M.stack:
		if M.battle.state in ["win", "lose"] and tcount % 20 == 0:
			on["ok"] = true
	if until != "":
		if not (M.battle in M.stack):
			maxt -= 1
		if maxt <= 0:
			print("TIMEOUT until ", until, " in ", where())
			quit_in = 1
			until = ""
			return
		if until == "ridden":
			if path.size() and path[0] != Vector2.ZERO:
				walk(on)
				return
			ride(on)
			return
		if until == "used":
			if path.size():
				walk(on)
				return
			use(on)
			return
		if check(until):
			until = ""
		else:
			if until != "win" and M.battle in M.stack and M.battle.state in ["win", "lose"] and tcount % 20 == 0:
				on["ok"] = true
			return
	if redo != null and M.top() == M.field and not M.field.story.run and M.fade < .1:
		goto(redo)
		redo = null
	if redo != null:
		if M.battle in M.stack and M.battle.state in ["win", "lose"] and tcount % 20 == 0:
			on["ok"] = true
		return
	if path.size():
		walk(on)
		return
	while ip < steps.size() and wait == 0 and until == "" and path.is_empty():
		var c: PackedStringArray = steps[ip].split(" ", false)
		ip += 1
		match c[0]:
			"rate":
				rate = int(c[1])
			"wait":
				wait = int(float(c[1]) * 60)
			"tap":
				on[c[1]] = true
				wait = 3
			"hold":
				hold[c[1]] = int(float(c[2]) * 60)
				if c.size() < 4:
					wait = hold[c[1]]
			"shot":
				shots.append([c[1], 6])
				wait = 7
				rate = 1
			"new":
				M.new_game()
			"begin":
				M.new_game()
				M.stack.clear()
				M.push(M.field)
				M.field.load_room("strand")
				M.field.story.play("start")
				wait = 20
			"room":
				M.stack.clear()
				M.push(M.field)
				M.field.story.stop()
				M.field.load_room(c[1], float(c[2]) if c.size() > 2 else null, float(c[3]) if c.size() > 3 else null)
			"map":
				M.stack.clear()
				M.push(M.world)
				M.world.enter(c[1] if c.size() > 1 else "")
			"menu":
				if c.size() > 2:
					M.menu.opn(c[1], c[2])
				else:
					M.menu.opn(c[1])
			"shut":
				while M.menu in M.stack:
					M.stack.erase(M.menu)
			"title":
				M.stack.clear()
				M.push(M.title)
			"set":
				M.setf(c[1], float(c[2]) if c.size() > 2 else 1)
			"opt":
				M.opts[c[1]] = int(c[2])
			"party":
				M.S.party = Array(c[1].split(","))
				M.S.roster = M.S.party.duplicate()
				gear(M.S.party.duplicate(), int(c[2]))
			"play":
				M.field.story.play(c[1])
			"say":
				M.field.story.cmds([["say", c[1], c[2], " ".join(c.slice(3))]])
			"fight":
				M.battle.begin({"foes": c[1].split(","), "bg": c[2] if c.size() > 2 else "beach"})
			"give":
				M.give(c[1], int(c[2]))
			"saveload":
				print("before ", where(), " inv ", M.S.inv, " flags ", M.S.flags.size())
				M.save("T")
				M.new_game()
				print("loaded ", M.load_game("T"), " ", where(), " inv ", M.S.inv, " flags ", M.S.flags.size())
			"asides":
				asides = true
			"flags":
				print("flags ", M.S.flags, " gold", M.S.gold, " bag", M.S.get("items", M.S.get("bag", {})), " asides", M.S.asides)
			"skip":
				skip_say = c[1] == "1"
			"until":
				until = " ".join(c.slice(2))
				maxt = int(c[1]) * 60
			"go":
				goto(M.field.spot(c[1]) if not "," in c[1] else Vector2(float(c[1].split(",")[0]), float(c[1].split(",")[1])))
			"door":
				var dd = null
				for q in M.field.ents:
					if q.k == "door" and q.e.a[0].begins_with(c[1]):
						dd = q
				if dd == null:
					print("no door ", c[1], " ", where())
				else:
					goto(Vector2(dd.x + dd.e.w / 2.0, dd.y + dd.e.h / 2.0))
					path.append(Vector2(dd.x + dd.e.w / 2.0, dd.y + dd.e.h * .7))
					steps.insert(ip, "until 30 free")
					steps.insert(ip, "wait .6")
					steps.insert(ip, "until 40 there " + c[1].split(":")[0])
			"ride":
				ride_o = null
				for q in M.field.ents:
					if q.k == "piston" and q.id == c[1]:
						ride_o = q
				if ride_o == null:
					print("no piston ", c[1])
				else:
					ride_l = float(c[2])
					ride_s = 0
					var rz = c[3].split(",")
					ride_g = Vector2(float(rz[0]), float(rz[1]))
					until = "ridden"
					maxt = 60 * 60
			"use":
				use_t = c[1]
				until = "used"
				maxt = 60 * 40
				tries = 0
			"mapgo":
				M.world.place(c[1])
				M.world.z -= .6
				wait = 60
				steps.insert(ip, "wait 1.5")
				steps.insert(ip, "tap ok")
			"print":
				print("%.1fs " % (M.tick / 60.0), " ".join(c.slice(1)), " | ", where())
			"quit":
				quit_in = 2
				return
			_:
				print("bot? ", c)
	if ip >= steps.size() and quit_in < 0 and shots.is_empty():
		quit_in = 3
func where() -> String:
	return "%s (%.1f,%.1f) st=%s run=%s party=%s lv%d gold%d" % [M.S.room if not M.S.get("onmap", false) else "map", M.field.hero.x if M.field.hero else 0.0, M.field.hero.y if M.field.hero else 0.0, str(M.stack.size()), str(M.field.story.run), str(M.S.party), M.S.heroes.caz.lv, M.S.gold]
func check(c: String) -> bool:
	match c:
		"free":
			return M.top() in [M.field, M.world] and not M.field.story.run and M.fade < .1
		"battle":
			return M.battle in M.stack
		"held":
			return M.battle.held_foe() != null and M.battle.held_foe().kept.size() > 3
		"nobattle":
			return not (M.battle in M.stack)
		"onmap":
			return M.top() == M.world and M.fade < .1
		"win":
			return M.battle.state == "win" and M.battle.st > 60
	if c.begins_with("there "):
		return M.S.room == c.substr(6) or (c == "there map" and M.top() == M.world)
	return M.cond(c)
var use_t = ""
var tries = 0
var ride_o = null
var ride_l = 0.0
var ride_s = 0
var ride_g = Vector2.ZERO
func ride(on):
	var F = M.field
	var h = F.hero
	var o = ride_o
	if M.top() != F or F.story.run or wait > 0:
		return
	if ride_s == 0:  # stand by it, on whatever floor we are on
		var best = null
		var bd = 99.0
		for d in [Vector2(-1.5, 0), Vector2(1.5, 0), Vector2(0, 1.6), Vector2(0, -1.6)]:
			var q: Vector2 = Vector2(o.x, o.y) + d
			if F.blocked(q.x, q.y, h.h) or abs(F.height(q.x, q.y) - h.h) > .3:
				continue
			var l: float = (q - Vector2(h.x, h.y)).length()
			if l < bd:
				bd = l
				best = q
		if best == null:
			print("no way on to piston ", where())
			until = ""
			return
		goto(best)
		path.append(best)
		ride_s = 1
		return
	if ride_s > 1 and abs(o.x - h.x) > 2.5:
		ride_s = 0
		return
	if ride_s == 1:
		if Vector2(o.x - h.x, o.y - h.y).length() > 2.3:
			ride_s = 0
			return
		h.dir = F.dir_of(Vector2(o.x - h.x, o.y - h.y))
		if o.stop == 0 and F.near == o and abs(o.h - h.h) < .3:
			on["ok"] = true
			wait = 4
			ride_s = 2
			return
		if o.stop > 0 and abs(o.h - h.h) > .4 and F.near == o:
			on["ok"] = true
			wait = 10
		return
	if ride_s == 2:
		path = [Vector2(o.x, o.y)]
		ride_s = 3
		idle = 0
		return
	if ride_s == 3:
		if F.near == o:
			if o.stop > 0:
				on["ok"] = true
				wait = 4
		ride_s = 4
		return
	if ride_s == 4 and o.stop == 0 and abs(o.h - ride_l) < .25:
		on["ok"] = true
		wait = 4
		ride_s = 5
		return
	if ride_s == 5:
		path = [ride_g]
		idle = 0
		ride_s = 6
		return
	if ride_s == 6:
		until = ""
		ride_o = null
func use(on):  # walk up to somebody or something and press the button
	var F = M.field
	if not (M.top() == F) or F.story.run or M.fade > .1:
		return
	var o = null
	for q in F.ents:
		if q.k != "trig" and (q.e.a.size() and q.e.a[0] == use_t or q.k == use_t):
			o = q
			break
	if o == null:
		print("nobody to use: ", use_t, " ", where())
		until = ""
		return
	var x: float = o.a.x if o.has("a") else o.x
	var y: float = o.a.y if o.has("a") else o.y
	F.hero.dir = F.dir_of(Vector2(x - F.hero.x, y - F.hero.y))
	if F.near == o:
		on["ok"] = true
		wait = 12
		until = ""
		return
	tries += 1
	if tries % 30 == 1:
		goto(Vector2(x, y))
	elif abs(x - F.hero.x) > .3 and (tries / 8) % 2:
		on["right" if x > F.hero.x else "left"] = true
	elif abs(y - F.hero.y) > .3:
		on["down" if y > F.hero.y else "up"] = true
	if tries > 200:
		print("cannot reach ", use_t, " ", where())
		until = ""
var btk = 0
var redo = null
var asides = false
func goto(g: Vector2):  # walk through the room by the shortest way
	var F = M.field
	var s = Vector2i(int(F.hero.x), int(F.hero.y))
	var e = Vector2i(int(g.x), int(g.y))
	var Q = [s]
	var from = {s: s}
	path = []
	var best = s
	var bd = 1e9
	while Q.size():
		var c: Vector2i = Q.pop_front()
		var dd = Vector2(c - e).length()
		if dd < bd:
			bd = dd
			best = c
		if c == e:
			break
		for n in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1)]:
			var q: Vector2i = c + n
			if from.has(q):
				continue
			if F.blocked(q.x + .5, q.y + .5, F.height(c.x + .5, c.y + .5)) or F.actors.any(func(b): return b.fix and b.vis and abs(b.x - q.x - .5) < .9 and abs(b.y - q.y - .5) < .75):
				continue
			from[q] = c
			Q.append(q)
	var p = best
	while p != s:
		path.push_front(Vector2(p.x + .5, p.y + .5))
		p = from[p]
	idle = 0
func walk(on):
	var F = M.field
	if M.top() != F or F.story.run:
		redo = path[-1] if M.battle in M.stack and until == "" else null
		path = []
		return
	var g: Vector2 = path[0]
	var d = g - Vector2(F.hero.x, F.hero.y)
	idle += 1
	if idle > 240:
		print("stuck walking at ", where(), " to ", g)
		path = []
		return
	if d.length() < .16:
		path.pop_front()
		idle = 0
		return
	if abs(d.x) > .07:
		on["right" if d.x > 0 else "left"] = true
	if abs(d.y) > .07:
		on["down" if d.y > 0 else "up"] = true
func after():
	if mode == "script":  # draw only near a screenshot; needs --fixed-fps, drop if GPU particles are ever used
		RenderingServer.render_loop_enabled = shots.size() > 0
	for i in range(shots.size() - 1, -1, -1):
		shots[i][1] -= 1
		if shots[i][1] <= 0:
			DirAccess.make_dir_recursive_absolute(out)
			M.get_viewport().get_texture().get_image().save_png(out + "/" + shots[i][0] + ".png")
			shots.remove_at(i)
	if quit_in > 0:
		quit_in -= 1
		if quit_in == 0:
			M.get_tree().quit()
