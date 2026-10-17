extends SceneTree
## Things brought to the door to be named. Jory's "wild garlic": hand a piece
## back and that's a yes. Wat's mushrooms: burn both and that's a no. A
## bottle isn't what they came for. Save with someone waiting; the pieces are
## found again. Left unanswered overnight, the pieces are just herbs.
var g
var out := "/tmp/specshots/"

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

func to_door() -> void:
	var s: Shop = g.shop
	g.world.position.x = -(s.ox + s.width() - g.vs.x)
	g._clamp_world()
	g._go_room(2)
	await wait(1.4)

func screen_of(n: Node2D) -> Vector2:
	return n.get_global_transform_with_canvas() * Vector2.ZERO

func run() -> void:
	await wait(0.8)
	var s: Shop = g.shop
	s._knock_t = 9999.0
	await to_door()
	# --- Jory's garlic: hand one back
	s._show("jory_garlic")
	await wait(2.0)
	print("jory brought ", s.specimen.species, " pieces ", s._specimen_left().size(), " kinds ", s._specimen_left().map(func(h): return h.kind))
	await shot("sp01_garlic")
	# a bottle won't do
	var b: Bottle = g.hearth.bottles[0]
	b.fill({"point": Vector2(-1.2, 1.2), "color": Color(0.7, 0.7, 0.9), "thick": 0.0, "conc": 0.3, "awake": {"soothing": 0.6}, "strengths": {"soothing": 0.6}, "bane": 0.0, "herbs": ["sage"], "impurity": 0.0}, 1.0)
	print("bottle taken ", s.offer(b))
	var h: Herb = s._specimen_left()[0]
	var hp := screen_of(h)
	g._down(0, hp)
	print("role ", g.touches[0].role)
	var vp: Vector2 = s.visitor.get_global_transform_with_canvas() * Vector2(0, -s.visitor.height * 0.5)
	for k in 12:
		g._move(0, hp.lerp(vp, (k + 1) / 12.0))
		await process_frame
	g._up(0, vp)
	await wait(0.3)
	print("after giving back: current '", s.current, "' pending ", s.pending.map(func(p): return [p.req, p.verdict, p.note]), " other piece tag ", s.specimen.is_empty())
	var truth_good: bool = s.pending[0].verdict == "good"
	print("garlic answer right? ", truth_good)
	await wait(2.0)
	# --- Wat's mushrooms: burn them both
	s._show("wat_ring")
	await wait(2.0)
	print("wat brought ", s.specimen.species, " kinds ", s._specimen_left().map(func(h2): return h2.kind))
	await shot("sp02_mushrooms")
	# save and load while he waits
	SaveGame.save(g)
	var sp_before: String = s.specimen.species
	SaveGame.load_into(g)
	print("after reload: current ", s.current, " species ", s.specimen.get("species", "-"), " pieces found ", s._specimen_left().size(), " (was ", sp_before, ")")
	for h3 in s._specimen_left():
		g._burn_herb(h3)
	await wait(0.4)
	print("after burning both: current '", s.current, "' last pending ", s.pending[s.pending.size() - 1])
	# --- Maud's tea left unanswered overnight
	s._show("maud_tea")
	await wait(1.5)
	var left: Array = s._specimen_left()
	g._sleep()
	await wait(7.5)
	while g.sleeping:
		await wait(0.5)
	print("morning: specimen ", s.specimen, " pieces still herbs ", left.filter(func(x): return is_instance_valid(x)).size(), " tags ", left.filter(func(x): return is_instance_valid(x) and x.prep.has("specimen")).size())
	print("notes ", s.mail.map(func(m): return m.lines[0]))
	SaveGame.wipe()
	print("SPECIMEN DONE")
	quit()
