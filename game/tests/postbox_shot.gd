extends SceneTree
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func run() -> void:
	await create_timer(0.8).timeout
	g.shop.open_order = {"id": "post_abbey", "day": 1}
	g.shop.post_box.queue_redraw()
	g._go_room(2)
	await create_timer(1.5).timeout
	root.get_viewport().get_texture().get_image().save_png("/tmp/postbox_a.png")
	g.shop.open_order = {}
	g.shop.post_box.has_bottle = true
	g.shop.post_box.queue_redraw()
	await create_timer(0.3).timeout
	root.get_viewport().get_texture().get_image().save_png("/tmp/postbox_b.png")
	SaveGame.wipe()
	quit()
