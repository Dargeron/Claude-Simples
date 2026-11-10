using System.Collections.Generic;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.EnhancedTouch;
using Finger = UnityEngine.InputSystem.EnhancedTouch.Touch;

namespace Simples.Alchemy
{
	/// The great cauldron (docs/MINIGAMES.md): the three tokens on the Alchemy
	/// Table's map become a potion in three phases.
	///   Raising: pump the bellows until the bubbles reach the potion's heat
	///     (Fire potions a fierce boil, Water potions barely a shiver).
	///   Adding: drop the three Ingredients in, one at a time, each while the
	///     brew is in its heat band.
	///   Setting: a brass mirror shows the brew's point drifting near its square;
	///     bellows push it toward Fire, water toward Water, the whisk toward Air,
	///     salt toward Earth. Hold it on its square, above all at the end.
	/// Quality q weighs the three; success with chance q, a neighbouring (unknown)
	/// potion with chance min(0.1, 1 - q), else a useless brew.
	public class CauldronGame : Workplace
	{
		public Brew brew;
		public Material ink, metal, living;
		/// Where finished bottles stand: the first place and the step to the next.
		public Vector3 shelfStart, shelfStep;

		enum Stage { Ready, Raising, Adding, Setting, Done }
		Stage stage;
		float stageTime;
		readonly List<Ingredient> three = new List<Ingredient>();
		Vector2 aim, point, drift;
		Vector2Int square;
		AlchemyData.Region region;
		AlchemyData.Potion potion;
		float heat = 0.25f, want, band, inBandFor, raiseQ, setIn, setAll, lastAdd;
		int added, addedGood;
		string result;
		bool bot;
		readonly Dictionary<string, Rect> pads = new Dictionary<string, Rect>();
		static readonly Color Calm = new Color(0.38f, 0.5f, 0.42f);

		const float SetFor = 10f;

		protected override Vector3 ViewAt => transform.position + new Vector3(0f, -0.05f, 0f);
		protected override Vector3 ViewEye => transform.position + new Vector3(0f, 0.95f, 0.8f);
		protected override float ViewFov => 52f;

		// for the input probe, which plays by reading the gauges and the mirror as a player would
		public void Light() => Begin();
		public string Phase => stage.ToString();
		public float Heat => heat;
		public float Want => want;
		public float Band => band;
		public Vector2 Off => point - AlchemyData.SquareCentre(square);

		/// For the tests: the dice always fall the brewer's way.
		public static bool SureHand;

		public bool Finished => stage == Stage.Done;
		public bool Setting => stage == Stage.Setting;
		public string Result => result;

		void Start()
		{
			title = "the cauldron";
			reach = 3f;
			var c = gameObject.AddComponent<BoxCollider>();
			c.center = new Vector3(0, -0.3f, 0);
			c.size = new Vector3(1.2f, 0.75f, 1.2f);
			// the brass mirror on an arm from the chain, tilted toward the player
			var w = transform.localToWorldMatrix;
			var arm = new MeshKit(w).Paint(MeshKit.Ink(0.1f, MeshKit.Iron), MeshKit.Uv.Lines, Vector3.up);
			arm.Rod(new Vector3(0f, 0.9f, 0f), new Vector3(0.5f, 0.72f, -0.45f), 0.012f, 5);
			arm.Make("Mirror arm", transform, ink);
			var m = new MeshKit(Matrix4x4.identity).Paint(new Color(0.78f, 0.6f, 0.3f), MeshKit.Uv.None);
			var tilt = Quaternion.Euler(62f, 0f, 0f);
			m.Cylinder(new Vector3(0.5f, 0.62f, -0.5f), 0.11f, 0.012f, 28, -1f, true, tilt);
			m.Make("Brass mirror", transform, metal);
			brew.colour = Calm;
			brew.heat = heat;
			Bottles.Init(shelfStart, shelfStep, ink, living);
		}

		protected override void OnEnter()
		{
			if (stage == Stage.Done)
				stage = Stage.Ready;
		}

		protected override void OnExit()
		{
			if (stage == Stage.Raising || stage == Stage.Adding || stage == Stage.Setting)
			{
				// walking away spoils the brew
				stage = Stage.Ready;
				brew.colour = Calm;
				Pouch.News("The brew was left to itself and spoiled.");
			}
		}

		/// The three tokens on the Table's map, if there are exactly three.
		List<AlchemyTable.Token> OnMap()
		{
			var t = AlchemyTable.Instance;
			return t == null ? new List<AlchemyTable.Token>() : t.tokens.FindAll(x => x.onPlate && !x.proof);
		}

		/// For the test demo: brew the three on the map, playing as a perfect hand.
		public void BrewAsBot()
		{
			bot = true;
			Begin();
		}

		void Begin()
		{
			var on = OnMap();
			if (on.Count != 3 || Bottles.Full || !Game.Burn(Rules.BrewCost))
				return;
			AlchemyTable.Instance.ClearProofs();
			Sfx.Play("whoosh", 0.5f);
			three.Clear();
			aim = Vector2.zero;
			foreach (var t in on)
			{
				three.Add(t.ing);
				aim += t.ing.Point;
				AlchemyTable.Instance.Remove(t);
			}
			AlchemyTable.Instance.ClearConstruction();
			aim /= 3f;
			square = AlchemyData.SquareOf(aim);
			region = AlchemyData.RegionOf(square);
			potion = AlchemyData.PotionAt(square);
			want = 0.5f + 0.36f * Mathf.Clamp(aim.y / 12.5f, -1f, 1f);
			int ring = region != null ? region.ring : 0;
			band = ring >= 2 ? 0.065f : 0.085f;
			// the point drifts outward and a little round, harder in the outer ring
			Vector2 outward = aim.sqrMagnitude > 0.01f ? aim.normalized : Vector2.up;
			drift = (outward * 0.7f + new Vector2(-outward.y, outward.x) * (Random.value < 0.5f ? 0.5f : -0.5f)).normalized * (ring >= 2 ? 0.6f : 0.4f);
			inBandFor = raiseQ = setIn = setAll = 0f;
			added = addedGood = 0;
			lastAdd = -9f;
			brew.colour = Calm;
			Go(Stage.Raising);
		}

		void Go(Stage s)
		{
			stage = s;
			stageTime = 0f;
			if (s == Stage.Setting)
				point = AlchemyData.SquareCentre(square) + Random.insideUnitCircle * 0.35f;
		}

		bool Held(string pad, Key k1, Key k2 = Key.None)
		{
			var kb = Keyboard.current;
			if (kb != null && ((k1 != Key.None && kb[k1].isPressed) || (k2 != Key.None && kb[k2].isPressed)))
				return true;
			if (!pads.TryGetValue(pad, out var r))
				return false;
			var mouse = Mouse.current;
			if (mouse != null && mouse.leftButton.isPressed && r.Contains(Gui(mouse.position.ReadValue())))
				return true;
			foreach (var t in Finger.activeTouches)
				if (r.Contains(Gui(t.screenPosition)))
					return true;
			return false;
		}

		static Vector2 Gui(Vector2 screen) => new Vector2(screen.x, Screen.height - screen.y);

		bool InBand => Mathf.Abs(heat - want) <= band;

		protected override void ActiveUpdate()
		{
			if (stage == Stage.Ready || stage == Stage.Done)
				return;
			stageTime += Time.deltaTime;
			bool bellows, add = false, water = false, whisk = false, salt = false;
			if (bot)
			{
				bellows = heat < want;
				if (stage == Stage.Adding)
					add = Mathf.Abs(heat - want) < band * 0.5f && stageTime - lastAdd > 0.8f;
				if (stage == Stage.Setting)
				{
					Vector2 d = AlchemyData.SquareCentre(square) - point;
					bellows = d.y > 0.12f;
					water = d.y < -0.12f;
					whisk = d.x > 0.12f;
					salt = d.x < -0.12f;
				}
			}
			else
			{
				bellows = Held("bellows", Key.Space, Key.UpArrow) || (stage == Stage.Setting && Held("bellows", Key.W));
				// while raising and adding, holding the button anywhere off the panels works the bellows too
				var mouse = Mouse.current;
				if (stage != Stage.Setting && mouse != null && mouse.leftButton.isPressed && !OverGui(mouse.position.ReadValue()))
					bellows = true;
				var kb = Keyboard.current;
				add = kb != null && (kb.enterKey.wasPressedThisFrame || kb.eKey.wasPressedThisFrame);
				water = Held("water", Key.DownArrow, Key.S);
				whisk = Held("whisk", Key.RightArrow, Key.D);
				salt = Held("salt", Key.LeftArrow, Key.A);
			}
			if (addClicked) { add = true; addClicked = false; }

			if (stage != Stage.Setting)
			{
				// the fire: the bellows wake it, left alone it dies down
				heat = Mathf.Clamp01(heat + (bellows ? 0.32f : -0.11f) * Time.deltaTime);
				brew.heat = heat;
			}
			if (stage == Stage.Raising)
			{
				inBandFor = InBand ? inBandFor + Time.deltaTime : 0f;
				if (inBandFor >= 1.5f)
				{
					raiseQ = Mathf.Clamp01(1f - Mathf.Max(0f, stageTime - 6f) / 10f);
					Go(Stage.Adding);
				}
				else if (stageTime > 16f)
				{
					raiseQ = 0f;
					Go(Stage.Adding);
				}
			}
			else if (stage == Stage.Adding)
			{
				if (add && stageTime - lastAdd > 0.4f)
				{
					lastAdd = stageTime;
					if (InBand) addedGood++;
					added++;
					Sfx.At("plop", transform.position, 0.8f);
					heat = Mathf.Max(0f, heat - 0.05f);
					// each Ingredient tints the brew a step toward the potion's colour
					brew.colour = Color.Lerp(Calm, AlchemyData.BranchColour(region), added / 3f);
					if (added >= 3)
						Go(Stage.Setting);
				}
			}
			else if (stage == Stage.Setting)
			{
				float wobble = Mathf.Sin(stageTime * 1.3f) * 0.25f;
				Vector2 push = Vector2.zero;
				if (bellows) push.y += 1f;
				if (water) push.y -= 1f;
				if (whisk) push.x += 1f;
				if (salt) push.x -= 1f;
				Vector2 d = drift + new Vector2(-drift.y, drift.x) * wobble;
				point += (d + push * 1.1f) * Time.deltaTime;
				brew.heat = Mathf.Clamp01(want + (bellows ? 0.15f : 0f) - (water ? 0.15f : 0f));
				float weight = stageTime > SetFor - 4f ? 2f : 1f;
				setAll += weight * Time.deltaTime;
				if (AlchemyData.SquareOf(point) == square)
					setIn += weight * Time.deltaTime;
				if (stageTime >= SetFor)
					Finish();
			}
		}

		bool addClicked;

		void Finish()
		{
			float addQ = addedGood / 3f;
			float setQ = setAll > 0 ? setIn / setAll : 0f;
			float q = 0.2f * raiseQ + 0.3f * addQ + 0.5f * setQ;
			string how = "Raising " + Pct(raiseQ) + ", adding " + addedGood + " of 3 in the heat, setting " + Pct(setQ) + ": quality " + Pct(q) + ".";
			string where = AlchemyData.SquareName(square) + (region != null ? ", " + region.name : "");
			bot = false;
			stage = Stage.Done;
			float r = SureHand ? 0f : Random.value;
			if (potion == null)
			{
				// nothing lives on this square. A careless brew may still slip onto a neighbour that holds
				// something: the only way an unknown potion is ever made.
				var beside = Neighbours();
				if (r >= q && beside.Count > 0)
				{
					Bottles.Add(beside[Random.Range(0, beside.Count)].name, true);
					result = "Nothing lives at " + where + ", but the brew slipped off its square as it set, and something took form. An unknown potion.\n" + how;
					Pouch.News("An unknown potion stands on the dresser.");
					return;
				}
				result = (region != null && region.ring == 0 ? "Nothing takes form: too little magic at " : "A useless brew: nothing lives at ") + where + ".\n" + how;
				brew.colour = new Color(0.4f, 0.36f, 0.3f);
				Sfx.Play("fizz", 0.6f);
				return;
			}
			if (r < q)
			{
				bool perfect = q >= 0.97f;
				AlchemyTable.Instance.MarkFound(square);
				Bottles.Add(potion.name, false);
				result = (perfect ? "A perfect brew: " : "") + potion.name + ".\n" + potion.effect + "\n(" + where + ")\n" + how;
				Pouch.News("A bottle of " + potion.name + " stands on the dresser.");
			}
			else
			{
				result = "The brew went muddy: useless.\n" + how;
				brew.colour = new Color(0.4f, 0.36f, 0.3f);
				Sfx.Play("fizz", 0.6f);
			}
		}

		/// The potions on the eight squares round the brew's square.
		List<AlchemyData.Potion> Neighbours()
		{
			var near = new List<AlchemyData.Potion>();
			for (int dx = -1; dx <= 1; dx++)
				for (int dy = -1; dy <= 1; dy++)
				{
					var p = AlchemyData.PotionAt(square + new Vector2Int(dx, dy));
					if ((dx != 0 || dy != 0) && p != null)
						near.Add(p);
				}
			return near;
		}

		static string Pct(float v) => Mathf.RoundToInt(Mathf.Clamp01(v) * 100f) + "%";

		// ---------------------------------------------------------------- the screen

		protected override void ActiveGUI()
		{
			float u = Ui.U;
			pads.Clear();
			var tr = new Rect(Screen.width * 0.5f - u * 9, u * 0.4f, u * 18, u * 1.6f);
			Panel(tr);
			GUI.Label(tr, "The cauldron", big);
			if (stage == Stage.Ready)
			{
				var on = OnMap();
				var r = new Rect(u, u * 2.6f, u * 13f, u * 10f);
				Panel(r);
				var inner = new Rect(r.x + u * 0.5f, r.y + u * 0.4f, r.width - u, r.height - u * 2.6f);
				if (Bottles.Full)
					GUI.Label(inner, "The dresser is full of bottles. Give some away before brewing more.", label);
				else if (Game.candle < Rules.BrewCost)
					GUI.Label(inner, "The candle is out: no more brewing tonight. Snuff it by the door, and sleep.", label);
				else if (on.Count != 3)
					GUI.Label(inner, "A brew takes three Ingredients. Set three brass tokens on the Alchemy Table's map, then come back to the cauldron.\n\n(" + on.Count + " on the map now.)", label);
				else
				{
					Vector2 c = (on[0].ing.Point + on[1].ing.Point + on[2].ing.Point) / 3f;
					var sq = AlchemyData.SquareOf(c);
					var reg = AlchemyData.RegionOf(sq);
					string s = "On the map:\n";
					foreach (var t in on)
						s += "  " + t.ing.Name + " (" + t.ing.Stamp + ")\n";
					s += "\nTheir point: " + AlchemyData.SquareName(sq) + (reg != null ? ", in " + reg.name : "") + ".";
					GUI.Label(inner, s, label);
					if (Button(new Rect(r.x + u * 0.5f, r.yMax - u * 2f, r.width - u, u * 1.5f), "Light the fire and begin"))
						Begin();
				}
				return;
			}
			if (stage == Stage.Done)
			{
				var r = new Rect(Screen.width * 0.5f - u * 9.5f, Screen.height * 0.26f, u * 19, u * 9);
				Panel(r);
				GUI.Label(new Rect(r.x + u * 0.6f, r.y + u * 0.4f, r.width - u * 1.2f, r.height - u * 2.4f), result, new GUIStyle(label) { alignment = TextAnchor.MiddleCenter });
				if (Button(new Rect(r.center.x - u * 2.6f, r.yMax - u * 1.9f, u * 5.2f, u * 1.4f), "Good"))
				{
					stage = Stage.Ready;
					brew.colour = Calm;
				}
				return;
			}

			// what each phase asks, and its gauges
			string ask = stage == Stage.Raising ? "Raising: pump the bellows (hold the button or Space) until the bubbles hold in the band."
				: stage == Stage.Adding ? "Adding: drop each Ingredient in while the heat is in the band. " + (3 - added) + " to go."
				: "Setting: keep the brew's point on its square in the mirror. Bellows: Fire. Water: Water. Whisk: Air. Salt: Earth.";
			var hr = new Rect(u * 0.5f, Screen.height - u * 2.1f, Screen.width - u * 7f, u * 1.7f);
			GUI.Box(hr, GUIContent.none, box);
			GUI.Label(new Rect(hr.x + u * 0.4f, hr.y, hr.width - u * 0.8f, hr.height), ask, new GUIStyle(label) { alignment = TextAnchor.MiddleLeft });

			if (stage != Stage.Setting)
			{
				Gauge(new Rect(u * 1.5f, u * 3.5f, u * 1.3f, Screen.height * 0.5f), heat, want - band, want + band, InBand ? "in the band" : heat < want ? "too calm" : "too wild", new Color(0.7f, 0.25f, 0.1f));
				Pad("bellows", new Rect(Screen.width - u * 8.5f, Screen.height * 0.5f, u * 7f, u * 2.4f), "Bellows (hold)");
				if (stage == Stage.Adding)
				{
					var ar = new Rect(Screen.width - u * 8.5f, Screen.height * 0.5f - u * 3f, u * 7f, u * 2.4f);
					if (Button(ar, added < 3 ? "Add: " + three[added].plant.name : "Add"))
						addClicked = true;
				}
			}
			else
			{
				Mirror(new Rect(Screen.width - u * 11.5f, u * 2.6f, u * 10.5f, u * 10.5f));
				float cx = Screen.width - u * 6.25f, cy = Screen.height * 0.62f, s = u * 2.6f;
				Pad("bellows", new Rect(cx - s * 0.5f, cy - s * 1.55f, s, s), "Bellows\nFire");
				Pad("water", new Rect(cx - s * 0.5f, cy + s * 0.55f, s, s), "Water");
				Pad("whisk", new Rect(cx + s * 0.55f, cy - s * 0.5f, s, s), "Whisk\nAir");
				Pad("salt", new Rect(cx - s * 1.55f, cy - s * 0.5f, s, s), "Salt\nEarth");
				Progress(new Rect(u * 1.5f, u * 3.5f, u * 10f, u * 0.9f), stageTime / SetFor, "the setting");
			}
		}

		void Pad(string name, Rect r, string text)
		{
			pads[name] = r;
			guiRects.Add(r);
			GUI.Box(r, GUIContent.none, box);
			var old = GUI.color;
			bool down = Held(name, Key.None);
			GUI.color = down ? new Color(0.8f, 0.72f, 0.58f) : Color.white;
			GUI.Box(new Rect(r.x + 3, r.y + 3, r.width - 6, r.height - 6), GUIContent.none, box);
			GUI.color = old;
			GUI.Label(r, text, new GUIStyle(label) { alignment = TextAnchor.MiddleCenter });
		}

		/// The brass mirror's picture: five squares round the brew's square, and its point.
		void Mirror(Rect r)
		{
			Panel(r);
			var old = GUI.color;
			float cell = (r.width - 16) / 5f;
			Vector2 o = new Vector2(r.x + 8, r.y + 8);
			Vector2 centre = AlchemyData.SquareCentre(square);
			for (int i = 0; i < 5; i++)
				for (int j = 0; j < 5; j++)
				{
					var sq = square + new Vector2Int(i - 2, 2 - j);
					var cr = new Rect(o.x + i * cell + 1, o.y + j * cell + 1, cell - 2, cell - 2);
					Color c = sq == square ? AlchemyData.BranchColour(region) : new Color(0.84f, 0.76f, 0.58f);
					GUI.color = c;
					GUI.DrawTexture(cr, Texture2D.whiteTexture);
				}
			GUI.color = new Color(0.21f, 0.15f, 0.11f);
			Vector2 d = point - centre;
			float px = o.x + (2.5f + d.x) * cell, py = o.y + (2.5f - d.y) * cell;
			px = Mathf.Clamp(px, r.x + 6, r.xMax - 6);
			py = Mathf.Clamp(py, r.y + 6, r.yMax - 6);
			GUI.DrawTexture(new Rect(px - cell * 0.18f, py - cell * 0.18f, cell * 0.36f, cell * 0.36f), Texture2D.whiteTexture);
			GUI.color = old;
			GUI.Label(new Rect(r.x, r.yMax + 2, r.width, 24), "the brass mirror: " + AlchemyData.SquareName(square), small);
		}

		void Gauge(Rect r, float value, float lo, float hi, string name, Color fill)
		{
			Panel(r);
			var inner = new Rect(r.x + 4, r.y + 4, r.width - 8, r.height - 8);
			var old = GUI.color;
			Rect Part(float a, float b) => new Rect(inner.x, inner.yMax - inner.height * b, inner.width, inner.height * (b - a));
			GUI.color = new Color(0.55f, 0.75f, 0.45f, 0.55f);
			GUI.DrawTexture(Part(Mathf.Clamp01(lo), Mathf.Clamp01(hi)), Texture2D.whiteTexture);
			GUI.color = fill;
			float v = Mathf.Clamp01(value);
			GUI.DrawTexture(Part(Mathf.Max(0, v - 0.015f), Mathf.Min(1, v + 0.015f)), Texture2D.whiteTexture);
			GUI.color = old;
			GUI.Label(new Rect(r.x, r.yMax + 2, Mathf.Max(r.width, 140), 24), name, small);
		}

		void Progress(Rect r, float value, string name)
		{
			Panel(r);
			var old = GUI.color;
			GUI.color = new Color(0.62f, 0.44f, 0.2f, 0.9f);
			GUI.DrawTexture(new Rect(r.x + 4, r.y + 4, (r.width - 8) * Mathf.Clamp01(value), r.height - 8), Texture2D.whiteTexture);
			GUI.color = old;
			GUI.Label(new Rect(r.x, r.y - 24, r.width, 24), name, small);
		}
	}
}
