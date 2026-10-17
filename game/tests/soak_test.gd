extends SceneTree
## Many days in a row with a little done each day: do objects, nodes, herbs,
## mail or anything else pile up? Prints counts every few days.
var g

func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()

func wait(s: float) -> void:
	await create_timer(s).timeout

func run() -> void:
	await wait(1.0)
	var days := int(OS.get_environment("SOAK_DAYS")) if OS.get_environment("SOAK_DAYS") != "" else 60
	for d in days:
		# a little of everything: pick a leaf, visit rooms, save
		for e in g.pots:
			var pl: Plant = e.plant
			if pl.alive and not pl._leaves.is_empty() and randf() < 0.5:
				var h: Herb = g._spawn_herb(pl.pick_leaf(pl._leaves[0]))
				h.position.x += randf_range(-50, 50)
		for room in [0, 1, 2, 3, 4]:
			g.world.position.x = g._room_x(room)
			g._clamp_world()
			await wait(0.15)
		if d % 3 == 0:
			SaveGame.save(g)
		g.day_t = 0.9
		g._sleep()
		await wait(7.2)
		while g.sleeping:
			await wait(0.3)
		if d % 5 == 4:
			print("day %3d objects %6d nodes %5d herbs %3d mail %2d pending %d coins %d rep %d orphans %d" % [g.day, Performance.get_monitor(Performance.OBJECT_COUNT), Performance.get_monitor(Performance.OBJECT_NODE_COUNT), g.herbs.size(), g.shop.mail.size(), g.shop.pending.size(), g.shop.coins, g.shop.reputation, Performance.get_monitor(Performance.OBJECT_ORPHAN_NODE_COUNT)])
	SaveGame.wipe()
	print("SOAK DONE")
	quit()
