extends SceneTree
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func run() -> void:
	await create_timer(0.8).timeout
	g.day = 20
	g.season = "summer"
	g.lane.set_season("summer")
	g.weather.today = "fair"
	g.day_t = 0.4
	g.world.position.x = -(g.lane.ox + 600.0)
	g._clamp_world()
	await create_timer(6.0).timeout
	print("flies ", g.butterflies.flies.size(), " visible ", g.butterflies.visible, " resting ", g.butterflies.flies.filter(func(f): return f.rest > 0.0).size())
	root.get_viewport().get_texture().get_image().save_png("/tmp/butterflies.png")
	# a finger among them
	var f0: Dictionary = g.butterflies.flies[0]
	var sp: Vector2 = g.world.get_global_transform_with_canvas() * f0.p
	g._down(0, sp)
	await create_timer(0.3).timeout
	print("fleeing ", f0.flee > 0.0)
	g._up(0, sp)
	SaveGame.wipe()
	quit()
