extends SceneTree
## Honey and spirit by hand: lift each from the mantel, hold it over the pot,
## let it pour; then bring the pot to the boil and watch the spirit catch.
var g
var out := "/tmp/stshots/"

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

func path(i: int, a: Vector2, b: Vector2, dur: float) -> void:
	var n := maxi(2, int(dur * 60))
	for k in n + 1:
		g._move(i, a.lerp(b, float(k) / n))
		await process_frame

func scr(node: Node2D, local := Vector2.ZERO) -> Vector2:
	return node.get_global_transform_with_canvas() * local

func run() -> void:
	await wait(0.8)
	var h: Hearth = g.hearth
	var c: Cauldron = h.cauldron
	var b: Brew = c.brew
	for i in 4:
		b.add_herb("sage", "leaf", {})
	for i in 200:
		b.step(0.25, 0.55, 0.0)
	g.world.position.x = -(g.garden_w + 200.0)
	g._clamp_world()
	await wait(0.6)
	await shot("t01_mantel")
	for st in [h.honey, h.spirit]:
		var sp: Vector2 = scr(st)
		g._down(0, sp)
		print(st.kind, " role ", g.touches[0].role, " level ", st.level)
		var over := scr(c, c.open_center() + Vector2(60, -260))
		await path(0, sp, over, 0.5)
		await wait(2.5)
		await shot("t02_pour_" + st.kind)
		print(st.kind, " after pour level ", snappedf(st.level, 0.01), " brew honey ", snappedf(b.honey, 0.01), " spirit ", snappedf(b.spirit, 0.01))
		g._up(0, over)
		await wait(0.8)
	await shot("t03_back")
	# the spirit catches at the boil
	b.temp = 0.95
	for i in 4:
		b.step(0.1, 1.0, 0.0)
	await wait(0.3)
	await shot("t04_flare")
	print("after flare spirit ", snappedf(b.spirit, 0.01), " reacted ", b.reacted_set.keys())
	# a note with honey in it
	h.gift_stores({"honey": 2})
	print("honey after gift ", h.honey.level)
	SaveGame.save(g)
	print("saved stores ok")
	SaveGame.wipe()
	quit()
