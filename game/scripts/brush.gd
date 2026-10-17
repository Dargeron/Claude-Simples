class_name Brush
extends Node2D
## A soft paintbrush for carrying pollen. Touch its tip to one plant's flower
## and it comes away dusted; touch another plant's flower and you have made
## a cross. Seeds set overnight.

signal picked_up
signal set_down
signal dusted(pos: Vector2)

const LEN := 230.0
var rest_pos := Vector2.ZERO
var held := false
var target := Vector2.ZERO
var surface: Callable
var pollen := {}               # {species, color, plant}
var t := 0.0
var _vx := 0.0
var _last := Vector2.ZERO

func tip_global() -> Vector2:
	return to_global(Vector2(-LEN * 0.5, 0))

func hit(p: Vector2) -> bool:
	var lp := to_local(p)
	return absf(lp.x) < LEN * 0.6 and absf(lp.y) < 40.0

func grab(_p: Vector2) -> void:
	held = true
	target = global_position
	picked_up.emit()

func drag(p: Vector2) -> void:
	# held by the handle, the tip reaching ahead of the finger
	target = p + Vector2(LEN * 0.35, 30.0) * global_scale

func release() -> void:
	held = false
	if surface.is_valid():
		rest_pos = Vector2(position.x, surface.call(position.x) - 10.0)
	var tw := create_tween().set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	tw.tween_property(self, "position", rest_pos, 0.4)
	tw.parallel().tween_property(self, "rotation", 0.0, 0.4)
	tw.tween_callback(func(): set_down.emit())

func take(species: String, col: Color, plant: Node) -> void:
	pollen = {"species": species, "color": col, "plant": plant}
	dusted.emit(tip_global())
	queue_redraw()

func clear() -> void:
	pollen = {}
	queue_redraw()

func _process(delta: float) -> void:
	t += delta
	if held:
		global_position = global_position.lerp(target, clampf(delta * 20.0, 0.0, 1.0))
		_vx = lerpf(_vx, (global_position.x - _last.x) / maxf(delta, 0.001), 0.3)
		rotation = lerp_angle(rotation, -0.5 + clampf(_vx * 0.0004, -0.3, 0.3), clampf(delta * 10.0, 0.0, 1.0))
	_last = global_position
	if not pollen.is_empty():
		queue_redraw()

func _draw() -> void:
	var a := Vector2(-LEN * 0.5, 0)
	var b := Vector2(LEN * 0.5, 0)
	if not held:
		draw_line(a + Vector2(6, 10), b + Vector2(6, 10), Color(0, 0, 0, 0.2), 10.0, true)
	# handle, tapering to the ferrule
	draw_colored_polygon(PackedVector2Array([Vector2(-LEN * 0.18, -6), b + Vector2(0, -4), b + Vector2(0, 4), Vector2(-LEN * 0.18, 6)]), Color("7a3a24"))
	draw_line(Vector2(-LEN * 0.18, -3), b + Vector2(0, -2), Color("a85a3a"), 2.0, true)
	draw_circle(b, 4.0, Color("7a3a24"), true, -1.0, true)
	# brass ferrule
	draw_rect(Rect2(Vector2(-LEN * 0.3, -7), Vector2(LEN * 0.12, 14)), Color("b8904a"))
	draw_line(Vector2(-LEN * 0.3, -4), Vector2(-LEN * 0.18, -4), Color("f0d080"), 2.0, true)
	# bristles
	var tuft := PackedVector2Array([Vector2(-LEN * 0.3, -8), Vector2(-LEN * 0.45, -9), a + Vector2(0, -2), a + Vector2(-4, 0), a + Vector2(0, 2), Vector2(-LEN * 0.45, 9), Vector2(-LEN * 0.3, 8)])
	draw_colored_polygon(tuft, Color("d8c8a0"))
	for k in 5:
		var y := -6.0 + k * 3.0
		draw_line(Vector2(-LEN * 0.3, y), a + Vector2(2, y * 0.3), Color("b0a078"), 1.0, true)
	if not pollen.is_empty():
		var pc: Color = pollen.color
		var g := 0.7 + 0.3 * sin(t * 4.0)
		for k in 9:
			var p := a + Vector2(10.0 + (k % 3) * 9.0, -6.0 + (k / 3) * 6.0)
			draw_circle(p, 3.0, Color(pc.lerp(Color(1.0, 0.85, 0.3), 0.5), g), true, -1.0, true)
