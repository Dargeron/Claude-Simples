class_name Store
extends Node2D
## A pot of honey or a flagon of spirit on the mantel. Carry it over the
## cauldron and hold it still: it tips and pours, a measure every second or
## so, for as long as you hold it there. Villagers sometimes leave more.

const KINDS := {
	"honey": {"tex": "res://assets/art/honey.png", "scale": 0.34, "col": Color("e0a030"), "rate": 0.6, "tilt": -1.5},
	"spirit": {"tex": "res://assets/art/spirit.png", "scale": 0.28, "col": Color(0.72, 0.86, 0.96), "rate": 0.8, "tilt": -1.9},
}
const MAX := 4.0

var kind := "honey"
var level := 3.0               # measures left
var sprite: Sprite2D
var held := false
var rest_pos := Vector2.ZERO
var target := Vector2.ZERO
var tilt := 0.0
var want_pour := false
var pouring := false
var still := 0.0
var speed := 0.0
var t := 0.0
var _last := Vector2.ZERO
var _b := 0.0

func _ready() -> void:
	sprite = Sprite2D.new()
	sprite.texture = load(KINDS[kind].tex)
	sprite.scale = Vector2.ONE * KINDS[kind].scale
	add_child(sprite)

func size() -> Vector2:
	return sprite.texture.get_size() * KINDS[kind].scale

func mouth_global() -> Vector2:
	return to_global(Vector2(0, -size().y * 0.5))

func hit(gp: Vector2) -> bool:
	var lp := to_local(gp)
	var sz := size()
	return Rect2(-sz * 0.5 - Vector2(16, 16), sz + Vector2(32, 32)).has_point(lp)

func grab(_gp: Vector2) -> void:
	held = true
	target = global_position
	z_index = 6

func drag(gp: Vector2) -> void:
	# held by the body, so the mouth is just above the finger
	target = gp + Vector2(0, -size().y * 0.15) * global_scale.y

func release() -> void:
	held = false
	want_pour = false
	still = 0.0
	var tw := create_tween().set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	tw.tween_property(self, "position", rest_pos, 0.45)
	tw.parallel().tween_property(self, "rotation", 0.0, 0.3)
	tw.tween_callback(func(): z_index = -3)

func bounce() -> void:
	_b = 1.0

func colour() -> Color:
	return KINDS[kind].col

func rate() -> float:
	return KINDS[kind].rate

func _process(delta: float) -> void:
	t += delta
	if held:
		global_position = global_position.lerp(target, clampf(delta * 18.0, 0.0, 1.0))
	speed = lerpf(speed, (global_position - _last).length() / maxf(delta, 0.001), 0.3)
	_last = global_position
	var want: float = KINDS[kind].tilt if (want_pour and level > 0.0) else 0.0
	tilt = lerpf(tilt, want, clampf(delta * 4.0, 0.0, 1.0))
	if held:
		rotation = tilt
	pouring = want_pour and level > 0.0 and tilt < KINDS[kind].tilt * 0.6
	# an empty one looks it: dull, as if nothing catches the light
	sprite.modulate = Color(1, 1, 1) if level > 0.05 else Color(0.72, 0.7, 0.68)
	if _b > 0.0:
		_b = move_toward(_b, 0.0, delta * 3.0)
		sprite.scale = Vector2.ONE * KINDS[kind].scale * (1.0 + sin(_b * PI * 3.0) * 0.06 * _b)
