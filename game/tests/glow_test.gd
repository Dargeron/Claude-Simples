extends SceneTree
## Night in the hearth room: the candle lights it, and a potion with a virtue
## awake in it glows. The first leaf off a plant you raised glints; a new
## cross coming up is announced once.
var g

func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()

func wait(s: float) -> void:
	await create_timer(s).timeout

func run() -> void:
	await wait(0.8)
	var h: Hearth = g.hearth
	# a living potion in the first bottle
	var b: Bottle = h.bottles[0]
	b.fill({"point": Vector2(-1.4, 1.6), "color": Color(0.6, 0.6, 0.95), "thick": 0.0, "conc": 0.3, "awake": {"sleep": 0.5}, "strengths": {"sleep": 0.5}, "bane": 0.0}, 1.0)
	g.world.position.x = -(h.ox + h.width() - g.vs.x)
	g._clamp_world()
	g.day_t = 0.99
	await wait(4.0)
	print("night ", snappedf(Bottle.night, 0.01), " candle ", snappedf(g.candle_light.energy, 0.01), " bottle light ", b._light != null and b._light.visible)
	root.get_viewport().get_texture().get_image().save_png("/tmp/glow_night.png")
	g.day_t = 0.3
	await wait(3.0)
	print("day: bottle light ", b._light.visible if b._light else false, " candle ", snappedf(g.candle_light.energy, 0.01))
	# first pick glint
	g.world.position.x = 0.0
	await wait(0.5)
	var pl: Plant = g.pots[0].plant
	pl.picked_once = false
	var l = pl._leaves[pl._leaves.size() - 1]
	var lp: Vector2 = pl.get_global_transform_with_canvas() * (l.pos + Vector2(sin(l.ang), -cos(l.ang)) * l.s * 0.5)
	g._down(1, lp)
	await wait(0.7)
	g._up(1, lp)
	print("picked once ", pl.picked_once, " sparkle ", g.sparkle.emitting)
	# a cross coming up
	var x := Genome.make_hybrid("lace", "sage")
	var p2: Plant = g.pots[1].plant
	p2.set_species(x, 0.2, 77)
	g.pots[1].pot.empty = false
	await wait(0.5)
	print("announced ", p2.announced, " says ", g.senses.lines)
	SaveGame.wipe()
	print("GLOW DONE")
	quit()
