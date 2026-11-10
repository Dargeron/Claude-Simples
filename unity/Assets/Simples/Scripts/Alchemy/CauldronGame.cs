using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.EnhancedTouch;
using Finger = UnityEngine.InputSystem.EnhancedTouch.Touch;

namespace Simples.Alchemy
{
	/// The great cauldron (docs/MINIGAMES.md): the three tokens on the Alchemy Table's map become a
	/// potion in three phases, all read from the cauldron itself, after Iron Nest: no bars on the screen.
	///   Raising: pump the bellows under the pot until the brew shines (its heat is right: Fire potions
	///     want a fierce boil, Water potions barely a shiver). Too hot, it steams and spits; too cool, it
	///     lies dull and still.
	///   Adding: drop the three brass tokens in from the tray on the rim, one at a time, each while the
	///     brew shines.
	///   Setting: the brass mirror shows the brew's point drifting near its square; the bellows push it
	///     toward Fire, the water jug toward Water, the whisk toward Air, the salt toward Earth. Hold it on
	///     its square till the sand-glass runs out, above all at the end.
	/// Quality q weighs the three. On a square that holds a potion: success with chance q, else a
	/// muddy, useless brew. On an empty square: with chance 1 - q the brew slips onto a neighbouring
	/// square that holds a potion and makes it, unknown ("?"); else nothing takes form. (The only way an
	/// unknown potion is made; see docs/ROADMAP.md for tuning it.) A good brew is ladled into a bottle.
	public class CauldronGame : Workplace
	{
		public Brew brew;
		public Material ink, metal, living, glass;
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
		float heat = 0.25f, want, band, inBandFor, raiseQ, setIn, setAll, lastAdd, steamAt, resultAt;
		int added, addedGood;
		string result;
		bool bot, pumpingWas, shiningWas, addClicked;
		int addToken = -1;
		readonly bool[] dropped = new bool[3];      // which tray tokens have gone into the brew this time
		readonly Vector3[] trayPlaces = new Vector3[3];
		bool trayPlaced;
		static readonly Color Calm = new Color(0.38f, 0.5f, 0.42f);
		static readonly Color Brass = new Color(0.82f, 0.64f, 0.32f), BrassLight = new Color(0.88f, 0.8f, 0.6f);

		Transform bellowsTop, bellowsLeather, mirrorFace, mirrorDot, sandTop, sandBottom;
		readonly List<Transform> trayTokens = new List<Transform>();
		readonly List<MeshFilter> cells = new List<MeshFilter>();
		const float Cell = 0.05f;

		const float SetFor = 10f;

		protected override Vector3 ViewAt => transform.position + new Vector3(-0.1f, -0.14f, 0f);
		protected override Vector3 ViewEye => transform.position + new Vector3(-0.1f, 0.85f, 1.05f);
		protected override float ViewFov => 56f;

		// for the input probe, which plays by reading the brew and the mirror as a player would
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
			ApparatusKit.Use(ink, glass, living, null);
			if (Fx.ink == null) { Fx.ink = ink; Fx.living = living; Fx.metal = metal; }
			var c = gameObject.AddComponent<BoxCollider>();
			c.center = new Vector3(0, -0.3f, 0);
			c.size = new Vector3(1.2f, 0.75f, 1.2f);
			BuildTools();
			brew.colour = Calm;
			brew.heat = heat;
			Bottles.Init(shelfStart, shelfStep, ink, living);
		}

		// ---------------------------------------------------------------- the things round the pot

		Transform Tool(string name, Vector3 at, Vector3 size)
		{
			var go = new GameObject("tool:" + name);
			go.transform.SetParent(transform, false);
			go.transform.localPosition = at;
			var bc = go.AddComponent<BoxCollider>();
			bc.size = size;
			return go.transform;
		}

		void BuildTools()
		{
			var w = transform.localToWorldMatrix;
			ApparatusKit.Use(ink, null, living, null);
			if (ApparatusKit.Has("Bellows"))
			{
				// the modelled bellows on the hearth bed, front right: a box to hold, the board on its hinge
				var hold = Tool("bellows", new Vector3(-0.58f, -0.84f, 0.58f), new Vector3(0.34f, 0.26f, 0.64f));
				hold.localRotation = Quaternion.LookRotation(new Vector3(0.7071f, 0f, -0.7071f));
				ApparatusKit.Attach("Bellows", transform);
				bellowsTop = ApparatusKit.Hinged("BellowsTop", transform, "Hinge");
				bellowsLeather = ApparatusKit.Hinged("BellowsLeather", transform, "Hinge");
			}
			else
				OldBellows();
			BuildTray(w);
		}

		void OldBellows()
		{
			// the bellows, lying on the hearth with their nozzle in the fire
			var bel = Tool("bellows", new Vector3(0.5f, -0.66f, 0.52f), new Vector3(0.26f, 0.2f, 0.5f));
			bel.localRotation = Quaternion.LookRotation(new Vector3(-0.5f, 0f, -0.52f));
			var bb = new MeshKit(bel.localToWorldMatrix).Paint(MeshKit.Ink(0.38f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.forward);
			bb.Box(new Vector3(0, 0.01f, 0.05f), new Vector3(0.2f, 0.02f, 0.3f));
			bb.Box(new Vector3(0, 0.01f, 0.28f), new Vector3(0.04f, 0.02f, 0.16f));        // the handle
			bb.Paint(MeshKit.Ink(0.12f, MeshKit.Iron), MeshKit.Uv.Lines, Vector3.forward);
			bb.Rod(new Vector3(0, 0.03f, -0.1f), new Vector3(0, 0.02f, -0.26f), 0.016f);  // the nozzle
			bb.Make("Bellows", bel, ink);
			bellowsTop = new GameObject("Bellows top").transform;
			bellowsTop.SetParent(bel, false);
			bellowsTop.localPosition = new Vector3(0, 0.035f, -0.1f);
			var bt = new MeshKit(Matrix4x4.identity).Paint(MeshKit.Ink(0.45f, MeshKit.Wood), MeshKit.Uv.None);
			bt.Box(new Vector3(0, 0.035f, 0.15f), new Vector3(0.2f, 0.02f, 0.3f));
			bt.Box(new Vector3(0, 0.035f, 0.38f), new Vector3(0.04f, 0.02f, 0.16f));
			bt.Paint(MeshKit.Ink(0.2f, MeshKit.Cloth), MeshKit.Uv.None);
			bt.Box(new Vector3(0, 0.012f, 0.15f), new Vector3(0.18f, 0.03f, 0.26f));      // the leather
			bt.Make("Board", bellowsTop, ink);
		}

		void BuildTray(Matrix4x4 w)
		{
			// a brass tray hooked on the rim, where the three tokens wait
			var trayAnchors = new Dictionary<string, Vector3>();
			if (ApparatusKit.Attach("CauldronTray", transform, trayAnchors) != null)
			{
				trayPlaced = trayAnchors.ContainsKey("Token0") && trayAnchors.ContainsKey("Token1") && trayAnchors.ContainsKey("Token2");
				if (trayPlaced)
					for (int i = 0; i < 3; i++)
						trayPlaces[i] = trayAnchors["Token" + i] + new Vector3(0f, 0.004f, 0f);
			}
			else
			{
				var tray = new MeshKit(w).Paint(Brass, MeshKit.Uv.None);
				tray.Cylinder(new Vector3(-0.36f, 0.05f, 0.42f), 0.1f, 0.012f, 20, 0.11f);
				tray.Rod(new Vector3(-0.3f, 0.06f, 0.36f), new Vector3(-0.27f, 0.09f, 0.31f), 0.006f);
				tray.Make("Token tray", transform, metal);
			}
			for (int i = 0; i < 3; i++)
			{
				var tk = new MeshKit(Matrix4x4.identity).Paint(Brass, MeshKit.Uv.None);
				tk.Cylinder(Vector3.zero, 0.026f, 0.008f, 16);
				var tg = tk.Make("token:" + i, transform, metal);
				tg.transform.localPosition = TokenPlace(i);
				tg.AddComponent<SphereCollider>().radius = 0.045f;
				tg.SetActive(false);
				trayTokens.Add(tg.transform);
			}

			// the water jug (Water), the whisk (Air) and the salt box (Earth), set by the pot
			var jug = Tool("water", new Vector3(0.62f, -0.02f, 0.18f), new Vector3(0.16f, 0.22f, 0.16f));
			// the modelled jug, whisk and salt box stand in the pot's frame; the colliders above stay
			bool tools = ApparatusKit.Attach("CauldronJug", transform) != null;
			if (tools)
			{
				ApparatusKit.Attach("CauldronWhisk", transform);
				ApparatusKit.Attach("CauldronSalt", transform);
			}
			else
			{
				var jk = new MeshKit(jug.localToWorldMatrix).Paint(MeshKit.Ink(0.6f, 3), MeshKit.Uv.Lines, Vector3.up);
				jk.Cylinder(new Vector3(0, -0.1f, 0), 0.06f, 0.16f, 16, 0.045f);
				jk.Cylinder(new Vector3(0, 0.06f, 0), 0.045f, 0.03f, 16, 0.05f);
				jk.Make("Water jug", jug, ink);
			}
			var wh = Tool("whisk", new Vector3(-0.62f, 0.0f, -0.05f), new Vector3(0.12f, 0.3f, 0.12f));
			if (!tools)
			{
				var wk = new MeshKit(wh.localToWorldMatrix).Paint(MeshKit.Ink(0.5f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.up);
				wk.Rod(new Vector3(0, 0.15f, 0), new Vector3(0, 0.0f, 0), 0.012f);
				for (int i = 0; i < 7; i++)
				{
					float a = i * 0.9f;
					wk.Rod(new Vector3(0, 0.0f, 0), new Vector3(Mathf.Cos(a) * 0.035f, -0.13f, Mathf.Sin(a) * 0.035f), 0.004f, 4);
				}
				wk.Make("Whisk", wh, ink);
			}
			var salt = Tool("salt", new Vector3(-0.58f, -0.05f, 0.24f), new Vector3(0.14f, 0.14f, 0.14f));
			if (!tools)
			{
				var sk = new MeshKit(salt.localToWorldMatrix).Paint(MeshKit.Ink(0.55f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.right);
				sk.Box(new Vector3(0, -0.03f, 0), new Vector3(0.12f, 0.08f, 0.1f));
				sk.Paint(MeshKit.Ink(0.95f, 2), MeshKit.Uv.None);
				sk.Sphere(new Vector3(0, 0.01f, 0), 0.04f, 4, 8, new Vector3(1.2f, 0.4f, 1f));
				sk.Make("Salt box", salt, ink);
			}

			// the brass mirror on an arm from the chain, turned to the brewer: its face shows the
			// five squares round the brew's square, and the brew's point on them
			var arm = new MeshKit(w).Paint(MeshKit.Ink(0.1f, MeshKit.Iron), MeshKit.Uv.Lines, Vector3.up);
			arm.Rod(new Vector3(0f, 0.95f, 0f), new Vector3(-0.46f, 0.46f, -0.16f), 0.012f, 5);
			arm.Make("Mirror arm", transform, ink);
			mirrorFace = new GameObject("Mirror").transform;
			mirrorFace.SetParent(transform, false);
			mirrorFace.localPosition = new Vector3(-0.46f, 0.3f, -0.16f);
			mirrorFace.localRotation = Quaternion.LookRotation(-(ViewEye - transform.TransformPoint(mirrorFace.localPosition)).normalized, Vector3.up);
			var mk = new MeshKit(Matrix4x4.identity).Paint(Brass, MeshKit.Uv.None);
			mk.Cylinder(new Vector3(0, 0, 0.016f), 0.165f, 0.014f, 32, -1f, true, Quaternion.Euler(-90f, 0f, 0f));
			mk.Make("Brass mirror", mirrorFace, metal);
			for (int j = 0; j < 5; j++)
				for (int i = 0; i < 5; i++)
				{
					var ck = new MeshKit(Matrix4x4.identity).Paint(new Color(BrassLight.r, BrassLight.g, BrassLight.b, 0.5f), MeshKit.Uv.None);
					ck.Box(new Vector3((i - 2) * Cell, (j - 2) * Cell, -0.004f), new Vector3(Cell * 0.9f, Cell * 0.9f, 0.002f));
					cells.Add(ck.Make("Cell", mirrorFace, living, false).GetComponent<MeshFilter>());
				}
			var dk = new MeshKit(Matrix4x4.identity).Paint(MeshKit.Ink(0.05f, 4), MeshKit.Uv.None);
			dk.Sphere(Vector3.zero, 0.012f, 5, 8, new Vector3(1f, 1f, 0.4f));
			mirrorDot = dk.Make("Point", mirrorFace, ink, false).transform;
			mirrorDot.localPosition = new Vector3(0, 0, -0.009f);
			mirrorFace.gameObject.SetActive(true);

			// a sand-glass on the hearth's edge: the setting lasts as long as its sand
			var sg = new GameObject("Sand-glass").transform;
			sg.SetParent(transform, false);
			sg.localPosition = new Vector3(0.42f, -0.06f, 0.42f);
			var glassAnchors = new Dictionary<string, Vector3>();
			if (ApparatusKit.Attach("CauldronGlass", transform, glassAnchors) != null)
			{
				// the modelled frame and bulbs; the sand stays in code, set on the glass's base
				if (glassAnchors.TryGetValue("Base", out var gb))
					sg.localPosition = gb;
				BuildSand(sg);
				return;
			}
			var gk = new MeshKit(sg.localToWorldMatrix).Paint(MeshKit.Ink(0.3f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.up);
			gk.Cylinder(new Vector3(0, 0f, 0), 0.05f, 0.012f, 12);
			gk.Cylinder(new Vector3(0, 0.2f, 0), 0.05f, 0.012f, 12);
			for (int i = 0; i < 3; i++) { float a = i * 2.09f; gk.Rod(new Vector3(Mathf.Cos(a) * 0.04f, 0, Mathf.Sin(a) * 0.04f), new Vector3(Mathf.Cos(a) * 0.04f, 0.2f, Mathf.Sin(a) * 0.04f), 0.004f, 4); }
			gk.Make("Frame", sg, ink);
			var glass = new MeshKit(Matrix4x4.identity).Paint(new Color(0.86f, 0.9f, 0.9f, 0.5f), MeshKit.Uv.None);
			glass.Cylinder(new Vector3(0, 0.012f, 0), 0.032f, 0.088f, 12, 0.004f, false);
			glass.Cylinder(new Vector3(0, 0.1f, 0), 0.004f, 0.088f, 12, 0.032f, false);
			glass.Make("Glass", sg, living, false);
			BuildSand(sg);
		}

		void BuildSand(Transform sg)
		{
			var sand = new MeshKit(Matrix4x4.identity).Paint(new Color(0.82f, 0.68f, 0.42f, 0.5f), MeshKit.Uv.None);
			sand.Cylinder(Vector3.zero, 0.028f, 1f, 12, 0.002f);
			sandTop = sand.Make("Sand", sg, living, false).transform;
			sandTop.localPosition = new Vector3(0, 0.112f, 0);
			var sand2 = new MeshKit(Matrix4x4.identity).Paint(new Color(0.82f, 0.68f, 0.42f, 0.5f), MeshKit.Uv.None);
			sand2.Cylinder(Vector3.zero, 0.03f, 1f, 12, 0.018f);
			sandBottom = sand2.Make("Sand", sg, living, false).transform;
			sandBottom.localPosition = new Vector3(0, 0.013f, 0);
			ShowSand(0f);
		}

		/// Where token i waits on the tray: at the modelled tray's anchors if it has them.
		Vector3 TokenPlace(int i) => trayPlaced ? trayPlaces[i] : TrayPlace(i);

		static Vector3 TrayPlace(int i) => new Vector3(-0.36f + (i - 1) * 0.055f, 0.066f, 0.42f + (i == 1 ? -0.03f : 0.015f));

		void ShowSand(float k)
		{
			k = Mathf.Clamp01(k);
			sandTop.localScale = new Vector3(Mathf.Lerp(1f, 0.3f, k), Mathf.Max(0.0005f, 0.07f * (1f - k)), Mathf.Lerp(1f, 0.3f, k));
			sandBottom.localScale = new Vector3(1f, Mathf.Max(0.0005f, 0.07f * k), 1f);
		}

		/// Paint the mirror's squares for this brew: its own square in the branch's colour.
		void PaintMirror()
		{
			for (int j = 0; j < 5; j++)
				for (int i = 0; i < 5; i++)
				{
					bool mine = i == 2 && j == 2;
					var col = mine ? AlchemyData.BranchColour(region) : BrassLight;
					PlantShapes.Paint(cells[j * 5 + i], new Color(col.r, col.g, col.b, mine ? 1f : 0.5f));
				}
		}

		// ---------------------------------------------------------------- the brew

		protected override void OnEnter()
		{
			if (stage == Stage.Done)
				stage = Stage.Ready;
			ShowTray();
		}

		protected override void OnExit()
		{
			if (stage == Stage.Raising || stage == Stage.Adding || stage == Stage.Setting)
			{
				// walking away spoils the brew
				stage = Stage.Ready;
				brew.colour = Calm;
				brew.shine = 0f;
				Pouch.News("The brew was left to itself and spoiled.");
			}
			foreach (var t in trayTokens)
				t.gameObject.SetActive(false);
		}

		/// The three tokens on the Table's map, if there are exactly three.
		List<AlchemyTable.Token> OnMap()
		{
			var t = AlchemyTable.Instance;
			return t == null ? new List<AlchemyTable.Token>() : t.tokens.FindAll(x => x.onPlate && !x.proof);
		}

		void ShowTray()
		{
			int n = stage == Stage.Raising || stage == Stage.Adding ? 3 - added : stage == Stage.Ready ? Mathf.Min(3, OnMap().Count) : 0;
			for (int i = 0; i < trayTokens.Count; i++)
			{
				trayTokens[i].gameObject.SetActive(i < n);
				trayTokens[i].localPosition = TokenPlace(i);
			}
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
			Fx.Sparks(transform.position + new Vector3(0f, -0.72f, 0f), 14, 1f);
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
			// every brew starts from a fire that has to be woken
			heat = 0.25f;
			brew.heat = heat;
			shiningWas = pumpingWas = false;
			for (int i = 0; i < dropped.Length; i++)
				dropped[i] = false;
			lastAdd = -9f;
			brew.colour = Calm;
			PaintMirror();
			ShowSand(0f);
			Go(Stage.Raising);
			ShowTray();
		}

		void Go(Stage s)
		{
			stage = s;
			stageTime = 0f;
			if (s == Stage.Setting)
				point = AlchemyData.SquareCentre(square) + Random.insideUnitCircle * 0.35f;
		}

		/// Is the pointer (mouse button or a finger) held on this tool round the pot?
		bool OnTool(string name)
		{
			string want2 = "tool:" + name;
			var mouse = Mouse.current;
			if (mouse != null && mouse.leftButton.isPressed && Hit(mouse.position.ReadValue()) == want2)
				return true;
			foreach (var t in Finger.activeTouches)
				if (Hit(t.screenPosition) == want2)
					return true;
			return false;
		}

		string Hit(Vector2 screen)
		{
			if (Cam == null || OverGui(screen))
				return null;
			return Physics.Raycast(Cam.ScreenPointToRay(screen), out var h, 4f) ? h.collider.name : null;
		}

		bool KeyHeld(Key k1, Key k2 = UnityEngine.InputSystem.Key.None)
		{
			var kb = Keyboard.current;
			return kb != null && ((k1 != UnityEngine.InputSystem.Key.None && kb[k1].isPressed) || (k2 != UnityEngine.InputSystem.Key.None && kb[k2].isPressed));
		}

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
				bellows = KeyHeld(UnityEngine.InputSystem.Key.Space, UnityEngine.InputSystem.Key.UpArrow) || OnTool("bellows") || (stage == Stage.Setting && KeyHeld(UnityEngine.InputSystem.Key.W));
				var mouse = Mouse.current;
				if (stage != Stage.Setting)
				{
					// while raising and adding, holding the button anywhere off the tokens works the bellows too
					if (mouse != null && mouse.leftButton.isPressed && !OverGui(mouse.position.ReadValue()))
					{
						string h = Hit(mouse.position.ReadValue());
						if (h == null || !h.StartsWith("token:"))
							bellows = true;
					}
					// a click (or tap) on a token on the tray drops it in
					if (stage == Stage.Adding)
					{
						if (mouse != null && mouse.leftButton.wasPressedThisFrame)
							TokenAt(mouse.position.ReadValue());
						foreach (var t in Finger.activeTouches)
							if (t.began)
								TokenAt(t.screenPosition);
					}
				}
				var kb = Keyboard.current;
				add = kb != null && (kb.enterKey.wasPressedThisFrame || kb.eKey.wasPressedThisFrame);
				water = KeyHeld(UnityEngine.InputSystem.Key.DownArrow, UnityEngine.InputSystem.Key.S) || OnTool("water");
				whisk = KeyHeld(UnityEngine.InputSystem.Key.RightArrow, UnityEngine.InputSystem.Key.D) || OnTool("whisk");
				salt = KeyHeld(UnityEngine.InputSystem.Key.LeftArrow, UnityEngine.InputSystem.Key.A) || OnTool("salt");
			}
			if (addClicked) { add = true; addClicked = false; }
			Pump(bellows);

			if (stage != Stage.Setting)
			{
				// the fire: the bellows wake it, left alone it dies down
				heat = Mathf.Clamp01(heat + (bellows ? 0.32f : -0.11f) * Time.deltaTime);
				brew.heat = heat;
				ShowHeat();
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
				if ((add || addToken >= 0) && stageTime - lastAdd > 0.4f)
				{
					lastAdd = stageTime;
					if (InBand) addedGood++;
					// the clicked token if it is still on the tray, else the first one left
					int which = addToken >= 0 && !dropped[addToken] ? addToken : System.Array.IndexOf(dropped, false);
					if (which < 0) which = 0;
					dropped[which] = true;
					StartCoroutine(Drop(trayTokens[which]));
					added++;
					heat = Mathf.Max(0f, heat - 0.05f);
					// each Ingredient tints the brew a step toward the potion's colour
					brew.colour = Color.Lerp(Calm, AlchemyData.BranchColour(region), added / 3f);
					if (added >= 3)
					{
						Go(Stage.Setting);
						brew.shine = 0.6f;
					}
				}
				addToken = -1;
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
				bool on = AlchemyData.SquareOf(point) == square;
				if (on)
					setIn += weight * Time.deltaTime;
				brew.shine = Mathf.MoveTowards(brew.shine, on ? 1f : 0.2f, Time.deltaTime * 3f);
				Vector2 off = point - AlchemyData.SquareCentre(square);
				mirrorDot.localPosition = new Vector3(Mathf.Clamp(off.x, -2.4f, 2.4f) * Cell, Mathf.Clamp(off.y, -2.4f, 2.4f) * Cell, -0.009f);
				ShowSand(stageTime / SetFor);
				if (water && Random.value < Time.deltaTime * 5f) Fx.Splash(transform.position + new Vector3(0.3f, 0f, 0.1f), new Color(0.6f, 0.7f, 0.8f), 2, 0.4f, 0.01f);
				if (salt && Random.value < Time.deltaTime * 6f) Fx.Splash(transform.position + new Vector3(-0.3f, 0.05f, 0.15f), new Color(0.95f, 0.95f, 0.92f), 2, 0.2f, 0.006f);
				if (stageTime >= SetFor)
					Finish();
			}
		}

		/// The bellows' top board rises and falls while they are worked; the fire under the pot answers.
		void Pump(bool pumping)
		{
			if (pumping && bellowsLeather != null)
			{
				// open 2 to 14 degrees (the model rests at 9)
				float deg = -7f + 12f * Mathf.Abs(Mathf.Sin(Time.time * 7f));
				bellowsTop.localRotation = Quaternion.AngleAxis(deg, new Vector3(-0.7071f, 0f, -0.7071f));
				bellowsLeather.localScale = new Vector3(1f, Mathf.Tan((9f + deg) * Mathf.Deg2Rad) / Mathf.Tan(9f * Mathf.Deg2Rad), 1f);
				if (Random.value < Time.deltaTime * 4f)
					Fx.Sparks(transform.position + new Vector3(0f, -0.72f, 0f), 3, 0.7f);
			}
			else if (pumping)
			{
				float k = Mathf.Abs(Mathf.Sin(Time.time * 7f));
				bellowsTop.localRotation = Quaternion.Euler(-14f * k, 0f, 0f);
				if (Random.value < Time.deltaTime * 4f)
					Fx.Sparks(transform.position + new Vector3(0f, -0.72f, 0f), 3, 0.7f);
			}
			else
			{
				bellowsTop.localRotation = Quaternion.Slerp(bellowsTop.localRotation, Quaternion.identity, Time.deltaTime * 6f);
				if (bellowsLeather != null)
					bellowsLeather.localScale = Vector3.Lerp(bellowsLeather.localScale, Vector3.one, Time.deltaTime * 6f);
			}
			if (pumping != pumpingWas)
			{
				pumpingWas = pumping;
				Sfx.At(pumping ? "bellows_out" : "bellows_in", bellowsTop.position, 0.7f);
			}
		}

		/// The heat shows in the brew: it shines when the heat is right; too hot, it steams and spits.
		void ShowHeat()
		{
			bool shining = InBand;
			brew.shine = Mathf.MoveTowards(brew.shine, shining ? 1f : 0f, Time.deltaTime * 2.5f);
			if (shining && !shiningWas)
				Sfx.At("chime", transform.position, 0.25f);
			shiningWas = shining;
			// while it shines, motes of its colour lift off the surface: the brew is ready for what comes next
			if (shining && Random.value < Time.deltaTime * 7f)
			{
				var c = brew.colour;
				Fx.Glints(transform.position + new Vector3(Random.Range(-0.25f, 0.25f), 0.01f, Random.Range(-0.2f, 0.2f)),
					new Color(Mathf.Min(1f, c.r * 1.3f + 0.1f), Mathf.Min(1f, c.g * 1.3f + 0.1f), Mathf.Min(1f, c.b * 1.3f + 0.1f)), 2, 0.05f);
			}
			float over = heat - (want + band);
			float every = over > band ? 0.12f : over > 0f ? 0.3f : shining ? 0.7f : 99f;
			if (Time.time - steamAt > every)
			{
				steamAt = Time.time;
				Fx.Steam(transform.position + new Vector3(Random.Range(-0.2f, 0.2f), 0.02f, Random.Range(-0.2f, 0.2f)), over > 0f ? 3 : 1, over > 0f ? 0.09f : 0.05f);
				if (over > band)
					Fx.Splash(transform.position + new Vector3(Random.Range(-0.25f, 0.25f), 0f, Random.Range(-0.25f, 0.25f)), brew.colour, 3, 0.9f, 0.014f);
			}
		}

		void TokenAt(Vector2 screen)
		{
			string h = Hit(screen);
			if (h != null && h.StartsWith("token:") && int.TryParse(h.Substring(6), out int i) && i >= 0 && i < 3 && !dropped[i])
				addToken = i;
		}

		/// A token hops off the tray into the brew: a splash, and the colour turns.
		IEnumerator Drop(Transform token)
		{
			Vector3 from = token.position, to = transform.position + new Vector3(Random.Range(-0.12f, 0.12f), 0f, Random.Range(-0.05f, 0.15f));
			for (float k = 0; k < 1f; k += Time.deltaTime / 0.4f)
			{
				token.position = Vector3.Lerp(from, to, k) + Vector3.up * Mathf.Sin(k * Mathf.PI) * 0.18f;
				token.Rotate(0f, 0f, 600f * Time.deltaTime);
				yield return null;
			}
			token.gameObject.SetActive(false);
			Sfx.At("plop", transform.position, 0.8f);
			Fx.Splash(to, brew.colour, 9, 0.8f, 0.016f);
			Fx.Steam(to, 2, 0.06f);
		}

		void Finish()
		{
			float addQ = addedGood / 3f;
			float setQ = setAll > 0 ? setIn / setAll : 0f;
			float q = 0.2f * raiseQ + 0.3f * addQ + 0.5f * setQ;
			string how = "Raising " + Pct(raiseQ) + ", adding " + addedGood + " of 3 in the heat, setting " + Pct(setQ) + ": quality " + Pct(q) + ".";
			string where = AlchemyData.SquareName(square) + (region != null ? ", " + region.name : "");
			bot = false;
			stage = Stage.Done;
			brew.shine = 0f;
			if (Lesson.Instance != null)
				Lesson.Instance.Brewed();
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
					StartCoroutine(Bottling(brew.colour));
					return;
				}
				result = (region != null && region.ring == 0 ? "Nothing takes form: too little magic at " : "A useless brew: nothing lives at ") + where + ".\n" + how;
				Spoiled();
				return;
			}
			if (r < q)
			{
				bool perfect = q >= 0.97f;
				bool first = !Game.S.found.Contains(Game.Sq(square));
				AlchemyTable.Instance.MarkFound(square);
				if (first)
				{
					// a potion never made before: it rises out of the brew in its own colour
					Fx.Glints(transform.position, AlchemyData.BranchColour(region), 30, 0.32f);
					Sfx.Play("success_chime_soft", 0.8f, 0.9f);
				}
				Bottles.Add(potion.name, false);
				result = (first ? "A potion you have never made: " : perfect ? "A perfect brew: " : "") + potion.name + ".\n" + potion.effect + "\n(" + where + (first ? "; its square is enamelled on the Table" : "") + ")\n" + how;
				Pouch.News("A bottle of " + potion.name + " stands on the dresser.");
				StartCoroutine(Bottling(brew.colour));
			}
			else
			{
				result = "The brew went muddy: useless.\n" + how;
				Spoiled();
			}
		}

		void Spoiled()
		{
			brew.colour = new Color(0.4f, 0.36f, 0.3f);
			Sfx.Play("fail_thud_soft", 0.8f);
			Fx.Steam(transform.position, 8, 0.1f, true);
			resultAt = Time.time + 0.8f;
		}

		/// A good brew: the ladle fills a bottle in its colour, a cork goes in, and the bottle goes to the dresser.
		IEnumerator Bottling(Color colour)
		{
			resultAt = Time.time + 3f;
			Vector3 at = transform.TransformPoint(new Vector3(-0.18f, 0.08f, 0.5f));
			var root = new GameObject("Bottling").transform;
			root.position = at;
			var gk = new MeshKit(Matrix4x4.identity).Paint(new Color(0.86f, 0.9f, 0.9f, 0.5f), MeshKit.Uv.None);
			gk.Cylinder(new Vector3(0, 0f, 0), 0.04f, 0.09f, 14, 0.04f, false);
			gk.Cylinder(new Vector3(0, 0.09f, 0), 0.04f, 0.03f, 14, 0.014f, false);
			gk.Cylinder(new Vector3(0, 0.12f, 0), 0.014f, 0.03f, 10);
			gk.Make("Bottle", root, living, false);
			var lk = new MeshKit(Matrix4x4.identity).Paint(new Color(colour.r, colour.g, colour.b, 1f), MeshKit.Uv.None);
			lk.Cylinder(Vector3.zero, 0.036f, 1f, 14);
			var liquid = lk.Make("Potion", root, living, false).transform;
			liquid.localPosition = new Vector3(0, 0.004f, 0);
			liquid.localScale = new Vector3(1f, 0.001f, 1f);
			var ck = new MeshKit(Matrix4x4.identity).Paint(new Color(0.62f, 0.45f, 0.28f, 0.5f), MeshKit.Uv.None);
			ck.Cylinder(Vector3.zero, 0.016f, 0.03f, 10, 0.013f);
			var cork = ck.Make("Cork", root, living, false).transform;
			cork.localPosition = new Vector3(0, 0.2f, 0);
			Sfx.At("ladle_dip", transform.position, 0.9f);
			yield return new WaitForSeconds(0.5f);
			Sfx.At("bottle_fill", at, 0.4f);
			for (float k = 0; k < 1f; k += Time.deltaTime / 1.1f)
			{
				liquid.localScale = new Vector3(1f, Mathf.Lerp(0.001f, 0.1f, k), 1f);
				if (Random.value < Time.deltaTime * 8f)
					Fx.Splash(at + Vector3.up * 0.13f, colour, 1, 0.2f, 0.006f);
				yield return null;
			}
			for (float k = 0; k < 1f; k += Time.deltaTime / 0.25f)
			{
				cork.localPosition = new Vector3(0, Mathf.Lerp(0.2f, 0.135f, k), 0);
				yield return null;
			}
			Sfx.At("cork_in", at, 0.9f);
			yield return new WaitForSeconds(0.5f);
			// to the dresser
			Vector3 shelf = shelfStart + shelfStep * Mathf.Max(0, Bottles.List.Count - 1);
			Vector3 p0 = root.position;
			for (float k = 0; k < 1f; k += Time.deltaTime / 0.7f)
			{
				root.position = Vector3.Lerp(p0, shelf, k * k) + Vector3.up * Mathf.Sin(k * Mathf.PI) * 0.4f;
				root.localScale = Vector3.one * (1f - 0.8f * k);
				yield return null;
			}
			Destroy(root.gameObject);
			Sfx.Play("clink", 0.5f);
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
				if (Time.time < resultAt)
					return;
				var r = new Rect(Screen.width * 0.5f - u * 9.5f, Screen.height * 0.26f, u * 19, u * 9);
				Panel(r);
				GUI.Label(new Rect(r.x + u * 0.6f, r.y + u * 0.4f, r.width - u * 1.2f, r.height - u * 2.4f), result, Ui.centre);
				if (Button(new Rect(r.center.x - u * 2.6f, r.yMax - u * 1.9f, u * 5.2f, u * 1.4f), "Good"))
				{
					stage = Stage.Ready;
					brew.colour = Calm;
				}
				return;
			}

			// what each phase asks: the cauldron itself shows how it goes
			string ask = stage == Stage.Raising ? "Raising: pump the bellows (hold the mouse on them, or anywhere, or Space) until the brew shines and motes of its colour lift off it, and keep it so. Steam and spitting: too hot. Dull and still: too cool."
				: stage == Stage.Adding ? "Adding: drop each brass token from the tray into the brew (click it, or E) while the brew shines. " + (3 - added) + " to go."
				: "Setting: keep the dark point on the coloured square of the brass mirror till the sand runs out. The bellows push it toward Fire (up), the water jug toward Water (down), the whisk toward Air (right), the salt toward Earth (left). Hold one, or use the arrow keys.";
			float hh = Ui.small.CalcHeight(new GUIContent(ask), Screen.width - u * 8f) + u * 0.6f;
			var hr = new Rect(u * 0.5f, Screen.height - hh - u * 0.4f, Screen.width - u * 7f, hh);
			GUI.Box(hr, GUIContent.none, box);
			GUI.Label(new Rect(hr.x + u * 0.4f, hr.y + u * 0.3f, hr.width - u * 0.8f, hr.height - u * 0.6f), ask, small);
			guiRects.Add(hr);
		}
	}
}
