extends SceneTree
## Where the frame goes: frame time in the glasshouse and the hearth, then
## again with one subsystem at a time switched off. Headless (scripts only).
var g

func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()

func frame_ms(n := 90) -> float:
	await process_frame
	var t0 := Time.get_ticks_usec()
	for i in n:
		await process_frame
	return (Time.get_ticks_usec() - t0) / 1000.0 / n

func set_proc(nodes: Array, on: bool) -> void:
	for n in nodes:
		if is_instance_valid(n):
			n.set_process(on)

func run() -> void:
	await create_timer(1.0).timeout
	Engine.max_fps = 0
	for room in [["glasshouse", 0.0], ["hearth", -(g.garden_w + 200.0)], ["lane", -(g.lane.ox + 150.0)]]:
		g.world.position.x = room[1]
		g._clamp_world()
		await create_timer(0.5).timeout
		var base := await frame_ms()
		print("%-10s all on: %.2f ms/frame" % [room[0], base])
		var groups := {
			"plants": g._plants(),
			"herbs": g.herbs,
			"weather": [g.weather],
			"cauldron+fire": [g.hearth.cauldron, g.hearth.fire],
			"hearth": [g.hearth],
			"shop": [g.shop],
			"birds+butterflies+cat": [g.birds, g.butterflies, g.cat],
			"garden": [g],
			"pots": g.pots.map(func(e): return e.pot),
		}
		for k in groups:
			set_proc(groups[k], false)
			var t := await frame_ms()
			set_proc(groups[k], true)
			print("   without %-22s %.2f ms  (saves %.2f)" % [k, t, base - t])
	SaveGame.wipe()
	quit()
