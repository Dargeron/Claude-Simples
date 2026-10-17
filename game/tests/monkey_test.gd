extends SceneTree
## A restless child let loose in the workshop: random taps, holds and drags
## in every room, now and then the moon, now and then a save and a reload.
## Looking only for crashes and script errors (read the log for those).
var g
var rng := RandomNumberGenerator.new()
var steps := 0
var trace := OS.get_environment("MONKEY_TRACE") != ""

func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	var seed_s := OS.get_environment("MONKEY_SEED")
	rng.seed = int(seed_s) if seed_s != "" else 12345
	run()

func wait(s: float) -> void:
	await create_timer(s).timeout

func down(i: int, p: Vector2) -> void:
	var ev := InputEventScreenTouch.new()
	ev.index = i
	ev.position = p
	ev.pressed = true
	g._unhandled_input(ev)

func up(i: int, p: Vector2) -> void:
	var ev := InputEventScreenTouch.new()
	ev.index = i
	ev.position = p
	ev.pressed = false
	g._unhandled_input(ev)

func move(i: int, p: Vector2, rel: Vector2) -> void:
	var ev := InputEventScreenDrag.new()
	ev.index = i
	ev.position = p
	ev.relative = rel
	g._unhandled_input(ev)

func rand_point() -> Vector2:
	return Vector2(rng.randf_range(20, g.vs.x - 20), rng.randf_range(90, g.vs.y - 10))

func run() -> void:
	await wait(1.0)
	var t0 := Time.get_ticks_msec()
	var limit := int(OS.get_environment("MONKEY_SECS")) if OS.get_environment("MONKEY_SECS") != "" else 240
	while Time.get_ticks_msec() - t0 < limit * 1000:
		steps += 1
		var r := rng.randf()
		if trace:
			printerr("step ", steps, " r ", snappedf(r, 0.001), " room ", g.nav.current, " day_t ", snappedf(g.day_t, 0.01), " herbs ", g.herbs.size(), " woozy ", g.woozy.visible)
		if r < 0.06:
			# glide to a room
			var i := rng.randi_range(0, 4)
			var np: Vector2 = g.nav.position + g.nav.button_pos(i)
			down(0, np)
			up(0, np)
			await wait(1.2)
		elif r < 0.40:
			# a tap
			var p := rand_point()
			down(0, p)
			if trace:
				printerr("  tap at ", p.round(), " role ", g.touches[0].role if g.touches.has(0) else "-", " paper ", g.paper.mode)
			await process_frame
			up(0, p)
			await wait(0.15)
		elif r < 0.60:
			# a hold
			var p2 := rand_point()
			down(0, p2)
			if trace:
				printerr("  hold at ", p2.round(), " role ", g.touches[0].role if g.touches.has(0) else "-", " paper ", g.paper.mode)
			await wait(rng.randf_range(0.3, 2.0))
			up(0, p2)
			await wait(0.1)
		elif r < 0.93:
			# a drag, sometimes slow, sometimes a fling
			var a := rand_point()
			var b := rand_point()
			var n := rng.randi_range(4, 40)
			down(1, a)
			if trace:
				printerr("  drag from ", a.round(), " role ", g.touches[1].role if g.touches.has(1) else "-", " paper ", g.paper.mode)
			var last := a
			for k in n:
				var q := a.lerp(b, float(k + 1) / n)
				move(1, q, q - last)
				last = q
				await process_frame
			if rng.randf() < 0.3:
				await wait(rng.randf_range(0.5, 2.0))
			up(1, b)
			await wait(0.1)
		elif r < 0.97:
			# close whatever paper is open
			if g.paper.is_open():
				g.paper.close()
			if g.settings_card.visible:
				g.settings_card.visible = false
			await wait(0.1)
		elif r < 0.99:
			g.day_t = rng.randf_range(0.0, 1.0)
			g._sleep()
			await wait(7.0)
		else:
			SaveGame.save(g)
			var ok: bool = SaveGame.load_into(g)
			print("reload ", ok)
		if steps % 100 == 0:
			print("steps ", steps, " day ", g.day, " herbs ", g.herbs.size(), " coins ", g.shop.coins, " fps ", Engine.get_frames_per_second())
	print("MONKEY DONE steps ", steps, " day ", g.day)
	SaveGame.wipe()
	quit()
