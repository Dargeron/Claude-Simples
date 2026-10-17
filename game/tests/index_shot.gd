extends SceneTree
## The herbal's ribbon: open the list, tap a name, land on its page.
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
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
func run() -> void:
	await create_timer(0.8).timeout
	var pp: Paper = g.paper
	pp.open_herbal()
	await create_timer(0.5).timeout
	var ib: Dictionary = {}
	for b in pp._buttons():
		if b.id == "index":
			ib = b
	await tap(ib.pos)
	print("index open ", pp._index_open, " entries ", pp._index_entries().size())
	await create_timer(0.4).timeout
	root.get_viewport().get_texture().get_image().save_png("/tmp/index.png")
	var target: Dictionary = {}
	for e in pp._index_slots():
		if e.text == "Naked Lady":
			target = e
	print("target ", target.get("text", "none"), " idx ", target.get("idx", -1))
	await tap(target.rect.get_center())
	print("index closed ", not pp._index_open, " spread ", pp.herbal_spread, " expect ", int(target.idx) / 2)
	await create_timer(0.6).timeout
	root.get_viewport().get_texture().get_image().save_png("/tmp/index_jump.png")
	SaveGame.wipe()
	quit()
