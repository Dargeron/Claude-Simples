extends SceneTree
## End to end, by touch: pick sage leaves, carry them through to the pot,
## stir, bottle, carry the bottle to the door, deliver, sleep, read the note.
var g
var out := "/tmp/lshots/"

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

func scr(node: Node2D, local := Vector2.ZERO) -> Vector2:
	return node.get_global_transform_with_canvas() * local

func nav_tap(i: int, room: int) -> void:
	var p: Vector2 = g.nav.position + g.nav.button_pos(room)
	g._down(i, p)
	g._up(i, p)

func run() -> void:
	await wait(0.8)
	var sage: Plant = null
	var sage_e: Dictionary
	for e in g.pots:
		if e.plant.species_id == "sage":
			sage = e.plant
			sage_e = e
	# bring the sage into view
	g.world.position.x = clampf(-(sage.position.x - g.vs.x * 0.5), g.vs.x - g.world_w, 0.0)
	await wait(0.4)
	var carried := 0
	for k in 4:
		var l = sage._leaves[sage._leaves.size() - 1 - k * 2]
		var lp: Vector2 = sage.get_global_transform_with_canvas() * (l.pos + Vector2(sin(l.ang), -cos(l.ang)) * l.s * 0.5)
		g._down(0, lp)
		await wait(0.5)
		if g.touches[0].role != "herb":
			print("leaf ", k, " not picked: ", g.touches[0].role)
			g._up(0, lp)
			continue
		# hold the leaf, glide to the hearth with a second finger
		await path(0, lp, Vector2(900, 500), 0.2)
		nav_tap(1, 1)
		await wait(1.2)
		var c: Cauldron = g.hearth.cauldron
		var over := scr(c, c.liquid_center() + Vector2(-40 + k * 30, -40))
		await path(0, Vector2(900, 500), over, 0.3)
		g._up(0, over)
		await wait(0.4)
		carried += 1
		nav_tap(1, 0)
		await wait(1.2)
	print("leaves carried ", carried, " parts in pot ", g.hearth.cauldron.brew.parts.size())
	nav_tap(1, 1)
	await wait(1.2)
	await shot("l01_in_pot")
	# stir a little
	var h: Hearth = g.hearth
	var c2: Cauldron = h.cauldron
	g._down(2, scr(h.ladle))
	var cc := scr(c2, c2.liquid_center())
	for k in 60:
		var a := TAU * k / 20.0
		g._move(2, cc + Vector2(cos(a) * 90, sin(a) * 30))
		await process_frame
	g._up(2, cc)
	# let it simmer a good while
	for k in 400:
		c2.brew.step(0.25, h.fire.intensity, 0.0)
	await wait(0.5)
	await wait(1.5)
	print("awake ", c2.brew.awake, " temp ", c2.brew.temp)
	await shot("l02_brewed")
	# fill a bottle: pan to show the side table, grab, dip, lift
	g.world.position.x = -(g.garden_w + h.width() - g.vs.x)
	await wait(0.5)
	var b: Bottle = h.bottles[2]
	var bp := scr(b, Vector2(0, -60))
	g._down(3, bp)
	var over2 := scr(c2, c2.open_center() + Vector2(40, -30))
	await path(3, bp, over2, 0.6)
	await path(3, over2, over2 + Vector2(0, 50), 0.3)
	await wait(2.0)
	await path(3, over2 + Vector2(0, 50), over2 + Vector2(300, -250), 0.5)
	print("bottle level ", b.level, " awake ", b.content.get("awake", {}))
	# a visitor is waiting at the door: glide there holding the bottle
	g.shop._knock_t = 0.0
	await wait(0.5)
	nav_tap(4, 2)
	await wait(1.5)
	var vis := scr(g.shop.visitor, Vector2(0, -300))
	await path(3, over2 + Vector2(300, -250), vis, 0.5)
	await shot("l03_at_door")
	g._up(3, vis)
	await wait(1.0)
	print("coins ", g.shop.coins, " pending ", g.shop.pending.size())
	await shot("l04_delivered")
	g._sleep()
	await wait(7.0)
	print("mail ", g.shop.mail.size(), " rep ", g.shop.reputation)
	var m: Vector2 = scr(g.shop.mail_nodes[0]) if not g.shop.mail_nodes.is_empty() else Vector2.ZERO
	g._down(5, m)
	g._up(5, m)
	await wait(0.5)
	await shot("l05_note")
	SaveGame.wipe()
	quit()
