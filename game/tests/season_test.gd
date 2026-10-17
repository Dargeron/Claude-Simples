extends SceneTree
## The year in the lane: each season's picture and plants, snow and frost.
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func snap(n: String) -> void:
	await process_frame
	await process_frame
	root.get_viewport().get_texture().get_image().save_png("/tmp/sea_%s.png" % n)
func run() -> void:
	await create_timer(0.8).timeout
	print("start season ", g.season, " lane ", g.lane.season)
	for d in [17, 33, 49]:
		g.day = d - 1
		g._sleep()
		await create_timer(7.5).timeout
		print("day ", g.day, " season ", g.season, " lane ", g.lane.season, " weather ", g.weather.today, " alive ", g.lane.wild.filter(func(e): return e.plant.alive).map(func(e): return e.plant.species_id))
		g.world.position.x = -(g.lane.ox + 600.0)
		await create_timer(0.8).timeout
		await snap(g.season)
	g.weather.today = "snow"
	g.weather.snow = 1.0
	await create_timer(1.0).timeout
	await snap("snowing")
	g.world.position.x = -1200.0
	await create_timer(0.8).timeout
	await snap("frost")
	SaveGame.save(g)
	SaveGame.load_into(g)
	print("reloaded season ", g.season, " lane ", g.lane.season, " winter ", g.weather.winter)
	SaveGame.wipe()
	quit()
