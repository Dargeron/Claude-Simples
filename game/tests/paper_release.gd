extends SceneTree
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func touch(i: int, p: Vector2, pressed: bool) -> void:
	var e := InputEventScreenTouch.new()
	e.index = i
	e.position = p
	e.pressed = pressed
	g._unhandled_input(e)
func run() -> void:
	await create_timer(0.8).timeout
	var h: Hearth = g.hearth
	g.world.position.x = -(g.garden_w + 100.0)
	await create_timer(0.4).timeout
	var b: Bottle = h.bottles[0]
	b.position = h.at(Vector2(700, 600))
	await process_frame
	var bp: Vector2 = b.get_global_transform_with_canvas() * Vector2(0, -60)
	touch(0, bp, true)
	print("bottle held ", b.held)
	var nb: Vector2 = h.notebook.get_global_transform_with_canvas() * Vector2.ZERO
	touch(1, nb, true)
	touch(1, nb, false)
	await process_frame
	print("paper open ", g.paper.is_open())
	touch(0, bp, false)
	await process_frame
	print("after release: bottle held ", b.held, " touches ", g.touches.keys())
	SaveGame.wipe()
	quit()
