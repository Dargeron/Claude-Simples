extends SceneTree
## Honey and spirit in the brew, headless.
func show(title: String, b: Brew) -> void:
	print("%s: temp %.2f hk %.2f sk %.2f P(%.2f,%.2f) awake %s bane %.2f soothing %.2f" % [title, b.temp, b.honey_k(), b.spirit_k(), b.point.x, b.point.y, b.awake, b.bane, b.strengths.get("soothing", 0.0)])
func _initialize():
	var a := Brew.new()
	a.water = 0.8
	for i in 4:
		a.add_herb("sage", "leaf", {})
	for i in 360:
		a.step(0.25, 0.55, 0.0)
	show("sage, no honey", a)
	a.add_honey(0.2)
	for i in 40:
		a.step(0.25, 0.55, 0.0)
	show("sage + 2 honey", a)
	var c := Brew.new()
	c.water = 0.8
	c.temp = 0.2
	c.add_herb("bell", "root", {})
	for i in 360:
		c.step(0.25, 0.0, 0.0)
	show("bell root, cold water", c)
	var d := Brew.new()
	d.water = 0.8
	d.temp = 0.2
	d.add_spirit(0.3)
	d.add_herb("bell", "root", {})
	for i in 360:
		d.step(0.25, 0.0, 0.0)
	show("bell root, cold, 3 spirit", d)
	var seen := []
	d.reacted.connect(func(k): seen.append(k))
	for i in 400:
		d.step(0.25, 1.2, 0.0)
	show("then boiled hard", d)
	print("reactions ", seen)
	var e := Brew.new()
	e.water = 0.8
	e.add_herb("lace", "leaf", {})
	e.add_herb("lace", "leaf", {})
	e.add_herb("lace", "leaf", {})
	e.add_herb("lace", "leaf", {})
	e.add_spirit(0.3)
	for i in 400:
		e.step(0.25, 0.0, 0.0)
	show("lace leaves cold in spirit (binding tincture)", e)
	var sn := e.snapshot()
	print("agnes_bag -> ", Requests.judge(Requests.get_req("agnes_bag"), sn), " keeps ", Requests.keeps(sn))
	print("pip_baby with spirit -> ", Requests.judge(Requests.get_req("pip_baby"), a.snapshot().merged({"spirit": 0.15}, true)))
	print("hob_children sage+honey -> ", Requests.judge(Requests.get_req("hob_children"), a.snapshot()))
	var a2 := a.snapshot()
	a2.honey = 0.0
	print("hob_children no honey -> ", Requests.judge(Requests.get_req("hob_children"), a2))
	quit()
