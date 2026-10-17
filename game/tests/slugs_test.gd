extends SceneTree
## A wet evening: slugs come up on the lower leaves at dusk. Pick one off;
## leave the rest, and in the morning leaves are gone and something says so.
## Winter: none. Bed early on a wet day: they come anyway.
var g
var out := "/tmp/slugshots/"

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

func slug_count() -> int:
	var n := 0
	for e in g.pots:
		n += e.plant.slugs.size()
	return n

func leaves() -> int:
	var n := 0
	for e in g.pots:
		n += e.plant._leaves.filter(func(l): return not l.ref.get("cut", false)).size()
	return n

func run() -> void:
	await wait(0.8)
	seed(5)
	g.world.position.x = 0.0
	g._clamp_world()
	g.weather.today = "rain"
	g.day_t = 0.7
	await wait(0.3)
	print("before dusk slugs ", slug_count())
	g.day_t = 0.745
	await wait(0.5)
	# make sure there are some to see
	if slug_count() == 0:
		g.pots[1].plant.slug_up(2)
	print("at dusk slugs ", slug_count(), " (on ", g.pots.filter(func(e): return not e.plant.slugs.is_empty()).size(), " pots)")
	await wait(2.0)
	print("says ", g.senses.lines)
	await shot("sl01_dusk")
	# pick one off
	var pl: Plant
	for e in g.pots:
		if not e.plant.slugs.is_empty():
			pl = e.plant
			break
	var sp: Vector2 = g.world.get_global_transform_with_canvas() * g.world.to_local(pl.to_global(pl._aphid_pos(pl.slugs[0])))
	var n0 := slug_count()
	g._down(0, sp)
	print("tap role ", g.touches[0].role)
	g._up(0, sp)
	print("picked one: ", n0, " -> ", slug_count())
	var l0 := leaves()
	g._sleep()
	await wait(7.5)
	while g.sleeping:
		await wait(0.5)
	await wait(0.5)
	print("morning: slugs ", slug_count(), " leaves ", l0, " -> ", leaves(), " eaten counted ", g._slug_eaten, " says ", g.senses.lines)
	await shot("sl02_morning")
	# winter: none
	g.season = "winter"
	g.weather.today = "rain"
	g.day_t = 0.75
	await wait(0.4)
	print("winter slugs ", slug_count())
	# bed early on a wet day: they come up unseen and eat
	g.season = "summer"
	g.weather.today = "rain"
	g.day_t = 0.3
	await wait(0.3)
	var l1 := leaves()
	var tries := 0
	g._sleep()
	await wait(7.5)
	while g.sleeping:
		await wait(0.5)
	print("early bed: slug day ", g._slug_day, " leaves ", l1, " -> ", leaves())
	SaveGame.wipe()
	print("SLUGS DONE")
	quit()
