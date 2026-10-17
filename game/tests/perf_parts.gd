extends SceneTree
## Which parts cost the most: hide them one group at a time in the glasshouse.
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func measure(label: String) -> void:
	var tot := 0.0
	for i in 40:
		await process_frame
		tot += Performance.get_monitor(Performance.TIME_PROCESS) * 1000.0
	print("%-28s %.1f ms" % [label, tot / 40.0])
func run() -> void:
	await create_timer(1.0).timeout
	g.world.position.x = 0.0
	await create_timer(0.3).timeout
	await measure("glasshouse all")
	for e in g.pots:
		e.plant.set_process(false)
		e.plant.visible = false
	await measure("no pot plants")
	for e in g.pots:
		e.pot.visible = false
		e.pot.set_process(false)
	await measure("no pots")
	g.weather.visible = false
	g.weather.set_process(false)
	await measure("no weather")
	g.set_process(false)
	await measure("garden _process off")
	g.world.visible = false
	await measure("world hidden")
	SaveGame.wipe()
	quit()
