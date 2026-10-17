extends SceneTree
## Hearth playtest: drop herbs in, stir, work the fire, bottle, pour on a plant.
var g
var out := "/tmp/hshots/"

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

func path(i: int, pts: Array, dur: float) -> void:
	var n := int(dur * 60)
	for k in n + 1:
		var u := float(k) / n * (pts.size() - 1)
		var j := mini(int(u), pts.size() - 2)
		g._move(i, (pts[j] as Vector2).lerp(pts[j + 1], u - j))
		await process_frame

func screen(wp: Vector2) -> Vector2:
	return g.world.get_global_transform() * wp

func run() -> void:
	await wait(1.0)
	var h = g.hearth
	g.world.position.x = -(g.garden_w + 200.0)
	g._clamp_world()
	await wait(0.6)
	await shot("h01_room")
	# four leaves from whichever pot holds Moon Sage
	var sage: Plant = null
	for e in g.pots:
		if e.plant.species_id == "sage":
			sage = e.plant
	var c: Cauldron = h.cauldron
	for k in 4:
		var l = sage._leaves[sage._leaves.size() - 1 - k * 2]
		var herb: Herb = g._spawn_herb(sage.pick_leaf(l))
		herb.global_position = c.to_global(c.liquid_center() + Vector2(-80 + k * 50, -200))
		herb.vel = Vector2.ZERO
	await wait(0.9)
	await shot("h02_dropped")
	await wait(1.2)
	await shot("h03_plumes")
	# stir with the ladle: circles in the brew
	var lp: Vector2 = screen(h.ladle.position - g.world.position + g.world.position)
	lp = h.ladle.get_global_transform_with_canvas().origin
	g._down(0, lp)
	print("stir role: ", g.touches[0].role, " at ", lp)
	var cc := c.get_global_transform_with_canvas() * c.liquid_center()
	var rr := c.liquid_radii() * 0.6
	var circle := []
	for k in 49:
		var a := TAU * k / 16.0
		circle.append(cc + Vector2(cos(a) * rr.x, sin(a) * rr.y))
	await path(0, [lp, circle[0]], 0.3)
	await path(0, circle.slice(0, 25), 2.2)
	await shot("h04_stirring")
	await path(0, circle.slice(24, 49), 2.2)
	await shot("h05_stirred")
	g._up(0, circle[48])
	# pump the bellows three times
	var bh: Vector2 = h.bellows.get_global_transform_with_canvas() * Vector2(-150, -60)
	for k in 3:
		g._down(1, bh)
		await path(1, [bh, bh + Vector2(0, 110)], 0.25)
		g._up(1, bh + Vector2(0, 110))
		await wait(0.5)
	await shot("h06_bellows")
	# a log from the pile onto the fire
	var pile: Vector2 = g.world.get_global_transform() * h.at(Hearth.PILE.get_center())
	var firep: Vector2 = g.world.get_global_transform() * h.at(Vector2(1681, 760))
	g._down(2, pile)
	await path(2, [pile, pile + Vector2(-120, -120), firep], 0.6)
	await shot("h07_log_carried")
	g._up(2, firep)
	await wait(1.0)
	await shot("h08_log_in")
	# let it brew a while, faster
	for k in 240:
		g.hearth.cauldron.brew.step(0.25, g.hearth.fire.intensity, 0.0)
	await wait(1.0)
	print("brew: temp %.2f water %.2f point %s conc %.2f awake %s" % [c.brew.temp, c.brew.water, c.brew.point, c.brew.conc, c.brew.awake])
	await shot("h09_brewed")
	# fill a bottle
	g.world.position.x = -(g.garden_w + g.hearth.width() - g.vs.x)
	g._clamp_world()
	await wait(0.3)
	cc = c.get_global_transform_with_canvas() * c.liquid_center()
	var b: Bottle = h.bottles[0]
	var bp: Vector2 = b.get_global_transform_with_canvas() * Vector2(0, -60)
	g._down(3, bp)
	print("bottle role: ", g.touches[3].role, " at ", bp, " bottle ", b.get_global_transform_with_canvas().origin)
	var over: Vector2 = cc + Vector2(60, -60)
	await path(3, [bp, bp + Vector2(-200, -300), over], 0.8)
	await wait(0.6)
	await path(3, [over, over + Vector2(0, 40)], 0.3)
	await wait(1.6)
	await shot("h10_filling")
	var away := over + Vector2(500, -200)
	await path(3, [over + Vector2(0, 40), away], 0.6)
	await wait(0.4)
	await shot("h11_filled")
	print("bottle level %.2f cork %s content awake %s" % [b.level, b.cork, b.content.get("awake", {})])
	# carry it to the greenhouse and pour on the first pot
	g._up(3, away)
	await wait(0.6)
	g.world.position.x = 0
	await wait(0.3)
	var pot: Pot = g.pots[2].pot
	var target: Vector2 = pot.get_global_transform_with_canvas().origin + Vector2(-30, -260)
	var bp2: Vector2 = b.get_global_transform_with_canvas() * Vector2(0, -60)
	b.global_position = g.world.get_global_transform().affine_inverse() * target
	g._down(3, target)
	await wait(1.4)
	await shot("h12_pouring")
	g._up(3, target)
	await wait(3.0)
	await shot("h13_dosed")
	# tip the brew out onto the fire
	g.world.position.x = -(g.garden_w + 200.0)
	g._clamp_world()
	await wait(0.3)
	var body: Vector2 = c.get_global_transform_with_canvas() * Vector2(0, 150)
	g._down(4, body)
	await path(4, [body, body + Vector2(330, 0)], 0.4)
	await wait(0.8)
	await shot("h13b_tipping")
	await wait(2.0)
	g._up(4, body + Vector2(330, 0))
	await wait(1.0)
	print("after tipping: water %.2f parts %d" % [c.brew.water, c.brew.parts.size()])
	await shot("h13c_empty")
	# night in the hearth room
	g.world.position.x = -(g.garden_w + 200.0)
	g._clamp_world()
	g.night.color = Color(0.3, 0.34, 0.58)
	g.sleeping = true
	await wait(0.6)
	await shot("h14_night")
	SaveGame.wipe()
	quit()
