extends SceneTree
## Steeping jars under the worktable: sage leaves in, spirit poured over from
## the mantel, corked, shaken, and a week of nights; then drawn off into a
## bottle and given to Maud. A second jar left unshaken goes cloudy. Taps
## cork and uncork; the label opens. Tipped over the pail it empties.
var g
var out := "/tmp/steepshots/"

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

func scr(n: Node2D, lp := Vector2.ZERO) -> Vector2:
	return n.get_global_transform_with_canvas() * lp

func sleep_night() -> void:
	g._sleep()
	await wait(7.5)
	while g.sleeping:
		await wait(0.5)

func drop_herb_in(j: SteepJar, sp: String, kind: String) -> void:
	var at: Vector2 = scr(j, SteepJar.MOUTH + Vector2(0, -60))
	var h: Herb = g.make_specimen(sp, kind, at)
	h.lift()
	var hp: Vector2 = h.get_global_transform_with_canvas() * Vector2.ZERO
	g.touches[5] = {"pos": hp, "prev": hp, "start": hp + Vector2(0, -100), "vel": Vector2.ZERO, "role": "herb", "time": 0.6, "herb": h}
	g._up(5, hp)

func tap(p: Vector2) -> void:
	g._down(0, p)
	await process_frame
	g._up(0, p)
	await process_frame

func run() -> void:
	await wait(0.8)
	g.shop._knock_t = 9999.0
	var h: Hearth = g.hearth
	var j: SteepJar = h.jars[0]
	var j2: SteepJar = h.jars[1]
	g.world.position.x = -(h.at(Vector2(0, 0)).x - 40.0)
	g._clamp_world()
	await wait(0.6)
	await shot("j01_jars")
	for i in 3:
		drop_herb_in(j, "sage", "leaf")
	drop_herb_in(j2, "sage", "leaf")
	drop_herb_in(j2, "sage", "leaf")
	print("in the jar: ", j.pieces.map(func(p): return p.species + " " + p.kind), " herbs loose ", g.herbs.size())
	# spirit from the mantel: carried over and held still above the mouth
	var st: Store = h.spirit
	var lv0 := st.level
	var sp0: Vector2 = scr(st)
	g._down(0, sp0)
	print("store role ", g.touches[0].role)
	var target: Vector2 = scr(j, SteepJar.MOUTH + Vector2(40, -260))
	for k in 10:
		g._move(0, sp0.lerp(target, (k + 1) / 10.0))
		await process_frame
	var tt := 0.0
	var k3 := 0
	while tt < 6.0 and j.liquid() < 0.6:
		g._move(0, target)
		await process_frame
		tt += root.get_process_delta_time()
		k3 += 1
		if k3 % 5 == 0:
			print("  pour: store at ", (st.global_position - j.global_position).round(), " above ", j.above(st.global_position), " still ", snappedf(st.still, 0.1), " pouring ", st.pouring, " level ", snappedf(st.level, 0.01), " jar ", snappedf(j.liquid(), 0.01), " pot spirit ", snappedf(h.cauldron.brew.spirit, 0.01))
	await shot("j02_pouring")
	g._up(0, target)
	await wait(0.8)
	print("poured: jar ", snappedf(j.liquid(), 0.01), " store ", snappedf(lv0, 0.01), " -> ", snappedf(st.level, 0.01))
	j2.add_spirit(0.6)
	# cork them
	await tap(scr(j, Vector2(0, -300)))
	await wait(0.5)
	await tap(scr(j2, Vector2(0, -300)))
	await wait(0.5)
	print("corked ", j.corked, " ", j2.corked)
	# a herb won't go in a corked jar
	drop_herb_in(j, "sage", "leaf")
	print("into a corked jar: pieces ", j.pieces.size(), " says ", g.senses.lines)
	# shake it: quick back and forth
	var jp: Vector2 = scr(j, Vector2(0, -150))
	g._down(0, jp)
	print("jar role ", g.touches[0].role)
	var el := 0.0
	var k2 := 0
	while el < 2.0 and not j.shaken_today:
		var dx := 220.0 if (k2 / 2) % 2 == 0 else -220.0
		g._move(0, g.touches[0].pos + Vector2(dx, 0))
		await process_frame
		el += root.get_process_delta_time()
		k2 += 1
	print("shaken today ", j.shaken_today, " after ", snappedf(el, 0.01), "s")
	await shot("j03_shaking")
	g._up(0, g.touches[0].pos)
	await wait(0.6)
	print("home again ", j.position.distance_to(j.home) < 2.0)
	for n in 7:
		j.shaken_today = true
		await sleep_night()
		print("night ", n + 1, ": ext ", snappedf(j.ext, 0.01), " awake ", j.brew.awake.keys(), " unshaken jar: impurity ", snappedf(j2.brew.impurity, 0.01))
	g.world.position.x = -(h.at(Vector2(0, 0)).x - 40.0)
	g._clamp_world()
	await wait(0.6)
	await shot("j04_week")
	# uncork and draw some off into a bottle
	await tap(scr(j, Vector2(0, -300)))
	await wait(0.4)
	var b: Bottle = h.bottles[0]
	b.position = h.at(Vector2(1020, 1100))
	b.resting = true
	await wait(0.3)
	var bp: Vector2 = scr(b, Vector2(0, -40))
	g._down(1, bp)
	print("bottle role ", g.touches[1].role)
	var mouth: Vector2 = scr(j, SteepJar.MOUTH + Vector2(0, 40))
	var grip_off: Vector2 = bp - scr(b, Vector2(0, -60))
	for k in 8:
		g._move(1, bp.lerp(mouth + grip_off, (k + 1) / 8.0))
		await process_frame
	tt = 0.0
	while tt < 4.0 and b.level < 0.95:
		g._move(1, mouth + grip_off)
		await process_frame
		tt += root.get_process_delta_time()
	await shot("j05_drawing")
	g._up(1, g.touches[1].pos)
	await wait(0.6)
	print("bottle ", snappedf(b.level, 0.01), " awake ", b.content.get("awake", {}), " spirit ", snappedf(b.content.get("spirit", 0.0), 0.01), " keeps ", Requests.keeps(b.content), " jar left ", snappedf(j.liquid(), 0.01))
	print("judged for Maud: ", Requests.judge(Requests.get_req("maud_sleep"), b.content), "; for a frail one: ", Requests.judge({"accept": ["soothing", "sleep"], "pure": true}, b.content))
	# the label
	await tap(scr(j, Vector2(0, -120)))
	await wait(0.4)
	print("label open ", g.paper.is_open(), " mode ", g.paper.mode)
	g.paper.close()
	await wait(0.3)
	# saved and back
	SaveGame.save(g)
	var e0 := j.ext
	j.ext = 0.0
	j2.impurity = 0.0
	SaveGame.load_into(g)
	print("after reload: ext ", snappedf(j.ext, 0.01), " (was ", snappedf(e0, 0.01), ") corked ", j.corked, " pieces ", j.pieces.size(), " cloudy jar ", snappedf(j2.impurity, 0.01))
	# tip the cloudy one out into the pail
	var m0: float = g.pail.mass
	await tap(scr(j2, Vector2(0, -300)))
	var p2: Vector2 = scr(j2, Vector2(0, -150))
	g._down(0, p2)
	var over: Vector2 = scr(g.pail, g.pail.open_center() + Vector2(0, -120)) + (p2 - scr(j2, SteepJar.MOUTH))
	for k in 10:
		g._move(0, p2.lerp(over, (k + 1) / 10.0))
		await process_frame
	g._up(0, over)
	await wait(0.6)
	print("tipped out: jar empty ", j2.is_empty(), " pail ", snappedf(m0, 0.01), " -> ", snappedf(g.pail.mass, 0.01))
	# a honey of chamomile flowers, for the very young
	await wait(0.6)
	for i in 3:
		drop_herb_in(j2, "cham", "flower")
	j2.add_honey(0.5)
	j2.toggle_cork()
	for n in 10:
		j2.shaken_today = true
		j2.night()
	var hs := j2.snapshot()
	print("honey of chamomile: ext ", snappedf(j2.ext, 0.01), " awake ", hs.awake, " honey ", snappedf(hs.honey, 0.01), " keeps ", Requests.keeps(hs),
		"; judged for a little one (mild, pure, sweet): ", Requests.judge({"accept": ["soothing", "sleep"], "mild": true, "pure": true, "sweet": true}, hs))
	g.world.position.x = -(h.at(Vector2(0, 0)).x - 40.0)
	g._clamp_world()
	await wait(0.5)
	await shot("j06_honey")
	SaveGame.wipe()
	print("STEEP DONE")
	quit()
