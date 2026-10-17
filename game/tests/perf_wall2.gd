extends SceneTree
var g
func _initialize():
	SaveGame.wipe()
	Engine.max_fps = 0
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func measure(label: String) -> void:
	for i in 10:
		await process_frame
	var t0 := Time.get_ticks_usec()
	for i in 120:
		await process_frame
	print("%-30s %.2f ms/frame" % [label, (Time.get_ticks_usec() - t0) / 120000.0])
func run() -> void:
	await create_timer(1.0).timeout
	g.world.position.x = 0.0
	await measure("glasshouse")
	g.world.position.x = -(g.shop.ox + g.shop.width() - g.vs.x)
	await measure("shop")
	g.world.position.x = 0.0
	for e in g.pots:
		e.plant.visible = false
	await measure("glasshouse, plants hidden")
	for e in g.pots:
		e.plant.set_process(false)
	await measure("glasshouse, plants off")
	for e in g.pots:
		e.plant.set_process(true)
		e.plant.visible = true
	var t0 := Time.get_ticks_usec()
	for k in 50:
		for e in g.pots:
			e.plant._physics(1.0 / 60.0)
	print("physics 12 plants: %.2f ms" % ((Time.get_ticks_usec() - t0) / 50000.0))
	t0 = Time.get_ticks_usec()
	for k in 50:
		for e in g.pots:
			e.plant._pose()
	print("pose 12 plants: %.2f ms" % ((Time.get_ticks_usec() - t0) / 50000.0))
	SaveGame.wipe()
	quit()
