extends SceneTree
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func run() -> void:
	await create_timer(0.8).timeout
	g.day = 23
	g.world.position.x = -(g.shop.ox + g.shop.width() - g.vs.x)
	g._clamp_world()
	await create_timer(0.6).timeout
	root.get_viewport().get_texture().get_image().save_png("/tmp/shopnote.png")
	SaveGame.wipe()
	quit()
