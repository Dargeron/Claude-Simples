class_name Paper
extends Node2D
## Writing surfaces you fill with your own finger: the notebook (blank pages,
## pressed specimens) and the paper labels on bottles. The game never writes
## anything here for you.

signal closed

const INK := [Color("3a2a1e"), Color("8c2f22"), Color("2f4a6a")]
const BOOK_PAGES := 24
# page areas inside book.png (1800 x 1282), as fractions of the texture
const LEFT_PAGE := Rect2(0.115, 0.075, 0.3, 0.7)
const RIGHT_PAGE := Rect2(0.56, 0.075, 0.3, 0.7)
const LABEL_ASPECT := 1.7
# marks of how sure you are, stamped in whatever ink is in the pen: a tick,
# a question, a cross. Each is a few strokes in a unit box about the origin.
const STAMPS := {
	"sure": [[Vector2(-0.4, 0.0), Vector2(-0.12, 0.34), Vector2(0.44, -0.42)]],
	"maybe": [[Vector2(-0.25, -0.12), Vector2(-0.27, -0.23), Vector2(-0.23, -0.33), Vector2(-0.14, -0.40), Vector2(-0.03, -0.44), Vector2(0.09, -0.43), Vector2(0.19, -0.37), Vector2(0.26, -0.27), Vector2(0.27, -0.17), Vector2(0.22, -0.07), Vector2(0.14, 0.01), Vector2(0.00, 0.08), Vector2(0.00, 0.22)],
		[Vector2(0.0, 0.42), Vector2(0.01, 0.44)]],
	"bad": [[Vector2(-0.38, -0.38), Vector2(0.38, 0.38)], [Vector2(0.38, -0.38), Vector2(-0.38, 0.38)]],
}
const STAMP_ORDER := ["sure", "maybe", "bad"]

var mode := ""                 # "", "book", "label", "herbal", "note", "almanac"
var book: Dictionary = {"pages": [], "spread": 0}
var herbal_marks: Array = []   # your own notes in the margins of the old herbal
var herbal_spread := 0
var _index_open := false        # the herbal's ribbon: a list of what is in it
var note_lines: Array = []
var _note_armed := false
var bottle                     # the bottle whose label is open
var almanac                    # the almanac taken down off its nail
var almanac_page := 0          # which season's page of it
var today := 1
var ink := 0
var eraser := false
var stamp := ""                # a mark picked up, to set down with the next touch
var tex: Texture2D
var font: Font
var vs := Vector2(1920, 1200)
var _book_rect := Rect2()
var _label_rect := Rect2()
var _cal_rect := Rect2()
var _stroke := {}
var _touch := -1
var _fade := 0.0
var _turn := 0.0               # page turn animation, -1..1
var t := 0.0

func _ready() -> void:
	tex = load("res://assets/art/book.png")
	visible = false
	for i in BOOK_PAGES:
		book.pages.append({"strokes": [], "specimens": []})
	for i in Herbal.PAGES.size() + 1:
		herbal_marks.append([])

func is_open() -> bool:
	return mode != ""

func open_book() -> void:
	mode = "book"
	visible = true
	_fade = 0.0
	_layout()

func open_herbal() -> void:
	mode = "herbal"
	visible = true
	_fade = 0.0
	_layout()

func open_note(lines: Array) -> void:
	mode = "note"
	_note_armed = false
	note_lines = lines
	visible = true
	_fade = 0.0
	_layout()

func _spread() -> int:
	return herbal_spread if mode == "herbal" else book.spread

func _max_spread() -> int:
	return (Herbal.PAGES.size() + 1) / 2 - 1 if mode == "herbal" else BOOK_PAGES / 2 - 1

func open_label(b) -> void:
	mode = "label"
	bottle = b
	visible = true
	_fade = 0.0
	_layout()

## The almanac off its nail, held up to write on: this season's page.
func open_almanac(a, day: int) -> void:
	mode = "almanac"
	almanac = a
	today = day
	almanac_page = Props.Almanac.page_of(day)
	visible = true
	_fade = 0.0
	_layout()

func close() -> void:
	if mode == "label" and bottle:
		bottle.queue_redraw()
	if mode == "almanac" and almanac:
		almanac.queue_redraw()
	almanac = null
	mode = ""
	bottle = null
	_index_open = false
	_touch = -1
	_stroke = {}
	stamp = ""
	visible = false
	closed.emit()

func _layout() -> void:
	vs = get_viewport_rect().size
	var ts := tex.get_size()
	var k := minf(vs.y * 0.94 / ts.y, vs.x * 0.9 / ts.x)
	var size := ts * k
	_book_rect = Rect2((vs - size) * 0.5 + Vector2(0, 6), size)
	var lw := minf(vs.x * 0.62, vs.y * 0.62 * LABEL_ASPECT)
	_label_rect = Rect2(Vector2((vs.x - lw) * 0.5, (vs.y - lw / LABEL_ASPECT) * 0.5 - 30.0), Vector2(lw, lw / LABEL_ASPECT))
	var ch := vs.y * 0.78
	var cw := ch * Props.Almanac.W / Props.Almanac.H
	_cal_rect = Rect2(Vector2((vs.x - cw) * 0.5, (vs.y - ch) * 0.5 - 40.0), Vector2(cw, ch))

func _page_rect(right: bool) -> Rect2:
	var r := RIGHT_PAGE if right else LEFT_PAGE
	return Rect2(_book_rect.position + r.position * _book_rect.size, r.size * _book_rect.size)

func _surface_at(p: Vector2) -> Dictionary:
	# which writing surface a point is on: {strokes array, rect}
	if mode == "label":
		if _label_rect.grow(30).has_point(p):
			return {"list": bottle.label, "rect": _label_rect}
		return {}
	if mode == "note":
		return {}
	if mode == "almanac":
		if _cal_rect.grow(30).has_point(p):
			return {"list": almanac.marks_for(almanac_page), "rect": _cal_rect}
		return {}
	for right in [false, true]:
		var r := _page_rect(right)
		if r.has_point(p):
			var idx: int = _spread() * 2 + (1 if right else 0)
			if mode == "herbal":
				return {"list": herbal_marks[idx], "rect": r}
			return {"list": book.pages[idx].strokes, "rect": r}
	return {}

# ---------------------------------------------------------------- buttons
func _buttons() -> Array:
	# [{id, pos, r}]
	var out := []
	if mode == "note":
		return out
	var base: Rect2 = _label_rect if mode == "label" else (_cal_rect if mode == "almanac" else _book_rect)
	var y := base.end.y + (-36.0 if mode == "book" else (54.0 if mode == "almanac" else 70.0))
	var cx := base.get_center().x
	for i in INK.size():
		out.append({"id": "ink%d" % i, "pos": Vector2(cx - 150 + i * 70, y), "r": 26.0})
	out.append({"id": "eraser", "pos": Vector2(cx + 80, y), "r": 28.0})
	if mode in ["label", "book", "herbal", "almanac"]:
		for i in STAMP_ORDER.size():
			out.append({"id": "stamp_" + STAMP_ORDER[i], "pos": Vector2(cx + 170 + i * 70, y), "r": 26.0})
	if mode == "book" or mode == "herbal":
		out.append({"id": "prev", "pos": Vector2(_book_rect.position.x + 70, _book_rect.end.y - 70), "r": 46.0})
		out.append({"id": "next", "pos": Vector2(_book_rect.end.x - 70, _book_rect.end.y - 70), "r": 46.0})
	if mode == "herbal":
		out.append({"id": "index", "pos": Vector2(_book_rect.get_center().x, _book_rect.end.y - 44), "r": 40.0})
	if mode == "almanac":
		# the seasons gone, and the one to come
		if almanac_page > 0:
			out.append({"id": "prev", "pos": Vector2(_cal_rect.position.x - 80, _cal_rect.get_center().y), "r": 46.0})
		if almanac_page <= Props.Almanac.page_of(today):
			out.append({"id": "next", "pos": Vector2(_cal_rect.end.x + 80, _cal_rect.get_center().y), "r": 46.0})
	var bk := mode != "label" and mode != "almanac"
	out.append({"id": "close", "pos": Vector2(base.end.x + (-20.0 if bk else 40.0), base.position.y + (20.0 if bk else -40.0)), "r": 34.0})
	return out

func _press_button(id: String) -> void:
	match id:
		"ink0", "ink1", "ink2":
			ink = int(id.substr(3))
			eraser = false
		"eraser":
			eraser = not eraser
			stamp = ""
		"stamp_sure", "stamp_maybe", "stamp_bad":
			var k := id.substr(6)
			stamp = "" if stamp == k else k
			eraser = false
		"prev" when mode == "almanac":
			almanac_page = maxi(0, almanac_page - 1)
			_turn = -1.0
		"next" when mode == "almanac":
			almanac_page = mini(Props.Almanac.page_of(today) + 1, almanac_page + 1)
			_turn = 1.0
		"prev":
			if _spread() > 0:
				if mode == "herbal":
					herbal_spread -= 1
				else:
					book.spread -= 1
				_turn = -1.0
		"next":
			if _spread() < _max_spread():
				if mode == "herbal":
					herbal_spread += 1
				else:
					book.spread += 1
				_turn = 1.0
		"index":
			_index_open = not _index_open
		"close":
			close()

## What the herbal holds, in order: the plants by name, and the notes by
## their first line. [{idx, text}]
func _index_entries() -> Array:
	var out := []
	for i in Herbal.PAGES.size():
		var pg: Dictionary = Herbal.PAGES[i]
		var txt := ""
		if pg.has("species"):
			txt = String(pg.title)
			if txt.contains(", "):
				txt = txt.get_slice(", ", 1)
			for pre in ["and the ", "and "]:
				if txt.begins_with(pre):
					txt = txt.substr(pre.length())
			txt = txt.capitalize() if txt.length() > 0 and txt[0] == txt[0].to_lower() else txt
		elif not pg.lines.is_empty() and String(pg.lines[0]).ends_with(":"):
			txt = String(pg.lines[0]).trim_suffix(":")
		if txt != "":
			out.append({"idx": i, "text": txt})
	return out

func _index_slots() -> Array:
	var entries := _index_entries()
	var per := int(ceil(entries.size() / 2.0))
	var out := []
	for i in entries.size():
		var right := i >= per
		var pr := _page_rect(right)
		var row := i - (per if right else 0)
		var h := minf(44.0, (pr.size.y - 70.0) / maxf(1.0, per))
		var rr := Rect2(pr.position + Vector2(10, 64 + row * h), Vector2(pr.size.x - 20, h))
		out.append({"idx": entries[i].idx, "text": entries[i].text, "rect": rr})
	return out

# ---------------------------------------------------------------- input
func handle(event: InputEvent) -> void:
	if event is InputEventScreenTouch:
		if mode == "note":
			if event.pressed:
				_note_armed = true
			elif _note_armed:
				close()
			return
		if event.pressed:
			if _touch != -1:
				return
			for b in _buttons():
				if event.position.distance_to(b.pos) < b.r + 10.0:
					_press_button(b.id)
					return
			if _index_open and mode == "herbal":
				# a name in the list turns straight to its page; anywhere else
				# puts the ribbon away
				for e in _index_slots():
					if e.rect.has_point(event.position):
						var sp: int = e.idx / 2
						_turn = 1.0 if sp > herbal_spread else (-1.0 if sp < herbal_spread else 0.0)
						herbal_spread = sp
				_index_open = false
				return
			var surf := _surface_at(event.position)
			if surf.is_empty():
				var outside: bool = not (_label_rect.grow(40) if mode == "label" else (_cal_rect.grow(40) if mode == "almanac" else _book_rect)).has_point(event.position)
				if outside:
					close()
				return
			_touch = event.index
			if stamp != "":
				_stamp(surf, event.position)
			elif eraser:
				_erase(surf, event.position)
			else:
				var r: Rect2 = surf.rect
				_stroke = {"pts": PackedVector2Array([(event.position - r.position) / r.size]), "w": 0.0075 if mode == "book" else (0.006 if mode == "almanac" else 0.03), "col": INK[ink], "list": surf.list, "rect": r}
		elif event.index == _touch:
			if not _stroke.is_empty():
				var st: Dictionary = _stroke
				if st.pts.size() == 1:
					st.pts.append(st.pts[0] + Vector2(0.002, 0.002))
				st.list.append({"pts": st.pts, "w": st.w, "col": st.col})
			_stroke = {}
			_touch = -1
	elif event is InputEventScreenDrag and event.index == _touch:
		if eraser:
			var surf2 := _surface_at(event.position)
			if not surf2.is_empty():
				_erase(surf2, event.position)
		elif not _stroke.is_empty():
			var r2: Rect2 = _stroke.rect
			var q: Vector2 = ((event.position - r2.position) / r2.size).clamp(Vector2.ZERO, Vector2.ONE)
			var last: Vector2 = _stroke.pts[_stroke.pts.size() - 1]
			if (q - last).length() * r2.size.y > 2.0:
				_stroke.pts.append(q)

## Set the picked-up mark down where the finger is, a little bigger than the
## handwriting, and put the stamp back.
func _stamp(surf: Dictionary, p: Vector2) -> void:
	var r: Rect2 = surf.rect
	var q := (p - r.position) / r.size
	var px := 0.3 * r.size.y if mode == "label" else (0.06 * r.size.y if mode == "almanac" else 0.07 * r.size.y)
	var w := 0.035 if mode == "label" else 0.008
	for line in STAMPS[stamp]:
		var pts := PackedVector2Array()
		for u in line:
			pts.append((q + Vector2(u) * px / r.size).clamp(Vector2.ZERO, Vector2.ONE))
		surf.list.append({"pts": pts, "w": w, "col": INK[ink]})
	stamp = ""

func _erase(surf: Dictionary, p: Vector2) -> void:
	var r: Rect2 = surf.rect
	var q := (p - r.position) / r.size
	var list: Array = surf.list
	for i in range(list.size() - 1, -1, -1):
		for pt in list[i].pts:
			if (Vector2(pt) - q).length() * r.size.y < 22.0:
				list.remove_at(i)
				break

## Press a harvested herb flat between the pages of the current spread.
func press(h: Herb) -> void:
	var idx: int = book.spread * 2 + 1
	var page: Dictionary = book.pages[idx]
	var spec := {"kind": h.kind, "species": h.species_id, "data": h.data.duplicate(true),
		"pos": Vector2(randf_range(0.3, 0.7), randf_range(0.3, 0.7)), "rot": randf_range(-0.5, 0.5), "fresh": h.freshness}
	page.specimens.append(spec)

# ---------------------------------------------------------------- drawing
func _process(delta: float) -> void:
	t += delta
	if not visible:
		return
	_fade = move_toward(_fade, 1.0, delta * 5.0)
	_turn = move_toward(_turn, 0.0, delta * 4.0)
	queue_redraw()

static func draw_strokes(ci: CanvasItem, list: Array, r: Rect2, alpha := 1.0) -> void:
	for s in list:
		var pts := PackedVector2Array()
		for p in s.pts:
			pts.append(r.position + Vector2(p) * r.size)
		var col: Color = s.col
		col.a *= alpha
		var w: float = maxf(1.0, s.w * r.size.y)
		if pts.size() >= 2:
			ci.draw_polyline(pts, col, w, true)
			ci.draw_circle(pts[0], w * 0.5, col, true, -1.0, true)
			ci.draw_circle(pts[pts.size() - 1], w * 0.5, col, true, -1.0, true)

func _draw() -> void:
	if mode == "":
		return
	draw_rect(Rect2(Vector2.ZERO, vs), Color(0.08, 0.06, 0.04, 0.55 * _fade))
	match mode:
		"book":
			_draw_book()
		"herbal":
			_draw_herbal()
		"note":
			_draw_note()
		"almanac":
			_draw_almanac()
		_:
			_draw_label()
	for b in _buttons():
		_draw_button(b)

func _draw_book() -> void:
	var r := _book_rect
	draw_rect(Rect2(r.position + Vector2(14, 18), r.size), Color(0, 0, 0, 0.25 * _fade))
	draw_texture_rect(tex, r, false, Color(1, 1, 1, _fade))
	for right in [false, true]:
		var idx: int = book.spread * 2 + (1 if right else 0)
		var page: Dictionary = book.pages[idx]
		var pr := _page_rect(right)
		for sp in page.specimens:
			_draw_specimen(sp, pr)
		draw_strokes(self, page.strokes, pr, _fade)
		# page number, small, in the corner
		if font:
			var num := str(idx + 1)
			var x := pr.position.x + (pr.size.x - 30.0 if right else 10.0)
			draw_string(font, Vector2(x, pr.end.y + 30.0), num, HORIZONTAL_ALIGNMENT_LEFT, -1, 26, Color(0.35, 0.25, 0.18, 0.6 * _fade))
	if not _stroke.is_empty():
		draw_strokes(self, [_stroke], _stroke.rect, 1.0)
	if absf(_turn) > 0.01:
		# a page sweeping over
		var k := absf(_turn)
		var mid := r.get_center().x
		var w := r.size.x * 0.4 * k
		var x0 := mid if _turn > 0.0 else mid - w
		draw_rect(Rect2(Vector2(x0, r.position.y + 20), Vector2(w, r.size.y * 0.86)), Color(0.96, 0.9, 0.78, 0.8 * k))

func _draw_herbal() -> void:
	var r := _book_rect
	draw_rect(Rect2(r.position + Vector2(14, 18), r.size), Color(0, 0, 0, 0.25 * _fade))
	# an older book: the pages a little darker
	draw_texture_rect(tex, r, false, Color(0.93, 0.88, 0.8, _fade))
	var ink := Color(Herbal.INK, 0.92 * _fade)
	for right in [false, true]:
		var idx: int = herbal_spread * 2 + (1 if right else 0)
		var pr := _page_rect(right)
		if idx < Herbal.PAGES.size():
			var pg: Dictionary = Herbal.PAGES[idx]
			var y := pr.position.y + 10.0
			if pg.has("species"):
				var sk := Rect2(pr.position + Vector2(20, 6), Vector2(pr.size.x - 40, pr.size.y * 0.5))
				Herbal.sketch(self, pg.species, sk, _fade)
				y = sk.end.y + 16.0
				if font:
					draw_string(font, Vector2(pr.position.x + 10, y + 26), pg.title, HORIZONTAL_ALIGNMENT_LEFT, pr.size.x, 36, ink)
					y += 36.0
					if pg.latin != "":
						draw_string(font, Vector2(pr.position.x + 14, y + 22), pg.latin, HORIZONTAL_ALIGNMENT_LEFT, pr.size.x, 24, Color(ink, 0.7 * _fade))
						y += 26.0
			if font:
				for i in pg.lines.size():
					draw_string(font, Vector2(pr.position.x + 10, y + 36 + i * 32), pg.lines[i], HORIZONTAL_ALIGNMENT_LEFT, pr.size.x, 29, ink)
		draw_strokes(self, herbal_marks[idx], pr, _fade)
	if not _stroke.is_empty():
		draw_strokes(self, [_stroke], _stroke.rect, 1.0)
	if absf(_turn) > 0.01:
		var k := absf(_turn)
		var mid := r.get_center().x
		var w := r.size.x * 0.4 * k
		var x0 := mid if _turn > 0.0 else mid - w
		draw_rect(Rect2(Vector2(x0, r.position.y + 20), Vector2(w, r.size.y * 0.86)), Color(0.92, 0.86, 0.74, 0.8 * k))
	if _index_open:
		_draw_index()

## The list of what is in the herbal, laid over the open pages like a
## folded sheet tucked inside the cover.
func _draw_index() -> void:
	for right in [false, true]:
		var pr := _page_rect(right).grow(14.0)
		draw_rect(Rect2(pr.position + Vector2(6, 8), pr.size), Color(0, 0, 0, 0.12 * _fade))
		draw_rect(pr, Color(0.96, 0.92, 0.82, 0.97 * _fade))
	if font == null:
		return
	var ink := Color(Herbal.INK, 0.92 * _fade)
	var lp := _page_rect(false)
	draw_string(font, lp.position + Vector2(10, 40), "Within:", HORIZONTAL_ALIGNMENT_LEFT, lp.size.x, 34, ink)
	var here := herbal_spread
	for e in _index_slots():
		var rr: Rect2 = e.rect
		var on: bool = int(e.idx) / 2 == here
		if on:
			draw_rect(rr.grow(-2.0), Color(0.85, 0.72, 0.5, 0.35 * _fade))
		var fs := int(minf(28.0, rr.size.y * 0.66))
		draw_string(font, rr.position + Vector2(8, rr.size.y * 0.72), e.text, HORIZONTAL_ALIGNMENT_LEFT, rr.size.x - 70.0, fs, ink)
		# the page number, as the old hand wrote them
		draw_string(font, Vector2(rr.end.x - 54, rr.position.y + rr.size.y * 0.72), "%d" % (int(e.idx) + 1), HORIZONTAL_ALIGNMENT_RIGHT, 50, fs - 4, Color(ink, 0.6 * _fade))

func _draw_note() -> void:
	var w := minf(vs.x * 0.5, 720.0)
	if font:
		for l in note_lines:
			w = clampf(font.get_string_size(l, HORIZONTAL_ALIGNMENT_LEFT, -1, 44).x + 100.0, w, vs.x * 0.9)
	var h := 120.0 + note_lines.size() * 52.0
	var r := Rect2((vs - Vector2(w, h)) * 0.5, Vector2(w, h))
	var pts := PackedVector2Array([r.position + Vector2(0, 8), Vector2(r.end.x, r.position.y), r.end - Vector2(8, 0), Vector2(r.position.x + 6, r.end.y + 6)])
	var sh := PackedVector2Array()
	for p in pts:
		sh.append(p + Vector2(12, 16))
	draw_colored_polygon(sh, Color(0, 0, 0, 0.3 * _fade))
	draw_colored_polygon(pts, Color(0.94, 0.89, 0.76, _fade))
	# the fold
	draw_line(Vector2(r.position.x + 10, r.get_center().y), Vector2(r.end.x - 10, r.get_center().y - 4), Color(0.6, 0.5, 0.36, 0.35 * _fade), 2.0, true)
	if font:
		for i in note_lines.size():
			draw_string(font, r.position + Vector2(44, 84 + i * 52), note_lines[i], HORIZONTAL_ALIGNMENT_LEFT, -1, 44, Color(0.2, 0.14, 0.1, _fade))

func _draw_specimen(sp: Dictionary, pr: Rect2) -> void:
	var g: Dictionary = Genome.SPECIES[sp.species]
	var c := pr.position + Vector2(sp.pos) * pr.size
	var col: Color = g.leaf_color
	col = col.lerp(Color("8a8458"), 0.45)
	col.a = 0.85 * _fade
	var sc := 0.7 if sp.kind in ["sprig", "plant"] else 1.8
	draw_set_transform(c, sp.rot, Vector2.ONE * sc)
	var d: Dictionary = sp.data
	match sp.kind:
		"leaf":
			PlantArt.draw_leaf(self, Vector2(0, d.s * 0.5), 0.0, d.s, d.pts, col, 0.0)
		"flower":
			PlantArt.draw_flower(self, g, Vector2.ZERO, 0.0, d.s, 0.0, d.phase, 0.0, 0.6)
		_:
			var stc: Color = g.stem_color
			stc = stc.lerp(Color("8a8458"), 0.4)
			for s in d.stems:
				draw_line(s.a, s.b, stc, maxf(1.5, s.w * 0.8), true)
			for l in d.leaves:
				PlantArt.draw_leaf(self, l.pos, l.ang, l.s, l.pts, col, 0.0)
			for f in d.flowers:
				PlantArt.draw_flower(self, g, f.pos, f.ang, f.s, 0.0, f.phase, 0.0, 0.6)
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
	# a strip of paper tape holding it down
	draw_set_transform(c + Vector2(0, 30), sp.rot + 0.3, Vector2.ONE)
	draw_rect(Rect2(-34, -9, 68, 18), Color(0.95, 0.9, 0.75, 0.75 * _fade))
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)

func _draw_almanac() -> void:
	var r := _cal_rect
	var off := Vector2(_turn * 40.0, 0)
	draw_rect(Rect2(r.position + Vector2(14, 18) + off, r.size), Color(0, 0, 0, 0.25 * _fade))
	Props.Almanac.draw_page(self, Rect2(r.position + off, r.size), almanac_page, today, font, _fade)
	draw_strokes(self, almanac.marks.get(almanac_page, []), Rect2(r.position + off, r.size), _fade)
	if not _stroke.is_empty():
		draw_strokes(self, [_stroke], _stroke.rect, 1.0)

func _draw_label() -> void:
	var r := _label_rect
	var paper := Color("efe3c4")
	var pts := PackedVector2Array()
	var rng := RandomNumberGenerator.new()
	rng.seed = 7
	for i in 12:
		pts.append(Vector2(lerpf(r.position.x, r.end.x, i / 11.0), r.position.y + rng.randf_range(-4, 4)))
	for i in 8:
		pts.append(Vector2(r.end.x + rng.randf_range(-4, 4), lerpf(r.position.y, r.end.y, i / 7.0)))
	for i in 12:
		pts.append(Vector2(lerpf(r.end.x, r.position.x, i / 11.0), r.end.y + rng.randf_range(-4, 4)))
	for i in 8:
		pts.append(Vector2(r.position.x + rng.randf_range(-4, 4), lerpf(r.end.y, r.position.y, i / 7.0)))
	var sh := PackedVector2Array()
	for p in pts:
		sh.append(p + Vector2(12, 16))
	draw_colored_polygon(sh, Color(0, 0, 0, 0.25 * _fade))
	draw_colored_polygon(pts, Color(paper, _fade))
	draw_polyline(pts, Color(0.6, 0.5, 0.35, 0.5 * _fade), 2.0, true)
	# faint rule lines
	for i in 3:
		var y := lerpf(r.position.y, r.end.y, (i + 1) / 4.0)
		draw_line(Vector2(r.position.x + 20, y), Vector2(r.end.x - 20, y), Color(0.5, 0.4, 0.3, 0.12 * _fade), 2.0)
	draw_strokes(self, bottle.label, r, _fade)
	if not _stroke.is_empty():
		draw_strokes(self, [_stroke], _stroke.rect, 1.0)
	# the bottle's colour, a reminder of what it is
	if bottle and not bottle.content.is_empty():
		var c: Color = bottle.content.color
		draw_circle(Vector2(r.position.x - 60, r.get_center().y), 34.0, Color(c, _fade), true, -1.0, true)
		draw_arc(Vector2(r.position.x - 60, r.get_center().y), 34.0, 0, TAU, 32, Color(1, 1, 1, 0.5 * _fade), 3.0, true)

func _draw_button(b: Dictionary) -> void:
	var p: Vector2 = b.pos
	var r: float = b.r
	var id: String = b.id
	var a := _fade
	if id.begins_with("ink"):
		var i := int(id.substr(3))
		var sel := (i == ink and not eraser)
		draw_circle(p, r + (6.0 if sel else 2.0), Color(0.95, 0.9, 0.78, a * (0.95 if sel else 0.6)), true, -1.0, true)
		draw_circle(p, r * 0.62, Color(INK[i], a), true, -1.0, true)
	elif id == "eraser":
		draw_circle(p, r + (6.0 if eraser else 2.0), Color(0.95, 0.9, 0.78, a * (0.95 if eraser else 0.6)), true, -1.0, true)
		draw_set_transform(p, -0.5, Vector2.ONE)
		draw_rect(Rect2(-18, -10, 36, 20), Color("d9a0a0", a))
		draw_rect(Rect2(6, -10, 12, 20), Color("6a7a9a", a))
		draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
	elif id.begins_with("stamp_"):
		var k := id.substr(6)
		var on := stamp == k
		draw_circle(p, r + (6.0 if on else 2.0), Color(0.95, 0.9, 0.78, a * (0.95 if on else 0.6)), true, -1.0, true)
		for line in STAMPS[k]:
			var pts := PackedVector2Array()
			for u in line:
				pts.append(p + Vector2(u) * r * 1.2)
			draw_polyline(pts, Color(INK[ink], a), 4.0, true)
			if pts.size() == 2 and pts[0].distance_to(pts[1]) < 3.0:
				draw_circle(pts[0], 3.0, Color(INK[ink], a), true, -1.0, true)
	elif id == "prev" or id == "next":
		var can: bool = mode == "almanac" or (id == "prev" and _spread() > 0) or (id == "next" and _spread() < _max_spread())
		if not can:
			return
		var dir := -1.0 if id == "prev" else 1.0
		# a turned-up page corner
		var c := PackedVector2Array([p + Vector2(-30 * dir, 30), p + Vector2(30 * dir, 30), p + Vector2(30 * dir, -30)])
		draw_colored_polygon(c, Color(0.93, 0.86, 0.7, a))
		draw_polyline(PackedVector2Array([c[0], c[2]]), Color(0.5, 0.38, 0.25, 0.7 * a), 2.0, true)
		draw_colored_polygon(PackedVector2Array([p + Vector2(-30 * dir, 30), p + Vector2(30 * dir, -30), p + Vector2(-10 * dir, -10)]), Color(0.75, 0.66, 0.5, a))
	elif id == "index":
		# a red ribbon marker hanging from the spine
		var rib := Color(0.62, 0.16, 0.12, (1.0 if _index_open else 0.85) * a)
		var pts := PackedVector2Array([p + Vector2(-13, -34), p + Vector2(13, -34), p + Vector2(13, 30), p + Vector2(0, 18), p + Vector2(-13, 30)])
		draw_colored_polygon(pts, rib)
		draw_line(p + Vector2(-7, -30), p + Vector2(-7, 22), Color(1, 0.8, 0.7, 0.3 * a), 2.0, true)
	elif id == "close":
		draw_circle(p, r, Color(0.95, 0.9, 0.78, 0.9 * a), true, -1.0, true)
		draw_line(p + Vector2(-12, -12), p + Vector2(12, 12), Color(0.3, 0.2, 0.15, a), 4.0, true)
		draw_line(p + Vector2(12, -12), p + Vector2(-12, 12), Color(0.3, 0.2, 0.15, a), 4.0, true)
