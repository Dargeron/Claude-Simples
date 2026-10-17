extends SceneTree
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func run() -> void:
	await create_timer(0.8).timeout
	var p: Plant = g.pots[0].plant
	var n := p._leaves.size()
	for k in int(n * 0.6):
		var l = p._leaves[p._leaves.size() - 1 - k]
		if not l.ref.cut:
			p.pick_leaf(l)
	await create_timer(3.0).timeout
	print("leaves ", n, " taken ", snappedf(p.taken, 0.01), " stress ", snappedf(p.stress, 0.01), " yellow ", snappedf(p.yellow, 0.01))
	g._sleep()
	await create_timer(7.5).timeout
	print("next day taken ", p.taken, " stress ", snappedf(p.stress, 0.01), " yellow ", snappedf(p.yellow, 0.01))
	var q: Plant = g.pots[1].plant
	var m := q._leaves.size()
	for k in int(m * 0.25):
		q.pick_leaf(q._leaves[k])
	print("light picking: taken ", snappedf(q.taken, 0.01), " stress ", q.stress)
	SaveGame.wipe()
	quit()
