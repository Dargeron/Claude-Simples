extends SceneTree
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func run() -> void:
	await create_timer(0.8).timeout
	g.shop.done = {"maud_sleep": "good"}
	g.shop._knock_t = 0.0
	g.world.position.x = -(g.shop.ox + g.shop.width() - g.vs.x)
	await create_timer(2.5).timeout
	root.get_viewport().get_texture().get_image().save_png("/tmp/slip.png")
	SaveGame.wipe()
	quit()
