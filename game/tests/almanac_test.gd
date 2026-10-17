extends SceneTree
## The almanac by the hearth window: tap it to take it down, write on the
## season's page with a finger, stamp a tick on a day, turn to next season's
## page and mark that too. Back on the wall it shows what you wrote; it all
## survives a save, and next season the wall shows that page.
var g
var out := "/tmp/almanacshots/"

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

func touch(p: Vector2, pressed: bool, i := 0) -> void:
	var ev := InputEventScreenTouch.new()
	ev.index = i
	ev.position = p
	ev.pressed = pressed
	g._unhandled_input(ev)

func drag(p: Vector2, i := 0) -> void:
	var ev := InputEventScreenDrag.new()
	ev.index = i
	ev.position = p
	g._unhandled_input(ev)

func stroke(pts: Array) -> void:
	touch(pts[0], true)
	for k in range(1, pts.size()):
		drag(pts[k])
		await process_frame
	touch(pts[pts.size() - 1], false)
	await process_frame

func button(id: String) -> Vector2:
	for b in g.paper._buttons():
		if b.id == id:
			return b.pos
	return Vector2(-1, -1)

func run() -> void:
	await wait(0.8)
	g.shop._knock_t = 9999.0
	var h: Hearth = g.hearth
	g.day = 3
	g.world.position.x = -(h.at(Vector2(0, 0)).x - 40.0)
	g._clamp_world()
	await wait(0.5)
	var ap: Vector2 = h.almanac.get_global_transform_with_canvas() * Vector2.ZERO
	touch(ap, true)
	await process_frame
	touch(ap, false)
	await wait(0.5)
	print("open ", g.paper.is_open(), " mode ", g.paper.mode, " page ", g.paper.almanac_page)
	var r: Rect2 = g.paper._cal_rect
	# a ring round day 7 (third row from... the cells are 4 to a row)
	var c7: Vector2 = r.get_center() + Vector2(-34 * 2 + 2 * 34 + 17, -107 + 46 + 1 * 36 + 18) * (r.size.x / Props.Almanac.W)
	var ring := []
	for k in 25:
		var a := TAU * k / 24.0
		ring.append(c7 + Vector2(cos(a), sin(a)) * 70.0)
	await stroke(ring)
	# a tick stamped on day 10, in red
	touch(button("ink1"), true)
	touch(button("ink1"), false)
	touch(button("stamp_sure"), true)
	touch(button("stamp_sure"), false)
	var c10: Vector2 = r.get_center() + Vector2(-34 * 2 + 1 * 34 + 17, -107 + 46 + 2 * 36 + 18) * (r.size.x / Props.Almanac.W)
	touch(c10, true)
	touch(c10, false)
	await wait(0.3)
	print("marks on this season ", h.almanac.marks_for(0).size())
	await shot("a01_written")
	# next season's page
	touch(button("next"), true)
	touch(button("next"), false)
	await wait(0.4)
	print("turned to page ", g.paper.almanac_page, " next still there ", button("next") != Vector2(-1, -1))
	await stroke([r.get_center() + Vector2(-100, 0), r.get_center() + Vector2(100, 40)])
	await shot("a02_next_season")
	touch(button("prev"), true)
	touch(button("prev"), false)
	await wait(0.3)
	print("back to page ", g.paper.almanac_page)
	touch(button("close"), true)
	touch(button("close"), false)
	await wait(0.5)
	print("closed ", not g.paper.is_open())
	await shot("a03_wall")
	SaveGame.save(g)
	h.almanac.marks = {}
	SaveGame.load_into(g)
	print("after reload: page 0 ", h.almanac.marks_for(0).size(), " page 1 ", h.almanac.marks_for(1).size())
	g.day = 17
	await wait(0.4)
	await shot("a04_spring_over")
	SaveGame.wipe()
	print("ALMANAC DONE")
	quit()
