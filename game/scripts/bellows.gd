class_name Bellows
extends Node2D
## Leather bellows lying on the hearth, nozzle to the fire. Press the top
## handle down to squeeze a puff of air into the coals; let go and it breathes
## back open.

signal puffed(strength: float)
signal filled

const OPEN := 0.36
const L := 300.0              # hinge (nozzle end) to the end of the handles

var angle := OPEN
var held := false
var _grab_y := 0.0
var _grab_angle := 0.0
var _prev_angle := OPEN
var _puff_acc := 0.0
var t := 0.0
var sprite: Sprite2D
const TEX := Vector2(520, 177)

func _ready() -> void:
	sprite = Sprite2D.new()
	sprite.texture = load("res://assets/art/bellows.png")
	sprite.centered = true
	add_child(sprite)

func hinge() -> Vector2:
	return Vector2(L * 0.5, 0)

func nozzle_tip() -> Vector2:
	return to_global(Vector2(TEX.x * 0.5, 0))

func hit(p: Vector2) -> bool:
	var lp := to_local(p)
	return Rect2(-TEX * 0.5 - Vector2(10, 40), TEX + Vector2(20, 60)).has_point(lp)

func grab(p: Vector2) -> void:
	held = true
	_grab_y = p.y
	_grab_angle = angle

func drag(p: Vector2) -> void:
	var dy := (p.y - _grab_y) / maxf(global_scale.y, 0.01)
	angle = clampf(_grab_angle - dy / (L * 0.85), 0.02, OPEN)

func release() -> void:
	held = false

func _process(delta: float) -> void:
	t += delta
	if not held:
		var before := angle
		angle = move_toward(angle, OPEN, delta * 0.45)
		if before < OPEN and angle >= OPEN:
			filled.emit()
	var closing := _prev_angle - angle
	if closing > 0.0:
		_puff_acc += closing
		if _puff_acc > 0.025:
			puffed.emit(clampf(_puff_acc / delta * 0.05, 0.1, 1.0) * clampf(_puff_acc * 6.0, 0.2, 1.0))
			_puff_acc = 0.0
	else:
		_puff_acc = 0.0
	_prev_angle = angle
	# squeezed: the upper board comes down onto the lower
	var k := lerpf(0.7, 1.0, angle / OPEN)
	sprite.scale = Vector2(1.0, k)
	sprite.position = Vector2(0, TEX.y * 0.5 * (1.0 - k))

func _draw() -> void:
	# shadow on the hearth
	draw_colored_polygon(Pot.ellipse(Vector2(10, 22), L * 0.8, 14), Color(0, 0, 0, 0.28))
