class_name Requests
extends RefCounted
## What the village comes to the door for. Each need has several good answers;
## the visitor never names a virtue, only the trouble. Some add a condition in
## passing ("nothing to make me sleepy"; "he's very small") that is easy to
## miss. Whether you were right comes back the next morning, in a note under
## the door. Some troubles lead to others, days later, depending on how the
## first one went.
##
## Fields: id, who, pay, text, accept (virtues that answer it), and optional
##   avoid   - virtues that must not be awake in the bottle ("crossed" if so)
##   mild    - the best answer must not be too strong ("strong" if it is)
##   pure    - the least harm is too much (a baby, a frail heart)
##   after   - [request id, [verdicts]] that must have come first
##   wait    - nights after that before they come
##   from_day- not before this day (and the earliest-due come first)
##   keeps   - it must keep: aged in the crock a few nights, or made with
##             spirit, or thick with honey ("fresh" if not)
##   sweet   - children won't take it bitter: it wants honey ("bitter" if not)
##   clear   - it must be clear as rain: come over in the still ("cloudy" if not)
##   min_rep - word has to have got around first: not before this reputation
##   seasons - only comes in these seasons
##   gift    - seeds folded into a good note
##   stores  - honey or spirit left with a good note
##   again   - may come round again once the village has run out of news
## and the note for each verdict: good, weak, wrong, harm (+ crossed, strong, fresh, bitter).

const LIST := [
	{"id": "maud_sleep", "from_day": 0, "who": "old_woman", "pay": 4, "again": true,
		"text": ["I've not slept a whole night", "since the first frost. I lie and", "listen to the house settle.", "Have you something for that?"],
		"accept": ["sleep", "soothing"],
		"good": ["Slept till the cock crowed,", "first time since summer. There's", "a pot of my honey on the step.", "Bless you. - Maud"], "stores": {"honey": 1},
		"weak": ["I dozed a little, toward", "morning. Better than nothing.", "- Maud"],
		"wrong": ["Your bottle tasted of nothing", "I could name, and the night", "was as long as ever. - Maud"],
		"harm": ["I was sick in the night and", "dreamt of drowning. I'll not", "take that again. - Maud"]},
	{"id": "hob_cough", "from_day": 0, "who": "stout_miller", "pay": 5, "again": true,
		"text": ["Dust in the chest. I cough like", "a dog barking at the wheel,", "worse in the damp. And nothing", "to make me drowsy, mind: the", "stones don't stop for a nap."],
		"accept": ["cleansing", "warming"], "avoid": ["sleep"],
		"good": ["The cough loosened after three", "spoonfuls. The mill sounds", "kinder now. A drop of my own", "for your shelf. - Hob, the mill"], "stores": {"spirit": 1},
		"weak": ["A little easier. Still barking", "at dawn. - Hob"],
		"wrong": ["Did nothing for the chest.", "Wife says I'm to try onions.", "- Hob"],
		"crossed": ["Chest's easier. But I nodded", "off by the hopper and the stones", "near took my sleeve. I said", "nothing to make me sleepy. - Hob"],
		"harm": ["Burned all the way down and", "I coughed blood. Mind what you", "sell, herbalist. - Hob"]},
	{"id": "pip_goat", "animal": true, "from_day": 1, "who": "small_girl", "pay": 3, "gift": "lace",
		"text": ["Our goat Bramble got into the", "brambles and cut her leg.", "It won't stop bleeding."],
		"accept": ["binding"],
		"good": ["Bramble's leg closed up clean.", "She ate my hat to say thank you.", "Here are some seeds. - Pip"],
		"weak": ["It slowed the bleeding. Mother", "finished it with a cloth. - Pip"],
		"wrong": ["It didn't stop the bleeding.", "Mother bound it with her apron.", "- Pip"],
		"harm": ["Bramble wouldn't stand all day.", "Mother says be careful what I", "bring home. - Pip"]},
	{"id": "tam_border", "from_day": 1, "who": "tall_young", "pay": 6,
		"text": ["I'm called to the border at the", "new moon. My hands shake when", "I think of it. I'd rather", "they didn't."],
		"accept": ["courage", "soothing"],
		"good": ["My hands were steady on the", "road. I'll bring you something", "from the border, if I come back.", "- Tam"],
		"weak": ["Steadier, mostly. - Tam"],
		"wrong": ["I shook all the way to the ford.", "- Tam"],
		"harm": ["I was sick at the muster and the", "sergeant laughed. - Tam"]},
	{"id": "jory_cold", "from_day": 2, "who": "thin_fisherman", "pay": 4, "gift": "bell", "again": true,
		"text": ["Cold gets into my bones out on", "the water and stays all evening.", "My wife says I'm a stone", "in the bed."],
		"accept": ["warming", "vigour"],
		"good": ["Warm as a loaf from the oven,", "all night. My wife sends her", "thanks, and these seeds. - Jory"],
		"weak": ["Warmed my hands, not my bones.", "- Jory"],
		"wrong": ["Cold as a herring still.", "- Jory"],
		"harm": ["Turned my stomach out at sea.", "Lost the whole morning's catch.", "- Jory"]},
	{"id": "maud_grandson", "from_day": 3, "who": "old_woman", "pay": 5,
		"text": ["My grandson reads by the candle", "till he can't tell one letter", "from another. He's to sit the", "scribes' examination."],
		"accept": ["clarity"],
		"good": ["He passed! He says the words", "stood still on the page for once.", "- Maud"],
		"weak": ["He says it helped a little,", "before noon. - Maud"],
		"wrong": ["He fell asleep over his books.", "- Maud"],
		"harm": ["His head ached for two days.", "- Maud"]},
	{"id": "hob_fever", "from_day": 4, "who": "stout_miller", "pay": 6,
		"text": ["My wife's had a fever three days.", "Hot as the bread oven, and she", "talks to people who aren't there."],
		"accept": ["cleansing", "soothing"],
		"good": ["The fever broke in the night", "in a great sweat. She asked", "for porridge. - Hob"],
		"weak": ["Cooler by morning, but not", "gone. - Hob"],
		"wrong": ["No change. We sat up with her", "all night. - Hob"],
		"harm": ["She was worse. The doctor came", "from town. - Hob"]},
	{"id": "pip_grandfather", "from_day": 3, "who": "small_girl", "pay": 3,
		"text": ["Grandfather is so tired. He sits", "by the fire all day and won't", "come out to see the lambs.", "Mother says nothing too strong,", "he's very old."],
		"accept": ["vigour", "warming"], "mild": true,
		"good": ["Grandfather walked all the way", "to the top field! - Pip"],
		"weak": ["He came to the door, at least.", "- Pip"],
		"wrong": ["He slept by the fire again.", "- Pip"],
		"strong": ["He jumped the stile like a boy", "and hurt his hip. Mother says", "it was too strong. - Pip"],
		"harm": ["He was poorly all day. - Pip"]},
	{"id": "jory_boy", "from_day": 5, "who": "thin_fisherman", "pay": 5, "gift": "sage",
		"text": ["My boy fell in off the jetty.", "Since then he won't come down", "to the boats at all."],
		"accept": ["courage", "soothing"],
		"good": ["He came out with me this morning", "and held the net like a man.", "Seeds for your trouble. - Jory"],
		"weak": ["He came down to the jetty and", "looked. - Jory"],
		"wrong": ["Still won't come near the water.", "- Jory"],
		"harm": ["He was sick and frightened all", "night. - Jory"]},
	{"id": "tam_brother", "from_day": 6, "who": "tall_young", "pay": 5, "gift": "lion",
		"text": ["Not for me this time. My little", "brother's to start at the forge,", "and he goes white as milk", "when the fire roars."],
		"accept": ["courage", "clarity"],
		"good": ["He stood at the anvil all day.", "The smith says he'll do. Seeds", "from my mother's garden. - Tam"],
		"weak": ["He lasted till noon. - Tam"],
		"wrong": ["He fainted again, poor lad.", "- Tam"],
		"harm": ["He was sick on the smith's", "boots. - Tam"]},
	{"id": "maud_hens", "animal": true, "from_day": 7, "who": "old_woman", "pay": 4, "again": true,
		"text": ["My hens have stopped laying", "since the fox came round.", "They sit in a heap and won't", "come out of the coop."],
		"accept": ["vigour", "courage"],
		"good": ["Five eggs this morning, and", "the old red hen chased the cat.", "- Maud"],
		"weak": ["One egg. Better than none.", "- Maud"],
		"wrong": ["Not an egg. - Maud"],
		"harm": ["I lost the speckled one. - Maud"]},
	# ---- later, and threads that follow from what went before
	{"id": "hob_wife_up", "who": "stout_miller", "pay": 5, "after": ["hob_fever", ["good", "weak"]], "wait": 2,
		"text": ["The wife's up and about, thanks", "to you, but weak as a new lamb.", "She can't lift the bread paddle."],
		"accept": ["vigour", "warming"],
		"good": ["She's back at the oven and", "shouting at me. All's well.", "- Hob"],
		"weak": ["She's sitting up by the oven,", "telling the girl what to do.", "- Hob"],
		"wrong": ["Still in her chair. - Hob"],
		"harm": ["She's back in bed. - Hob"]},
	{"id": "hob_again", "who": "stout_miller", "pay": 6, "after": ["hob_fever", ["wrong", "harm"]], "wait": 1,
		"text": ["The town doctor bled her and", "she's weaker than ever. Will", "you try again? I've no one", "else to ask."],
		"accept": ["vigour", "cleansing", "warming"], "mild": true,
		"good": ["She ate a whole bowl of broth", "and asked after the mill.", "I owe you. - Hob"],
		"weak": ["A little colour in her cheeks.", "- Hob"],
		"wrong": ["No better. - Hob"],
		"strong": ["Her heart raced all night. She's", "too weak for strong medicine.", "- Hob"],
		"harm": ["Her sister sat up with her all", "night. She's mending. - Hob"]},
	{"id": "tam_back", "who": "tall_young", "pay": 6, "after": ["tam_border", ["good", "weak"]], "wait": 3,
		"text": ["Back from the border. A spear", "caught my arm at the ford and", "the cut won't close. It smells", "bad. They say you're good."],
		"accept": ["binding", "cleansing"],
		"good": ["Closed clean. I'll have a scar", "to show my grandchildren.", "- Tam"],
		"weak": ["It's cleaner. Slow to knit.", "- Tam"],
		"wrong": ["The surgeon wants to take the", "arm. I won't let him. - Tam"],
		"harm": ["Fever in the arm. - Tam"]},
	{"id": "tam_wedding", "who": "tall_young", "pay": 5, "after": ["tam_back", ["good", "weak"]], "wait": 2,
		"text": ["I'm to be married at midsummer.", "I can't sleep for thinking of it.", "Nothing that makes me bold,", "though. I'd say something I'd", "regret to her father."],
		"accept": ["sleep", "soothing"], "avoid": ["courage"],
		"good": ["Slept like a log. Midsummer,", "then. You'll come? - Tam"],
		"weak": ["A few hours. - Tam"],
		"wrong": ["Lay awake counting rafters.", "- Tam"],
		"crossed": ["I told her father what I thought", "of his beard. The wedding is", "still on. Just. - Tam"],
		"harm": ["Sick as a dog. - Tam"]},
	{"id": "pip_baby", "who": "small_girl", "pay": 4, "from_day": 4,
		"text": ["My baby brother cries all night", "with his teeth. Mother says only", "the very gentlest thing,", "he's so small."],
		"accept": ["soothing", "sleep"], "mild": true, "pure": true,
		"good": ["He slept, and so did we. Mother", "says thank you, and sends honey", "from our bees. - Pip"], "stores": {"honey": 2},
		"weak": ["He cried less. - Pip"],
		"wrong": ["He cried all night. So did", "Mother. - Pip"],
		"strong": ["He slept all day as well, and", "Mother couldn't wake him to", "feed. She was frightened. He", "woke at dusk, hungry. - Pip"],
		"harm": ["He was sick and pale all", "morning. Mother cried. Please", "be careful. - Pip"]},
	{"id": "pip_lamb", "animal": true, "who": "small_girl", "pay": 3, "after": ["pip_grandfather", ["good", "weak", "strong"]], "wait": 2, "gift": "bell",
		"text": ["Grandfather's out with the lambs", "now. One of them is poorly and", "won't suck. It's for the lamb,", "not for me!"],
		"accept": ["vigour", "warming"],
		"good": ["The lamb is sucking and", "Grandfather named her after", "you. Seeds from him. - Pip"],
		"weak": ["She's standing up. - Pip"],
		"wrong": ["She's still lying down. - Pip"],
		"harm": ["She's very weak. Grandfather's", "sitting up with her. - Pip"]},
	{"id": "jory_storm", "who": "thin_fisherman", "pay": 6, "from_day": 5,
		"text": ["Weather coming. I'll be out", "three nights after the herring", "and I'd like to be awake for", "all of them. Cold, too."],
		"accept": ["vigour", "warming", "clarity"], "avoid": ["sleep"],
		"good": ["Three nights, three full holds.", "Never closed an eye. A bottle", "off a Dutch boat for you. - Jory"], "stores": {"spirit": 2},
		"weak": ["Two good nights. - Jory"],
		"wrong": ["Cold and half asleep. - Jory"],
		"crossed": ["Slept through the second night", "and lost a net. - Jory"],
		"harm": ["Sick over the side all night.", "- Jory"]},
	{"id": "jory_wife", "who": "thin_fisherman", "pay": 4, "after": ["jory_cold", ["good"]], "wait": 3,
		"text": ["It's my wife this time. Her hands", "ache in the cold, all the", "knuckles swollen. She can't", "mend the nets."],
		"accept": ["warming", "soothing"],
		"good": ["She mended three nets by the", "fire last night, and sang.", "- Jory"],
		"weak": ["Easier in the mornings. - Jory"],
		"wrong": ["No better. - Jory"],
		"harm": ["Her hands are worse. - Jory"]},
	{"id": "maud_scribe", "who": "old_woman", "pay": 5, "after": ["maud_grandson", ["good"]], "wait": 3,
		"text": ["My grandson's a scribe at the", "castle now. He writes all day", "and his eyes ache by the lamp.", "He mustn't drowse at his desk."],
		"accept": ["soothing", "clarity"], "avoid": ["sleep"],
		"good": ["He says his eyes are easy and", "the steward praised his hand.", "- Maud"],
		"weak": ["A little better. - Maud"],
		"wrong": ["Still aching. - Maud"],
		"crossed": ["He fell asleep on the steward's", "letters and blotted them all.", "- Maud"],
		"harm": ["He was sick at his desk.", "- Maud"]},
	{"id": "maud_heart", "who": "old_woman", "pay": 5, "from_day": 6,
		"text": ["It's my own heart this time,", "dear. It flutters like a trapped", "bird when I climb the stair.", "Go gently with an old woman."],
		"accept": ["soothing", "binding"], "mild": true, "pure": true,
		"good": ["Up the stair and down again", "and my heart as quiet as a cat.", "My mother's daisy seed, for", "you. - Maud"], "gift": "cham",
		"weak": ["A little steadier. - Maud"],
		"wrong": ["Still fluttering. - Maud"],
		"strong": ["It raced worse than before.", "Too strong for me, dear.", "- Maud"],
		"harm": ["I had to lie down all day.", "- Maud"]},
	# ---- the rest of the village
	{"id": "wat_ewes", "animal": true, "who": "shepherd", "pay": 5, "from_day": 2,
		"text": ["The ewes are coughing in the wet,", "the whole flock, all night long.", "Something to clear the chest.", "I'll drench them myself."],
		"accept": ["cleansing", "warming"],
		"good": ["The flock's quiet at night now.", "The dog thanks you too.", "- Wat, up the hill"],
		"weak": ["Fewer coughing. - Wat"],
		"wrong": ["Still coughing. I lost a", "yearling. - Wat"],
		"harm": ["Two ewes down. Never again.", "- Wat"]},
	{"id": "bran_burn", "tool": "thermometer", "tool_note": ["P.S. E. W.'s glass for heat. I", "mended it years back and never", "took it round. It hangs by your", "chimney now. - B."], "who": "smith", "pay": 6, "from_day": 3, "min_rep": 1,
		"text": ["Burned my hand on the tongs.", "Blistered right across the palm,", "and I've a gate to finish", "by market day."],
		"accept": ["binding", "soothing"],
		"good": ["Healed clean and the gate's hung.", "It's a good gate. Come and", "see it. - Bran, the forge"],
		"weak": ["It's knitting. Slowly. - Bran"],
		"wrong": ["Still raw. I'm working with the", "left and the gate is crooked.", "- Bran"],
		"harm": ["It went bad and swelled up", "like a loaf. - Bran"]},
	{"id": "pedlar_feet", "who": "pedlar", "pay": 3, "from_day": 3,
		"text": ["Walked from the coast in boots", "that were never mine. My feet", "are one great blister, friend.", "Coin's short, I'm afraid."],
		"accept": ["binding", "soothing"],
		"good": ["Off at dawn on new feet. If", "you're ever on the coast road,", "ask for Mardle. Seeds from the", "south, for your kindness. - M."],
		"weak": ["Limped off a little easier.", "- M."],
		"wrong": ["Limped off. - M."],
		"harm": ["My feet went bad. Lucky I", "found a surgeon. - M."], "gift": "lion"},
	{"id": "agnes_labour", "who": "midwife", "pay": 8, "from_day": 5, "min_rep": 4,
		"text": ["Agnes, from over the river.", "A long labour at the Fletchers'.", "Something to keep the mother", "strong all night. Nothing to", "dull her, nothing with harm in it."],
		"accept": ["vigour", "warming"], "avoid": ["sleep", "soothing"], "pure": true,
		"good": ["A boy, and both well. The mother", "asked who made the draught.", "I told her. Knitbone seed, every", "midwife's friend. - Agnes"], "gift": "knit",
		"weak": ["A girl, at dawn. The mother is", "very tired. - Agnes"],
		"wrong": ["We managed without it. - Agnes"],
		"crossed": ["She drowsed when she should have", "pushed and it went hard. Mind", "what I ask for. - Agnes"],
		"harm": ["I tasted it and threw it in the", "ditch. Don't send me that", "again. - Agnes"]},
	{"id": "wat_knees", "who": "shepherd", "pay": 4, "from_day": 6, "again": true,
		"text": ["My knees. Forty winters on the", "hill and every one of them is", "in my knees. Nothing fierce,", "I'm not a young man."],
		"accept": ["warming", "soothing"], "mild": true,
		"good": ["Up the hill without stopping", "to curse. Heather honey, from", "the hives on the top. - Wat"], "stores": {"honey": 1},
		"weak": ["Stopped to curse only twice.", "- Wat"],
		"wrong": ["Same old knees. - Wat"],
		"strong": ["Ran down the hill after a ewe", "like a boy and paid for it", "after. Too much for me. - Wat"],
		"harm": ["Laid up two days. - Wat"]},
	{"id": "bran_lad", "who": "smith", "pay": 5, "after": ["tam_brother", ["good", "weak"]], "wait": 3,
		"text": ["That lad Tam sent me is a good", "worker, but he coughs from the", "smoke all night. I need him at", "the bellows at first light."],
		"accept": ["cleansing", "warming"], "avoid": ["sleep"],
		"good": ["Coughs no more. Strong as an", "ox, that boy. - Bran"],
		"weak": ["Coughs less. - Bran"],
		"wrong": ["Coughing still. - Bran"],
		"crossed": ["He slept through first light and", "the fire went out. - Bran"],
		"harm": ["I sent him home sick. - Bran"]},
	{"id": "wat_dog", "animal": true, "who": "shepherd", "pay": 4, "after": ["wat_ewes", ["good"]], "wait": 3, "gift": "sage",
		"text": ["Nell's the best dog on the hill", "but she's frightened of thunder,", "and there's a storm coming.", "She's only a little dog."],
		"accept": ["soothing", "courage"], "mild": true, "pure": true,
		"good": ["Nell lay by the fire through all", "the thunder, quiet as a stone.", "Seed from the hill. - Wat"],
		"weak": ["She only howled the once.", "- Wat"],
		"wrong": ["Under the bed all night.", "- Wat"],
		"strong": ["She slept a whole day and a", "night. I thought I'd lost her.", "- Wat"],
		"harm": ["She was sick. Poor Nell. - Wat"]},
	{"id": "agnes_bag", "tool": "hydrometer", "tool_note": ["P.S. E. W. lent me her floating", "glass, to try my cordials with.", "It's yours by rights. It's on", "the nail by your chimney."], "who": "midwife", "pay": 9, "after": ["agnes_labour", ["good", "weak"]], "wait": 2,
		"text": ["I want a bottle of something to", "close a wound, to carry in my", "bag. A fresh brew turns in a", "week. It must be one that", "keeps."],
		"accept": ["binding"], "keeps": true,
		"good": ["It's in my bag, and it's", "already closed a cut and a bite.", "It keeps. Good. - Agnes"], "stores": {"spirit": 1},
		"weak": ["Weak, but it keeps. - Agnes"],
		"wrong": ["It doesn't close anything.", "- Agnes"],
		"fresh": ["It turned in my bag by Sunday.", "I said it must keep. - Agnes"],
		"harm": ["I poured it away. - Agnes"]},
	{"id": "wil_charter", "who": "scribe", "pay": 6, "after": ["maud_scribe", ["good", "weak"]], "wait": 3, "min_rep": 2,
		"text": ["Wil, Maud's grandson. The steward", "wants the whole charter copied", "by midsummer, and I need my", "wits about me. No drowsing."],
		"accept": ["clarity"], "avoid": ["sleep"],
		"good": ["Forty pages and not one blot.", "The steward smiled, which he", "never does. - Wil"],
		"weak": ["Thirty pages. - Wil"],
		"wrong": ["My eyes swim. - Wil"],
		"crossed": ["I woke with my face in the ink.", "- Wil"],
		"harm": ["Sick all morning. - Wil"]},
	{"id": "wil_maud", "who": "scribe", "pay": 6, "after": ["maud_heart", ["wrong", "harm", "strong"]], "wait": 1,
		"text": ["It's Grandmother. She won't say,", "but she can't get up the stair", "at all now. Please. Something", "very gentle."],
		"accept": ["soothing", "binding", "warming"], "mild": true, "pure": true,
		"good": ["She came down for supper and", "scolded me for my collar.", "Thank you. - Wil"],
		"weak": ["She sat up in bed. - Wil"],
		"wrong": ["No better. - Wil"],
		"strong": ["Her heart raced. I sat up with", "her till morning. - Wil"],
		"harm": ["She's very poorly. - Wil"]},
	{"id": "hob_children", "who": "stout_miller", "pay": 5, "from_day": 8,
		"text": ["The children have the cough, all", "four of them. And they'll spit", "out anything bitter, the little", "beggars. Nothing strong, mind."],
		"accept": ["cleansing", "soothing"], "sweet": true, "pure": true, "mild": true,
		"good": ["Took it like sugar, all four, and", "the house is quiet at night.", "- Hob"],
		"weak": ["Two of them are better. - Hob"],
		"wrong": ["Coughing still, all four. - Hob"],
		"bitter": ["They spat it out, every one.", "Children. - Hob"],
		"harm": ["The little one was sick. The", "wife won't have it in the", "house again. - Hob"]},
	{"id": "bran_ears", "who": "smith", "pay": 5, "from_day": 9, "again": true,
		"text": ["Can't sleep after a day at the", "fire. My head rings like the", "anvil long after dark."],
		"accept": ["sleep", "soothing"],
		"good": ["Slept like a cold horseshoe.", "- Bran"],
		"weak": ["Better. - Bran"],
		"wrong": ["Still ringing. - Bran"],
		"harm": ["Sick as a dog. - Bran"]},
	{"id": "agnes_self", "who": "midwife", "pay": 7, "after": ["agnes_bag", ["good", "weak"]], "wait": 4,
		"text": ["Between you and me, I haven't", "slept a whole night in twenty", "years. Babies come when they", "like. Just the once."],
		"accept": ["sleep", "soothing"],
		"good": ["I slept through a knock at the", "door. First time ever. Don't", "tell anyone. - Agnes"],
		"weak": ["Four hours. A wonder. - Agnes"],
		"wrong": ["Awake at every owl. - Agnes"],
		"harm": ["Never again. - Agnes"]},
	{"id": "pedlar_love", "who": "pedlar", "pay": 10, "after": ["pedlar_feet", ["good", "weak"]], "wait": 4,
		"text": ["Back again, friend. A lady in", "the town wants a love-draught.", "Pays well. There's no such", "thing, is there? Give her", "something, anyway."],
		"accept": ["courage", "soothing"],
		"good": ["She said it worked. I think she", "only wanted the nerve to speak.", "Her coin, and my thanks. - M."],
		"weak": ["She's thinking about it. - M."],
		"wrong": ["Nothing came of it. - M."],
		"harm": ["She was sick at the dance.", "She blames me. - M."]},
	# ---- the troubles of the season, which come round again each year
	{"id": "tam_hayfever", "from_day": 6, "who": "tall_young", "pay": 4, "seasons": ["spring"], "again": true,
		"text": ["Every spring when the grass", "flowers my eyes stream and I", "sneeze fit to wake the dead."],
		"accept": ["cleansing", "clarity"],
		"good": ["Through the whole hay meadow", "without a sneeze. - Tam"],
		"weak": ["Fewer sneezes. - Tam"],
		"wrong": ["Streaming still. - Tam"],
		"harm": ["My face swelled up. - Tam"]},
	{"id": "pip_stings", "from_day": 4, "who": "small_girl", "pay": 3, "seasons": ["summer"], "again": true,
		"text": ["My brother put his hand in the", "beehive. He's stung all over", "and he can't stop crying.", "He's only five."],
		"accept": ["soothing", "binding"], "pure": true,
		"good": ["The swelling went down by", "supper and he ate two eggs.", "- Pip"],
		"weak": ["He stopped crying, at least.", "- Pip"],
		"wrong": ["Still all swollen. - Pip"],
		"harm": ["He was sick as well as stung.", "- Pip"]},
	{"id": "bran_heat", "tool": "thermometer", "tool_note": ["P.S. E. W.'s glass for heat. I", "mended it years back and never", "took it round. It hangs by your", "chimney now. - B."], "from_day": 4, "who": "smith", "pay": 5, "seasons": ["summer"], "again": true,
		"text": ["Hot as the inside of the forge", "this summer. By noon my head", "swims and I can't see the", "iron for spots. No sleeping", "draught. I've work."],
		"accept": ["soothing", "clarity"], "avoid": ["sleep"],
		"good": ["Cool head all day. Shod six", "horses. - Bran"],
		"weak": ["Better, till the afternoon.", "- Bran"],
		"wrong": ["Still swimming. - Bran"],
		"crossed": ["Fell asleep on the anvil.", "- Bran"],
		"harm": ["Sick in the quench tub.", "- Bran"]},
	{"id": "hob_harvest", "from_day": 0, "who": "stout_miller", "pay": 5, "seasons": ["autumn"], "again": true,
		"text": ["The harvest's coming in faster", "than I can grind it, and my", "back's bent like an old nail."],
		"accept": ["warming", "vigour"],
		"good": ["Ground the lot and danced at", "the harvest supper. - Hob"],
		"weak": ["Ground most of it. - Hob"],
		"wrong": ["Still bent. - Hob"],
		"harm": ["Laid flat a day. - Hob"]},
	{"id": "wat_dark", "from_day": 0, "who": "shepherd", "pay": 4, "seasons": ["autumn", "winter"], "again": true,
		"text": ["The nights are drawing in and I", "can't settle. Too much dark.", "Something bright, if you", "have it."],
		"accept": ["clarity", "courage", "soothing"],
		"good": ["The dark doesn't trouble me.", "Sat out and watched the stars.", "- Wat"],
		"weak": ["A bit easier. - Wat"],
		"wrong": ["Long nights still. - Wat"],
		"harm": ["Dreamed of wolves. - Wat"]},
	{"id": "jory_chilblains", "from_day": 0, "who": "thin_fisherman", "pay": 4, "seasons": ["winter"], "again": true,
		"text": ["My toes have gone red and", "swollen with the cold and they", "itch like fury. I can hardly", "get my boots on."],
		"accept": ["warming", "binding"],
		"good": ["Boots on, out on the water,", "toes like new. - Jory"],
		"weak": ["Itch less. - Jory"],
		"wrong": ["Still red. - Jory"],
		"harm": ["Worse. - Jory"]},
	{"id": "maud_winter", "from_day": 0, "who": "old_woman", "pay": 4, "seasons": ["winter"], "again": true,
		"text": ["The winter cough's come back", "and settled on my chest like", "a cat. Something warm, dear,", "and gentle."],
		"accept": ["warming", "cleansing"], "mild": true,
		"good": ["Breathing easy and the cat's", "moved off. - Maud"],
		"weak": ["A little looser. - Maud"],
		"wrong": ["Still wheezing. - Maud"],
		"strong": ["My heart raced. Gently, I", "said. - Maud"],
		"harm": ["Abed two days. - Maud"]},
	# ---- the second summer of the story: what came of things
	{"id": "tam_midsummer", "who": "tall_young", "pay": 8, "after": ["tam_wedding", ["good", "weak", "crossed"]], "wait": 4, "seasons": ["summer"],
		"text": ["Midsummer tomorrow, and the", "wedding. Half the village at the", "long table. Something to keep", "everyone merry and on their feet,", "and nobody asleep in the river."],
		"accept": ["vigour", "warming"], "avoid": ["sleep"],
		"good": ["Danced till the candles guttered.", "Nobody fell in the river, though", "Hob tried. - Tam and Bess"],
		"weak": ["A good night, mostly. - Tam"],
		"wrong": ["Everyone yawning by nine.", "- Tam"],
		"crossed": ["Half the table asleep by the", "pudding. Bess laughed, at", "least. - Tam"],
		"harm": ["A dozen of them sick in the", "hedge. - Tam"]},
	{"id": "jory_hook", "who": "thin_fisherman", "pay": 5, "from_day": 18,
		"text": ["Tore my hand on a hook a week", "since and now it's gone red and", "hot and throbs at night. The", "wife says I'll lose it."],
		"accept": ["cleansing", "binding"],
		"good": ["The heat's gone out of it and", "it's closing. Kept my hand.", "- Jory"],
		"weak": ["Less red. - Jory"],
		"wrong": ["Throbbing still. Off to the", "surgeon. - Jory"],
		"harm": ["Worse, and a fever with it.", "- Jory"]},
	{"id": "pip_school", "who": "small_girl", "pay": 3, "from_day": 20,
		"text": ["I'm to go to the dame school,", "but I can't keep still and I", "can't listen. Mother says", "something gentle, to help me", "mind."],
		"accept": ["clarity", "soothing"], "mild": true, "pure": true,
		"good": ["I sat still all morning and", "learned my letters to M. - Pip"],
		"weak": ["I sat still till dinner. - Pip"],
		"wrong": ["I fidgeted and got the stick.", "- Pip"],
		"strong": ["I fell asleep on my slate.", "- Pip"],
		"harm": ["I was sick in the school yard.", "- Pip"]},
	{"id": "pedlar_clear", "who": "pedlar", "pay": 12, "after": ["pedlar_love", ["good", "weak"]], "wait": 6,
		"text": ["The lady again. Now she wants a", "\"clear water\" for her nerves,", "clean as rain, no colour in it", "at all. Very particular, she is."],
		"accept": ["clarity", "sleep", "courage"], "clear": true,
		"good": ["She held it to the window and", "smiled. Paid double. Here's", "your share. - M."],
		"weak": ["Clear enough, she said. - M."],
		"wrong": ["Clear, but it did nothing.", "- M."],
		"cloudy": ["She held it to the light and", "sent it back. Cloudy, she said.", "- M."],
		"harm": ["She was ill. I'm not going back", "to that town. - M."]},
	{"id": "hob_millfire", "who": "stout_miller", "pay": 7, "from_day": 26, "seasons": ["autumn"],
		"text": ["The mill caught fire in the", "night. We got it out. Old Ned", "was in the smoke the whole", "time and now he can't stop", "coughing up black."],
		"accept": ["cleansing"],
		"good": ["Ned's breathing easy and the", "mill will grind again by", "Michaelmas. - Hob"],
		"weak": ["Ned's coughing less. - Hob"],
		"wrong": ["Ned's no better. - Hob"],
		"harm": ["Ned's taken to his bed. - Hob"]},
	{"id": "bran_daughter", "who": "smith", "pay": 6, "from_day": 28,
		"text": ["My girl's pale as tallow and", "faint by noon. She's eight. She", "won't touch anything that tastes", "of medicine, mind."],
		"accept": ["vigour", "warming"], "sweet": true, "mild": true, "pure": true,
		"good": ["Pink cheeks and out climbing", "the forge roof. Thank you,", "I think. - Bran"],
		"weak": ["A bit of colour. - Bran"],
		"wrong": ["Pale as ever. - Bran"],
		"bitter": ["Spat it in the quench tub.", "- Bran"],
		"strong": ["Ran a mile and fainted at the", "end of it. - Bran"],
		"harm": ["Sick all night. - Bran"]},
	{"id": "maud_sister", "who": "old_woman", "pay": 6, "from_day": 30,
		"text": ["My sister's up from town and", "she sleeps worse than I did.", "She's going home on Friday and", "wants a bottle that'll keep", "the winter through."],
		"accept": ["sleep", "soothing"], "keeps": true,
		"good": ["She writes that she sleeps like", "a dormouse, and has told the", "whole street. - Maud"],
		"weak": ["She writes it helps a little.", "- Maud"],
		"wrong": ["She writes it did nothing.", "- Maud"],
		"fresh": ["She writes it went off in a", "week. She was cross. - Maud"],
		"harm": ["She writes she was ill. I", "am mortified. - Maud"]},
	{"id": "agnes_twins", "who": "midwife", "pay": 10, "after": ["agnes_self", ["good", "weak"]], "wait": 5,
		"text": ["Twins at the Coopers', both well,", "but the mother lost a deal of", "blood. I need something to bind", "and something to build her up.", "Nothing with harm in it."],
		"accept": ["binding", "vigour"], "pure": true,
		"good": ["She's sitting up and nursing", "both. You've the knack of it.", "- Agnes"],
		"weak": ["Holding her own. - Agnes"],
		"wrong": ["No better. I sent for the", "doctor. - Agnes"],
		"harm": ["Worse. Never again. - Agnes"]},
	# ---- down by the river
	{"id": "jory_weir", "who": "thin_fisherman", "pay": 5, "from_day": 9,
		"text": ["Went in at the weir pulling a", "net loose. Swallowed half the", "river, and now my belly gripes", "and I'm hot as a coal."],
		"accept": ["cleansing", "binding"],
		"good": ["Cool and easy by morning, and", "back on the water. - Jory"],
		"weak": ["The gripes have stopped. Still", "warm. - Jory"],
		"wrong": ["Gripes and fever both. - Jory"],
		"harm": ["Worse. The wife's cross with", "the river, and with you. - Jory"]},
	{"id": "wat_lamb", "animal": true, "who": "shepherd", "pay": 4, "from_day": 8, "seasons": ["spring"], "again": true,
		"text": ["A lamb went in the river after", "its mother and came out shaking.", "Now it's burning up and won't", "suck. It's only a week old."],
		"accept": ["cleansing", "warming"], "mild": true, "pure": true,
		"good": ["Up and sucking by dawn, and", "butting its mother. - Wat"],
		"weak": ["Still weak, but it sucked a", "little. - Wat"],
		"wrong": ["Still burning. I sat up with", "it by the fire. - Wat"],
		"strong": ["Too strong for it. It shook", "all night. - Wat"],
		"harm": ["It's very poorly. I don't know", "that it'll see the week. - Wat"]},
	{"id": "wil_quarter", "who": "scribe", "pay": 7, "from_day": 14, "min_rep": 2,
		"text": ["Wil, Maud's grandson. Quarter", "day, and the steward's accounts", "won't add up. Three nights of", "figures. Something to keep my", "head clear, and no drowsing."],
		"accept": ["clarity"], "avoid": ["sleep"],
		"good": ["Found the error: eleven", "shillings, and not mine. The", "steward was pleased. - Wil"],
		"weak": ["Two nights of the three. - Wil"],
		"wrong": ["The figures swam. - Wil"],
		"crossed": ["Slept on the ledger. The", "steward found me. - Wil"],
		"harm": ["Sick into the inkwell. - Wil"]},
	{"id": "agnes_fever", "who": "midwife", "pay": 7, "from_day": 12, "seasons": ["summer", "autumn"],
		"text": ["A fever going round the cottages", "by the mill. Three children down", "with it. Something to bring it", "down that I can give a child.", "Nothing with harm in it."],
		"accept": ["cleansing"], "mild": true, "pure": true,
		"good": ["All three up and squabbling.", "That's how you know. - Agnes"],
		"weak": ["Two of the three are better.", "- Agnes"],
		"wrong": ["No better. I'm up all night", "with the sponges. - Agnes"],
		"strong": ["Too strong for little ones.", "They were sick. - Agnes"],
		"harm": ["Worse. I poured the rest", "away. - Agnes"]},
	{"id": "hob_gout", "who": "stout_miller", "pay": 6, "from_day": 30, "seasons": ["autumn", "winter"],
		"text": ["Father's gout again. His big toe", "is like a plum and he roars if", "the cat so much as walks past", "it. Something to take the", "fire out of it."],
		"accept": ["soothing", "warming"],
		"good": ["He walked to the mill and", "back, and only swore twice.", "- Hob"],
		"weak": ["He can bear a sock on it.", "- Hob"],
		"wrong": ["Still roaring. - Hob"],
		"harm": ["He was very ill in the night.", "The doctor asked what he'd been", "given. I didn't say. - Hob"]},
	# ---- how things went on: later chapters of the village's stories
	{"id": "tam_bess", "who": "tall_young", "pay": 5, "after": ["tam_midsummer", ["good", "weak", "crossed"]], "wait": 18,
		"text": ["Bess is sick every morning and", "can't keep her porridge down.", "Agnes looked at her and grinned", "and wouldn't say why. Something", "gentle for it?"],
		"accept": ["soothing"], "mild": true, "pure": true,
		"good": ["She ate her breakfast, and then", "mine. Agnes is still grinning.", "- Tam"],
		"weak": ["Better by noon, most days.", "- Tam"],
		"wrong": ["Still green every morning.", "- Tam"],
		"strong": ["She slept the whole day through.", "Agnes was cross with me. - Tam"],
		"harm": ["Agnes came round and shouted at", "me about what was in it. Bess", "is all right. - Tam"]},
	{"id": "tam_baby", "who": "tall_young", "pay": 6, "after": ["tam_bess", ["good", "weak", "strong", "wrong", "harm", "crossed"]], "wait": 24,
		"text": ["It's a boy! But he won't stop", "crying, three nights now, and", "Bess is grey with it. Something", "very gentle. He's ten days old."],
		"accept": ["soothing", "sleep"], "mild": true, "pure": true,
		"good": ["He sleeps, and so do we. We've", "named him for Bess's father.", "Thank you. - Tam and Bess"],
		"weak": ["Two hours at a stretch. A", "mercy. - Tam"],
		"wrong": ["Still crying. So are we.", "- Tam"],
		"strong": ["He slept so long Bess was", "frightened. Agnes says he's", "fine. - Tam"],
		"bitter": ["He spat it out, all over me.", "- Tam"],
		"harm": ["He was sick. Agnes took the", "bottle away with her. - Tam"]},
	{"id": "wil_courage", "who": "scribe", "pay": 6, "after": ["wil_quarter", ["good"]], "wait": 5,
		"text": ["The steward has a daughter. I", "have walked past her window for", "a year. Something to give a man", "the nerve to knock. Not too", "much. I must make sense."],
		"accept": ["courage"], "mild": true,
		"good": ["I knocked. She said yes to a", "walk on Sunday. Her father said", "nothing, which is better than", "no. - Wil"],
		"weak": ["I got as far as the gate.", "- Wil"],
		"wrong": ["I walked past again. - Wil"],
		"strong": ["I knocked, and then told her", "father how to run the estate.", "- Wil"],
		"harm": ["I was sick in her roses.", "- Wil"]},
	{"id": "pip_dame", "who": "small_girl", "pay": 3, "after": ["pip_school", ["good", "weak"]], "wait": 6,
		"text": ["Dame Ellen at the school has", "a headache every afternoon.", "She shouts. I think it's us.", "Something to make her head", "better. She mustn't nod off."],
		"accept": ["soothing", "clarity"], "avoid": ["sleep"],
		"good": ["She didn't shout all week and", "she gave me a ribbon for my M.", "- Pip"],
		"weak": ["She only shouted twice. - Pip"],
		"wrong": ["She shouted at the bishop.", "- Pip"],
		"crossed": ["She fell asleep at her desk and", "we all went home. Mother found", "out. - Pip"],
		"harm": ["She was poorly and we had a", "week off. Mother says that's", "not a good thing. - Pip"]},
	# ---- second chances: when the first answer went badly, the story goes on another way
	{"id": "tam_home", "who": "tall_young", "pay": 5, "after": ["tam_border", ["wrong", "harm"]], "wait": 4,
		"text": ["They sent me home from the", "muster. I don't sleep. I keep", "seeing the ford. Ma says I'm", "not to be made brave again,", "just to sleep."],
		"accept": ["sleep", "soothing"], "avoid": ["courage"],
		"good": ["Slept like a stone. Bran says", "he'll have me at the forge,", "and that will do me. - Tam"],
		"weak": ["Slept a little, toward morning.", "- Tam"],
		"wrong": ["Walked the lanes till it got", "light. - Tam"],
		"crossed": ["I didn't want to be brave.", "I wanted to sleep. - Tam"],
		"harm": ["Sick all night. Ma says I'm", "to go careful. - Tam"]},
	{"id": "maud_resit", "who": "old_woman", "pay": 5, "after": ["maud_grandson", ["wrong", "harm"]], "wait": 6,
		"text": ["They'll let him sit it again", "on Monday. He's at the books", "every night and he's no", "better. Something to clear his", "head, and nothing to make", "him nod."],
		"accept": ["clarity"], "avoid": ["sleep"],
		"good": ["He passed, the second time", "of asking. He's to write for the", "steward. I cried, I'll own it.", "- Maud"],
		"weak": ["He passed, near the bottom.", "It's a pass. - Maud"],
		"wrong": ["He failed. The steward's taken", "him on to rule the ledgers all", "the same, out of kindness to", "me. It's a start. - Maud"],
		"crossed": ["Slept through the reading.", "- Maud"],
		"harm": ["His head again, the whole of", "the examination. He's to rule", "lines for the steward. - Maud"]},
	{"id": "pip_grandfather2", "who": "small_girl", "pay": 3, "after": ["pip_grandfather", ["wrong", "harm"]], "wait": 3,
		"text": ["Grandfather still sits by the", "fire. Mother says he's waiting", "for the warm days. I don't think", "he should wait. Gently,", "please. He's very old."],
		"accept": ["vigour", "warming"], "mild": true,
		"good": ["He came out to see the lambs", "and named one after you.", "It's a very loud lamb. - Pip"],
		"weak": ["He sat in the door in the sun.", "- Pip"],
		"wrong": ["He sleeps by the fire. Mother", "says let him be. I sit with", "him. - Pip"],
		"strong": ["He was up and out and then", "abed two days. - Pip"],
		"harm": ["He was poorly. Mother took the", "bottle away. - Pip"]},
	{"id": "wat_flock", "animal": true, "who": "shepherd", "pay": 5, "after": ["wat_ewes", ["wrong", "harm"]], "wait": 4,
		"text": ["I'll not pretend I'm glad to be", "here. The flock's off its feed", "since that cough and thin as", "rakes. There's no one else", "this side of town."],
		"accept": ["vigour", "cleansing"],
		"good": ["Grazing again, the lot of them.", "I'll come back. - Wat"],
		"weak": ["Some are eating. - Wat"],
		"wrong": ["Sold the weakest at market", "for what they'd fetch. - Wat"],
		"harm": ["Two more down. I'll think hard", "before I come again. - Wat"]},
	{"id": "wil_steward", "who": "scribe", "pay": 7, "after": ["wil_quarter", ["wrong", "crossed", "harm"]], "wait": 3,
		"text": ["The steward gives me to the", "month's end to find the error,", "or find other work. My head", "must be clear as glass, and", "no drowsing."],
		"accept": ["clarity"], "avoid": ["sleep"],
		"good": ["Found it. Eleven shillings,", "and the steward's own hand.", "I said nothing. He's been", "very civil since. - Wil"],
		"weak": ["Found half of it. He's given", "me another month. - Wil"],
		"wrong": ["I'm to copy psalters at the", "abbey now. It's quieter. - Wil"],
		"crossed": ["Asleep on the ledger again.", "That's the end of it. - Wil"],
		"harm": ["Sick at the counting table.", "That's the end of it. - Wil"]},
	# ---- brought to the door to be named: hand it back if it's good, get rid of
	# it (burn it, bin it, anything) if it isn't
	{"id": "jory_garlic", "who": "thin_fisherman", "pay": 3, "from_day": 4, "seasons": ["spring"],
		"specimen": {"pick": ["ramsons", "ramsons2"], "good": "ramsons", "kind": "leaf", "n": 2},
		"text": ["My wife picked these by the", "hedge for a soup. Wild garlic,", "she says. I've a cold and can't", "tell. Are they? If not, keep", "them and burn them."],
		"good": ["Garlic soup, and the house", "still smells of it. - Jory"],
		"good_no": ["She went back with a basket and", "found the right ones, by the", "smell. - Jory"],
		"harm": ["It went in the soup, and the", "both of us were up all night", "with our hearts going like", "hammers. Better now. - Jory"],
		"wrong": ["Agnes says they were garlic", "after all. The soup was thin.", "- Jory"],
		"missed": ["We didn't dare. - Jory"]},
	{"id": "pip_carrot", "who": "small_girl", "pay": 2, "from_day": 8, "seasons": ["summer"],
		"specimen": {"pick": ["lace", "lace2"], "good": "lace", "kind": "sprig", "n": 2},
		"text": ["Grandfather wants wild carrot", "for his broth. I found these", "in the lane. Are they the right", "ones? If they aren't, you can", "keep them."],
		"good": ["Grandfather had two bowls and", "said it tasted of when he was", "a boy. - Pip"],
		"good_no": ["Mother looked at the stalks and", "said wash your hands this minute.", "Thank you. - Pip"],
		"harm": ["Grandfather had a spoonful and", "he was dizzy and dozing", "all day. Mother put the rest on", "the fire. - Pip"],
		"wrong": ["Mother says they were carrot.", "- Pip"],
		"missed": ["I left them in the lane.", "- Pip"]},
	{"id": "maud_tea", "who": "old_woman", "pay": 3, "from_day": 10, "seasons": ["summer", "autumn"],
		"specimen": {"pick": ["cham", "cham2"], "good": "cham", "kind": "flower", "n": 2},
		"text": ["The girl from the farm picked", "me mother's daisy for my tea,", "and it smells odd to me. Is it?", "If it isn't, keep it."],
		"good": ["A cup every night, and I sleep", "like the cat. - Maud"],
		"good_no": ["I sent the rest back to the farm.", "The girl was cross. - Maud"],
		"harm": ["It tasted of wet dog and brought", "me out in a rash. - Maud"],
		"wrong": ["The girl says it was chamomile,", "from the same patch as always.", "- Maud"],
		"missed": ["I did without. - Maud"]},
	{"id": "wat_ring", "who": "shepherd", "pay": 4, "from_day": 30, "seasons": ["autumn"],
		"specimen": {"pick": ["cap", "cap2"], "good": "cap", "kind": "plant", "n": 2},
		"text": ["Mushrooms in a ring on the top", "field, white as milk. I dug two", "up for you. Good to eat? If not,", "burn them, and I'll kick the", "rest to bits."],
		"good": ["Fried with bacon. Best breakfast", "I've had in a year. - Wat"],
		"good_no": ["Kicked the whole ring to pieces.", "Thank you. - Wat"],
		"harm": ["A mouthful each, and we were", "sick three days. The dog too.", "Never again. - Wat"],
		"wrong": ["Agnes says they were field", "mushrooms. I'd kicked them all to", "bits by then. - Wat"],
		"missed": ["Left them be. - Wat"]},
	{"id": "hob_bells", "who": "stout_miller", "pay": 3, "from_day": 12, "seasons": ["summer"],
		"specimen": {"pick": ["bell", "bell2"], "good": "bell", "kind": "flower", "n": 2},
		"text": ["Fever Bell, for the wife's fever.", "The boy cut these by the mill", "race. Are they? Count the lobes,", "she says. If they're not, burn", "them."],
		"good": ["She sweated it out in a night", "and was up for the baking.", "- Hob"],
		"good_no": ["The boy went back and found the", "right ones by the sluice. - Hob"],
		"harm": ["She drank it and was hot and", "cross and threw the cup at me.", "Better now. - Hob"],
		"wrong": ["Agnes says they were Fever Bell.", "The fever went on two more days.", "- Hob"],
		"missed": ["We managed. - Hob"]},
	{"id": "agnes_comfrey", "who": "midwife", "pay": 4, "from_day": 14, "min_rep": 3, "seasons": ["spring", "summer"],
		"specimen": {"pick": ["knit", "knit2"], "good": "knit", "kind": "leaf", "n": 2},
		"text": ["Knitbone, for a poultice, from", "the ditch by the church. I'm in", "a hurry and my eyes aren't what", "they were. Is it knitbone? If", "not, keep it."],
		"good": ["The poultice drew the swelling", "down in a day. - Agnes"],
		"good_no": ["I went back with my spectacles.", "You were right. - Agnes"],
		"harm": ["The poultice raised blisters,", "and his heart fluttered all night.", "He's mending. Mind your eyes as", "well as mine. - Agnes"],
		"wrong": ["It was knitbone. I made do with", "a cold cloth. - Agnes"],
		"missed": ["I made do. - Agnes"]},
	{"id": "wil_mint", "who": "scribe", "pay": 3, "from_day": 16, "seasons": ["summer"],
		"specimen": {"pick": ["mint", "mint2"], "good": "mint", "kind": "sprig", "n": 2},
		"text": ["The steward's cook sent me for", "mint for the lamb, and I don't", "know one green thing from", "another. Is this brookmint? If", "not, keep it."],
		"good": ["The steward had the lamb twice.", "The cook is pleased with me,", "which is new. - Wil"],
		"good_no": ["The cook found some by the brook", "herself and boxed my ears.", "- Wil"],
		"harm": ["The steward said the sauce tasted", "of a hedge, and sent it back.", "- Wil"],
		"wrong": ["The cook says it was mint, and", "boxed my ears. - Wil"],
		"missed": ["The lamb went without. - Wil"]},
	{"id": "tam_sage", "who": "tall_young", "pay": 3, "from_day": 22, "seasons": ["autumn"],
		"specimen": {"pick": ["sage", "sage2"], "good": "sage", "kind": "sprig", "n": 2},
		"text": ["Moon Sage, for Bess, to help her", "sleep. I picked it on the hill.", "Is it the right one? If it isn't,", "burn it."],
		"good": ["She slept the night through.", "So did I. - Tam"],
		"good_no": ["I'll pick it nearer home. Thank", "you. - Tam"],
		"harm": ["She didn't sleep at all, and", "talked to her mother half the", "night. Her mother's been dead", "nine years. - Tam"],
		"wrong": ["Agnes says it was Moon Sage.", "- Tam"],
		"missed": ["Another long night. - Tam"]},
	# ---- wanting the thing itself, fresh, not a brew of it: hand it over
	{"id": "hob_broth", "who": "stout_miller", "pay": 4, "from_day": 18,
		"wants": {"species": "cap", "kinds": ["flower", "plant"]},
		"text": ["The wife's mother is poorly and", "wants mushroom broth. Meadow", "caps, mind, the pink-gilled sort,", "and fresh. One good one will do."],
		"good": ["Her mother had two bowls and", "asked who found the mushroom.", "- Hob"],
		"weak": ["It had gone a bit limp. The broth", "was thin. - Hob"],
		"harm": ["We were all sick in the night,", "the old lady worst. She's mending.", "Never again. - Hob"],
		"wrong": ["That wasn't a mushroom, was it?", "- Hob"],
		"missed": ["Broth without. - Hob"]},
	{"id": "pedlar_saffron", "who": "pedlar", "pay": 12, "from_day": 25, "seasons": ["summer", "autumn"],
		"wants": {"species": "crocus", "kinds": ["flower"]},
		"text": ["A saffron flower, fresh, threads", "and all, friend, to show a buyer", "on the coast. If it's the real", "thing, there's good coin in it."],
		"good": ["The buyer took it on the spot.", "I'll be back for more. - M."],
		"weak": ["Wilted on the road. He took it", "all the same, for less. - M."],
		"harm": ["The buyer knew a Naked Lady when", "he saw one, and so did his", "dog, which ate it. Both mending.", "- M."],
		"wrong": ["That's no saffron. - M."],
		"missed": ["Went without. - M."]},
	{"id": "agnes_leaves", "who": "midwife", "pay": 4, "from_day": 15, "min_rep": 2, "seasons": ["spring", "summer"],
		"wants": {"species": "knit", "kinds": ["leaf", "sprig", "plant"]},
		"text": ["A fresh knitbone leaf, for a", "poultice. The Cooper boy fell", "out of the loft. Quickly, if", "you have one growing."],
		"good": ["The swelling's down and the bone", "is knitting. - Agnes"],
		"weak": ["It was limp, but it did. - Agnes"],
		"harm": ["That was Foxbane. I knew it by", "the smell, and threw it out in", "time. Mind. - Agnes"],
		"wrong": ["That isn't knitbone. - Agnes"],
		"missed": ["I found some in the ditch. - Agnes"]},
	{"id": "jory_ramsons", "who": "thin_fisherman", "pay": 3, "from_day": 6, "seasons": ["spring"],
		"wants": {"species": "ramsons", "kinds": ["leaf", "sprig", "plant", "flower"]},
		"text": ["My wife wants Bear's Garlic for", "the pot, and I'm no judge of it.", "One good handful, fresh, and the", "real thing."],
		"good": ["The house smells of garlic and", "we're both happy. - Jory"],
		"weak": ["It had gone limp. Soup was", "thin. - Jory"],
		"harm": ["Both of us up all night with our", "hearts going. Mending now.", "- Jory"],
		"wrong": ["Whatever it was, it wasn't", "garlic. - Jory"],
		"missed": ["Soup without. - Jory"]},
	# ---- letters by the carrier, from further off
	{"id": "post_abbey", "who": "post", "pay": 10, "from_day": 5, "post": true,
		"text": ["From Sister Hild, infirmarian at", "the Abbey of St Bride:", "", "Our old brothers sleep badly in", "the cold dorter. A flask of", "something gentle for sleep, if", "you would. They are very old."],
		"accept": ["sleep", "soothing"], "mild": true, "pure": true,
		"good": ["Sister Hild writes: the dorter is", "quiet as a grave, in the best", "sense. Our thanks, and payment."],
		"weak": ["Sister Hild writes: some sleep,", "some don't. Payment enclosed."],
		"wrong": ["Sister Hild writes: no change.", "We will pray instead."],
		"strong": ["Sister Hild writes: Brother", "Cuthbert slept through matins", "and lauds. Gentler, next time."],
		"harm": ["Sister Hild writes: two of them", "were ill. We will not send again."],
		"missed": ["Sister Hild writes: having no", "answer, we asked in the town."]},
	{"id": "post_captain", "who": "post", "pay": 12, "from_day": 9, "post": true,
		"text": ["Captain Rowe, the Kittiwake,", "at the harbour:", "", "Bound north with a green crew", "who'll be sick as dogs the first", "week. Something to settle a", "stomach. It must keep a month."],
		"accept": ["soothing", "binding"], "keeps": true,
		"good": ["Captain Rowe writes from the", "north: not a man sick over the", "rail. Payment by the carrier."],
		"weak": ["Captain Rowe writes: half of", "them green, half not. Paid."],
		"wrong": ["Captain Rowe writes: sick as", "dogs, the lot."],
		"fresh": ["Captain Rowe writes: it went off", "before we cleared the headland."],
		"harm": ["Captain Rowe writes: worse than", "the sea. Never again."],
		"missed": ["Captain Rowe sailed without it.", "The carrier brought the word."]},
	{"id": "post_steward", "who": "post", "pay": 10, "from_day": 16, "post": true, "min_rep": 3,
		"text": ["From the Steward of the castle:", "", "My chancery clerks will work by", "candle until the audit is done.", "Something for clear heads. I", "hear you are to be trusted. No", "drowsiness, on any account."],
		"accept": ["clarity"], "avoid": ["sleep"],
		"good": ["The Steward writes: the audit", "balanced to a farthing. Paid."],
		"weak": ["The Steward writes: tolerable."],
		"wrong": ["The Steward writes: no effect", "whatsoever."],
		"crossed": ["The Steward writes: I found two", "clerks asleep on the rolls."],
		"harm": ["The Steward writes: my clerks were", "ill. You will hear from me."],
		"missed": ["The Steward writes: no reply.", "Noted."]},
	{"id": "post_apothecary", "tool": "hydrometer", "tool_note": ["He sends a hydrometer too, an old", "one, 'for a grower of saffron'.", "The carrier has hung it by", "your chimney."], "who": "post", "pay": 14, "from_day": 24, "post": true,
		"text": ["Master Gell, apothecary in the", "town, to the herbalist:", "", "I hear you grow saffron. Send a", "clear water of it, to gladden", "the heart: clean as rain, no", "colour in it. I pay well."],
		"accept": ["vigour"], "clear": true,
		"good": ["Master Gell writes: excellent.", "Better than the Lombards'. Paid,", "and he'll want more."],
		"weak": ["Master Gell writes: weak, but", "clean. Paid less gladly."],
		"wrong": ["Master Gell writes: whatever", "this is, it isn't saffron."],
		"cloudy": ["Master Gell writes: cloudy. I said", "clean. Returned, unpaid."],
		"harm": ["Master Gell writes: this is", "poison. I know my trade, and so", "should you."],
		"missed": ["Master Gell writes: I have found", "another supplier."]},
	{"id": "post_highfarm", "who": "post", "pay": 7, "from_day": 7, "post": true, "seasons": ["summer", "autumn"],
		"text": ["From the high farm, by the", "carrier's boy:", "", "Our sheepdog was bitten by an", "adder up on the fell. Her leg", "is swollen and hot. Something to", "bind it and draw the poison."],
		"accept": ["binding", "cleansing"], "pure": true,
		"good": ["From the high farm: she's up and", "herding again. Paid, with thanks."],
		"weak": ["From the high farm: she's limping", "but eating. Paid."],
		"wrong": ["From the high farm: no better."],
		"harm": ["From the high farm: she was worse.", "We'll not send again."],
		"missed": ["From the high farm: no answer.", "She's mending on her own, slowly."]},
	{"id": "post_vintner", "tool": "hydrometer", "tool_note": ["With the money, a hydrometer, of", "the kind we float in the must.", "The carrier has hung it by", "your chimney."], "who": "post", "pay": 11, "from_day": 33, "post": true, "seasons": ["autumn"],
		"text": ["From the vineyard at Corwen, in", "the bailiff's hand:", "", "The pickers are worn to the bone", "and half the slope still hangs.", "Something to keep them going", "till the last row is in."],
		"accept": ["vigour", "warming"],
		"good": ["From Corwen: the last row came in", "by lantern light, and they sang.", "Paid, with a flagon of the new."],
		"weak": ["From Corwen: most of it in.", "Paid."],
		"wrong": ["From Corwen: the grapes rotted on", "the high rows."],
		"harm": ["From Corwen: three of them laid", "low. We'll not send again."],
		"missed": ["From Corwen: no answer; we made", "do with ale."]},
	{"id": "post_holt", "who": "post", "pay": 8, "from_day": 49, "post": true, "seasons": ["winter"],
		"text": ["From the dame school at Holt:", "", "Half my children have chilblains;", "their fingers are too sore to", "hold a pen. Something warm and", "gentle to rub in. They are small."],
		"accept": ["warming", "binding"], "mild": true, "pure": true,
		"good": ["From Holt: forty fingers holding", "pens again. Paid, and a drawing", "of you from the smallest."],
		"weak": ["From Holt: a little easier.", "Paid."],
		"wrong": ["From Holt: no better."],
		"strong": ["From Holt: it burned their hands.", "Gentler, I said."],
		"harm": ["From Holt: two were poorly. Never", "again."],
		"missed": ["From Holt: no reply. We have", "mittens, at least."]},
	{"id": "wat_mushroom", "who": "shepherd", "pay": 6, "from_day": 34, "seasons": ["autumn"],
		"text": ["White mushrooms up by the river,", "and my boy bit one, raw, for a", "dare. He's grey and sweating.", "Something to get it out of him.", "Quick, please."],
		"accept": ["cleansing"], "pure": true,
		"good": ["Sick all night, and the better for", "it. Up by noon and sorry. - Wat"],
		"weak": ["He's weak but he's talking. - Wat"],
		"wrong": ["No better. Agnes is with him.", "- Wat"],
		"harm": ["Worse. Agnes sent for the doctor", "from town. - Wat"]},
	# ---- knocks after dark: these will not wait for morning
	{"id": "wat_lambing", "animal": true, "who": "shepherd", "pay": 5, "from_day": 6, "seasons": ["spring"], "dusk": true,
		"text": ["Sorry to knock so late. A ewe's", "been at it since noon and she's", "too weak to push now. Something", "to give her strength. Quick."],
		"accept": ["vigour", "warming"],
		"good": ["Twins, by lantern light, and the", "ewe up and licking them before", "I'd washed my hands. - Wat"],
		"weak": ["One lamb, and the ewe's", "resting. - Wat"],
		"wrong": ["No help. We pulled the lamb", "ourselves. - Wat"],
		"harm": ["She was worse for it. I sat up", "with her all night. - Wat"],
		"missed": ["Your lamp was out. We managed,", "the ewe and I, but it was a", "near thing. - Wat"]},
	{"id": "agnes_night", "who": "midwife", "pay": 9, "from_day": 12, "dusk": true, "min_rep": 1,
		"text": ["Agnes. A hard birth at the mill", "cottages, and the mother's", "flagging. Something to keep her", "strong, now. Nothing with harm", "in it."],
		"accept": ["vigour", "warming"], "pure": true,
		"good": ["A girl, just before dawn. Both", "of them sleeping now. You'll", "be asked to the christening.", "- Agnes"],
		"weak": ["A long night, but they're both", "with us. - Agnes"],
		"wrong": ["It did nothing. We came through", "on our own. - Agnes"],
		"harm": ["You put harm in it. I poured", "it in the hearth. - Agnes"],
		"missed": ["No answer at your door. We came", "through without you, only just.", "Answer it, next time. - Agnes"]},
	{"id": "jory_squall", "who": "thin_fisherman", "pay": 6, "from_day": 20, "seasons": ["autumn", "winter"], "dusk": true,
		"text": ["The boats are still out and a", "squall's coming up the river.", "My brother's out there. Something", "for the men when they come in,", "chilled to the bone."],
		"accept": ["warming"],
		"good": ["They came in blue and singing.", "Warm by the fire in an hour.", "- Jory"],
		"weak": ["Warmed them some. - Jory"],
		"wrong": ["Didn't touch the cold. - Jory"],
		"harm": ["Two of them sick on the quay.", "- Jory"],
		"missed": ["They came in blue with cold, and", "we'd nothing for them. All alive,", "thank God. - Jory"]},
]

const GOOD_STRENGTH := 0.32
const AGAIN_AFTER := 6
const HARM_BANE := 0.2
const PURE_BANE := 0.03
const MILD_MAX := 0.85

static var _by_id := {}

static func get_req(id: String) -> Dictionary:
	if _by_id.is_empty():
		for r in LIST:
			_by_id[r.id] = r
	return _by_id.get(id, {})

## An old save stored requests by their place in the list.
static func id_of(v) -> String:
	if v is int:
		return LIST[v].id if v >= 0 and v < LIST.size() else ""
	return str(v)

## How a bottle answers a request: "good", "weak", "wrong", "harm",
## "crossed" (something it asked you to leave out) or "strong" (too much).
static func judge(req: Dictionary, content: Dictionary) -> String:
	if content.is_empty():
		return "wrong"
	var bane: float = content.get("bane", 0.0)
	if bane >= HARM_BANE or (req.get("pure", false) and bane > PURE_BANE):
		return "harm"
	# spirit is no medicine for the very young or the very frail
	if req.get("pure", false) and content.get("spirit", 0.0) > 0.1:
		return "harm"
	var awake: Dictionary = content.get("awake", {})
	for v in req.get("avoid", []):
		if awake.get(v, 0.0) > 0.0:
			return "crossed"
	var best := 0.0
	for v in req.get("accept", []):
		best = maxf(best, awake.get(v, 0.0))
	if best <= 0.0:
		return "wrong"
	if req.get("mild", false) and best >= MILD_MAX:
		return "strong"
	if req.get("keeps", false) and not keeps(content):
		return "fresh"
	if req.get("sweet", false) and content.get("honey", 0.0) < 0.1:
		return "bitter"
	if req.get("clear", false) and not content.get("distilled", false):
		return "cloudy"
	return "good" if best >= GOOD_STRENGTH else "weak"

## Will it keep in a bag for weeks? Aged in the crock, or a tincture, or a syrup.
static func keeps(content: Dictionary) -> bool:
	return content.get("aged", 0.0) >= 3.0 or content.get("spirit", 0.0) >= 0.2 or content.get("honey", 0.0) >= 0.25

## A fine draught: strong, clean, and made of no more than two simples.
static func fine(req: Dictionary, content: Dictionary) -> bool:
	var awake: Dictionary = content.get("awake", {})
	var best := 0.0
	for v in req.get("accept", []):
		best = maxf(best, awake.get(v, 0.0))
	return best >= 0.6 and content.get("impurity", 0.0) < 0.1 and (content.get("herbs", []) as Array).size() <= 2

## Thick with scum or muck: it still works, but not as it should, and they say so.
const MURKY := 0.3
static func murky(content: Dictionary) -> bool:
	return content.get("impurity", 0.0) >= MURKY

const MURKY_PS := [
	["", "P.S. There was a grey scum on it.", "I strained it through a cloth."],
	["", "P.S. Muddy, it was. We let it", "settle and drank off the top."],
	["", "P.S. It had a skin on it like", "a pond. Did the work, mostly."],
]

## Sometimes the village knows what was in it, and says. It is always true.
static func postscript(verdict: String, herb: String, fine_: bool) -> Array:
	var out := []
	if fine_:
		out.append_array(["", "A fine clean draught, that."])
	if herb == "" or herb.begins_with("x") or not Genome.SPECIES.has(herb):
		return out
	var name: String = Genome.SPECIES[herb].label
	var r := randf()
	match verdict:
		"good", "weak", "strong":
			if r < 0.4:
				out.append_array(["", "P.S. %s, wasn't it?" % name, "My mother grew it."])
		"harm":
			if r < 0.7:
				out.append_array(["", "The doctor smelt it and said", "%s. He was very cross." % name])
		_:
			if r < 0.3:
				out.append_array(["", "P.S. It tasted of %s" % name, "and not much else."])
	return out

## The note that comes back for a verdict.
static func note(req: Dictionary, verdict: String) -> Array:
	if req.has(verdict):
		return req[verdict]
	return req.get("wrong", [])

const REP := {"good": 2, "weak": 1, "wrong": -1, "harm": -3, "crossed": -2, "strong": 0, "fresh": -1, "bitter": -1, "cloudy": 0, "missed": -1}

## Which request comes to the door next. Threads that have come due first,
## then the next thing in the village's own order, then old troubles again.
static func next(done: Dictionary, done_day: Dictionary, day: int, skip: Array, rep := 99, season := "", dusk := false, post := false) -> String:
	var fresh := []
	for r in LIST:
		if done.has(r.id) or r.id in skip:
			continue
		# knocks after dark only come after dark, and never by day; letters only by post
		if bool(r.get("dusk", false)) != dusk or bool(r.get("post", false)) != post:
			continue
		if day < r.get("from_day", 0) or rep < r.get("min_rep", -99):
			continue
		if r.has("seasons") and season != "" and not (season in r.seasons):
			continue
		if r.has("after"):
			var a: Array = r.after
			if not done.has(a[0]) or not (done[a[0]] in a[1]):
				continue
			if day < int(done_day.get(a[0], 0)) + int(r.get("wait", 1)):
				continue
			return r.id
		fresh.append(r)
	if not fresh.is_empty():
		# the earliest-due first, then in the village's own order
		var best: Dictionary = fresh[0]
		for r in fresh:
			if int(r.get("from_day", 0)) < int(best.get("from_day", 0)):
				best = r
		return best.id
	if dusk or post:
		return ""
	var again := []
	for r in LIST:
		if r.get("again", false) and not (r.id in skip) and not r.get("dusk", false) and not r.get("post", false):
			if r.has("seasons") and season != "" and not (season in r.seasons):
				continue
			# nobody comes back with the same trouble within the week
			if day - int(done_day.get(r.id, -99)) < AGAIN_AFTER or day < r.get("from_day", 0):
				continue
			again.append(r.id)
			# the troubles of the season come round more often than the rest
			if r.has("seasons"):
				again.append(r.id)
	if again.is_empty():
		return ""
	return again[randi() % again.size()]