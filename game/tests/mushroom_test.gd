extends SceneTree
## Autumn rain by the river: caps up by morning, gone the next. Pick one,
## smell it, dig one up to look at its foot, and see what each does in a pot.
var g
var out := "/tmp/mushots/"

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

func caps(ln: Lane) -> Array:
	return ln.wild.filter(func(e): return e.plant.alive and Genome.SPECIES[e.plant.species_id].get("fungus", false)).map(func(e): return e.plant.species_id)

func run() -> void:
	await wait(0.8)
	var rv: River = g.river
	# autumn, everything bare, a wet night
	g.day = 40
	g.season = "autumn"
	rv.set_season("autumn")
	g.lane.set_season("autumn")
	for e in rv.wild:
		e.plant.alive = false
	var total := 0
	for k in 20:
		for e in rv.wild:
			if Genome.SPECIES[e.plant.species_id].get("fungus", false):
				e.plant.alive = false
		rv.night(true)
		total += caps(rv).size()
	print("caps per wet night (avg over 20) ", total / 20.0)
	for e in rv.wild:
		e.plant.alive = false
	while caps(rv).size() < 3:
		rv.night(true)
	print("caps now ", caps(rv))
	g.world.position.x = -(rv.ox + 700.0)
	g._clamp_world()
	await wait(1.0)
	await shot("m01_caps")
	# pick a cap by holding it
	var mp: Plant = null
	for e in rv.wild:
		if e.plant.alive and e.plant.species_id.begins_with("cap") and not e.plant._flowers.is_empty():
			var sx: float = (e.plant.get_global_transform_with_canvas() * Vector2.ZERO).x
			if sx > 100 and sx < 1800:
				mp = e.plant
				break
	if mp:
		var f = mp._flowers[0]
		var fp: Vector2 = mp.get_global_transform_with_canvas() * f.pos
		g._down(1, fp)
		await wait(0.6)
		print("picked role ", g.touches[1].role, " from ", mp.species_id)
		g._up(1, fp + Vector2(0, 80))
		await wait(1.0)
		var h: Herb = g.herbs[g.herbs.size() - 1]
		print("herb ", h.kind, " ", h.species_id)
		var hp: Vector2 = h.get_global_transform_with_canvas() * Vector2.ZERO
		g._down(2, hp)
		await process_frame
		g._up(2, hp)
		await wait(0.3)
		print("sniff: ", g.senses.lines)
	# dig up both kinds to look at the foot
	var dug := []
	for e in rv.wild:
		if e.plant.alive and e.plant.species_id.begins_with("cap") and e.plant != mp:
			g._uproot(e.plant)
			dug.append(g.herbs[g.herbs.size() - 1])
			if dug.size() >= 2:
				break
	await wait(1.5)
	for h2 in dug:
		h2.vel = Vector2.ZERO
		h2.rotation = 0.0
	await shot("m02_dug")
	# nothing roots: a cap over an empty pot is not planted
	var e0: Dictionary = g.pots[0]
	g._uproot(e0.plant)
	await wait(0.2)
	g.herbs.pop_back().queue_free()
	if not dug.is_empty():
		print("transplant cap ", g._try_transplant(dug[0]), " pot alive ", e0.plant.alive)
	# in the pot: a broth of the meadow cap, and of the angel
	for sp in ["cap", "cap2"]:
		var b := Brew.new()
		b.add_water(1.0)
		for k in 3:
			b.add_herb(sp, "flower", {}, {})
		for k in 1200:
			b.step(0.1, 0.8, 0.0)
		var sn := b.snapshot()
		print(sp, " broth awake ", sn.awake, " bane ", snappedf(sn.bane, 0.01))
	# next night they are gone (and, for this check, no new ones come)
	rv.fungi = {}
	rv.night(false)
	var left := 0
	for e in rv.wild:
		if e.plant.alive and e.plant.species_id.begins_with("cap") and e.plant.clock >= 1.5:
			left += 1
	print("old caps left after a night ", left)
	# the herbal has them
	var found := 0
	for pg in Herbal.PAGES:
		if pg.get("species", "") in ["cap", "cap2"]:
			found += 1
	print("herbal pages ", found)
	SaveGame.wipe()
	print("MUSHROOM DONE")
	quit()
