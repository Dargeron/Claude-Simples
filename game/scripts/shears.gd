class_name Shears
extends Node2D
## Pruning shears. Drag the blade tip onto a stem and let go to snip.

signal snipped(tip: Vector2)
signal picked_up
signal set_down

var tex_size := Vector2(360, 120)
var tip_px := Vector2(4, 57)
var rest_pos := Vector2.ZERO
var surface: Callable
var held := false
var grab_offset := Vector2.ZERO
var target := Vector2.ZERO
var sprite: Sprite2D
var _snap := 0.0
var _last := Vector2.ZERO

func _ready() -> void:
	sprite = Sprite2D.new()
	sprite.texture = load("res://assets/art/shears.png")
	tex_size = sprite.texture.get_size()
	add_child(sprite)

func tip_global() -> Vector2:
	return to_global(tip_px - tex_size * 0.5)

func hit(p: Vector2) -> bool:
	var lp := to_local(p)
	return Rect2(-tex_size * 0.5 - Vector2(10, 20), tex_size + Vector2(20, 40)).has_point(lp)

func grab(p: Vector2) -> void:
	held = true
	grab_offset = global_position - p
	# lift so the blades sit just above the finger, easy to see
	grab_offset = Vector2(tex_size.x * 0.25 * scale.x, -50)
	target = global_position
	picked_up.emit()

func drag(p: Vector2) -> void:
	target = p + grab_offset

func release() -> void:
	held = false
	_snap = 1.0
	snipped.emit(tip_global())
	if surface.is_valid():
		rest_pos = Vector2(position.x, surface.call(position.x) - 30.0)
	var tw := create_tween().set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	tw.tween_interval(0.18)
	tw.tween_property(self, "position", rest_pos, 0.45)
	tw.tween_callback(func(): set_down.emit())

func _process(delta: float) -> void:
	if held:
		global_position = global_position.lerp(target, clampf(delta * 20.0, 0.0, 1.0))
	var vx := (global_position.x - _last.x) / maxf(delta, 0.001)
	_last = global_position
	_snap = move_toward(_snap, 0.0, delta * 4.0)
	rotation = lerp_angle(rotation, (-0.25 if held else 0.0) + clampf(vx * 0.0004, -0.3, 0.3), clampf(delta * 10.0, 0.0, 1.0))
	sprite.scale = Vector2(1.0 + _snap * 0.06, 1.0 - _snap * 0.18)
