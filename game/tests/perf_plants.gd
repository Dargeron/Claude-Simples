extends SceneTree
## Plants: the cost of posing them versus drawing them.
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func measure(label: String, redraw := false) -> float:
	var tot := 0.0
	for i in 40:
		if redraw:
			for e in g.pots:
				e.plant.queue_redraw()
		await process_frame
		tot += Performance.get_monitor(Performance.TIME_PROCESS) * 1000.0
	print("%-34s %.1f ms" % [label, tot / 40.0])
	return tot / 40.0
func run() -> void:
	await create_timer(1.0).timeout
	g.world.position.x = 0.0
	await create_timer(0.3).timeout
	var all := await measure("all on")
	for e in g.pots:
		e.plant.set_process(false)
	var none := await measure("plants frozen, not redrawn")
	await measure("plants frozen, redrawn each frame", true)
	for e in g.pots:
		e.plant.set_process(true)
		e.plant.visible = false
	await measure("plants posing, hidden")
	var t0 := Time.get_ticks_usec()
	for k in 20:
		for e in g.pots:
			e.plant._pose()
	print("pose x20 x12: %.1f ms per frame-equivalent" % ((Time.get_ticks_usec() - t0) / 20000.0))
	SaveGame.wipe()
	quit()
