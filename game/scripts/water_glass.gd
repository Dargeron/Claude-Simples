class_name WaterGlass
extends Node2D
## A tumbler of water on the windowsill, in the light. Drop a leaf in and see
## whether it floats or sinks, and whether in a while the water takes a colour
## from it. Tap the glass to throw it out of the window and fill it again.

const TEX := preload("res://assets/art/tumbler.png")
const INSIDE := [Vector2(1, -20), Vector2(-3, -20), Vector2(-7, -20), Vector2(-13, -21), Vector2(-17, -22), Vector2(-20, -24), Vector2(-22, -25), Vector2(-24, -27), Vector2(-25, -29), Vector2(-26, -32), Vector2(-28, -39), Vector2(-28, -45), Vector2(-29, -50), Vector2(-30, -55), Vector2(-32, -62), Vector2(-33, -69), Vector2(-34, -73), Vector2(-34, -76), Vector2(-34, -80), Vector2(-36, -86), Vector2(-36, -95), Vector2(-37, -98), Vector2(-37, -100), Vector2(-36, -100), Vector2(-36, -100), Vector2(-35, -99), Vector2(-32, -98), Vector2(-22, -95), Vector2(-12, -94), Vector2(-4, -93), Vector2(12, -94), Vector2(22, -95), Vector2(29, -97), Vector2(34, -99), Vector2(37, -100), Vector2(37, -100), Vector2(37, -99), Vector2(36, -92), Vector2(34, -81), Vector2(34, -64), Vector2(33, -59), Vector2(32, -54), Vector2(29, -42), Vector2(28, -33), Vector2(27, -29), Vector2(25, -27), Vector2(23, -25), Vector2(20, -23), Vector2(16, -21), Vector2(10, -20), Vector2(4, -20), Vector2(2, -20)]
const WATER_Y := -86.0           # the water line, a little under the rim
const FLOOR_Y := -26.0           # where a sinking thing comes to rest
const FIT := 46.0                # a herb in the glass is shown no longer than this

var g
var herb: Herb = null
var floats := true
var t := 0.0
var t_in := 0.0                  # how long it's been in
var said := false
var bleed := Color(0.7, 0.8, 0.85, 0.0)
var target := Color(0.7, 0.8, 0.85, 0.0)
var rate := 0.2
var note := ""
var front: Sprite2D
var _y := 0.0                    # the herb's height in the glass
var _x := 0.0
var _rot := 0.0
var _poly := PackedVector2Array()
var _water: Array = []           # the inside below the water line, worked out once
var _drawn_a := -1.0

func setup(garden) -> void:
	g = garden
	for p in INSIDE:
		_poly.append(p)
	var below := PackedVector2Array([Vector2(-60, WATER_Y), Vector2(60, WATER_Y), Vector2(60, 10), Vector2(-60, 10)])
	for poly in Geometry2D.intersect_polygons(_poly, below):
		if poly.size() >= 3 and not Geometry2D.triangulate_polygon(poly).is_empty():
			_water.append(poly)
	front = Sprite2D.new()
	front.texture = TEX
	front.centered = false
	front.position = Vector2(-TEX.get_width() * 0.5, -TEX.get_height())
	front.z_index = 2
	add_child(front)

func hit(gp: Vector2) -> bool:
	var lp := to_local(gp)
	return Rect2(-50, -128, 100, 134).has_point(lp)

## A herb let go over the glass or just above its mouth goes in, if there's
## room (if not, it just falls: it doesn't go on to anything behind).
func catches(gp: Vector2) -> bool:
	var lp := to_local(gp)
	return Rect2(-50, -200, 100, 196).has_point(lp)

func take(h: Herb, quiet := false) -> void:
	herb = h
	h.held = true
	h.resting = false
	h.vel = Vector2.ZERO
	# between the water and the glass in front of it, whatever the herbs' layer
	var layer: int = g.herbs_node.z_index if g and g.get("herbs_node") else 0
	h.z_index = z_index + 1 - layer
	var r := maxf(h.radius(), 1.0)
	h.scale = Vector2.ONE * h.base_scale * clampf(FIT / (r * 2.0), 0.03, 1.0) * scale.x
	var w := Genome.water_of(h.species_id)
	var dried: float = h.prep.get("dried", 0.0)
	var ground: float = h.prep.get("ground", 0.0)
	var chop: float = h.prep.get("chop", 0.0)
	floats = w[0]
	if h.kind == "plant":
		floats = false             # roots and all: down it goes
	elif h.kind == "flower" or dried > 0.5:
		floats = true
	if ground > 0.5:
		floats = false
	# what it gives up, and how fast: cut and ground give theirs quickly, a
	# limp old leaf has little left in it
	var col: Color = w[1]
	var k := clampf(0.8 + chop * 0.2 + ground * 0.3 + dried * 0.1, 0.0, 1.0) * lerpf(0.5, 1.0, h.freshness)
	target = Color(col.r, col.g, col.b, col.a * k)
	if ground > 0.5:
		# powder clouds it, whatever it is
		target = target.lerp(Color(0.62, 0.62, 0.52, maxf(target.a, 0.3)), 0.35)
	rate = 0.07 + chop * 0.12 + ground * 0.5
	var first := "It floats." if floats else "It sinks."
	if ground > 0.5:
		first = "The powder clouds the water, and slowly settles."
	elif dried > 0.5 and floats and h.kind != "plant":
		first = "It floats, light as paper."
	elif h.kind == "plant":
		first = "It sinks, roots first."
	note = first + " " + str(w[2])
	t_in = 0.0
	said = false
	_x = clampf(to_local(h.global_position).x, -14.0, 14.0)
	_y = WATER_Y - 6.0
	_rot = h.rotation
	if not quiet:
		g._play("plop", -10.0, 1.3)
		g._buzz(10)

## Thrown out of the window, and the glass filled again from the jug.
func empty() -> void:
	if herb == null and bleed.a < 0.02:
		return
	if herb != null:
		herb.queue_free()
		herb = null
	var tw := create_tween()
	tw.tween_property(self, "bleed:a", 0.0, 0.5)
	target.a = 0.0
	g._play("splash", -14.0, 1.3)
	g._buzz(12)

## What to keep of it when the game is put away.
func to_save() -> Dictionary:
	return {"bleed": bleed.a, "t_in": t_in, "said": said}

func restore(h: Herb, d: Dictionary) -> void:
	if herb != null and herb != h:
		herb.queue_free()
	take(h, true)
	bleed = Color(target.r, target.g, target.b, minf(float(d.get("bleed", 0.0)), target.a))
	t_in = d.get("t_in", 0.0)
	said = d.get("said", false)
	if not floats and t_in > 2.5:
		_y = FLOOR_Y - 8.0          # long since gone to the bottom

func _process(delta: float) -> void:
	t += delta
	if herb != null:
		if not is_instance_valid(herb):
			herb = null
		else:
			t_in += delta
			bleed = Color(target.r, target.g, target.b, move_toward(bleed.a, target.a, delta * rate))
			if bleed.a < 0.01:
				bleed = Color(target.r, target.g, target.b, bleed.a)
			if floats:
				_y = lerpf(_y, WATER_Y + 2.0 + sin(t * 1.7) * 1.5, clampf(delta * 3.0, 0.0, 1.0))
				_rot = lerp_angle(_rot, PI * 0.5 + sin(t * 1.3) * 0.12, clampf(delta * 2.0, 0.0, 1.0))
			else:
				_y = move_toward(_y, FLOOR_Y - 8.0, delta * 30.0)
				_rot = lerp_angle(_rot, PI * 0.42, clampf(delta * 1.2, 0.0, 1.0))
			herb.global_position = to_global(Vector2(_x, _y))
			herb.rotation = _rot
			if not said and t_in > 3.2:
				said = true
				if g.senses:
					g.senses.say([note], 5.0)
	# redraw only while something's happening in it
	if herb != null or absf(bleed.a - _drawn_a) > 0.001:
		_drawn_a = bleed.a
		queue_redraw()

func _draw() -> void:
	# the water, behind the glass and the thing in it
	var clear := Color(0.78, 0.86, 0.9, 0.22)
	var col := clear.lerp(Color(bleed.r, bleed.g, bleed.b, clampf(0.3 + bleed.a * 1.3, 0.0, 0.92)), clampf(bleed.a * 3.5, 0.0, 1.0))
	for poly in _water:
		draw_colored_polygon(poly, col)
	# the colour comes off it in threads before it fills the glass
	if herb != null and bleed.a > 0.02 and bleed.a < target.a * 0.95:
		for i in 3:
			var a := t * 0.6 + i * 2.1
			var p0 := Vector2(_x + sin(a) * 6.0, _y)
			var p1 := Vector2(_x + sin(a * 1.3) * 16.0, lerpf(_y, FLOOR_Y, 0.6) if floats else _y - 22.0)
			draw_line(p0, p1, Color(target.r, target.g, target.b, target.a * 0.8), 3.0, true)
	draw_line(Vector2(-33, WATER_Y), Vector2(33, WATER_Y), Color(1, 1, 1, 0.35), 2.0, true)
