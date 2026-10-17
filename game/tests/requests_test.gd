extends SceneTree
## The village's order of business over a few weeks, and the judge's verdicts.
func _initialize():
	var done := {}
	var done_day := {}
	var order := []
	var outcomes := {"hob_fever": "good", "tam_border": "good", "tam_back": "weak", "maud_grandson": "good", "jory_cold": "good", "pip_grandfather": "strong"}
	for day in 70:
		var skip := []
		for v in 2:
			var id := Requests.next(done, done_day, day, skip, 99, Seasons.of_day(day))
			if id == "":
				continue
			skip.append(id)
			order.append("d%d%s:%s" % [day, Seasons.of_day(day).substr(0, 2), id])
		for id in skip:
			done[id] = outcomes.get(id, "weak")
			done_day[id] = day
	print(", ".join(order))
	var seen := {}
	for o in order:
		seen[o.split(":")[1]] = true
	for r in Requests.LIST:
		if not seen.has(r.id):
			print("never came: ", r.id)
	var cases := [
		["hob_cough", {"awake": {"cleansing": 0.5}, "bane": 0.0}],
		["hob_cough", {"awake": {"cleansing": 0.5, "sleep": 0.3}, "bane": 0.0}],
		["pip_baby", {"awake": {"soothing": 0.5}, "bane": 0.05}],
		["pip_baby", {"awake": {"soothing": 0.5}, "bane": 0.0}],
		["pip_baby", {"awake": {"sleep": 1.0}, "bane": 0.0}],
		["maud_heart", {"awake": {"binding": 0.2}, "bane": 0.0}],
		["tam_wedding", {"awake": {"sleep": 0.4, "courage": 0.3}, "bane": 0.0}],
		["jory_storm", {"awake": {"vigour": 0.6}, "bane": 0.25}],
	]
	for c in cases:
		var req := Requests.get_req(c[0])
		var v := Requests.judge(req, c[1])
		print(c[0], " ", c[1].awake, " bane ", c[1].bane, " -> ", v, " : ", Requests.note(req, v)[0])
	quit()
