class_name Butterflies
extends Node2D
## A few butterflies about the lane and the river on fair days in spring
## and summer, going from flower to flower. A finger near one sends it off.
## They do nothing at all but be there.

const KINDS := [
	# [upper wing, lower wing, edge/spots]
	[Color("f4f1e6"), Color("ece8d8"), Color("3a3a3a")],          # a white
	[Color("f6f0dc"), Color("e8e2c8"), Color("e8822a")],          # an orange-tip
	[Color("c0402a"), Color("2c2622"), Color("f4f0e8")],          # a red admiral
	[Color("e9c43c"), Color("e2b830"), Color("6a5420")],          # a brimstone
]

var g
var flies: Array = []        # [{p, v, target, kind, phase, size, rest}]
var t := 0.0
var _fingers: Array = []

func setup(garden) -> void:
	g = garden

func _spawn(n: int) -> void:
	flies.clear()
	var rng := RandomNumberGenerator.new()
	rng.randomize()
	for i in n:
		var p := Vector2(rng.randf_range(g.lane.ox + 300.0, g.world_w - 300.0), rng.randf_range(420.0, 900.0))
		flies.append({"p": p, "v": Vector2.ZERO, "target": p, "kind": rng.randi_range(0, KINDS.size() - 1),
			"phase": rng.randf() * TAU, "size": rng.randf_range(0.8, 1.15), "rest": 0.0, "flee": 0.0})

## Is it butterfly weather?
func active() -> bool:
	return g.season in ["spring", "summer"] and g.weather.today == "fair" and g.day_t > 0.12 and g.day_t < 0.82

## Flowers they might visit: flowering wild plants out of doors.
func _flower_spot(rng_v: float) -> Vector2:
	var spots: Array = []
	for pl in g.lane.plants() + g.river.plants():
		var p: Plant = pl
		if p.alive and p.on_screen and not p._flowers.is_empty():
			var f = p._flowers[int(rng_v * p._flowers.size()) % p._flowers.size()]
			spots.append(g.world.to_local(p.to_global(f.pos)))
	if spots.is_empty():
		return Vector2(-1, -1)
	return spots[int(rng_v * 977.0) % spots.size()]

func set_fingers(list: Array) -> void:
	_fingers = list

func _process(delta: float) -> void:
	if g == null:
		return
	var on := active()
	var cx: float = -g.world.position.x
	var visible_out: bool = cx + g.vs.x > g.lane.ox
	visible = on and visible_out
	if not on:
		if not flies.is_empty():
			flies.clear()
		return
	if flies.is_empty():
		_spawn(5 if g.season == "summer" else 3)
	t += delta
	for f in flies:
		# a finger close by: off it goes, up and away
		for fg in _fingers:
			var fp: Vector2 = fg.pos
			if fp.distance_to(f.p) < 220.0:
				var away: Vector2 = (f.p - fp).normalized()
				if away == Vector2.ZERO:
					away = Vector2.UP
				f.v = (away + Vector2(0, -0.6)).normalized() * 520.0
				f.flee = 1.2
				f.rest = 0.0
				var ft: Vector2 = f.p + away * 600.0 + Vector2(0, -250)
				f.target = Vector2(clampf(ft.x, g.lane.ox + 100.0, g.world_w - 100.0), clampf(ft.y, 160.0, 700.0))
		if f.flee > 0.0:
			f.flee -= delta
			if f.flee <= 0.0:
				f.target = Vector2(-1, -1)
		elif f.rest > 0.0:
			f.rest -= delta
			if f.rest <= 0.0:
				f.target = Vector2(-1, -1)
		elif f.p.distance_to(f.target) < 18.0:
			# settled on a flower a while
			f.rest = randf_range(1.5, 5.0)
			f.v = Vector2.ZERO
		if f.target.x < 0.0:
			var spot := _flower_spot(randf())
			if spot.x < 0.0 or randf() < 0.3:
				spot = Vector2(clampf(f.p.x + randf_range(-500, 500), g.lane.ox + 100.0, g.world_w - 100.0), randf_range(380.0, 880.0))
			f.target = spot
		if f.rest <= 0.0:
			# a wandering, bobbing flight towards wherever it's going
			var to: Vector2 = f.target - f.p
			var want: Vector2 = to.normalized() * minf(220.0, to.length() * 1.5) if to.length() > 1.0 else Vector2.ZERO
			want += Vector2(sin(t * 3.1 + f.phase) * 90.0, cos(t * 4.3 + f.phase) * 70.0)
			f.v = f.v.lerp(want, clampf(delta * (1.5 if f.flee <= 0.0 else 0.3), 0.0, 1.0))
			f.p += f.v * delta
			f.p.y = clampf(f.p.y, 120.0, g.vs.y - 60.0)
	queue_redraw()

func _draw() -> void:
	for f in flies:
		var k: Array = KINDS[f.kind]
		var s: float = 22.0 * f.size
		# wings beat fast in flight, slow and open at rest
		var beat: float = (0.5 + 0.5 * sin(t * 26.0 + f.phase)) if f.rest <= 0.0 else (0.85 + 0.15 * sin(t * 2.0 + f.phase))
		var w: float = s * (0.25 + 0.75 * beat)
		var c: Vector2 = f.p
		var tilt: float = clampf(f.v.x * 0.0015, -0.4, 0.4)
		draw_set_transform(c, tilt, Vector2.ONE)
		for side in [-1.0, 1.0]:
			var up := PackedVector2Array()
			var lo := PackedVector2Array()
			for i in 9:
				var a := PI * i / 8.0
				up.append(Vector2(side * (w * 0.15 + sin(a) * w * 1.1), -cos(a) * s * 0.75 - s * 0.35))
				lo.append(Vector2(side * (w * 0.1 + sin(a) * w * 0.8), -cos(a) * s * 0.5 + s * 0.35))
			draw_colored_polygon(lo, k[1])
			draw_colored_polygon(up, k[0])
			draw_circle(Vector2(side * w * 0.8, -s * 0.75), s * 0.16, k[2], true, -1.0, true)
		draw_line(Vector2(0, -s * 0.7), Vector2(0, s * 0.55), Color("2a2420"), 2.4, true)
		draw_line(Vector2(0, -s * 0.7), Vector2(-4, -s * 1.05), Color("2a2420"), 1.0, true)
		draw_line(Vector2(0, -s * 0.7), Vector2(4, -s * 1.05), Color("2a2420"), 1.0, true)
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
