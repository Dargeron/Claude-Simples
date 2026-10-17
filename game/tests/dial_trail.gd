extends SceneTree
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func run() -> void:
	await create_timer(0.6).timeout
	g.world.position.x = -(g.garden_w + 200.0)
	var b: Brew = g.hearth.cauldron.brew
	for k in 3:
		b.add_herb("sage", "leaf", {}, {})
	for k in 2:
		b.add_herb("bell", "flower", {}, {})
	for k in 240:
		b.vortex = 3.0 if k > 120 else 0.0
		b.step(0.5, 0.9 if k < 80 else 0.2, b.vortex)
		await process_frame
	await create_timer(0.5).timeout
	var c: Vector2 = g.hearth.dial.get_global_transform_with_canvas().origin
	root.get_viewport().get_texture().get_image().get_region(Rect2i(int(c.x) - 110, int(c.y) - 110, 220, 220)).save_png("/tmp/dial_trail.png")
	print("trail points ", g.hearth.dial.trail.size(), " point ", b.point)
	SaveGame.wipe()
	quit()
