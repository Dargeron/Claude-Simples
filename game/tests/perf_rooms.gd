extends SceneTree
## Script time per frame in each room, in fair weather and in rain.
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func measure(label: String) -> void:
	var tot := 0.0
	var mx := 0.0
	for i in 60:
		await process_frame
		var p := Performance.get_monitor(Performance.TIME_PROCESS) * 1000.0
		tot += p
		mx = maxf(mx, p)
	print("%-16s process avg %.2f ms max %.2f ms  objects %d  nodes %d" % [label, tot / 60.0, mx, Performance.get_monitor(Performance.OBJECT_COUNT), Performance.get_monitor(Performance.OBJECT_NODE_COUNT)])
func run() -> void:
	await create_timer(1.0).timeout
	var rooms := {"glasshouse": 0.0, "hearth": -(g.garden_w + 200.0), "shop": -(g.shop.ox + g.shop.width() - g.vs.x), "lane": -(g.lane.ox + 150.0), "river": -(g.river.ox + 150.0)}
	for w in ["fair", "rain"]:
		g.weather.today = w
		g.weather.rain = 1.0 if w == "rain" else 0.0
		for r in rooms:
			g.world.position.x = rooms[r]
			await create_timer(0.3).timeout
			await measure(r + " " + w)
	SaveGame.wipe()
	quit()
