extends SceneTree
## Pull a wild plant up in the lane, carry it home and let go of it over an
## empty pot: it takes, set back and sulking, and comes up the same plant.
var g
var out := "/tmp/tpshots/"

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

func carry_to_pot(h: Herb, e: Dictionary) -> void:
	g.world.position.x = 0.0
	await wait(0.3)
	var pot: Pot = e.pot
	h.lift()
	h.held = false
	h.resting = true
	h.global_position = Vector2(pot.global_position.x, pot.soil_world_y() - 160.0)
	await process_frame
	var cp: Vector2 = h.get_global_transform_with_canvas() * Vector2.ZERO
	g._down(0, cp)
	await wait(0.2)
	print("role ", g.touches[0].role)
	# carried down onto the soil, not just tapped
	for k in 12:
		g._move(0, cp + Vector2(0, 4.0 * k))
		await process_frame
	g._up(0, cp + Vector2(0, 48.0))
	await wait(0.4)

func run() -> void:
	await wait(0.8)
	# empty the first pot
	var e0: Dictionary = g.pots[0]
	if e0.plant.alive:
		g._uproot(e0.plant)
		await wait(0.2)
		var junk: Herb = g.herbs.pop_back()
		junk.queue_free()
	print("pot 0 alive ", e0.plant.alive, " empty ", e0.pot.empty)
	# up the lane, pull a wild plant
	var ln: Lane = g.lane
	g.world.position.x = -(ln.ox + 150.0)
	await wait(0.4)
	var wp: Plant = null
	for e in ln.wild:
		if e.plant.alive and e.row == 0:
			wp = e.plant
			break
	var sp: String = wp.species_id
	var sd: int = wp.plant_seed
	var ck: float = wp.clock
	g._uproot(wp)
	await wait(1.0)
	var h: Herb = g.herbs[g.herbs.size() - 1]
	print("pulled ", sp, " seed ", sd, " clock ", snappedf(ck, 0.01), " herb kind ", h.kind, " data clock ", h.data.get("clock", -1))
	await carry_to_pot(h, e0)
	var pl: Plant = e0.plant
	print("transplanted alive ", pl.alive, " species ", pl.species_id, " same seed ", pl.plant_seed == sd, " clock ", snappedf(pl.clock, 0.01), " stress ", snappedf(pl.stress, 0.01), " herb gone ", not g.herbs.has(h))
	await wait(1.0)
	await shot("t01_transplanted")
	# a wilted one does not take
	g._uproot(g.pots[1].plant)
	await wait(0.2)
	var dead: Herb = g.herbs[g.herbs.size() - 1]
	var e1: Dictionary = g.pots[1]
	print("pot 1 alive ", e1.plant.alive)
	dead.freshness = 0.1
	await carry_to_pot(dead, e1)
	print("wilted took ", e1.plant.alive, " herb still here ", g.herbs.has(dead))
	# a sprig of sage roots; a sprig of lace does not
	var src: Plant = null
	for e in g.pots:
		if e.plant.alive and e.plant.species_id in ["sage", "sage2"]:
			src = e.plant
	var empty2: Dictionary = {}
	for e in g.pots:
		if not e.plant.alive:
			empty2 = e
	if src and not empty2.is_empty():
		var node: Dictionary = {}
		for n in src.nodes:
			if n != src.root_node and n.depth >= 1 and not n.get("cut", false):
				node = n
				break
		if node.is_empty():
			node = src.nodes[src.nodes.size() - 1]
		var sprig: Herb = g._spawn_herb(src.cut_node(node), src.scale.x)
		await wait(0.2)
		await carry_to_pot(sprig, empty2)
		print("cutting of ", src.species_id, " took ", empty2.plant.alive, " species ", empty2.plant.species_id, " same seed ", empty2.plant.plant_seed == src.plant_seed, " clock ", snappedf(empty2.plant.clock, 0.01))
	else:
		print("no sage or no empty pot for the cutting")
	# a plant lying by an empty pot, only tapped to smell: stays where it is
	var e3: Dictionary = {}
	for e in g.pots:
		if not e.plant.alive:
			e3 = e
	if not e3.is_empty():
		var lp: Plant = null
		for e in g.pots:
			if e.plant.alive and e.plant.species_id != "":
				lp = e.plant
		if lp:
			g._uproot(lp)
			await wait(0.2)
			var lying: Herb = g.herbs[g.herbs.size() - 1]
			lying.global_position = Vector2(e3.pot.global_position.x, e3.pot.soil_world_y() - 60.0)
			lying.resting = true
			await process_frame
			var tp: Vector2 = lying.get_global_transform_with_canvas() * Vector2.ZERO
			g._down(3, tp)
			await process_frame
			g._up(3, tp)
			await wait(0.3)
			print("tap over pot planted it: ", e3.plant.alive)
	# a night or two and it recovers
	for n in 2:
		g._sleep()
		await wait(7.5)
	print("after nights clock ", snappedf(pl.clock, 0.01), " stress ", snappedf(pl.stress, 0.01))
	g.world.position.x = 0.0
	await wait(0.5)
	await shot("t02_two_days")
	SaveGame.save(g)
	var ok: bool = SaveGame.load_into(g)
	print("reload ", ok, " species ", g.pots[0].plant.species_id, " alive ", g.pots[0].plant.alive)
	print("TRANSPLANT DONE")
	SaveGame.wipe()
	quit()
