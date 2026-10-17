class_name Skimmer
extends Node2D
## E.W.'s brass skimmer, on a hook on the right of the chimney breast. A
## gentle simmer throws the muck in a brew up as a grey scum; draw the
## skimmer slowly across the top and the scum comes away on the dish. Sweep
## it fast and you only stir it back in. Let go and it goes back on its hook,
## flicking what it carried into the fire, or into the scrap pail if you let
## go over it.

signal dipped
signal emptied(into_pail: bool, amount: float)

const TEX := preload("res://assets/art/skimmer.png")
const SCALE := 0.6
const DISH := Vector2(100, 485)       # the middle of the pierced dish, in picture px
const DISH_TOP := 392.0               # where the handle meets the dish
const HOOK := Vector2(100, 4)
const HOLDS := 0.22                   # as much scum as the dish will carry

var held := false
var rest_pos := Vector2.ZERO
var cauldron: Cauldron
var carried := 0.0
var in_brew := false
var vel := Vector2.ZERO
var flat := 0.0                       # 0 hanging .. 1 lying on the brew
var handle: Sprite2D
var dish: Sprite2D
var load_fx: Load
var mat: ShaderMaterial
var _target := Vector2.ZERO
var _grab := Vector2.ZERO
var _last := Vector2.ZERO
var _tw: Tween

func _ready() -> void:
	mat = Dip.material()
	# the origin is the middle of the dish; the handle rises above it
	handle = Sprite2D.new()
	handle.texture = TEX
	handle.centered = false
	handle.region_enabled = true
	handle.region_rect = Rect2(0, 0, TEX.get_width(), DISH_TOP + 2.0)
	handle.position = -DISH
	handle.material = mat
	add_child(handle)
	dish = Sprite2D.new()
	dish.texture = TEX
	dish.centered = false
	dish.region_enabled = true
	dish.region_rect = Rect2(0, DISH_TOP, TEX.get_width(), TEX.get_height() - DISH_TOP)
	dish.material = mat
	add_child(dish)
	load_fx = Load.new()
	load_fx.k = self
	add_child(load_fx)
	_layout_dish()

func setup(c: Cauldron) -> void:
	cauldron = c

func dish_global() -> Vector2:
	return global_position

## Anywhere along the handle or on the dish.
func hit(gp: Vector2) -> bool:
	if not visible:
		return false
	var lp := to_local(gp)
	if Vector2(lp.x, lp.y / maxf(0.35, 1.0 - flat * 0.55)).length() < 115.0:
		return true
	var cp := Geometry2D.get_closest_point_to_segment(lp, HOOK - DISH, Vector2(0, DISH_TOP - DISH.y))
	return cp.distance_to(lp) < 55.0

func grab(gp: Vector2) -> void:
	if _tw:
		_tw.kill()
	held = true
	z_index = 7
	_grab = global_position - gp
	_target = global_position
	_last = global_position

func drag(gp: Vector2) -> void:
	_target = gp + _grab

## Let go: back on the hook, and whatever's on the dish is flicked off.
func release(over_pail: bool) -> void:
	held = false
	if carried > 0.002:
		emptied.emit(over_pail, carried)
	carried = 0.0
	load_fx.queue_redraw()
	go_home()

func go_home() -> void:
	z_index = 2
	if _tw:
		_tw.kill()
	_tw = create_tween().set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_OUT)
	_tw.tween_property(self, "position", rest_pos, 0.4)
	_tw.parallel().tween_property(self, "rotation", 0.0, 0.4)

## Room left on the dish, 0..1.
func room() -> float:
	return clampf(1.0 - carried / HOLDS, 0.0, 1.0)

func _layout_dish() -> void:
	# lying on the brew, the dish is seen nearly edge-on, like the pot's mouth
	var sq := lerpf(1.0, 0.5, flat)
	dish.scale = Vector2(1.0, sq)
	dish.position = Vector2(-DISH.x, (DISH_TOP - DISH.y) * sq)
	# and the handle comes down to meet it
	handle.position = Vector2(-DISH.x, -DISH.y + (DISH.y - DISH_TOP) * (1.0 - sq))
	load_fx.scale = Vector2(1.0, sq)

func _process(delta: float) -> void:
	if held:
		global_position = global_position.lerp(_target, clampf(delta * 22.0, 0.0, 1.0))
		var lean := clampf(-(global_position.x - _last.x) / maxf(delta, 0.001) * 0.0004, -0.3, 0.3)
		rotation = lerp_angle(rotation, lean, clampf(delta * 8.0, 0.0, 1.0))
	vel = vel.lerp((global_position - _last) / maxf(delta, 0.001), 0.5)
	_last = global_position
	if cauldron == null:
		return
	var was := in_brew
	in_brew = held and cauldron.in_liquid(global_position)
	if in_brew and not was:
		dipped.emit()
	Dip.apply(mat, cauldron, held and cauldron.in_opening(global_position))
	var f := move_toward(flat, 1.0 if in_brew else 0.0, delta * 5.0)
	if f != flat:
		flat = f
		_layout_dish()
	if in_brew:
		var got := cauldron.skim(global_position, vel, delta, room())
		if got > 0.0:
			carried += got
			# a little of the brew comes away with it
			cauldron.brew.take(got * 0.15)
			load_fx.queue_redraw()

class Load extends Node2D:
	## What the dish has lifted: grey froth sitting in it.
	var k: Skimmer
	func _draw() -> void:
		var a: float = k.carried
		if a <= 0.002:
			return
		var rng := RandomNumberGenerator.new()
		rng.seed = 7
		var froth := Color("b3a682")
		var full := clampf(a / Skimmer.HOLDS, 0.0, 1.0)
		var n := 4 + int(full * 12.0)
		var spread := 20.0 + 45.0 * full
		for i in n:
			var o := Vector2(rng.randf_range(-1, 1), rng.randf_range(-0.8, 0.8)) * spread
			var r := rng.randf_range(10.0, 22.0)
			draw_circle(o, r, Color(froth, 0.85), true, -1.0, true)
			draw_circle(o + Vector2(-r * 0.3, -r * 0.3), r * 0.4, Color("e4dbc2", 0.5), true, -1.0, true)
