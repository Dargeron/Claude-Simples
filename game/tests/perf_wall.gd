extends SceneTree
## Wall time per frame with the dummy renderer: what the scripts cost.
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func measure(label: String) -> void:
	for i in 10:
		await process_frame
	var t0 := Time.get_ticks_usec()
	for i in 120:
		await process_frame
	print("%-18s %.2f ms/frame" % [label, (Time.get_ticks_usec() - t0) / 120000.0])
func run() -> void:
	await create_timer(1.0).timeout
	var rooms := {"glasshouse": 0.0, "hearth": -(g.garden_w + 200.0), "shop": -(g.shop.ox + g.shop.width() - g.vs.x), "lane": -(g.lane.ox + 150.0), "river": -(g.river.ox + 150.0)}
	for w in ["fair", "rain"]:
		g.weather.today = w
		g.weather.rain = 1.0 if w == "rain" else 0.0
		for r in rooms:
			g.world.position.x = rooms[r]
			await measure(r + " " + w)
	SaveGame.wipe()
	quit()
