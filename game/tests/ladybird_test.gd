extends SceneTree
## A fair summer morning: a ladybird on a wild plant in the lane. Take it on
## a finger, carry it to the glasshouse (the other hand taps the room
## button), set it on a pot with greenfly: it eats them and goes. Another let
## go over nothing flies off.
var g
var out := "/tmp/lbshots/"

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

func find_lb() -> Array:
	for pl in g.lane.plants() + g.river.plants():
		if not pl.ladybirds.is_empty():
			return [pl, pl.ladybirds[0]]
	return []

func run() -> void:
	await wait(0.8)
	g.season = "summer"
	g.weather.today = "fair"
	g.day_t = 0.3
	g._ladybirds_morning()
	var f := find_lb()
	var n := 0
	for pl in g.lane.plants() + g.river.plants():
		n += pl.ladybirds.size()
	print("wild ladybirds ", n)
	var pl: Plant = f[0]
	# look at it
	g.world.position.x = -(pl.global_position.x - g.world.position.x - g.vs.x * 0.5)
	g._clamp_world()
	await wait(0.6)
	await shot("lb01_wild")
	var sp: Vector2 = g.world.get_global_transform_with_canvas() * g.world.to_local(pl.to_global(pl._aphid_pos(f[1])))
	g._down(0, sp)
	print("role ", g.touches[0].role, " carried visible ", g.carried_lb.visible, " left on plant ", pl.ladybirds.size())
	# the other hand takes us to the glasshouse
	var target: Plant = g.pots[2].plant
	target.infest(6)
	var bp: Vector2 = g.nav.position + g.nav.button_pos(0)
	g._down(1, bp)
	g._up(1, bp)
	await wait(1.6)
	var tp: Vector2 = g.world.get_global_transform_with_canvas() * g.world.to_local(target.to_global(target._aphid_pos(target.aphids[0])))
	for k in 20:
		g._move(0, sp.lerp(tp, (k + 1) / 20.0))
		await process_frame
	await shot("lb02_carried")
	g._up(0, tp)
	print("landed: ladybirds on pot ", target.ladybirds.size(), " aphids ", target.aphids.size(), " says ", g.senses.lines)
	await wait(4.0)
	await shot("lb03_eating")
	var t0 := 0
	while not target.aphids.is_empty() and t0 < 40:
		await wait(0.5)
		t0 += 1
	print("aphids gone after ~", t0 * 0.5 + 4.0, "s: ", target.aphids.is_empty(), " ladybird still ", target.ladybirds.size())
	await wait(6.0)
	print("then it leaves: ", target.ladybirds.size())
	# another let go over nothing
	pl.ladybird_sit()
	var lb2: Dictionary = pl.ladybirds[pl.ladybirds.size() - 1]
	g.world.position.x = -(pl.global_position.x - g.world.position.x - g.vs.x * 0.5)
	g._clamp_world()
	await wait(0.5)
	var sp2: Vector2 = g.world.get_global_transform_with_canvas() * g.world.to_local(pl.to_global(pl._aphid_pos(lb2)))
	g._down(0, sp2)
	g._move(0, Vector2(sp2.x, 120))
	g._up(0, Vector2(sp2.x, 120))
	print("let go in the air: says ", g.senses.lines)
	SaveGame.wipe()
	print("LADYBIRD DONE")
	quit()
