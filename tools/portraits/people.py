# name -> (description for the prompt, light source)
STYLE = ("linocut print, hand-carved, two colours only: dark brown-black ink on cream paper, bold gouged lines, "
         "strong solid black areas, visible carving marks, no grey tones, no gradients, no text")
TEMPLATE = (
 "A portrait card for a game, as a {style}. "
 "Subject: {who} "
 "Composition: head and shoulders only, three-quarter view, the head large (about half the width of the picture), seen from inside the house through the square opening of a door hatch at night in falling snow: the rough wooden frame of the hatch, carved with wood grain, runs along the top and down both sides of the picture, as in the first reference; "
 "the person is "
 "lit from below by {light}, so the light catches the chin, cheeks and brow as bare cream paper and the rest falls into solid black. "
 "Background: plain solid dark night, almost all black ink, with a few carved white snowflakes. "
 "Medieval fourteenth-century English village dress, nothing modern. "
 "The face must have character and feeling, not prettiness: a real, particular, plain person. "
 "No text, no lettering, no border, no frame, no signature, no blank paper margin around the print: the hatch frame and the dark night run right to the edges of the image. "
 "Style again: {style}.{refnote}"
)
REFNOTE_FIRST = (" The attached reference is a linocut print in the game's style: copy its bold carving, its solid ink areas and its carved line texture, "
                 "but use ONE ink only, dark brown-black (not blue), no orange, no grey-blue mid tone, and no border.")
REFNOTE_SET = (" The attached reference images show the style: the first is another portrait card from the SAME set (match its ink colour, line weight, carving marks, "
               "scale of the head, snowflakes and dark background exactly, but draw a completely different person); the second is a linocut landscape in the game's style "
               "(copy its carving only; do not use its blue, orange or grey-blue, and no border). Strictly one ink: no tan, no orange, no brown wash on skin or cloth; every lit area is bare cream paper.")
PEOPLE = {
 'tobin': ("Tobin, the miller's boy, twelve years old, thin, wearing a soft cloth cap and a rough wool tunic, flour-pale; his jaw set, determined and scared, eyes wide.", "a lantern he holds low"),
 'hob': ("Hob, a shepherd, forty, weathered and lined, a short beard, a wool hood up over his head, a shepherd's crook held against his shoulder; a gentle, worried face.", "a lantern he holds low"),
 'agnes': ("Agnes, a weaver's wife in her thirties, a hooded shawl pulled close, her face half turned away from the light, the shadow of a bruise on one cheekbone; ashamed, guarded, tired eyes looking down.", "warm light spilling from the open door hatch"),
 'wat': ("Old Wat, an old soldier, grey with pain, hollow cheeks, a long old scar down one cheek, bare-headed with thin wispy hair, a worn padded jack, leaning forward toward us; teeth set against pain.", "warm light spilling from the open door hatch"),
 'pedlar': ("a travelling pedlar in his fifties, a wide-brimmed felt hat with snow on the brim, heavy pack straps over both shoulders, a walking staff in one hand; a sly, tired, weather-beaten face with a sideways look.", "a lantern hung from his staff"),
 'wenna': ("Wenna, a lady's maid in her twenties, a neat white linen coif and veil, a good plain cloak; a careful, composed face that gives nothing away, with clever watchful eyes.", "a small lantern she holds low"),
 'anselm': ("Brother Anselm, a friar of forty in a rough wool habit with the cowl up, a round soft face, a tonsure's edge showing; frightened eyes, mouth a little open.", "a lantern he holds low"),
 'nessa': ("Nessa, a girl of nine, bare-headed with untidy tangled hair with snow in it, a patched wool dress, holding one brown hen's egg carefully in both hands in front of her chest; a serious, solemn face looking up.", "warm light spilling from the open door hatch"),
 'jory': ("Jory, a weaver, a big heavy man, drunk and grieving, bare-headed with wet dishevelled hair, an unshaven slack face, red-rimmed eyes, his tunic open at the neck, a small hatchet held low in one hand at the bottom edge of the picture; lost rather than menacing.", "warm light spilling from the open door hatch"),
 'agnes_child': ("a girl of ten, thin, a wool shawl over her head held shut under her chin with one hand; a grave, still face, old beyond her years, steady dark eyes.", "warm light spilling from the open door hatch"),
 'maud_ghost': ("the baron's son, a young nobleman of twenty, a fine soft hat with a jewel or feather, a fur-trimmed cloak and embroidered collar; sleepless and haunted, dark hollows under staring eyes, unshaven.", "a lantern he holds low"),
 'isolde': ("Lady Isolde, a young noblewoman, a fine hood and a veil drawn across the lower half of her face so only the eyes and brow show, a rich cloak with a clasp; proud, unhappy eyes.", "a small lantern she holds low"),
 'manor_steward': ("the manor's steward, in his fifties, a neat cap-like hat and a heavy fur collar, a chain of office, clean-shaven and lean; polite and dangerous, a thin smile, cold eyes.", "a lantern held by someone out of sight"),
 'bet_widow': ("Bet, a cowherd's widow in her thirties, a plain linen veil and wimple, a worn wool cloak, a wicker basket on her arm at the bottom edge; a worn face with a steady, level gaze.", "warm light spilling from the open door hatch"),
 'charcoal': ("a charcoal-burner from the wood, a lean man with his face smudged and streaked with soot, a ragged hood, a bundle of sticks tied on his shoulder; wary of the village, eyes watchful and sidelong.", "warm light spilling from the open door hatch"),
 'bailiff': ("the village bailiff, in his forties, broad and heavy-shouldered, a felt hat, a thick cloak with a brooch; a hard square face that tonight is undone by fear for his child: brows drawn up, mouth unsteady.", "a lantern he holds low"),
 'ellen': ("Ellen Wray, an old woman of eighty, deeply wrinkled, a wool hood, a hazel walking stick with a carved handle held up in a knotted hand beside her; sharp, humorous, bright eyes and a wry half smile.", "warm light spilling from the open door hatch"),
 'priest': ("the village priest, middle-aged, tired and decent, bare-headed with a tonsure (shaved crown ringed with hair), a plain dark cassock and cloak, holding a lantern up beside his face in one hand; kind worn eyes.", "the lantern he holds up beside his face"),
}
def prompt(name, first=False, extra=""):
    who, light = PEOPLE[name]
    return TEMPLATE.format(style=STYLE, who=who, light=light, refnote=(REFNOTE_FIRST if first else REFNOTE_SET)) + extra
