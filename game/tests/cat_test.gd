extends SceneTree
## Mouse through the day: under the bench, on the doorstep, in the shop, on
## the hearth stone. Tap her; she purrs. She walks off when it's time.
var g
var out := "/tmp/catshots/"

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

func look_at_cat() -> void:
	g.world.position.x = -(g.cat.position.x - g.vs.x * 0.5)
	g._clamp_world()
	await wait(0.3)

func run() -> void:
	await wait(0.8)
	var c: Cat = g.cat
	g.weather.today = "fair"
	print("start spot ", c.spot, " pose ", c.pose, " day_t ", snappedf(g.day_t, 0.01))
	var times := {"glass": 0.1, "lane": 0.4, "shop": 0.7, "hearth": 0.9}
	for sp in times:
		g.day_t = times[sp]
		# look away so she moves without walking
		g.world.position.x = -(g.river.ox + 500.0)
		g._clamp_world()
		await wait(1.3)
		await look_at_cat()
		c._fade = 1.0
		print("t ", times[sp], " spot ", c.spot, " pose ", c.pose, " pos ", c.position.round(), " screen ", c.get_global_transform_with_canvas().origin.round())
		await shot("c_" + sp)
	# tap her
	g.day_t = 0.7
	g.world.position.x = -(g.river.ox + 500.0)
	g._clamp_world()
	await wait(1.3)
	await look_at_cat()
	var cp: Vector2 = c.get_global_transform_with_canvas() * Vector2(0, -80)
	g._down(0, cp)
	await process_frame
	print("role ", g.touches[0].role)
	g._up(0, cp)
	await wait(0.3)
	print("petted pose ", c.pose, " met ", c.met, " says ", g.senses.lines)
	await shot("c_pet")
	# time moves on while you watch: she walks off
	await wait(3.5)
	g.day_t = 0.9
	await wait(1.5)
	print("walking ", not c._walk.is_empty(), " pose ", c.pose)
	await shot("c_walk")
	await wait(7.0)
	print("arrived ", c.spot, " walking ", not c._walk.is_empty())
	# a visitor calls her to the shop
	g.day_t = 0.3
	g.shop._knock_t = 0.01
	await wait(1.0)
	g.world.position.x = 0.0
	await wait(1.5)
	print("visitor waiting ", g.shop.waiting(), " cat spot ", c.spot)
	SaveGame.save(g)
	c.met = false
	SaveGame.load_into(g)
	print("met after reload ", c.met)
	SaveGame.wipe()
	print("CAT DONE")
	quit()
