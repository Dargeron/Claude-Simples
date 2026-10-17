extends SceneTree
## A knock after dark: it comes only at dusk, and if you go to bed without
## answering, a note in the morning says how they managed. And a summer
## storm: lightning, thunder after it.
var g
var out := "/tmp/duskshots/"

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

func run() -> void:
	await wait(0.8)
	var s: Shop = g.shop
	# by day, the dusk requests never come
	var day_ids := []
	for d in range(1, 70):
		var id := Requests.next({}, {}, d, [], 5, Seasons.of_day(d), false)
		if Requests.get_req(id).get("dusk", false):
			day_ids.append(id)
	print("dusk requests by day: ", day_ids)
	print("dusk pick day 8 spring: ", Requests.next({}, {}, 8, [], 5, "spring", true), "  day 3: '", Requests.next({}, {}, 3, [], 5, "spring", true), "'")
	# a spring evening on day 8: Wat knocks
	g.day = 8
	g.season = "spring"
	s.done = {}
	s.current = ""
	s.visits_today = 2
	s.dusk_tried = false
	s._dusk_t = 0.2
	g.day_t = 0.9
	g.world.position.x = -(s.ox + s.width() - g.vs.x)
	g._clamp_world()
	await wait(1.5)
	print("at dusk current '", s.current, "' tried ", s.dusk_tried)
	await shot("d01_knock")
	# go to bed without answering
	var rep0: int = s.reputation
	g._sleep()
	await wait(7.5)
	var notes: Array = s.mail.filter(func(m): return m.get("verdict", "") == "missed")
	print("missed note ", notes.size(), " rep change ", s.reputation - rep0, " done ", s.done.get("wat_lambing", "-"))
	if not notes.is_empty():
		print(notes[0].lines)
	# it does not come again
	print("again next dusk: '", Requests.next(s.done, s.done_day, g.day, [], 5, "spring", true), "'")
	# a storm in summer
	var w: Weather = g.weather
	var storms := 0
	for k in 400:
		w.roll("summer")
		if w.storm:
			storms += 1
	print("summer storms per 400 days ", storms)
	w.today = "rain"
	w.storm = true
	w.rain = 0.9
	w._flash_t = 0.1
	g.world.position.x = -(g.lane.ox + 300.0)
	g._clamp_world()
	await wait(0.4)
	print("flash ", snappedf(w.flash, 0.01), " rect ", w._flash_rect.visible, " thunder in ", snappedf(w._thunder_t, 0.01))
	await shot("d02_flash")
	await wait(3.5)
	print("thunder played ", w.thunder_players[0].playing or w.thunder_players[1].playing)
	SaveGame.save(g)
	w.storm = false
	SaveGame.load_into(g)
	print("storm after reload ", w.storm)
	SaveGame.wipe()
	print("DUSK DONE")
	quit()
