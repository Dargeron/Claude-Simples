extends SceneTree
var g
var out := "/tmp/gshots/"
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
	var n := int(dur * 60)
	for k in n + 1:
		g._move(i, a.lerp(b, float(k) / n))
		await process_frame
func run() -> void:
	await wait(2.0)
	await shot("01_left")
	g.world.position.x = -900
	await wait(0.6)
	await shot("02_middle")
	# hold on a leaf of the second pot until it comes off, then carry it
	g.world.position.x = 0
	await wait(0.3)
	var e = g.pots[1]
	var plant: Plant = e.plant
	var l = plant._leaves[plant._leaves.size() / 2]
	var lp: Vector2 = plant.to_global(l.pos + Vector2(sin(l.ang), -cos(l.ang)) * l.s * 0.5)
	g._down(0, lp)
	await wait(0.03)
	await shot("03_holding")
	await wait(0.3)
	await path(0, lp, lp + Vector2(120, -160), 0.4)
	await shot("04_carry_leaf")
	g._up(0, lp + Vector2(120, -160))
	await wait(1.2)
	await shot("05_leaf_fallen")
	# snip a sprig off the third plant
	var p3: Plant = g.pots[2].plant
	var n3 = p3.nodes[p3.nodes.size() - 3]
	g._on_snip(p3.to_global((n3.base + n3.tip) * 0.5))
	await wait(0.25)
	await shot("06_snip")
	await wait(1.5)
	# uproot the first plant
	var p1: Plant = g.pots[0].plant
	var base := p1.to_global(Vector2(0, -20))
	g._down(1, base)
	await path(1, base, base + Vector2(0, -170), 0.25)
	await wait(0.2)
	await shot("07_uproot")
	g._up(1, base + Vector2(0, -170))
	await wait(1.5)
	await shot("08_empty_pot")
	# sow Moon Sage into it
	g._try_sow(g.packets[1], g.pots[0].pot.position)
	await wait(8.0)
	await shot("09_sown")
	# drag a pot
	var pot: Pot = g.pots[3].pot
	var pp := pot.to_global(Vector2(0, 100))
	g._down(2, pp)
	await path(2, pp, pp + Vector2(-140, 0), 0.4)
	await shot("10_pot_lifted")
	g._up(2, pp + Vector2(-140, 0))
	await wait(0.6)
	# carry everything on the bench to the basket
	g.world.position.x = -(g.garden_w - g.vs.x)
	await wait(0.5)
	for h in g.herbs:
		if h.resting:
			g.basket.accept(h)
	await wait(1.0)
	await shot("11_basket")
	g.world.position.x = 0
	await wait(0.4)
	await shot("11b_left")
	g.day_t = 0.8
	await wait(1.0)
	await shot("12_evening")
	g._sleep()
	await wait(2.3)
	await shot("13_night")
	SaveGame.wipe()
	quit()
