class_name Rack
extends Node2D
## A drying pole hung in the greenhouse window. Hang a sprig or a whole plant
## on a peg and it dries over the following days: stronger, drier, and it
## keeps. Leave it too long in the full sun and it bleaches.

signal hung(h: Herb)

const PEGS := 6
const TEX := Vector2(900, 241)
const PEG_X := [131, 262, 388, 517, 652, 777]
const PEG_Y := 222.0
const ROPES := [72.0, 830.0]
const K := 0.52               # sprite scale
var length := TEX.x * K
var pegs: Array = []          # Herb or null
var sprite: Sprite2D
var t := 0.0

func _ready() -> void:
	pegs.resize(PEGS)
	sprite = Sprite2D.new()
	sprite.texture = load("res://assets/art/rack.png")
	sprite.scale = Vector2.ONE * K
	add_child(sprite)

func peg_pos(i: int) -> Vector2:
	return (Vector2(PEG_X[i], PEG_Y) - TEX * 0.5) * K

func nearest_free(gp: Vector2) -> int:
	var lp := to_local(gp)
	if lp.y < -60.0 or lp.y > 420.0 or absf(lp.x) > length * 0.6:
		return -1
	var best := -1
	var bd := 1e9
	for i in PEGS:
		if pegs[i] == null:
			var d := absf(peg_pos(i).x - lp.x)
			if d < bd:
				bd = d
				best = i
	return best

func hang(h: Herb, i: int) -> void:
	pegs[i] = h
	h.hung = true
	h.held = false
	h.resting = true
	h.in_basket = true
	h.set_meta("peg", i)
	var big := h.kind in ["sprig", "plant"]
	var sc := h.base_scale * (0.8 if big else 1.0)
	# upside down, tied by its cut end to the peg
	var attach := peg_pos(i) + Vector2(0, 28)
	var target := to_global(attach) + h.anchor_local() * sc
	var tw := h.create_tween().set_parallel(true).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	tw.tween_property(h, "rotation", PI, 0.3)
	tw.tween_property(h, "scale", Vector2.ONE * sc, 0.3)
	tw.tween_property(h, "global_position", target, 0.3)
	hung.emit(h)
	queue_redraw()

func unhang(h: Herb) -> void:
	for i in PEGS:
		if pegs[i] == h:
			pegs[i] = null
	h.hung = false
	h.in_basket = false
	queue_redraw()

## Called as time passes (seconds of daylight, or a night's worth at once).
func age(seconds: float, sun_x: float) -> void:
	for i in PEGS:
		var h: Herb = pegs[i]
		if h == null:
			continue
		var d: float = h.prep.get("dried", 0.0)
		h.prep["dried"] = minf(1.0, d + seconds / 420.0)
		# the pegs nearest the glass get the most sun
		var sun := 1.0 - float(i) / (PEGS - 1) * 0.7
		if h.prep.dried >= 1.0:
			h.prep["bleach"] = minf(1.0, h.prep.get("bleach", 0.0) + seconds / 1500.0 * sun)
		h.freshness = maxf(h.freshness, 0.6)
		h.queue_redraw()

func _process(delta: float) -> void:
	t += delta
	for i in PEGS:
		var h: Herb = pegs[i]
		if h and is_instance_valid(h) and h.hung:
			# a gentle sway in the draught
			h.rotation = PI + sin(t * 0.9 + i * 1.3) * 0.04 - asin(Device.tilt) * 0.8
		elif h and (not is_instance_valid(h) or not h.hung):
			pegs[i] = null
			queue_redraw()

func _draw() -> void:
	# ropes on up to the roof beam
	for rx in ROPES:
		var a := (Vector2(rx, 2) - TEX * 0.5) * K
		var b := Vector2(a.x * 0.94, -300.0)
		draw_line(a, b, Color("8a7450"), 4.0, true)
		draw_line(a + Vector2(1.5, 0), b + Vector2(1.5, 0), Color("c4ab7a"), 1.2, true)
	for i in PEGS:
		if pegs[i] != null:
			# twine round the stems
			var p := peg_pos(i)
			draw_line(p + Vector2(0, -4), p + Vector2(0, 30), Color("c8b080"), 2.0, true)
