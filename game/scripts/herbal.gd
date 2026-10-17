class_name Herbal
extends RefCounted
## The previous herbalist's book: hand-tinted sketches drawn from the same
## genomes as the plants on the bench, and notes in an old hand. Mostly right.

const INK := Color("3b2a1c")

const PAGES := [
	{"lines": ["These are the simples I have", "grown in this house, and what", "I believe of them.", "", "Trust your own eyes before", "my hand. I have been wrong.", "", "             - E. W."]},
	{"species": "lace", "title": "Lady's Lace", "latin": "Simplex daucoides",
		"lines": ["White lace heads, and in the", "middle of each a single dark", "floret, like a drop of blood.", "Leaves finely cut. Stem hairy,", "never spotted.", "", "Leaf, cool and dry: binds a", "wound. The flower clears the", "head. Boil the flowers hard", "for the clearest draught."]},
	{"species": "lace2", "title": "her cousin, Widow's Lace", "latin": "",
		"lines": ["No dark heart in the flower.", "The stem is spotted purple.", "", "It brings sleep, and it does", "not care whether you wake.", "Never give it to a child."]},
	{"species": "sage", "title": "Moon Sage", "latin": "Simplex lunaria",
		"lines": ["Silver leaves, soft as a mouse.", "Violet spikes in high summer.", "", "Soothes, gently warmed.", "Colder, and pushed further,", "it gives sleep. The flowers", "more than the leaves."]},
	{"species": "sage2", "title": "Grave Sage", "latin": "",
		"lines": ["Narrower leaves, bluer.", "Grows where Moon Sage would.", "", "Hot and dry where its cousin", "is cool. Makes the timid bold.", "Some say it brings dreams", "of the dead. I never had them."]},
	{"species": "bell", "title": "Fever Bell", "latin": "Simplex febrifuga",
		"lines": ["Bells of orange in threes,", "five-lobed. Leaves toothed.", "", "The flower warms the blood.", "The leaf, hot and dry, sweats", "a fever out. The root wakes", "the tired, boiled long."]},
	{"species": "bell2", "title": "False Bell", "latin": "",
		"lines": ["Six lobes to the bell, and the", "teeth on the leaf finer.", "", "Burns the throat. Courage of", "a kind, the kind that ends", "in a fight. Count the lobes."]},
	{"species": "lion", "title": "Lion's Tongue", "latin": "Simplex leonina",
		"lines": ["Red tubes with orange lips,", "six to a head. Narrow leaves,", "wavy at the edge. Brown stem.", "", "Hot and dry. The flower makes", "the timid bold, and there's no", "harm in it that I know of."]},
	{"species": "lion2", "title": "Wolf's Tongue", "latin": "",
		"lines": ["Five tubes, darker, and the", "leaf broader and plain.", "", "The seed men mix them up.", "It does the opposite of what", "you want: a soldier who takes", "it sleeps at his post."]},
	{"lines": ["On the pot:", "", "Hot and cold, wet and dry.", "Every simple leans one way.", "A virtue sleeps until the whole", "brew leans its way too.", "", "The fire makes it hotter.", "Water makes it wetter, and weaker.", "Boiling down makes it drier.", "Sunwise turns it round."]},
	{"lines": ["What you will see:", "", "Amber and red when hot,", "blue when cold. Green is wet,", "plum is dry. Thick when dry.", "", "A thread of scent rises for", "each virtue that wakes.", "Dark smoke is harm.", "Learn the colours of the threads", "yourself. I won't spoil it."]},
	{"lines": ["Quarrels:", "", "Some simples won't share a pot", "quietly. Bell and sage flowers", "together fizz like new ale and", "set the whole brew turning.", "", "Widow's Lace boiled hard sends", "up a sour smoke. I never", "learned what it leaves behind.", "", "There are others. Taste, with care."]},
	{"lines": ["In the glasshouse:", "", "Greenfly come with warm", "mornings and sit on the soft", "tips. Brush them off with a", "quick hand, or water the plant", "with something cleansing.", "", "Turn a pot toward the sun and", "it grows faster. Too much water", "and the leaves go yellow."]},
	{"lines": ["Crosses:", "", "The little brush by the seed", "packets carries pollen. Dip it", "in one plant's flower and touch", "it to another's. By morning the", "flower has set a pod; pick it", "for seed. Two of a kind breed", "true. Two different, and what", "grows is anyone's guess: write", "down what you made."]},
	{"lines": ["On the bench:", "", "Pound leaves to a paste and", "they give themselves up quickly.", "Chop finely, the same; but", "bruised petals lose their good.", "", "Dried herbs are stronger.", "Hang them by the glass, not", "too long, or they bleach."]},
	{"lines": ["The dial on the chimney:", "", "My father's. It reads the pot", "the way the pot reads the world:", "sun for hot, drop for wet,", "snow for cold, cracked earth for", "dry. Inside the small ring", "nothing wakes.", "", "It was never quite true.", "Learn by how far it lies."]},
	{"lines": ["The crock:", "", "A good brew put down in the", "crock goes on working. Night on", "night it deepens: what soothes", "comes to bring sleep, what warms", "comes to make strong. Harm", "mellows in it.", "", "Leave it too long and it sours.", "Sour is not always spoiled.", "Mould always is."]},
	{"lines": ["The lane:", "", "Lady's Lace grows wild along the", "wall, and so does her widow.", "Out there no packet tells you", "which is which. Crush a leaf.", "", "Seed you gather yourself is only", "what you say it is. Or pull one", "up whole and set it in a pot", "before it wilts. It sulks a day", "or two, and then it takes."]},
	{"species": "ramsons", "title": "Bear's Garlic", "latin": "Simplex ursina",
		"lines": ["Wild, under the hedge in the", "lane. Broad bright leaves and", "starry white heads. A hot, clean", "simple. The bulb is strongest."]},
	{"species": "ramsons2", "title": "her shadow, May Lily", "latin": "",
		"lines": ["Grows in the same shade. Leaves", "a shade darker, flowers little", "bells. It sets the heart racing,", "and then it stops it."]},
	{"lines": ["Honey and spirit:", "", "Honey soothes of itself, and", "children will take anything with", "honey in it. Enough of it and", "a syrup keeps.", "", "Spirit draws a root out cold,", "and a tincture keeps a year. Not", "for the very young or the very", "old. Keep it from the boil."]},
	{"lines": ["The year:", "", "Bear's Garlic and her shadow", "come up under the hedge in spring", "and are gone by midsummer. The", "Bells flower late. In autumn the", "sages seed themselves in the lane.", "", "In winter nothing grows out there", "but Grave Sage. Think on that.", "The glass keeps the cold off."]},
	{"lines": ["On picking:", "", "Never take more than a third of a", "plant at once. Pick the sages once", "the dew is off; the Bells in the", "heat of the day. Take a plant's", "flowers and its leaves are the", "better for it next day.", "", "They say pick Lady's Lace at the", "full moon, and sage at the new.", "I never found it mattered."]},
	{"lines": ["The scrap pail:", "", "Spoilt herbs and failed brews go", "in the pail by the table. Two", "nights, and it's good black compost.", "Tip it on a pot and the plant", "grows on, and is better for it.", "", "But what goes in comes out. Put", "a poison in the pail and what you", "grow in it will carry a trace."]},
	{"lines": ["The still:", "", "Pour a brew in at the cap and", "light the lamp. What comes over", "is clear and clean: the far", "virtues stronger, the near ones", "left behind, and the harm with", "them. Sleep comes over; soothing", "does not.", "", "Mind the pipe. It gets hot."]},
	{"lines": ["Some I found later, and some", "were brought to me at the door.", "", "A midwife's plant and a", "grandmother's, and their", "shadows, which are never far."]},
	{"species": "knit", "title": "Knitbone", "latin": "Simplex symphytum",
		"lines": ["Big rough leaves, hairy stem,", "purple bells hanging. Binds a", "wound and knits a bone. The root", "strongest, but go easy with it."]},
	{"species": "knit2", "title": "and Foxbane", "latin": "",
		"lines": ["Before it flowers you will not", "tell its leaves from Knitbone's", "unless you look close. Smoother.", "It stops hearts. Smell them."]},
	{"species": "cham", "title": "Mother's Daisy", "latin": "Simplex chamaemelum",
		"lines": ["Little white daisies on feathery", "leaves. Smells of apples. The", "flowers soothe, gently enough", "for a baby."]},
	{"species": "cham2", "title": "Stinking Mayweed", "latin": "",
		"lines": ["The same daisies, near enough,", "and it stinks. A little cleansing", "in it and a little harm. Nobody", "picks it twice."]},
	{"species": "mint", "title": "Brookmint", "latin": "Simplex aquatica",
		"lines": ["Square stem, purplish, toothed", "leaves, lilac spikes. Crush it", "and your head clears. Cold and", "dry: clarity, and a little binding.", "", "Push a fresh sprig into a pot", "and it roots, like the sages."]},
	{"species": "mint2", "title": "and Dumbmint", "latin": "",
		"lines": ["Just the same to look at. It", "smells of nothing, and it", "makes you drowsy, and a little", "sick. That is how you tell."]},
	{"lines": ["The river:", "", "Past the end of the lane, the", "water meadows. Mint grows thick", "along the bank, and its dumb", "twin with it.", "", "Score the old willow with the", "shears and peel a strip of bark;", "one a day, no more. Cool, it binds.", "Warmed, it brings a fever down."]},
	{"lines": ["Fair days:", "", "Every seventh day the pedlar", "comes through, and leaves his", "basket by the door while he", "cries his wares in the village.", "Seeds from away, in blue packets.", "", "Pay into the bowl. And mind:", "the seed men mix them up, and", "he mixes them more than most."]},
	{"species": "crocus", "title": "Saffron Crocus", "latin": "Simplex crocata",
		"lines": ["Lilac cups on white stems, and", "grassy leaves. Three long red", "threads hang from each cup:", "that is the saffron.", "", "Hot and wet. It gladdens the", "heart and warms the blood. Dear", "to buy; the pedlar has it."]},
	{"species": "crocus2", "title": "and the Naked Lady", "latin": "",
		"lines": ["The same cups, a little pinker,", "and no red threads in them: only", "yellow stamens. Broader leaves.", "", "It eases the gout in a careful", "hand. In a careless one it kills,", "slowly, over days. Look in the", "cup before you pay."]},
	{"species": "cap", "title": "Meadow Cap", "latin": "Simplex campestris",
		"lines": ["Up overnight in wet grass, in the", "fields and by the river, after", "autumn rain, and gone in a day.", "Pink gills going brown, a skirt", "on the stalk.", "", "A broth of them builds up the", "weak. Hot and wet."]},
	{"species": "cap2", "title": "and the White Angel", "latin": "",
		"lines": ["White all over, and the gills stay", "white. Dig one up: there is a cup", "at its foot, like the shell of the", "egg it hatched from. It smells", "pleasant enough.", "", "One cap kills a grown man, and", "there is little to be done after."]},
	{"lines": ["Hard frosts:", "", "In winter, on a clear night or a", "snowy one, the cold gets in through", "the glass. Sage and the wild things", "shrug it off. The Bells and the", "Lion's Tongues blacken, and the", "seedlings die.", "", "Carry a log to the little stove", "under the bench at dusk, and bank", "it up for the night."]},
	{"lines": ["Tests:", "", "When the nose isn't sure, burn a", "leaf. Throw it under the pot, in", "among the flames, and watch. The", "same plant burns the same way", "every time; its shadow burns", "otherwise.", "", "My old glass hangs by the window.", "Look closely: hairs, spots, petals."]},
	{"lines": ["The glass on the sill:", "", "A leaf in water tells you two", "things: whether it floats, and", "what it gives the water, in time.", "Not every pair differs there.", "", "Last, and only if you must, chew", "a corner. The White Angel tastes", "of nothing bad at all. I was", "a month abed."]},
	{"lines": ["Pots:", "", "Leave a plant two weeks in the", "same pot and its roots fill it.", "They come up over the soil and", "out of the hole underneath, and", "it stops doing well.", "", "Lift it out by the base and set", "it back in fresh soil. It sulks", "a day, and then it thrives."]},
	{"lines": ["The cellar:", "", "Down the trapdoor by the hearth.", "Cool and damp the year round.", "", "Bury a whole mushroom, foot and", "all, in the straw of a tray, and", "in three nights or so its kind", "comes up there, and comes again", "three times. Be sure what you", "buried. The straw doesn't care."]},
	{"lines": ["Small helpers, small thieves:", "", "On a fair day there are ladybirds", "in the lane. One will walk onto", "your finger; carry her to a plant", "with greenfly and let her eat.", "", "Slugs come up on wet evenings,", "and to a pot kept too wet. Pick", "them off before bed, or find the", "leaves gone in the morning."]},
	{"lines": ["Bees:", "", "The skep by the door was here", "before me. Take a comb in the warm", "months, not more than one a week.", "", "They work the lane flowers. Seed", "you gather out there is what they", "made it: mostly its mother's kind,", "and now and then a cross no one", "has seen before."]},
	{"lines": ["The scum:", "", "Roots with the soil on, mushrooms,", "anything ground to dust: they put", "a muck in the brew. At a quiet", "simmer it comes up as a grey scum.", "Take it off with the skimmer,", "slowly; a hard boil or a hard stir", "beats it back in. A muddy bottle", "does half its work. Left a few", "nights in the crock, it settles."]},
	{"lines": ["Steeping:", "", "Herbs in a jar, spirit over them", "from the mantel, and the cork in.", "Keep it in the dark and give it", "a shake each day: in a week it's", "a tincture, strong and keeping.", "Forget it and it clouds; leave it", "open and the spirit flies. Honey", "draws slower, but it's kinder to", "the very young and the very old."]},
]

static var _cache := {}

## Geometry of a grown specimen, posed still, fitted later to a rect.
static func _geometry(id: String) -> Dictionary:
	if _cache.has(id):
		return _cache[id]
	var p := Plant.new()
	p.set_species(id, 1.45, 0)
	p.wind = 0.0
	p._pose()
	var r := Rect2()
	var first := true
	for s in p._stems:
		for q in [s.a, s.b]:
			if first:
				r = Rect2(q, Vector2.ZERO)
				first = false
			r = r.expand(q)
	for l in p._leaves:
		r = r.expand(l.pos + Vector2(sin(l.ang), -cos(l.ang)) * l.s)
	var reach := PlantArt.flower_reach(p.g)
	for f in p._flowers:
		r = r.expand(f.pos + Vector2(sin(f.ang), -cos(f.ang)) * reach)
	r = r.grow(40)
	var geo := {"stems": p._stems.duplicate(true), "leaves": p._leaves.duplicate(true), "flowers": p._flowers.duplicate(true), "bounds": r, "g": p.g}
	p.free()
	_cache[id] = geo
	return geo

## Draw a hand-tinted sketch of a species into a rect.
static func sketch(ci: CanvasItem, id: String, rect: Rect2, alpha := 1.0) -> void:
	var geo := _geometry(id)
	var b: Rect2 = geo.bounds
	var k := minf(rect.size.x / b.size.x, rect.size.y / b.size.y)
	var off := rect.position + (rect.size - b.size * k) * 0.5 - b.position * k
	ci.draw_set_transform(off, 0.0, Vector2.ONE * k)
	var g: Dictionary = geo.g
	var ink := Color(INK, alpha)
	var wash: Color = g.leaf_color
	wash = wash.lerp(Color("c8c0a0"), 0.35)
	wash.a = 0.55 * alpha
	for s in geo.stems:
		ci.draw_line(s.a, s.b, ink, maxf(1.2, s.w * 0.55), true)
		if g.get("spots", false) and s.depth == 0:
			var d: Vector2 = s.b - s.a
			for i in 3:
				ci.draw_circle(s.a + d * (0.25 + i * 0.25), maxf(1.5, s.w * 0.35), Color(0.45, 0.15, 0.35, alpha), true, -1.0, true)
	for l in geo.leaves:
		var w := PlantArt.leaf_world(l.pos, l.ang, l.s, l.pts)
		ci.draw_colored_polygon(w, wash)
		var closed := w.duplicate()
		closed.append(w[0])
		ci.draw_polyline(closed, ink, 1.6 / k, true)
		# the midrib
		var d2 := Vector2(sin(l.ang), -cos(l.ang))
		ci.draw_line(l.pos, l.pos + d2 * l.s * 0.85, Color(ink, 0.6 * alpha), 1.0 / k, true)
	for f in geo.flowers:
		PlantArt.draw_flower(ci, g, f.pos, f.ang, f.s, 0.0, f.phase, 0.0, 0.25)
	ci.draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
