extends SceneTree
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func run() -> void:
	await create_timer(0.8).timeout
	var ids := ["knit", "knit2", "cham", "cham2", "ramsons", "ramsons2"]
	for i in ids.size():
		g.pots[i].plant.set_species(ids[i], 1.3, 100 + i)
	for id in ["knit", "cham"]:
		g.gift_seeds(id)
	g.world.position.x = -(g.pots[0].plant.position.x - 200.0)
	g._clamp_world()
	await create_timer(1.0).timeout
	root.get_viewport().get_texture().get_image().save_png("/tmp/species.png")
	g.world.position.x = 0
	await create_timer(0.5).timeout
	root.get_viewport().get_texture().get_image().save_png("/tmp/species_packets.png")
	g.paper.open_herbal()
	g.paper.herbal_spread = g.paper._max_spread() - 1
	await create_timer(0.8).timeout
	root.get_viewport().get_texture().get_image().save_png("/tmp/species_herbal.png")
	SaveGame.wipe()
	quit()
