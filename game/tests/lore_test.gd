extends SceneTree
func _initialize():
	for dt in [0.05, 0.2, 0.33, 0.5, 0.8]:
		print("day_t %.2f  sage %.2f  bell flower %.2f  lace %.2f" % [dt, Lore.vitality("sage", "leaf", dt, 0.1, 0.0, false).vital, Lore.vitality("bell", "flower", dt, 0.1, 0.0, false).vital, Lore.vitality("lace", "leaf", dt, 0.5, 0.0, false).vital])
	print("lace2 bane at new moon %.2f full %.2f" % [Lore.vitality("lace2", "leaf", 0.3, 0.0, 0.0, false).bane_k, Lore.vitality("lace2", "leaf", 0.3, 0.5, 0.0, false).bane_k])
	print("pinched sage leaf at noon %.2f" % Lore.vitality("sage", "leaf", 0.33, 0.1, 0.0, true).vital)
	var b := Brew.new()
	b.water = 0.8
	for i in 4:
		b.add_herb("sage", "leaf", {}, {"vital": 1.3})
	b.add_herb("bell", "flower", {}, {})
	for i in 300:
		b.step(0.25, 0.55, 0.0)
	print("herbs ", b.herbs(), " awake ", b.awake)
	var sn := b.snapshot()
	var req := Requests.get_req("maud_sleep")
	print("judge ", Requests.judge(req, sn), " fine ", Requests.fine(req, sn))
	for v in ["good", "harm", "wrong"]:
		for k in 3:
			print(v, " ", Requests.postscript(v, "sage", v == "good" and k == 0))
	quit()
