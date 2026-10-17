extends SceneTree
## Visitors who want the herb itself: a fresh meadow cap for Hob (good), a
## May Lily leaf for Jory's "garlic" (harm), a sage leaf for the pedlar's
## saffron (wrong), a limp knitbone leaf for Agnes (weak). They won't take a
## bottle. Notes the next morning.
var g

func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()

func wait(s: float) -> void:
	await create_timer(s).timeout

func hand_over(sp: String, kind: String, fresh := 1.0) -> String:
	var s: Shop = g.shop
	var vp: Vector2 = s.visitor.get_global_transform_with_canvas() * Vector2(0, -s.visitor.height * 0.5)
	var h: Herb = g.make_specimen(sp, kind, vp)
	h.freshness = fresh
	h.lift()
	var hp: Vector2 = h.get_global_transform_with_canvas() * Vector2.ZERO
	g.touches[5] = {"pos": hp, "prev": hp, "start": hp + Vector2(0, 100), "vel": Vector2.ZERO, "role": "herb", "time": 0.6, "herb": h}
	g._up(5, vp)
	await wait(0.2)
	return s.pending[s.pending.size() - 1].verdict if not s.pending.is_empty() else "-"

func run() -> void:
	await wait(0.8)
	var s: Shop = g.shop
	s._knock_t = 9999.0
	g.world.position.x = -(s.ox + s.width() - g.vs.x)
	g._clamp_world()
	g._go_room(2)
	await wait(1.4)
	s._show("hob_broth")
	await wait(1.0)
	var b: Bottle = g.hearth.bottles[0]
	b.fill({"point": Vector2(-1.2, 1.2), "color": Color(0.7, 0.7, 0.9), "thick": 0.0, "conc": 0.3, "awake": {"vigour": 0.6}, "strengths": {"vigour": 0.6}, "bane": 0.0, "herbs": ["sage"], "impurity": 0.0}, 1.0)
	print("bottle taken ", s.offer(b))
	print("hob gets a meadow cap: ", await hand_over("cap", "plant"), " current '", s.current, "'")
	await wait(2.0)
	s._show("jory_ramsons")
	await wait(1.0)
	print("jory gets May Lily: ", await hand_over("ramsons2", "leaf"))
	await wait(2.0)
	s._show("pedlar_saffron")
	await wait(1.0)
	print("pedlar gets sage: ", await hand_over("sage", "leaf"))
	await wait(2.0)
	s._show("agnes_leaves")
	await wait(1.0)
	print("agnes gets a limp knitbone leaf: ", await hand_over("knit", "leaf", 0.2))
	print("pending ", s.pending.map(func(p): return [p.req, p.verdict]))
	g._sleep()
	await wait(7.5)
	while g.sleeping:
		await wait(0.5)
	print("notes ", s.mail.map(func(m): return m.lines[0]))
	SaveGame.wipe()
	print("WANTS DONE")
	quit()
