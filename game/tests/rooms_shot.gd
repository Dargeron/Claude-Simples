extends SceneTree
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func run() -> void:
	await create_timer(0.8).timeout
	var views := {"glass_right": -(g.garden_w - g.vs.x), "hearth": -(g.garden_w + 200.0), "hearth_right": -(g.hearth.ox + g.hearth.width() - g.vs.x), "lane_left": -(g.lane.ox)}
	print("garden_w ", g.garden_w, " hearth.ox ", g.hearth.ox, " hearth.s ", g.hearth.s, " shop.ox ", g.shop.ox, " lane.ox ", g.lane.ox, " bench_y ", g.bench_y)
	for k in views:
		g.world.position.x = views[k]
		g._clamp_world()
		await create_timer(0.5).timeout
		print(k, " world x ", g.world.position.x)
		root.get_viewport().get_texture().get_image().save_png("/tmp/room_%s.png" % k)
	SaveGame.wipe()
	quit()
