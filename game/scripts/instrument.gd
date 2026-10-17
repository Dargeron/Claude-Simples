class_name Instrument
extends Node2D
## E.W.'s old instruments, come back to the house from the village: a
## thermometer that stands in the pot, and a hydrometer that floats in it.
## Neither has a number on it. The marks are yours to learn.
##
## Both hang on nails on the chimney breast. Take one down and let it go over
## the pot and it goes in; take it out and let it go anywhere else and it goes
## back on its nail.

signal moved(kind: String, in_pot: bool)

const SCALE := 0.55
# thermometer: the tube, as fractions of the picture
const TUBE_X := 0.49
const TUBE_TOP := 0.17
const TUBE_BOT := 0.83
const BULB_V := 0.86
# hydrometer: where the surface sits on the stem, for how strong the brew is
# [concentration, fraction down the picture]; the bands are painted at about
# 0.23 (blue), 0.30 (yellow) and 0.40 (red)
const FLOAT_AT := [[0.0, 0.12], [0.2, 0.226], [0.45, 0.304], [0.9, 0.40], [1.5, 0.47]]
const THERMO_DIP := 0.80       # how deep the thermometer stands

var kind := "thermometer"
var tex: Texture2D
var owned := false
var held := false
var in_pot := false
var rest_pos := Vector2.ZERO
var cauldron: Cauldron
var reading := 0.0             # what it shows, eased: temperature 0..1, or the surface fraction
var t := 0.0
var _grab := Vector2.ZERO
var _tw: Tween

func setup(k: String, c: Cauldron) -> void:
	kind = k
	cauldron = c
	tex = load("res://assets/art/%s.png" % k)
	reading = 0.0 if k == "thermometer" else 0.12

func size() -> Vector2:
	return tex.get_size() * SCALE

## Origin is the top middle: where it hangs from its nail.
func hit(gp: Vector2) -> bool:
	if not owned or not visible:
		return false
	var lp := to_local(gp)
	var sz := size()
	var bottom := sz.y * (_cut() if in_pot else 1.0)
	return Rect2(-sz.x * 0.5 - 22.0, -16.0, sz.x + 44.0, bottom + 26.0).has_point(lp)

func grab(gp: Vector2) -> void:
	if _tw:
		_tw.kill()
	held = true
	if in_pot:
		in_pot = false
		moved.emit(kind, false)
	_grab = position - get_parent().to_local(gp)
	z_index = 7
	rotation = 0.0

func drag(gp: Vector2) -> void:
	position = get_parent().to_local(gp) + _grab

## Let go: over the pot (and something in it) it goes in, otherwise home.
func release() -> bool:
	held = false
	var foot := to_global(Vector2(0, size().y * 0.85))
	if cauldron.in_opening(foot) or cauldron.in_opening(global_position + Vector2(0, size().y * 0.5)):
		if cauldron.brew.water > 0.12:
			in_pot = true
			z_index = 4
			moved.emit(kind, true)
			return true
	go_home()
	return false

func go_home() -> void:
	in_pot = false
	z_index = 2
	if _tw:
		_tw.kill()
	_tw = create_tween().set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_OUT)
	_tw.tween_property(self, "position", rest_pos, 0.35)
	_tw.parallel().tween_property(self, "rotation", 0.0, 0.35)

## Where it stands in the pot: the thermometer to the left, against the far
## side; the hydrometer drifting a little right of the middle.
func _pot_spot() -> Vector2:
	var lc := cauldron.liquid_center()
	var lr := cauldron.liquid_radii()
	var surf: Vector2
	if kind == "thermometer":
		surf = cauldron.to_global(lc + Vector2(-lr.x * 0.55, -lr.y * 0.35))
	else:
		surf = cauldron.to_global(lc + Vector2(lr.x * (0.3 + sin(t * 0.37) * 0.08), -lr.y * 0.3 + sin(t * 0.5) * lr.y * 0.05))
	var top: Vector2 = get_parent().to_local(surf)
	return top - Vector2(0, size().y * _cut())

## The fraction down the picture where the surface cuts it.
func _cut() -> float:
	return THERMO_DIP if kind == "thermometer" else reading

static func float_at(conc: float) -> float:
	for i in range(1, FLOAT_AT.size()):
		var a: Array = FLOAT_AT[i - 1]
		var b: Array = FLOAT_AT[i]
		if conc <= b[0]:
			return lerpf(a[1], b[1], clampf((conc - a[0]) / (b[0] - a[0]), 0.0, 1.0))
	return FLOAT_AT[FLOAT_AT.size() - 1][1]

func _process(delta: float) -> void:
	visible = owned
	if not owned:
		return
	t += delta
	var b: Brew = cauldron.brew
	if kind == "thermometer":
		var target := b.temp if in_pot else 0.12
		reading = move_toward(reading, target, delta * (0.25 if target > reading else 0.12))
	else:
		var target2 := float_at(b.conc) if in_pot else 0.12
		reading = lerpf(reading, target2, clampf(delta * 1.5, 0.0, 1.0))
	if in_pot and not held:
		if b.water <= 0.06:
			# boiled dry, or tipped out: back on its nail
			go_home()
		else:
			position = _pot_spot()
			rotation = sin(t * 1.3) * 0.03 if kind == "hydrometer" else -0.06
	queue_redraw()

func _draw() -> void:
	var sz := size()
	var cut := _cut() if in_pot else 1.0
	# the part below the surface can't be seen for the brew
	var src := Rect2(0, 0, tex.get_width(), tex.get_height() * cut)
	draw_texture_rect_region(tex, Rect2(-sz.x * 0.5, 0, sz.x, sz.y * cut), src)
	if kind == "thermometer":
		# the silver column, from the bulb up as far as the heat drives it
		var x := -sz.x * 0.5 + sz.x * TUBE_X
		var y0 := sz.y * minf(BULB_V, cut)
		var y1 := sz.y * lerpf(TUBE_BOT, TUBE_TOP, clampf(reading, 0.0, 1.0))
		if y1 < y0:
			draw_line(Vector2(x, y0), Vector2(x, y1), Color(0.78, 0.2, 0.16, 0.95), 2.6, true)
			draw_line(Vector2(x - 0.6, y0), Vector2(x - 0.6, y1), Color(1, 0.75, 0.7, 0.5), 0.8, true)
	if in_pot:
		# a ring where it goes into the brew
		var c: Color = cauldron.brew.color()
		var y := sz.y * cut
		draw_colored_polygon(Pot.ellipse(Vector2(0, y), sz.x * 0.42, 4.0, 0.0, TAU, 14), Color(c.lightened(0.25), 0.8))
		draw_arc(Vector2(0, y), sz.x * 0.42, 0.0, TAU, 16, Color(1, 1, 1, 0.35), 1.2, true)
