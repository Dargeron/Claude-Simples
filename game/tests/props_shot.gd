extends SceneTree
## The painted props: packets on the bench (bought, the pedlar's, your own
## twist of wild seed, an empty one), the notebook, firewood held and lying,
## logs on the fire fresh and half burnt, and the pedlar's basket.
var g
var out := "/tmp/propshots/"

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
	# the bench: what's there plus a blue one, a wild one with a scribbled label, an empty one
	var d: SeedPacket = g._add_packet("crocus", 3)
	d.dodgy = true
	var w: SeedPacket = g._add_packet("lace", 5, true)
	w.label = [{"pts": [Vector2(0.1, 0.5), Vector2(0.3, 0.3), Vector2(0.5, 0.6), Vector2(0.8, 0.4)], "col": Color("2a2a4a"), "w": 0.06}, {"pts": [Vector2(0.15, 0.8), Vector2(0.85, 0.75)], "col": Color("2a2a4a"), "w": 0.05}]
	var e: SeedPacket = g._add_packet("bell", 0)
	g._layout_packets()
	print("packets ", g.packets.map(func(p): return "%s%s%s:%d" % [p.species_id, "*" if p.dodgy else "", "~" if p.wild else "", p.seeds]))
	g.world.position.x = 0.0
	g._clamp_world()
	await wait(0.6)
	await shot("p01_bench")
	# hit test still lands on each packet
	for p in g.packets:
		var sp: Vector2 = p.get_global_transform_with_canvas() * Vector2(0, -60)
		if not p.hit(p.get_global_transform() * Vector2(0, -60)):
			print("MISS ", p.species_id)
	# the hearth: a fire with two logs, one fresh, one half gone
	var h: Hearth = g.hearth
	h.fire.add_log(true)
	h.fire.add_log(true)
	h.fire.fuel = 1.4
	h.fire.intensity = 0.7
	h.fire.logs[0].burn = 0.6
	var wood := h.spawn_wood(Vector2(h.ox + 1500.0, 900.0))
	wood.resting = false
	wood.vel = Vector2(80, 0)
	g.world.position.x = -(g.garden_w + 200.0)
	g._clamp_world()
	await wait(1.4)
	await shot("p02_hearth")
	print("wood resting ", wood.resting, " at ", wood.position.round())
	g.world.position.x = -(g.garden_w - 200.0)
	g._clamp_world()
	await wait(0.4)
	await shot("p03_notebook")
	# the pedlar
	var s: Shop = g.shop
	g.day = 21
	g.season = Seasons.of_day(21)
	s.morning(21)
	g.world.position.x = -(s.ox + s.width() - g.vs.x)
	g._clamp_world()
	g._go_room(2)
	await wait(1.6)
	await shot("p04_basket")
	SaveGame.wipe()
	print("PROPS DONE")
	quit()
