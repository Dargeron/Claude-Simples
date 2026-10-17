class_name Ladle
extends Node2D
## The wooden ladle. Hold it by the bowl end and move it in the brew to stir;
## let go and it leans back against the rim.

signal picked_up
signal set_down

const BOWL_PX := Vector2(79, 383)
const TEX := Vector2(420, 458)

var held := false
var target := Vector2.ZERO
var rest_pos := Vector2.ZERO
var rest_rot := 0.0
var vel := Vector2.ZERO
var sprite: Sprite2D
var mat: ShaderMaterial
var submerge := 0.0
var _last := Vector2.ZERO
var _returning := false

func _ready() -> void:
	sprite = Sprite2D.new()
	sprite.texture = load("res://assets/art/ladle.png")
	# the node's origin sits at the centre of the bowl
	sprite.offset = TEX * 0.5 - BOWL_PX
	mat = ShaderMaterial.new()
	mat.shader = load("res://shaders/dip.gdshader")
	sprite.material = mat
	add_child(sprite)

func bowl_global() -> Vector2:
	return global_position

func hit(p: Vector2) -> bool:
	# anywhere along the handle or the bowl
	var lp := to_local(p)
	var a := Vector2.ZERO
	var b := Vector2(410, 6) - BOWL_PX
	var cp := Geometry2D.get_closest_point_to_segment(lp, a, b)
	return cp.distance_to(lp) < 70.0

func grab(_p: Vector2) -> void:
	held = true
	_returning = false
	target = global_position
	_last = global_position
	picked_up.emit()

func drag(p: Vector2) -> void:
	target = p

func release() -> void:
	held = false
	_returning = true
	var tw := create_tween().set_parallel(true).set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_IN_OUT)
	tw.tween_property(self, "position", rest_pos, 0.5)
	tw.tween_property(self, "rotation", rest_rot, 0.5)
	tw.chain().tween_callback(func():
		_returning = false
		set_down.emit())

func set_dip(c: Cauldron, inside: bool) -> void:
	Dip.apply(mat, c, inside)

func _process(delta: float) -> void:
	if held:
		global_position = global_position.lerp(target, clampf(delta * 22.0, 0.0, 1.0))
		# the handle trails behind the motion, like a real spoon in a pot
		var lean := clampf(-(global_position.x - _last.x) / maxf(delta, 0.001) * 0.0006, -0.35, 0.35)
		rotation = lerp_angle(rotation, rest_rot * 0.5 + lean, clampf(delta * 8.0, 0.0, 1.0))
	vel = vel.lerp((global_position - _last) / maxf(delta, 0.001), 0.5)
	_last = global_position
