extends SceneTree
var g
func _initialize():
	SaveGame.wipe()
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()
func run() -> void:
	await create_timer(0.8).timeout
	g.world.position.x = -(g.shop.ox + g.shop.width() - g.vs.x)
	var ids := ["wat_ewes", "bran_burn", "pedlar_feet", "agnes_labour", "wil_charter", "pip_baby"]
	for i in ids.size():
		var sh = g.shop
		var req: Dictionary = Requests.get_req(ids[i])
		sh.current = ids[i]
		sh.visitor.tex = sh._textures[req.who]
		sh.visitor.height = sh.HEIGHTS.get(req.who, 620.0)
		sh.visitor.visible = true
		sh.visitor.modulate.a = 1.0
		sh.slip.lines = req.text
		sh.slip.visible = true
		sh.slip.modulate.a = 1.0
		sh.slip.queue_redraw()
		await create_timer(0.4).timeout
		root.get_viewport().get_texture().get_image().save_png("/tmp/vis_%d.png" % i)
	SaveGame.wipe()
	quit()
