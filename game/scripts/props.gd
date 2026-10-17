class_name Props
extends RefCounted
## Small shared scene pieces.

class Puddles extends Node2D:
	var bench_y := 0.0
	var items: Array = []
	func add(x: float, amount: float) -> void:
		for p in items:
			if absf(p.x - x) < 40.0:
				p.v = minf(p.v + amount * 1.5, 1.6)
				return
		items.append({"x": x, "v": amount})
	func _process(delta: float) -> void:
		for p in items:
			p.v -= delta * 0.012
		items = items.filter(func(p): return p.v > 0.0)
		queue_redraw()
	func _draw() -> void:
		for p in items:
			var r := 22.0 + sqrt(p.v) * 70.0
			draw_colored_polygon(Pot.ellipse(Vector2(p.x, bench_y + 6.0), r, r * 0.16, 0.0, TAU, 28), Color(0.2, 0.12, 0.08, clampf(p.v, 0.0, 1.0) * 0.35))
			draw_colored_polygon(Pot.ellipse(Vector2(p.x - r * 0.25, bench_y + 4.5), r * 0.35, r * 0.04, 0.0, TAU, 16), Color(1, 1, 1, clampf(p.v, 0.0, 1.0) * 0.25))

class MoonButton extends Node2D:
	## Tap to end the day. It shows tonight's moon, so the nights can be
	## counted by its phase: eight nights from new to new.
	const R := 34.0
	const CYCLE := 8
	var day := 0
	var _pulse := 0.0
	func hit(p: Vector2) -> bool:
		return p.distance_to(position + Vector2(R, R)) < R + 18.0
	func phase() -> float:
		return fmod((day + 1.0) / CYCLE, 1.0)
	func _process(delta: float) -> void:
		_pulse += delta
		queue_redraw()
	static func lit_polygon(c: Vector2, r: float, ph: float) -> PackedVector2Array:
		var k := cos(ph * TAU)
		var side := 1.0 if ph < 0.5 else -1.0
		var pts := PackedVector2Array()
		for i in 17:
			var a := -PI / 2 + PI * i / 16.0
			pts.append(c + Vector2(cos(a) * r * side, sin(a) * r))
		for i in range(1, 16):
			var a := PI / 2 - PI * i / 16.0
			pts.append(c + Vector2(cos(a) * r * side * k, sin(a) * r))
		return pts
	func _draw() -> void:
		var c := Vector2(R, R)
		draw_circle(c, R + 6.0, Color(0.12, 0.1, 0.18, 0.35), true, -1.0, true)
		draw_circle(c, R, Color(0.16, 0.15, 0.3, 0.75), true, -1.0, true)
		var mr := R * 0.62
		draw_circle(c, mr, Color(0.3, 0.3, 0.45, 0.9), true, -1.0, true)
		var ph := phase()
		if absf(cos(ph * TAU)) < 0.985 or ph > 0.25:
			var poly := lit_polygon(c, mr, ph)
			if not Geometry2D.triangulate_polygon(poly).is_empty():
				draw_colored_polygon(poly, Color(1.0, 0.95, 0.78))
		draw_arc(c, mr, 0.0, TAU, 32, Color(1.0, 0.95, 0.78, 0.35), 1.2, true)
		for i in 3:
			var a := _pulse * 0.8 + i * 2.1
			draw_circle(c + Vector2(cos(a), sin(a)) * (R * 0.75) + Vector2(4, 4), 1.6, Color(1, 1, 0.9, 0.5 + 0.5 * sin(_pulse * 2.0 + i)), true, -1.0, true)

class Stream extends Node2D:
	## A continuous ribbon of water following the ballistic path.
	var p0 := Vector2.ZERO
	var v0 := Vector2.ZERO
	var g := 1500.0
	var land_y := 99999.0
	var alpha := 0.0
	var col := Color(0.62, 0.78, 0.92)
	var _t := 0.0
	func set_pour(pos: Vector2, vel: Vector2, grav: float, on: bool, delta: float) -> void:
		p0 = pos
		v0 = vel
		g = grav
		alpha = move_toward(alpha, 1.0 if on else 0.0, delta * (5.0 if on else 3.0))
		_t += delta
		queue_redraw()
	func _draw() -> void:
		if alpha <= 0.01:
			return
		var pts := PackedVector2Array()
		var widths: Array = []
		var tt := 0.0
		for i in 40:
			var p := p0 + v0 * tt + Vector2(0, 0.5 * g * tt * tt)
			p.x += sin(_t * 23.0 + i * 0.9) * minf(i, 10) * 0.25
			pts.append(p)
			if p.y >= land_y:
				break
			tt += 0.018
		if pts.size() < 2:
			return
		draw_polyline(pts, Color(col, 0.42 * alpha), 10.0 * alpha, true)
		draw_polyline(pts, Color(col.lightened(0.45), 0.65 * alpha), 6.0 * alpha, true)
		var hl := pts.slice(1, pts.size())
		for i in hl.size():
			hl[i] += Vector2(-1.5, 0)
		if hl.size() >= 2:
			draw_polyline(hl, Color(1, 1, 1, 0.7 * alpha), 1.6, true)

class WallNote extends Node2D:
	## A handwritten note pinned to the wall: the only instructions in the game.
	var font: Font
	var lines := ["Lift the can, hold it", "beside the pot to water.", "Brush the leaves gently.", "The moon ends the day."]
	var w := 230.0
	var h := 150.0
	var size := 24
	func _draw() -> void:
		var paper := PackedVector2Array([Vector2(0, 0), Vector2(w, 6), Vector2(w - 4, h), Vector2(4, h - 5)])
		draw_colored_polygon(PackedVector2Array([Vector2(6, 8), Vector2(w + 6, 14), Vector2(w + 2, h + 8), Vector2(10, h + 3)]), Color(0.2, 0.1, 0.05, 0.18))
		draw_colored_polygon(paper, Color("f2e6c9"))
		draw_circle(Vector2(w * 0.5, 12), 7, Color("9c3b2a"), true, -1.0, true)
		draw_circle(Vector2(w * 0.5 - 2, 10), 2.5, Color(1, 0.8, 0.7, 0.8), true, -1.0, true)
		if font:
			var ink := Color("3d2c1e")
			for i in lines.size():
				draw_string(font, Vector2(16, 48 + i * (size + 4)), lines[i], HORIZONTAL_ALIGNMENT_LEFT, w - 24, size, ink)

class RoomNav extends Node2D:
	## Small marks at the top of the screen: the bench, the hearth, the door,
	## the lane, the river. Tap one to glide there, even while holding something.
	const R := 30.0
	const COUNT := 5
	var current := 0
	var _pulse := 0.0
	var alert := -1             # a room that wants attention (a knock)
	func button_pos(i: int) -> Vector2:
		return Vector2((i - (COUNT - 1) * 0.5) * 86.0, 0)
	func hit(p: Vector2) -> int:
		for i in COUNT:
			if (p - position).distance_to(button_pos(i)) < R + 14.0:
				return i
		return -1
	func _process(delta: float) -> void:
		_pulse += delta
		queue_redraw()
	func _draw() -> void:
		for i in COUNT:
			var c := button_pos(i)
			var sel := i == current
			draw_circle(c, R + 4.0, Color(0.12, 0.1, 0.18, 0.28), true, -1.0, true)
			draw_circle(c, R, Color(0.95, 0.9, 0.78, 0.85 if sel else 0.45), true, -1.0, true)
			var ink := Color(0.25, 0.18, 0.12, 0.95 if sel else 0.6)
			match i:
				0:
					# a sprout
					draw_line(c + Vector2(0, 14), c + Vector2(0, -6), ink, 3.0, true)
					draw_colored_polygon(PackedVector2Array([c + Vector2(0, -4), c + Vector2(-14, -12), c + Vector2(-4, -2)]), ink)
					draw_colored_polygon(PackedVector2Array([c + Vector2(0, 2), c + Vector2(14, -6), c + Vector2(4, 4)]), ink)
				1:
					# a flame: one tall tongue and a smaller one beside it
					for tg in [[Vector2(-2, 0), 1.0, 0.25], [Vector2(7, 4), 0.6, -0.35]]:
						var o: Vector2 = tg[0]
						var k: float = tg[1]
						var lean: float = tg[2]
						var f := PackedVector2Array()
						for kk in 9:
							var a := PI * kk / 8.0
							f.append(c + o + Vector2(-cos(a) * 8.0 * k, 6.0 * k + sin(a) * 7.0 * k))
						f.append(c + o + Vector2(7.0 * k + lean * 6.0, -4.0 * k))
						f.append(c + o + Vector2(lean * 14.0, -19.0 * k))
						f.append(c + o + Vector2(-6.0 * k, -6.0 * k))
						draw_colored_polygon(f, ink)
				2:
					# an arched door
					var d := PackedVector2Array([c + Vector2(-10, 15), c + Vector2(-10, -4)])
					for k in 9:
						var a2 := PI + PI * k / 8.0
						d.append(c + Vector2(cos(a2) * 10.0, -4.0 + sin(a2) * 10.0))
					d.append(c + Vector2(10, 15))
					draw_colored_polygon(d, ink)
					draw_circle(c + Vector2(5, 4), 1.8, Color(0.95, 0.9, 0.78, 0.9), true, -1.0, true)
				3:
					# a hill, a path and a little tree
					var hill := PackedVector2Array()
					for k in 13:
						var a3 := PI + PI * k / 12.0
						hill.append(c + Vector2(cos(a3) * 18.0, 12.0 + sin(a3) * 12.0))
					draw_colored_polygon(hill, Color(ink, ink.a * 0.55))
					draw_line(c + Vector2(-2, 12), c + Vector2(4, 0), Color(0.95, 0.9, 0.78, 0.9), 2.5, true)
					draw_line(c + Vector2(9, 2), c + Vector2(9, -8), ink, 2.5, true)
					draw_circle(c + Vector2(9, -12), 7.0, ink, true, -1.0, true)
				4:
					# running water: three waves, and a willow wand over them
					for row in 3:
						var wv := PackedVector2Array()
						for k in 13:
							var x := -16.0 + 32.0 * k / 12.0
							wv.append(c + Vector2(x, 2.0 + row * 7.0 + sin(k / 12.0 * TAU * 1.5) * 2.6))
						draw_polyline(wv, Color(ink, ink.a * (1.0 - row * 0.22)), 2.4, true)
					var wand := PackedVector2Array()
					for k in 9:
						var u := k / 8.0
						wand.append(c + Vector2(-14.0 + 26.0 * u, -16.0 + 10.0 * u * u))
					draw_polyline(wand, ink, 2.0, true)
					for k in 4:
						var u2 := 0.25 + k * 0.2
						var q := c + Vector2(-14.0 + 26.0 * u2, -16.0 + 10.0 * u2 * u2)
						draw_line(q, q + Vector2(1.5, 5.5), ink, 2.0, true)
			if i == alert:
				var k2 := 0.5 + 0.5 * sin(_pulse * 5.0)
				draw_arc(c, R + 8.0 + k2 * 4.0, 0, TAU, 32, Color(1.0, 0.85, 0.5, 0.5 + 0.4 * k2), 3.0, true)

class SettingsButton extends Node2D:
	## A small round mark by the moon: three pencil lines with a knot on
	## each. Tap it for the few things you can change.
	const R := 26.0
	func hit(p: Vector2) -> bool:
		return p.distance_to(position + Vector2(R, R)) < R + 14.0
	func _draw() -> void:
		var c := Vector2(R, R)
		draw_circle(c, R + 4.0, Color(0.12, 0.1, 0.18, 0.28), true, -1.0, true)
		draw_circle(c, R, Color(0.95, 0.9, 0.78, 0.6), true, -1.0, true)
		var ink := Color(0.25, 0.18, 0.12, 0.8)
		for i in 3:
			var y := -9.0 + i * 9.0
			draw_line(c + Vector2(-12, y), c + Vector2(12, y), ink, 2.2, true)
			var kx := [-5.0, 6.0, -1.0][i] as float
			draw_circle(c + Vector2(kx, y), 3.6, ink, true, -1.0, true)

class SettingsCard extends Node2D:
	## A card of the few settings, written in the same hand as everything
	## else. Tap a line to change it; tap anywhere off the card to close.
	var font: Font
	var vs := Vector2(1920, 1200)
	const W := 620.0
	const H := 470.0
	const ROWS := [["music", "Music"], ["sounds", "Sounds"], ["buzz", "A buzz in the hand"]]
	func rect() -> Rect2:
		return Rect2(vs * 0.5 - Vector2(W, H) * 0.5, Vector2(W, H))
	func row_rect(i: int) -> Rect2:
		var r := rect()
		return Rect2(r.position + Vector2(50, 110 + i * 82), Vector2(W - 100, 70))
	func open(size: Vector2) -> void:
		vs = size
		visible = true
		queue_redraw()
	## Returns true while the card stays open.
	func tap(p: Vector2) -> bool:
		if not rect().has_point(p):
			visible = false
			return false
		for i in ROWS.size():
			if row_rect(i).has_point(p):
				Settings.toggle(ROWS[i][0])
				queue_redraw()
		return true
	func _draw() -> void:
		draw_rect(Rect2(Vector2.ZERO, vs), Color(0.08, 0.06, 0.05, 0.45))
		var r := rect()
		draw_rect(Rect2(r.position + Vector2(10, 12), r.size), Color(0, 0, 0, 0.3))
		draw_rect(r, Color("f0e4c6"))
		draw_rect(r.grow(-12), Color(0.55, 0.42, 0.28, 0.5), false, 2.0)
		if font == null:
			return
		var ink := Color("3d2c1e")
		draw_string(font, r.position + Vector2(50, 78), "In this house:", HORIZONTAL_ALIGNMENT_LEFT, -1, 40, ink)
		for i in ROWS.size():
			var rr := row_rect(i)
			var on := Settings.value(ROWS[i][0])
			# a box, ticked in ink when it is on
			var bx := Rect2(rr.position + Vector2(0, 14), Vector2(40, 40))
			draw_rect(bx, Color(0.98, 0.95, 0.86))
			draw_rect(bx, ink, false, 2.0)
			if on:
				draw_polyline(PackedVector2Array([bx.position + Vector2(7, 21), bx.position + Vector2(17, 32), bx.position + Vector2(36, 4)]), Color(0.2, 0.15, 0.1), 4.0, true)
			draw_string(font, rr.position + Vector2(64, 48), ROWS[i][1], HORIZONTAL_ALIGNMENT_LEFT, -1, 36, ink if on else Color(ink, 0.55))
		draw_string(font, r.position + Vector2(50, H - 40), "Hold the moon a long while to start afresh.", HORIZONTAL_ALIGNMENT_LEFT, W - 100, 24, Color(ink, 0.7))

class Almanac extends Node2D:
	## A paper almanac on a nail by the window: the season's sixteen days,
	## the ones gone by struck through, today ringed, and the fair days
	## marked with the pedlar's little basket. Tap it to take it down and
	## write on it: whatever you mark stays on that season's page.
	var g
	var font: Font
	var marks := {}                  # season page (0, 1, 2...) -> your strokes on it
	var _drawn_day := -1
	var _drawn_n := -1
	const W := 168.0
	const H := 214.0
	static func page_of(day: int) -> int:
		return (maxi(day, 1) - 1) / Seasons.DAYS
	func marks_for(page: int) -> Array:
		if not marks.has(page):
			marks[page] = []
		return marks[page]
	func hit(gp: Vector2) -> bool:
		return Rect2(-W * 0.5 - 10.0, -H * 0.5 - 30.0, W + 20.0, H + 40.0).has_point(to_local(gp))
	func _process(_d: float) -> void:
		if g == null:
			return
		var n: int = marks.get(page_of(g.day), []).size()
		if g.day != _drawn_day or n != _drawn_n:
			_drawn_day = g.day
			_drawn_n = n
			queue_redraw()
	func _draw() -> void:
		if g == null:
			return
		# string and nail
		draw_line(Vector2(-30, -H * 0.5 + 6), Vector2(0, -H * 0.5 - 26), Color(0.4, 0.3, 0.2, 0.8), 1.6, true)
		draw_line(Vector2(30, -H * 0.5 + 6), Vector2(0, -H * 0.5 - 26), Color(0.4, 0.3, 0.2, 0.8), 1.6, true)
		draw_circle(Vector2(0, -H * 0.5 - 26), 4.0, Color(0.3, 0.28, 0.26), true, -1.0, true)
		var r := Rect2(-W * 0.5, -H * 0.5, W, H)
		draw_rect(Rect2(r.position + Vector2(6, 7), r.size), Color(0, 0, 0, 0.22))
		var page := page_of(g.day)
		draw_page(self, r, page, g.day, font)
		Paper.draw_strokes(self, marks.get(page, []), r)
	## One season's page, drawn into r (the wall almanac, or taken down and
	## held up close to write on).
	static func draw_page(ci: CanvasItem, r: Rect2, page: int, today: int, font: Font, alpha := 1.0) -> void:
		var k := r.size.x / W
		var o := r.get_center()
		var ink := Color("3d2c1e", alpha)
		var red := Color("8c2f22", alpha)
		ci.draw_rect(r, Color("eee2c2", alpha))
		ci.draw_rect(r.grow(-5.0 * k), Color(0.55, 0.42, 0.28, 0.45 * alpha), false, 1.4 * k)
		var first: int = page * Seasons.DAYS + 1
		var season: String = Seasons.of_day(first)
		if font:
			var title := season.capitalize()
			var fs := int(30 * k)
			var tw := font.get_string_size(title, HORIZONTAL_ALIGNMENT_LEFT, -1, fs).x
			ci.draw_string(font, o + Vector2(-tw * 0.5, (-H * 0.5 + 34) * k), title, HORIZONTAL_ALIGNMENT_LEFT, -1, fs, ink)
			var yr := "year %d" % (page / 4 + 1)
			var fy := int(18 * k)
			var yw := font.get_string_size(yr, HORIZONTAL_ALIGNMENT_LEFT, -1, fy).x
			ci.draw_string(font, o + Vector2(-yw * 0.5, (H * 0.5 - 10) * k), yr, HORIZONTAL_ALIGNMENT_LEFT, -1, fy, Color(ink, 0.6 * alpha))
		var cw := 34.0
		var x0 := -cw * 2.0
		var y0 := -H * 0.5 + 46.0
		for i in Seasons.DAYS:
			var d := first + i
			var c := o + Vector2(x0 + (i % 4) * cw + cw * 0.5, y0 + (i / 4) * 36.0 + 18.0) * k
			ci.draw_rect(Rect2(c - Vector2(cw * 0.5, 17) * k, Vector2(cw, 34) * k), Color(0.55, 0.42, 0.28, 0.25 * alpha), false, maxf(1.0, k * 0.8))
			if font:
				var lbl := "%d" % (i + 1)
				var fd := int(18 * k)
				var lw := font.get_string_size(lbl, HORIZONTAL_ALIGNMENT_LEFT, -1, fd).x
				ci.draw_string(font, c + Vector2(-lw * 0.5, 6 * k), lbl, HORIZONTAL_ALIGNMENT_LEFT, -1, fd, Color(ink, 0.75 * alpha))
			if d >= 7 and d % 7 == 0:
				# the pedlar's day: a tiny basket in the corner
				var b := c + Vector2(9, -9) * k
				ci.draw_colored_polygon(PackedVector2Array([b + Vector2(-5, -1) * k, b + Vector2(5, -1) * k, b + Vector2(4, 4) * k, b + Vector2(-4, 4) * k]), Color("9a7444", alpha))
				ci.draw_arc(b + Vector2(0, -1) * k, 4.0 * k, PI, TAU, 8, Color("6e4e2c", alpha), 1.2 * k, true)
			if d < today:
				ci.draw_line(c + Vector2(-11, 10) * k, c + Vector2(11, -10) * k, Color(ink, 0.7 * alpha), 2.0 * k, true)
			elif d == today:
				ci.draw_arc(c, 15.0 * k, 0, TAU, 20, red, 2.2 * k, true)


class Nail extends Node2D:
	## An iron nail driven into the stone, for something to hang on.
	func _draw() -> void:
		draw_circle(Vector2(2, 3), 7.0, Color(0, 0, 0, 0.25), true, -1.0, true)
		draw_circle(Vector2.ZERO, 6.0, Color("2b2520"), true, -1.0, true)
		draw_circle(Vector2(-1.8, -1.8), 2.2, Color(0.75, 0.7, 0.62, 0.7), true, -1.0, true)
