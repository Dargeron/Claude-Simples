extends SceneTree
## The crock: pour a brew in by hand, let nights pass, draw some off, tip it out.
var g
var out := "/tmp/kshots/"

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

func report(tag: String) -> void:
	var k: Crock = g.hearth.crock
	var sn := k.snapshot()
	print("%s vol %.2f age %.0f sour %.0f point %s awake %s bane %.2f" % [tag, k.vol, k.age, k.sour, sn.get("point", Vector2.ZERO), sn.get("awake", {}), sn.get("bane", 0.0)])

func run() -> void:
	await wait(0.8)
	var h: Hearth = g.hearth
	var c: Cauldron = h.cauldron
	var k: Crock = h.crock
	# a soothing brew in the pot: four sage leaves, gently warmed
	c.brew.reset()
	c.brew.water = 0.8
	c.brew.temp = 0.45
	for i in 4:
		c.brew.add_herb("sage", "leaf", {})
	for i in 300:
		c.brew.step(0.25, 0.55, 0.0)
	print("pot awake ", c.brew.awake)
	g.world.position.x = -(g.garden_w + 200.0)
	g._clamp_world()
	await wait(0.6)
	await shot("k01_crock_empty")
	# fill two bottles from the pot by hand and pour each into the crock
	for bi in 2:
		g.world.position.x = -(g.garden_w + h.width() - g.vs.x)
		g._clamp_world()
		await wait(0.4)
		var b: Bottle = h.bottles[bi]
		var bp := scr(b, Vector2(0, -60))
		g._down(3, bp)
		var over := scr(c, c.open_center() + Vector2(40, -30))
		await path(3, bp, over, 0.5)
		await path(3, over, over + Vector2(0, 50), 0.3)
		await wait(2.0)
		var lift := over + Vector2(0, -250)
		await path(3, over + Vector2(0, 50), lift, 0.4)
		print("bottle ", bi, " level ", b.level, " awake ", b.content.get("awake", {}))
		# glide left to the crock, holding the bottle
		g.world.position.x = -(g.garden_w + 200.0)
		g._clamp_world()
		await wait(0.3)
		var above := scr(k, k.open_center() + Vector2(-30, -260))
		await path(3, lift, above, 0.5)
		await wait(3.5)
		if bi == 0:
			await shot("k02_pouring")
		print("after pour bottle level ", b.level, " above ", k.above(b.mouth_global()), " want_pour ", b.want_pour, " still ", b.get_meta("still", -1.0), " dip ", b.want_dip, " held ", b.held, " role ", g.touches[3].role, " vel ", g.touches[3].vel, " pouring ", b.pouring, " tilt ", b.tilt)
		var away := above + Vector2(560, -200)
		await path(3, above, away, 0.3)
		g._up(3, away)
		await wait(0.8)
	report("poured")
	await shot("k03_full")
	for n in 9:
		g._sleep()
		await wait(7.5)
		report("night %d" % (n + 1))
		if n in [0, 3, 5, 8]:
			g.world.position.x = -(g.garden_w + 200.0)
			g._clamp_world()
			await wait(0.4)
			var mp := scr(k, k.open_center())
			g._down(6, mp)
			await process_frame
			g._up(6, mp)
			await wait(0.3)
			print("  taste: ", g.senses.lines)
			await shot("k04_night%d" % (n + 1))
	# draw some off with an empty bottle
	var e: Bottle = h.bottles[3]
	e.level = 0.0
	e.content = {}
	g.world.position.x = -(g.garden_w + h.width() - g.vs.x)
	g._clamp_world()
	await wait(0.4)
	var ep := scr(e, Vector2(0, -60))
	g._down(4, ep)
	g.world.position.x = -(g.garden_w + 200.0)
	g._clamp_world()
	await wait(0.3)
	var into := scr(k, k.open_center() + Vector2(0, 10))
	await path(4, ep, into, 0.5)
	await path(4, into, into + Vector2(0, 30), 0.3)
	await wait(1.5)
	await shot("k05_dipping")
	var gp: Vector2 = e.global_position + Vector2(0, -60.0 * e.global_scale.y)
	print("dip dbg in_mouth ", k.in_mouth(gp), " d ", (k.to_local(gp) - k.open_center()) / Crock.OPEN_R, " want_dip ", e.want_dip, " held ", e.held, " level ", e.level, " mouth_l ", k.to_local(e.mouth_global()), " liq_c ", k.liquid_center(), " vol ", k.vol, " role ", g.touches[4].role)
	await path(4, into + Vector2(0, 30), into + Vector2(200, -300), 0.4)
	print("drawn off level ", e.level, " content awake ", e.content.get("awake", {}), " bane ", e.content.get("bane", 0.0), " corked ", e.cork)
	g._up(4, into + Vector2(200, -300))
	await wait(0.4)
	# rock the crock to tip it out
	var kb := scr(k, Vector2(0, -60))
	g._down(5, kb)
	print("crock touch role ", g.touches[5].role)
	print("before tip vol ", k.vol)
	await path(5, kb, kb + Vector2(330, 0), 0.4)
	print("tip angle ", k.tip_angle, " vol ", k.vol, " stream a ", g.hearth.crock_stream.alpha)
	await wait(0.6)
	print("tip angle ", k.tip_angle, " vol ", k.vol, " stream a ", g.hearth.crock_stream.alpha)
	await shot("k06_tipping")
	await wait(3.0)
	g._up(5, kb + Vector2(330, 0))
	await wait(0.8)
	report("tipped")
	SaveGame.wipe()
	quit()
