extends SceneTree
## The lane: glide there, pick a wild leaf and smell it, uproot a plant,
## sleep, see what came back, gather wild seed into a paper of its own.
var g
var out := "/tmp/lnshots/"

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
	var ln: Lane = g.lane
	print("world_w ", g.world_w, " lane.ox ", ln.ox, " species ", ln.wild.map(func(e): return e.plant.species_id))
	# glide to the lane with the nav
	var np: Vector2 = g.nav.position + g.nav.button_pos(3)
	g._down(0, np)
	g._up(0, np)
	await wait(2.0)
	print("nav current ", g.nav.current, " world x ", g.world.position.x)
	await shot("n01_lane")
	g.world.position.x = -(ln.ox + 1100.0)
	g._clamp_world()
	await wait(0.6)
	await shot("n02_lane_mid")
	# pick a leaf from a front-row plant by holding it
	var e0: Dictionary = {}
	for e in ln.wild:
		if e.row == 0 and e.plant.position.x > -g.world.position.x + 200 and e.plant.position.x < -g.world.position.x + 1700:
			e0 = e
			break
	var pl: Plant = e0.plant
	var l = pl._leaves[pl._leaves.size() - 1]
	var lp: Vector2 = pl.get_global_transform_with_canvas() * (l.pos + Vector2(sin(l.ang), -cos(l.ang)) * l.s * 0.5)
	g._down(1, lp)
	await wait(0.6)
	print("picked role ", g.touches[1].role, " from ", pl.species_id)
	await path(1, lp, lp + Vector2(0, 120), 0.3)
	g._up(1, lp + Vector2(0, 120))
	await wait(1.2)
	# tap the loose leaf to smell it
	var h: Herb = g.herbs[g.herbs.size() - 1]
	var hp: Vector2 = h.get_global_transform_with_canvas() * Vector2.ZERO
	g._down(2, hp)
	await process_frame
	g._up(2, hp)
	await wait(0.4)
	print("sniff: ", g.senses.lines, " herb ", h.species_id)
	await shot("n03_sniff")
	# uproot another by tugging at its base
	var e1: Dictionary = {}
	for e in ln.wild:
		if e.row == 0 and e != e0 and e.plant.position.x > -g.world.position.x + 100 and e.plant.position.x < -g.world.position.x + 1800:
			e1 = e
	var up: Plant = e1.plant
	g._uproot(up)
	print("uprooted ", up.species_id, " alive ", up.alive)
	await wait(1.0)
	# pollinate a wild flower with its own kind, by hand, and sleep twice
	var fl_plant: Plant = null
	for e in ln.wild:
		var p: Plant = e.plant
		if p.alive and not p._flowers.is_empty():
			fl_plant = p
			break
	if fl_plant:
		var f = fl_plant._flowers[0]
		fl_plant.pollinate(f, fl_plant.species_id)
		print("pollinated ", fl_plant.species_id)
	for n in 2:
		g._sleep()
		await wait(7.5)
	print("after nights: uprooted slot now ", up.species_id, " alive ", up.alive, " clock ", snappedf(up.clock, 0.01))
	# gather the seed
	var got := false
	if fl_plant:
		for f2 in fl_plant._flowers:
			if f2.ref.has("seed"):
				g._harvest_seeds(fl_plant.take_seeds(f2), true)
				got = true
				break
	print("seed gathered ", got, " packets ", g.packets.map(func(sp): return "%s%s:%d" % [sp.species_id, "(wild)" if sp.wild else "", sp.seeds]))
	g.world.position.x = -(ln.ox + 1100.0)
	g._clamp_world()
	await wait(0.6)
	await shot("n04_next_day")
	# the packets on the bench, and write on the wild one
	g.world.position.x = 0.0
	await wait(0.5)
	var wsp: SeedPacket = null
	for sp in g.packets:
		if sp.wild:
			wsp = sp
	if wsp:
		var pp: Vector2 = wsp.get_global_transform_with_canvas() * Vector2(0, -60)
		g._down(3, pp)
		await process_frame
		g._up(3, pp)
		await wait(0.4)
		print("label open ", g.paper.mode)
		wsp.label.append({"pts": PackedVector2Array([Vector2(0.1, 0.5), Vector2(0.4, 0.3), Vector2(0.8, 0.6)]), "w": 0.05, "col": Color(0.2, 0.15, 0.1)})
		await shot("n05_label")
		g.paper.close()
		await wait(0.4)
	await shot("n06_bench")
	# a cross on the bench: lace pollen on a sage flower
	var pa: Plant = null
	var pb: Plant = null
	for e in g.pots:
		if e.plant.species_id == "sage" and pa == null:
			pa = e.plant
		if e.plant.species_id == "lace" and pb == null:
			pb = e.plant
	if pa and pb and not pa._flowers.is_empty():
		var fa = pa._flowers[0]
		pa.pollinate(fa, pb.species_id)
		pa.ripen()
		for f3 in pa._flowers:
			if f3.ref.has("seed"):
				g._harvest_seeds(pa.take_seeds(f3))
				break
		print("cross packets ", g.packets.map(func(sp): return "%s%s:%d" % [sp.species_id, "(paper)" if sp.wild else "", sp.seeds]))
	SaveGame.save(g)
	var d := SaveGame.load_into(g)
	print("reloaded ", d, " lane ", g.lane.to_save().size())
	SaveGame.wipe()
	quit()
