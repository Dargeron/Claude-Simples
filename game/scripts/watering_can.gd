class_name WateringCan
extends Node2D
## Drag it anywhere. Held still over the pot it tilts and pours.

signal picked_up
signal set_down
signal pour_started
signal pour_stopped

const TEX_SIZE := Vector2(520, 393)
const SPOUT_PX := Vector2(4, 86)        # spout tip in the texture (from the cutout script)
const POUR_TILT := -0.78

var rest_pos := Vector2.ZERO
var surface: Callable            # put it down wherever you let go
var held := false
var touch_index := -1
var grab_offset := Vector2.ZERO
var target := Vector2.ZERO
var tilt := 0.0
var swing := 0.0
var swing_v := 0.0
var want_pour := false
var pouring := false
var sprite: Sprite2D
var _vel := Vector2.ZERO
var _last := Vector2.ZERO
var _returning := false

func _ready() -> void:
	sprite = Sprite2D.new()
	sprite.texture = load("res://assets/art/watering_can.png")
	add_child(sprite)

func local_spout() -> Vector2:
	return SPOUT_PX - TEX_SIZE * 0.5

func spout_global() -> Vector2:
	return to_global(local_spout())

func spout_dir() -> Vector2:
	# along the spout, from its root towards the tip, in world space
	var root := Vector2(-190, -92)
	return (to_global(local_spout()) - to_global(root)).normalized()

## Where the spout would be, and which way it would point, at a given tilt.
func predict(at_tilt: float) -> Array:
	var xf := Transform2D(at_tilt, global_scale, 0.0, global_position)
	var tip: Vector2 = xf * local_spout()
	var root: Vector2 = xf * Vector2(-190, -92)
	return [tip, (tip - root).normalized()]

func hit(p: Vector2) -> bool:
	var lp := to_local(p)
	return Rect2(-TEX_SIZE * 0.5 + Vector2(20, 10), TEX_SIZE - Vector2(30, 10)).has_point(lp)

func grab(p: Vector2, index: int) -> void:
	held = true
	_returning = false
	touch_index = index
	grab_offset = global_position - p
	target = global_position
	_last = global_position
	picked_up.emit()

func drag(p: Vector2) -> void:
	target = p + grab_offset

func release() -> void:
	held = false
	touch_index = -1
	want_pour = false
	_returning = true
	if surface.is_valid():
		rest_pos = Vector2(position.x, surface.call(position.x) - TEX_SIZE.y * 0.5 * scale.y + 6.0)
	var tw := create_tween().set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	tw.tween_property(self, "position", rest_pos, 0.45)
	tw.tween_callback(func():
		_returning = false
		swing_v += 2.5
		set_down.emit())

func _process(delta_in: float) -> void:
	var delta := minf(delta_in, 1.0 / 30.0)
	if held:
		global_position = global_position.lerp(target, clampf(delta * 18.0, 0.0, 1.0))
	_vel = (global_position - _last) / maxf(delta, 0.001)
	_last = global_position
	# pendulum swing from horizontal motion
	swing_v += (-_vel.x * 0.00055 - swing * 30.0 - swing_v * 6.0) * delta * (1.0 if held else 0.6)
	swing += swing_v * delta
	var want := POUR_TILT if want_pour else 0.0
	tilt = lerpf(tilt, want, clampf(delta * (5.0 if want_pour else 7.0), 0.0, 1.0))
	rotation = tilt + swing * (0.6 if held else 0.3)
	var p := tilt < POUR_TILT * 0.6
	if p != pouring:
		pouring = p
		if p:
			pour_started.emit()
		else:
			pour_stopped.emit()
