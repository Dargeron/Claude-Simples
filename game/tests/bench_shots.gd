extends SceneTree
## Worktable playtest: mortar, board and knife, notebook, labels, drying rack.
var g
var out := "/tmp/bshots/"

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

func scr(node: Node2D, local := Vector2.ZERO) -> Vector2:
	return node.get_global_transform_with_canvas() * local

func touch(i: int, p: Vector2, pressed: bool) -> void:
	var e := InputEventScreenTouch.new()
	e.index = i
	e.position = p
	e.pressed = pressed
	g._unhandled_input(e)

func drag(i: int, p: Vector2) -> void:
	var e := InputEventScreenDrag.new()
	e.index = i
	e.position = p
	g._unhandled_input(e)

func scribble(pts: Array) -> void:
	touch(0, pts[0], true)
	for p in pts:
		drag(0, p)
		await process_frame
	touch(0, pts[pts.size() - 1], false)

func plant_of(id: String) -> Plant:
	for e in g.pots:
		if e.plant.species_id == id:
			return e.plant
	return null

func run() -> void:
	await wait(1.0)
	var h = g.hearth
	g.world.position.x = -g.garden_w
	g._clamp_world()
	await wait(0.4)
	await shot("b01_table")
	# three lace leaves into the mortar
	var lace := plant_of("lace")
	for k in 3:
		var l = lace._leaves[lace._leaves.size() - 1 - k]
		var herb: Herb = g._spawn_herb(lace.pick_leaf(l))
		g.herbs.erase(herb)
		h.mortar.add(herb)
	await wait(0.4)
	# grind in circles
	var mc: Vector2 = scr(h.mortar, h.mortar.open_center())
	var pp: Vector2 = scr(h.mortar.pestle)
	g._down(0, pp)
	print("pestle role ", g.touches[0].role)
	var ring := []
	for k in 97:
		var a := TAU * k / 16.0
		ring.append(mc + Vector2(cos(a) * 60.0, sin(a) * 22.0))
	await path(0, ring.slice(0, 40), 1.6)
	await shot("b02_grinding")
	await path(0, ring.slice(39, 97), 2.4)
	print("grind ", h.mortar.grind)
	await shot("b03_paste")
	g._up(0, ring[96])
	# a sage sprig on the board, then chop it
	var sage := plant_of("sage")
	var n = sage.nodes[sage.nodes.size() - 2]
	var sprig: Herb = g._spawn_herb(sage.cut_node(n))
	h.board.place(sprig)
	await wait(0.6)
	await shot("b04_on_board")
	var bc: Vector2 = scr(h.board, h.board.center())
	for k in 9:
		var p := bc + Vector2(-80 + k * 20, 0)
		g._down(1, p)
		await process_frame
		g._up(1, p)
		await wait(0.12)
	await wait(0.3)
	print("chop ", sprig.prep.get("chop", 0.0))
	await shot("b05_chopped")
	# open the notebook and write
	var nb: Vector2 = scr(h.notebook)
	g._down(2, nb)
	g._up(2, nb)
	await wait(0.4)
	print("paper open ", g.paper.is_open())
	var lr: Rect2 = g.paper._page_rect(false)
	var pts := []
	for k in 40:
		pts.append(lr.position + Vector2(60 + k * 9, 120 + sin(k * 0.6) * 18))
	await scribble(pts)
	var pts2 := []
	for k in 30:
		var a := TAU * k / 29.0
		pts2.append(lr.position + Vector2(200, 320) + Vector2(cos(a) * 80, sin(a) * 60))
	await scribble(pts2)
	var rleaf = lace._leaves[0]
	var pressed: Herb = g._spawn_herb(lace.pick_leaf(rleaf))
	g.herbs.erase(pressed)
	g.paper.press(pressed)
	pressed.queue_free()
	await wait(0.3)
	await shot("b06_notebook")
	touch(0, Vector2(20, 20), true)
	touch(0, Vector2(20, 20), false)
	await wait(0.3)
	# a label on the first bottle
	g.world.position.x = -(g.garden_w + g.hearth.width() - g.vs.x)
	g._clamp_world()
	await wait(0.3)
	var b: Bottle = h.bottles[1]
	var bp: Vector2 = scr(b, Vector2(0, -60))
	g._down(3, bp)
	await process_frame
	g._up(3, bp)
	await wait(0.4)
	print("label open ", g.paper.mode)
	var lr2: Rect2 = g.paper._label_rect
	var w := []
	for k in 50:
		w.append(lr2.position + Vector2(80 + k * 14, lr2.size.y * 0.5 + sin(k * 0.9) * 40))
	await scribble(w)
	await shot("b07_label")
	touch(0, Vector2(20, 20), true)
	touch(0, Vector2(20, 20), false)
	await wait(1.0)
	await shot("b08_bottle_labelled")
	# carry the mortar to the cauldron and tip it in
	g.world.position.x = -g.garden_w - 400.0
	g._clamp_world()
	await wait(0.3)
	var mb: Vector2 = scr(h.mortar, Vector2(0, 150))
	g._down(4, mb)
	print("mortar role ", g.touches[4].role)
	var cc: Vector2 = scr(h.cauldron, h.cauldron.open_center())
	await path(4, [mb, mb + Vector2(200, -300), cc + Vector2(0, -120)], 0.8)
	await shot("b09_mortar_carried")
	g._up(4, cc + Vector2(0, -120))
	await wait(0.5)
	await shot("b10_tipping")
	await wait(1.5)
	await shot("b11_back")
	# the drying rack in the greenhouse window
	g.world.position.x = 0
	await wait(0.3)
	var bell := plant_of("bell")
	var nb2 = bell.nodes[bell.nodes.size() - 2]
	var bs: Herb = g._spawn_herb(bell.cut_node(nb2))
	g.rack.hang(bs, 1)
	var ls: Herb = g._spawn_herb(lace.cut_node(lace.nodes[lace.nodes.size() - 3]))
	g.rack.hang(ls, 3)
	await wait(0.6)
	await shot("b12_hung")
	g.rack.age(500.0, 0.0)
	await wait(0.3)
	await shot("b13_dried")
	SaveGame.wipe()
	quit()
