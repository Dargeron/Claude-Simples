extends SceneTree
## Scraps into the pail, two nights, compost onto a pot, and what it carries.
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
	root.get_viewport().get_texture().get_image().save_png("/tmp/pail_%s.png" % n)
func run() -> void:
	await create_timer(0.8).timeout
	var pl: Pail = g.pail
	g.world.position.x = -(g.garden_w + 100.0)
	g._clamp_world()
	await create_timer(0.4).timeout
	await snap("home")
	# throw in a widow's lace sprig and some sage leaves, dropped from above
	var lace2: Plant = null
	var sage: Plant = null
	for e in g.pots:
		if e.plant.species_id == "lace2":
			lace2 = e.plant
		if e.plant.species_id == "sage":
			sage = e.plant
	var hs: Array = []
	hs.append(g._spawn_herb(lace2.cut_node(lace2.nodes[lace2.nodes.size() - 3])))
	for k in 3:
		hs.append(g._spawn_herb(sage.pick_leaf(sage._leaves[k])))
	var above := scr(pl, pl.open_center() + Vector2(0, -120))
	for h in hs:
		g.herbs.erase(h)
		pl.add_herb(h)
		h.queue_free()
	print("pail mass ", snappedf(pl.mass, 0.01), " bane ", snappedf(pl.bane, 0.01), " rot ", pl.rot)
	await create_timer(0.3).timeout
	await snap("scraps")
	for n in 2:
		g._sleep()
		await create_timer(7.5).timeout
	print("after two nights rot ", pl.rot, " bane ", snappedf(pl.bane, 0.01))
	g.world.position.x = -(g.garden_w + 100.0)
	g._clamp_world()
	await create_timer(0.4).timeout
	await snap("compost")
	# carry it to the glasshouse and tip it on the sage's pot
	var pp := scr(pl, Vector2(0, -40))
	g._down(0, pp)
	print("pail role ", g.touches[0].role)
	g.world.position.x = -(sage.position.x - g.vs.x * 0.5)
	g._clamp_world()
	await create_timer(0.3).timeout
	var e0: Dictionary = {}
	for e in g.pots:
		if e.plant == sage:
			e0 = e
	var over := scr(e0.pot, Vector2(0, -160))
	await path(0, scr(pl, Vector2(0, -40)), over, 0.4)
	g._up(0, over)
	await create_timer(1.5).timeout
	await snap("tipped")
	print("pot compost ", snappedf(e0.pot.compost, 0.01), " taint ", snappedf(e0.pot.taint, 0.01), " pail mass ", pl.mass)
	var h2: Herb = g._spawn_herb(sage.pick_leaf(sage._leaves[sage._leaves.size() - 1]))
	g._vitalise(h2, sage)
	print("leaf prep ", h2.prep)
	var b := Brew.new()
	b.water = 0.8
	b.add_herb("sage", "leaf", {}, h2.brew_prep())
	for k in 300:
		b.step(0.25, 0.55, 0.0)
	print("brew bane from tainted sage ", snappedf(b.bane, 0.001))
	SaveGame.save(g)
	SaveGame.load_into(g)
	print("reloaded pot compost ", snappedf(e0.pot.compost, 0.01))
	SaveGame.wipe()
	quit()
