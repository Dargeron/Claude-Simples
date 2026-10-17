extends SceneTree
## The crocus and its twin, close up, without the workshop (no save touched).
func _initialize():
	var bgc := ColorRect.new()
	bgc.color = Color("e8dcc0")
	bgc.size = Vector2(1920, 1200)
	root.add_child(bgc)
	var ids := ["crocus", "crocus2"]
	for i in 2:
		var p := Plant.new()
		root.add_child(p)
		p.set_species(ids[i], 1.5, 700 + i)
		p.position = Vector2(500 + i * 800, 1000)
		p.scale = Vector2.ONE * 1.3
		for k in 2:
			var sp := SeedPacket.new()
			sp.species_id = ids[i]
			sp.seeds = 3
			sp.dodgy = k == 1
			sp.position = Vector2(820 + i * 800 + k * 150, 1150)
			root.add_child(sp)
	run()
func run() -> void:
	await create_timer(1.5).timeout
	await process_frame
	root.get_viewport().get_texture().get_image().save_png("/tmp/crocus.png")
	print("shot crocus")
	quit()
