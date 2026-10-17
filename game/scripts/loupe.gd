class_name Loupe
extends Node2D
## E. W.'s brass reading-glass, hanging on a nail by the glasshouse door.
## Hold it by the handle and pass it over a plant: the glass shows it close,
## hairs and spots and the number of petals, as the herbal tells you to look.
## Let go and it goes back on its nail.

const TEX := Vector2(300, 301)
const LENS_C := Vector2(101.4, 101.2)      # middle of the glass, texture px
const LENS_R := 78.3
const GRIP := Vector2(232.0, 232.0)        # where the hand holds the handle
const SCALE := 1.0
const REST_SCALE := 0.7
const ZOOM := 2.6
const HIDE_LAYER := 1 << 9                 # what the lens itself does not see

var g
var sprite: Sprite2D
var lens: Sprite2D
var sub: SubViewport
var cam: Camera2D
var held := false
var rest_pos := Vector2.ZERO
var rest_rot := 0.25
var _target := Vector2.ZERO
var _tw: Tween

func setup(garden) -> void:
	g = garden
	sprite = Sprite2D.new()
	sprite.texture = load("res://assets/art/loupe.png")
	sprite.centered = false
	sprite.position = -GRIP
	add_child(sprite)
	sub = SubViewport.new()
	var d := int(LENS_R * 2.0 * SCALE)
	sub.size = Vector2i(d, d)
	sub.world_2d = g.get_viewport().world_2d
	sub.transparent_bg = false
	sub.render_target_update_mode = SubViewport.UPDATE_DISABLED
	sub.canvas_cull_mask = 0xFFFFFFFF & ~HIDE_LAYER
	add_child(sub)
	cam = Camera2D.new()
	cam.zoom = Vector2.ONE * ZOOM
	cam.anchor_mode = Camera2D.ANCHOR_MODE_DRAG_CENTER
	sub.add_child(cam)
	lens = Sprite2D.new()
	lens.texture = sub.get_texture()
	var mat := ShaderMaterial.new()
	mat.shader = load("res://shaders/lens.gdshader")
	lens.material = mat
	lens.position = LENS_C - GRIP
	lens.scale = Vector2.ONE / SCALE
	lens.visible = false
	add_child(lens)
	for n in [self, sprite, lens]:
		n.visibility_layer = HIDE_LAYER
	scale = Vector2.ONE * REST_SCALE
	rotation = rest_rot

func lens_global() -> Vector2:
	return to_global(LENS_C - GRIP)

func hit(gp: Vector2) -> bool:
	var lp := to_local(gp) + GRIP
	if lp.distance_to(LENS_C) < LENS_R + 26.0:
		return true
	# the handle, roughly a fat line from the rim to the end
	var a := LENS_C + (GRIP - LENS_C).normalized() * LENS_R
	var b := GRIP + (GRIP - LENS_C).normalized() * 40.0
	return Geometry2D.get_closest_point_to_segment(lp, a, b).distance_to(lp) < 34.0

func grab(gp: Vector2) -> void:
	held = true
	z_index = 12
	_target = gp
	lens.visible = true
	sub.render_target_update_mode = SubViewport.UPDATE_ALWAYS
	if _tw:
		_tw.kill()
	_tw = create_tween()
	_tw.tween_property(self, "rotation", 0.0, 0.2)
	_tw.parallel().tween_property(self, "scale", Vector2.ONE * SCALE, 0.2)

func drag(gp: Vector2) -> void:
	_target = gp

func release() -> void:
	held = false
	lens.visible = false
	sub.render_target_update_mode = SubViewport.UPDATE_DISABLED
	if _tw:
		_tw.kill()
	_tw = create_tween().set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	_tw.tween_property(self, "position", rest_pos, 0.45)
	_tw.parallel().tween_property(self, "rotation", rest_rot, 0.35)
	_tw.parallel().tween_property(self, "scale", Vector2.ONE * REST_SCALE, 0.35)
	_tw.tween_callback(func(): z_index = 2)

func _process(delta: float) -> void:
	if not held:
		return
	global_position = global_position.lerp(_target, clampf(delta * 20.0, 0.0, 1.0))
	# the glass looks at whatever is under it
	cam.position = lens_global()
