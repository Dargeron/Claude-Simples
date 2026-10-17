extends SceneTree
## Notes written on the blank last page of an older herbal (one page fewer)
## stay on the blank last page after the herbal grows; same-version saves
## are untouched.
var g

func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()

func run() -> void:
	await create_timer(0.6).timeout
	var n: int = g.paper.herbal_marks.size()
	var stroke := {"pts": [Vector2(0.1, 0.1), Vector2(0.5, 0.5)], "w": 0.01, "col": Color.BLACK}
	g.paper.herbal_marks[3] = [stroke]
	g.paper.herbal_marks[n - 1] = [stroke, stroke]
	SaveGame.save(g)
	SaveGame.load_into(g)
	print("same version: page 3 ", g.paper.herbal_marks[3].size(), " last ", g.paper.herbal_marks[n - 1].size(), " last-1 ", g.paper.herbal_marks[n - 2].size())
	# make it look like a save from a herbal one page shorter: its blank page was index n-2
	var f := FileAccess.open(SaveGame.PATH, FileAccess.READ)
	var d: Dictionary = f.get_var()
	f.close()
	var marks: Array = d.herbal_marks
	marks.resize(n - 1)
	marks[n - 2] = [stroke, stroke, stroke]
	d.herbal_marks = marks
	var w := FileAccess.open(SaveGame.PATH, FileAccess.WRITE)
	w.store_var(d)
	w.close()
	for i in n:
		g.paper.herbal_marks[i] = []
	SaveGame.load_into(g)
	print("older save: page 3 ", g.paper.herbal_marks[3].size(), " new page ", g.paper.herbal_marks[n - 2].size(), " blank last ", g.paper.herbal_marks[n - 1].size())
	SaveGame.wipe()
	print("MARKS DONE")
	quit()
