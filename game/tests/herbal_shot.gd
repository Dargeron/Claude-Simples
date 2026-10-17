extends SceneTree
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func run() -> void:
	await create_timer(0.8).timeout
	g.paper.open_herbal()
	g.paper.herbal_spread = g.paper._max_spread()
	await create_timer(0.8).timeout
	root.get_viewport().get_texture().get_image().save_png("/tmp/herbal_last.png")
	g.paper.herbal_spread = g.paper._max_spread() - 1
	await create_timer(0.5).timeout
	root.get_viewport().get_texture().get_image().save_png("/tmp/herbal_prev.png")
	SaveGame.wipe()
	quit()
