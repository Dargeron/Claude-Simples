extends SceneTree
## Front room playtest: a visitor knocks, gets a bottle, writes back next morning.
var g
var out := "/tmp/sshots/"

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

func scr(node: Node2D, local := Vector2.ZERO) -> Vector2:
	return node.get_global_transform_with_canvas() * local

func tap(i: int, p: Vector2) -> void:
	var e := InputEventScreenTouch.new()
	e.index = i
	e.position = p
	e.pressed = true
	g._unhandled_input(e)
	var e2 := InputEventScreenTouch.new()
	e2.index = i
	e2.position = p
	e2.pressed = false
	g._unhandled_input(e2)

func run() -> void:
	await wait(0.8)
	var s: Shop = g.shop
	g.world.position.x = -(g.shop.ox + g.shop.width() - g.vs.x)
	g._clamp_world()
	s._knock_t = 0.05
	await wait(2.0)
	await shot("s01_visitor")
	print("visitor request ", s.current)
	# brew something soothing and bottle it
	var b: Brew = g.hearth.cauldron.brew
	for k in 4:
		b.add_herb("sage", "leaf", {}, {})
	for k in 300:
		b.step(0.25, 0.55, 0.0)
	print("brew awake ", b.awake, " bane ", b.bane)
	var bt: Bottle = g.hearth.bottles[0]
	bt.fill(b.snapshot(), 1.0)
	bt.do_cork()
	bt.label.append({"pts": PackedVector2Array([Vector2(0.1, 0.5), Vector2(0.4, 0.3), Vector2(0.8, 0.6)]), "w": 0.05, "col": Color("3a2a1e")})
	# carry it over to the visitor and let go
	bt.position = s.at(Shop.STAND + Vector2(0, -320))
	bt.resting = true
	await wait(0.2)
	var bp := scr(bt, Vector2(0, -60))
	g._down(0, bp)
	print("bottle role ", g.touches[0].role)
	g._up(0, bp)
	await wait(0.5)
	await shot("s02_offered")
	await wait(1.5)
	print("coins ", s.coins, " pending ", s.pending)
	await shot("s03_paid")
	# the old herbal on the counter
	tap(1, scr(s.herbal))
	await wait(0.5)
	await shot("s04_herbal")
	tap(1, g.paper._buttons().filter(func(x): return x.id == "next")[0].pos)
	await wait(0.4)
	await shot("s05_herbal_lace")
	tap(1, g.paper._buttons().filter(func(x): return x.id == "next")[0].pos)
	await wait(0.4)
	await shot("s06_herbal_sage")
	tap(1, Vector2(10, 10))
	await wait(0.3)
	# night, and a note under the door
	g._sleep()
	await wait(7.0)
	print("mail ", s.mail.size(), " rep ", s.reputation)
	await shot("s07_morning_mail")
	tap(2, scr(s.mail_nodes[0]))
	await wait(0.5)
	await shot("s08_note")
	tap(2, Vector2(900, 600))
	await wait(0.3)
	SaveGame.wipe()
	quit()
