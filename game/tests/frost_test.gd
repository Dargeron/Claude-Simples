extends SceneTree
## A clear winter night: the tender plants blacken unless the stove is
## banked up. Carry a log from the pile to the stove and drop it in.
var g
var out := "/tmp/frostshots/"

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

func leaves_of(pl: Plant) -> int:
	var n := 0
	for nd in pl.nodes:
		for lf in nd.leaves:
			if not lf.cut:
				n += 1
	return n

func plant_set() -> void:
	# a bell, a lion, a sage and a bell seedling
	var ids := ["bell", "lion", "sage", "bell", "lace", "sage"]
	var clocks := [1.3, 1.3, 1.3, 0.2, 1.3, 1.3]
	for i in 6:
		g.pots[i].plant.set_species(ids[i], clocks[i], 300 + i)
		g.pots[i].pot.empty = false

func run() -> void:
	await wait(0.8)
	# winter, clear
	g.day = 50
	g.season = "winter"
	g.weather.today = "fair"
	plant_set()
	print("frost coming ", g.frost_coming(), " stove lit ", g.stove.lit)
	# dusk in the glasshouse: a warning
	g.day_t = 0.75
	g.world.position.x = -(g.garden_w - g.vs.x)
	g._clamp_world()
	await wait(0.5)
	print("thought: ", g.senses.lines)
	await shot("f01_dusk")
	var before := []
	for e in g.pots:
		before.append(leaves_of(e.plant))
	# a night without the stove
	g._frost_night()
	var after := []
	for e in g.pots:
		after.append("%s:%d/%d%s" % [e.plant.species_id, leaves_of(e.plant), before[after.size()], "" if e.plant.alive else " dead"])
	print("unprotected: ", after)
	# again, with a log carried from the pile and dropped in the stove
	plant_set()
	g.day_t = 0.7
	var h: Hearth = g.hearth
	g.world.position.x = -(g.garden_w + 200.0)
	g._clamp_world()
	await wait(0.4)
	var pile: Vector2 = h.to_global(h.at(h.PILE.get_center()))
	var cp: Vector2 = g.world.get_global_transform_with_canvas() * g.world.to_local(pile)
	g._down(0, cp)
	await process_frame
	print("role ", g.touches[0].role)
	# carry it home: jump the view to the glasshouse with the log in hand
	var sp: Vector2 = g.stove.get_global_transform_with_canvas() * Vector2(0, -200)
	g.world.position.x = -(g.garden_w - g.vs.x)
	g._clamp_world()
	await process_frame
	sp = g.stove.get_global_transform_with_canvas() * Vector2(0, -200)
	for k in 10:
		g._move(0, sp + Vector2(0, -10 + k))
		await process_frame
	g._up(0, sp)
	await wait(0.6)
	print("stove lit ", g.stove.lit, " burning ", g.stove.burning())
	await shot("f02_stove_lit")
	g._frost_night()
	var prot := []
	for e in g.pots:
		prot.append("%s:%d%s" % [e.plant.species_id, leaves_of(e.plant), "" if e.plant.alive else " dead"])
	print("protected: ", prot, " hurt ", g._frost_hurt)
	# lit at noon, it is out by night
	g.stove.add_log()
	g.stove.lit_at = 0.2
	g.day_t = 0.9
	await wait(0.2)
	print("lit at noon, burning at night: ", g.stove.burning())
	# a rainy winter night is milder
	g.weather.today = "rain"
	print("frost on a wet night ", g.frost_coming())
	# the whole night through: sleep and the morning thought
	g.weather.today = "snow"
	plant_set()
	g.stove.lit = false
	g._sleep()
	await wait(7.5)
	g.world.position.x = 0.0
	await wait(0.4)
	print("morning thought: ", g.senses.lines, " stove lit after dawn ", g.stove.lit)
	await shot("f03_morning")
	SaveGame.save(g)
	g.stove.add_log()
	g.stove.lit_at = 0.7
	SaveGame.save(g)
	g.stove.lit = false
	SaveGame.load_into(g)
	print("stove after reload ", g.stove.lit)
	SaveGame.wipe()
	print("FROST DONE")
	quit()
