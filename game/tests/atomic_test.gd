extends SceneTree
## Saves are written aside and moved into place; a damaged save falls back on
## the copy kept at the last good load, and that copy isn't overwritten by
## the damaged one.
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
	var P: String = SaveGame.PATH
	g.day = 7
	SaveGame.save(g)
	print("saved: main ", FileAccess.file_exists(P), " tmp left ", FileAccess.file_exists(P + ".tmp"))
	print("good load ", SaveGame.load_into(g), " bak ", FileAccess.file_exists(P + ".bak"), " day ", g.day)
	g.day = 9
	SaveGame.save(g)
	# the app killed mid-write: the main file is half a file
	var f := FileAccess.open(P, FileAccess.WRITE)
	f.store_string("garbage, half a sav")
	f.close()
	g.day = 1
	print("damaged load ", SaveGame.load_into(g), " day (from the backup) ", g.day)
	g.day = 1
	print("and again ", SaveGame.load_into(g), " day ", g.day)
	SaveGame.save(g)
	print("saved over it: load ", SaveGame.load_into(g), " day ", g.day)
	SaveGame.wipe()
	DirAccess.remove_absolute(P + ".bak")
	print("ATOMIC DONE")
	quit()
