class_name Bees
extends Node2D
## The bees from the old skep by the cottage door, working the lane on fair
## days in spring and summer: out to a flower, a while on it, home again. You
## hear them near the skep. Overnight what they carried sets seed in the
## wild plants, and not always the seed you'd expect (see garden.gd).

const N := 7
const SKEP_AT := Vector2(585, 1000)      # in lane background pixels: the stool's feet
const ENTRANCE := Vector2(0, -126)      # from the skep's feet, at its scale

var g
var bees: Array = []          # [{p, target, state, t, ph}]
var t := 0.0
var player: AudioStreamPlayer

func setup(garden) -> void:
	g = garden
	player = AudioStreamPlayer.new()
	var st: AudioStreamOggVorbis = load("res://assets/audio/bees_loop.ogg")
	st.loop = true
	player.stream = st
	player.volume_db = -80.0
	add_child(player)
	player.play()

func active() -> bool:
	return g.season in ["spring", "summer"] and g.weather.today == "fair" and g.day_t > 0.12 and g.day_t < 0.82 and not g.sleeping

func home() -> Vector2:
	return g.skep.position + ENTRANCE * g.skep.scale.y

## An open flower out in the lane near the skep, or the way home.
func _flower() -> Vector2:
	var spots: Array = []
	for pl in g.lane.plants():
		var p: Plant = pl
		if p.alive and p.on_screen and not p._flowers.is_empty() and absf(p.global_position.x - home().x) < 1600.0:
			var f = p._flowers[randi() % p._flowers.size()]
			spots.append(g.world.to_local(p.to_global(f.pos)))
	if spots.is_empty():
		return home() + Vector2(randf_range(-300, 300), randf_range(-260, -60))
	return spots[randi() % spots.size()]

func _process(delta: float) -> void:
	if g == null or g.skep == null:
		return
	var on := active()
	# the hum, loudest by the skep
	var cx: float = -g.world.position.x + g.vs.x * 0.5
	var d := absf(cx - home().x)
	var k := clampf(1.0 - d / 1700.0, 0.0, 1.0)
	Snd.set_vol(player, linear_to_db(maxf(0.0001, k * k)) - 16.0 if on and k > 0.02 and not g.in_cellar else -80.0)
	visible = on and k > 0.0
	if not on:
		if not bees.is_empty():
			bees.clear()
			queue_redraw()
		return
	if bees.is_empty():
		for i in N:
			bees.append({"p": home(), "target": _flower(), "state": "out", "t": randf_range(0.0, 3.0), "ph": randf() * TAU})
	t += delta
	if not visible:
		return
	for b in bees:
		match b.state:
			"out", "back":
				var to: Vector2 = b.target - b.p
				var dist := to.length()
				var v := to.normalized() * minf(240.0, dist * 2.0) if dist > 1.0 else Vector2.ZERO
				v += Vector2(sin(t * 7.0 + b.ph) * 60.0, cos(t * 9.0 + b.ph) * 50.0)
				b.p += v * delta
				if dist < 14.0:
					if b.state == "out":
						b.state = "on"
						b.t = randf_range(1.5, 4.0)
					else:
						b.state = "in"
						b.t = randf_range(0.5, 2.5)
			"on":
				b.p = b.target + Vector2(sin(t * 3.0 + b.ph) * 3.0, 0)
				b.t -= delta
				if b.t <= 0.0:
					if randf() < 0.5:
						b.target = _flower()
						b.state = "out"
					else:
						b.target = home()
						b.state = "back"
			"in":
				b.p = home()
				b.t -= delta
				if b.t <= 0.0:
					b.target = _flower()
					b.state = "out"
	queue_redraw()

func _draw() -> void:
	for b in bees:
		if b.state == "in":
			continue
		var p: Vector2 = b.p
		var flap := 0.5 + 0.5 * sin(t * 60.0 + b.ph)
		draw_colored_polygon(Pot.ellipse(p + Vector2(0, -3), 4.0, 2.0 + flap * 2.0, 0.0, TAU, 8), Color(1, 1, 1, 0.45))
		draw_colored_polygon(Pot.ellipse(p, 4.2, 2.8, 0.0, TAU, 10), Color("d9a227"))
		draw_line(p + Vector2(-1.2, -2.6), p + Vector2(-1.2, 2.6), Color("2a1e10"), 1.3, true)
		draw_line(p + Vector2(1.4, -2.4), p + Vector2(1.4, 2.4), Color("2a1e10"), 1.3, true)
		draw_circle(p + Vector2(4.2, 0), 1.6, Color("2a1e10"), true, -1.0, true)
