class_name Bottle
extends Node2D
## A glass bottle. Dip it in the cauldron to fill it; hold a full one still
## over a pot and it uncorks and pours. The liquid stays level and sloshes.

signal landed(strength: float)
signal corked
signal uncorked

const SHAPES := ["flask", "vial", "jar"]
## Painted glass, with the inside traced from the painting (tools/glass_cut.py).
static var GLASS := {
	"flask": {"size": Vector2(90, 150), "top": -150.0, "inside_top": -121.0, "inside_bottom": -4.9, "cork": 9,
		"inside": PackedVector2Array([Vector2(5.5, -4.9), Vector2(-5.0, -4.9), Vector2(-11.6, -5.8), Vector2(-17.4, -7.8), Vector2(-22.1, -10.6), Vector2(-31.9, -19.9), Vector2(-35.6, -25.2), Vector2(-38.7, -31.9), Vector2(-40.2, -40.2), Vector2(-39.7, -51.5), Vector2(-37.4, -59.4), Vector2(-33.8, -66.4), Vector2(-25.6, -74.5), Vector2(-14.4, -82.2), Vector2(-10.2, -87.6), Vector2(-8.9, -94.8), Vector2(-8.7, -118.7), Vector2(-8.2, -119.5), Vector2(-7.5, -119.0), Vector2(-5.7, -119.1), Vector2(-4.4, -120.8), Vector2(-2.1, -121.1), Vector2(5.2, -120.8), Vector2(8.1, -119.4), Vector2(8.7, -115.8), Vector2(8.7, -93.4), Vector2(9.5, -88.4), Vector2(11.5, -85.1), Vector2(14.9, -81.8), Vector2(28.1, -72.5), Vector2(32.9, -67.3), Vector2(37.4, -58.9), Vector2(39.8, -49.1), Vector2(39.8, -39.2), Vector2(38.7, -33.1), Vector2(36.1, -26.5), Vector2(32.1, -20.4), Vector2(24.5, -12.8), Vector2(19.0, -8.8), Vector2(13.9, -6.5)]),
		"outline": PackedVector2Array([Vector2(0.9, -0.1), Vector2(-7.2, -0.4), Vector2(-15.1, -1.9), Vector2(-20.0, -3.9), Vector2(-27.9, -8.8), Vector2(-32.9, -13.7), Vector2(-39.7, -22.6), Vector2(-43.5, -30.5), Vector2(-45.3, -39.2), Vector2(-45.0, -49.7), Vector2(-43.6, -56.5), Vector2(-41.8, -61.7), Vector2(-38.7, -67.7), Vector2(-32.0, -76.0), Vector2(-25.4, -81.3), Vector2(-17.2, -86.4), Vector2(-14.3, -89.7), Vector2(-13.3, -91.9), Vector2(-12.3, -103.1), Vector2(-12.0, -134.0), Vector2(-13.2, -138.8), Vector2(-16.5, -142.3), Vector2(-17.0, -144.2), Vector2(-16.1, -146.2), Vector2(-13.6, -148.1), Vector2(-10.0, -149.3), Vector2(-4.5, -150.1), Vector2(3.4, -150.1), Vector2(8.8, -149.4), Vector2(13.7, -147.8), Vector2(16.1, -145.7), Vector2(16.3, -142.6), Vector2(13.5, -140.0), Vector2(12.5, -138.1), Vector2(11.7, -131.4), Vector2(12.2, -99.3), Vector2(13.2, -91.4), Vector2(14.5, -88.9), Vector2(16.7, -86.5), Vector2(24.0, -82.1), Vector2(29.2, -78.1), Vector2(36.6, -70.5), Vector2(42.5, -59.4), Vector2(44.8, -50.7), Vector2(45.1, -46.1), Vector2(44.0, -34.9), Vector2(41.3, -26.5), Vector2(37.7, -19.9), Vector2(31.9, -12.8), Vector2(25.1, -7.0), Vector2(18.5, -3.2), Vector2(11.4, -1.1)])},
	"vial": {"size": Vector2(47, 162), "top": -162.0, "inside_top": -149.3, "inside_bottom": -6.5, "cork": 7,
		"inside": PackedVector2Array([Vector2(5.7, -6.4), Vector2(-4.3, -6.4), Vector2(-9.0, -7.2), Vector2(-15.6, -9.8), Vector2(-18.4, -13.1), Vector2(-18.2, -124.3), Vector2(-15.1, -131.9), Vector2(-7.1, -140.0), Vector2(-5.9, -143.8), Vector2(-5.9, -147.9), Vector2(-4.7, -148.8), Vector2(-1.5, -149.4), Vector2(3.7, -149.2), Vector2(5.9, -147.9), Vector2(6.7, -140.8), Vector2(8.3, -138.4), Vector2(14.3, -133.1), Vector2(16.1, -130.5), Vector2(17.4, -127.1), Vector2(18.2, -121.4), Vector2(18.2, -13.5), Vector2(17.4, -10.9), Vector2(16.2, -9.6), Vector2(11.6, -7.6)]),
		"outline": PackedVector2Array([Vector2(4.1, -0.1), Vector2(-6.8, -0.3), Vector2(-14.8, -2.3), Vector2(-19.7, -4.5), Vector2(-21.6, -6.3), Vector2(-22.8, -9.5), Vector2(-23.4, -54.9), Vector2(-22.8, -68.6), Vector2(-22.8, -98.7), Vector2(-23.4, -111.6), Vector2(-22.8, -128.5), Vector2(-22.0, -131.7), Vector2(-19.8, -135.4), Vector2(-12.4, -141.5), Vector2(-10.1, -144.9), Vector2(-9.5, -148.1), Vector2(-9.7, -152.3), Vector2(-11.8, -153.6), Vector2(-12.9, -155.3), Vector2(-12.7, -158.8), Vector2(-10.2, -160.7), Vector2(-4.3, -162.1), Vector2(5.5, -161.7), Vector2(12.1, -159.4), Vector2(12.9, -157.8), Vector2(12.5, -154.9), Vector2(9.9, -152.9), Vector2(9.3, -151.3), Vector2(9.7, -144.7), Vector2(12.4, -141.3), Vector2(17.9, -137.3), Vector2(20.8, -134.0), Vector2(22.8, -126.9), Vector2(23.2, -72.6), Vector2(22.4, -57.7), Vector2(23.0, -12.1), Vector2(22.4, -9.3), Vector2(22.8, -8.7), Vector2(22.0, -6.5), Vector2(17.2, -2.7), Vector2(9.4, -0.7)])},
	"jar": {"size": Vector2(72, 112), "top": -112.0, "inside_top": -94.5, "inside_bottom": -5.1, "cork": 22,
		"inside": PackedVector2Array([Vector2(0.8, -5.0), Vector2(-8.3, -5.4), Vector2(-17.8, -7.1), Vector2(-24.4, -9.0), Vector2(-27.9, -10.8), Vector2(-29.5, -12.2), Vector2(-31.0, -14.5), Vector2(-31.6, -16.5), Vector2(-32.1, -21.4), Vector2(-32.3, -33.0), Vector2(-32.0, -65.8), Vector2(-31.0, -71.4), Vector2(-29.8, -74.8), Vector2(-27.4, -78.0), Vector2(-22.8, -82.1), Vector2(-20.8, -84.6), Vector2(-19.8, -88.5), Vector2(-19.7, -94.4), Vector2(-10.8, -92.9), Vector2(3.8, -92.3), Vector2(12.1, -93.1), Vector2(19.3, -94.5), Vector2(19.7, -94.2), Vector2(19.4, -89.5), Vector2(20.4, -85.5), Vector2(22.5, -82.7), Vector2(27.3, -78.9), Vector2(29.5, -75.9), Vector2(30.6, -73.6), Vector2(31.6, -66.6), Vector2(32.3, -56.2), Vector2(31.6, -35.4), Vector2(31.6, -18.8), Vector2(31.1, -14.8), Vector2(30.6, -13.8), Vector2(27.8, -11.1), Vector2(19.5, -7.7), Vector2(13.6, -6.3)]),
		"outline": PackedVector2Array([Vector2(5.3, -0.1), Vector2(-9.7, -0.3), Vector2(-23.4, -3.2), Vector2(-27.9, -4.9), Vector2(-32.1, -7.3), Vector2(-34.7, -10.4), Vector2(-35.4, -12.5), Vector2(-35.8, -16.5), Vector2(-36.3, -47.8), Vector2(-36.0, -69.0), Vector2(-35.6, -72.9), Vector2(-33.9, -77.6), Vector2(-32.3, -80.1), Vector2(-29.8, -82.5), Vector2(-24.8, -86.1), Vector2(-23.3, -88.6), Vector2(-23.3, -95.3), Vector2(-26.5, -97.3), Vector2(-27.8, -100.3), Vector2(-28.0, -103.2), Vector2(-27.2, -106.0), Vector2(-25.2, -107.9), Vector2(-23.4, -108.8), Vector2(-11.6, -111.5), Vector2(-2.9, -112.1), Vector2(8.6, -111.8), Vector2(18.6, -110.0), Vector2(23.5, -108.6), Vector2(25.6, -107.4), Vector2(27.1, -105.3), Vector2(27.3, -100.7), Vector2(26.9, -98.8), Vector2(26.2, -97.6), Vector2(25.4, -96.8), Vector2(23.3, -95.6), Vector2(23.0, -90.6), Vector2(23.6, -88.1), Vector2(24.9, -86.1), Vector2(30.1, -82.3), Vector2(31.9, -80.6), Vector2(34.1, -76.8), Vector2(35.4, -73.2), Vector2(36.1, -56.5), Vector2(35.9, -17.1), Vector2(35.4, -11.6), Vector2(34.7, -10.4), Vector2(31.8, -7.5), Vector2(27.4, -4.6), Vector2(26.7, -4.7), Vector2(24.1, -3.4), Vector2(23.2, -3.4), Vector2(23.1, -3.0), Vector2(18.0, -1.8)])},
}

var shape := "flask"
var level := 0.0              # 0..1 of the inside
var content := {}             # brew snapshot, or {} for empty
var label: Array = []         # your handwriting on its paper label
var cork := false
var held := false
var resting := true
var vel := Vector2.ZERO
var floor_y := 99999.0
var surface: Callable
var want_pour := false
var want_dip := false
var dip_tilt := 1.9           # how far it leans to scoop: less for a narrow crock
var mat: ShaderMaterial
var pouring := false
var tilt := 0.0
var _slosh := 0.0
var _slosh_v := 0.0
var _last := Vector2.ZERO
var _vx := 0.0
var _inside: PackedVector2Array
var _outline: PackedVector2Array
var _mouth := Vector2.ZERO
var _bottom := 0.0
var _top := 0.0
var t := 0.0
var _glow_t := 0.0
var _drawn_tilt := 0.0
var _drawn_level := -1.0
var _drawn_cork := false
# a potion with a virtue awake in it gives a little light of its own in the dark
static var night := 0.0
static var light_tex: Texture2D
var _light: PointLight2D

func _ready() -> void:
	mat = Dip.material()
	material = mat
	_build_shape()
	_last = position

var _tex: Texture2D
var _cork_w := 9.0

func _build_shape() -> void:
	var gd: Dictionary = GLASS.get(shape, GLASS.flask)
	_tex = load("res://assets/art/glass_%s.png" % (shape if GLASS.has(shape) else "flask"))
	_outline = gd.outline
	_inside = gd.inside
	_bottom = gd.inside_bottom
	_top = gd.inside_top + 6.0
	_mouth = Vector2(0, gd.top + 6.0)
	_cork_w = gd.cork

func _update_light() -> void:
	var aw: Dictionary = content.get("awake", {}) if not content.is_empty() else {}
	var want := night > 0.05 and level > 0.05 and not aw.is_empty() and light_tex != null
	if not want:
		if _light:
			_light.visible = false
		return
	if _light == null:
		_light = PointLight2D.new()
		_light.texture = light_tex
		_light.blend_mode = Light2D.BLEND_MODE_ADD
		_light.scale = Vector2.ONE * 1.4
		add_child(_light)
	var vcol := Color.WHITE
	for v in aw:
		vcol = Brew.VIRTUES[v][3]
	_light.visible = true
	_light.color = vcol
	_light.position = Vector2(0, (_bottom + _top) * 0.5)
	_light.energy = night * 0.55 * (0.85 + 0.15 * sin(t * 2.0))

func label_rect() -> Rect2:
	match shape:
		"flask":
			return Rect2(-26, -58, 52, 30)
		"vial":
			return Rect2(-16, -84, 32, 26)
		_:
			return Rect2(-28, -64, 56, 34)

func mouth_global() -> Vector2:
	return to_global(_mouth)

func hit(p: Vector2) -> bool:
	var lp := to_local(p)
	return Rect2(Vector2(-60, _mouth.y - 20), Vector2(120, -_mouth.y + 40)).has_point(lp)

func grab(_p: Vector2) -> void:
	held = true
	resting = false
	z_index = 3

func release() -> void:
	held = false
	want_pour = false
	want_dip = false
	z_index = 0
	vel = Vector2(_vx, 0)

func is_full() -> bool:
	return level >= 0.98

func fill(snap: Dictionary, amount: float) -> void:
	if level <= 0.01 or content.is_empty():
		content = snap.duplicate(true)
	else:
		# mixing the same brew: keep the newest reading
		content = snap.duplicate(true)
	level = minf(1.0, level + amount)
	cork = false

func do_cork() -> void:
	if not cork and level > 0.05:
		cork = true
		corked.emit()

## Called each frame while pouring; returns how much left the bottle.
func pour_out(delta: float) -> float:
	if level <= 0.0:
		return 0.0
	var a := minf(level, delta * 0.35)
	level -= a
	if level <= 0.0:
		content = {}
	return a

func liquid_color() -> Color:
	if content.is_empty():
		return Color(0.8, 0.85, 0.9, 0.2)
	return content.color

func _process(delta: float) -> void:
	t += delta
	_update_light()
	_vx = lerpf(_vx, (position.x - _last.x) / maxf(delta, 0.001), 0.3)
	_last = position
	# slosh: the surface lags behind sideways motion
	_slosh_v += (-_vx * 0.0009 - _slosh * 40.0 - _slosh_v * 5.0 + Device.shake * randf_range(-30.0, 30.0)) * delta
	_slosh += _slosh_v * delta
	var want := 0.0
	if want_pour and level > 0.0:
		if cork:
			cork = false
			uncorked.emit()
		want = -2.0
	elif want_dip:
		want = dip_tilt
	tilt = lerpf(tilt, want, clampf(delta * (3.5 if want_pour else 5.0), 0.0, 1.0))
	rotation = tilt + clampf(_vx * 0.0002, -0.15, 0.15) if held else lerp_angle(rotation, 0.0, clampf(delta * 8.0, 0.0, 1.0))
	pouring = want_pour and level > 0.0 and tilt < -1.0 + level * 0.4
	if not held and not resting:
		if surface.is_valid():
			floor_y = surface.call(position.x)
		vel.y += 1800.0 * delta
		position += vel * delta
		if position.y >= floor_y:
			position.y = floor_y
			if absf(vel.y) > 220.0:
				landed.emit(clampf(absf(vel.y) / 1200.0, 0.2, 1.0))
				vel = Vector2(vel.x * 0.3, -vel.y * 0.18)
			else:
				resting = true
				vel = Vector2.ZERO
	elif resting and surface.is_valid() and not held:
		position.y = surface.call(position.x)
	# redraw only while the liquid moves or changes; a living potion's glow
	# pulses slowly, so a few times a second is plenty
	var moving := held or not resting or absf(_slosh) > 0.002 or absf(_slosh_v) > 0.01 or absf(Device.tilt - _drawn_tilt) > 0.01 or level != _drawn_level or cork != _drawn_cork or absf(tilt) > 0.01 or absf(rotation) > 0.001
	_glow_t -= delta
	if moving or (_glow_t <= 0.0 and not content.is_empty() and not content.get("awake", {}).is_empty()):
		_glow_t = 0.15
		_drawn_tilt = Device.tilt
		_drawn_level = level
		_drawn_cork = cork
		queue_redraw()

func _draw() -> void:
	# shadow
	if resting:
		draw_colored_polygon(Pot.ellipse(Vector2(6, 2), _tex.get_width() * 0.45, 6), Color(0, 0, 0, 0.22))
	# the liquid, kept level with the world and tipped by the slosh, behind the glass
	if level > 0.005:
		var col := liquid_color()
		var thick: float = content.get("thick", 0.0)
		col.a = lerpf(0.78, 0.96, thick)
		# muck left in it clouds it, and settles in the bottom of the glass
		var murk: float = content.get("impurity", 0.0) if not content.is_empty() else 0.0
		if murk > 0.06:
			col = Color(col.lerp(Color("8f8262"), clampf(murk * 1.3, 0.0, 0.65)), maxf(col.a, lerpf(0.88, 0.97, clampf(murk, 0.0, 1.0))))
		var h := lerpf(_bottom, _top, level)
		var ang := -rotation + _slosh - asin(Device.tilt) * 0.85
		var center := Vector2(0, h)
		var nrm := Vector2(0, -1).rotated(ang)
		var tang := Vector2(1, 0).rotated(ang)
		var big := 400.0
		var half := PackedVector2Array([center - tang * big, center + tang * big, center + tang * big - nrm * big, center - tang * big - nrm * big])
		for poly in Geometry2D.intersect_polygons(_inside, half):
			if poly.size() >= 3 and not Geometry2D.triangulate_polygon(poly).is_empty():
				draw_colored_polygon(poly, col)
		var surf := Geometry2D.intersect_polyline_with_polygon(PackedVector2Array([center - tang * big, center + tang * big]), _inside)
		for seg in surf:
			draw_polyline(seg, Color(col.lightened(0.4), 0.85), 2.5, true)
		if murk > 0.06:
			var sh := (_bottom - _top) * clampf(murk * 0.3, 0.04, 0.16) * minf(1.0, level * 3.0)
			var band := PackedVector2Array([Vector2(-400, _bottom - sh), Vector2(400, _bottom - sh), Vector2(400, _bottom + 400), Vector2(-400, _bottom + 400)])
			for poly in Geometry2D.intersect_polygons(_inside, band):
				if poly.size() >= 3 and not Geometry2D.triangulate_polygon(poly).is_empty():
					draw_colored_polygon(poly, Color("6b5a3c", 0.92))
			var lees := Geometry2D.intersect_polyline_with_polygon(PackedVector2Array([Vector2(-400, _bottom - sh), Vector2(400, _bottom - sh)]), _inside)
			for seg in lees:
				draw_polyline(seg, Color("a08a62", 0.8), 1.5, true)
		if not content.is_empty() and not content.awake.is_empty():
			# a living potion glows faintly
			var vcol := Color.WHITE
			for v in content.awake:
				vcol = Brew.VIRTUES[v][3]
			var g := 0.5 + 0.5 * sin(t * 2.0)
			draw_circle(Vector2(0, (_bottom + h) * 0.5), 24.0, Color(vcol, 0.12 + 0.08 * g), true, -1.0, true)
	# the painted glass over it
	var ts := _tex.get_size()
	draw_texture(_tex, Vector2(-ts.x * 0.5, -ts.y))
	# the paper label and whatever you wrote on it
	var lr := label_rect()
	draw_rect(Rect2(lr.position + Vector2(2, 2), lr.size), Color(0, 0, 0, 0.15))
	draw_rect(lr, Color("efe3c4"))
	draw_rect(lr, Color(0.55, 0.45, 0.3, 0.6), false, 1.2)
	Paper.draw_strokes(self, label, lr.grow(-2.0))
	if cork:
		var cw := _cork_w
		var c := PackedVector2Array([_mouth + Vector2(-cw, 12), _mouth + Vector2(-cw - 2, -12), _mouth + Vector2(cw + 2, -12), _mouth + Vector2(cw, 12)])
		draw_colored_polygon(c, Color("b98a5a"))
		draw_line(_mouth + Vector2(-cw - 2, -12), _mouth + Vector2(cw + 2, -12), Color("d8ae7c"), 3.0, true)
		for i in int(cw / 2.5):
			draw_circle(_mouth + Vector2(-cw + 3 + i * 5, -4 + (i % 2) * 6), 1.3, Color("8a6038"), true, -1.0, true)
