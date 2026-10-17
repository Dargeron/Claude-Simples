extends SceneTree
## The glass on its nail: take it, hold it over Lady's Lace and Widow's Lace,
## let go and it goes back. Then a leaf of each thrown under the pot.
var g
var out := "/tmp/loupeshots/"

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

func run() -> void:
	await wait(0.8)
	g.pots[0].plant.set_species("lace", 1.4, 11)
	g.pots[1].plant.set_species("lace2", 1.4, 12)
	g.world.position.x = 0.0
	await wait(0.6)
	var l: Loupe = g.loupe
	print("loupe at ", l.position.round(), " rest ", l.rest_pos.round())
	await shot("l01_on_nail")
	var gp: Vector2 = l.get_global_transform_with_canvas() * Vector2.ZERO
	g._down(0, gp)
	await process_frame
	print("role ", g.touches[0].role, " held ", l.held)
	# over the first pot's stem, then the second's
	for k in 2:
		var pl: Plant = g.pots[k].plant
		var target: Vector2 = pl.get_global_transform_with_canvas() * Vector2(0, -160)
		# hold by the handle so the glass sits over the stem
		var hand: Vector2 = target + (Loupe.GRIP - Loupe.LENS_C) * Loupe.SCALE
		for j in 20:
			g._move(0, gp.lerp(hand, (j + 1) / 20.0))
			await process_frame
		gp = hand
		await wait(0.8)
		print("lens over ", pl.species_id, " cam ", l.cam.position.round(), " lens screen ", l.lens.get_global_transform_with_canvas().origin.round())
		await shot("l0%d_lens_%s" % [k + 2, pl.species_id])
	g._up(0, gp)
	await wait(0.8)
	print("back on nail ", l.position.distance_to(l.rest_pos) < 5.0, " held ", l.held)
	# the burn test, at the hearth with a good fire
	var h: Hearth = g.hearth
	h.fire.fuel = 3.0
	h.fire.intensity = 0.8
	g.world.position.x = -(g.garden_w + 200.0)
	g._clamp_world()
	await wait(0.5)
	for sp in ["lace", "lace2"]:
		var herb: Herb = g._spawn_herb({"kind": "leaf", "species": sp, "pts": g.pots[0].plant._leaves[0].pts, "s": 40.0, "ang": 0.0, "pos": Vector2.ZERO}, 1.0)
		herb.lift()
		herb.global_position = h.flames_global()
		print("in flames ", h.in_flames(herb.global_position), " in opening ", h.cauldron.in_opening(herb.global_position))
		var hp: Vector2 = herb.get_global_transform_with_canvas() * Vector2.ZERO
		g.touches[5] = {"pos": hp, "prev": hp, "start": hp, "vel": Vector2.ZERO, "role": "herb", "time": 0.5, "herb": herb}
		g._up(5, hp + Vector2(40, 0))
		await wait(0.25)
		print(sp, " burnt: ", not is_instance_valid(herb) or herb.is_queued_for_deletion(), " says ", g.senses.lines)
		await shot("l05_burn_" + sp)
		await wait(1.0)
	SaveGame.wipe()
	print("LOUPE DONE")
	quit()
