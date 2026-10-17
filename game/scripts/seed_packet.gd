class_name SeedPacket
extends Node2D
## A paper seed packet leaning on the bench. Tap to sow its species.

signal tapped(id: String)

const W := 116.0
const H := 175.0
const TEX := preload("res://assets/art/packet.png")
const TEX_BLUE := preload("res://assets/art/packet_blue.png")
# where the painted papers leave room, as fractions of the packet (from the top)
const OVAL_V := 0.43           # the cream packet's oval, for the sketch
const BAND_V := 0.835          # its banner, for the printed name
const FRAME_V := 0.51          # the blue packet's frame
const BLUE_BAND_V := 0.845

var species_id := "lace"
var seeds := 3
var wild := false             # gathered from the lane: plain paper, your own label
var dodgy := false            # the pedlar's: printed in town, and less to be trusted
var show_label := true        # (in the pedlar's basket the card says what it is)
var base_scale := 1.0
var label: Array = []         # your handwriting, for wild seed
var content := {}             # (the label editor shows a bottle's colour; a packet has none)
var font: Font
var _bounce := 0.0
var _bv := 0.0
var lean := 0.0
var _drawn_seeds := -1
var _drawn_wild := false
var _drawn_dodgy := false

func hit(p: Vector2) -> bool:
	var lp := to_local(p)
	return Rect2(-W * 0.5 - 10, -H - 10, W + 20, H + 20).has_point(lp)

func press() -> void:
	_bv -= 6.0
	tapped.emit(species_id)

func _process(delta: float) -> void:
	_bv += (-_bounce * 120.0 - _bv * 9.0) * delta
	_bounce += _bv * delta
	rotation = lean + _bounce * 0.12
	scale = Vector2.ONE * base_scale * (1.0 + _bounce * 0.05)
	if seeds != _drawn_seeds or wild != _drawn_wild or dodgy != _drawn_dodgy:
		_drawn_seeds = seeds
		_drawn_wild = wild
		_drawn_dodgy = dodgy
		queue_redraw()

func label_rect() -> Rect2:
	if wild:
		return Rect2(-WILD_W * 0.4, -WILD_H * 0.47, WILD_W * 0.8, WILD_W * 0.8 / 1.7)
	return Rect2(-W * 0.42, -H * 0.62, W * 0.84, H * 0.36)

const TEX_WILD := preload("res://assets/art/packet_wild.png")
const WILD_W := 106.0
const WILD_H := 197.0

func _draw_wild() -> void:
	draw_colored_polygon(PackedVector2Array([Vector2(-WILD_W * 0.5 + 6, 0), Vector2(WILD_W * 0.5 + 18, 0), Vector2(WILD_W * 0.5 + 10, 8), Vector2(-WILD_W * 0.5 + 2, 8)]), Color(0.2, 0.1, 0.05, 0.25))
	# a twist of brown paper tied with string
	var tint := Color.WHITE if seeds > 0 else Color(0.82, 0.78, 0.72)
	draw_texture_rect(TEX_WILD, Rect2(-WILD_W * 0.5, -WILD_H, WILD_W, WILD_H), false, tint)
	# your own label, a scrap of paper pasted on the front
	var lr := label_rect()
	draw_rect(Rect2(lr.position + Vector2(2, 3), lr.size), Color(0.25, 0.15, 0.05, 0.25))
	draw_rect(lr, Color("efe3c4"))
	draw_rect(lr, Color(0.55, 0.45, 0.3, 0.6), false, 1.2)
	Paper.draw_strokes(self, label, lr.grow(-2.0))
	# the seeds in the bottom of it, pressing through the paper
	for i in mini(seeds, 9):
		var sx := -WILD_W * 0.3 + (i % 9) * 8.0
		var sy := -10.0 - (i % 2) * 2.0
		draw_colored_polygon(Pot.ellipse(Vector2(sx, sy), 3.6, 2.4, 0.0, TAU, 10), Color(0.3, 0.18, 0.08, 0.4))

func _draw() -> void:
	if wild:
		_draw_wild()
		return
	var g: Dictionary = Genome.SPECIES[species_id]
	# shadow, then the painted paper (greyer once it's empty)
	draw_colored_polygon(PackedVector2Array([Vector2(-W * 0.5 + 6, 0), Vector2(W * 0.5 + 18, 0), Vector2(W * 0.5 + 10, 8), Vector2(-W * 0.5 + 2, 8)]), Color(0.2, 0.1, 0.05, 0.25))
	var tint := Color.WHITE if seeds > 0 else Color(0.84, 0.8, 0.74)
	draw_texture_rect(TEX_BLUE if dodgy else TEX, Rect2(-W * 0.5, -H, W, H), false, tint)
	# a little sketch of the flower in the oval, in the species colour
	var c := Vector2(0, -H * (1.0 - (FRAME_V if dodgy else OVAL_V)))
	draw_set_transform(c, 0.0, Vector2.ONE * (1.05 if dodgy else 0.95))
	_draw_sketch(g)
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
	var ink := Color("4a3424") if not dodgy else Color("1e2c4a")
	if font and show_label:
		var label: String = g.label
		# printed small to fit the banner
		var room := W * (0.7 if not dodgy else 0.74)
		var fs := 24
		while fs > 15 and font.get_string_size(label, HORIZONTAL_ALIGNMENT_CENTER, -1, fs).x > room:
			fs -= 1
		var sz := font.get_string_size(label, HORIZONTAL_ALIGNMENT_CENTER, -1, fs)
		var by := -H * (1.0 - (BLUE_BAND_V if dodgy else BAND_V))
		draw_string(font, Vector2(-sz.x * 0.5, by + fs * 0.32), label, HORIZONTAL_ALIGNMENT_LEFT, -1, fs, ink)
	# what's left inside, shaken to the bottom: seen through the thin paper
	for i in mini(seeds, 9):
		var sx := -W * 0.32 + (i % 9) * 10.0
		var sy := -7.0 - (i % 2) * 2.0
		draw_colored_polygon(Pot.ellipse(Vector2(sx, sy), 4.0, 2.6, 0.0, TAU, 10), Color(0.32, 0.2, 0.1, 0.42))

func _draw_sketch(g: Dictionary) -> void:
	var fc: Color = g.flower.color
	var c := Vector2.ZERO
	var ink := Color("4a3424")
	draw_line(c + Vector2(0, 30), c + Vector2(0, -6), Color(g.stem_color), 3.0, true)
	draw_line(c + Vector2(0, 16), c + Vector2(-16, 4), Color(g.leaf_color), 5.0, true)
	draw_line(c + Vector2(0, 10), c + Vector2(15, -2), Color(g.leaf_color), 5.0, true)
	match g.flower.type:
		"daisy":
			for i in 11:
				var a := TAU * i / 11.0
				draw_line(c, c + Vector2(cos(a), sin(a)) * 14.0, fc.darkened(0.05), 4.0, true)
			draw_circle(c, 6.0, Color(g.flower.get("heart", Color("f2c230"))), true, -1.0, true)
		"umbel":
			for i in 7:
				var a := -PI * 0.85 + i * PI * 0.7 / 6.0
				var e := c + Vector2(cos(a), sin(a)) * 22.0 + Vector2(0, 4)
				draw_line(c + Vector2(0, -4), e, ink, 1.0, true)
				draw_circle(e, 4.5, fc.darkened(0.05), true, -1.0, true)
				draw_circle(e, 4.5, ink, false, 1.0, true)
		"spike":
			for i in 6:
				draw_circle(c + Vector2((i % 2) * 6 - 3, -8 - i * 6), 5.0 - i * 0.4, fc, true, -1.0, true)
		"tube":
			for i in 5:
				var a := -0.9 + i * 0.45
				var d := Vector2(sin(a), -cos(a))
				draw_line(c + d * 4.0, c + d * 20.0, fc, 5.0, true)
				draw_circle(c + d * 21.0, 3.5, Color(g.flower.get("lip", fc)), true, -1.0, true)
		"cup":
			for k in 3:
				var a := (k - 1) * 0.35
				var d := Vector2(sin(a), -cos(a))
				var sd := Vector2(-d.y, d.x)
				draw_colored_polygon(PackedVector2Array([c, c + d * 10.0 + sd * 6.0, c + d * 22.0, c + d * 10.0 - sd * 6.0]), fc)
			if g.flower.has("threads"):
				for k in 3:
					draw_line(c + Vector2(0, -8), c + Vector2((k - 1) * 6.0, -26.0), Color(g.flower.threads), 2.0, true)
		"bell":
			for sd in [-1, 1]:
				var p := c + Vector2(sd * 12, 4)
				draw_colored_polygon(PackedVector2Array([p + Vector2(-7, -8), p + Vector2(7, -8), p + Vector2(10, 8), p + Vector2(-10, 8)]), fc)
