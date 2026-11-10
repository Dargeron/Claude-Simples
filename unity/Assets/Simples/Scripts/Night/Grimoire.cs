using UnityEngine;
using UnityEngine.InputSystem;
using Simples.Alchemy;

namespace Simples
{
	/// E.W.'s book on the lectern: how a potion is made, three recipes given
	/// outright, three hidden in rhymes, and what she knew or had heard of where
	/// each potion of the eight minor houses lies. Three of its squares are one off
	/// (Levitation, Night Vision, Growth): "half of what is in it is true". Incense
	/// burned on a wrong square still finds the right one next to it.
	/// The recipes and squares it gives are listed again in tools/alchemy/check_grimoire.py,
	/// which checks them against the data: change the two together.
	/// The lectern stands at its marker with +z toward the reader.
	public class Grimoire : Workplace
	{
		public Material ink;
		int spread;
		public int Spread => spread;

		public static readonly string[] Pages =
		{
			// 0
			"<b>The Book of E. W.</b>\n\n" +
			"<i>being what I was taught, what I found, and what I only heard</i>\n\n\n" +
			"Read it with one eyebrow up. I have marked nothing as false, because when I wrote it down I believed all of it.",
			// 1
			"<b>The craft, in short</b>\n\n" +
			"1. <i>Cut</i> a plant at the bench: its root, its berry, its flower, its seed.\n" +
			"2. <i>Work</i> it at one of the six stations. It comes off as an Ingredient: a brass token stamped with its square, on the Table's tray.\n" +
			"3. <i>Lay</i> three tokens on the Table's map. Their middle is the potion's square.\n" +
			"4. <i>Brew</i> the three in the cauldron: heat, add, set.\n" +
			"5. <i>Give</i> the bottle through the hatch, or keep it.\n" +
			"6. <i>Tend</i> the bench, and snuff the candle.\n\n" +
			"Every try at a station and every brew burns a notch of the night candle. Talking, cutting, reading and planning burn nothing.",
			// 2
			"<b>Of the bench</b>\n\n" +
			"A plant gives as many cuttings a night as it has strength. Kept to its liking and not cut bare, it grows stronger by morning; parched, drowned or stripped, it weakens.\n\n" +
			"<i>Dry</i>: Mandrake, Yarrow, Henbane, Rue; they bear a drought, but drown. <i>Wet</i>: Fern, Wolfsbane; they cannot drown, but parch in two dry days. The rest between, and suffer either way.\n\n" +
			"Pale soil is dry; black is wet. A thirsty plant hangs its leaves, a drowning one yellows. At its full strength, kept well, a plant sets seed in its saucer. Sow it in an empty pot and keep it damp: it comes up at dawn, and bears the dawn after.\n\nThe ash from the furnace is food: stir a pinch into the can when you fill it. Greenfly come to a weak plant and walk to the next; pick them off by hand.",
			// 3
			"<b>Of plants and paths</b>\n\n" +
			"Every plant holds the four elements in some measure: Fire, Water, Air, Earth. Cut one, and you will feel which run strong in it.\n\n" +
			"A path keeps two of the four and burns off the rest.\n" +
			"<i>Calcination</i>, in the little furnace by the hearth, keeps Fire and Earth.\n" +
			"<i>Fermentation</i>, in the crock by the fire: Fire and Air.\n" +
			"<i>Distillation</i>, in the still on the east bench: Water and Air.\n" +
			"<i>Trituration</i>, in the mortar on the west table: Water and Earth.\n" +
			"<i>Decoction</i>, in the pot over the brazier, sets Fire against Water; <i>Sublimation</i>, in the aludel by the still, Air against Earth. Those two put a thing dead on one of the Table's two axes.",
			// 4
			"<b>Of the Table</b>\n\n" +
			"What comes off a path is an Ingredient. Its brass token is stamped with its own square, and that never changes.\n\n" +
			"Three Ingredients make a potion, and the potion lies at the middle of the three: where the silk threads cross. Set the tokens down. Halve two sides with the compass. Tie each far token to the nail opposite.\n\n" +
			"Most squares hold nothing. A brew that lands on nothing is wasted, and so is the night.",
			// 5
			"<b>Of proofs and incense</b>\n\n" +
			"Whatever you have once made leaves a tin proof in the Table's drawer. Lay proofs out to try a brew for nothing, before you spend a leaf.\n\n" +
			"To learn what a square holds without brewing, burn a cone of incense on it. If anything lies in that square or the eight around it, the smoke gathers over the place. If not, it thins away, and you may cross off all nine.\n\n" +
			"No two potions lie side by side. Round each there is a ring of empty squares.",
			// 6
			"<b>Three I give you outright</b>\n\n" +
			"<i>Sleep.</i> Mandrake distilled, belladonna distilled, vervain fermented.\n\n" +
			"<i>Healing.</i> Mandrake distilled, mandrake decocted, belladonna ground wet.\n\n" +
			"<i>Boldness.</i> Wolfsbane calcined, yarrow fermented, fern fermented.\n\n" +
			"I learned these at my teacher's elbow and they have not failed me. The rest you must find, as I did.",
			// 7
			"<b>My teacher's three rhymes</b>\n\n" +
			"She would never say what they made.\n\n" +
			"<i>Three rotted warm: wolfsbane, vervain, yarrow.\nWho drinks it walks the lane, and none can follow.</i>\n\n" +
			"<i>Three through the still: mandrake, nightshade, fern.\nWho wears it, every head must turn.</i>\n\n" +
			"<i>Three ground wet: mandrake, nightshade, vervain.\nGive it once, and never again.</i>\n\n" +
			"(Nightshade is belladonna.)",
			// 8
			"<b>The house of Fire</b>\n<i>flame, feeling, spirit  ·  K to O, rows 16 to 20</i>\n\n" +
			"<i>Burning</i> lies straight up the hearth-column, M, on Fire's last row before Destruction.\n\n" +
			"<i>Boldness</i> I gave you. Mark where it falls: the other two are near it.\n\n" +
			"<i>Exorcism</i> is the mirror of Boldness across the hearth-column. My teacher called the pair the two candlesticks.",
			// 9
			"<b>The house of Water</b>\n<i>life, luck, magic itself  ·  K to O, rows 6 to 10</i>\n\n" +
			"<i>Healing</i> I gave you.\n\n" +
			"<i>Luck</i> is on Healing's row, as far the other side of the hearth-column. Few brews reach it.\n\n" +
			"<i>Cleansing</i> sits in the hearth-column itself, three rows above them. Half of what a beginner brews lands there.",
			// 10
			"<b>The house of Air</b>\n<i>motion, words, the mind  ·  P to T, rows 11 to 15</i>\n\n" +
			"<i>Levitation:</i> column S, the thirteenth row, or so I wrote at the time.\n\n" +
			"<i>Truth:</i> Air's far low corner, hard against Wordcraft: T, the eleventh.\n\n" +
			"<i>Forgetting:</i> on Truth's row, two columns nearer the centre. A great many brews fall there. You will find it by accident if not by design.",
			// 11
			"<b>The house of Earth</b>\n<i>matter, protection, the body  ·  F to J, rows 11 to 15</i>\n\n" +
			"<i>Strength:</i> H, the eleventh. Mandrake three ways will do it (the furnace, the still, the cold lid) if you have three roots.\n\n" +
			"<i>Protection:</i> the same row, two columns further out, against Warding's wall.\n\n" +
			"<i>Petrification:</i> G, three rows up from those. My teacher kept a stone mouse on her sill that had been a mouse.",
			// 12
			"<b>The house of Spark</b>\n<i>where Earth meets Fire: joining, melting, waking</i>\n\n" +
			"<i>Gluing:</i> I, the sixteenth, one step out from the corner nearest the centre.\n\n" +
			"<i>Melting:</i> three calcined: nightshade, wolfsbane, yarrow.\n\n" +
			"<i>Animation:</i> the same three, with mandrake in the nightshade's place. I made a broom walk once. It would not stop.",
			// 13
			"<b>The house of Light</b>\n<i>where Fire meets Air: seeing and hiding</i>\n\n" +
			"<i>Night Vision:</i> near the corner by the centre: Q, the sixteenth, if my notes are right. Easy to hit.\n\n" +
			"<i>Invisibility:</i> see the first rhyme.\n\n" +
			"<i>Silence:</i> far out toward Stormcalling: S, the nineteenth, so I was told. I never once landed a brew there with the plants of this house. It wants a seed I never had.",
			// 14
			"<b>The house of Mist</b>\n<i>where Air meets Water: sleep, charm, visions</i>\n\n" +
			"<i>Sleep</i> I gave you.\n\n" +
			"<i>Charm:</i> see the second rhyme.\n\n" +
			"<i>Visions:</i> on Sleep's row, three columns out, at the house's far wall. Fern twice and nightshade once: two by the still and one under the cold lid. I forget which went which way.",
			// 15
			"<b>The house of Garden</b>\n<i>where Water meets Earth: plants and beasts</i>\n\n" +
			"<i>Growth:</i> J, the tenth, in the corner by the centre, as I remember it.\n\n" +
			"<i>Animal Speech:</i> G, the ninth. Mandrake calcined, distilled and ground wet will do it.\n\n" +
			"<i>Poison:</i> see the third rhyme. Keep it on a high shelf.",
			// 16
			"<b>Of the great houses</b>\n\n" +
			"Beyond the eight houses lie sixteen greater ones. I have set foot in five.\n\n" +
			"<i>Youth</i> lies just under Garden's floor: I, the fifth. Mandrake by the still and by the mortar, with nightshade ground wet. I took it once. I do not recommend a second childhood.\n\n" +
			"<i>Explosion:</i> K, the twenty-first: straight up from Exorcism, just over the wall into Destruction. Do not brew it indoors.",
			// 17
			"<i>Tongues</i>, <i>Conjuring</i>, <i>Fireproof</i>: each lies a step or two past the outer wall of Air, of Spark, of Earth. Burn incense along the walls.\n\n" +
			"The rest want an Ingredient of double strength. There is an instrument for that. I never owned one.\n\n\n" +
			"<i>What you find, mark. What you are told, doubt. What you give them, remember: they will.</i>",
		};

		protected override Vector3 ViewEye => transform.TransformPoint(new Vector3(0f, 1.5f, 0.75f));
		protected override Vector3 ViewAt => transform.TransformPoint(new Vector3(0f, 1.05f, 0f));
		protected override float ViewFov => 46f;
		protected override string Verb => "read";

		void Start()
		{
			title = "E.W.'s book";
			reach = 2.6f;
			var w = transform.localToWorldMatrix;
			var k = new MeshKit(w).Paint(MeshKit.Ink(0.3f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.up);
			k.Box(new Vector3(0, 0.5f, -0.05f), new Vector3(0.1f, 1.0f, 0.1f));
			k.Box(new Vector3(0, 0.03f, -0.05f), new Vector3(0.5f, 0.06f, 0.42f));
			k.Paint(MeshKit.Ink(0.4f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.right);
			var tilt = Quaternion.Euler(-32f, 0f, 0f);       // the desk slopes down toward the reader
			Vector3 top = new Vector3(0, 1.04f, 0f);
			k.Box(top, new Vector3(0.62f, 0.035f, 0.46f), tilt);
			k.Box(top + tilt * new Vector3(0, 0.03f, 0.22f), new Vector3(0.62f, 0.05f, 0.03f), tilt);
			k.Make("Lectern", transform, ink);
			// the book, open: two blocks of pages on a dark cover
			var b = new MeshKit(w).Paint(MeshKit.Ink(0.14f, MeshKit.Cloth), MeshKit.Uv.Lines, Vector3.right);
			b.Box(top + tilt * new Vector3(0, 0.024f, 0.02f), new Vector3(0.5f, 0.012f, 0.34f), tilt);
			b.Paint(MeshKit.Ink(0.95f, 14), MeshKit.Uv.Lines, Vector3.right);
			foreach (int sx in new[] { -1, 1 })
				b.Box(top + tilt * new Vector3(sx * 0.12f, 0.042f, 0.02f), new Vector3(0.225f, 0.026f, 0.31f), tilt * Quaternion.Euler(0, 0, -sx * 4f));
			b.Make("Book", transform, ink);
			var c = gameObject.AddComponent<BoxCollider>();
			c.center = new Vector3(0, 0.6f, 0);
			c.size = new Vector3(0.66f, 1.3f, 0.5f);
		}

		protected override void OnEnter() { Sfx.Play("page", 0.6f); }

		void Turn(int by)
		{
			int last = (Pages.Length - 1) / 2;
			int to = Mathf.Clamp(spread + by, 0, last);
			if (to != spread)
			{
				spread = to;
				Sfx.Play("page", 0.6f);
			}
		}

		protected override void ActiveUpdate()
		{
			var kb = Keyboard.current;
			if (kb == null)
				return;
			if (kb.rightArrowKey.wasPressedThisFrame || kb.dKey.wasPressedThisFrame) Turn(1);
			if (kb.leftArrowKey.wasPressedThisFrame || kb.aKey.wasPressedThisFrame) Turn(-1);
		}

		protected override void ActiveGUI()
		{
			float u = Ui.U;
			float pw = Mathf.Min(Screen.width * 0.42f, u * 21f), ph = Screen.height - u * 5.2f;
			float x0 = Screen.width * 0.5f - pw - u * 0.15f, y0 = u * 1.2f;
			for (int side = 0; side < 2; side++)
			{
				int page = spread * 2 + side;
				var r = new Rect(x0 + side * (pw + u * 0.3f), y0, pw, ph);
				Panel(r);
				if (page < Pages.Length)
					GUI.Label(new Rect(r.x + u * 1.4f, r.y + u * 1.3f, r.width - u * 2.8f, r.height - u * 3.2f), Pages[page], Ui.note);
				GUI.Label(new Rect(r.x, r.yMax - u * 1.7f, r.width, u * 1.2f), page < Pages.Length ? (page + 1).ToString() : "", Ui.smallCentre);
			}
			float by = y0 + ph + u * 0.5f;
			GUI.enabled = spread > 0;
			if (Button(new Rect(x0, by, u * 6f, u * 1.6f), "Turn back"))
				Turn(-1);
			GUI.enabled = spread < (Pages.Length - 1) / 2;
			if (Button(new Rect(x0 + u * 6.4f, by, u * 6f, u * 1.6f), "Turn on"))
				Turn(1);
			GUI.enabled = true;
		}
	}
}
