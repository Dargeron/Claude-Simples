extends SceneTree
## Marks of how sure you are: open a bottle's label, pick up the tick and set
## it down, then the question mark in red; the same in the notebook. They're
## only strokes, so they save like handwriting.
var g
var out := "/tmp/stampshots/"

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

func tap(p: Vector2) -> void:
	var ev := InputEventScreenTouch.new()
	ev.index = 0
	ev.position = p
	ev.pressed = true
	g._unhandled_input(ev)
	await process_frame
	var ev2 := InputEventScreenTouch.new()
	ev2.index = 0
	ev2.position = p
	ev2.pressed = false
	g._unhandled_input(ev2)
	await process_frame

func button(id: String) -> Vector2:
	for b in g.paper._buttons():
		if b.id == id:
			return b.pos
	return Vector2(-1, -1)

func run() -> void:
	await wait(0.8)
	var b: Bottle = g.hearth.bottles[0]
	g.paper.open_label(b)
	await wait(0.4)
	var lr: Rect2 = g.paper._label_rect
	await tap(button("stamp_sure"))
	print("armed ", g.paper.stamp)
	await tap(lr.position + lr.size * Vector2(0.25, 0.5))
	print("label strokes ", b.label.size(), " armed after ", "'" + g.paper.stamp + "'")
	await tap(button("ink1"))
	await tap(button("stamp_maybe"))
	await tap(lr.position + lr.size * Vector2(0.6, 0.5))
	await tap(button("stamp_bad"))
	await tap(button("stamp_bad"))
	print("picked up and put back: '", g.paper.stamp, "'")
	print("label strokes ", b.label.size())
	await shot("s01_label")
	g.paper.close()
	await wait(0.3)
	g.paper.open_book()
	await wait(0.4)
	var pr: Rect2 = g.paper._page_rect(false)
	await tap(button("ink0"))
	await tap(button("stamp_bad"))
	await tap(pr.position + pr.size * Vector2(0.3, 0.3))
	print("page strokes ", g.paper.book.pages[0].strokes.size())
	await shot("s02_book")
	g.paper.close()
	SaveGame.save(g)
	b.label.clear()
	SaveGame.load_into(g)
	print("after reload label strokes ", g.hearth.bottles[0].label.size())
	SaveGame.wipe()
	print("STAMPS DONE")
	quit()
