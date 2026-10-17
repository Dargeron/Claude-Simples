class_name Device
extends RefCounted
## How the tablet is being held: tilt left/right (-1..1) and a shake impulse.

static var tilt := 0.0
static var shake := 0.0
static var _last := Vector3.ZERO

static func update(delta: float) -> void:
	var a := Input.get_accelerometer()
	if a == Vector3.ZERO:
		tilt = move_toward(tilt, 0.0, delta)
		shake = 0.0
		return
	var tx := clampf(a.x / 9.8, -1.0, 1.0)
	tilt = lerpf(tilt, tx, clampf(delta * 5.0, 0.0, 1.0))
	var jolt := (a - _last).length()
	_last = a
	shake = maxf(shake * pow(0.05, delta), clampf((jolt - 3.0) / 10.0, 0.0, 1.0))
