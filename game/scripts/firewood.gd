class_name Firewood
extends Node2D
## A split log taken from the pile. Drop it on the fire; anywhere else it
## falls and lies where it lands.

signal landed(strength: float)

var held := false
var resting := false
var vel := Vector2.ZERO
var spin := 0.0
var floor_y := 99999.0
var surface: Callable
var seed_v := 0
var _drawn_resting := false
const LEN := 186.0
const R := 33.0
const TEX := preload("res://assets/art/log.png")
const DRAW_W := 200.0         # the painted log, drawn this wide

func _ready() -> void:
	seed_v = randi()

func hit(p: Vector2) -> bool:
	var lp := to_local(p)
	return absf(lp.x) < LEN * 0.55 and absf(lp.y) < R + 26.0

func _process(delta: float) -> void:
	if not held and not resting:
		if surface.is_valid():
			floor_y = surface.call(position.x)
		vel.y += 1800.0 * delta
		position += vel * delta
		rotation += spin * delta
		var low := absf(sin(rotation)) * LEN * 0.5 + R
		if position.y + low >= floor_y:
			position.y = floor_y - low
			if absf(vel.y) > 200.0:
				landed.emit(clampf(absf(vel.y) / 1200.0, 0.2, 1.0))
				vel = Vector2(vel.x * 0.4, -vel.y * 0.2)
				spin *= 0.4
			else:
				resting = true
				vel = Vector2.ZERO
				var tw := create_tween()
				tw.tween_property(self, "rotation", randf_range(-0.06, 0.06), 0.2)
	elif resting and surface.is_valid():
		position.y = surface.call(position.x) - R
	if resting != _drawn_resting:
		_drawn_resting = resting
		queue_redraw()

func _draw() -> void:
	var sz := Vector2(DRAW_W, DRAW_W * TEX.get_height() / TEX.get_width())
	# a soft shadow under it, then the painted log
	if resting:
		draw_colored_polygon(Pot.ellipse(Vector2(6, sz.y * 0.36), sz.x * 0.46, sz.y * 0.16), Color(0, 0, 0, 0.22))
	# a touch dimmer and warmer than the painting, to sit in the firelit room
	draw_texture_rect(TEX, Rect2(-sz * 0.5, sz), false, Color(0.9, 0.85, 0.8))
