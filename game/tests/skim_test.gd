extends SceneTree
## Scum and the skimmer: two whole sage plants simmered gently throw up a
## grey scum that gathers at the wall. The skimmer drawn slowly round the
## edge lifts it; swept fast it only stirs it back in. A bottle dipped in a
## muddy pot is cloudy, and a good answer in a muddy bottle comes back weak
## with a P.S. The crock settles it; the scum survives a save.
var g
var out := "/tmp/skimshots/"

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

func simmer(secs: float, temp := 0.75) -> void:
	var b: Brew = g.hearth.cauldron.brew
	var t := 0.0
	while t < secs:
		b.temp = temp
		await process_frame
		t += root.get_process_delta_time()

## Screen point for a spot on the brew, in liquid-disk units.
func disk_screen(d: Vector2) -> Vector2:
	var c: Cauldron = g.hearth.cauldron
	return c.get_global_transform_with_canvas() * c.from_disk(d)

func run() -> void:
	await wait(0.8)
	g.shop._knock_t = 9999.0
	var h: Hearth = g.hearth
	var c: Cauldron = h.cauldron
	var b: Brew = c.brew
	g.world.position.x = -(h.at(Hearth.CAULDRON_AT).x - g.vs.x * 0.55)
	g._clamp_world()
	await wait(0.4)
	await shot("s01_hook")
	# a clean pot, water, and two whole sage plants with the soil on
	c.empty_out()
	b.add_water(0.9)
	for i in 2:
		var p: Herb = g.make_specimen("sage", "plant", disk_screen(Vector2(0.2 * i, 0)))
		g.herbs.erase(p)
		c.drop_in(p)
	print("dropped in: impurity ", snappedf(b.impurity, 0.01), " scum ", snappedf(b.scum, 0.01))
	Engine.time_scale = 4.0
	await simmer(36.0)
	Engine.time_scale = 1.0
	await wait(0.5)
	print("after a quiet simmer: impurity ", snappedf(b.impurity, 0.01), " scum ", snappedf(b.scum, 0.01), " patches ", c.scum_layer.patches.size(),
		" mean r ", snappedf(c.scum_layer.patches.reduce(func(a, q): return a + (q.p as Vector2).length(), 0.0) / maxf(1.0, c.scum_layer.patches.size()), 0.01))
	await shot("s02_scum")
	print("taste: ", Senses.describe(b))
	var snap := b.snapshot()
	print("a bottle dipped now: impurity ", snappedf(snap.impurity, 0.01), " murky ", Requests.murky(snap))
	# the skimmer, slowly round the wall
	var sk: Skimmer = h.skimmer
	var grab_at: Vector2 = sk.get_global_transform_with_canvas() * Vector2(0, -260)
	var dish0: Vector2 = sk.get_global_transform_with_canvas() * Vector2.ZERO
	var off := grab_at - dish0
	g._down(0, grab_at)
	print("role ", g.touches[0].role)
	var scum0 := b.scum
	var water0 := b.water
	var steps := 0
	for lap in 2:
		for i in 90:
			var a := PI * 0.15 + TAU * float(i) / 90.0
			var d := Vector2(cos(a), sin(a)) * 0.68
			var fp := disk_screen(d) + off
			g._move(0, fp)
			b.temp = 0.75
			await process_frame
			steps += 1
			if sk.room() <= 0.02:
				break
		if lap == 0:
			print("one lap: carried ", snappedf(sk.carried, 0.01), " scum ", snappedf(b.scum, 0.01))
			await shot("s03_skimming")
			if sk.room() <= 0.02:
				# full: let go (into the fire) and take it up again
				g._up(0, g.touches[0].pos)
				await wait(0.6)
				print("emptied: carried ", sk.carried, " home ", sk.position.distance_to(sk.rest_pos) < 2.0)
				grab_at = sk.get_global_transform_with_canvas() * Vector2(0, -260)
				off = grab_at - sk.get_global_transform_with_canvas() * Vector2.ZERO
				g._down(0, grab_at)
	print("skimmed: scum ", snappedf(scum0, 0.01), " -> ", snappedf(b.scum, 0.01), " carried ", snappedf(sk.carried, 0.01), " water ", snappedf(water0, 0.01), " -> ", snappedf(b.water, 0.01))
	g._up(0, g.touches[0].pos if g.touches.has(0) else grab_at)
	await wait(0.6)
	print("let go: carried ", sk.carried, " held ", sk.held, " home ", sk.position.distance_to(sk.rest_pos) < 2.0)
	# more comes up; this time sweep it fast: it only stirs it back in
	Engine.time_scale = 4.0
	await simmer(20.0)
	Engine.time_scale = 1.0
	b.scum = 0.3
	await wait(0.2)
	var s_before := b.scum
	var i_before := b.impurity
	grab_at = sk.get_global_transform_with_canvas() * Vector2(0, -260)
	off = grab_at - sk.get_global_transform_with_canvas() * Vector2.ZERO
	g._down(0, grab_at)
	var el := 0.0
	var k := 0
	while el < 1.6:
		# round and round, fast (a lap every 0.6 s): stirring, not skimming
		var a := TAU * el / 0.6
		g._move(0, disk_screen(Vector2(cos(a), sin(a)) * 0.55) + off)
		b.temp = 0.75
		await process_frame
		el += root.get_process_delta_time()
		k += 1
		if k % 4 == 0:
			print("  fast v ", int(sk.vel.length()), " carried ", snappedf(sk.carried, 0.01), " scum ", snappedf(b.scum, 0.01), " imp ", snappedf(b.impurity, 0.01), " vortex ", snappedf(b.vortex, 0.1))
	g._up(0, g.touches[0].pos)
	await wait(1.0)
	print("swept fast: scum ", snappedf(s_before, 0.01), " -> ", snappedf(b.scum, 0.01), " impurity ", snappedf(i_before, 0.01), " -> ", snappedf(b.impurity, 0.01), " vortex now ", snappedf(b.vortex, 0.1))
	# a hard boil beats it in too
	var s2 := b.scum
	Engine.time_scale = 4.0
	await simmer(10.0, 1.0)
	Engine.time_scale = 1.0
	print("hard boil: scum ", snappedf(s2, 0.01), " -> ", snappedf(b.scum, 0.01))
	# a muddy bottle and a clean one
	var bt: Bottle = h.bottles[0]
	var good := {"point": Vector2(-1.4, 1.6), "color": Color(0.4, 0.6, 0.7), "thick": 0.0, "conc": 0.4, "awake": {"sleep": 0.5}, "strengths": {"sleep": 0.6}, "bane": 0.0, "herbs": ["sage"], "honey": 0.0, "spirit": 0.0}
	var muddy := good.duplicate(true)
	muddy["impurity"] = 0.45
	bt.fill(muddy, 1.0)
	bt.position = h.at(Vector2(2300, 600))
	bt.resting = true
	var bt2: Bottle = h.bottles[1]
	var clean := good.duplicate(true)
	clean["impurity"] = 0.0
	bt2.fill(clean, 1.0)
	bt2.position = h.at(Vector2(2380, 600))
	bt2.resting = true
	await wait(0.3)
	g.world.position.x = -(h.at(Vector2(2340, 0)).x - g.vs.x * 0.5)
	g._clamp_world()
	await wait(0.4)
	await shot("s04_bottles")
	var s: Shop = g.shop
	g._go_room(2)
	await wait(1.4)
	s._show("maud_sleep")
	await wait(1.0)
	print("muddy bottle offered ", s.offer(bt), " verdict ", s.pending[s.pending.size() - 1].verdict, " murky ", s.pending[s.pending.size() - 1].get("murky", false))
	# the crock settles it
	h.crock.empty_out()
	h.crock.pour_in(muddy, 0.5)
	var ci: float = h.crock.content.impurity
	h.crock.ferment()
	h.crock.ferment()
	print("crock: impurity ", snappedf(ci, 0.01), " -> ", snappedf(h.crock.content.impurity, 0.01))
	# scum survives a save
	b.scum = 0.2
	SaveGame.save(g)
	b.scum = 0.0
	SaveGame.load_into(g)
	print("scum after reload ", snappedf(g.hearth.cauldron.brew.scum, 0.01))
	g._sleep()
	await wait(7.5)
	while g.sleeping:
		await wait(0.5)
	for m in s.mail:
		print("note: ", " / ".join(m.lines))
	SaveGame.wipe()
	print("SKIM DONE")
	quit()
