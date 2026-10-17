extends SceneTree
## Hold a loose leaf still and it's tasted: the good twin is only a taste;
## the bad one makes the room swim and costs a little of the day. A leaf held
## and moved is not tasted.
var g
var out := "/tmp/tasteshots/"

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

func loose(sp: String) -> Herb:
	var h: Herb = g._spawn_herb({"kind": "leaf", "species": sp, "pts": g.pots[0].plant._leaves[0].pts, "s": 40.0, "ang": 0.0, "pos": Vector2.ZERO}, 1.0)
	h.global_position = g.world.to_global(Vector2(900, g.bench_y - 40))
	h.vel = Vector2.ZERO
	await wait(1.2)
	return h

func run() -> void:
	await wait(0.8)
	g.world.position.x = 0.0
	g._clamp_world()
	g.day_t = 0.3
	# held and moved: not tasted
	var h0: Herb = await loose("lace")
	var p0: Vector2 = h0.get_global_transform_with_canvas() * Vector2.ZERO
	g._down(0, p0)
	for k in 30:
		g._move(0, p0 + Vector2(k * 4.0, 0))
		await process_frame
	await wait(1.8)
	g._up(0, p0 + Vector2(120, 0))
	print("moved: still here ", is_instance_valid(h0) and not h0.is_queued_for_deletion(), " says ", g.senses.lines)
	for sp in ["lace", "lace2"]:
		var h: Herb = await loose(sp)
		var p: Vector2 = h.get_global_transform_with_canvas() * Vector2.ZERO
		var dt0: float = g.day_t
		g._down(0, p)
		await wait(1.0)
		print(sp, " ring at 1.0s ", snappedf(g.hold_ring.progress, 0.01))
		await shot("t_ring_" + sp)
		await wait(0.8)
		print(sp, " tasted ", not is_instance_valid(h) or h.is_queued_for_deletion(), " says ", g.senses.lines, " woozy ", g.woozy.visible, " day_t +", snappedf(g.day_t - dt0, 0.001))
		g._up(0, p)
		await wait(4.0)
		await shot("t_after_" + sp)
	await wait(1.0)
	print("woozy left ", snappedf(g.woozy.left, 0.1))
	SaveGame.wipe()
	print("TASTE DONE")
	quit()
