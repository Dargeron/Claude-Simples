extends SceneTree
## Rain on the glass, rain in the lane, mist in the lane.
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func snap(n: String) -> void:
	await process_frame
	await process_frame
	root.get_viewport().get_texture().get_image().save_png("/tmp/wx_%s.png" % n)
func run() -> void:
	await create_timer(0.8).timeout
	g.day_t = 0.35
	g.weather.today = "rain"
	g.weather.rain = 1.0
	g.world.position.x = -1200.0
	await create_timer(1.5).timeout
	await snap("glass")
	g.world.position.x = -(g.lane.ox + 600.0)
	await create_timer(1.0).timeout
	await snap("lane_rain")
	g.world.position.x = -(g.garden_w + 200.0)
	await create_timer(0.6).timeout
	await snap("hearth_rain")
	g.weather.today = "mist"
	g.weather.rain = 0.0
	g.weather.mist = 1.0
	g.day_t = 0.05
	g.world.position.x = -(g.lane.ox + 600.0)
	await create_timer(1.0).timeout
	await snap("lane_mist")
	print("weather ok, shop most ", 1 if g.weather.today == "rain" else 2)
	var counts := {}
	for i in 1000:
		g.weather.roll()
		counts[g.weather.today] = counts.get(g.weather.today, 0) + 1
	print("rolls ", counts)
	SaveGame.wipe()
	quit()
