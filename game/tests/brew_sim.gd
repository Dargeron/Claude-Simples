extends SceneTree
## Headless brewing scenarios, printed as a timeline, for tuning.

func run(title: String, setup: Callable, fire: float, secs: float, stir := 0.0) -> void:
	var b := Brew.new()
	b.water = 0.8
	b.temp = 0.45
	setup.call(b)
	print("== ", title)
	var t := 0.0
	var next := 0.0
	while t < secs:
		b.vortex = stir
		b.step(0.1, fire, stir)
		t += 0.1
		if t >= next:
			next += secs / 6.0
			var st := []
			for v in b.strengths:
				st.append("%s %.2f/%.2f" % [v, b.strengths[v], b.membership(v)])
			print("  t%3d temp %.2f W %.2f P(%.2f,%.2f) conc %.2f bane %.2f awake %s | %s" % [t, b.temp, b.water, b.point.x, b.point.y, b.conc, b.bane, b.awake.keys(), ", ".join(st)])

func _initialize() -> void:
	run("4 moon sage leaves, one log", func(b): b.add_herb("sage", "leaf", {}); b.add_herb("sage", "leaf", {}); b.add_herb("sage", "leaf", {}); b.add_herb("sage", "leaf", {}), 0.55, 90.0)
	run("4 moon sage leaves, no fire", func(b): for i in 4: b.add_herb("sage", "leaf", {}), 0.0, 120.0)
	run("sage sprig (5 leaves 2 flowers), embers", func(b): b.add_herb("sage", "sprig", {"leaves": 5, "flowers": 2, "stems": 3}), 0.2, 120.0)
	run("3 fever bell flowers, two logs", func(b): for i in 3: b.add_herb("bell", "flower", {}), 0.85, 90.0)
	run("4 lace leaves, one log", func(b): for i in 4: b.add_herb("lace", "leaf", {}), 0.55, 90.0)
	run("4 lace leaves, cold", func(b): for i in 4: b.add_herb("lace", "leaf", {}), 0.0, 120.0)
	run("4 widow's lace leaves, cold", func(b): for i in 4: b.add_herb("lace2", "leaf", {}), 0.0, 120.0)
	run("grave sage sprig, hard boil", func(b): b.add_herb("sage2", "sprig", {"leaves": 5, "flowers": 2, "stems": 3}), 1.0, 120.0)
	run("4 moon sage leaves, one log, stirring sunwise", func(b): for i in 4: b.add_herb("sage", "leaf", {}), 0.55, 60.0, 4.0)
	var rb := Brew.new()
	rb.water = 0.8
	rb.temp = 0.6
	var seen := []
	rb.reacted.connect(func(k): seen.append(k))
	for i in 2:
		rb.add_herb("bell", "flower", {})
		rb.add_herb("sage", "flower", {})
	for i in 200:
		rb.step(0.1, 0.55, 0.0)
	print("== reactions seen: ", seen, " stir_angle ", rb.stir_angle)
	var wb := Brew.new()
	wb.water = 0.8
	for i in 4:
		wb.add_herb("lace2", "leaf", {})
	for i in 300:
		wb.step(0.1, 0.5, 0.0)
	var bane0 := wb.bane
	for i in 600:
		wb.step(0.1, 1.15, 0.0)
	print("== widow boiled: bane before %.2f after %.2f awake %s temp %.2f" % [bane0, wb.bane, wb.awake, wb.temp])
	quit()
