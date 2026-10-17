extends SceneTree
## Round-trip the workshop through the save file.
var g

func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()

func wait(s: float) -> void:
	await create_timer(s).timeout

func run() -> void:
	await wait(0.6)
	var h = g.hearth
	var p0: Plant = g.pots[0].plant
	var l = p0._leaves[p0._leaves.size() - 1]
	var leaf: Herb = g._spawn_herb(p0.pick_leaf(l))
	g.basket.accept(leaf)
	var p1: Plant = g.pots[1].plant
	var sprig: Herb = g._spawn_herb(p1.cut_node(p1.nodes[p1.nodes.size() - 3]))
	await wait(1.2)
	g.rack.hang(sprig, 2)
	var p2: Plant = g.pots[2].plant
	var l2 = p2._leaves[0]
	var on_board: Herb = g._spawn_herb(p2.pick_leaf(l2))
	h.board.place(on_board)
	on_board.prep["chop"] = 0.6
	g.paper.book.pages[0].strokes.append({"pts": PackedVector2Array([Vector2(0.1, 0.1), Vector2(0.5, 0.2)]), "w": 0.01, "col": Color.BLACK})
	h.bottles[0].fill(h.cauldron.brew.snapshot(), 1.0)
	h.bottles[0].label.append({"pts": PackedVector2Array([Vector2(0.1, 0.5), Vector2(0.9, 0.5)]), "w": 0.03, "col": Color.BLACK})
	h.cauldron.brew.add_herb("bell", "flower", {}, {})
	h.fire.add_log(true)
	h.crock.pour_in(h.cauldron.brew.snapshot(), 1.5)
	h.cauldron.brew.add_honey(0.2)
	h.cauldron.brew.add_herb("sage", "flower", {}, {})
	for k in 200:
		h.cauldron.brew.step(0.25, 0.6, 0.0)
	h.crock.ferment()
	h.crock.ferment()
	await wait(0.5)
	var before := {"herbs": g.herbs.size(), "basket": g.basket.items.size(), "board": h.board.item != null, "rack": g.rack.pegs[2] != null,
		"parts": h.cauldron.brew.parts.size(), "strokes": g.paper.book.pages[0].strokes.size(), "label": h.bottles[0].label.size(),
		"level": h.bottles[0].level, "seed0": p0.plant_seed, "cuts0": p0.cuts_to_save().size(), "fuel": snappedf(h.fire.fuel, 0.1), "crock": "%.2f/%d/%s" % [h.crock.vol, h.crock.age, h.crock.awake.keys()], "brew": "h%.2f stir%.2f r%s" % [h.cauldron.brew.honey, h.cauldron.brew.stir_angle, h.cauldron.brew.reacted_set.keys()]}
	SaveGame.save(g)
	print("saved ", before)
	g.queue_free()
	await wait(0.3)
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	await wait(0.6)
	h = g.hearth
	p0 = g.pots[0].plant
	var after := {"herbs": g.herbs.size(), "basket": g.basket.items.size(), "board": h.board.item != null, "rack": g.rack.pegs[2] != null,
		"parts": h.cauldron.brew.parts.size(), "strokes": g.paper.book.pages[0].strokes.size(), "label": h.bottles[0].label.size(),
		"level": h.bottles[0].level, "seed0": p0.plant_seed, "cuts0": p0.cuts_to_save().size(), "fuel": snappedf(h.fire.fuel, 0.1), "crock": "%.2f/%d/%s" % [h.crock.vol, h.crock.age, h.crock.awake.keys()], "brew": "h%.2f stir%.2f r%s" % [h.cauldron.brew.honey, h.cauldron.brew.stir_angle, h.cauldron.brew.reacted_set.keys()]}
	print("loaded ", after)
	var ok := true
	for k in before:
		if str(before[k]) != str(after[k]):
			print("MISMATCH ", k, " ", before[k], " -> ", after[k])
			ok = false
	print("ROUNDTRIP ", "OK" if ok else "FAILED")
	root.get_viewport().get_texture().get_image().save_png("/tmp/loaded.png")
	SaveGame.wipe()
	quit()
