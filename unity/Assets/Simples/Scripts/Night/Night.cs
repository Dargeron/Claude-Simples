using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.SceneManagement;
using Simples.Alchemy;

namespace Simples
{
	/// The shape of the game (docs/DIRECTION.md): a title page, then night after night.
	///   Dusk: the plants have regrown, the candle is whole, the game is saved.
	///   Night: callers knock as the candle burns; each waits at the door for one bottle.
	///   Dawn (when the candle is snuffed): a note for each caller says what the answer did;
	///     silver, goodwill and reputation change; the tithe falls due.
	///   The torches come if goodwill runs out; after the last night, the epilogue.
	/// It also draws the pages between the nights.
	public class Night : MonoBehaviour
	{
		public static Night Instance { get; private set; }
		public TextAsset[] callerFiles;
		public FirstPersonWalker walker;

		public enum Phase { Title, Dusk, Night, Dawn, Over, Epilogue, Paused }
		public Phase phase = Phase.Night;
		/// A page is up: nothing in the room can be used.
		public static bool Blocking => Instance != null && Instance.phase != Phase.Night;
		/// Run by a test (-stationdemo and the rest): no title, no callers unless the test asks.
		public static bool TestMode { get; private set; }

		public enum State { Coming, AtDoor, Answered }
		public class Visit
		{
			public Caller caller;
			public State state;
			public bool heard;          // the player has opened the hatch to them
			public bool toldTruth;      // they have drunk a cup of Truth at the hatch
			public bool arrived;        // they have walked up the lane to the door
			public string given;        // a potion's name, or "none"
			public int knockAt;         // notches burnt when they knock
			public float lastKnock;
			public int knocks;
		}
		public readonly List<Visit> tonight = new List<Visit>();

		class Note { public string head, text, tail; }
		readonly List<Note> notes = new List<Note>();
		string overText;
		float nightBegan, pageBegan;
		Vector2 scroll;
		static string pending;          // what to do once the scene has loaded again: "new" or "continue"
		static bool modeSet;

		static readonly string[] Ordinal = { "", "first", "second", "third", "fourth", "fifth", "sixth", "seventh" };
		static readonly string[] Dusk =
		{
			"",
			"Snow since noon. The lane is quiet.",
			"A hard frost. The smoke stands straight up from every chimney in the lane.",
			"No moon. The priory bell rang twice at dusk, for no feast you know of.",
			"Wind from the north. Somebody has swept the snow from your step, or scuffed it.",
			"The thaw has not come. Down at the low farms there are no lights at all.",
		};
		const string Letter =
			"<i>To my pupil.</i>\n\n" +
			"The damp in the lane is bad for my chest, so I have gone up to the old hut in Harrow Wood until the thaw. " +
			"The children up there call me Mother, as children will. The house is yours now, and so is the lane.\n\n" +
			"They will come at night, because by day they are ashamed. Listen for what they need; it is not always what they ask for. " +
			"One bottle each. In the morning you will hear what you did.\n\n" +
			"The plants on the bench give what their strength allows, three cuttings each tonight; water them before you sleep, each to its own liking, and they will give more. " +
			"The candle by the door is your clock: it burns a notch each time you work a station or the cauldron, and when it is out, so is the night. Snuff it when you are done.\n\n" +
			"I have hung paper tags on things, in the order I would do them. My book is on the lectern in the corner. Half of what is in it is true.\n\n" +
			"<i>E.W.</i>";

		void Awake()
		{
			useGUILayout = false;
			Instance = this;
			if (!modeSet)
			{
				// decided once: a test may leave test mode (StartForTest), and stays out of it when the scene loads again
				modeSet = true;
				string[] a = System.Environment.GetCommandLineArgs();
				foreach (var s in a)
					if (s == "-stationdemo" || s == "-tabledemo" || s == "-inputprobe" || s == "-tour" || s == "-autocapture" || s == "-nightdemo" || s == "-testkeys")
						TestMode = true;
			}
		}

		IEnumerator Start()
		{
			Callers.Load(callerFiles);
			SetPhase(TestMode || pending != null ? Phase.Night : Phase.Title);
			yield return null;      // the Table and the rest have started
			yield return null;
			if (pending == "continue" && Game.Load())
			{
				Apply();
				BeginNight();
			}
			else if (pending == "new" || TestMode)
			{
				Game.NewGame();
				Pouch.parts.Clear();
				Bottles.Clear();        // the shelf's list is static: it outlives the scene
				if (!TestMode)
				{
					BeginNight();
					if (Lesson.Instance != null)
						Lesson.Instance.NewGame();
				}
				else
					nightBegan = Time.time;
			}
			pending = null;
		}

		void SetPhase(Phase p)
		{
			phase = p;
			pageBegan = Time.unscaledTime;
			scroll = Vector2.zero;
			if (p == Phase.Night && Workplace.Current == null && !TableView.InUse && walker != null)
			{
				walker.enabled = true;
				Cursor.lockState = CursorLockMode.Locked;
				Cursor.visible = false;
			}
		}

		// ---------------------------------------------------------------- the night

		/// Dusk: regrow, relight, save, and line up tonight's callers.
		public void BeginNight()
		{
			Game.candle = Rules.CandleNotches;
			Garden.Ensure();
			foreach (var p in FindObjectsByType<Pot>(FindObjectsSortMode.None))
				p.Refresh();
			tonight.Clear();
			int i = 0;
			foreach (var c in Callers.For(Game.S.night))
				tonight.Add(new Visit { caller = c, knockAt = c.IsPedlar ? 2 : (i++) * Rules.KnockEvery });
			Capture();
			if (!TestMode || System.Array.IndexOf(System.Environment.GetCommandLineArgs(), "-nightdemo") >= 0)
				Game.Save();
			nightBegan = Time.time;
			Game.Touch();
			if (!TestMode)
			{
				Sfx.Play("wake", 0.5f);
				SetPhase(Phase.Dusk);
			}
			else
				SetPhase(Phase.Night);
		}

		public List<Visit> AtDoor() => tonight.FindAll(v => v.state == State.AtDoor);
		public Vector3 doorPosition;

		void Knock(Visit v)
		{
			v.lastKnock = Time.time;
			v.knocks++;
			Sfx.At("knock_door", doorPosition, 1f);
			if (v.knocks == 1)
				Pouch.News("A knock at the door.");
		}

		void Update()
		{
			if (Blocking)
			{
				// a page is up: the walker rests and the pointer is free
				if (walker != null && walker.enabled)
					walker.enabled = false;
				if (Cursor.lockState != CursorLockMode.None)
				{
					Cursor.lockState = CursorLockMode.None;
					Cursor.visible = true;
				}
				return;
			}
			var kb = UnityEngine.InputSystem.Keyboard.current;
			if (kb != null && kb.escapeKey.wasPressedThisFrame && Workplace.Current == null && !TableView.InUse && !TestMode)
			{
				Pause();
				return;
			}
			int burnt = Rules.CandleNotches - Game.candle;
			foreach (var v in tonight)
			{
				if (v.state == State.Coming && burnt >= v.knockAt && Time.time - nightBegan > 3f)
				{
					v.state = State.AtDoor;
					Knock(v);
				}
				else if (v.state == State.AtDoor && !v.heard && v.knocks < 4 && Time.time - v.lastKnock > 16f)
					Knock(v);
			}
		}

		/// Esc while walking (or the HUD's button on a touch screen): the game waits.
		public void Pause()
		{
			if (phase == Phase.Night && Workplace.Current == null && !TableView.InUse)
				SetPhase(Phase.Paused);
		}

		/// Hand a caller a bottle from the shelf (index into Bottles.List), or -1 to send them away.
		public void Answer(Visit v, int bottle)
		{
			if (v.state == State.Answered)
				return;
			v.state = State.Answered;
			if (bottle >= 0 && bottle < Bottles.List.Count)
			{
				v.given = Bottles.List[bottle].potion;
				Bottles.RemoveAt(bottle);
				Sfx.Play("clink", 0.7f);
			}
			else
				v.given = "none";
			Game.Touch();
		}

		/// The pedlar's wares.
		public bool Buy(Ware w)
		{
			if (w.stock <= 0 || Game.S.silver < w.price)
				return false;
			if (w.item == "incense")
				Game.S.incense++;
			else if (w.item == "trigon")
			{
				if (Game.S.trigon) return false;
				Game.S.trigon = true;
			}
			else if (w.item.StartsWith("seed:"))
			{
				string plant = w.item.Substring(5);
				if (Game.S.seeds.Contains(plant)) return false;
				Game.S.seeds.Add(plant);
				Game.S.seedsHeld.Add(plant);
				Pouch.News(plant + " seed into the pouch. Sow it in an empty pot on the bench.");
			}
			else
				return false;
			w.stock--;
			Game.S.silver -= w.price;
			Sfx.Play("coins", 0.7f);
			Game.Touch();
			return true;
		}

		/// Snuff the candle: the night is over, and the valley answers.
		public void Sleep()
		{
			if (phase != Phase.Night)
				return;
			notes.Clear();
			bool over = false;
			var s = Game.S;
			foreach (var v in tonight)
			{
				var c = v.caller;
				if (c.IsPedlar)
					continue;
				AlchemyData.Potion potion = null;
				if (!string.IsNullOrEmpty(v.given) && v.given != "none")
					potion = System.Array.Find(AlchemyData.Potions, p => p.name == v.given);
				var e = Callers.Match(c, potion);
				s.answers.Add(new AnswerSave { caller = c.id, given = potion != null ? potion.name : "none" });
				if (e == null)
					continue;
				s.silver += e.silver;
				s.goodwill += e.goodwill;
				s.reputation += e.reputation;
				if (e.sets != null)
					foreach (var f in e.sets)
						Game.Set(f);
				string tail = e.silver > 0 ? "+" + e.silver + " silver" : e.silver < 0 ? e.silver + " silver" : "";
				if (!string.IsNullOrEmpty(e.lore) && Game.TrySq(e.lore, out var sq))
				{
					Hint(sq);
					tail += (tail.Length > 0 ? "  ·  " : "") + "a mark on the Table at " + AlchemyData.SquareName(sq);
				}
				string what = potion != null ? "You gave: " + potion.name + "." : v.state == State.Coming ? "Found the house dark." : "Sent away with nothing.";
				notes.Add(new Note { head = c.name, text = e.text, tail = what + (tail.Length > 0 ? "  ·  " + tail : "") });
				over |= e.over;
			}
			foreach (var n in Callers.AllNews)
				if (n.night == s.night && Game.Meets(n.requires, n.forbids))
					notes.Add(new Note { head = "In the lane", text = n.text });
			// the day between: the plants grow by how they were kept
			string bench = Garden.Grow();
			if (bench.Length > 0)
				notes.Add(new Note { head = "On the bench", text = bench });
			if (System.Array.IndexOf(Rules.TitheDawns, s.night) >= 0)
			{
				if (s.silver >= Rules.Tithe)
				{
					s.silver -= Rules.Tithe;
					Game.Set("tithe_paid");
					notes.Add(new Note { head = "The tithe", text = "The bailiff's man came at first light for the manor's tithe: five silver. You had it.", tail = "-" + Rules.Tithe + " silver" });
				}
				else
				{
					s.silver = 0;
					s.goodwill -= 1;
					Game.Set("tithe_missed");
					notes.Add(new Note { head = "The tithe", text = "The bailiff's man came at first light for the manor's tithe: five silver. You did not have it. He took what coin there was, and the copper kettle, and the lane watched him carry it off." });
				}
			}
			s.silver = Mathf.Max(0, s.silver);
			s.goodwill = Mathf.Min(s.goodwill, Rules.MaxGoodwill);
			Sfx.Play("sleep", 0.6f);
			if (s.goodwill <= 0 || over)
			{
				overText = "They came up the lane a little after midnight, with torches. You knew every face.\n\n" +
					"The house burned until morning. In the spring somebody will find a brass table in the ashes, and not know what it was for.";
				PlayerPrefs.SetInt("deaths", PlayerPrefs.GetInt("deaths", 0) + 1);
				notes.Add(new Note { head = "", text = Mood(s.goodwill, s.reputation) });
				SetPhase(Phase.Dawn);
				dawnLeadsTo = Phase.Over;
				return;
			}
			notes.Add(new Note { head = "", text = Mood(s.goodwill, s.reputation) });
			dawnLeadsTo = s.night >= Rules.LastNight ? Phase.Epilogue : Phase.Dusk;
			s.night++;
			Game.Touch();
			SetPhase(Phase.Dawn);
		}
		Phase dawnLeadsTo;

		/// How the valley holds the house: the only way goodwill and reputation are ever shown.
		public static string Mood(int goodwill, int reputation)
		{
			string g = goodwill >= 7 ? "There was a loaf on your step this morning, still warm, and nobody near."
				: goodwill >= 5 ? "They nod to you at the well."
				: goodwill >= 3 ? "The talk at the well stops when you come, and starts again behind you."
				: goodwill >= 1 ? "Shutters close along the lane as you pass. Somebody has chalked a cross on your door."
				: "Nobody in the lane will look at you. Towards evening, men begin to gather by the church.";
			string r = reputation >= 4 ? " They know your name at the manor now, and in the next valley, and it is not always said kindly."
				: reputation >= 2 ? " Your name has gone up the valley as far as the priory."
				: reputation >= 1 ? " People have begun to tell a story about you."
				: "";
			return g + r;
		}

		// ---------------------------------------------------------------- what is kept from night to night

		/// Marks a square where lore or incense says a potion lies.
		public static void Hint(Vector2Int sq)
		{
			string k = Game.Sq(sq);
			if (!Game.S.hints.Contains(k))
				Game.S.hints.Add(k);
			if (AlchemyTable.Instance != null)
				AlchemyTable.Instance.MarkHint(sq);
		}

		/// Gather the room into the save: tokens, the pouch, the bottles.
		void Capture()
		{
			var s = Game.S;
			s.tokens.Clear();
			if (AlchemyTable.Instance != null)
				foreach (var t in AlchemyTable.Instance.tokens)
					if (!t.proof)
						s.tokens.Add(new TokenSave { plant = t.ing.plant.name, path = t.ing.path.ToString(), doubled = t.ing.doubled, onPlate = t.onPlate });
			s.pouch.Clear();
			foreach (var kv in Pouch.parts)
				if (kv.Value > 0)
					s.pouch.Add(new PouchSave { plant = kv.Key, count = kv.Value });
			s.bottles.Clear();
			foreach (var b in Bottles.List)
				s.bottles.Add(new BottleSave { potion = b.potion, unknown = b.unknown });
		}

		/// Put a loaded save back into the room.
		void Apply()
		{
			var s = Game.S;
			var table = AlchemyTable.Instance;
			if (table != null)
			{
				foreach (var t in new List<AlchemyTable.Token>(table.tokens))
					table.Remove(t);
				foreach (var t in s.tokens)
				{
					var plant = System.Array.Find(AlchemyData.Plants, p => p.name == t.plant);
					if (plant == null || !System.Enum.TryParse(t.path, out AlchemyData.Path path))
						continue;
					var tok = table.AddToken(new Ingredient(plant, path) { doubled = t.doubled });
					if (t.onPlate)
						table.SetOnPlate(tok, true);
				}
				foreach (var k in s.found)
					if (Game.TrySq(k, out var sq))
						table.MarkFound(sq, false);
				foreach (var k in s.hints)
					if (Game.TrySq(k, out var sq))
						table.MarkHint(sq);
				foreach (var k in s.misses)
					if (Game.TrySq(k, out var sq))
						table.MarkMiss(sq);
				foreach (var k in s.chalk)
				{
					var bits = k.Split(':');
					if (bits.Length == 2 && Game.TrySq(bits[0], out var sq) && int.TryParse(bits[1], out int kind))
						table.SetChalk(sq, kind, false);
				}
			}
			Pouch.parts.Clear();
			foreach (var p in s.pouch)
				Pouch.parts[p.plant] = p.count;
			Bottles.Clear();
			foreach (var b in s.bottles)
				Bottles.Add(b.potion, b.unknown, false);
			Garden.Ensure();
			foreach (var p in FindObjectsByType<Pot>(FindObjectsSortMode.None))
				p.Refresh();
		}

		static void Reload(string then)
		{
			pending = then;
			Workplace.Forget();
			SceneManager.LoadScene(SceneManager.GetActiveScene().buildIndex);
		}

		// ---------------------------------------------------------------- the pages

		void OnGUI()
		{
			if (!Blocking)
				return;
			Ui.Begin();
			GUI.depth = -10;
			float u = Ui.U;
			float age = Time.unscaledTime - pageBegan;
			Ui.Page = true;
			switch (phase)
			{
				case Phase.Title: TitlePage(u); break;
				case Phase.Dusk: DuskPage(u, age); break;
				case Phase.Dawn: DawnPage(u, age); break;
				case Phase.Over: OverPage(u, age); break;
				case Phase.Epilogue: EpiloguePage(u, age); break;
				case Phase.Paused: PausedPage(u); break;
			}
			Ui.Page = false;
		}

		static Rect Page(float u, float widthUnits, float heightUnits)
		{
			var r = new Rect(Screen.width * 0.5f - u * widthUnits * 0.5f, Screen.height * 0.5f - u * heightUnits * 0.5f, u * widthUnits, u * heightUnits);
			Ui.Panel(r);
			return r;
		}

		void TitlePage(float u)
		{
			if (titleArt == null && !titleTried)
			{
				titleTried = true;
				titleArt = Resources.Load<Texture2D>("Title");
			}
			if (titleArt != null)
			{
				// the picture fills the screen, cropped to it
				float sa = Screen.width / (float)Screen.height, ta = titleArt.width / (float)titleArt.height;
				var uv = sa > ta ? new Rect(0, (1 - ta / sa) * 0.5f, 1, ta / sa) : new Rect((1 - sa / ta) * 0.5f, 0, sa / ta, 1);
				GUI.DrawTextureWithTexCoords(new Rect(0, 0, Screen.width, Screen.height), titleArt, uv);
			}
			else
				Ui.Sheet(0.45f);
			var r = Page(u, 22, 17);
			GUI.Label(new Rect(r.x, r.y + u * 1.6f, r.width, u * 4), "Simples", Ui.title);
			GUI.Label(new Rect(r.x, r.y + u * 5.4f, r.width, u * 1.6f), "<i>The Witch's Night</i>", Ui.centre);
			GUI.Label(new Rect(r.x + u * 2, r.y + u * 7.4f, r.width - u * 4, u * 3), "People come to the door at night and ask for magic. What you brew for them, and whom you turn away, decides who lives.", Ui.centre);
			float y = r.y + u * 11f;
			if (Game.HasSave)
			{
				if (Ui.Button(new Rect(r.center.x - u * 5, y, u * 10, u * 1.8f), "Go on with the winter"))
					Reload("continue");
				y += u * 2.2f;
			}
			if (Ui.Button(new Rect(r.center.x - u * 5, y, u * 10, u * 1.8f), Game.HasSave ? "Begin again, at the first night" : "Begin"))
			{
				Game.DeleteSave();
				Reload("new");
			}
			GUI.Label(new Rect(r.x, r.yMax - u * 1.6f, r.width, u * 1.2f), "<i>a prototype  ·  " + Application.version + "</i>", Ui.smallCentre);
		}

		Texture2D titleArt;
		bool titleTried;

		void DuskPage(float u, float age)
		{
			Ui.Sheet(Mathf.Lerp(1f, 0.5f, Mathf.Clamp01(age / 1.5f)));
			int n = Game.S.night;
			bool first = n == 1;
			var r = Page(u, first ? 27 : 20, first ? 27.5f : 9);
			GUI.Label(new Rect(r.x, r.y + u * 0.9f, r.width, u * 2), "The " + Ordinal[Mathf.Clamp(n, 1, 7)] + " night", Ui.big);
			GUI.Label(new Rect(r.x + u * 1.5f, r.y + u * 3.1f, r.width - u * 3, u * 2.2f), "<i>" + Dusk[Mathf.Clamp(n, 1, Dusk.Length - 1)] + "</i>", Ui.centre);
			if (first)
				GUI.Label(new Rect(r.x + u * 2f, r.y + u * 5.6f, r.width - u * 4, r.height - u * 8.4f), Letter, Ui.label);
			if (Ui.Button(new Rect(r.center.x - u * 4, r.yMax - u * 2.5f, u * 8, u * 1.7f), "Light the candle"))
			{
				Sfx.Play("page", 0.6f);
				// the night begins where the candle was lit: by the door
				if (walker != null)
					TestKeys.GoTo(walker, 6);
				SetPhase(Phase.Night);
				nightBegan = Time.time;
			}
		}

		void DawnPage(float u, float age)
		{
			Ui.Sheet(Mathf.Clamp01(age / 1.2f) * 0.85f, false);
			var r = Page(u, 30, 26);
			GUI.Label(new Rect(r.x, r.y + u * 0.8f, r.width, u * 2), "Dawn", Ui.big);
			GUI.Label(new Rect(r.x, r.y + u * 2.5f, r.width, u * 1.3f), "<i>what was pushed under the door, and what the lane is saying</i>", Ui.smallCentre);
			var area = new Rect(r.x + u * 1.6f, r.y + u * 4.3f, r.width - u * 3.2f, r.height - u * 7.6f);
			float w = area.width - u * 1.2f, h = 0;
			var head = Ui.capsLabel;
			var tail = Ui.smallItalic;
			foreach (var n in notes)
				h += (n.head != "" ? head.CalcHeight(new GUIContent(n.head), w) : 0) + Ui.note.CalcHeight(new GUIContent(n.text), w) + (string.IsNullOrEmpty(n.tail) ? 0 : tail.CalcHeight(new GUIContent(n.tail), w)) + u * 1.0f;
			scroll = Ui.BeginScroll(area, scroll, h);
			float y = 0;
			foreach (var n in notes)
			{
				if (n.head != "")
				{
					float hh = head.CalcHeight(new GUIContent(n.head), w);
					GUI.Label(new Rect(0, y, w, hh), n.head, head);
					y += hh;
				}
				float th = Ui.note.CalcHeight(new GUIContent(n.text), w);
				GUI.Label(new Rect(0, y, w, th), n.text, Ui.note);
				y += th;
				if (!string.IsNullOrEmpty(n.tail))
				{
					float lh = tail.CalcHeight(new GUIContent(n.tail), w);
					GUI.Label(new Rect(0, y, w, lh), n.tail, tail);
					y += lh;
				}
				y += u * 1.0f;
			}
			Ui.EndScroll();
			GUI.Label(new Rect(r.x + u * 1.6f, r.yMax - u * 2.7f, u * 10, u * 1.7f), "Purse: " + Game.S.silver + " silver", Ui.labelLeft);
			if (age > 1f && Ui.Button(new Rect(r.xMax - u * 9.6f, r.yMax - u * 2.7f, u * 8, u * 1.7f), dawnLeadsTo == Phase.Dusk ? "Sleep through the day" : "Go on"))
			{
				Sfx.Play("page", 0.6f);
				if (dawnLeadsTo == Phase.Dusk)
					BeginNight();
				else
					SetPhase(dawnLeadsTo);
			}
		}

		void OverPage(float u, float age)
		{
			Ui.Sheet(1f);
			var r = Page(u, 24, 16);
			GUI.Label(new Rect(r.x, r.y + u * 1.0f, r.width, u * 2), "The torches", Ui.big);
			GUI.Label(new Rect(r.x + u * 2, r.y + u * 3.6f, r.width - u * 4, u * 7), overText, Ui.note);
			float y = r.yMax - u * 4.9f;
			if (age > 1.5f && Game.HasSave && Ui.Button(new Rect(r.center.x - u * 6, y, u * 12, u * 1.8f), "Wake at the last dusk, and choose again"))
				Reload("continue");
			if (age > 1.5f && Ui.Button(new Rect(r.center.x - u * 6, y + u * 2.2f, u * 12, u * 1.8f), "Begin again, at the first night"))
			{
				Game.DeleteSave();
				Reload("new");
			}
		}

		void PausedPage(float u)
		{
			Ui.Sheet(0.5f);
			var r = Page(u, 20, 21.4f);
			GUI.Label(new Rect(r.x, r.y + u * 0.9f, r.width, u * 2), "The night waits", Ui.big);
			float y = r.y + u * 3.6f, x = r.center.x - u * 6.5f, w = u * 13f;
			var kb = UnityEngine.InputSystem.Keyboard.current;
			if (Ui.Button(new Rect(x, y, w, u * 1.8f), "Go on") || (kb != null && kb.escapeKey.wasPressedThisFrame && Time.unscaledTime - pageBegan > 0.3f))
				SetPhase(Phase.Night);
			if (Ui.Button(new Rect(x, y + u * 2.3f, w, u * 1.8f), Ambience.musicOn ? "Music: on" : "Music: off"))
				Ambience.musicOn = !Ambience.musicOn;
			if (Ui.Button(new Rect(x, y + u * 4.6f, w, u * 1.8f), "Back to the title"))
				Reload(null);
			if (Ui.Button(new Rect(x, y + u * 6.9f, w, u * 1.8f), "Leave the game"))
				Application.Quit();
			var lesson = Lesson.Instance;
			if (lesson != null && Ui.Button(new Rect(x, y + u * 9.2f, w, u * 1.8f), lesson.Running ? "Put E.W.'s lesson away" : "Begin E.W.'s lesson again"))
			{
				if (lesson.Running) lesson.PutAway();
				else lesson.Begin();
			}
			var mid = Ui.smallCentre;
			string how = Application.isMobilePlatform
				? "A finger on the left half of the screen walks; on the right half it looks. Tap a thing to use it; hold a finger on a pot to water it or pick off greenfly."
				: "W, A, S, D or the arrows walk; the mouse looks; Shift hurries. E or a click uses what you look at; holding E pours the can or picks off greenfly; Q sets the can down. Esc steps back from a workplace, and brings this page.";
			GUI.Label(new Rect(r.x + u, y + u * 11.4f, r.width - 2 * u, u * 3.2f), how, mid);
			GUI.Label(new Rect(r.x + u, r.yMax - u * 2.6f, r.width - 2 * u, u * 2f), "<i>The game is saved at each dusk. Leaving now, this night begins again.</i>", mid);
		}

		void EpiloguePage(float u, float age)
		{
			Ui.Sheet(1f);
			var r = Page(u, 30, 26);
			GUI.Label(new Rect(r.x, r.y + u * 0.8f, r.width, u * 2), "The thaw", Ui.big);
			var sb = new System.Text.StringBuilder();
			foreach (var n in Callers.Epilogue)
				if (Game.Meets(n.requires, n.forbids))
					sb.Append(n.text).Append("\n\n");
			sb.Append("<i>Here the first chapter ends. The winter is not over, and neither is the valley's need of you.</i>");
			var area = new Rect(r.x + u * 1.6f, r.y + u * 3.4f, r.width - u * 3.2f, r.height - u * 6.6f);
			float w = area.width - u * 1.2f;
			float h = Ui.note.CalcHeight(new GUIContent(sb.ToString()), w);
			scroll = Ui.BeginScroll(area, scroll, h);
			GUI.Label(new Rect(0, 0, w, h), sb.ToString(), Ui.note);
			Ui.EndScroll();
			if (age > 1.5f && Ui.Button(new Rect(r.center.x - u * 6, r.yMax - u * 2.7f, u * 12, u * 1.8f), "Begin again, knowing what you know"))
			{
				Game.DeleteSave();
				Reload("new");
			}
		}

		// ---------------------------------------------------------------- for the tests

		public int NoteCount => notes.Count;
		public string NotesText()
		{
			var sb = new System.Text.StringBuilder();
			foreach (var n in notes)
				sb.Append(n.head).Append(": ").Append(n.text).Append(string.IsNullOrEmpty(n.tail) ? "" : " [" + n.tail + "]").Append(" | ");
			return sb.ToString();
		}
		/// Leave whatever page is up, as its button would.
		public void TurnPage()
		{
			if (phase == Phase.Dusk)
			{
				SetPhase(Phase.Night);
				nightBegan = Time.time - 10f;
			}
			else if (phase == Phase.Dawn)
			{
				if (dawnLeadsTo == Phase.Dusk) BeginNight();
				else SetPhase(dawnLeadsTo);
			}
		}
		/// What the torches page's buttons do.
		public void WakeAtLastDusk() => Reload("continue");
		public void BeginAgain()
		{
			Game.DeleteSave();
			Reload("new");
		}

		public void StartForTest()
		{
			TestMode = false;
			Game.NewGame();
			Pouch.parts.Clear();
			BeginNight();
		}
	}
}
