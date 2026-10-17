extends SceneTree
func _initialize():
	var root2 := Node2D.new()
	root.add_child(root2)
	for d in 8:
		var m := Props.MoonButton.new()
		m.day = d
		m.position = Vector2(40 + d * 100, 40)
		m.scale = Vector2.ONE * 1.2
		root2.add_child(m)
	run()
func run() -> void:
	await create_timer(0.5).timeout
	root.get_viewport().get_texture().get_image().save_png("/tmp/moons.png")
	quit()
