extends SceneTree
## The cellar: down through the trapdoor by the hearth, a whole mushroom
## buried in a tray, caps up after three nights, picked, again, and spent
## after the third flush. Up the ladder. Rain isn't heard down here, the room
## buttons bring you straight up, and it all survives a save.
var g
var out := "/tmp/cellarshots/"

func _initialize():
	SaveGame.wipe()
	DirAccess.make_dir_recursive_absolute(out)
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()

func wait(s: float) -> void:
	await create_timer(s).timeout

func shot(name: String) -> void:
	await process_frame
	await process_frame
	root.get_viewport().get_texture().get_image().save_png(out + name + ".png")
	print("shot ", name)

func tap(p: Vector2) -> void:
	g._down(0, p)
	await process_frame
	g._up(0, p)

func sleep_night() -> void:
	g._sleep()
	await wait(7.5)
	while g.sleeping:
		await wait(0.5)

func caps() -> Array:
	return g.cellar.plants().filter(func(p): return p.alive).map(func(p): return p.species_id)

func run() -> void:
	await wait(0.8)
	var h: Hearth = g.hearth
	g.world.position.x = -(h.at(Hearth.TRAPDOOR).x - g.vs.x * 0.5)
	g._clamp_world()
	await wait(0.4)
	await shot("c01_trapdoor")
	var tp: Vector2 = h.trapdoor.get_global_transform_with_canvas() * Vector2.ZERO
	await tap(tp)
	await wait(1.0)
	print("in cellar ", g.in_cellar, " world x ", g.world.position.x, " cellar ox ", g.cellar.ox, " nav ", g.nav.current)
	await shot("c02_cellar")
	# a pan can't leave the cellar
	g.world.position.x += 5000.0
	g._clamp_world()
	print("clamped to cellar ", -g.world.position.x >= g.cellar.ox - 1.0)
	g.world.position.x = -(g.cellar.ox + 120.0)
	g._clamp_world()
	# rain isn't heard down here
	g.weather.today = "rain"
	g.weather.rain = 1.0
	await wait(0.3)
	print("rain player paused down here ", g.weather.rain_player.stream_paused or g.weather.rain_player.volume_db < -10.0)
	g.weather.today = "fair"
	g.weather.rain = 0.0
	# a whole meadow cap, buried in the first tray
	var m: Herb = g.make_specimen("cap", "plant", g.cellar.to_global(g.cellar.at(Vector2(Cellar.TRAY_X[0], Cellar.TRAY_Y - 200.0))))
	m.lift()
	var mp: Vector2 = m.get_global_transform_with_canvas() * Vector2.ZERO
	g.touches[5] = {"pos": mp, "prev": mp, "start": mp + Vector2(0, -100), "vel": Vector2.ZERO, "role": "herb", "time": 0.6, "herb": m}
	g._up(5, mp)
	print("buried: tray ", g.cellar.trays[0], " herb gone ", not g.herbs.has(m), " says ", g.senses.lines)
	# something else dropped on a tray just falls
	var leaf: Herb = g.make_specimen("sage", "leaf", g.cellar.to_global(g.cellar.at(Vector2(Cellar.TRAY_X[1], Cellar.TRAY_Y - 200.0))))
	leaf.lift()
	var lp: Vector2 = leaf.get_global_transform_with_canvas() * Vector2.ZERO
	g.touches[5] = {"pos": lp, "prev": lp, "start": lp + Vector2(0, -100), "vel": Vector2.ZERO, "role": "herb", "time": 0.6, "herb": leaf}
	g._up(5, lp)
	print("a leaf isn't buried: tray 2 ", g.cellar.trays[1].spawn, " leaf loose ", g.herbs.has(leaf))
	var flushes := 0
	for night in 12:
		await sleep_night()
		var c := caps()
		if not c.is_empty():
			flushes += 1
			print("night ", night + 1, ": caps ", c, " tray ", g.cellar.trays[0])
			if flushes == 1:
				g.world.position.x = -(g.cellar.ox + 300.0)
				g._clamp_world()
				await wait(0.5)
				await shot("c03_caps")
				SaveGame.save(g)
				for pl in g.cellar.plants():
					pl.alive = false
				SaveGame.load_into(g)
				print("after reload caps ", caps(), " tray ", g.cellar.trays[0])
			# pick them (uproot) so the next flush can come
			for pl in g.cellar.plants():
				if pl.alive:
					pl.uproot()
	print("flushes seen ", flushes, " spawn now '", g.cellar.trays[0].spawn, "'")
	# the room buttons take you straight up
	var bp: Vector2 = g.nav.position + g.nav.button_pos(0)
	await tap(bp)
	await wait(1.2)
	print("after room button: in cellar ", g.in_cellar, " nav ", g.nav.current)
	# and the ladder
	g.in_cellar = true
	g.world.position.x = -(g.cellar.ox)
	g._clamp_world()
	await wait(0.3)
	var lad: Vector2 = g.cellar.get_global_transform_with_canvas() * g.cellar.at(Vector2(450, 600))
	await tap(lad)
	await wait(1.0)
	print("up the ladder: in cellar ", g.in_cellar, " nav ", g.nav.current)
	SaveGame.wipe()
	print("CELLAR DONE")
	quit()
