extends RefCounted
# Plays story scenes written in data/story*.txt.
var M
var F
var L = {}  # label -> commands
var run = false
var q: Array = []
var ip = 0
var ret: Array = []
var wait = 0
var mode = ""
var say = null
var pages: Array = []
var pg = 0
var shown = 0
var opts: Array = []
var sel = 0
var card = ""
var card2 = ""
var card_t = 0
var black_txt = false
var narr = false
var over = false
var aside = null
var labels: Array = []
var skipping = false
var log: Array = []
var prev_face = ""

func load_all():
	for f in ["story0.txt", "story1.txt", "story2.txt", "story3.txt", "story4.txt", "story5.txt", "town.txt", "asides.txt", "errands.txt"]:
		if not FileAccess.file_exists("res://data/" + f):
			continue
		var cur = null
		for ln in M.txt(f).split("\n"):
			ln = ln.strip_edges()
			if ln == "" or ln.begins_with("//"):
				continue
			if ln.begins_with("== "):
				cur = []
				var n: String = ln.substr(3).strip_edges()
				if " if " in n:
					var z = n.split(" if ")
					n = z[0].strip_edges()
					cur.append(["cond", z[1]])
				if L.has(n):
					push_error("label twice: " + n)
				L[n] = cur
				labels.append(n)
				continue
			if cur == null:
				continue
			if ln.begins_with("@"):
				cur.append(Array(ln.substr(1).split(" ", false)))
			elif ln.begins_with(">"):
				cur.append(["note", ln.substr(1).strip_edges()])
			else:
				var c = ln.find(":")
				if c < 1:
					push_error("bad line " + ln)
					continue
				var h = ln.substr(0, c)
				var ex = "base"
				if "/" in h:
					ex = h.split("/")[1]
					h = h.split("/")[0]
				cur.append(["say", h, ex, ln.substr(c + 1).strip_edges()])

func stage(l: String) -> String:  # the latest version of a townsperson's words for this point in the story
	var c: int = int(M.S.flags.get("st", M.ch() * 10))
	for i in range(c, 0, -1):
		if L.has(l + ":" + str(i)):
			return l + ":" + str(i)
	return l if L.has(l) else "nothing"
func play(l: String):
	if not L.has(l):
		push_error("no scene " + l)
		return
	cmds(L[l])
func cmds(a: Array):
	if run:
		ret.append([q, ip])
		q = a
		ip = 0
	else:
		q = a
		ip = 0
		ret = []
		run = true
		aside = null
		F.near = null
		mode = ""
		wait = 0
	if M.bot:
		M.bot.note_scene()
func stop():
	run = false
	q = []
	ret = []
	mode = ""
	aside = null
	card_t = 0
	narr = false

func who(n: String) -> Array:  # shown name, portrait, graver?
	if "=" in n:
		var z = n.split("=")
		return [z[0], z[1], false]
	var c = M.D.CAST.get(n)
	if c == null:
		return [n.capitalize(), "", false]
	var lk: String = c[1]
	if n == "GALLIARD" and M.flag("galface") :
		lk = "gil"
	return [c[0], lk, c.size() > 2]

func tick():
	if card_t > 0:
		card_t -= 1
	var fast: bool = M.held.l2 and M.held.r1  # hold two shoulders to hurry a scene you have seen
	var guard = 0
	while run and guard < 400:
		guard += 1
		if wait > 0:
			wait -= 6 if fast else 1
			if wait > 0:
				return
		if mode == "say":
			var full: int = pages[pg].reduce(func(a, b): return a + b.length(), 0)
			if shown < full:
				shown += [1, 2, 999][int(M.opts.text)]
				if M.tick % 4 == 0 and say[1] != "":
					M.sfx("blip", 1.0 + (hash(say[0]) % 60 - 25) / 100.0, .35)
				if M.hit.ok or M.hit.no or fast:
					shown = 9999
					M.eat()
				return
			if M.hit.ok or M.hit.no or fast:
				M.eat()
				pg += 1
				shown = 0
				if pg >= pages.size():
					mode = ""
				else:
					return
			else:
				return
		elif mode == "choice":
			if M.rep("down"):
				sel = (sel + 1) % opts.size()
				M.sfx("cur")
			if M.rep("up"):
				sel = (sel - 1 + opts.size()) % opts.size()
				M.sfx("cur")
			if M.hit.ok:
				M.eat()
				M.sfx("ok")
				mode = ""
				var l: String = opts[sel][1]
				if l != "-":
					jump(l)
			else:
				return
		elif mode == "walk":
			for a in F.actors:
				if a.path != null and a.get_meta("w", true):
					return
			mode = ""
		elif mode == "fade":
			if M.fade != M.fade_to:
				return
			else:
				mode = ""
		elif mode == "cam":
			if F.cam_to != null and F.cam_t < 1.0:
				return
			else:
				mode = ""
		elif mode == "ext":
			if M.top() != F and M.top() != M.world:
				return
			else:
				mode = ""
		elif mode == "prompt":
			if M.hit[opts[0]]:
				M.eat()
				mode = ""
			else:
				return
		elif mode == "blank":
			if card_t > 0:
				return
			else:
				mode = ""
		elif mode == "card":
			if card_t > 0:
				return
			else:
				mode = ""
		if ip >= q.size():
			if ret.size():
				var r = ret.pop_back()
				q = r[0]
				ip = r[1]
				continue
			run = false
			narr = false
			end_scene()
			return
		var c = q[ip]
		ip += 1
		step(c)

func end_scene():
	F.resync()
	F.cam_to = null
	M.eat()
	if M.fade_to > 0:
		M.fade_in()
	if F.room.has("music"):
		M.music(F.room.music)
func jump(l):
	if not L.has(l):
		push_error("no label " + l)
		return
	else:
		q = L[l]
		ip = 0
func pos(s: String) -> Vector2:
	if s.begins_with(":"):
		return F.spot(s.substr(1))
	if "," in s:
		var z = s.split(",")
		return Vector2(float(z[0]), float(z[1]))
	return F.spot(s)
func rest(c, i) -> String:
	return " ".join(PackedStringArray(c.slice(i)))

func step(c):
	match c[0]:
		"say":
			begin_say(who(c[1]), c[2], c[3])
			if c[1] != "CAZ" or true:
				turn_talk(c[1])
		"note":
			begin_say(["", "", false], "", c[1])
		"cond":
			pass
		"room":
			var p = null
			var n: String = c[1]
			if F.R.has(n):
				F.room = F.R[n]
			if c.size() > 2:
				p = pos(c[2])
			var keep_run = run
			F.load_room(n, p.x if p != null else null, p.y if p != null else null, int(c[3]) if c.size() > 3 else 0)
			run = keep_run
			if F.room.has("music"):
				M.music(F.room.music)
		"fadeout", "black":
			M.fade_out(1.0 if c[0] == "black" else .045)
			mode = "fade"
		"white":
			M.fade_out(float(c[1]) if c.size() > 1 else .03, Color(1, .96, .86))
			mode = "fade"
		"fadein":
			M.fade_in(float(c[1]) if c.size() > 1 else .045)
			mode = "fade"
		"put":
			var p = pos(c[2])
			var a = F.actor(c[1])
			if a:
				a.x = p.x
				a.y = p.y
				a.path = null
				a.vis = true
				a.h = F.height(p.x, p.y)
			else:
				a = F.add_actor(c[1], c[4] if c.size() > 4 else M.D.LOOK.get(c[1], c[1]), p.x, p.y)
			if c.size() > 3:
				a.dir = int(c[3])
		"held":
			var a = F.actor(c[1])
			if a:
				a.held = c.size() < 3
		"rm":
			F.drop_actor(c[1])
		"hide":
			F.actor(c[1]).vis = false
		"show":
			F.actor(c[1]).vis = true
		"walk", "run":
			var a = F.actor(c[1])
			if a == null:
				push_error("walk who? " + c[1])
				return
			a.pose = ""
			a.path = pos(c[2])
			a.sp = .1 if c[0] == "run" else .05
			var bg: bool = c.size() > 3 and c[3] == "&"
			a.set_meta("w", not bg)
			if not bg:
				mode = "walk"
		"dir", "face":
			var a = F.actor(c[1])
			if a:
				a.dir = int(c[2]) if c[2].is_valid_int() else F.dir_of(pos(c[2]) - Vector2(a.x, a.y))
		"pose":
			var a = F.actor(c[1])
			if a:
				a.pose = "" if c[2] == "-" else c[2]
		"emo":
			var a = F.actor(c[1])
			if a:
				a.emo = rest(c, 2)
				a.emot = 60
				M.sfx("emo")
		"hop":
			var a = F.actor(c[1])
			if a:
				a.hop = 16
		"cam":
			if c[1] == "-":
				F.cam_to = null
			else:
				var p = pos(c[1])
				F.cam_from = F.cam
				F.cam_t = 0
				var n = float(c[2]) if c.size() > 2 else 1.0
				F.cam_to = [F.scr(p.x, p.y, float(c[3]) if c.size() > 3 else 0.0) - Vector2(160, 95), 1.0 / max(1.0, n * 60)]
				if not (c.size() > 4):
					mode = "cam"
		"wait":
			wait = int(float(c[1]) * 60)
		"set":
			M.setf(c[1], float(c[2]) if c.size() > 2 and c[2].is_valid_float() else 1)
			F.refresh()
		"add":
			M.setf(c[1], M.flag(c[1]) + float(c[2]))
		"if":  # @if cond... -> label   (skips on when false)
			var i: int = c.find("->")
			if M.cond(rest(c.slice(0, i), 1)):
				if c[i + 1] == "end":
					ip = q.size()
				else:
					jump(c[i + 1])
		"goto":
			jump(c[1])
		"call":
			if L.has(c[1]):
				ret.append([q, ip])
				q = L[c[1]]
				ip = 0
		"end":
			ip = q.size()
		"choice":
			opts = []
			for z in rest(c, 1).split("|"):
				var y = z.split("->")
				opts.append([y[0].strip_edges(), y[1].strip_edges() if y.size() > 1 else "-"])
		"battle":
			var d = {"foes": c[1].split(","), "bg": F.room.get("bt", "beach"), "music": "", "story": true}
			for z in c.slice(2):
				var y = z.split("=")
				d[y[0]] = y[1] if y.size() > 1 else true
			M.battle.begin(d)
			mode = "ext"
		"join":
			var h: String = c[1]
			if not h in M.S.roster:
				M.S.roster.append(h)
				level_in(h)
			if M.S.party.size() < 4 and not h in M.S.party:
				M.S.party.append(h)
		"party":
			M.S.party = Array(c[1].split(","))
		"leave":
			M.S.roster.erase(c[1])
			M.S.party.erase(c[1])
		"give":
			M.give(c[1], int(c[2]) if c.size() > 2 else 1)
			M.toast("You have: " + M.iname(c[1]))
			M.sfx("chest")
		"gold":
			M.S.gold += int(c[1])
		"stores":
			M.S.stores += int(c[1])
		"bond":
			M.add_bond(c[1], int(c[2]))
		"music":
			M.music(c[1])
		"mel":
			M.mel_to = float(c[1])
		"sfx":
			M.sfx(c[1], float(c[2]) if c.size() > 2 else 1.0)
		"rest":  # x,y radius | grow i r
			if c[1] == "-":
				F.rests.clear()
			elif c[1] == "grow":
				F.rests[int(c[2])][3] = float(c[3])
			else:
				var p = pos(c[1])
				F.rests.append([p.x, p.y, 0.0, float(c[2])])
		"shake":
			M.shake = float(c[1])
		"flash":
			M.fade = 1.0
			M.fade_to = 0
			M.fade_sp = .05
			M.fade_col = Color(1, .95, .8)
		"burst":
			var p = pos(c[1])
			F.burst(p.x, p.y, 1.0, 26)
		"tint":
			F.tintc = Color(float(c[1]), float(c[2]), float(c[3]))
		"card":
			var z = rest(c, 1).split("|")
			card = z[0]
			card2 = z[1] if z.size() > 1 else ""
			card_t = 230
			mode = "card"
			M.sfx("card")
		"shop":
			M.menu.open_shop(c[1])
			mode = "ext"
		"inn":
			M.S.day += 1
			M.heal_all()
			M.S.dish = ""
		"heal":
			M.heal_all()
		"save":
			M.menu.open_save()
			mode = "ext"
		"morning":
			M.menu.open_morning(rest(c, 1))
			mode = "ext"
		"camp":
			M.menu.open_camp()
			mode = "ext"
		"list":
			M.menu.open_errands(c[1])
			mode = "ext"
		"partymenu":
			M.menu.open_party()
			mode = "ext"
		"map":
			run = false
			ret = []
			q = []
			M.push(M.world)
			M.world.enter(c[1] if c.size() > 1 and c[1] != "" else "")
			M.fade_in()
		"placemap":
			M.world.place(c[1])
		"song":
			if not c[1] in M.S.songs:
				M.S.songs.append(c[1])
				M.toast("Songbook: a new version")
				M.sfx("good")
		"goal":
			M.S.hint = rest(c, 1)
		"next":
			M.S.next = c[1]
		"toast":
			M.toast(rest(c, 1))
			M.sfx("good")
		"learn":
			for h in M.S.party:
				M.learn_check(h)
		"st":
			M.setf("st", int(c[1]))
		"credits":
			M.menu.open_credits()
			mode = "ext"
		"lvl":
			for h in M.S.roster:
				if M.S.heroes[h].lv < int(c[1]):
					M.S.heroes[h].lv = int(c[1])
					M.S.heroes[h].xp = 0
					M.learn_check(h)
					M.S.heroes[h].hp = M.stat(h, "hp")
		"prompt":
			mode = "prompt"
			opts = [c[1], rest(c, 2)]
		"blank":
			mode = "blank"
			card_t = int(float(c[1]) * 60)
		"finish":
			M.save("Z")
			FileAccess.open("user://finished", FileAccess.WRITE).store_string("1")
		"title":
			stop()
			M.stack.clear()
			M.push(M.title)
			M.fade_in()
		"autosave":
			M.save("A")
		"sceneart":
			F.set_meta("art", c[1] if c[1] != "-" else "")
		_:
			push_error("story: what is @" + str(c))
	if c[0] == "choice":
		sel = 0
		mode = "choice"

func level_in(h):  # friends arrive ready for the road
	var H = M.S.heroes[h]
	H.lv = max(H.lv, M.S.heroes.caz.lv)
	H.xp = 0
	M.learn_check(h)
	H.hp = M.stat(h, "hp")

func turn_talk(n):
	pass
func begin_say(w, ex, t):
	say = [w[0], w[1], w[2], ex]
	pages = []
	pg = 0
	shown = 0
	mode = "say"
	var ln: Array = M.ui.wrap(t, 985 if w[1] == "" else 830, 32)
	for i in range(0, ln.size(), 3):
		pages.append(ln.slice(i, i + 3))
	log.append([w[0], t])
	if log.size() > 60:
		log.pop_front()

# ---------- Asides: a Graver starts one when you stand still; walk on and it stops
func try_aside():
	if aside != null or (M.bot and not M.bot.asides):
		return
	for l in labels:
		if not l.begins_with("aside_") or M.S.asides.get(l, 0) < 0:
			continue
		var c = L[l]
		if c[0][0] == "cond" and not M.cond(c[0][1]):
			continue
		if c[0][0] == "cond" and "room=" in c[0][1]:
			continue
		aside = {"l": l, "c": c, "i": int(M.S.asides.get(l, 1)), "t": 0, "hum": 90}
		M.sfx("hum")
		return
func aside_tick():
	if aside == null:
		return
	if (M.world.still if M.top() == M.world else F.stand) < 60 or run or not (M.top() in [F, M.world]):
		F.hero.pose = ""
		M.S.asides[aside.l] = aside.i
		aside = null
		return
	if aside.hum > 0:
		aside.hum -= 1
		return
	if aside.i >= aside.c.size():
		M.S.asides[aside.l] = -1
		M.add_bond("caz", 4)
		aside = null
		return
	var c = aside.c[aside.i]
	aside.t += 1
	if c[0] == "pose":
		F.hero.pose = "" if c[2] == "-" else c[2]
		aside.i += 1
		aside.t = 0
		return
	if c[0] == "wait" and aside.t < float(c[1]) * 60:
		return
	if c[0] != "say":
		aside.i += 1
		aside.t = 0
		return
	if aside.t == 1:
		M.sfx("blip", 1.0 + (hash(c[1]) % 60 - 25) / 100.0, .4)
	if aside.t > 70 + c[3].length() * 3.2:
		aside.i += 1
		aside.t = 0

func draw_ui(u):
	if M.battle in M.stack:
		return
	var art: String = F.get_meta("art", "")
	if art != "" and run:
		u.draw_texture_rect(M.tex("bg/" + art), Rect2(0, 0, 1280, 720), false)
	if M.top() == F:
		draw_aside(u, F.on(F.scr(F.hero.x, F.hero.y, F.hero.h)))
func draw_aside(u, p: Vector2):  # the little slips over their heads; p is the hero's feet on the screen
	if aside != null:
		if aside.hum > 0:
			for i in 3:
				u.draw_arc(p - Vector2(0, 165), 30 + i * 18 + (aside.t + 90 - aside.hum) % 15, -2.2, -.9, 20, Color(1, .85, .5, .95 - i * .25), 4, true)
		elif aside.i < aside.c.size() and aside.c[aside.i][0] == "say":
			var c = aside.c[aside.i]
			var w = who(c[1])
			var ln: Array = u.wrap(c[3], 500, 27)
			var ww = 90.0
			for s in ln:
				ww = max(ww, u.wd(s, 27))
			var hh = ln.size() * 34 + 30
			var left: bool = w[2]
			var x: float = clampf(p.x - ww - 20 if left else p.x - 50, 24, 1250 - ww - 50)
			var y: float = max(60.0, p.y - 236 - hh)
			u.card(x, y, ww + 50, hh, "amber" if w[2] else "card")
			u.tail(clampf(p.x + (-34 if left else 26), x + 30, x + ww), y + hh - 1, w[2], not left)
			u.rib(x + 26, y - 26, w[0], M.D.COL.get(c[1], Color(.45, .36, .34)), 21)
			for i in ln.size():
				u.put(x + 25, y + 42 + i * 34, ln[i], 27)

func draw_over(u):
	pass
func draw_say(u):
	if mode == "prompt":
		u.card(930, 622, 300, 66, "amber")
		u.put(u.cap(956, 640, opts[0]) + 16, 667, opts[1], 34, u.INK, "caps")
	if mode == "blank":
		u.draw_texture(M.tex("ui/talka"), Vector2(112, 532))
	if card_t > 0 and mode != "blank":
		var a: float = clampf(min((230 - card_t) / 30.0, card_t / 30.0), 0, 1)
		u.draw_rect(Rect2(0, 0, 1280, 720), Color(.07, .045, .08, a))
		for i in 5:
			u.draw_line(Vector2(0, 322 + i * 14), Vector2(1280, 322 + i * 14), Color(1, .85, .6, a * .10), 1.5)
		u.put(640, 345, card, 66, Color(u.AMBP, a), "caps", 1)
		u.put(640, 425, card2, 32, Color(u.PALE, a), "ital", 1)
		var w = 230.0 * a
		u.draw_rect(Rect2(640 - w, 372, w * 2, 2), Color(1, .8, .47, a))
	if say != null and pages.size() and (mode == "say" and pg < pages.size() or mode == "choice"):  # a question stays up while you choose
		var ln: Array = pages[mini(pg, pages.size() - 1)]
		var n: int = shown if mode == "say" else 9999
		var plain: bool = say[0] == "" and say[1] == ""
		var hasp: bool = say[1] != ""
		var tx = 326 if hasp else 190
		u.draw_texture(M.tex("ui/talka" if say[2] else "ui/talk"), Vector2(112, 532))
		var k: int = ln.size()
		if k == 1:
			for i in 5:
				u.draw_line(Vector2(tx + 50, 646 + i * 7), Vector2(1200, 646 + i * 7), Color(.65, .46, .25, .3), 1.3)
		if hasp:
			u.bust(-6, 356, 370, say[1], say[3])
		if not plain:
			u.rib(tx - 20 if hasp else tx - 18, 533, say[0], M.D.COL.get(say[0].to_upper(), Color(.45, .36, .34)), 27, 104)
		for i in k:
			u.put(tx, [624, 612, 604][k - 1] + i * [0, 42, 36][k - 1], ln[i].substr(0, n), 32, u.SOFT.darkened(.25) if plain else u.INK, "ital" if plain else "text")
			n = max(0, n - ln[i].length())
		if mode == "say" and (n > 0 or shown > 200 or shown >= ln.reduce(func(a, b): return a + b.length(), 0)):
			u.note(1168, 634 - abs(sin(M.tick * .09)) * 7, 2)
	if mode == "choice":
		var w = 0.0
		for o in opts:
			w = max(w, u.wd(o[0], 30))
		var hh = opts.size() * 46 + 34
		var x = 1226 - w - 110
		u.card(x, 506 - hh, w + 110, hh, "big" if hh > 130 else "card")
		for i in opts.size():
			var y = 506 - hh + 50 + i * 46
			if i == sel:
				u.lid(x + 22, y - 28)
			u.put(x + 78, y, opts[i][0], 30, u.INK if i == sel else u.DIM)
