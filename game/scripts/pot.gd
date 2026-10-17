class_name Pot
extends Node2D
## Terracotta pot. Origin is the centre of the rim's top edge.
## Owns the soil moisture; the plant reads it every frame.

signal dripped(pos: Vector2)

const RIM_RX := 128.0
const RIM_RY := 26.0
const RIM_H := 34.0
const BODY_H := 180.0
const BOTTOM_HALF := 86.0
const SOIL_RX := 104.0
const SOIL_RY := 19.0
const SOIL_Y := 10.0

var moisture := 0.75
var empty := false
var dry_rate := 0.005       # per second; a full pot dries in about three minutes
var _drip_t := 0.0
var _clods: Array = []
var _cracks: Array = []
var _speck: Array = []
var lip: Node2D
var _drawn_m := -1.0
var _drawn_empty := false
var compost := 0.0          # dressed with compost from the pail: it fades over the nights
var taint := 0.0            # harm that came with it
var _drawn_c := -1.0
var days := 0               # nights the same plant has stood in this soil
const ROOTBOUND := 14       # and after this many its roots fill the pot

func _ready() -> void:
	var rng := RandomNumberGenerator.new()
	rng.seed = 42
	for i in 70:
		var a := rng.randf() * TAU
		var r := sqrt(rng.randf()) * 0.92
		_clods.append({"p": Vector2(cos(a) * SOIL_RX * r, SOIL_Y + sin(a) * SOIL_RY * r), "r": rng.randf_range(2.0, 5.5), "v": rng.randf_range(-1, 1)})
	for i in 7:
		var p := Vector2(rng.randf_range(-70, 70), SOIL_Y + rng.randf_range(-10, 10))
		var seg := [p]
		for j in 3:
			p += Vector2(rng.randf_range(-22, 22), rng.randf_range(-5, 5))
			seg.append(p)
		_cracks.append(seg)
	for i in 160:
		_speck.append({"p": Vector2(rng.randf_range(-1, 1), rng.randf_range(0, 1)), "r": rng.randf_range(0.8, 2.2), "v": rng.randf_range(-1, 1)})
	lip = Lip.new()
	lip.pot = self
	lip.z_index = 2
	add_child(lip)

func soil_world_y() -> float:
	return global_position.y + SOIL_Y * global_scale.y

func body_hit(p: Vector2) -> bool:
	var lp := to_local(p)
	return lp.y > RIM_H * 0.3 and lp.y < BODY_H + 6.0 and absf(lp.x) < RIM_RX + 6.0

func soil_contains_x(x: float) -> bool:
	return absf(x - global_position.x) < SOIL_RX * global_scale.x * 0.95

func water(amount: float) -> void:
	moisture = minf(1.5, moisture + amount)

func _process(delta: float) -> void:
	moisture = maxf(0.0, moisture - dry_rate * delta * (1.6 if moisture > 1.0 else 1.0))
	if moisture > 1.15:
		_drip_t -= delta * (moisture - 1.0) * 4.0
		if _drip_t <= 0.0:
			_drip_t = 0.6
			dripped.emit(to_global(Vector2(randf_range(-14, 14), BODY_H + 4)))
	if absf(moisture - _drawn_m) > 0.006 or empty != _drawn_empty or absf(compost - _drawn_c) > 0.01:
		_drawn_m = moisture
		_drawn_c = compost
		_drawn_empty = empty
		queue_redraw()
		lip.queue_redraw()

func add_compost(d: Dictionary) -> void:
	var a: float = d.get("amount", 0.0)
	if a <= 0.0:
		return
	taint = (taint * compost + d.get("taint", 0.0) * a) / maxf(compost + a, 0.001)
	compost = minf(1.5, compost + a)

## The compost works into the soil over the nights.
## Roots fill the pot after a long while in the same soil: they come out of
## the hole underneath and over the top of the soil, and the plant stops
## thriving until it's lifted and set in fresh.
func rootbound() -> bool:
	return not empty and days >= ROOTBOUND

## A plant newly set in this pot: fresh soil round it.
func fill() -> void:
	empty = false
	days = 0
	queue_redraw()

func night() -> void:
	if not empty:
		days += 1
		queue_redraw()
	else:
		days = 0
	compost *= 0.8
	taint *= 0.8
	if compost < 0.05:
		compost = 0.0
		taint = 0.0

static func ellipse(c: Vector2, rx: float, ry: float, a0 := 0.0, a1 := TAU, seg := 40) -> PackedVector2Array:
	var p := PackedVector2Array()
	for i in seg + 1:
		var a := lerpf(a0, a1, float(i) / seg)
		p.append(c + Vector2(cos(a) * rx, sin(a) * ry))
	return p

func _body_poly() -> PackedVector2Array:
	var p := PackedVector2Array()
	var top_half := RIM_RX - 14.0
	for i in 11:
		var u := i / 10.0
		var y := lerpf(RIM_H - 6.0, BODY_H, u)
		var w := lerpf(top_half, BOTTOM_HALF, pow(u, 1.15))
		p.append(Vector2(-w, y))
	for i in range(10, -1, -1):
		var u := i / 10.0
		var y := lerpf(RIM_H - 6.0, BODY_H, u)
		var w := lerpf(top_half, BOTTOM_HALF, pow(u, 1.15))
		p.append(Vector2(w, y))
	return p

func _draw() -> void:
	var clay := Color("c8693f")
	var shade := Color("9e4c2b")
	var light := Color("e4925e")
	# cast shadow on the bench (light from the window, upper left)
	draw_colored_polygon(ellipse(Vector2(38, BODY_H + 4), BOTTOM_HALF + 70, 16), Color(0.25, 0.12, 0.05, 0.28))
	# body
	var body := _body_poly()
	draw_colored_polygon(body, clay)
	var sh := PackedVector2Array()
	for i in 11:
		var u := i / 10.0
		var y := lerpf(RIM_H - 6.0, BODY_H, u)
		var w := lerpf(RIM_RX - 14.0, BOTTOM_HALF, pow(u, 1.15))
		sh.append(Vector2(w * 0.18, y))
	for i in range(10, -1, -1):
		var u := i / 10.0
		var y := lerpf(RIM_H - 6.0, BODY_H, u)
		var w := lerpf(RIM_RX - 14.0, BOTTOM_HALF, pow(u, 1.15))
		sh.append(Vector2(w, y))
	draw_colored_polygon(sh, shade)
	var hl := PackedVector2Array()
	for i in 11:
		var u := i / 10.0
		var y := lerpf(RIM_H - 4.0, BODY_H - 6.0, u)
		var w := lerpf(RIM_RX - 14.0, BOTTOM_HALF, pow(u, 1.15))
		hl.append(Vector2(-w * 0.78, y))
	for i in range(10, -1, -1):
		var u := i / 10.0
		var y := lerpf(RIM_H - 4.0, BODY_H - 6.0, u)
		var w := lerpf(RIM_RX - 14.0, BOTTOM_HALF, pow(u, 1.15))
		hl.append(Vector2(-w * 0.55, y))
	draw_colored_polygon(hl, Color(light, 0.55))
	# wet darkening creeping up from the base when overwatered
	if moisture > 1.0:
		var wet := clampf((moisture - 1.0) / 0.5, 0.0, 1.0)
		var top_y := lerpf(BODY_H - 10.0, RIM_H + 20.0, wet)
		var box := PackedVector2Array([Vector2(-300, top_y), Vector2(300, top_y), Vector2(300, BODY_H + 10), Vector2(-300, BODY_H + 10)])
		for wp in Geometry2D.intersect_polygons(body, box):
			if wp.size() >= 3 and not Geometry2D.triangulate_polygon(wp).is_empty():
				draw_colored_polygon(wp, Color(0.35, 0.12, 0.05, 0.25 * wet))
	for s in _speck:
		var y: float = lerpf(RIM_H, BODY_H - 4.0, s.p.y)
		var w := lerpf(RIM_RX - 18.0, BOTTOM_HALF - 4.0, pow(s.p.y, 1.15))
		draw_circle(Vector2(s.p.x * w, y), s.r, Color(0.4, 0.18, 0.08, 0.12) if s.v < 0 else Color(1, 0.85, 0.7, 0.10), true, -1.0, true)
	draw_polyline(body, Color(0.45, 0.2, 0.1, 0.35), 1.5, true)
	# rim, back half and inner wall
	draw_colored_polygon(ellipse(Vector2.ZERO, RIM_RX, RIM_RY), Color("d9804f"))
	draw_colored_polygon(ellipse(Vector2(0, 2), RIM_RX - 14, RIM_RY - 6), Color("7a3a1f"))
	# soil
	var m := clampf(moisture, 0.0, 1.2) / 1.2
	var soil := Color("b88c60").lerp(Color("3c2618"), smoothstep(0.0, 1.0, m))
	draw_colored_polygon(ellipse(Vector2(0, SOIL_Y), SOIL_RX, SOIL_RY), soil)
	for c in _clods:
		var cc := soil.lightened(0.12) if c.v > 0 else soil.darkened(0.18)
		draw_colored_polygon(ellipse(c.p, c.r, c.r * 0.55, 0.0, TAU, 8), cc)
	if compost > 0.05:
		# a dressing of black crumbly compost over the soil
		var ck := clampf(compost, 0.0, 1.0)
		for i in int(46 * ck):
			var c3: Dictionary = _clods[i]
			draw_colored_polygon(ellipse(c3.p, c3.r * 1.3, c3.r * 0.75, 0.0, TAU, 8), Color("2a1d14").lerp(Color("4a3626"), (c3.v + 1.0) * 0.5))
	if rootbound():
		_draw_roots()
	if empty:
		draw_colored_polygon(ellipse(Vector2(0, SOIL_Y + 2), 34, 9), soil.darkened(0.45))
		draw_colored_polygon(ellipse(Vector2(-6, SOIL_Y), 26, 6), soil.darkened(0.25))
	if moisture < 0.2:
		var a := clampf((0.2 - moisture) / 0.2, 0.0, 1.0)
		for seg in _cracks:
			draw_polyline(PackedVector2Array(seg), Color(0.3, 0.18, 0.08, 0.7 * a), 1.5, true)
	if moisture > 0.85:
		var gl := clampf((moisture - 0.85) / 0.4, 0.0, 1.0)
		for i in 12:
			var c2: Dictionary = _clods[i * 5]
			draw_colored_polygon(ellipse(c2.p + Vector2(-1, -1), 2.6, 1.2, 0.0, TAU, 8), Color(1, 1, 1, 0.45 * gl))

## Pale roots: a few coiling over the soil, and more out of the hole at the
## bottom and spreading over the bench. More of them the longer it's left.
func _draw_roots() -> void:
	var k := clampf(0.7 + float(days - ROOTBOUND) / 8.0, 0.7, 1.3)
	var col := Color("e2cfa8")
	var dark := Color("6a4a2e")
	var rng := RandomNumberGenerator.new()
	rng.seed = 7 + get_instance_id() % 1000
	for i in 4 + int(k * 3.0):
		var a := rng.randf_range(0.15, PI - 0.15)
		var c := Vector2(cos(a) * SOIL_RX * 0.75, SOIL_Y + sin(a) * SOIL_RY * 0.7)
		var pts := PackedVector2Array()
		for j in 7:
			var u := j / 6.0
			pts.append(c + Vector2(cos(a + 1.6 + u * 2.4) * 30.0 * k, sin(a + 1.6 + u * 2.4) * 8.0 * k - sin(u * PI) * 3.0))
		draw_polyline(pts, Color(dark, 0.55), 5.0, true)
		draw_polyline(pts, col, 3.0, true)
	for side in [-1.0, 1.0]:
		for i in 2 + int(k * 2.0):
			var p: Vector2 = Vector2(side * rng.randf_range(BOTTOM_HALF * 0.55, BOTTOM_HALF * 0.9), BODY_H - 2.0)
			var pts2 := PackedVector2Array([p])
			var dir: float = side
			for j in 6:
				p += Vector2(dir * rng.randf_range(10.0, 18.0) * k, rng.randf_range(-0.5, 2.0))
				pts2.append(p)
			draw_polyline(pts2, Color(dark, 0.55), 5.5, true)
			draw_polyline(pts2, col.darkened(0.08), 3.4, true)

class Lip extends Node2D:
	var pot: Pot
	func _draw() -> void:
		var band := PackedVector2Array()
		var top := Pot.ellipse(Vector2.ZERO, Pot.RIM_RX, Pot.RIM_RY, 0.0, PI, 30)
		var bot := Pot.ellipse(Vector2(0, Pot.RIM_H), Pot.RIM_RX - 3, Pot.RIM_RY, PI, 0.0, 30)
		band.append_array(top)
		band.append_array(bot)
		draw_colored_polygon(band, Color("d47a48"))
		var shade := PackedVector2Array()
		var top2 := Pot.ellipse(Vector2.ZERO, Pot.RIM_RX, Pot.RIM_RY, 0.0, PI * 0.42, 14)
		var bot2 := Pot.ellipse(Vector2(0, Pot.RIM_H), Pot.RIM_RX - 3, Pot.RIM_RY, PI * 0.42, 0.0, 14)
		shade.append_array(top2)
		shade.append_array(bot2)
		draw_colored_polygon(shade, Color("ad5631"))
		var hi := Pot.ellipse(Vector2(0, 3), Pot.RIM_RX - 2, Pot.RIM_RY - 1, PI * 0.62, PI * 0.95, 14)
		draw_polyline(hi, Color(1, 0.86, 0.66, 0.65), 4.0, true)
		draw_polyline(Pot.ellipse(Vector2.ZERO, Pot.RIM_RX, Pot.RIM_RY, 0.0, PI, 30), Color(0.45, 0.2, 0.1, 0.35), 1.5, true)
		if pot.moisture > 1.1:
			var wet := clampf((pot.moisture - 1.1) / 0.4, 0.0, 1.0)
			draw_colored_polygon(band, Color(0.3, 0.1, 0.04, 0.2 * wet))
