extends SceneTree
## Letters by the carrier: one comes, you read it, you put a bottle in the
## box, and next morning the reply brings the money. Another, left too long,
## lapses.
var g

func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()

func wait(s: float) -> void:
	await create_timer(s).timeout

func run() -> void:
	await wait(0.8)
	var s: Shop = g.shop
	print("post picks by day: ", Requests.next({}, {}, 6, [], 5, "spring", false, true), " / day 3: '", Requests.next({}, {}, 3, [], 5, "spring", false, true), "'")
	var leak := []
	for d in range(1, 70):
		var id := Requests.next({}, {}, d, [], 5, Seasons.of_day(d), false, false)
		if Requests.get_req(id).get("post", false):
			leak.append(id)
	print("post requests at the door: ", leak)
	s.mail.clear()
	s._rebuild_mail()
	g.day = 6
	var tries := 0
	s.morning(6)
	var once: int = s.mail.size()
	s.morning(6)
	print("rolled once a day: ", s.mail.size() == once)
	while not s.mail.any(func(m): return m.has("order")) and tries < 60:
		s._order_rolled = -1
		s.morning(6)
		tries += 1
	print("order letter after ", tries, " mornings: ", s.mail.filter(func(m): return m.has("order")).map(func(m): return m.order))
	g.world.position.x = -(s.ox + s.width() - g.vs.x)
	g._clamp_world()
	await wait(0.5)
	# read it from the mat
	var n: Node2D = s.mail_nodes[s.mail_nodes.size() - 1]
	var np: Vector2 = n.get_global_transform_with_canvas() * Vector2.ZERO
	g._down(0, np)
	g._up(0, np)
	await wait(0.3)
	print("open order ", s.open_order, " paper ", g.paper.mode)
	g.paper.close()
	await wait(0.3)
	root.get_viewport().get_texture().get_image().save_png("/tmp/post_box.png")
	# tap the tucked letter to read it again
	var lp: Vector2 = s.post_box.get_global_transform_with_canvas() * Vector2(0, -PostBoxH() - 10)
	g._down(0, lp)
	g._up(0, lp)
	await wait(0.2)
	print("reread ", g.paper.mode)
	g.paper.close()
	# a good bottle in the box
	var req := Requests.get_req(s.open_order.id)
	var b: Bottle = g.hearth.bottles[0]
	var aw := {}
	for v in req.accept:
		aw[v] = 0.7
		break
	b.fill({"point": Vector2(-1.2, 1.2), "color": Color(0.7, 0.7, 0.9), "thick": 0.0, "conc": 0.3, "awake": aw, "strengths": aw, "bane": 0.0, "herbs": ["sage"], "impurity": 0.0}, 1.0)
	var coins0: int = s.coins
	print("offered ", s.post_offer(b), " pending ", s.pending.size(), " box bottle ", s.post_box.has_bottle, " coins now ", s.coins - coins0)
	root.get_viewport().get_texture().get_image().save_png("/tmp/post_box2.png")
	g._sleep()
	await wait(7.5)
	while g.sleeping:
		await wait(0.5)
	g.paper.close()
	var reply: Array = s.mail.filter(func(m): return m.has("coins"))
	print("reply notes with coins ", reply.size(), " ", reply[0].coins if not reply.is_empty() else 0, " box emptied ", not s.post_box.has_bottle)
	if not reply.is_empty():
		var idx: int = s.mail.find(reply[0])
		var rp: Vector2 = s.mail_nodes[idx].get_global_transform_with_canvas() * Vector2.ZERO
		var gp2: Vector2 = g.world.to_global(g.wpos(rp))
		print("dbg sleeping ", g.sleeping, " moon ", g.moon.hit(rp), " nav ", g.nav.hit(rp), " set ", g.settings_btn.hit(rp), " node local ", s.mail_nodes[idx].to_local(gp2).length(), " order ", s.read_order(gp2))
		print("before: mail ", s.mail.size(), " nodes ", s.mail_nodes.size(), " coins ", s.coins, " paper ", g.paper.mode)
		g._down(0, rp)
		print("after: mail ", s.mail.size(), " coins ", s.coins)
		print("tap role ", g.touches[0].role, " at ", rp.round(), " world x ", g.world.position.x, " paper ", g.paper.mode)
		g._up(0, rp)
		await wait(0.3)
		print("paid on reading ", s.coins - coins0, " reply still on mat ", s.mail.has(reply[0]), " mail ", s.mail.size())
		g.paper.close()
	# another, never answered
	s.open_order = {"id": "post_captain", "day": g.day}
	for k in 4:
		g._sleep()
		await wait(7.5)
		if s.open_order.is_empty():
			print("lapsed after ", k + 1, " nights; done ", s.done.get("post_captain", "-"))
			break
	SaveGame.save(g)
	s.open_order = {"id": "post_abbey", "day": 3}
	SaveGame.save(g)
	s.open_order = {}
	SaveGame.load_into(g)
	print("order after reload ", s.open_order)
	SaveGame.wipe()
	print("POST DONE")
	quit()

func PostBoxH() -> float:
	return Shop.PostBox.H
