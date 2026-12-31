extends Node2D
# Everything drawn in the smooth 1280x720 front layer: words on songbook paper, portraits, prompts.
# mode(S, ox, oy) lets a screen be laid out in units of S pixels; mode() is plain pixels.
var M
var S = 1.0
var O = Vector2.ZERO
var fs = 30
var fnt = {}
var box = {}
const INK := Color("43261f")
const PALE := Color("fff3d6")
const CREAM := Color("fdf0cf")
const LINE := Color("d9bd8a")
const AMBP := Color("ffd98a")
const AMBL := Color("efa544")
const EDGE := Color("6b3f26")
const DIM := Color("9a7657")
const RED := Color("b5352c")
const GRN := Color("2f7d3e")
const BLU := Color("2f7fc4")
const AMB := Color("a8611a")
const NAVY := Color("2c4079")
const SOFT := Color("8a6244")

func _ready():
	texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR
	for n in ["text", "ital", "num", "bold", "caps"]:
		var f = FontFile.new()
		f.data = FileAccess.get_file_as_bytes("res://fonts/" + n + ".ttf")
		f.antialiasing = TextServer.FONT_ANTIALIASING_GRAY
		f.hinting = TextServer.HINTING_NONE
		f.subpixel_positioning = TextServer.SUBPIXEL_POSITIONING_AUTO
		fnt[n] = f
	for q in [["big", 64], ["card", 29], ["amber", 29], ["key", 21], ["bart", 11]]:
		var b = StyleBoxTexture.new()
		b.texture = M.tex("ui/" + q[0])
		b.set_texture_margin_all(q[1])
		box[q[0]] = b
	box.key.texture_margin_top = 4
	box.key.texture_margin_bottom = 8
	box.bart.texture_margin_top = 3
	box.bart.texture_margin_bottom = 5
	for i in 5:
		var b = StyleBoxTexture.new()
		b.texture = M.tex("ui/bar%d" % i)
		b.set_texture_margin_all(3)
		b.texture_margin_left = 11
		b.texture_margin_right = 11
		box["bar%d" % i] = b
	for n in ["ribb", "ribl"]:
		var b = StyleBoxTexture.new()
		b.texture = M.tex("ui/" + n)
		b.set_texture_margin_all(10)
		box[n] = b
func mode(s := 1.0, ox := 0.0, oy := 0.0, f := 0):
	S = s
	O = Vector2(ox, oy)
	fs = f if f else 28 if s > 1 else 30
func menu_mode():
	mode(3, 160, 0)
func P(x, y) -> Vector2:
	return O + Vector2(x, y) * S

func _draw():
	mode()
	for m in M.stack:
		if m.has_method("draw_ui"):
			m.draw_ui(self)
			mode()
	if M.fade > 0:
		var c = M.fade_col
		c.a = M.fade
		draw_rect(Rect2(0, 0, 1280, 720), c)
	if M.field.story.run and not (M.battle in M.stack):
		M.field.story.draw_say(self)
		mode()
	for m in M.stack:
		if m.has_method("draw_over"):
			m.draw_over(self)
			mode()
	if M.toast_q.size():
		var s: String = M.toast_q[0]
		var w: float = wd(s, 28) + 64
		var k: float = clampf(min(M.toast_t / 10.0, (150 - M.toast_t) / 10.0), 0, 1)
		k = 1 - (1 - k) * (1 - k)
		card(640 - w / 2, -70 + 92 * k, w, 54)
		put(640, -33 + 92 * k, s, 28, INK, "text", 1)

# ---------- words
func wd(s: String, size := 30, f := "text") -> float:
	return fnt[f].get_string_size(s, 0, -1, size).x
func put(x, y, s: String, size := 30, c := INK, f := "text", al := 0, ol := 0, oc := Color(.17, .06, .1)) -> float:  # y is the line the letters stand on; al 1 centre, 2 right
	var w = wd(s, size, f)
	if al:
		x -= w * (.5 if al == 1 else 1.0)
	var p = Vector2(round(x), round(y))
	if ol:
		oc.a *= c.a
		draw_string_outline(fnt[f], p, s, 0, -1, size, ol, oc)
	draw_string(fnt[f], p, s, 0, -1, size, c)
	return x + w
func tw(s: String) -> int:
	return int(ceil(wd(s, fs) / S))
func text(x, y, s: String, c := INK, sh := false, a := 1.0):
	var p = P(x, y + 7.6)
	return (put(p.x, p.y, s, fs, Color(c, a * c.a), "text", 0, 9 if sh else 0) - O.x) / S
func ctext(y, s, c := PALE, a := 1.0):
	put(640, P(0, y + 7.6).y, s, fs, Color(c, a), "text", 1, 9)
func rtext(x, y, s, c := INK):
	var p = P(x, y + 7.6)
	put(p.x, p.y, s, fs, c, "text", 2)
func wrap(s: String, w: float, size := 0, f := "text") -> Array:
	var out = []
	var ln = ""
	if size == 0:
		size = fs
		w *= S
	for word in s.split(" "):
		var t = word if ln == "" else ln + " " + word
		if wd(t, size, f) > w and ln != "":
			out.append(ln)
			ln = word
		else:
			ln = t
	out.append(ln)
	return out

# ---------- paper
func card(x, y, w, h, kind := "card", a := 1.0):  # x, y, w, h is the paper itself; its shadow falls outside
	var b = box[kind]
	b.modulate_color = Color(1, 1, 1, a)
	draw_style_box(b, Rect2(x - 16, y - 16, w + 32, h + 32))
func tail(x, y, amber := false, flip := false):
	var t = M.tex("ui/tail" if amber else "ui/tailp")
	draw_texture_rect(t, Rect2(x - (40 if flip else 8), y - 14, -48 if flip else 48, 72 * .62), false)
func slip(x, y, w, h, amber := false, lines := true, a := 1.0):
	var p = P(x, y)
	w *= S
	h *= S
	card(p.x, p.y, w, h, "amber" if amber else "big" if lines and w > 230 and h > 130 else "card", a)
func rib(x, y, s: String, col: Color, size := 26, mw := 0.0) -> float:  # the name ribbon
	var w: float = max(mw, wd(s, size, "caps") + 38)
	var h = size + 12.0
	var e = M.tex("ui/ribe")
	var k = h / 38.0
	var d = col.darkened(.48)
	draw_texture_rect(e, Rect2(x - 18, y - 4 * k, 36, 60 * k), false, d)
	draw_texture_rect(e, Rect2(x + w - 18, y - 4 * k, -36, 60 * k), false, d)
	box.ribb.modulate_color = col
	draw_style_box(box.ribb, Rect2(x - 4, y - 4, w + 8, h + 22))
	draw_style_box(box.ribl, Rect2(x - 4, y - 4, w + 8, h + 22))
	put(x + w / 2, y + h * .71, s, size, PALE, "caps", 1, 5, col.darkened(.62))
	return w
func tab(x, y, s: String, col: Color):
	var p = P(x, y)
	return rib(p.x + 14, p.y, s, col, 27) / S
func rect(r: Rect2, c: Color):
	draw_rect(Rect2(P(r.position.x, r.position.y), r.size * S), c)
func rule(x, y, w):
	var p = P(x, y)
	draw_line(p, p + Vector2(w * S, 0), LINE, 1.6)
func dimall(a: float, h := 720.0):
	draw_rect(Rect2(0, 0, 1280, h), Color(.09, .05, .11, a))
func texr(t, r: Rect2):
	draw_texture_rect(t, Rect2(P(r.position.x, r.position.y), r.size * S), false)

# ---------- faces: six to a sheet, 296x370 each
const EX := ["base", "smile", "sad", "angry", "open", "shut"]
func bust(x, y, h, look: String, ex := "base", dim := false, src := Rect2(0, 0, 296, 370)):  # h is the height drawn
	var t = M.tex("p_" + look)
	if t == null:
		return
	var i: int = max(0, EX.find(ex))
	var k: float = h / src.size.y
	draw_texture_rect_region(t, Rect2(x, y, src.size.x * k, h), Rect2(src.position + Vector2(i * 296, 0), src.size), Color(.55, .5, .58) if dim else Color.WHITE)
func head(x, y, look: String, ex := "base", dim := false):
	var p = P(x, y)
	bust(p.x + 4, p.y, 30 * S, look, ex, dim, Rect2(24, 14, 248, 246))

# ---------- small things
func gauge(x, y, w, k: float, kind := 0, h := 16.0, trail := -1.0):
	draw_style_box(box.bart, Rect2(x - 5.5, y - 5.5, w + 11, h + 8))
	var full: float = w + 11
	if trail > k:
		draw_style_box(box.bar4, Rect2(x - 5.5, y - 3.5, max(23.0, full * trail), h + 4))
	if k > 0:
		draw_style_box(box["bar%d" % kind], Rect2(x - 5.5, y - 3.5, max(23.0, full * k), h + 4))
func bar(x, y, w, h, k: float, c: Color):
	var p = P(x, y)
	gauge(p.x, p.y, w * S, clampf(k, 0, 1), 1 if c == RED else 2 if c == AMB else 3 if c == BLU else 0)
func lid(x, y, k := .72):  # Pottle's lid
	var b: float = [0, 2, 3, 2][int(M.tick / 8) % 4]
	draw_texture_rect(M.tex("ui/lid"), Rect2(x, y - b, 56 * k, 48 * k), false)
func cursor(x, y):
	var p = P(x, y)
	lid(p.x - 8, p.y - 4)
func cap(x, y, b: String) -> float:  # a key cap; x, y is its top left corner
	var s: String = M.kn(b)
	var w: float = max(38.0, wd(s, 21, "bold") + 22)
	draw_style_box(box.key, Rect2(x - 5, y - 4, w + 10, 44))
	put(x + w / 2, y + 24, s, 21, PALE, "bold", 1)
	return w
func key(x, y, b: String) -> float:
	var p = P(x, y)
	return cap(p.x, p.y - 3, b) / S
func hint(x, y, a: Array, on_scene := false):
	for i in range(0, a.size(), 2):
		x += key(x, y, a[i]) + 3
		x = text(x, y + 1, a[i + 1], PALE if on_scene else INK, on_scene) + 8
func note(x, y, i: int, k := 1.0):
	draw_texture_rect(M.tex("ui/note%d" % i), Rect2(x, y, 36 * k, 48 * k), false)
func notes(x, y, v: float, k := 1.0, gap := 29.0):  # Verve: four notes, 25 each, filling from the bottom
	for i in 4:
		var q = clampf((v - i * 25) / 25.0, 0, 1)
		var p = Vector2(x + i * gap, y - (i % 2) * 4 * k)
		note(p.x, p.y, 1, k)
		if q > 0:
			var t = (1 - q) * 38 + 4 if q < 1 else 0.0
			draw_texture_rect_region(M.tex("ui/note0"), Rect2(p.x, p.y + t * k, 36 * k, (48 - t) * k), Rect2(0, t, 36, 48 - t))
func num(x, y, s: String, size: float, c: Color, a := 1.0, rot := 0.0):  # struck numbers; x, y is the middle of the foot
	if not s.is_valid_int():
		put(x, y, s, int(size * .8), Color(c.lerp(Color.WHITE, .25), a), "num", 1, int(size * .3), Color("4a1420"))
		return
	var row = 1 if c.g > c.r else 2 if c.g < .62 else 0
	var small = size < 50
	var k = size / (44.0 if small else 88.0)
	var t = M.tex("ui/nums_s" if small else "ui/nums")
	var u = .5 if small else 1.0
	var adv = []
	var w = 0.0
	for ch in s:
		var q = wd(ch, 88, "num") * u
		adv.append(q)
		w += q
	draw_set_transform(Vector2(x, y), rot, Vector2(k, k))
	var cx = -w / 2
	for i in s.length():
		draw_texture_rect_region(t, Rect2(cx + adv[i] / 2 - 40 * u, -96 * u, 80 * u, 130 * u), Rect2(int(s[i]) * 80 * u, row * 130 * u, 80 * u, 130 * u), Color(1, 1, 1, a))
		cx += adv[i]
	draw_set_transform(Vector2.ZERO)
