extends RefCounted
# The songbook menu, shops, wells, camps, mornings and the duty list.
var M
var D
var pg = "main"
var sel = 0
var sub = 0
var who = 0
var col = 0
var only = false
var arg = ""
var t = 0
var msg = ""
var msg_t = 0
var L: Array = []
var stk: Array = []
var from = 0
const TOP := ["Party", "Items", "Flourishes", "Equipment", "Orders", "Songbook", "Camp", "Options"]
func shown():
	D = M.D
	t = 0
	msg_t = 0
	if not only:
		pg = "main"
		sel = 0
		stk = []
func hid():
	only = false
func opn(p: String, a := ""):
	D = M.D
	only = true
	pg = p
	arg = a
	sel = 0
	sub = 0
	who = 0
	col = 0
	from = 0
	stk = []
	M.push(self)
func open_shop(id):
	opn("shop", id)
func open_save():
	opn("save", "well")
func open_morning(s):
	opn("morning", s)
func open_camp():
	opn("camp")
func open_errands(town):
	opn("list", town)
func open_party():
	opn("pick")
func open_credits():
	opn("credits")
func go(p: String):
	stk.append([pg, sel, sub])
	pg = p
	sel = 0
	sub = 0
	col = 0
	from = 0
	M.sfx("ok")
func back():
	M.sfx("no", 1.0, .5)
	if stk.size():
		var z = stk.pop_back()
		pg = z[0]
		sel = z[1]
		sub = z[2]
		from = 0
	else:
		M.pop()
func tell(s):
	msg = s
	msg_t = 170
func ros() -> Array:
	return M.S.roster
func hero() -> String:
	return ros()[who % ros().size()]
func mv(n: int):
	if n < 1:
		return
	if M.rep("down"):
		sel = (sel + 1) % n
		M.sfx("cur")
	if M.rep("up"):
		sel = (sel - 1 + n) % n
		M.sfx("cur")
	sel = clampi(sel, 0, n - 1)
func side():
	if M.rep("right") or M.hit.r1:
		who = (who + 1) % ros().size()
		M.sfx("cur")
	if M.rep("left") or M.hit.l1:
		who = (who - 1 + ros().size()) % ros().size()
		M.sfx("cur")
func can_camp() -> bool:
	return M.world in M.stack or M.field.room.has("camp")

func tick():
	t += 1
	if msg_t > 0:
		msg_t -= 1
	call("t_" + pg)
func t_main():
	mv(TOP.size())
	if M.hit.no or M.hit.men:
		M.eat()
		M.pop()
		return
	if M.hit.ok:
		M.eat()
		if sel == 6 and not can_camp():
			M.sfx("no")
			tell("Camp on the open road, or at a well.")
			return
		go(["pick", "items", "fl", "equip", "orders", "book", "camp", "opt"][sel])
func t_pick():  # who fights: choose one, then swap
	mv(ros().size())
	if M.hit.no:
		M.eat()
		col = 0
		back()
		return
	if M.hit.ok:
		M.eat()
		if col == 0:
			col = sel + 1
			M.sfx("ok")
		else:
			var a: int = col - 1
			var r: Array = ros()
			var x = r[a]
			r[a] = r[sel]
			r[sel] = x
			col = 0
			M.sfx("ok")
			M.S.party = r.slice(0, mini(4, r.size()))
			if not "caz" in M.S.party and not M.field.room.has("lead"):
				r.erase("caz")
				r.insert(0, "caz")
				M.S.party = r.slice(0, mini(4, r.size()))
				tell("Caz: “I’m not being left out of my own story.”")
func inv(T) -> Array:
	return M.S.inv.keys().filter(func(i): return T.has(i))
func t_items():
	L = inv(D.ITEM) + inv(D.KEYS)
	if col == 0:
		mv(L.size())
		if M.hit.no:
			M.eat()
			back()
			return
		if M.hit.ok and L.size():
			M.eat()
			var q = D.ITEM.get(L[sel])
			if q == null or not q.fx in ["hp", "hpall", "raise"]:
				M.sfx("no")
				tell("That is for another time." if q != null else D.KEYS[L[sel]].d)
				return
			if q.fx == "hpall":
				use(L[sel], "")
			else:
				col = 1
				sub = 0
				M.sfx("ok")
	else:
		if M.rep("down"):
			sub = (sub + 1) % ros().size()
			M.sfx("cur")
		if M.rep("up"):
			sub = (sub - 1 + ros().size()) % ros().size()
			M.sfx("cur")
		if M.hit.no:
			M.eat()
			col = 0
			return
		if M.hit.ok:
			M.eat()
			use(L[sel], ros()[sub])
func use(it, h):
	var q = D.ITEM[it]
	var any = false
	for r in ros():
		if h == "" or r == h:
			var m: int = M.stat(r, "hp")
			if M.S.heroes[r].hp < m:
				any = true
				M.S.heroes[r].hp = mini(m, int(M.S.heroes[r].hp) + int(m * q.n))
	if not any:
		M.sfx("no")
		tell("Nobody needs it.")
		return
	M.sfx("heal")
	M.give(it, -1)
	if not M.S.inv.has(it):
		col = 0
func t_fl():  # slots on the left, moves on the right
	side()
	var K: Array = M.known(hero())
	var SL = ["n", "s", "u", "d", "l", "r"]
	if col == 0:
		mv(6)
		if M.hit.no:
			M.eat()
			back()
			return
		if M.hit.ok:
			M.eat()
			col = 1
			sub = 0
			M.sfx("ok")
		if M.hit.sel or M.hit.r2:
			col = 2
			sub = 0
			M.eat()
	else:
		if K.is_empty():
			col = 0
			return
		if M.rep("down"):
			sub = (sub + 1) % K.size()
			M.sfx("cur")
		if M.rep("up"):
			sub = (sub - 1 + K.size()) % K.size()
			M.sfx("cur")
		if M.hit.no:
			M.eat()
			col = 0
			return
		if M.hit.atk or (col == 2 and M.hit.ok):
			var o = M.S.heroes[hero()].off
			if o.has(K[sub]):
				o.erase(K[sub])
			else:
				o[K[sub]] = 1
				M.sfx("ok")
				M.eat()
		elif M.hit.ok:
			M.eat()
			M.sfx("ok")
			var S = M.S.heroes[hero()].slots
			for s in S.keys():
				if S[s] == K[sub]:
					S.erase(s)
			S[SL[sel]] = K[sub]
			col = 0
func eqlist() -> Array:
	match sel:
		0:
			return [""] + inv(D.EDGE)
		1:
			return inv(D.ARMOR).filter(func(a): return not D.ARMOR[a].has("who") or D.ARMOR[a].who == hero())
	return [""] + inv(D.KEEP)
func t_equip():
	if col == 0:
		side()
		mv(4)
		if M.hit.no:
			M.eat()
			back()
			return
		if M.hit.ok:
			M.eat()
			L = eqlist()
			if L.is_empty():
				M.sfx("no")
				tell("Nothing else to wear.")
				return
			col = 1
			sub = 0
			M.sfx("ok")
	else:
		if M.rep("down"):
			sub = (sub + 1) % L.size()
			M.sfx("cur")
		if M.rep("up"):
			sub = (sub - 1 + L.size()) % L.size()
			M.sfx("cur")
		if M.hit.no:
			M.eat()
			col = 0
			return
		if M.hit.ok:
			M.eat()
			M.sfx("ok")
			equip(hero(), sel, L[sub])
			col = 0
func equip(h, slot: int, it: String):
	var H = M.S.heroes[h]
	var old: String = [H.edge, H.armor, H.keep[0], H.keep[1]][slot]
	if old != "":
		M.give(old)
	if it != "":
		M.give(it, -1)
	match slot:
		0:
			H.edge = it
		1:
			H.armor = it
		_:
			H.keep[slot - 2] = it
	H.hp = mini(int(H.hp), M.stat(h, "hp"))
func t_orders():
	mv(ros().size())
	var K: Array = D.ORDERS.keys()
	var H = M.S.heroes[ros()[sel]]
	if M.hit.no:
		M.eat()
		back()
		return
	if M.hit.ok or M.rep("right"):
		M.eat()
		H.order = K[(K.find(H.order) + 1) % K.size()]
		M.sfx("ok")
	if M.rep("left"):
		H.order = K[(K.find(H.order) + K.size() - 1) % K.size()]
		M.sfx("ok")
func t_book():
	if M.rep("right"):
		col = (col + 1) % 4
		sel = 0
		M.sfx("card", 1, .5)
	if M.rep("left"):
		col = (col + 3) % 4
		sel = 0
		M.sfx("card", 1, .5)
	mv(maxi(1, [1, M.S.songs.size(), M.S.letters.size(), M.field.story.log.size()][col]))
	if M.hit.no:
		M.eat()
		back()
func t_opt():
	mv(8)
	var o = M.opts
	var d = int(M.rep("right")) - int(M.rep("left"))
	if M.hit.ok:
		d = 1
	if M.hit.no:
		M.eat()
		M.save_opts()
		back()
		return
	if d == 0:
		return
	M.eat()
	M.sfx("cur")
	match sel:
		0:
			o.music = snappedf(clampf(o.music + d * .1, 0, 1), .1)
		1:
			o.sfx = snappedf(clampf(o.sfx + d * .1, 0, 1), .1)
		2:
			o.text = (int(o.text) + d + 3) % 3
		3:
			o.diff = (int(o.diff) + d + 3) % 3
		4:
			o.control = (int(o.control) + d + 3) % 3
		5:
			o.lid = (int(o.lid) + d + 3) % 3
		6:
			o.full = not o.full
			M.apply_opts()
		7:
			if M.hit != null and not only:
				M.save_opts()
				M.stack.clear()
				M.field.story.stop()
				M.push(M.title)

# ---------- a well, a camp, a morning
func t_save():
	if arg == "title" or arg == "well":
		mv(15)
		if sel < from:
			from = sel
		if sel > from + 7:
			from = sel - 7
		if M.hit.no:
			M.eat()
			M.pop()
			return
		if M.hit.ok:
			M.eat()
			if arg == "title":
				if M.peek(sel) == null:
					M.sfx("no")
				else:
					M.sfx("good")
					M.load_game(sel)
					only = false
			else:
				M.save(sel)
				M.heal_all()
				M.sfx("save")
				M.toast("The well remembers.")
				M.pop()
func dishes() -> Array:
	return D.DISH.keys().filter(func(d): return D.DISH[d].ch <= M.ch())
func t_camp():
	mv(4)
	if M.hit.no:
		M.eat()
		back()
		return
	if M.hit.ok:
		M.eat()
		match sel:
			0:
				go("cook")
			1:
				if M.S.stores < 1:
					M.sfx("no")
					tell("The bag is empty. Buy or find something for the pot.")
				else:
					M.S.stores -= 1
					M.heal_all()
					M.S.day += 1
					M.sfx("heal")
					pg = "morning"
					arg = ""
					sel = 0
			2:
				M.save("Q")
				M.sfx("save")
				tell("Quick save kept. It can be loaded once.")
			3:
				back()
func t_cook():
	L = dishes()
	mv(L.size())
	if M.hit.no:
		M.eat()
		back()
		return
	if M.hit.ok:
		M.eat()
		var d = D.DISH[L[sel]]
		if M.S.stores < d.n:
			M.sfx("no")
			tell("That needs %d things for the pot." % d.n)
			return
		M.S.stores -= d.n
		M.S.dish = L[sel]
		M.sfx("good")
		arg = L[sel]
		stk.pop_back()
		pg = "taste"
		sel = 0
		L = [L[sel]]
		var K: Array = D.DISH.keys()
		while L.size() < 3:
			var k = K[randi() % K.size()]
			if not k in L:
				L.append(k)
		L.shuffle()
func t_taste():  # Galliard asks what it tastes like
	mv(3)
	if M.hit.ok:
		M.eat()
		var ok: bool = L[sel] == arg
		for h in M.S.party:
			M.add_bond(h, 3)
		if ok:
			M.add_bond("caz", 4)
			M.sfx("good")
			M.toast("Galliard: “Oh, that’s good. That’s very good.”")
		else:
			M.sfx("ok")
			M.toast("Galliard: “I don’t believe you, lad.”")
		if stk.size():
			pg = "camp"
			sel = 0
			stk = [] if only else stk
		else:
			M.pop()
func names() -> Array:
	if M.flag("lastmorn"):
		return [["Galliard", "gal", true]]
	var r = []
	for h in ros():
		r.append([D.HEROES[h].name, h, false])
		if D.HEROES[h].graver != "" and not M.flag("noaxe"):
			r.append([D.HEROES[h].graver, h, true])
	if M.flag("noaxe"):
		r.append(["Galliard", "", true])
	return r
func t_morning():
	var N = names()
	mv(N.size())
	if M.hit.ok:
		M.eat()
		if M.flag("lastmorn"):
			M.sfx("ok")
			M.pop()
			only = false
			return
		var n = N[sel]
		if n[1] == "":
			M.sfx("no")
			tell("...")
			return
		M.add_bond(n[1], 6)
		M.sfx("good")
		var k: String = "gm_" + ("g_" if n[2] else "") + n[1]
		var lab: String = M.field.story.stage(k)
		var kc: String = k.replace("gm_", "gm%d_" % M.ch())
		if M.field.story.L.has(kc + "_1"):
			k = kc
		M.S.met[k] = int(M.S.met.get(k, 0)) + 1
		for i in range(int(M.S.met[k]), 0, -1):
			if M.field.story.L.has(k + "_" + str(i)):
				lab = k + "_" + str(i)
				break
		M.pop()
		only = false
		if lab != "nothing":
			var s = M.field.story
			if M.world in M.stack:
				s.over = true
			s.cmds([["call", lab]])
func t_shop():
	var S: Array = D.SHOP[arg]
	if M.hit.left or M.hit.right:
		col = 1 - col
		sel = 0
		M.sfx("cur")
	L = S if col == 0 else inv(D.ITEM) + inv(D.ARMOR).filter(func(a): return not D.ARMOR[a].has("who")) + inv(D.EDGE) + inv(D.KEEP)
	mv(L.size())
	if M.hit.no:
		M.eat()
		M.pop()
		return
	if M.hit.ok and L.size():
		M.eat()
		var p = price(L[sel])
		if col == 0:
			if M.S.gold < p:
				M.sfx("no")
				tell("You are %d marks short." % (p - M.S.gold))
			elif M.S.inv.get(L[sel], 0) >= 20:
				M.sfx("no")
				tell("The bag will not hold more.")
			else:
				M.S.gold -= p
				M.give(L[sel])
				M.sfx("coin")
		else:
			M.S.gold += p / 2
			M.give(L[sel], -1)
			M.sfx("coin")
func item(it) -> Dictionary:
	for T in [D.ITEM, D.ARMOR, D.EDGE, D.KEEP, D.KEYS]:
		if T.has(it) and it != "":
			return T[it]
	return {}
func price(it) -> int:
	return int(item(it).get("cost", 0) * (.9 if M.flag("haggle_" + arg) else 1.0))
func desc(it) -> String:
	if it == "":
		return "Take it off."
	var q = item(it)
	if q.has("d"):
		return q.d
	var s = ""
	for k in [["atk", "Strength"], ["def", "Guard"], ["spi", "Spirit"], ["hp", "Health"]]:
		if q.has(k[0]):
			s += "%s +%d   " % [k[1], q[k[0]]]
	return s
func errs() -> Array:
	return D.ERR.get(arg, []).filter(func(e): return M.cond(e.get("c", "")))
func t_list():
	var E = errs()
	if col == 0:
		mv(E.size())
		if M.hit.no:
			M.eat()
			M.pop()
			return
		if M.hit.ok and E.size():
			M.eat()
			if M.flag("err_" + E[sel].id):
				M.sfx("no")
				tell("Done, and signed for.")
			elif M.flag("job_" + E[sel].id):
				M.sfx("no")
				tell("You have signed for that one. Off you go.")
			else:
				col = 1
				sub = 0
				M.sfx("ok")
	else:
		var V: Array = E[sel].two
		if M.hit.up or M.hit.down:
			sub = 1 - sub if V.size() > 1 else 0
			M.sfx("cur")
		if M.hit.no:
			M.eat()
			col = 0
			return
		if M.hit.ok:
			M.eat()
			var e = E[sel]
			var b: String = V[sub]
			if not b in ros():
				M.sfx("no")
				tell("%s is not here." % D.HEROES[b].name)
				return
			if e.has("play"):
				M.setf("job_" + e.id)
				M.setf("pair_" + e.id + "_" + b)
				M.sfx("good")
				M.pop()
				M.field.story.cmds([["call", "err_%s_%s" % [e.id, b]]])
				return
			M.setf("err_" + e.id)
			M.setf("pair_" + e.id + "_" + b)
			M.sfx("good")
			M.pop()
			M.field.story.cmds([["call", "err_%s_%s" % [e.id, b]], ["bond", e.one, "8"], ["bond", b, "8"]])
func t_credits():
	if t > 3000 or (t > 200 and M.held.ok and M.held.no):
		M.pop()

# ================= drawing
func row(u, x, y, s, on, r := "", rx := 0):
	u.text(x, y, s, u.INK if on else u.DIM)
	if r != "":
		u.rtext(rx, y, r, u.INK if on else u.DIM)
	if on:
		u.cursor(x - 13, y - 1)
func draw_ui(u):
	u.menu_mode()
	if pg != "credits":
		u.dimall(.62 if arg != "title" else .35)
	side_col(u)
	call("d_" + pg, u)
	if msg_t > 0:
		var w: int = u.tw(msg) + 20
		u.slip(160 - w / 2, 200, w, 18, false, false)
		u.text(170 - w / 2, 205, msg)
const PAGE := {"main": -1, "pick": 0, "items": 1, "fl": 2, "equip": 3, "orders": 4, "book": 5, "camp": 6, "opt": 7}
func side_col(u):  # the left of the wide screen: the songbook's own list, or who is standing at the counter
	if pg in ["credits", "morning"] or arg == "title" or M.title in M.stack:
		return
	u.O.x = 318
	if not only and PAGE.has(pg):
		u.card(40, 66, 270, 396, "big")
		u.rib(54, 18, "The Songbook", Color(.45, .3, .28), 27)
		for i in TOP.size():
			var on: bool = i == (sel if pg == "main" else PAGE[pg])
			u.put(96, 116 + i * 44, TOP[i], 28, u.INK if on else u.DIM)
			if on:
				u.lid(48, 92 + i * 44)
	else:
		var g: bool = pg == "taste"
		u.bust(24, 108, 372, "gal" if g else ros()[0], "open" if g else "smile")
	u.card(40, 480, 270, 176)
	var V = [["Purse", "%d marks" % M.S.gold], ["For the pot", str(M.S.stores)], ["Day", str(M.S.day)], ["Dish", D.DISH[M.S.dish].name] if M.S.dish != "" else ["Played", "%d:%02d" % [M.S.time / 216000, M.S.time / 3600 % 60]]]
	for i in 4:
		u.put(62, 522 + i * 36, V[i][0], 25, u.DIM)
		u.put(290, 522 + i * 36, V[i][1], 25, u.INK, "text", 2)
func party_wide(u, on := -1):  # one broad card for each friend
	var n = ros().size()
	var h = 47 if n <= 4 else 31
	for i in n:
		var k: String = ros()[i]
		var H = M.S.heroes[k]
		var y: int = 22 + i * (h + 2)
		var m: int = M.stat(k, "hp")
		var c: Color = u.INK if on < 0 or on == i else u.DIM
		u.slip(10, y, 300, h, false, false)
		if n <= 4:
			var p: Vector2 = u.P(14, y)
			u.bust(p.x, p.y + 3, 135, k, "base", not k in M.S.party, Rect2(0, 0, 296, 296))
		else:
			u.head(16, y, k, "base", not k in M.S.party)
		u.text(66, y + 5, D.HEROES[k].name, c)
		u.rtext(196, y + 5, "Level %d" % H.lv, c)
		u.bar(66, y + 20, 130, 3, float(H.hp) / m, u.RED if H.hp < m * .3 else u.INK)
		u.rtext(302, y + 5, "%d/%d" % [H.hp, m], c)
		if n <= 4:
			u.text(66, y + 30, "%s: %s" % [D.HEROES[k].graver, D.BOND[M.bond(k) - 1]], u.AMB)
			u.rtext(302, y + 18, D.ORDERS[H.order][0] if k in M.S.party else "Resting", u.DIM)
			u.rtext(302, y + 30, "Next level in %d" % maxi(0, M.xp_need(H.lv) - H.xp), u.DIM)
		else:
			u.rtext(302, y + 17, D.ORDERS[H.order][0] if k in M.S.party else "Resting", u.DIM)
		if on == i:
			u.cursor(3, y + 10)
func title(u, s, x := 10):
	u.tab(x, 6, s, Color(.45, .3, .28))
func party(u, x, y, on := -1):
	for i in ros().size():
		var h: String = ros()[i]
		var H = M.S.heroes[h]
		var yy: int = y + i * 33
		var m: int = M.stat(h, "hp")
		u.slip(x, yy, 186, 31, false, false)
		u.head(x + 1, yy, h, "base", not h in M.S.party)
		u.text(x + 36, yy + 4, D.HEROES[h].name, u.INK if on < 0 or on == i else u.DIM)
		u.rtext(x + 178, yy + 4, "Level %d" % H.lv)
		u.text(x + 36, yy + 16, "%d/%d" % [H.hp, m])
		u.bar(x + 100, yy + 19, 78, 3, float(H.hp) / m, u.RED if H.hp < m * .3 else u.INK)
		if on == i:
			u.cursor(x - 9, yy + 9)
func d_main(u):
	title(u, M.field.room.get("name", "On the road") if not M.world in M.stack else "On the road")
	party_wide(u)
	var h: String = M.S.get("hint", "")
	if h != "":
		var hl: Array = u.wrap(h, 270)
		var n = mini(2, hl.size())
		u.slip(10, 218 - (n - 1) * 11, 300, 7 + n * 11, false, false)
		for i in n:
			u.text(22, 221 - (n - 1) * 11 + i * 11, hl[i])
func d_pick(u):
	title(u, "Who fights?")
	party_wide(u, sel)
	u.slip(10, 222, 300, 15, false, false)
	u.text(16, 226, "The first four fight. Choose one, then the one to swap." if col == 0 else "Swap %s with whom?" % D.HEROES[ros()[col - 1]].name)
func rows(u, x, y, w, n, f):  # a scrolling list
	if sel < from:
		from = sel
	if sel >= from + n:
		from = sel - n + 1
	from = clampi(from, 0, maxi(0, L.size() - n))
	for j in range(from, mini(L.size(), from + n)):
		var r = f.call(L[j])
		row(u, x + 18, y + 8 + (j - from) * 14, r[0], j == sel, r[1], x + w - 10)
	if L.is_empty():
		u.text(x + 18, y + 8, "Nothing yet.", u.DIM)
func info(u, s):
	u.slip(10, 188, 300, 28, false, false)
	var ln: Array = u.wrap(s, 284)
	for i in mini(2, ln.size()):
		u.text(18, 192 + i * 11, ln[i])
func d_items(u):
	title(u, "Items")
	u.slip(10, 22, 160, 160)
	L = inv(D.ITEM) + inv(D.KEYS)
	rows(u, 10, 22, 160, 10, func(i): return [M.iname(i), "x%d" % M.S.inv[i]])
	if L.size():
		info(u, desc(L[mini(sel, L.size() - 1)]))
	for i in ros().size():
		var h: String = ros()[i]
		var m: int = M.stat(h, "hp")
		u.slip(180, 22 + i * 26, 130, 24, false, false)
		u.text(194, 25 + i * 26, D.HEROES[h].name, u.INK if col == 0 or sub == i else u.DIM)
		u.bar(194, 38 + i * 26, 104, 3, float(M.S.heroes[h].hp) / m, u.INK)
		u.rtext(300, 25 + i * 26, "%d" % M.S.heroes[h].hp)
		if col == 1 and sub == i:
			u.cursor(182, 26 + i * 26)
func headbar(u):
	for i in ros().size():
		u.head(116 + i * 33, 1, ros()[i], "base", i != who % ros().size())
	u.rect(Rect2(118 + who % ros().size() * 33, 30.5, 28, 1), u.AMBP)
func d_fl(u):
	var h = hero()
	headbar(u)
	title(u, D.HEROES[h].name)
	u.slip(10, 32, 146, 104)
	var SL = ["n", "s", "u", "d", "l", "r"]
	var SN = ["Alone", "Side", "Up", "Down", "+" + M.kn("l1"), "+" + M.kn("r1")]
	for i in 6:
		var q = M.S.heroes[h].slots.get(SL[i], "")
		row(u, 26, 40 + i * 15, SN[i], i == sel)
		u.text(66, 40 + i * 15, D.FL[q].name if q != "" else "-", u.INK if i == sel else u.DIM)
	var K: Array = M.known(h)
	u.slip(162, 32, 148, 150)
	for i in K.size():
		row(u, 178, 40 + i * 14, D.FL[K[i]].name, col > 0 and i == sub)
		if M.S.heroes[h].off.has(K[i]):
			u.rtext(303, 40 + i * 14, "off", u.RED)
	u.slip(10, 142, 146, 40, false, false)
	u.text(18, 147, "%s: %s" % [D.HEROES[h].graver, D.BOND[M.bond(h) - 1]], u.AMB)
	var b: int = M.bond(h)
	var lo: int = D.BOND_AT[b - 2] if b > 1 else 0
	var hi: int = D.BOND_AT[mini(b - 1, 3)]
	u.bar(18, 160, 128, 3, 1.0 if b > 4 else float(M.S.heroes[h].bond - lo) / (hi - lo), u.AMB)
	u.text(18, 167, "Touch: " + D.HEROES[h].touch)
	var q = K[sub] if col > 0 and K.size() else M.S.heroes[h].slots.get(SL[sel], "")
	if q != "":
		info(u, "%s  Costs %d Verve." % [D.FL[q].d, D.FL[q].cost])
	u.hint(12, 222, ["ok", "Put here", "atk", "On or off for friends", "r1", "Next friend"], true)
func d_equip(u):
	var h = hero()
	headbar(u)
	title(u, D.HEROES[h].name)
	var H = M.S.heroes[h]
	u.slip(10, 32, 172, 74)
	var V = [H.edge, H.armor, H.keep[0], H.keep[1]]
	for i in 4:
		row(u, 26, 40 + i * 15, ["Edge", "Armour", "Keepsake", "Keepsake"][i], i == sel)
		u.text(82, 40 + i * 15, (D.EDGE[""].name if i == 0 else "-") if V[i] == "" else M.iname(V[i]), u.INK if i == sel else u.DIM)
	u.slip(188, 32, 122, 74, false, false)
	for i in 5:
		var k: String = ["hp", "atk", "def", "spi", "pace"][i]
		u.text(196, 37 + i * 13, ["Health", "Strength", "Guard", "Spirit", "Pace"][i])
		var v = M.stat(h, k)
		u.rtext(302, 37 + i * 13, str(int(v * 100) if k == "pace" else v))
	u.slip(10, 112, 300, 72)
	var A: Array = L if col == 1 else eqlist()
	var f: int = maxi(0, sub - 3)
	for j in range(f, mini(A.size(), f + 4)):
		row(u, 28, 120 + (j - f) * 14, M.iname(A[j]) if A[j] != "" else ("As she came" if sel == 0 else "Nothing"), col == 1 and j == sub, "" if A[j] == "" else "x%d" % M.S.inv.get(A[j], 0), 300)
	info(u, desc(A[sub]) if col == 1 and sub < A.size() else desc(V[sel]) if V[sel] != "" else "Habits: " + (", ".join(PackedStringArray(H.know.map(func(k): return D.KEEP[k].name))) if H.know.size() else "none yet. Wear a keepsake for twenty fights to learn it."))
func d_orders(u):
	title(u, "Orders")
	u.slip(10, 22, 300, 30 + ros().size() * 20)
	for i in ros().size():
		var h: String = ros()[i]
		row(u, 30, 32 + i * 20, D.HEROES[h].name, i == sel, D.ORDERS[M.S.heroes[h].order][0], 296)
	info(u, D.ORDERS[M.S.heroes[ros()[sel]].order][1])
func d_book(u):
	title(u, ["Seven Went Down", "Song versions", "Letters", "What was said"][col])
	u.slip(10, 22, 300, 194)
	match col:
		0:
			var V = ["One went down with an axe in hand,", "Two went down where the lances stand,", "Three went down with a tune half planned,", "Four went down, and she took a friend,", "Five went down so the wall won’t bend,", "Six went down with a prayer to send,", ""]
			var C = ["caz", "sev", "zen", "bri", "eva", "tor", ""]
			for i in 7:
				var on: bool = C[i] in ros()
				u.text(54, 36 + i * 26.4, V[i] if on else "...", u.INK if on else u.DIM)
				if on:
					u.head(18, 24 + i * 26.4, C[i])
		1:
			for i in M.S.songs.size():
				u.text(26, 32 + i * 14, D.SONGS.get(M.S.songs[i], M.S.songs[i]), u.INK if i == sel else u.DIM)
		2:
			for i in M.S.letters.size():
				u.text(26, 32 + i * 14, M.S.letters[i], u.INK if i == sel else u.DIM)
		3:
			var G: Array = M.field.story.log
			var y = 200
			var i: int = G.size() - 1 - sel
			while i >= 0 and y > 40:
				var ln: Array = u.wrap((G[i][0] + ": " if G[i][0] != "" else "") + G[i][1], 280)
				y -= ln.size() * 11 + 3
				if y < 28:
					break
				for j in ln.size():
					u.text(20, y + j * 11, ln[j], u.INK if i % 2 else u.DIM)
				i -= 1
	u.text(270, 28, "%d of 4" % (col + 1), u.DIM)
	u.hint(12, 222, ["left", "", "right", "Turn the page"] if false else ["no", "Back"], true)
func d_opt(u):
	title(u, "Options")
	u.slip(10, 22, 300, 134)
	var o = M.opts
	var V = [["Music", "%d" % int(o.music * 10)], ["Sounds", "%d" % int(o.sfx * 10)], ["Words", ["Slow", "Normal", "At once"][int(o.text)]], ["Difficulty", ["Story", "Normal", "Hard"][int(o.diff)]], ["Battle control", ["By hand", "Assisted", "Hands off"][int(o.control)]], ["Pottle’s lid", ["Loose: more fights", "Sitting normally", "Tied down: hardly any"][int(o.lid)]], ["Screen", "Full" if o.full else "Window"], ["Back to the title", ""]]
	for i in 8:
		row(u, 30, 32 + i * 15, V[i][0], i == sel, V[i][1], 296)
	u.slip(10, 162, 300, 54, false, false)
	u.text(18, 168, "%s attack or cancel text   %s yes, Flourish   %s no, guard" % [M.kn("atk"), M.kn("ok"), M.kn("no")])
	u.text(18, 180, "%s menu   %s Line Break   %s touch   %s call   %s next foe" % [M.kn("men"), M.kn("l1"), M.kn("r1"), M.kn("l2"), M.kn("r2")])
	u.text(18, 192, "Hold %s and %s to hurry a scene. F11: full screen." % [M.kn("l2"), M.kn("r1")])
var cache = {}
var cache_t = -999
func d_save(u):
	title(u, "Which song?" if arg == "title" else "Tell the well about your day")
	u.slip(10, 22, 300, 194)
	if absi(M.tick - cache_t) > 30:
		cache_t = M.tick
		for i in 15:
			cache[i] = M.peek(i)
	for j in 8:
		var i: int = from + j
		var d = cache.get(i)
		var y: int = 32 + j * 22
		row(u, 30, y, "%d." % (i + 1), i == sel)
		u.text(52, y, d.savedesc if d != null else "(a blank page)", u.INK if i == sel and d != null else u.DIM)
		if d != null:
			u.rtext(300, y, "%d:%02d" % [int(d.time) / 216000, int(d.time) / 3600 % 60], u.DIM)
			u.text(52, y + 10, ", ".join(PackedStringArray(d.party.map(func(h): return D.HEROES[h].name))) + ".  Level %d" % d.heroes.caz.lv, u.DIM)
func d_camp(u):
	title(u, "Camp")
	u.slip(10, 22, 180, 74)
	for i in 4:
		row(u, 28, 32 + i * 15, ["Cook something", "Sleep until morning", "Quick save", "Move on"][i], i == sel)
	u.slip(200, 22, 110, 74, false, false)
	var w: Array = u.wrap("The fire’s going. A night’s sleep mends everybody.", 94)
	for i in w.size():
		u.text(208, 28 + i * 11, w[i], u.DIM)
	party(u, 67, 104)
func d_cook(u):
	title(u, "The pot")
	u.slip(10, 22, 300, 160)
	L = dishes()
	rows(u, 10, 22, 300, 10, func(d): return [D.DISH[d].name, "needs %d" % D.DISH[d].n])
	info(u, D.DISH[L[mini(sel, L.size() - 1)]].d + ", until the next rest. You have %d for the pot." % M.S.stores)
func d_taste(u):
	u.slip(10, 60, 300, 26, true)
	u.text(20, 68, "Galliard: “Well? What’s it like?”")
	u.slip(10, 94, 300, 56)
	for i in 3:
		row(u, 28, 102 + i * 15, D.DISH[L[i]].say, i == sel)
func d_morning(u):
	var N = names()
	u.ctext(28, "Morning. Who do you say good morning to?")
	var h = N.size() * 14 + 14
	u.slip(90, 46, 140, h)
	for i in N.size():
		row(u, 112, 54 + i * 14, N[i][0], i == sel)
		if N[i][1] == "":
			u.rect(Rect2(112, 59 + i * 14, u.tw(N[i][0]), 1), u.DIM)
func d_shop(u):
	title(u, "Buying" if col == 0 else "Selling")
	u.slip(10, 22, 210, 160)
	var S: Array = D.SHOP[arg]
	L = S if col == 0 else L
	rows(u, 10, 22, 210, 10, func(i): return [M.iname(i), str(price(i) if col == 0 else price(i) / 2)])
	if L.size():
		info(u, desc(L[mini(sel, L.size() - 1)]))
	u.slip(228, 22, 82, 34, false, false)
	if L.size():
		u.text(236, 28, "You have %d" % M.S.inv.get(L[mini(sel, L.size() - 1)], 0))
	if L.size():
		var q = item(L[mini(sel, L.size() - 1)])
		var y = 64
		if D.ARMOR.has(L[mini(sel, L.size() - 1)]):
			for h in ros():
				var df: int = q.get("def", 0) - D.ARMOR[M.S.heroes[h].armor].def
				u.slip(228, y, 82, 16, false, false)
				u.text(234, y + 4, D.HEROES[h].name)
				u.rtext(304, y + 4, "%+d" % df, u.GRN if df > 0 else u.RED)
				y += 18
	u.hint(12, 222, ["ok", "Take" if col == 0 else "Sell", "no", "Leave"], true)
func d_list(u):
	title(u, "Duties")
	var E = errs()
	u.slip(20, 22, 280, 34 + E.size() * 26)
	u.text(34, 30, "Signed, S. Valcroft. Nobody is to be late.", u.DIM)
	for i in E.size():
		var e = E[i]
		row(u, 42, 48 + i * 26, e.d, i == sel)
		u.text(54, 59 + i * 26, D.HEROES[e.one].name + " and " + ((D.HEROES[e.two[0]].name + ". Signed for." if M.flag("job_" + e.id) else "...") if not M.flag("err_" + e.id) else D.HEROES[e.two[1] if e.two.size() > 1 and M.flag("pair_" + e.id + "_" + e.two[1]) else e.two[0]].name + ". Done."), u.DIM)
	if col == 1:
		var V: Array = E[sel].two
		u.slip(180, 130, 120, 14 + V.size() * 14)
		for i in V.size():
			row(u, 200, 138 + i * 14, D.HEROES[V[i]].name, i == sub)
func d_credits(u):
	u.dimall(1.0)
	var y = 240 - t * .35
	for s in M.txt("credits.txt").split("\n"):
		if y > -14 and y < 240:
			u.ctext(int(y), s)
		y += 14
