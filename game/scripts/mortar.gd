class_name Mortar
extends Node2D
## Stone mortar and pestle. Drop herbs in, grind in circles: leaves break,
## then go to a paste you can see. Grind on past that and the paste warms and
## its scent escapes. Carry the mortar to the cauldron to tip the paste in.

signal ground(strength: float)
signal tipped

const TEX := Vector2(600, 464)
const OPEN_C := Vector2(298, 152)
const OPEN_R := Vector2(227, 95)
const PESTLE_TEX := Vector2(300, 242)
const PESTLE_HEAD := Vector2(65, 176)

var bowl: Sprite2D
var pestle: Sprite2D
var contents: Node2D
var paste: Paste
var items: Array = []          # Herbs inside
var grind := 0.0               # 0 whole .. 1 paste .. 1.5 overworked
var pestle_held := false
var pestle_target := Vector2.ZERO
var held := false              # the whole mortar being carried
var resting := true
var vel := Vector2.ZERO
var surface: Callable
var t := 0.0
var _last_head := Vector2.ZERO
var _grind_speed := 0.0

func _ready() -> void:
	var back := Back.new()
	back.m = self
	add_child(back)
	contents = Node2D.new()
	add_child(contents)
	paste = Paste.new()
	paste.m = self
	add_child(paste)
	bowl = Sprite2D.new()
	bowl.texture = load("res://assets/art/mortar.png")
	add_child(bowl)
	pestle = Sprite2D.new()
	pestle.texture = load("res://assets/art/pestle.png")
	pestle.offset = PESTLE_TEX * 0.5 - PESTLE_HEAD
	pestle.z_index = 1
	add_child(pestle)
	_rest_pestle()

func open_center() -> Vector2:
	return OPEN_C - TEX * 0.5

func in_opening(gp: Vector2) -> bool:
	var d := (to_local(gp) - open_center()) / OPEN_R
	return d.length() < 1.0

func catches(gp: Vector2) -> bool:
	var lp := to_local(gp)
	var d := (lp - open_center()) / OPEN_R
	return absf(d.x) < 1.0 and lp.y > open_center().y - OPEN_R.y - 140.0 and lp.y < open_center().y + OPEN_R.y

func body_hit(gp: Vector2) -> bool:
	var lp := to_local(gp)
	return absf(lp.x) < TEX.x * 0.45 and lp.y > open_center().y + OPEN_R.y * 0.6 and lp.y < TEX.y * 0.5

func pestle_hit(gp: Vector2) -> bool:
	var lp := pestle.to_local(gp)
	var a := Vector2.ZERO
	var b := Vector2(283, 20) - PESTLE_HEAD
	var cp := Geometry2D.get_closest_point_to_segment(lp, a, b)
	return cp.distance_to(lp) < 70.0

func _rest_pestle() -> void:
	pestle.position = open_center() + Vector2(OPEN_R.x * 0.35, OPEN_R.y * 0.1)
	pestle.rotation = -0.15

func add(h: Herb) -> void:
	h.get_parent().remove_child(h)
	contents.add_child(h)
	h.held = false
	h.resting = true
	h.in_basket = true
	var big := h.kind in ["sprig", "plant"]
	h.scale = Vector2.ONE * h.base_scale * (0.45 if big else 0.8)
	h.position = open_center() + Vector2(randf_range(-0.4, 0.4) * OPEN_R.x, randf_range(-0.2, 0.3) * OPEN_R.y)
	h.rotation = randf_range(-PI, PI)
	items.append(h)
	# fresh material dilutes how far along the grinding is
	grind *= float(items.size() - 1) / items.size()

func take_all() -> Array:
	var out := items.duplicate()
	items.clear()
	grind = 0.0
	return out

func grab_pestle(gp: Vector2) -> void:
	pestle_held = true
	pestle_target = to_local(gp)
	_last_head = pestle.position

func drag_pestle(gp: Vector2) -> void:
	pestle_target = to_local(gp)

func release_pestle() -> void:
	pestle_held = false
	var tw := create_tween().set_trans(Tween.TRANS_SINE)
	tw.set_parallel(true)
	tw.tween_property(pestle, "position", open_center() + Vector2(OPEN_R.x * 0.35, OPEN_R.y * 0.1), 0.35)
	tw.tween_property(pestle, "rotation", -0.15, 0.35)

func _process(delta: float) -> void:
	t += delta
	if pestle_held:
		var target := pestle_target
		# the head stays inside the bowl
		var d := (target - open_center()) / (OPEN_R * 0.88)
		if d.length() > 1.0:
			target = open_center() + d.normalized() * OPEN_R * 0.88
		pestle.position = pestle.position.lerp(target, clampf(delta * 18.0, 0.0, 1.0))
		pestle.rotation = lerp_angle(pestle.rotation, -0.35 + (pestle.position.x - open_center().x) / OPEN_R.x * 0.25, clampf(delta * 8.0, 0.0, 1.0))
		var moved := pestle.position.distance_to(_last_head)
		_last_head = pestle.position
		_grind_speed = lerpf(_grind_speed, moved / maxf(delta, 0.001), 0.2)
		if not items.is_empty() and moved > 0.5:
			var before := grind
			grind = minf(1.6, grind + moved * 0.0011 / sqrt(float(items.size())))
			for h in items:
				h.prep["ground"] = grind
				h.rotation += moved * 0.002 * (1.0 if h.get_index() % 2 == 0 else -1.0)
				h.position = h.position.lerp(open_center() + Vector2(0, OPEN_R.y * 0.15), moved * 0.001)
			if int(before * 12.0) != int(grind * 12.0):
				ground.emit(clampf(_grind_speed / 900.0, 0.2, 1.0))
	else:
		_grind_speed = lerpf(_grind_speed, 0.0, 0.2)
	for h in items:
		var g := clampf(grind, 0.0, 1.0)
		h.modulate.a = 1.0 - smoothstep(0.3, 0.85, g)
		h.scale = Vector2.ONE * h.base_scale * (0.45 if h.kind in ["sprig", "plant"] else 0.8) * (1.0 - g * 0.4)
	if not held and not resting:
		if surface.is_valid():
			var fy: float = surface.call(position.x) - TEX.y * 0.5 * scale.y
			vel.y += 1800.0 * delta
			position += vel * delta
			if position.y >= fy:
				position.y = fy
				vel = Vector2.ZERO
				resting = true
	paste.queue_redraw()

func paste_color() -> Color:
	var c := Color(0, 0, 0, 0)
	var n := 0.0
	for h in items:
		var lc: Color = h.g.leaf_color
		if h.g.get("tree", false):
			lc = Color("8a6a48")          # bark pounds to a brown meal
		elif h.kind == "flower":
			lc = h.g.flower.color
		c += lc
		n += 1.0
	if n == 0.0:
		return Color("5a6a3a")
	c /= n
	c = c.darkened(0.15 + clampf(grind - 1.0, 0.0, 0.5) * 0.4)
	return c

func speed() -> float:
	return _grind_speed

class Back extends Node2D:
	var m
	func _draw() -> void:
		var oc: Vector2 = m.open_center()
		var r: Vector2 = Mortar.OPEN_R * Vector2(0.99, 0.98)
		draw_colored_polygon(Pot.ellipse(oc, r.x, r.y, 0.0, TAU, 40), Color("6f6a62"))
		draw_colored_polygon(Pot.ellipse(oc + Vector2(0, r.y * 0.25), r.x * 0.85, r.y * 0.7, 0.0, TAU, 40), Color("5a564f"))
		draw_colored_polygon(Pot.ellipse(oc + Vector2(0, r.y * 0.35), r.x * 0.55, r.y * 0.42, 0.0, TAU, 32), Color("4c4842"))

class Paste extends Node2D:
	## The ground matter: crumbs first, then a glossy paste that fills the bottom.
	var m
	func _draw() -> void:
		if m.items.is_empty():
			return
		var g: float = clampf(m.grind, 0.0, 1.6)
		var oc: Vector2 = m.open_center() + Vector2(0, Mortar.OPEN_R.y * 0.3)
		var col: Color = m.paste_color()
		var amount := clampf(0.4 + m.items.size() * 0.12, 0.4, 1.0)
		var k := smoothstep(0.2, 1.0, g)
		if k > 0.0:
			var rx := Mortar.OPEN_R.x * 0.62 * amount * (0.6 + 0.4 * k)
			var ry := Mortar.OPEN_R.y * 0.42 * amount * (0.6 + 0.4 * k)
			draw_colored_polygon(Pot.ellipse(oc, rx, ry, 0.0, TAU, 36), Color(col, k))
			draw_colored_polygon(Pot.ellipse(oc + Vector2(-rx * 0.25, -ry * 0.3), rx * 0.35, ry * 0.18, 0.0, TAU, 20), Color(1, 1, 1, 0.18 * k * (1.0 if g < 1.1 else 0.4)))
		# crumbs while it is breaking up
		var rng := RandomNumberGenerator.new()
		rng.seed = 3
		var crumbs := int(40 * smoothstep(0.05, 0.5, g) * (1.0 - smoothstep(0.9, 1.3, g)) * amount)
		for i in crumbs:
			var p := oc + Vector2(rng.randf_range(-1, 1) * Mortar.OPEN_R.x * 0.55, rng.randf_range(-1, 1) * Mortar.OPEN_R.y * 0.4)
			var cc := col.lightened(rng.randf_range(-0.15, 0.25))
			draw_colored_polygon(Pot.ellipse(p, rng.randf_range(3, 8), rng.randf_range(2, 5), 0.0, TAU, 6), cc)
		# warmed, overworked paste lets its scent go: faint wisps
		if g > 1.05:
			var a := clampf((g - 1.05) * 2.0, 0.0, 0.6)
			for i in 3:
				var x := oc.x + (i - 1) * 40.0
				var pts := PackedVector2Array()
				for kk in 12:
					var u := kk / 11.0
					pts.append(Vector2(x + sin(m.t * 2.0 + u * 5.0 + i) * 10.0 * u, oc.y - 20.0 - u * 140.0))
				draw_polyline(pts, Color(0.9, 0.9, 0.85, a * 0.5), 3.0, true)
