extends SceneTree
## Buy the still, pour a brew in, light the lamp, take what comes over.
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func scr(node: Node2D, local := Vector2.ZERO) -> Vector2:
	return node.get_global_transform_with_canvas() * local
func path(i: int, a: Vector2, b: Vector2, dur: float) -> void:
	var n := maxi(2, int(dur * 60))
	for k in n + 1:
		g._move(i, a.lerp(b, float(k) / n))
		await process_frame
func snap(n: String) -> void:
	await process_frame
	await process_frame
	root.get_viewport().get_texture().get_image().save_png("/tmp/still_%s.png" % n)
func run() -> void:
	await create_timer(0.8).timeout
	var sh: Shop = g.shop
	var h: Hearth = g.hearth
	var al: Alembic = h.alembic
	sh.coins = 30
	g.world.position.x = -(sh.ox + sh.width() - g.vs.x)
	await create_timer(0.4).timeout
	await snap("shelf")
	var sp := scr(sh.shelf, Vector2(Shop.StoreShelf.STILL_X, -60))
	g._down(0, sp)
	g._up(0, sp)
	print("owned ", al.owned, " coins ", sh.coins)
	# a soothing brew bottled, poured in at the cap
	var b: Bottle = h.bottles[0]
	var br := Brew.new()
	br.water = 0.8
	for i in 4:
		br.add_herb("sage", "leaf", {})
	br.add_herb("lace2", "leaf", {})
	for i in 300:
		br.step(0.25, 0.55, 0.0)
	b.fill(br.snapshot(), 1.0)
	print("bottle in: awake ", b.content.awake, " bane ", snappedf(b.content.bane, 0.01))
	g.world.position.x = -(g.garden_w + h.width() - g.vs.x)
	g._clamp_world()
	await create_timer(0.4).timeout
	var bp := scr(b, Vector2(0, -60))
	g._down(1, bp)
	var cap := scr(al, al._tex(Alembic.CAP) + Vector2(0, -160))
	await path(1, bp, cap, 0.4)
	await create_timer(3.0).timeout
	print("poured: still has ", snappedf(al.vol_in, 0.01), " bottle left ", snappedf(b.level, 0.01))
	g._up(1, cap)
	await create_timer(0.5).timeout
	var lp := al.to_global(al.lamp.position)
	var lps: Vector2 = al.get_viewport().get_canvas_transform() * lp
	g._down(2, lps)
	g._up(2, lps)
	print("lamp burning ", al.burn > 0.0)
	await create_timer(3.0).timeout
	await snap("running")
	for i in 400:
		al._process(0.1)
	print("came over ", snappedf(al.vol_out, 0.01), " awake ", al.content_out.get("awake", {}), " bane ", snappedf(al.content_out.get("bane", 0.0), 3))
	# dip an empty bottle in the jar
	var e: Bottle = h.bottles[1]
	e.level = 0.0
	e.content = {}
	var ep := scr(e, Vector2(0, -60))
	g._down(3, ep)
	var jm: Vector2 = al.get_viewport().get_canvas_transform() * al.jar.mouth_global() + Vector2(0, 30)
	await path(3, ep, jm, 0.4)
	await create_timer(1.5).timeout
	await snap("dipping")
	await path(3, jm, jm + Vector2(-200, 200), 0.3)
	g._up(3, jm + Vector2(-200, 200))
	print("drawn: level ", snappedf(e.level, 0.01), " awake ", e.content.get("awake", {}), " distilled ", e.content.get("distilled", false))
	SaveGame.save(g)
	SaveGame.load_into(g)
	print("reloaded owned ", al.owned, " out ", snappedf(al.vol_out, 0.01))
	SaveGame.wipe()
	quit()
