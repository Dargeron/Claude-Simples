extends SceneTree
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func run() -> void:
	await create_timer(0.6).timeout
	g.shop.restore({"coins": 7, "rep": 3, "queue": [3, 4], "current": 2, "pending": [{"req": 1, "verdict": "good", "label": []}], "mail": [], "visits": 1})
	print("current ", g.shop.current, " waiting ", g.shop.waiting(), " pending ", g.shop.pending)
	g.shop.night()
	print("done ", g.shop.done, " mail ", g.shop.mail.size(), " rep ", g.shop.reputation)
	g.shop.restore({"current": -1})
	print("current after -1: '", g.shop.current, "'")
	SaveGame.wipe()
	quit()
