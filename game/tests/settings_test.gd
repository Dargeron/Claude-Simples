extends SceneTree
## The settings card: open it, turn the music off, close it; the buses and
## the little file follow. And the village's letter at the turning of the year.
var g

func _initialize():
	SaveGame.wipe()
	DirAccess.remove_absolute(Settings.PATH)
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()

func wait(s: float) -> void:
	await create_timer(s).timeout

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
	await wait(1.0)
	var buses := []
	for i in AudioServer.bus_count:
		buses.append(AudioServer.get_bus_name(i))
	print("buses ", buses)
	var music_bus := 0
	var sfx_bus := 0
	var other := 0
	for n in root.find_children("*", "AudioStreamPlayer", true, false):
		match String(n.bus):
			"Music":
				music_bus += 1
			"Sfx":
				sfx_bus += 1
			_:
				other += 1
	print("players music ", music_bus, " sfx ", sfx_bus, " other ", other)
	var bp: Vector2 = g.settings_btn.position + Vector2(26, 26)
	await tap(bp)
	print("card open ", g.settings_card.visible)
	root.get_viewport().get_texture().get_image().save_png("/tmp/settings.png")
	var r: Rect2 = g.settings_card.row_rect(0)
	await tap(r.get_center())
	print("music now ", Settings.music, " muted ", AudioServer.is_bus_mute(AudioServer.get_bus_index("Music")))
	await tap(g.settings_card.row_rect(2).get_center())
	print("buzz now ", Settings.buzz)
	await wait(0.2)
	root.get_viewport().get_texture().get_image().save_png("/tmp/settings2.png")
	await tap(Vector2(40, 1150))
	print("card closed ", not g.settings_card.visible)
	var cf := ConfigFile.new()
	print("file ", cf.load(Settings.PATH) == OK, " music saved ", cf.get_value("audio", "music", true))
	# a tap after closing goes back to the game as usual
	print("touches clean ", g.touches.size())
	# back on for the next run
	Settings.toggle("music")
	Settings.toggle("buzz")
	# the year's end
	var s: Shop = g.shop
	s.tally = {"good": 9, "weak": 3, "harm": 1, "wrong": 2}
	var before: int = s.mail.size()
	s.morning(65)
	s.morning(65)
	print("letters added ", s.mail.size() - before, " tally now ", s.tally)
	if s.mail.size() > before:
		print(s.mail[s.mail.size() - 1].lines)
	DirAccess.remove_absolute(Settings.PATH)
	SaveGame.wipe()
	print("SETTINGS DONE")
	quit()
