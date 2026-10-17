class_name Shop
extends Node2D
## The front room: the door the village knocks at, the counter, the coin
## bowl, the slate, and the old herbal. Visitors stand in the doorway as ink
## silhouettes with their trouble written on a slip. Hand them a bottle.
## What came of it arrives the next morning, under the door.

signal knocked

const REF_H := 1200.0
const STAND := Vector2(610, 990)
const SLIP_AT := Vector2(840, 300)
const COUNTER := Vector2(1230, 2150)
const COUNTER_Y := 690.0
const FLOOR_Y := 1010.0
const BOWL_AT := Vector2(1470, 690)
const HERBAL_AT := Vector2(1830, 688)
const SLATE := Rect2(1572, 380, 108, 146)
const MAT := Vector2(560, 975)
const BELL := Vector2(1324, 598)
const TIN_AT := Vector2(1640, 690)
const CRATE_AT := Vector2(2030, 700)
const SEED_PRICE := 3
const BOTTLE_PRICE := 2
const HONEY_PRICE := 3
const SPIRIT_PRICE := 4
const STILL_PRICE := 25
const SHELF_AT := Vector2(1010, 700)
# fair days: the pedlar leaves his basket by the door
const FAIR_EVERY := 7
const BASKET_AT := Vector2(915, 1066)
const PEDLAR_WARES := {
	"spring": [["knit", 4], ["cham", 4], ["mint", 3], ["ramsons", 3]],
	"summer": [["crocus", 8], ["cham", 4], ["knit", 4], ["mint", 3]],
	"autumn": [["crocus", 8], ["mint", 3], ["knit", 4], ["cham", 4]],
	"winter": [["crocus", 8], ["ramsons", 3], ["knit", 4]],
}
const HEIGHTS := {"old_woman": 590.0, "stout_miller": 620.0, "small_girl": 470.0, "tall_young": 700.0, "thin_fisherman": 640.0,
	"smith": 700.0, "midwife": 650.0, "shepherd": 600.0, "pedlar": 680.0, "scribe": 690.0}

var g
var ox := 0.0
var s := 1.0
var bg: Sprite2D
var visitor: Visitor
var slip: Slip
var bowl: CoinBowl
var slate: Slate
var herbal: HerbalProp
var tin: SeedTin
var basket: PedlarBasket
var snote
var basket_day := -1
var basket_items: Array = []      # [{id, price, sold}]
var basket_seen := true
var fair_note_sent := false
var tally := {}                   # verdicts this year, for the letter at the year's end
# a letter asking for something by the carrier: {id, day} once it has been read
var open_order := {}
var _order_rolled := -1            # the day a letter was last asked for
var post_box: PostBox
const POST_AT := Vector2(338, 1056)
const ORDER_DAYS := 4
var dusk_tried := false            # whether anyone has come knocking after dark tonight
var _dusk_t := 0.0

func _roll_dusk() -> void:
	_dusk_t = randf_range(4.0, 20.0) if randf() < 0.5 else 9999.0
var crate: BottleCrate
var shelf: StoreShelf
var specimen := {}             # what a visitor has brought to be named: {id, species, herbs}
var mail: Array = []           # notes waiting on the mat: {text: lines, rep}
var mail_nodes: Array = []
var coins := 0
var reputation := 0
var current := ""             # id of the request in the doorway, "" for none
var pending: Array = []        # [{req, verdict, label}] to be answered next morning
var done := {}                 # request id -> how it went
var done_day := {}             # request id -> the day it was answered
var visits_today := 0
var _knock_t := 25.0
var _textures := {}

func build(garden, x0: float, k: float) -> void:
	g = garden
	_roll_dusk()
	bg = Sprite2D.new()
	bg.texture = load("res://assets/art/bg_shop.jpg")
	bg.centered = false
	bg.z_index = -10
	add_child(bg)
	var post := Hearth.Post.new()
	post.z_index = -6
	post.name = "Post"
	add_child(post)
	slate = Slate.new()
	slate.shop = self
	slate.z_index = -5
	add_child(slate)
	bowl = CoinBowl.new()
	bowl.shop = self
	bowl.z_index = 1
	add_child(bowl)
	herbal = HerbalProp.new()
	herbal.z_index = 1
	add_child(herbal)
	tin = SeedTin.new()
	tin.font = g.font_hand
	tin.z_index = 1
	snote = Props.WallNote.new()
	snote.font = g.font_hand
	snote.w = 380.0
	snote.h = 210.0
	snote.size = 28
	snote.lines = ["Let a bottle go over a visitor", "and they'll take it, and pay", "into the bowl. Word of how it", "went comes under the door", "the next morning."]
	snote.z_index = -5
	snote.rotation = 0.03
	add_child(snote)
	post_box = PostBox.new()
	post_box.shop = self
	post_box.z_index = 1
	add_child(post_box)
	basket = PedlarBasket.new()
	basket.shop = self
	basket.z_index = 1
	add_child(basket)
	basket.visible = false
	add_child(tin)
	crate = BottleCrate.new()
	crate.font = g.font_hand
	crate.z_index = 1
	add_child(crate)
	shelf = StoreShelf.new()
	shelf.font = g.font_hand
	shelf.shop = self
	shelf.z_index = -4
	add_child(shelf)
	visitor = Visitor.new()
	visitor.z_index = 2
	visitor.visible = false
	add_child(visitor)
	slip = Slip.new()
	slip.font = g.font_hand
	slip.z_index = -4
	slip.visible = false
	add_child(slip)
	for id in HEIGHTS:
		var path := "res://assets/art/visitor_%s.png" % id
		_textures[id] = load(path) if ResourceLoader.exists(path) else load("res://assets/art/visitor_stout_miller.png")
	layout(x0, k)

func at(p: Vector2) -> Vector2:
	return Vector2(ox, 0) + p * s

func width() -> float:
	return bg.texture.get_width() * s

func layout(x0: float, k: float) -> void:
	ox = x0
	s = k
	bg.position = Vector2(ox, 0)
	bg.scale = Vector2.ONE * s
	get_node("Post").position = Vector2(ox, 0)
	get_node("Post").scale = Vector2.ONE * s
	slate.position = at(SLATE.position)
	slate.scale = Vector2.ONE * s
	bowl.position = at(BOWL_AT)
	bowl.scale = Vector2.ONE * s
	herbal.position = at(HERBAL_AT)
	herbal.scale = Vector2.ONE * s
	tin.position = at(TIN_AT)
	tin.scale = Vector2.ONE * s
	snote.position = at(Vector2(1470, 845))
	snote.scale = Vector2.ONE * s
	post_box.position = at(POST_AT)
	post_box.scale = Vector2.ONE * s
	basket.position = at(BASKET_AT)
	basket.scale = Vector2.ONE * s
	crate.position = at(CRATE_AT)
	crate.scale = Vector2.ONE * s
	shelf.position = at(SHELF_AT)
	shelf.scale = Vector2.ONE * s
	visitor.position = at(STAND)
	visitor.scale = Vector2.ONE * s
	slip.position = at(SLIP_AT)
	slip.scale = Vector2.ONE * s
	for i in mail_nodes.size():
		mail_nodes[i].position = at(MAT + Vector2(-60 + i * 70, 0))

func surface_y(x: float) -> float:
	var lx := (x - ox) / s
	if lx >= COUNTER.x:
		return COUNTER_Y * s
	return FLOOR_Y * s

# ---------------------------------------------------------------- visitors
func _process(delta: float) -> void:
	if g.sleeping:
		return
	if not specimen.is_empty() and current == specimen.id and visitor.visible and _specimen_left().is_empty():
		_answer(false)
	# in the rain only one comes, and later
	# few come to a herbalist with a bad name
	var most := 1 if (g.weather.today in ["rain", "snow"] or reputation < -3) else 2
	if current == "" and visits_today < most and g.day_t < 0.85:
		_knock_t -= delta
		if _knock_t <= 0.0:
			_arrive()
	# after dark, now and then, a knock that will not wait for morning
	elif current == "" and not dusk_tried and g.day_t >= 0.88 and g.day_t < 0.97:
		_dusk_t -= delta
		if _dusk_t <= 0.0:
			dusk_tried = true
			var id := Requests.next(done, done_day, g.day, _pending_ids(), reputation, g.season, true)
			if id != "":
				_show(id)

func waiting() -> bool:
	return current != ""

func _pending_ids() -> Array:
	var skip := []
	for p in pending:
		skip.append(Requests.id_of(p.req))
	return skip

func _arrive() -> void:
	var id := Requests.next(done, done_day, g.day, _pending_ids(), reputation, g.season)
	if id == "":
		_knock_t = 90.0
		return
	visits_today += 1
	_show(id)

## Someone at the door with their trouble on a slip.
func _show(id: String) -> void:
	current = id
	var req: Dictionary = Requests.get_req(current)
	visitor.tex = _textures[req.who]
	visitor.height = HEIGHTS.get(req.who, 620.0)
	visitor.appear()
	slip.lines = req.text
	slip.visible = true
	slip.modulate.a = 0.0
	if req.has("specimen"):
		_bring_specimen(id, req)
	var tw := slip.create_tween()
	tw.tween_interval(0.8)
	tw.tween_property(slip, "modulate:a", 1.0, 0.6)
	g._play("knock_door", -2.0)
	g._buzz(40)
	knocked.emit()

## A bottle let go over the visitor: they take it and go.
func offer(b: Bottle) -> bool:
	if current == "" or not visitor.visible:
		return false
	if Requests.get_req(current).has("specimen") or Requests.get_req(current).has("wants"):
		# they came to have something named, or for the herb itself, not for a bottle
		g._play("knock", -12.0, 0.6)
		visitor.shake()
		return false
	if b.level < 0.3 or b.content.is_empty():
		g._play("knock", -12.0, 0.6)
		visitor.shake()
		return false
	var req: Dictionary = Requests.get_req(current)
	var verdict := Requests.judge(req, b.content)
	# a strong, clean draught of few simples earns a little more
	var fine := verdict == "good" and Requests.fine(req, b.content)
	# a muddy one, thick with what should have been skimmed off, is talked of
	var murky := verdict in ["good", "weak"] and Requests.murky(b.content)
	var herbs: Array = b.content.get("herbs", [])
	pending.append({"req": current, "verdict": verdict, "label": b.label.duplicate(true), "fine": fine, "murky": murky, "herb": herbs[0] if not herbs.is_empty() else ""})
	var paid := int(req.pay) + (2 if fine else 0)
	coins += paid
	bowl.drop_coins(paid)
	g._play("coins", -2.0)
	g._buzz(30)
	# the bottle goes with them; an empty one takes its place on the side table
	b.level = 0.0
	b.content = {}
	b.cork = false
	b.label = []
	b.visible = false
	var tw := b.create_tween()
	tw.tween_interval(1.6)
	tw.tween_callback(func():
		b.position = g.hearth.table_pos(g.hearth.bottles.find(b))
		b.resting = true
		b.visible = true)
	current = ""
	slip.visible = false
	visitor.leave()
	_knock_t = randf_range(60.0, 120.0)
	return true

## Two pieces of whatever it is, laid on the floor at the visitor's feet.
func _bring_specimen(id: String, req: Dictionary) -> void:
	var sp: Dictionary = req.specimen
	var pick: Array = sp.pick
	var species: String = pick[randi() % pick.size()]
	var herbs := []
	for i in int(sp.get("n", 2)):
		var gp := to_global(at(STAND + Vector2(150.0 + i * 90.0, -260.0)))
		var h: Herb = g.make_specimen(species, String(sp.kind), gp)
		if h != null:
			h.prep["specimen"] = id
			herbs.append(h)
	specimen = {"id": id, "species": species, "herbs": herbs}

## The pieces still about (held, on the floor, on the bench, in the basket).
func _specimen_left() -> Array:
	if specimen.is_empty():
		return []
	return (specimen.herbs as Array).filter(func(h): return is_instance_valid(h) and not h.is_queued_for_deletion() and g.herbs.has(h))

## Handed back to the visitor: "it's good." Anything else of it gone: "it's not."
func give_specimen(h: Herb) -> bool:
	if specimen.is_empty() or current != specimen.id or not visitor.visible:
		return false
	if not (specimen.herbs as Array).has(h) or not visitor.hit(h.global_position):
		return false
	g.herbs.erase(h)
	h.queue_free()
	_answer(true)
	return true

## A herb handed over to someone who came for one: is it what they wanted,
## its twin, or something else; and is it fresh.
func give_herb(h: Herb) -> bool:
	if current == "" or not visitor.visible:
		return false
	var req: Dictionary = Requests.get_req(current)
	if not req.has("wants") or not visitor.hit(h.global_position):
		return false
	var w: Dictionary = req.wants
	var want: String = w.species
	var verdict := "wrong"
	if h.species_id == want and (w.get("kinds", []) as Array).has(h.kind):
		verdict = "good" if h.freshness >= 0.45 and h.prep.get("dried", 0.0) <= 0.0 else "weak"
	elif h.species_id == want + "2" or (want.ends_with("2") and h.species_id == want.trim_suffix("2")):
		verdict = "harm"
	pending.append({"req": current, "verdict": verdict, "herb": ""})
	g.herbs.erase(h)
	h.queue_free()
	coins += int(req.pay)
	bowl.drop_coins(int(req.pay))
	g._play("coins", -4.0)
	g._buzz(30)
	current = ""
	slip.visible = false
	visitor.leave()
	_knock_t = randf_range(60.0, 120.0)
	return true

func _answer(said_good: bool) -> void:
	var req: Dictionary = Requests.get_req(current)
	var truly_good: bool = specimen.species == req.specimen.good
	var verdict: String
	var key: String
	if said_good:
		verdict = "good" if truly_good else "harm"
		key = verdict
	else:
		verdict = "wrong" if truly_good else "good"
		key = "wrong" if truly_good else "good_no"
	pending.append({"req": current, "verdict": verdict, "note": key, "herb": specimen.species})
	coins += int(req.pay)
	bowl.drop_coins(int(req.pay))
	g._play("coins", -4.0)
	g._buzz(30)
	if not said_good:
		g.senses.say(["Then we'll leave them be."], 3.0)
	_drop_specimen()
	current = ""
	slip.visible = false
	visitor.leave()
	_knock_t = randf_range(60.0, 120.0)

## Whatever's left of it is just a herb now.
func _drop_specimen() -> void:
	for h in _specimen_left():
		h.prep.erase("specimen")
	specimen = {}

func over_visitor(gp: Vector2) -> bool:
	return visitor.visible and visitor.hit(gp)

## Overnight: last evening's visitors send word; whoever is still waiting goes home.
func night() -> void:
	for p in pending:
		var id := Requests.id_of(p.req)
		var req: Dictionary = Requests.get_req(id)
		if req.is_empty():
			continue
		var verdict: String = p.verdict
		tally[verdict] = int(tally.get(verdict, 0)) + 1
		reputation += Requests.REP.get(verdict, 0) - (1 if p.get("murky", false) else 0)
		done[id] = verdict
		done_day[id] = g.day
		var lines: Array = Requests.note(req, p.get("note", verdict)).duplicate()
		# one of E.W.'s instruments, sent back with thanks (once only)
		var tool: String = req.get("tool", "") if verdict == "good" else ""
		if tool != "" and (g.hearth.has_tool(tool) or _tool_coming(tool)):
			tool = ""
		if tool != "":
			lines.append("")
			lines.append_array(req.get("tool_note", []))
		# no "P.S." about the herb from a letter-writer far off, about an
		# animal, or about something only brought to be named
		var ps_herb: String = "" if (req.has("specimen") or p.get("post", false) or req.get("animal", false)) else String(p.get("herb", ""))
		if p.get("murky", false):
			# one postscript is enough: the muck, not the herb
			lines.append_array(Requests.MURKY_PS[randi() % Requests.MURKY_PS.size()])
		else:
			lines.append_array(Requests.postscript(verdict, ps_herb, p.get("fine", false)))
		var note := {"lines": lines, "verdict": verdict}
		if tool != "":
			note["tool"] = tool
		if p.get("post", false) and verdict in ["good", "weak", "strong", "crossed", "bitter", "fresh"]:
			note["coins"] = int(req.pay) + (2 if p.get("fine", false) else 0)
		if verdict == "good" and req.has("gift"):
			note["gift"] = req.gift
		if verdict == "good" and req.has("stores"):
			note["stores"] = req.stores
		mail.append(note)
	pending.clear()
	if current != "":
		# a knock after dark that went unanswered does not come again
		var creq: Dictionary = Requests.get_req(current)
		if creq.get("dusk", false):
			done[current] = "missed"
			done_day[current] = g.day
			reputation += Requests.REP.missed
			tally["missed"] = int(tally.get("missed", 0)) + 1
			mail.append({"lines": Requests.note(creq, "missed"), "verdict": "missed"})
		if creq.has("specimen"):
			# they took what they'd brought home again, unanswered
			for h in _specimen_left():
				g.herbs.erase(h)
				h.queue_free()
			specimen = {}
		current = ""
		visitor.visible = false
		slip.visible = false
	dusk_tried = false
	_roll_dusk()
	post_box.has_bottle = false
	if not open_order.is_empty() and g.day - int(open_order.day) >= ORDER_DAYS - 1:
		var oreq: Dictionary = Requests.get_req(open_order.id)
		done[open_order.id] = "missed"
		done_day[open_order.id] = g.day
		reputation += Requests.REP.missed
		tally["missed"] = int(tally.get("missed", 0)) + 1
		mail.append({"lines": Requests.note(oreq, "missed"), "verdict": "missed"})
		open_order = {}
		_rebuild_mail()
	visits_today = 0
	_knock_t = randf_range(20.0, 50.0)
	_rebuild_mail()

func _rebuild_mail() -> void:
	for n in mail_nodes:
		n.queue_free()
	mail_nodes.clear()
	for i in mail.size():
		var n := MailNote.new()
		n.z_index = 1
		n.rotation = randf_range(-0.25, 0.25)
		add_child(n)
		mail_nodes.append(n)
	layout(ox, s)

## Tapping a note on the mat reads it (and takes any seeds folded inside).
func read_mail(gp: Vector2) -> bool:
	for i in range(mail_nodes.size() - 1, -1, -1):
		var n: Node2D = mail_nodes[i]
		var nl := n.to_local(gp)
		# the paper itself, not a circle round it: neighbours on the mat must not overlap
		if absf(nl.x) < 36.0 and absf(nl.y) < 40.0:
			var note: Dictionary = mail[i]
			g.paper.open_note(note.get("lines", note.get("text", [])))
			if note.has("order") and open_order.is_empty():
				open_order = {"id": note.order, "day": g.day}
				post_box.queue_redraw()
			if note.has("coins"):
				coins += int(note.coins)
				bowl.drop_coins(int(note.coins))
				g._play("coins", -6.0)
			if note.has("gift"):
				g.gift_seeds(note.gift)
			if note.has("stores"):
				g.hearth.gift_stores(note.stores)
			if note.has("tool"):
				g.hearth.give_tool(note.tool)
			mail.remove_at(i)
			_rebuild_mail()
			return true
	return false

## An instrument already on its way in a note not yet read?
func _tool_coming(tool: String) -> bool:
	for m in mail:
		if m.get("tool", "") == tool:
			return true
	return false

static func is_fair(day: int) -> bool:
	return day >= FAIR_EVERY and day % FAIR_EVERY == 0

## A new day: on a fair day the pedlar's basket is by the door, three
## printed packets from away in it; otherwise it is gone.
func morning(day: int) -> void:
	_maybe_order(day)
	post_box.queue_redraw()
	var year := Seasons.DAYS * 4
	if day > year and (day - 1) % year == 0 and int(tally.get("_year", 0)) != (day - 1) / year:
		_year_letter((day - 1) / year)
	if is_fair(day):
		if basket_day != day:
			basket_day = day
			basket_items = _wares(day)
			basket_seen = false
			if not fair_note_sent:
				fair_note_sent = true
				mail.append({"lines": ["Fair day. I've left my basket", "by your door while I cry my", "wares in the village. Seeds", "from away. Put the coin in your", "own bowl and I'll fetch it after.", "Honest as the day. - M., pedlar"], "verdict": "note"})
				_rebuild_mail()
	else:
		basket_items = []
		basket_seen = true
	basket.refresh()

## At the turning of the year the village writes: how many came, and how
## it went with them.
func _year_letter(year_no: int) -> void:
	var n := 0
	for k in tally:
		if not String(k).begins_with("_"):
			n += int(tally[k])
	var good := int(tally.get("good", 0))
	var harm := int(tally.get("harm", 0))
	var lines := ["The year's turned, and we thought", "you should hear it from us.", ""]
	if n == 0:
		lines.append_array(["Nobody came to your door this", "year. We are shy of a new face.", "Come the spring, we'll knock."])
	else:
		lines.append(("One came" if n == 1 else "%d came" % n) + " to your door this year,")
		lines.append("and " + ("none" if good == 0 else ("one" if good == 1 else "%d" % good)) + " went home the better.")
		if harm > 0:
			lines.append_array([("One was" if harm == 1 else "%d were" % harm) + " worse after. We know", "you know it."])
		else:
			lines.append("None of us came to harm.")
		lines.append_array(["", "Maud says the house feels lived", "in again."])
	lines.append("                - From all of us")
	mail.append({"lines": lines, "verdict": "note"})
	_rebuild_mail()
	tally = {"_year": year_no}

func _maybe_order(day: int) -> void:
	if not open_order.is_empty() or day < 5 or day == _order_rolled:
		return
	_order_rolled = day
	for m in mail:
		if m.has("order"):
			return
	for p in pending:
		if p.get("post", false):
			return
	if randf() > 0.3:
		return
	var id := Requests.next(done, done_day, day, _pending_ids(), reputation, Seasons.of_day(day), false, true)
	if id == "":
		return
	var req: Dictionary = Requests.get_req(id)
	var lines: Array = req.text.duplicate()
	lines.append_array(["", "Leave it in the carrier's box", "by your door; he calls each", "morning, and brings word back."])
	mail.append({"lines": lines, "verdict": "order", "order": id})
	_rebuild_mail()

## A bottle let go over the carrier's box: it goes off with him at dawn.
func over_post(gp: Vector2) -> bool:
	return post_box.catches(gp)

func post_offer(b: Bottle) -> bool:
	if open_order.is_empty() or b.level < 0.3 or b.content.is_empty():
		post_box.bounce()
		g._play("knock", -14.0, 0.8)
		return false
	var id: String = open_order.id
	var req: Dictionary = Requests.get_req(id)
	if req.is_empty():
		open_order = {}
		return false
	var verdict := Requests.judge(req, b.content)
	var fine := verdict == "good" and Requests.fine(req, b.content)
	var murky := verdict in ["good", "weak"] and Requests.murky(b.content)
	var herbs: Array = b.content.get("herbs", [])
	pending.append({"req": id, "verdict": verdict, "label": b.label.duplicate(true), "fine": fine, "murky": murky, "herb": herbs[0] if not herbs.is_empty() else "", "post": true})
	open_order = {}
	post_box.has_bottle = true
	post_box.queue_redraw()
	g._play("clink", -6.0, 0.9)
	g._play("thunk", -14.0, 1.2)
	g._buzz(25)
	b.level = 0.0
	b.content = {}
	b.cork = false
	b.label = []
	b.visible = false
	var tw := b.create_tween()
	tw.tween_interval(0.8)
	tw.tween_callback(func():
		b.position = g.hearth.table_pos(g.hearth.bottles.find(b))
		b.resting = true
		b.visible = true)
	return true

## The letter tucked in the box: read it again.
func read_order(gp: Vector2) -> bool:
	if open_order.is_empty() or not post_box.letter_hit(gp):
		return false
	var req: Dictionary = Requests.get_req(open_order.id)
	g.paper.open_note(req.get("text", []))
	g._play("page", -10.0)
	return true

func _wares(day: int) -> Array:
	var rng := RandomNumberGenerator.new()
	rng.seed = day * 7919 + 13
	var pool: Array = PEDLAR_WARES[Seasons.of_day(day)].duplicate(true)
	var out := []
	# the saffron is what he comes for, when he has it
	if pool[0][0] == "crocus":
		out.append({"id": "crocus", "price": pool[0][1], "sold": false})
		pool.remove_at(0)
	for i in range(pool.size() - 1, 0, -1):
		var j := rng.randi_range(0, i)
		var tmp = pool[i]
		pool[i] = pool[j]
		pool[j] = tmp
	for w in pool:
		if out.size() >= 3:
			break
		out.append({"id": w[0], "price": w[1], "sold": false})
	return out

## A packet taken from the pedlar's basket.
func _buy_from_basket(i: int) -> void:
	var it: Dictionary = basket_items[i]
	if it.sold:
		return
	if coins >= it.price:
		coins -= it.price
		bowl.count = coins
		it.sold = true
		g.buy_packet(it.id)
		basket.refresh()
		g._play("coins", -10.0, 1.2)
		g._play("seeds", -6.0)
		g._buzz(20)
		g.senses.say(["%s, three seeds. They'll be" % Genome.SPECIES[it.id].label, "on the bench with the others."])
	else:
		basket.bounce(i)
		g._play("knock", -14.0, 1.4)

## Is there something for sale under this point?
func buy_hit(gp: Vector2) -> bool:
	return basket.hit(gp) >= 0 or tin.hit(gp) or shelf.hit(gp) != "" or crate.hit(gp)

## Things for sale on the counter. Returns true if the tap was on one.
func buy(gp: Vector2) -> bool:
	var bi := basket.hit(gp)
	if bi >= 0:
		_buy_from_basket(bi)
		return true
	if tin.hit(gp):
		if coins >= SEED_PRICE:
			coins -= SEED_PRICE
			bowl.count = coins
			# the seed man's packets, never the papers you filled yourself
			var low = null
			for sp in g.packets:
				if not sp.wild and not sp.dodgy and (low == null or sp.seeds < low.seeds):
					low = sp
			if low == null:
				low = g._add_packet("lace", 0)
				g._layout_packets()
			low.seeds += 3
			low.press()
			tin.bounce()
			g._play("seeds", -4.0)
			g._play("coins", -12.0, 1.3)
		else:
			tin.bounce()
			g._play("knock", -14.0, 1.4)
		return true
	var item := shelf.hit(gp)
	if item == "alembic":
		if coins >= STILL_PRICE and not g.hearth.alembic.owned:
			coins -= STILL_PRICE
			bowl.count = coins
			g.hearth.alembic.owned = true
			g._play("coins", -8.0, 1.0)
			g._play("clink", -6.0, 0.7)
			g._buzz(40)
		else:
			shelf.bounce(item)
			g._play("knock", -14.0, 1.4)
		return true
	if item != "":
		var st: Store = g.hearth.honey if item == "honey" else g.hearth.spirit
		var price := HONEY_PRICE if item == "honey" else SPIRIT_PRICE
		if coins >= price and st.level <= Store.MAX - 1.0:
			coins -= price
			bowl.count = coins
			g.hearth.gift_stores({item: 1})
			shelf.bounce(item)
			g._play("coins", -12.0, 1.3)
		else:
			shelf.bounce(item)
			g._play("knock", -14.0, 1.4)
		return true
	if crate.hit(gp):
		if coins >= BOTTLE_PRICE and g.hearth.bottles.size() < 9:
			coins -= BOTTLE_PRICE
			bowl.count = coins
			g.hearth.add_bottle()
			crate.bounce()
			g._play("clink", -4.0, 1.1)
			g._play("coins", -12.0, 1.3)
		else:
			crate.bounce()
			g._play("knock", -14.0, 1.4)
		return true
	return false

func herbal_hit(gp: Vector2) -> bool:
	return herbal.hit(gp)

func to_save() -> Dictionary:
	return {"coins": coins, "rep": reputation, "current": current, "pending": pending, "mail": mail, "visits": visits_today,
		"done": done, "done_day": done_day, "basket_day": basket_day, "basket": basket_items, "basket_seen": basket_seen,
		"fair_note": fair_note_sent, "tally": tally, "dusk_tried": dusk_tried, "dusk_t": _dusk_t,
		"specimen_sp": specimen.get("species", ""),
		"order": open_order, "post_bottle": post_box.has_bottle, "order_rolled": _order_rolled}

func restore(d: Dictionary) -> void:
	coins = d.get("coins", 0)
	reputation = d.get("rep", 0)
	pending = d.get("pending", [])
	for p in pending:
		p.req = Requests.id_of(p.req)
	done = d.get("done", {})
	done_day = d.get("done_day", {})
	basket_day = d.get("basket_day", -1)
	basket_items = d.get("basket", [])
	basket_seen = d.get("basket_seen", true)
	fair_note_sent = d.get("fair_note", false)
	tally = d.get("tally", {})
	dusk_tried = d.get("dusk_tried", false)
	open_order = d.get("order", {})
	_order_rolled = d.get("order_rolled", -1)
	if not open_order.is_empty() and Requests.get_req(String(open_order.get("id", ""))).is_empty():
		open_order = {}
	post_box.has_bottle = d.get("post_bottle", false)
	post_box.queue_redraw()
	_dusk_t = d.get("dusk_t", _dusk_t)
	mail = d.get("mail", [])
	visits_today = d.get("visits", 0)
	bowl.count = coins
	current = Requests.id_of(d.get("current", ""))
	if current != "" and Requests.get_req(current).is_empty():
		current = ""
	specimen = {}
	if current != "":
		var req: Dictionary = Requests.get_req(current)
		if req.has("specimen") and String(d.get("specimen_sp", "")) != "":
			# the pieces were saved as herbs: find them again by their tag
			specimen = {"id": current, "species": d.specimen_sp,
				"herbs": g.herbs.filter(func(h): return h.prep.get("specimen", "") == current)}
		visitor.tex = _textures[req.who]
		visitor.height = HEIGHTS.get(req.who, 620.0)
		visitor.visible = true
		visitor.modulate.a = 1.0
		slip.lines = req.text
		slip.visible = true
		slip.modulate.a = 1.0
	_rebuild_mail()

# ================================================================== pieces
class Visitor extends Node2D:
	## An ink silhouette standing in the doorway, breathing a little.
	var tex: Texture2D
	var height := 620.0
	var t := 0.0
	var _shake := 0.0
	func appear() -> void:
		visible = true
		modulate.a = 0.0
		var tw := create_tween()
		tw.tween_property(self, "modulate:a", 1.0, 0.8)
	func leave() -> void:
		var tw := create_tween()
		tw.tween_interval(0.6)
		tw.tween_property(self, "modulate:a", 0.0, 0.9)
		tw.tween_callback(func(): visible = false)
	func shake() -> void:
		_shake = 1.0
	func hit(gp: Vector2) -> bool:
		if tex == null:
			return false
		var lp := to_local(gp)
		var sz := tex.get_size() * _k()
		return Rect2(Vector2(-sz.x * 0.5, -sz.y), sz).grow(30).has_point(lp)
	func _k() -> float:
		return height / tex.get_size().y
	func _process(delta: float) -> void:
		t += delta
		_shake = move_toward(_shake, 0.0, delta * 2.5)
		if visible:
			queue_redraw()
	func _draw() -> void:
		if tex == null:
			return
		var k := _k()
		var sz := tex.get_size() * k
		var breathe := 1.0 + sin(t * 1.6) * 0.006
		var sx := sin(t * 40.0) * 6.0 * _shake
		draw_colored_polygon(Pot.ellipse(Vector2(0, -2), sz.x * 0.38, 12.0, 0.0, TAU, 24), Color(0, 0, 0, 0.18))
		draw_set_transform(Vector2(sx, 0), 0.0, Vector2(1.0, breathe))
		draw_texture_rect(tex, Rect2(Vector2(-sz.x * 0.5, -sz.y), sz), false, Color(0.08, 0.06, 0.05, 0.92))
		draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)

class Slip extends Node2D:
	## The visitor's trouble, in their words, pinned beside the door.
	var font: Font
	var lines: Array = []
	func _draw() -> void:
		var w := 360.0
		if font:
			for l in lines:
				w = maxf(w, font.get_string_size(l, HORIZONTAL_ALIGNMENT_LEFT, -1, 30).x + 44.0)
		var h := 70.0 + lines.size() * 34.0
		var paper := PackedVector2Array([Vector2(0, 4), Vector2(w, 0), Vector2(w - 6, h), Vector2(5, h + 4)])
		var sh := PackedVector2Array()
		for p in paper:
			sh.append(p + Vector2(8, 10))
		draw_colored_polygon(sh, Color(0, 0, 0, 0.18))
		draw_colored_polygon(paper, Color("f0e4c6"))
		draw_circle(Vector2(w * 0.5, 14), 7, Color("7a5a3a"), true, -1.0, true)
		if font:
			for i in lines.size():
				draw_string(font, Vector2(20, 58 + i * 34), lines[i], HORIZONTAL_ALIGNMENT_LEFT, -1, 30, Color("3d2c1e"))

class CoinBowl extends Node2D:
	## A wooden bowl on the counter; you can see the coins pile up.
	var shop
	var count := 0
	var _drawn := -1
	var falling: Array = []
	var t := 0.0
	func drop_coins(n: int) -> void:
		for i in n:
			falling.append({"y": -260.0 - i * 40.0, "v": 0.0, "x": randf_range(-30, 30)})
	func _process(delta: float) -> void:
		t += delta
		for c in falling:
			c.v += 1600.0 * delta
			c.y += c.v * delta
		var landed := falling.filter(func(c): return c.y >= -30.0)
		for c in landed:
			count += 1
			if shop:
				shop.g._play("clink", -16.0, randf_range(1.6, 2.0))
		falling = falling.filter(func(c): return c.y < -30.0)
		if not falling.is_empty() or count != _drawn:
			_drawn = count
			queue_redraw()
	func _draw() -> void:
		var rng := RandomNumberGenerator.new()
		rng.seed = 5
		draw_colored_polygon(Pot.ellipse(Vector2(6, 4), 96, 16, 0.0, TAU, 28), Color(0, 0, 0, 0.22))
		draw_colored_polygon(Pot.ellipse(Vector2(0, -26), 88, 20, 0.0, TAU, 28), Color("3e2716"))
		var shown := mini(count, 60)
		for i in shown:
			var a := rng.randf() * TAU
			var r := sqrt(rng.randf()) * 66.0
			var y := -28.0 - minf(i, 40) * 0.5
			var p := Vector2(cos(a) * r, sin(a) * r * 0.22 + y)
			draw_colored_polygon(Pot.ellipse(p, 11, 4.5, 0.0, TAU, 12), Color("b8862a").lerp(Color("e8c060"), rng.randf()))
			draw_colored_polygon(Pot.ellipse(p + Vector2(-2, -1), 6, 2, 0.0, TAU, 8), Color(1, 0.95, 0.7, 0.6))
		# bowl front
		var front := PackedVector2Array()
		for i in 25:
			var a2 := PI * i / 24.0
			front.append(Vector2(cos(a2) * 88.0, -26.0 + sin(a2) * 34.0))
		draw_colored_polygon(front, Color("7a5232"))
		var lip := PackedVector2Array()
		for i in 25:
			var a3 := PI * i / 24.0
			lip.append(Vector2(cos(a3) * 88.0, -26.0 + sin(a3) * 20.0))
		draw_polyline(lip, Color("5e3c22"), 2.0, true)
		draw_polyline(Pot.ellipse(Vector2(0, -26), 88, 20, 0.0, TAU, 28), Color("a87a4e"), 3.0, true)
		for c in falling:
			draw_colored_polygon(Pot.ellipse(Vector2(c.x, c.y), 11, 6, 0.0, TAU, 12), Color("e0b048"))

class Slate extends Node2D:
	## Chalk tallies on the slate behind the counter: how the village thinks of you.
	var shop
	var _drawn := -999
	func _process(_d: float) -> void:
		if shop and shop.reputation != _drawn:
			_drawn = shop.reputation
			queue_redraw()
	func _draw() -> void:
		if shop == null:
			return
		var rep: int = shop.reputation
		var chalk := Color(0.92, 0.92, 0.88, 0.85)
		var n := absi(rep)
		var x := 14.0
		var y := 26.0
		for i in mini(n, 25):
			var grp := i % 5
			if grp == 4:
				draw_line(Vector2(x - 4 * 14.0 - 4, y + 28), Vector2(x + 2, y + 2), chalk, 2.5, true)
			else:
				draw_line(Vector2(x, y), Vector2(x + 2, y + 30), chalk, 2.5, true)
			x += 14.0
			if grp == 4:
				x += 10.0
			if x > 92.0:
				x = 14.0
				y += 40.0
		if rep < 0:
			draw_line(Vector2(8, 10), Vector2(100, 136), Color(0.95, 0.85, 0.8, 0.7), 3.0, true)

class HerbalProp extends Node2D:
	## The previous herbalist's book: green cloth, much handled.
	func hit(gp: Vector2) -> bool:
		return Rect2(-120, -70, 240, 110).has_point(to_local(gp))
	func _draw() -> void:
		var top := PackedVector2Array([Vector2(-100, -44), Vector2(92, -50), Vector2(110, 10), Vector2(-108, 18)])
		var sh := PackedVector2Array()
		for p in top:
			sh.append(p + Vector2(10, 14))
		draw_colored_polygon(sh, Color(0, 0, 0, 0.25))
		draw_colored_polygon(PackedVector2Array([Vector2(-108, 18), Vector2(110, 10), Vector2(110, 30), Vector2(-108, 38)]), Color("e2d6b6"))
		draw_colored_polygon(top, Color("3f5a3a"))
		draw_polyline(PackedVector2Array([top[0], top[1], top[2], top[3], top[0]]), Color("26391f"), 2.5, true)
		draw_colored_polygon(PackedVector2Array([Vector2(-100, -44), Vector2(-76, -45), Vector2(-84, 17), Vector2(-108, 18)]), Color("2f4a2c"))
		# a gilt leaf on the cover
		var c := Vector2(14, -16)
		var leaf := PackedVector2Array()
		for i in 13:
			var u := i / 12.0
			leaf.append(c + Vector2(lerpf(-34, 34, u), -sin(u * PI) * 12.0))
		for i in range(12, -1, -1):
			var u := i / 12.0
			leaf.append(c + Vector2(lerpf(-34, 34, u), sin(u * PI) * 12.0))
		draw_polyline(leaf, Color("c8a050"), 2.0, true)
		draw_line(c + Vector2(-34, 0), c + Vector2(34, 0), Color("c8a050"), 1.5, true)

class MailNote extends Node2D:
	## A folded note pushed under the door in the night.
	func _draw() -> void:
		var p := PackedVector2Array([Vector2(-50, -30), Vector2(50, -34), Vector2(54, 28), Vector2(-46, 32)])
		var sh := PackedVector2Array()
		for q in p:
			sh.append(q + Vector2(5, 7))
		draw_colored_polygon(sh, Color(0, 0, 0, 0.25))
		draw_colored_polygon(p, Color("efe2c2"))
		draw_line(Vector2(-48, 0), Vector2(52, -3), Color(0.55, 0.45, 0.3, 0.6), 1.5, true)
		draw_circle(Vector2(0, -1), 7.0, Color("8c2f22"), true, -1.0, true)

class SeedTin extends Node2D:
	## A tin of seed packets, with a price tag in chalky pencil.
	var font: Font
	var _b := 0.0
	func hit(gp: Vector2) -> bool:
		return Rect2(-60, -130, 120, 140).has_point(to_local(gp))
	func bounce() -> void:
		_b = 1.0
	func _process(delta: float) -> void:
		if _b > 0.0:
			_b = move_toward(_b, 0.0, delta * 3.0)
			queue_redraw()
	func _draw() -> void:
		var sq := 1.0 + sin(_b * PI * 3.0) * 0.06 * _b
		draw_set_transform(Vector2.ZERO, 0.0, Vector2(1.0 / sq, sq))
		draw_colored_polygon(Pot.ellipse(Vector2(8, 2), 52, 10), Color(0, 0, 0, 0.22))
		draw_rect(Rect2(-44, -96, 88, 96), Color("4f6a5a"))
		draw_rect(Rect2(-44, -96, 22, 96), Color("5f7c6a"))
		draw_rect(Rect2(-44, -70, 88, 40), Color("e6d8b4"))
		draw_colored_polygon(Pot.ellipse(Vector2(0, -96), 44, 10), Color("6f8a78"))
		# packets peeping out
		for i in 4:
			var x := -30.0 + i * 18.0
			draw_rect(Rect2(x, -122 + (i % 2) * 6, 16, 30), Color("efe2c0").darkened(i * 0.04))
		if font:
			draw_string(font, Vector2(-38, -42), "Seeds", HORIZONTAL_ALIGNMENT_LEFT, -1, 24, Color("3d2c1e"))
			draw_string(font, Vector2(14, 22), "%d" % Shop.SEED_PRICE, HORIZONTAL_ALIGNMENT_LEFT, -1, 26, Color("3d2c1e"))
		draw_circle(Vector2(36, 14), 8.0, Color("c8962e"), true, -1.0, true)
		draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)

class BottleCrate extends Node2D:
	## A wooden crate of empty bottles from the glassblower.
	var font: Font
	var _b := 0.0
	func hit(gp: Vector2) -> bool:
		return Rect2(-90, -140, 180, 150).has_point(to_local(gp))
	func bounce() -> void:
		_b = 1.0
	func _process(delta: float) -> void:
		if _b > 0.0:
			_b = move_toward(_b, 0.0, delta * 3.0)
			queue_redraw()
	func _draw() -> void:
		var sq := 1.0 + sin(_b * PI * 3.0) * 0.05 * _b
		draw_set_transform(Vector2.ZERO, 0.0, Vector2(1.0 / sq, sq))
		draw_colored_polygon(Pot.ellipse(Vector2(10, 2), 92, 12), Color(0, 0, 0, 0.22))
		for i in 4:
			var x := -60.0 + i * 40.0
			draw_rect(Rect2(x - 12, -118, 24, 70), Color(0.75, 0.86, 0.84, 0.6))
			draw_rect(Rect2(x - 5, -134, 10, 18), Color(0.75, 0.86, 0.84, 0.6))
			draw_line(Vector2(x - 8, -112), Vector2(x - 8, -60), Color(1, 1, 1, 0.6), 2.0, true)
		draw_rect(Rect2(-84, -64, 168, 64), Color("8a6440"))
		draw_rect(Rect2(-84, -64, 168, 10), Color("a07a50"))
		draw_line(Vector2(-84, -32), Vector2(84, -32), Color("6a4a2e"), 3.0, true)
		if font:
			draw_string(font, Vector2(-70, -12), "Bottles", HORIZONTAL_ALIGNMENT_LEFT, -1, 24, Color("f0e4c6"))
			draw_string(font, Vector2(40, -12), "%d" % Shop.BOTTLE_PRICE, HORIZONTAL_ALIGNMENT_LEFT, -1, 26, Color("f0e4c6"))
		draw_circle(Vector2(70, -20), 8.0, Color("c8962e"), true, -1.0, true)
		draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)

class StoreShelf extends Node2D:
	## A little shelf on the wall by the door: a pot of honey and a flagon of
	## spirit, with what they cost in pencil. Buy one and it goes to the mantel.
	var font: Font
	var honey_tex: Texture2D = load("res://assets/art/honey.png")
	var spirit_tex: Texture2D = load("res://assets/art/spirit.png")
	var still_tex: Texture2D = load("res://assets/art/alembic.png")
	var shop
	var _b := {"honey": 0.0, "spirit": 0.0, "alembic": 0.0}
	const HONEY_X := -130.0
	const SPIRIT_X := -15.0
	const STILL_X := 125.0
	func hit(gp: Vector2) -> String:
		var lp := to_local(gp)
		if Rect2(HONEY_X - 55, -140, 110, 170).has_point(lp):
			return "honey"
		if Rect2(SPIRIT_X - 50, -160, 100, 190).has_point(lp):
			return "spirit"
		if not _still_owned() and Rect2(STILL_X - 80, -150, 160, 180).has_point(lp):
			return "alembic"
		return ""
	func _still_owned() -> bool:
		return shop != null and shop.g.hearth.alembic.owned
	func bounce(item: String) -> void:
		_b[item] = 1.0
	var _drawn_owned := false
	func _process(delta: float) -> void:
		var any := false
		for k in _b:
			if _b[k] > 0.0:
				_b[k] = move_toward(_b[k], 0.0, delta * 3.0)
				any = true
		if any or _still_owned() != _drawn_owned:
			_drawn_owned = _still_owned()
			queue_redraw()
	func _draw() -> void:
		# plank and brackets
		draw_colored_polygon(PackedVector2Array([Vector2(-210, 6), Vector2(210, 6), Vector2(206, 20), Vector2(-206, 20)]), Color(0, 0, 0, 0.18))
		draw_rect(Rect2(-210, -8, 420, 16), Color("8a6440"))
		draw_rect(Rect2(-210, -8, 420, 4), Color("a8805a"))
		for bx in [-160.0, 160.0]:
			draw_colored_polygon(PackedVector2Array([Vector2(bx - 6, 8), Vector2(bx + 6, 8), Vector2(bx + 6, 50), Vector2(bx - 6, 20)]), Color("6a4a2e"))
		var items := [["honey", honey_tex, 0.2, HONEY_X, Shop.HONEY_PRICE], ["spirit", spirit_tex, 0.18, SPIRIT_X, Shop.SPIRIT_PRICE]]
		if not _still_owned():
			items.append(["alembic", still_tex, 0.3, STILL_X, Shop.STILL_PRICE])
		for it in items:
			var tex: Texture2D = it[1]
			var b: float = _b[it[0]]
			var sc: float = it[2] * (1.0 + sin(b * PI * 3.0) * 0.06 * b)
			var sz := tex.get_size() * sc
			draw_texture_rect(tex, Rect2(Vector2(it[3] - sz.x * 0.5, -8 - sz.y), sz), false)
			# a paper price tag on a string
			var tp := Vector2(it[3] + sz.x * 0.35, -8 - sz.y * 0.35)
			var price := "%d" % it[4]
			var pw: float = font.get_string_size(price, HORIZONTAL_ALIGNMENT_LEFT, -1, 22).x if font else 12.0
			draw_line(tp + Vector2(-8, -16), tp, Color("6a5a40"), 1.2, true)
			draw_colored_polygon(PackedVector2Array([tp + Vector2(-4, 0), tp + Vector2(pw + 20, 0), tp + Vector2(pw + 20, 24), tp + Vector2(-4, 24)]), Color("efe3c4"))
			if font:
				draw_string(font, tp + Vector2(2, 20), price, HORIZONTAL_ALIGNMENT_LEFT, -1, 22, Color("3d2c1e"))
			draw_circle(tp + Vector2(pw + 10, 12), 5.0, Color("c8962e"), true, -1.0, true)

class PedlarBasket extends Node2D:
	## The pedlar's wicker basket by the door on fair days, three printed
	## packets standing in it with prices pencilled on bits of card.
	var shop
	var packets: Array = []          # SeedPacket per item (null once sold)
	var front: Node2D
	var _b := [0.0, 0.0, 0.0]
	const W := 330.0
	const H := 120.0
	func _ready() -> void:
		front = Front.new()
		front.k = self
		front.z_index = 1
		add_child(front)
	func slot(i: int) -> Vector2:
		return Vector2(-100.0 + i * 100.0, -H * 0.55)
	func refresh() -> void:
		for p in packets:
			if p != null:
				p.queue_free()
		packets.clear()
		visible = not shop.basket_items.is_empty()
		for i in shop.basket_items.size():
			var it: Dictionary = shop.basket_items[i]
			if it.get("sold", false) or not Genome.SPECIES.has(it.id):
				packets.append(null)
				continue
			var sp := SeedPacket.new()
			sp.species_id = it.id
			sp.seeds = 3
			sp.dodgy = true
			sp.show_label = false
			sp.font = shop.g.font_hand
			sp.position = slot(i)
			sp.lean = [-0.12, 0.02, 0.1][i % 3]
			sp.base_scale = 0.8
			add_child(sp)
			move_child(sp, front.get_index())
			packets.append(sp)
		front.queue_redraw()
		queue_redraw()
	func hit(gp: Vector2) -> int:
		if not visible:
			return -1
		# the later packets are drawn over the earlier ones: test them first
		for i in range(packets.size() - 1, -1, -1):
			var p = packets[i]
			if p != null and p.hit(gp):
				return i
		return -1
	func bounce(i: int) -> void:
		if i < packets.size() and packets[i] != null:
			packets[i].press()
	func _ell(c: Vector2, r: Vector2, n := 28) -> PackedVector2Array:
		var pts := PackedVector2Array()
		for i in n:
			var a := TAU * i / n
			pts.append(c + Vector2(cos(a) * r.x, sin(a) * r.y))
		return pts
	func _draw() -> void:
		# the shadow and the dark inside of the basket, behind the packets
		draw_colored_polygon(_ell(Vector2(10, 4), Vector2(W * 0.55, 16)), Color(0, 0, 0, 0.22))
		draw_colored_polygon(_ell(Vector2(0, -H), Vector2(W * 0.5, 26)), Color("3c2a18"))
		# the handle, arching over
		var hd := PackedVector2Array()
		for i in 17:
			var a := PI + PI * i / 16.0
			hd.append(Vector2(cos(a) * W * 0.44, -H + sin(a) * 150.0))
		draw_polyline(hd, Color("6e4e2c"), 9.0, true)
		draw_polyline(hd, Color("a07a4a"), 4.0, true)
	class Front extends Node2D:
		## The basket's near side, in front of the packets, and the price cards.
		var k
		func _draw() -> void:
			var w: float = PedlarBasket.W
			var h: float = PedlarBasket.H
			var body := PackedVector2Array([Vector2(-w * 0.5, -h), Vector2(w * 0.5, -h), Vector2(w * 0.42, 0), Vector2(-w * 0.42, 0)])
			draw_colored_polygon(body, Color("9a7444"))
			# weave: rows of short strokes, alternating
			for r in 6:
				var y := -h + 10.0 + r * (h - 14.0) / 5.0
				var half := lerpf(w * 0.5, w * 0.42, (y + h) / h)
				var x := -half + (8.0 if r % 2 == 0 else 22.0)
				while x < half - 8.0:
					draw_line(Vector2(x, y - 6), Vector2(x + 16, y + 6), Color("6e5030"), 3.0, true)
					x += 28.0
			draw_polyline(PackedVector2Array([Vector2(-w * 0.5, -h), Vector2(w * 0.5, -h)]), Color("c49a62"), 7.0, true)
			if k.shop == null or k.shop.g.font_hand == null:
				return
			var font: Font = k.shop.g.font_hand
			var ink := Color("3d2c1e")
			for i in k.shop.basket_items.size():
				var it: Dictionary = k.shop.basket_items[i]
				if it.get("sold", false) or not Genome.SPECIES.has(it.id):
					continue
				# a card tucked in the weave: what it is, and what it costs
				var c: Vector2 = Vector2(k.slot(i).x, -h + 46.0)
				var tilt := [-0.05, 0.03, -0.02][i % 3] as float
				draw_set_transform(c, tilt, Vector2.ONE)
				draw_colored_polygon(PackedVector2Array([Vector2(-46, -22), Vector2(46, -24), Vector2(47, 24), Vector2(-45, 24)]), Color("efe3c4"))
				var name: String = Genome.SPECIES[it.id].label
				var fs := 20
				var tw := font.get_string_size(name, HORIZONTAL_ALIGNMENT_LEFT, -1, fs).x
				if tw > 84.0:
					fs = int(floor(fs * 84.0 / tw))
					tw = font.get_string_size(name, HORIZONTAL_ALIGNMENT_LEFT, -1, fs).x
				draw_string(font, Vector2(-tw * 0.5, -2), name, HORIZONTAL_ALIGNMENT_LEFT, -1, fs, ink)
				var price := "%d" % it.price
				var pw := font.get_string_size(price, HORIZONTAL_ALIGNMENT_LEFT, -1, 22).x
				draw_string(font, Vector2(-pw * 0.5 - 6, 20), price, HORIZONTAL_ALIGNMENT_LEFT, -1, 22, ink)
				draw_circle(Vector2(pw * 0.5 + 4, 13), 5.0, Color("c8962e"), true, -1.0, true)
				draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)

class PostBox extends Node2D:
	## The carrier's box by the door: a little crate with a post-horn burnt
	## into it. A letter asking for something sits tucked under the rope
	## until you send what they asked for.
	var shop
	var has_bottle := false
	var _b := 0.0
	const W := 260.0
	const H := 172.0
	const TEX := preload("res://assets/art/postbox.png")
	func catches(gp: Vector2) -> bool:
		var lp := to_local(gp)
		return absf(lp.x) < W * 0.5 and lp.y > -H - 200.0 and lp.y < -H * 0.45
	func letter_hit(gp: Vector2) -> bool:
		var lp := to_local(gp)
		return Rect2(-70, -H - 10, 140, 90).has_point(lp)
	func bounce() -> void:
		_b = 1.0
	func _process(delta: float) -> void:
		if _b > 0.0:
			_b = move_toward(_b, 0.0, delta * 3.0)
			scale.y = scale.x * (1.0 - sin(_b * PI * 3.0) * 0.04 * _b)
			queue_redraw()
	func _draw() -> void:
		var tex: Texture2D = TEX
		draw_colored_polygon(PackedVector2Array([Vector2(-W * 0.5, 2), Vector2(W * 0.55, 2), Vector2(W * 0.5, 12), Vector2(-W * 0.45, 12)]), Color(0, 0, 0, 0.2))
		if has_bottle:
			# a bottle stood in the straw, its neck and cork showing over the planks
			draw_rect(Rect2(-16, -H - 34, 32, 100), Color(0.72, 0.84, 0.8, 0.92))
			draw_rect(Rect2(-16, -H - 34, 6, 100), Color(1, 1, 1, 0.35))
			draw_rect(Rect2(-11, -H - 52, 22, 20), Color("b08850"))
		draw_texture_rect(tex, Rect2(Vector2(-W * 0.5, -H), Vector2(W, H)), false)
		if shop and not shop.open_order.is_empty():
			# the letter, tucked under the rope
			var lp := PackedVector2Array([Vector2(-44, -H + 10), Vector2(46, -H + 2), Vector2(52, -H + 52), Vector2(-38, -H + 58)])
			draw_colored_polygon(lp, Color("f2e6c9"))
			draw_polyline(PackedVector2Array([lp[0], Vector2(4, -H + 30), lp[1]]), Color(0.55, 0.45, 0.3, 0.6), 1.2, true)
			draw_circle(Vector2(4, -H + 32), 6.0, Color("8c2f22"), true, -1.0, true)
			draw_line(Vector2(-W * 0.4, -H + 40), Vector2(W * 0.4, -H + 36), Color("c8b07a"), 4.0, true)
