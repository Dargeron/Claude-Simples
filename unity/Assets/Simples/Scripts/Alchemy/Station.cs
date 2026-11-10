using UnityEngine;

namespace Simples.Alchemy
{
	/// A path's station (docs/MINIGAMES.md): choose a plant part from the pouch and
	/// a difficulty, play about ten seconds, and a made Ingredient's token goes to
	/// the Alchemy Table's tray.
	///   Easy: 2 parts in, 1 Ingredient out, wide margins.
	///   Medium: 1 in, 1 out.  Hard: 1 in, 2 out, narrow margins.
	/// Failure spends the parts. Every try burns a notch of the night candle
	/// (Rules.StationCost). Each path's minigame is a subclass.
	public abstract class Station : Workplace
	{
		public AlchemyData.Path path;
		public Material ink, metal, living, glass, flame;
		public enum Level { Easy, Medium, Hard }

		protected enum Phase { Choosing, Playing, Done }
		protected Phase phase;
		protected Level level;
		protected float playTime;           // seconds since the game began
		protected bool bot;                 // played by the test demo
		string chosen;
		string outcome;
		MiniInput last;
		Vector2 listScroll;

		/// Margins and speeds read this: 0 on Easy, 0.5 on Medium, 1 on Hard.
		protected float Hardness => level == Level.Easy ? 0f : level == Level.Medium ? 0.5f : 1f;

		protected abstract void Build();
		protected abstract void Begin();
		/// One frame of play. Return null while playing, or the end: (true, "...") or (false, "...").
		protected abstract (bool, string)? Tick(MiniInput input);
		/// What a perfect hand would do this frame (for the test demo).
		protected abstract MiniInput BotInput();
		/// Cues drawn over the scene while playing.
		protected virtual void PlayGUI() { }
		/// A one-line reminder of how to play.
		protected abstract string HowTo { get; }

		public bool Playing => phase == Phase.Playing;
		public bool Finished => phase == Phase.Done;
		public string Outcome => outcome;

		protected virtual void Start()
		{
			if (Fx.ink == null) { Fx.ink = ink; Fx.living = living; Fx.metal = metal; }
			ApparatusKit.Use(ink, glass, living, flame);
			Build();
			// a station is never quite silent: its fire, or the crock working (heard only close by)
			string murmur = path == AlchemyData.Path.Fermentation ? "simmer_loop" : path == AlchemyData.Path.Trituration ? null : "fire_loop";
			if (murmur != null)
				Sfx.Loop(murmur, transform, path == AlchemyData.Path.Fermentation ? 0.08f : 0.12f, 1f, 3f);
			var c = gameObject.GetComponent<BoxCollider>();
			if (c == null)
			{
				// a box round the apparatus, in the station's own (turned) space
				c = gameObject.AddComponent<BoxCollider>();
				var b = new Bounds(Vector3.zero, Vector3.zero);
				foreach (var r in GetComponentsInChildren<Renderer>())
				{
					var wb = r.bounds;
					for (int i = 0; i < 8; i++)
						b.Encapsulate(transform.InverseTransformPoint(wb.center + Vector3.Scale(wb.extents, new Vector3((i & 1) * 2 - 1, (i & 2) - 1, (i & 4) / 2 - 1))));
				}
				c.center = b.center;
				c.size = b.size + Vector3.one * 0.06f;
			}
		}

		protected override void OnEnter()
		{
			phase = Phase.Choosing;
			outcome = null;
		}

		protected override void OnExit()
		{
			if (phase == Phase.Playing)
				phase = Phase.Choosing;   // walking away abandons the attempt (the parts are already spent)
		}

		/// What the level buttons do (and the input probe, which can't press them).
		public void Choose(string plant, Level lvl) => Play(plant, lvl);

		/// For the test demo: put a part in the pouch, choose it and play perfectly.
		public void PlayAsBot(string plant, Level lvl)
		{
			bot = true;
			Pouch.Add(plant, lvl == Level.Easy ? 2 : 1);
			Play(plant, lvl);
		}

		void Play(string plant, Level lvl)
		{
			int need = lvl == Level.Easy ? 2 : 1;
			if (!TrayHas(lvl) || Pouch.Count(plant) < need)
				return;
			if (!Game.Burn(Rules.StationCost))
			{
				Pouch.News("The candle is out. Snuff it by the door, and sleep.");
				return;
			}
			Pouch.Take(plant, need);
			Sfx.Play("rustle1", 0.5f);
			chosen = plant;
			level = lvl;
			phase = Phase.Playing;
			playTime = 0f;
			last = new MiniInput { held = true };   // a held button from the click on "Begin" doesn't count
			Begin();
		}

		float nextLife;

		protected override void Update()
		{
			base.Update();
			Life();
		}

		/// Now and then, when one is near and not at work, the station shows it is alive: the coals settle
		/// with a crackle and a spark, the crock's bubbles pop, the still drips, the aludel ticks as it cools.
		void Life()
		{
			if (Time.time < nextLife || Cam == null || Busy)
				return;
			nextLife = Time.time + Random.Range(4f, 10f);
			if ((Cam.transform.position - transform.position).sqrMagnitude > 3.5f * 3.5f)
				return;
			Vector3 at = transform.TransformPoint(Mouth);
			switch (path)
			{
				case AlchemyData.Path.Calcination:
				case AlchemyData.Path.Decoction:
					Sfx.At(Random.value < 0.5f ? "crackle1" : "crackle3", at, 0.35f);
					Fx.Sparks(transform.position + Vector3.up * 0.02f, 3, 0.5f);
					break;
				case AlchemyData.Path.Fermentation:
					Sfx.At("plop", at, 0.2f);
					break;
				case AlchemyData.Path.Distillation:
					Sfx.At("drip_2", at, 0.2f);
					break;
				case AlchemyData.Path.Sublimation:
					Sfx.At("pendulum_tock", at, 0.25f);
					break;
			}
		}

		/// The modelled body of this station's apparatus (ApparatusKit), or null: then build the old shapes.
		protected Transform Model(string piece, System.Collections.Generic.Dictionary<string, Vector3> anchors = null) => ApparatusKit.Attach(piece, transform, anchors);

		/// Where the struck token jumps from, and where smoke rises when a try is spoiled (station space).
		protected virtual Vector3 Mouth => new Vector3(0f, 0.2f, 0f);

		System.Collections.IEnumerator SecondToken(Vector3 at)
		{
			yield return new WaitForSeconds(0.35f);
			Sfx.Play("stamp", 0.5f, 1.1f);
			Fx.Token(at + Vector3.right * 0.05f);
		}

		/// Room on the Table's tray for what this level makes.
		static bool TrayHas(Level lvl) => AlchemyTable.Instance == null || AlchemyTable.Instance.TrayFree >= (lvl == Level.Hard ? 2 : 1);

		protected override void ActiveUpdate()
		{
			if (phase != Phase.Playing)
				return;
			playTime += Time.deltaTime;
			var input = bot ? BotInput() : MiniInput.Read(last);
			if (!bot && input.press && OverGui(input.pos))
				input.press = false;
			last = input;
			var end = Tick(input);
			if (end == null)
				return;
			phase = Phase.Done;
			var (won, why) = end.Value;
			Vector3 mouth = transform.TransformPoint(Mouth);
			if (won)
			{
				Sfx.Play("success_chime_soft", 0.7f);
				Sfx.Play("stamp", 0.55f);
				Fx.Token(mouth);
				if (level == Level.Hard)
					StartCoroutine(SecondToken(mouth));
			}
			else
			{
				Sfx.Play("fail_thud_soft", 0.8f);
				Fx.Steam(mouth, 6, 0.07f, true);
			}
			if (won)
			{
				var plant = System.Array.Find(AlchemyData.Plants, p => p.name == chosen);
				int n = level == Level.Hard ? 2 : 1;
				string stamp = "";
				for (int i = 0; i < n; i++)
				{
					var ing = new Ingredient(plant, path);
					stamp = ing.Stamp;
					if (AlchemyTable.Instance != null)
						AlchemyTable.Instance.AddToken(ing);
				}
				outcome = why + "\n" + plant.name + " " + plant.part + ", " + AlchemyData.PathPast[(int)path] + (n > 1 ? " (two)" : "") +
					": the token is stamped " + stamp + " and waits on the Table's tray.";
			}
			else
				outcome = why + "\nThe " + (level == Level.Easy ? "parts are" : "part is") + " spent.";
		}

		protected override void ActiveGUI()
		{
			float u = Ui.U;
			var title = AlchemyData.Paths[(int)path] + " (keeps " + AlchemyData.PathKeeps[(int)path] + ")";
			var tr = new Rect(Screen.width * 0.5f - u * 9, u * 0.4f, u * 18, u * 1.6f);
			Panel(tr);
			GUI.Label(tr, title, big);
			if (phase == Phase.Choosing)
			{
				var r = new Rect(u, u * 2.4f, u * 14f, Screen.height - u * 5f);
				Panel(r);
				float x = r.x + u * 0.6f, w = r.width - u * 1.2f, y = r.y + u * 0.5f;
				float hh = small.CalcHeight(new GUIContent(HowTo), w);
				GUI.Label(new Rect(x, y, w, hh), HowTo, small);
				y += hh + u * 0.4f;
				bool lit = Game.candle >= Rules.StationCost;
				string head = lit ? "Each try burns a notch of the candle (" + Game.candle + " left)." : "The candle is out: no more work tonight.";
				hh = label.CalcHeight(new GUIContent(head), w);
				GUI.Label(new Rect(x, y, w, hh), head, label);
				y += hh;
				if (lit)
				{
					const string levels = "<i>Easy: two parts for one Ingredient. Medium: one for one. Hard: one for two.</i>";
					hh = small.CalcHeight(new GUIContent(levels), w);
					GUI.Label(new Rect(x, y, w, hh), levels, small);
					y += hh;
				}
				y += u * 0.3f;
				if (!TrayHas(Level.Medium))
				{
					GUI.Label(new Rect(x, y, w, u * 2.4f), "The Table's tray is full: brew or put away some tokens first.", small);
					y += u * 2.5f;
				}
				var have = new System.Collections.Generic.List<AlchemyData.Plant>();
				foreach (var p in AlchemyData.Plants)
					if (Pouch.Count(p.name) > 0)
						have.Add(p);
				float rowH = u * 3.7f;
				var area = new Rect(x, y, w, r.yMax - y - u * 0.5f);
				listScroll = Ui.BeginScroll(area, listScroll, Mathf.Max(1, have.Count) * rowH);
				for (int i = 0; i < have.Count; i++)
				{
					var p = have[i];
					int n = Pouch.Count(p.name);
					GUI.Label(new Rect(0, i * rowH, w, u * 1.6f), p.name + " " + p.part + " ×" + n, label);
					float bw = (w - u * 1.0f) / 3f;
					int k = 0;
					foreach (Level lv in System.Enum.GetValues(typeof(Level)))
					{
						int need = lv == Level.Easy ? 2 : 1;
						GUI.enabled = n >= need && TrayHas(lv) && Game.candle >= Rules.StationCost;
						if (Ui.Button(new Rect(k * (bw + u * 0.2f), i * rowH + u * 1.65f, bw, u * 1.6f), lv.ToString(), false, p.name + ":" + lv))
							Play(p.name, lv);
						GUI.enabled = true;
						k++;
					}
				}
				if (have.Count == 0)
					GUI.Label(new Rect(0, 0, w, u * 3f), "The pouch is empty. Cut a plant on the bench under the west window.", label);
				Ui.EndScroll();
			}
			else if (phase == Phase.Playing)
			{
				var hr = new Rect(u * 0.5f, Screen.height - u * 2.1f, Screen.width - u * 7f, u * 1.7f);
				GUI.Box(hr, GUIContent.none, box);
				GUI.Label(new Rect(hr.x + u * 0.4f, hr.y, hr.width - u * 0.8f, hr.height), HowTo, Ui.labelLeft);
				PlayGUI();
			}
			else
			{
				var r = new Rect(Screen.width * 0.5f - u * 9, Screen.height * 0.3f, u * 18, u * 7);
				Panel(r);
				GUI.Label(new Rect(r.x + u * 0.6f, r.y + u * 0.4f, r.width - u * 1.2f, r.height - u * 2.4f), outcome, Ui.centre);
				if (Button(new Rect(r.center.x - u * 2.6f, r.yMax - u * 1.9f, u * 5.2f, u * 1.4f), "Again"))
					phase = Phase.Choosing;
			}
		}

		// ---------------------------------------------------------------- helpers for the minigames

		/// Paint every vertex of a mesh one colour (alpha 1 makes a living surface glow).
		protected static void Recolour(MeshFilter mf, Color c)
		{
			var m = mf.sharedMesh;
			int n = m.vertexCount;
			// already this colour: nothing to send to the GPU
			if (lastColour.TryGetValue(m, out var was) && was == c)
				return;
			lastColour[m] = c;
			recolourBuffer.Clear();
			for (int i = 0; i < n; i++)
				recolourBuffer.Add(c);
			m.SetColors(recolourBuffer);
		}
		static readonly System.Collections.Generic.List<Color> recolourBuffer = new System.Collections.Generic.List<Color>();
		static readonly System.Collections.Generic.Dictionary<Mesh, Color> lastColour = new System.Collections.Generic.Dictionary<Mesh, Color>();

		/// A bar for a minigame's gauge: a band to keep inside, and where the value is.
		protected void Gauge(Rect r, float value, float bandLo, float bandHi, string name, Color fill)
		{
			Panel(r);
			var inner = new Rect(r.x + 4, r.y + 4, r.width - 8, r.height - 8);
			var old = GUI.color;
			bool vertical = r.height > r.width;
			Rect Part(float a, float b) => vertical
				? new Rect(inner.x, inner.yMax - inner.height * b, inner.width, inner.height * (b - a))
				: new Rect(inner.x + inner.width * a, inner.y, inner.width * (b - a), inner.height);
			GUI.color = new Color(0.55f, 0.75f, 0.45f, 0.55f);
			GUI.DrawTexture(Part(bandLo, bandHi), Texture2D.whiteTexture);
			GUI.color = fill;
			float v = Mathf.Clamp01(value);
			GUI.DrawTexture(vertical ? Part(Mathf.Max(0, v - 0.015f), Mathf.Min(1, v + 0.015f)) : Part(Mathf.Max(0, v - 0.01f), Mathf.Min(1, v + 0.01f)), Texture2D.whiteTexture);
			GUI.color = old;
			if (!string.IsNullOrEmpty(name))
				GUI.Label(new Rect(r.x, vertical ? r.yMax + 2 : r.y - 22, Mathf.Max(r.width, 120), 24), name, small);
		}

		protected void Progress(Rect r, float value, string name)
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
