extends RefCounted
# Title screen. The picture is a stand-in until the new art is approved.
var M
var sel = 0
var t = 0
var page = ""
func shown():
	t = 0
	sel = 0
	M.music("title")
	M.mel_to = 1
	M.fade = 1
	M.fade_to = 0
	M.fade_sp = .02
	M.fade_col = Color.BLACK
func ents() -> Array:
	var r = ["A new song"]
	var any = false
	for i in 15:
		if FileAccess.file_exists(M.spath(i)):
			any = true
	if any:
		r.append("Go on singing")
	if FileAccess.file_exists(M.spath("Q")):
		r.append("Quick save")
	if FileAccess.file_exists(M.spath("A")):
		r.append("Where it left off")
	return r + ["Options", "Quit"]
func tick():
	t += 1
	if t < 40:
		return
	var E = ents()
	if M.rep("down"):
		sel = (sel + 1) % E.size()
		M.sfx("cur")
		t = 100
	if M.rep("up"):
		sel = (sel - 1 + E.size()) % E.size()
		M.sfx("cur")
		t = 100
	if M.hit.ok or M.hit.start:
		M.eat()
		M.sfx("ok")
		match E[sel]:
			"A new song":
				M.new_game()
				M.stack.clear()
				M.push(M.field)
				M.fade = 1
				M.field.load_room(M.S.room)
				if M.field.story.L.has("start"):
					M.field.story.play("start")
				else:
					M.fade_in()
			"Go on singing":
				M.menu.only = true
				M.menu.opn("save", "title")
			"Quick save":
				M.load_game("Q")
				DirAccess.remove_absolute(ProjectSettings.globalize_path(M.spath("Q")))
			"Where it left off":
				M.load_game("A")
			"Options":
				M.menu.opn("opt")
			"Quit":
				M.get_tree().quit()
func draw_ui(u):
	var k = clampf((t - 900) / 1500.0, 0, 1)
	u.draw_texture(M.tex("ui/title0"), Vector2.ZERO)
	if k > 0:
		u.draw_texture(M.tex("ui/title1"), Vector2.ZERO, Color(1, 1, 1, k))
	u.draw_texture(M.tex("ui/logo%d" % int(not FileAccess.file_exists("user://finished"))), Vector2(120, 50 + sin(t * .015) * 4))  # the B stays an outline until the story is finished
	var tag: String = "Test build " + str(ProjectSettings.get_setting("application/config/version")) + ". Figures and rooms are placeholders."
	u.put(1256, 704, tag, 20, Color(1, .9, .7, .85), "text", 2, 5)
	if t <= 60 or M.menu in M.stack:
		return
	var E = ents()
	for i in E.size():
		var y = 430 + i * 48
		if i == sel:
			u.lid(520, y - 31, .8)
		u.put(580, y, E[i], 36, u.PALE if i == sel else Color(.86, .77, .74), "caps", 0, 9)
