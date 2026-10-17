extends SceneTree
## The glasshouse through the year.
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func run() -> void:
	await create_timer(1.0).timeout
	print("start ", g._glass_season)
	for s in ["spring", "summer", "autumn", "winter"]:
		g.season = s
		g.set_glass_season(s)
		await create_timer(0.5).timeout
		await process_frame
		root.get_viewport().get_texture().get_image().save_png("/tmp/glass_%s.png" % s)
		print("shot ", s)
	SaveGame.wipe()
	quit()
