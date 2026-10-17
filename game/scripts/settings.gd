class_name Settings
extends RefCounted
## The few things a player may want to change: music, sounds, the buzz in
## the hand. Kept in their own little file, so starting afresh keeps them.

static var PATH: String = (OS.get_environment("SIMPLES_SAVE") + ".cfg") if OS.get_environment("SIMPLES_SAVE") != "" else "user://settings.cfg"

static var music := true
static var sounds := true
static var buzz := true
static var _loaded := false

static func load_settings() -> void:
	if _loaded:
		return
	_loaded = true
	var cf := ConfigFile.new()
	if cf.load(PATH) == OK:
		music = cf.get_value("audio", "music", true)
		sounds = cf.get_value("audio", "sounds", true)
		buzz = cf.get_value("touch", "buzz", true)

static func save_settings() -> void:
	var cf := ConfigFile.new()
	cf.set_value("audio", "music", music)
	cf.set_value("audio", "sounds", sounds)
	cf.set_value("touch", "buzz", buzz)
	cf.save(PATH)

## Music on its own bus, everything else on another, both into the master.
static func ensure_buses() -> void:
	for name in ["Music", "Sfx"]:
		if AudioServer.get_bus_index(name) < 0:
			AudioServer.add_bus()
			var idx := AudioServer.bus_count - 1
			AudioServer.set_bus_name(idx, name)
			AudioServer.set_bus_send(idx, "Master")

static func apply() -> void:
	ensure_buses()
	AudioServer.set_bus_mute(AudioServer.get_bus_index("Music"), not music)
	AudioServer.set_bus_mute(AudioServer.get_bus_index("Sfx"), not sounds)

static func toggle(key: String) -> void:
	match key:
		"music":
			music = not music
		"sounds":
			sounds = not sounds
		"buzz":
			buzz = not buzz
	apply()
	save_settings()

static func value(key: String) -> bool:
	match key:
		"music":
			return music
		"sounds":
			return sounds
		"buzz":
			return buzz
	return false
