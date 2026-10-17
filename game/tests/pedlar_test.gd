extends SceneTree
## Fair day: the pedlar's basket by the door, buy a packet, the note on the
## mat, the blue packet on the bench, save and reload, gone the next day.
var g
var out := "/tmp/pdshots/"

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
	var s: Shop = g.shop
	print("day 1 basket visible ", s.basket.visible, " fair(7) ", Shop.is_fair(7), " fair(1) ", Shop.is_fair(1), " fair(14) ", Shop.is_fair(14))
	# summer fair, so the saffron is in it
	g.day = 21
	g.season = Seasons.of_day(21)
	s.coins = 12
	s.bowl.count = 12
	s.morning(21)
	print("wares ", s.basket_items, " mail ", s.mail.size(), " seen ", s.basket_seen)
	await wait(0.2)
	print("nav alert ", g.nav.alert)
	g.world.position.x = -(s.ox + s.width() - g.vs.x)
	g._clamp_world()
	await wait(0.6)
	# the door view, as the nav button shows it
	g._go_room(2)
	await wait(1.5)
	var bx: float = s.basket.get_global_transform_with_canvas().origin.x
	print("basket on screen ", bx > 165 and bx < g.vs.x - 165, " at ", round(bx))
	await shot("p01_basket")
	print("seen after visit ", s.basket_seen)
	# buy the first (the saffron), then try one too dear
	var p0: SeedPacket = s.basket.packets[0]
	var bp: Vector2 = p0.get_global_transform_with_canvas() * Vector2(0, -60)
	g._down(0, bp)
	await process_frame
	g._up(0, bp)
	await wait(0.4)
	print("after buy coins ", s.coins, " sold ", s.basket_items[0].sold, " senses ", g.senses.lines)
	await shot("p02_bought")
	s.coins = 1
	s.bowl.count = 1
	var p1: SeedPacket = s.basket.packets[1]
	var bp1: Vector2 = p1.get_global_transform_with_canvas() * Vector2(0, -60)
	g._down(0, bp1)
	await process_frame
	g._up(0, bp1)
	await wait(0.3)
	print("too dear: coins ", s.coins, " sold ", s.basket_items[1].sold)
	# the packet on the bench, blue
	var dp: SeedPacket = null
	for sp in g.packets:
		if sp.dodgy:
			dp = sp
	print("bench packet ", dp.species_id if dp else "none", " seeds ", dp.seeds if dp else 0)
	g.world.position.x = 0.0
	await wait(0.5)
	await shot("p03_bench")
	# sow it many times over: how often the lookalike comes up
	var twins := 0
	var n := 0
	var e0: Dictionary = g.pots[0]
	for k in 60:
		e0.plant.alive = false
		dp.seeds = 3
		g._try_sow(dp, e0.pot.position + Vector2(0, -60))
		n += 1
		if e0.plant.species_id == "crocus2":
			twins += 1
	print("dodgy sown ", n, " twins ", twins)
	# the tin does not top up the pedlar's packet
	s.coins = 9
	var before := dp.seeds
	for sp in g.packets:
		if not sp.dodgy and not sp.wild:
			sp.seeds = 9
	s.buy(s.tin.global_position)
	print("tin skipped dodgy ", dp.seeds == before)
	# save and reload, basket and blue packet kept
	SaveGame.save(g)
	s.basket_items = []
	dp.dodgy = false
	var ok: bool = SaveGame.load_into(g)
	var dodgy_after := false
	for sp in g.packets:
		if sp.dodgy:
			dodgy_after = true
	print("reload ", ok, " basket ", s.basket_items.size(), " sold0 ", s.basket_items[0].sold if not s.basket_items.is_empty() else "-", " dodgy kept ", dodgy_after, " visible ", s.basket.visible)
	# the next morning it is gone
	s.morning(22)
	print("day 22 basket visible ", s.basket.visible)
	# crocus in flower, both kinds, for a look
	g.pots[0].plant.set_species("crocus", 1.4, 501)
	g.pots[1].plant.set_species("crocus2", 1.4, 502)
	g.pots[0].pot.empty = false
	g.pots[1].pot.empty = false
	g.world.position.x = 0.0
	await wait(1.0)
	await shot("p04_crocus")
	SaveGame.wipe()
	print("PEDLAR DONE")
	quit()
