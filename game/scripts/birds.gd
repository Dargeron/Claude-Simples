class_name Birds
extends Node2D
## A robin and a few sparrows on the lane and the river path, hopping and
## pecking, by day when it isn't raining. In winter only the robin stays.
## A finger close by, or the cat, and they're up and away; they come back
## after a while somewhere else.

const KINDS := ["robin", "sparrow"]
const SCALE := 0.5

var g
var tex := {}
var birds: Array = []        # [{node, kind, state, t, x, y, dir, vy, home_t}]
var _fingers: Array = []
var t := 0.0

func setup(garden) -> void:
	g = garden
	for k in KINDS:
		for p in ["stand", "peck", "fly"]:
			tex[k + "_" + p] = load("res://assets/art/bird_%s_%s.png" % [k, p])

func set_fingers(list: Array) -> void:
	_fingers = list

func active() -> bool:
	return g.weather.today in ["fair", "mist"] and g.day_t > 0.04 and g.day_t < 0.86

func _ground_y(x: float) -> float:
	var ln: Lane = g.river if x >= g.river.ox else g.lane
	return (ln.front_y - 70.0) * ln.s

func _spawn_all() -> void:
	for b in birds:
		b.node.queue_free()
	birds.clear()
	var n := 1 if g.season == "winter" else 4
	for i in n:
		var kind: String = "robin" if i == 0 else "sparrow"
		var sp := Sprite2D.new()
		sp.centered = false
		add_child(sp)
		var b := {"node": sp, "kind": kind, "state": "away", "t": randf_range(0.5, 6.0), "x": 0.0, "y": 0.0, "dir": 1.0, "vy": 0.0, "vx": 0.0}
		birds.append(b)

func _land(b: Dictionary) -> void:
	# somewhere along the path in the lane or by the river, away from the view's edge
	var x0: float = g.lane.ox + 250.0
	var x1: float = g.world_w - 250.0
	b.x = randf_range(x0, x1)
	b.y = _ground_y(b.x)
	b.dir = 1.0 if randf() < 0.5 else -1.0
	b.state = "stand"
	b.t = randf_range(0.6, 2.5)
	_pose(b, "stand")

func _pose(b: Dictionary, p: String) -> void:
	var sp: Sprite2D = b.node
	var tx: Texture2D = tex[b.kind + "_" + p]
	sp.texture = tx
	sp.flip_h = b.dir < 0.0
	sp.scale = Vector2.ONE * SCALE * g.lane.s / 0.893
	sp.position = Vector2(b.x - tx.get_width() * 0.5 * sp.scale.x, b.y - tx.get_height() * sp.scale.y)

func _scare(b: Dictionary, from: Vector2) -> void:
	b.state = "fly"
	b.dir = 1.0 if b.x >= from.x else -1.0
	b.vx = b.dir * randf_range(380.0, 520.0)
	b.vy = randf_range(-420.0, -300.0)
	b.t = 0.0
	_pose(b, "fly")
	if absf(b.x - (-g.world.position.x + g.vs.x * 0.5)) < g.vs.x:
		g._play("rustle1", -20.0, 1.9)

func _process(delta: float) -> void:
	if g == null:
		return
	t += delta
	var on := active()
	visible = on
	if not on:
		if not birds.is_empty():
			for b in birds:
				b.node.queue_free()
			birds.clear()
		return
	if birds.is_empty() or (g.season == "winter") != (birds.size() == 1):
		_spawn_all()
	var cat_p: Vector2 = g.cat.position if g.cat.visible and g.cat.spot == "lane" else Vector2(-99999, 0)
	for b in birds:
		var sp: Sprite2D = b.node
		match b.state:
			"away":
				sp.visible = false
				b.t -= delta
				if b.t <= 0.0:
					_land(b)
					if Vector2(b.x, b.y).distance_to(cat_p) < 400.0:
						b.state = "away"
						b.t = 5.0
					else:
						sp.visible = true
			"stand", "peck", "hop":
				sp.visible = true
				for f in _fingers:
					if f.pos.distance_to(Vector2(b.x, b.y)) < 280.0:
						_scare(b, f.pos)
						break
				if b.state == "fly":
					continue
				if Vector2(b.x, b.y).distance_to(cat_p) < 360.0:
					_scare(b, cat_p)
					continue
				b.t -= delta
				if b.state == "hop":
					b.x += b.vx * delta
					b.vy += 1400.0 * delta
					var hy: float = minf(0.0, b.vy * 0.0 + (b.get("hy", 0.0) + b.vy * delta))
					b.hy = hy if b.t > 0.0 else 0.0
					sp.position = Vector2(b.x - sp.texture.get_width() * 0.5 * sp.scale.x, b.y + b.hy - sp.texture.get_height() * sp.scale.y)
				if b.t <= 0.0:
					var r := randf()
					if r < 0.45:
						b.state = "peck"
						b.t = randf_range(0.25, 0.5)
						_pose(b, "peck")
					elif r < 0.75:
						b.state = "hop"
						if randf() < 0.3:
							b.dir = -b.dir
						b.vx = b.dir * randf_range(80.0, 160.0)
						b.vy = -260.0
						b.hy = 0.0
						b.t = 0.36
						_pose(b, "stand")
					else:
						b.state = "stand"
						b.t = randf_range(0.5, 2.5)
						_pose(b, "stand")
			"fly":
				b.t += delta
				b.x += b.vx * delta
				b.y += b.vy * delta
				b.vy += 120.0 * delta
				# wings beating: the picture squashes and stretches
				var flap := 0.75 + 0.25 * sin(t * 30.0)
				sp.scale = Vector2(1.0, flap) * SCALE * g.lane.s / 0.893
				sp.position = Vector2(b.x - sp.texture.get_width() * 0.5 * sp.scale.x, b.y - sp.texture.get_height() * sp.scale.y)
				if b.y < -200.0 or b.t > 4.0:
					b.state = "away"
					b.t = randf_range(15.0, 40.0)
					sp.visible = false
