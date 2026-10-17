extends SceneTree
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func run() -> void:
	await create_timer(0.6).timeout
	g.world.position.x = -(g.garden_w + 500.0)
	var b: Brew = g.hearth.cauldron.brew
	for k in 4:
		b.add_herb("bell", "flower", {}, {})
	for k in 300:
		b.step(0.25, 0.55, 0.0)
	await create_timer(3.0).timeout
	print("point ", b.point, " awake ", b.awake)
	var c: Vector2 = g.hearth.dial.get_global_transform_with_canvas().origin
	root.get_viewport().get_texture().get_image().get_region(Rect2i(int(c.x) - 350, int(c.y) - 200, 900, 500)).save_png("/tmp/dial.png")
	SaveGame.wipe()
	quit()
