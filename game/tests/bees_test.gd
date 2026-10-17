extends SceneTree
## The skep by the cottage door: bees out working the lane on a fair summer
## day, a comb of honey (and not another till next week), and overnight the
## wild flowers set seed from what the bees carried.
var g
var out := "/tmp/beeshots/"

func _initialize():
	SaveGame.wipe()
	DirAccess.make_dir_recursive_absolute(out)
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()

func wait(s: float) -> void:
	await create_timer(s).timeout

func shot(name: String) -> void:
	await process_frame
	await process_frame
	root.get_viewport().get_texture().get_image().save_png(out + name + ".png")
	print("shot ", name)

func seeds_out_there() -> int:
	var n := 0
	for pl in g.lane.plants() + g.river.plants():
		for nd in pl.nodes:
			if not nd.flower.is_empty() and nd.flower.has("seed"):
				n += 1
	return n

func run() -> void:
	await wait(0.8)
	g.season = "summer"
	g.weather.today = "fair"
	g.day_t = 0.4
	for pl in g.lane.plants():
		pl.growth_speed = 1.0
	g.world.position.x = -(g.lane.ox)
	g._clamp_world()
	await wait(3.0)
	print("bees active ", g.bees.active(), " count ", g.bees.bees.size(), " states ", g.bees.bees.map(func(b): return b.state), " hum ", snappedf(g.bees.player.volume_db, 0.1), " paused ", g.bees.player.stream_paused)
	await shot("b01_lane")
	# honey
	var sp: Vector2 = g.skep.get_global_transform_with_canvas() * Vector2(0, -g.skep.texture.get_height() * 0.6)
	var h0: float = g.hearth.honey.level
	g._down(0, sp)
	print("role ", g.touches[0].role)
	g._up(0, sp)
	print("honey ", h0, " -> ", g.hearth.honey.level, " says ", g.senses.lines)
	g._down(0, sp)
	g._up(0, sp)
	print("again: ", g.senses.lines)
	# overnight: seed from what they carried
	var before := seeds_out_there()
	g._sleep()
	await wait(7.5)
	while g.sleeping:
		await wait(0.5)
	var crosses := 0
	for pl in g.lane.plants() + g.river.plants():
		for nd in pl.nodes:
			if not nd.flower.is_empty() and nd.flower.has("seed") and nd.flower.seed.b != nd.flower.seed.a:
				crosses += 1
	print("seed pods out there: before ", before, " after ", seeds_out_there(), " of which crosses ", crosses)
	# autumn: none to spare
	g.season = "autumn"
	g._honey_day = -100
	g._down(0, sp)
	g._up(0, sp)
	print("autumn: ", g.senses.lines)
	SaveGame.save(g)
	g._honey_day = 0
	SaveGame.load_into(g)
	print("honey day after reload ", g._honey_day)
	SaveGame.wipe()
	print("BEES DONE")
	quit()
