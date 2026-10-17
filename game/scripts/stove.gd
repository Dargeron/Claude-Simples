class_name Stove
extends Node2D
## A little iron stove on the glasshouse floor, under the end of the bench.
## In winter, on a clear or snowy night, the frost gets in through the glass
## and blackens the tender plants. Carry a log from the pile and drop it in
## at dusk: banked up, it burns till morning. Lit early in the day, it is
## out again by evening.

const TEX := Vector2(240, 415)
const GRILLE := Vector2(86, 222)       # middle of the grille, texture px
const SCALE := 0.48
const BURN := 0.35                     # how long a log lasts, in days
const BANKED_FROM := 0.6               # lit after this, it lasts the night

var g
var sprite: Sprite2D
var glow: Sprite2D
var light: Node2D
var lit := false
var lit_at := 0.0
var t := 0.0
var on_screen := true
var _crackle_t := 3.0

func _ready() -> void:
	sprite = Sprite2D.new()
	sprite.texture = load("res://assets/art/stove.png")
	sprite.centered = false
	sprite.position = Vector2(-TEX.x * 0.5, -TEX.y)
	add_child(sprite)
	glow = Sprite2D.new()
	glow.texture = load("res://assets/art/stove_glow.png")
	glow.centered = false
	glow.position = sprite.position
	var add := CanvasItemMaterial.new()
	add.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	glow.material = add
	glow.modulate = Color(1.0, 0.55, 0.18, 0.0)
	add_child(glow)
	light = Light.new()
	light.s = self
	light.material = add
	light.show_behind_parent = true
	add_child(light)
	scale = Vector2.ONE * SCALE

## Is it giving out heat now?
func burning() -> bool:
	if not lit or g == null:
		return false
	return lit_at >= BANKED_FROM or g.day_t - lit_at < BURN

## Banked up for the night: lit at dusk or later, so it lasts till morning.
func banked() -> bool:
	return lit and lit_at >= BANKED_FROM

## A log dropped over it: in it goes, and it catches.
func catches(gp: Vector2) -> bool:
	var lp := to_local(gp)
	return absf(lp.x) < TEX.x * 0.7 and lp.y > -TEX.y * 1.6 and lp.y < 20.0

func add_log() -> void:
	lit = true
	lit_at = g.day_t if g else 0.0

## Morning: whatever was in it has burnt out.
func dawn() -> void:
	lit = false

func to_save() -> Dictionary:
	return {"lit": lit, "lit_at": lit_at}

func restore(d: Dictionary) -> void:
	lit = d.get("lit", false)
	lit_at = d.get("lit_at", 0.0)

func _process(delta: float) -> void:
	t += delta
	var b := burning()
	if lit and not b:
		lit = false
	var k := 0.0
	if b:
		k = 0.75 + 0.25 * sin(t * 7.0) * sin(t * 2.3 + 1.0)
	glow.modulate.a = move_toward(glow.modulate.a, k, delta * 3.0)
	light.visible = glow.modulate.a > 0.01
	if light.visible and on_screen:
		light.queue_redraw()
	if b and on_screen:
		_crackle_t -= delta
		if _crackle_t <= 0.0:
			_crackle_t = randf_range(2.0, 6.0)
			g._play("crackle%d" % (randi() % 3 + 1), -24.0, randf_range(1.1, 1.4))

class Light extends Node2D:
	## A warm pool on the floor and the bench legs while it burns.
	var s
	func _draw() -> void:
		var a: float = s.glow.modulate.a
		if a <= 0.01:
			return
		var c := Vector2(0, -60)
		for i in 6:
			var r := 140.0 + i * 70.0
			var pts := PackedVector2Array()
			for k in 24:
				var an := TAU * k / 24.0
				pts.append(c + Vector2(cos(an) * r * 1.6, sin(an) * r * 0.55))
			draw_colored_polygon(pts, Color(1.0, 0.55, 0.2, 0.05 * a))
