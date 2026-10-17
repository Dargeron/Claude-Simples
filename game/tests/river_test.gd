extends SceneTree
## The riverbank: glide there with the fifth mark, pick and smell the mint,
## peel the willow (once a day), steep the bark, sleep, save and come back.
var g
var out := "/tmp/rvshots/"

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

func path(i: int, a: Vector2, b: Vector2, dur: float) -> void:
	var n := maxi(2, int(dur * 60))
	for k in n + 1:
		g._move(i, a.lerp(b, float(k) / n))
		await process_frame

func run() -> void:
	await wait(0.8)
	var rv: River = g.river
	print("world_w ", g.world_w, " lane.ox ", g.lane.ox, " river.ox ", rv.ox, " species ", rv.wild.map(func(e): return e.plant.species_id))
	var np: Vector2 = g.nav.position + g.nav.button_pos(4)
	g._down(0, np)
	g._up(0, np)
	await wait(2.0)
	print("nav current ", g.nav.current, " world x ", g.world.position.x)
	await shot("r01_river")
	# the far end, by the bridge
	g.world.position.x = -(g.world_w - g.vs.x)
	g._clamp_world()
	await wait(0.6)
	print("far end nav ", g.nav.current)
	await shot("r02_river_far")
	g.world.position.x = -(rv.ox + 150.0)
	g._clamp_world()
	await wait(0.4)
	# pick a mint leaf and smell it
	var mp: Plant = null
	for e in rv.wild:
		var p: Plant = e.plant
		if p.alive and p.species_id.begins_with("mint") and not p._leaves.is_empty() and e.plant.position.x < -g.world.position.x + 1800:
			mp = p
			break
	if mp:
		var l = mp._leaves[mp._leaves.size() - 1]
		var lp: Vector2 = mp.get_global_transform_with_canvas() * (l.pos + Vector2(sin(l.ang), -cos(l.ang)) * l.s * 0.5)
		g._down(1, lp)
		await wait(0.6)
		print("picked role ", g.touches[1].role, " from ", mp.species_id)
		await path(1, lp, lp + Vector2(0, 120), 0.3)
		g._up(1, lp + Vector2(0, 120))
		await wait(1.2)
		var h: Herb = g.herbs[g.herbs.size() - 1]
		var hp: Vector2 = h.get_global_transform_with_canvas() * Vector2.ZERO
		g._down(2, hp)
		await process_frame
		g._up(2, hp)
		await wait(0.4)
		print("sniff: ", g.senses.lines, " herb ", h.species_id)
		await shot("r03_mint_sniff")
	else:
		print("no mint in reach")
	# the willow trunk, in canvas coordinates
	var trunk: Vector2 = rv.get_global_transform_with_canvas() * rv.at(Vector2(510, 760))
	print("willow hit ", rv.willow_hit(rv.get_global_transform() * rv.at(Vector2(510, 760))), " canvas ", trunk)
	var n0: int = g.herbs.size()
	g._on_snip(rv.get_global_transform() * rv.at(Vector2(510, 760)))
	await wait(1.4)
	var bark: Herb = null
	if g.herbs.size() > n0:
		bark = g.herbs[g.herbs.size() - 1]
	print("bark ", bark != null, " species ", bark.species_id if bark else "-", " kind ", bark.kind if bark else "-", " resting ", bark.resting if bark else false)
	if bark:
		print("bark pos ", bark.position, " canvas ", bark.get_global_transform_with_canvas().origin, " vis ", bark.is_visible_in_tree(), " scale ", bark.scale, " stems ", bark.data.stems, " parent ", bark.get_parent().name, " floor ", g._surface_y(bark.position.x))
	await shot("r04_bark")
	var n1: int = g.herbs.size()
	g._on_snip(rv.get_global_transform() * rv.at(Vector2(510, 760)))
	await wait(0.3)
	print("second strip same day: ", g.herbs.size() > n1)
	# smell the bark
	if bark:
		var bp: Vector2 = bark.get_global_transform_with_canvas() * Vector2.ZERO
		g._down(2, bp)
		await process_frame
		g._up(2, bp)
		await wait(0.4)
		print("bark sniff: ", g.senses.lines)
		# into the pot it goes
		var c: Cauldron = g.hearth.cauldron
		c.add_water(1.0)
		c.drop_in(bark)
		g.herbs.erase(bark)
		for k in 200:
			c.brew.step(0.1, 0.8, 0.0)
		var sn: Dictionary = c.brew.snapshot() if c.brew.has_method("snapshot") else {}
		print("brew herbs ", c.brew.herbs(), " awake ", sn.get("awake", {}), " strengths ", sn.get("strengths", {}))
	# seasons: the pictures change and the bank dies back in winter
	for sn2 in ["summer", "autumn", "winter", "spring"]:
		rv.set_season(sn2)
		await wait(0.3)
		print(sn2, " alive ", rv.wild.filter(func(e): return e.plant.alive).map(func(e): return e.plant.species_id))
		if sn2 != "spring":
			await shot("r05_" + sn2)
	# a night: bark again
	g._sleep()
	await wait(7.5)
	g.world.position.x = -(rv.ox + 150.0)
	g._clamp_world()
	var n2: int = g.herbs.size()
	g._on_snip(rv.get_global_transform() * rv.at(Vector2(510, 760)))
	await wait(0.3)
	print("next day strip: ", g.herbs.size() > n2, " bark_day ", rv.bark_day, " day ", g.day)
	# save, wipe the river, reload
	SaveGame.save(g)
	var before: Array = rv.wild.map(func(e): return "%s:%s" % [e.plant.species_id, e.plant.alive])
	var bd: int = rv.bark_day
	rv.bark_day = -5
	for e in rv.wild:
		e.plant.set_species("lace", 1.0, 5)
	var ok: bool = SaveGame.load_into(g)
	var after: Array = rv.wild.map(func(e): return "%s:%s" % [e.plant.species_id, e.plant.alive])
	print("reload ", ok, " same ", before == after, " bark_day ", rv.bark_day == bd)
	print("RIVER DONE")
	quit()
