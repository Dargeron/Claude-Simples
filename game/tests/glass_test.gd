extends SceneTree
## The glass of water on the sill: a leaf of each twin dropped in, what it
## does and what the water does; a ground herb; tap to throw it out.
var g
var out := "/tmp/glassshots/"

func _initialize():
	SaveGame.wipe()
	DirAccess.make_dir_recursive_absolute(out)
	g = load("res://scenes/garden.tscn").instantiate()
	root.add_child(g)
	run()

func wait(s: float) -> void:
	await create_timer(s).timeout

func shot(name: String) -> void:
	await process_frame
	await process_frame
	root.get_viewport().get_texture().get_image().save_png(out + name + ".png")
	print("shot ", name)

func drop_in(sp: String, prep := {}) -> Herb:
	var gl: WaterGlass = g.hearth.glass
	var herb: Herb = g._spawn_herb({"kind": "leaf", "species": sp, "pts": g.pots[0].plant._leaves[0].pts, "s": 40.0, "ang": 0.0, "pos": Vector2.ZERO}, 1.0)
	herb.prep = prep
	herb.lift()
	herb.global_position = gl.to_global(Vector2(0, -150))
	var hp: Vector2 = herb.get_global_transform_with_canvas() * Vector2.ZERO
	g.touches[5] = {"pos": hp, "prev": hp, "start": hp + Vector2(0, -120), "vel": Vector2.ZERO, "role": "herb", "time": 0.6, "herb": herb}
	g._up(5, hp)
	return herb

func tap_glass() -> void:
	var gl: WaterGlass = g.hearth.glass
	var gp: Vector2 = gl.get_global_transform_with_canvas() * Vector2(0, -60)
	g._down(0, gp)
	await process_frame
	print("tap role ", g.touches[0].role if g.touches.has(0) else "-")
	g._up(0, gp)

func run() -> void:
	await wait(0.8)
	g.pots[0].plant.set_species("lace", 1.4, 11)
	await wait(0.3)
	var gl: WaterGlass = g.hearth.glass
	g.world.position.x = -(g.garden_w - 200.0)
	g._clamp_world()
	await wait(0.5)
	print("glass at ", gl.global_position.round(), " screen ", (gl.get_global_transform_with_canvas() * Vector2.ZERO).round())
	await shot("g00_sill")
	for c in [["lace", {}], ["lace2", {}], ["crocus", {}], ["knit", {"ground": 1.0}], ["sage", {"dried": 1.0}]]:
		var h := drop_in(c[0], c[1])
		await wait(0.2)
		print(c[0], " ", c[1], " in glass ", gl.herb == h, " floats ", gl.floats, " herbs list has it ", g.herbs.has(h))
		await wait(3.4)
		print("  says ", g.senses.lines, " bleed a ", snappedf(gl.bleed.a, 0.01), " target ", snappedf(gl.target.a, 0.01))
		await shot("g_" + c[0])
		# a second herb bounces off while one's in it
		if c[0] == "lace":
			var h2 := drop_in("mint")
			await wait(0.1)
			print("  second kept out ", gl.herb == h, " mint loose ", g.herbs.has(h2))
		await tap_glass()
		await wait(0.7)
		print("  emptied ", gl.herb == null, " freed ", not is_instance_valid(h) or h.is_queued_for_deletion(), " bleed ", snappedf(gl.bleed.a, 0.01))
	# one left in the glass over a save and a load
	var hs := drop_in("crocus")
	await wait(2.0)
	print("z: herb ", hs.get_effective_z() if hs.has_method("get_effective_z") else hs.z_index + g.herbs_node.z_index, " front ", gl.z_index + gl.front.z_index)
	SaveGame.save(g)
	gl.herb.queue_free()
	gl.herb = null
	gl.bleed.a = 0.0
	print("saved ok ", SaveGame.load_into(g), " glass herb back ", gl.herb != null and gl.herb.species_id == "crocus", " bleed ", snappedf(gl.bleed.a, 0.01), " in herbs ", g.herbs.has(gl.herb))
	await wait(0.3)
	await shot("g_reloaded")
	await tap_glass()
	await wait(0.6)
	# a herb let go right over the notebook's cover is pressed, not put in the glass
	var nb = g.hearth.notebook
	var hn: Herb = g._spawn_herb({"kind": "leaf", "species": "sage", "pts": g.pots[0].plant._leaves[0].pts, "s": 40.0, "ang": 0.0, "pos": Vector2.ZERO}, 1.0)
	hn.lift()
	hn.global_position = nb.to_global(Vector2(30, -30))
	var np: Vector2 = hn.get_global_transform_with_canvas() * Vector2.ZERO
	g.touches[5] = {"pos": np, "prev": np, "start": np + Vector2(0, -120), "vel": Vector2.ZERO, "role": "herb", "time": 0.6, "herb": hn}
	g._up(5, np)
	print("over the cover: in glass ", gl.herb == hn, " pressed ", not g.herbs.has(hn) and gl.herb != hn)
	g.paper.close()
	SaveGame.wipe()
	print("GLASS DONE")
	quit()
