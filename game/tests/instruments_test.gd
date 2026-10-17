extends SceneTree
## E.W.'s instruments: Bran's thanks brings the thermometer, Agnes's the
## hydrometer (only once, even if both would). Put each in the pot: the
## thermometer rises with the fire, the hydrometer floats higher in a
## stronger brew. Out again, back on the nails. Save and load. And a pot left
## two weeks gets root-bound until the plant is lifted and set back.
var g
var out := "/tmp/instshots/"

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

func screen(n: Node2D, local := Vector2.ZERO) -> Vector2:
	return n.get_global_transform_with_canvas() * local

func read_all_mail() -> void:
	var s: Shop = g.shop
	var guard := 0
	while not s.mail.is_empty() and guard < 10:
		guard += 1
		var n: Node2D = s.mail_nodes[0]
		g.world.position.x = -(s.ox + s.width() - g.vs.x)
		g._clamp_world()
		await wait(0.2)
		var p := screen(n)
		g._down(0, p)
		g._up(0, p)
		await wait(0.2)
		print("  note: ", g.paper.note_lines)
		g.paper.close()

func run() -> void:
	await wait(0.8)
	var h: Hearth = g.hearth
	var s: Shop = g.shop
	print("owned at start ", h.has_tool("thermometer"), h.has_tool("hydrometer"), " visible ", h.thermo.visible)
	s.mail.clear()
	s._rebuild_mail()
	# good word from Bran and from Agnes, and the vintner too (who mustn't send a second)
	s.pending.append({"req": "bran_burn", "verdict": "good"})
	s.pending.append({"req": "agnes_bag", "verdict": "good"})
	s.pending.append({"req": "post_vintner", "verdict": "good", "post": true})
	s.night()
	print("notes with tools ", s.mail.map(func(m): return m.get("tool", "-")))
	await read_all_mail()
	print("owned now ", h.has_tool("thermometer"), h.has_tool("hydrometer"))
	# to the hearth: a pot of water and herbs on a good fire
	g.world.position.x = -(g.garden_w + 200.0)
	g._clamp_world()
	var b: Brew = h.cauldron.brew
	b.water = 1.0
	b.temp = 0.3
	h.fire.fuel = 3.0
	await wait(0.6)
	await shot("i01_on_nails")
	for ins in [h.thermo, h.hydro]:
		var p := screen(ins, Vector2(0, 60))
		g._down(0, p)
		print(ins.kind, " role ", g.touches[0].role)
		var target := screen(h.cauldron, h.cauldron.liquid_center() + Vector2(0, -120))
		for k in 15:
			g._move(0, p.lerp(target, (k + 1) / 15.0))
			await process_frame
		g._up(0, target)
		print(ins.kind, " in pot ", ins.in_pot)
	print("thermo reading at start ", snappedf(h.thermo.reading, 0.01), " hydro cut ", snappedf(h.hydro.reading, 0.01), " conc ", snappedf(b.conc, 0.01))
	await wait(1.5)
	await shot("i02_in_pot_weak")
	# heat it up and make it strong
	b.temp = 0.95
	for k in 6:
		b.add_herb("sage", "leaf", {})
	await wait(5.0)
	print("thermo reading hot ", snappedf(h.thermo.reading, 0.01), " hydro cut ", snappedf(h.hydro.reading, 0.01), " conc ", snappedf(b.conc, 0.01))
	await shot("i03_in_pot_strong")
	SaveGame.save(g)
	h.thermo.in_pot = false
	h.thermo.owned = false
	SaveGame.load_into(g)
	print("after reload thermo owned ", h.thermo.owned, " in pot ", h.thermo.in_pot)
	# take the hydrometer out and drop it anywhere: back on its nail
	var hp := screen(h.hydro, Vector2(0, 30))
	g._down(0, hp)
	g._move(0, hp + Vector2(-500, 200))
	g._up(0, hp + Vector2(-500, 200))
	await wait(0.6)
	print("hydro home ", h.hydro.position.distance_to(h.hydro.rest_pos) < 3.0, " in pot ", h.hydro.in_pot)
	# root-bound
	var e: Dictionary = g.pots[0]
	var pot: Pot = e.pot
	pot.days = 13
	print("days 13 rootbound ", pot.rootbound())
	pot.night()
	print("days 14 rootbound ", pot.rootbound(), " richness ", snappedf(e.plant.richness, 0.01))
	g.world.position.x = 0.0
	g._clamp_world()
	await wait(0.5)
	print("richness now ", snappedf(e.plant.richness, 0.01))
	await shot("i04_rootbound")
	SaveGame.save(g)
	pot.days = 0
	SaveGame.load_into(g)
	print("days after reload ", pot.days)
	pot.fill()
	print("after fresh soil rootbound ", pot.rootbound())
	SaveGame.wipe()
	print("INSTRUMENTS DONE")
	quit()
