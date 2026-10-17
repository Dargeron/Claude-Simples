extends SceneTree
## A look round every room at midday and at dusk, for a fresh-eyes review:
## the glasshouse (both ends), the hearth (both ends), the shop, the lane, the
## river and the cellar.
var g
var out := "/tmp/tour/"

func _initialize():
	SaveGame.wipe()
	DirAccess.make_dir_recursive_absolute(out)
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()

func wait(s: float) -> void:
	await create_timer(s).timeout

func run() -> void:
	await wait(1.0)
	g.shop._knock_t = 9999.0
	var views := {
		"glass_l": 0.0,
		"glass_r": -(g.garden_w - g.vs.x),
		"hearth_l": -(g.garden_w - 150.0),
		"hearth_r": -(g.shop.ox - g.vs.x),
		"shop": -(g.shop.ox + g.shop.width() - g.vs.x),
		"lane": -(g.lane.ox + 300.0),
		"river": -(g.river.ox + 400.0),
	}
	for when in [["day", 0.4], ["dusk", 0.8]]:
		g.day_t = when[1]
		for k in views:
			g.in_cellar = false
			g.world.position.x = views[k]
			g._clamp_world()
			await wait(0.6)
			root.get_viewport().get_texture().get_image().save_png(out + "%s_%s.png" % [when[0], k])
		g.in_cellar = true
		g.world.position.x = -(g.cellar.ox + 200.0)
		g._clamp_world()
		await wait(0.6)
		root.get_viewport().get_texture().get_image().save_png(out + "%s_cellar.png" % when[0])
	SaveGame.wipe()
	print("TOUR DONE")
	quit()
