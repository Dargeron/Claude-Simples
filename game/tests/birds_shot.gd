extends SceneTree
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func run() -> void:
	await create_timer(0.8).timeout
	g.weather.today = "fair"
	g.day_t = 0.3
	g.world.position.x = -(g.lane.ox + 300.0)
	g._clamp_world()
	await create_timer(1.0).timeout
	# land them all where we can see
	for b in g.birds.birds:
		b.t = 0.0
	await create_timer(0.3).timeout
	for b in g.birds.birds:
		b.x = g.lane.ox + 600.0 + randf() * 1200.0
		b.y = g.birds._ground_y(b.x)
		g.birds._pose(b, "stand")
	await create_timer(3.0).timeout
	print("birds ", g.birds.birds.map(func(b): return "%s:%s" % [b.kind, b.state]))
	root.get_viewport().get_texture().get_image().save_png("/tmp/birds.png")
	var b0: Dictionary = g.birds.birds[0]
	var sp: Vector2 = g.world.get_global_transform_with_canvas() * Vector2(b0.x + 60, b0.y)
	g._down(0, sp)
	await create_timer(0.4).timeout
	root.get_viewport().get_texture().get_image().save_png("/tmp/birds_fly.png")
	print("after touch ", g.birds.birds.map(func(b): return b.state))
	g._up(0, sp)
	SaveGame.wipe()
	quit()
