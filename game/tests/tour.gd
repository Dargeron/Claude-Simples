extends SceneTree
## A screenshot of every room, by day and by night.
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func snap(n: String) -> void:
	await process_frame
	await process_frame
	root.get_viewport().get_texture().get_image().save_png("/tmp/tour/%s.png" % n)
func run() -> void:
	DirAccess.make_dir_recursive_absolute("/tmp/tour")
	await create_timer(1.0).timeout
	var xs := [0.0, -(g.garden_w - g.vs.x), -(g.garden_w), -(g.garden_w + g.hearth.width() - g.vs.x), -(g.world_w - g.vs.x)]
	for i in xs.size():
		g.world.position.x = xs[i]
		await create_timer(0.4).timeout
		await snap("day%d" % i)
	g.night.color = Color(0.3, 0.34, 0.58)
	g.sleeping = true
	for i in xs.size():
		g.world.position.x = xs[i]
		await create_timer(0.4).timeout
		await snap("night%d" % i)
	SaveGame.wipe()
	quit()
