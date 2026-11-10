using System.Collections.Generic;
using UnityEngine;
using Simples.Alchemy;

namespace Simples
{
	/// E.W.'s first lesson: on the first night of a new game, a paper tag hangs on whatever is to be
	/// done next, swaying a little so the eye finds it, and a card in the corner says what to do and
	/// why, in her words. Each step ticks itself off when the game sees it done; nothing is forced, and
	/// the lesson can be put away (or begun again) from the pause page. It teaches the whole craft
	/// with the first caller's own trouble, using the book's first rhyme (Invisibility).
	public class Lesson : MonoBehaviour
	{
		public static Lesson Instance { get; private set; }
		public Material ink;

		class Step
		{
			public string title, text;
			public System.Func<bool> done;
			public System.Func<Transform[]> where;
		}

		readonly List<Step> steps = new List<Step>();
		readonly List<Transform> tags = new List<Transform>();
		int at = -1;              // the step now; -1: no lesson; steps.Count: finished
		float stepBegan;
		readonly HashSet<int> watered = new HashSet<int>();

		/// Is the lesson running?
		public bool Running => at >= 0 && at < steps.Count;
		public int StepIndex => at;
		public int StepCount => steps.Count;
		public string StepTitle => Running ? steps[at].title : "";

		const string SeenKey = "lesson_seen";

		void Awake()
		{
			Instance = this;
			useGUILayout = false;
		}

		static Night N => Night.Instance;
		// the things the tags hang on, found once (they never change while the scene lives)
		Door door;
		Pot[] pots;
		Station crock;
		CauldronGame cauldron;
		WateringCan can;
		Candle candle;
		Door TheDoor => door;
		Pot PotOf(string plant)
		{
			foreach (var p in pots)
				if (p != null && p.State.plant == plant)
					return p;
			return null;
		}
		static int Tray => AlchemyTable.Instance == null ? 0 : AlchemyTable.Instance.tokens.FindAll(t => !t.proof).Count;
		static int OnPlate => AlchemyTable.Instance == null ? 0 : AlchemyTable.Instance.tokens.FindAll(t => !t.proof && t.onPlate).Count;
		static bool Has(string plant) => Pouch.Count(plant) > 0;
		bool brewed;

		void Start()
		{
			door = FindAnyObjectByType<Door>();
			pots = FindObjectsByType<Pot>(FindObjectsSortMode.None);
			foreach (var s in FindObjectsByType<Station>(FindObjectsSortMode.None))
				if (s.path == AlchemyData.Path.Fermentation)
					crock = s;
			cauldron = FindAnyObjectByType<CauldronGame>();
			can = FindAnyObjectByType<WateringCan>();
			candle = FindAnyObjectByType<Candle>();
			var first = (System.Func<Night.Visit>)(() => N != null && N.tonight.Count > 0 ? N.tonight[0] : null);
			steps.Add(new Step
			{
				title = "Hear the knock",
				text = "Somebody is at the door. Whoever knocks at night has a trouble. Open the hatch (look at the door, and E or click) and hear them out. You need not answer yet: they wait till dawn.",
				done = () => first() != null && first().heard,
				where = () => new[] { TheDoor != null ? TheDoor.transform : null },
			});
			steps.Add(new Step
			{
				title = "Cut three plants",
				text = "My book's first rhyme makes Invisibility from three plants, each fermented: Wolfsbane, Vervain and Yarrow. Cut one of each at the bench under the west window. Count the flowers or roots on a plant: that is what it will give tonight.",
				done = () => (Has("Wolfsbane") && Has("Vervain") && Has("Yarrow")) || Tray >= 3 || brewed,
				where = () => new[] { Has("Wolfsbane") ? null : PotOf("Wolfsbane")?.transform, Has("Vervain") ? null : PotOf("Vervain")?.transform, Has("Yarrow") ? null : PotOf("Yarrow")?.transform },
			});
			steps.Add(new Step
			{
				title = "Ferment them in the crock",
				text = "Each plant is made an Ingredient at a station; the crock keeps Fire and Air. Choose a plant and Medium (one part makes one brass token), then lift the lid (click, tap or Space) at each peak of the foam. Three times, once for each plant. Each try burns a notch of the candle.",
				done = () => Tray >= 3 || OnPlate >= 3 || brewed,
				where = () => new[] { crock != null ? crock.transform : null },
			});
			steps.Add(new Step
			{
				title = "Set them on the Table",
				text = "The brass tokens wait on the Alchemy Table's tray. Click each one to lay it on its square of the map. The middle of the three points to one square: that is the potion. (The compass and the silk find the middle by hand; you need not, tonight.)",
				done = () => OnPlate >= 3 || brewed,
				where = () => new[] { AlchemyTable.Instance != null ? AlchemyTable.Instance.transform : null },
			});
			steps.Add(new Step
			{
				title = "Brew at the cauldron",
				text = "Light the fire. Pump the bellows until the brew shines and motes of its colour lift off it, and keep it so; drop the three tokens in from the tray on the rim while it shines. Then keep the dark point on its coloured square in the brass mirror, with the bellows, the jug, the whisk and the salt, till the sand runs out.",
				done = () => brewed,
				where = () => new[] { cauldron != null ? cauldron.transform : null },
			});
			steps.Add(new Step
			{
				title = "Give it, or keep it",
				text = "Bottles stand on the dresser by the door. Open the hatch and give one, or send them away with nothing. There is no right answer, only what happens: you will hear it at dawn.",
				done = () => first() != null && first().state == Night.State.Answered,
				where = () => new[] { TheDoor != null ? TheDoor.transform : null },
			});
			steps.Add(new Step
			{
				title = "Water the plants",
				text = "The plants want water, each its own measure: Mandrake, Yarrow, Henbane and Rue like it dry; Fern and Wolfsbane wet; the rest between. Take the can by the bench (E), fill it at the butt, and hold E on a pot. Pale soil is dry, black soil is wet. A plant kept to its liking, and not cut bare, gives more tomorrow.",
				done = () => watered.Count >= 2,
				where = () => new[] { WateringCan.InHand || can == null ? null : can.transform },
			});
			steps.Add(new Step
			{
				title = "Snuff the candle",
				text = "When the work is done, or the candle is burnt down, snuff it (the candle by the door) and sleep. The night ends, and the valley answers. That is all of it. The rest you will learn as I did: by doing it, and being wrong.",
				done = () => N != null && N.phase != Night.Phase.Night && N.phase != Night.Phase.Paused,
				where = () => new[] { candle != null ? candle.transform : null },
			});
			for (int i = 0; i < 3; i++)
				tags.Add(MakeTag());
		}

		Transform MakeTag()
		{
			var go = new GameObject("Lesson tag");
			var k = new MeshKit(Matrix4x4.identity).Paint(MeshKit.Ink(0.94f, 2), MeshKit.Uv.None);
			k.Box(new Vector3(0, -0.075f, 0), new Vector3(0.07f, 0.1f, 0.004f));
			k.Paint(MeshKit.Ink(0.12f, 2), MeshKit.Uv.None);
			k.Box(new Vector3(0, -0.03f, -0.003f), new Vector3(0.012f, 0.012f, 0.003f));       // the eyelet
			k.Box(new Vector3(0, -0.085f, -0.003f), new Vector3(0.045f, 0.006f, 0.002f));      // E.W.'s hand on it
			k.Box(new Vector3(0, -0.1f, -0.003f), new Vector3(0.035f, 0.006f, 0.002f));
			k.Rod(new Vector3(0, -0.03f, 0), new Vector3(0, 0.22f, 0), 0.0015f, 3);            // the string
			k.Make("Tag", go.transform, ink, false);
			go.SetActive(false);
			return go.transform;
		}

		/// Begin the lesson (a new game's first night, or from the pause page).
		public void Begin()
		{
			at = 0;
			stepBegan = Time.time;
			watered.Clear();
			brewed = false;
		}

		public void PutAway()
		{
			at = -1;
			PlayerPrefs.SetInt(SeenKey, 1);
			foreach (var t in tags)
				t.gameObject.SetActive(false);
		}

		/// Called by Night when a new game's first night begins.
		public void NewGame()
		{
			if (PlayerPrefs.GetInt(SeenKey, 0) == 0 && !Night.TestMode)
				Begin();
			else
				at = -1;
		}

		/// The garden and the cauldron tell the lesson what was done.
		public void Watered(Pot p) { if (Running) watered.Add(p.index); }
		public void Brewed() { brewed = true; }

		void Update()
		{
			if (!Running)
			{
				foreach (var t in tags)
					if (t.gameObject.activeSelf) t.gameObject.SetActive(false);
				return;
			}
			var s = steps[at];
			if (s.done())
			{
				Sfx.Play("page", 0.5f);
				at++;
				stepBegan = Time.time;
				if (at >= steps.Count)
				{
					PlayerPrefs.SetInt(SeenKey, 1);
					return;
				}
				// a step may already be done (the player ran ahead): the next frame checks it
				return;
			}
			// the tags: hung above each thing to be done, swaying
			var where = s.where();
			for (int i = 0; i < tags.Count; i++)
			{
				var target = i < where.Length ? where[i] : null;
				var tag = tags[i];
				if (target == null)
				{
					tag.gameObject.SetActive(false);
					continue;
				}
				tag.gameObject.SetActive(true);
				Vector3 top = TagPoint(target);
				tag.position = top + Vector3.up * (0.02f * Mathf.Sin(Time.time * 1.7f + i));
				var cam = Workplace.Cam;
				Vector3 face = cam != null ? cam.transform.position - tag.position : Vector3.back;
				face.y = 0f;
				if (face.sqrMagnitude > 0.001f)
					tag.rotation = Quaternion.LookRotation(-face) * Quaternion.Euler(0f, 0f, 8f * Mathf.Sin(Time.time * 1.3f + i * 2f));
			}
		}

		/// Where a tag hangs for a thing: above it, a little toward the room.
		static Vector3 TagPoint(Transform t)
		{
			var col = t.GetComponentInChildren<Collider>();
			Bounds b = col != null ? col.bounds : new Bounds(t.position, Vector3.one * 0.3f);
			if (t.GetComponent<Door>() != null)
				return t.position + Vector3.up * 1.95f;
			return new Vector3(b.center.x, b.max.y + 0.16f, b.center.z);
		}

		void OnGUI()
		{
			if (!Running || Workplace.Busy && Workplace.Current == null && !TableView.InUse)
				return;
			Ui.Begin();
			float u = Ui.U;
			var s = steps[at];
			float w = Mathf.Min(u * 17f, Screen.width * 0.36f);
			string body = s.text;
			float bh = Ui.small.CalcHeight(new GUIContent(body), w - u * 1.2f);
			// it sits at the right while walking, and low at the right while working
			bool working = Workplace.Busy;
			float h = u * 2.4f + bh + u * 1.0f;
			var r = new Rect(Screen.width - w - u * 0.5f, working ? Screen.height - h - u * 2.6f : u * 0.5f, w, h);
			if (working && r.y < u * 2.4f) r.y = u * 2.4f;
			Ui.Panel(r);
			var old = GUI.color;
			float fresh = Mathf.Clamp01((Time.time - stepBegan) / 0.4f);
			GUI.color = new Color(1, 1, 1, fresh);
			GUI.Label(new Rect(r.x + u * 0.6f, r.y + u * 0.4f, w - u * 1.2f, u * 1.2f), "<i>E.W.'s first lesson  ·  " + (at + 1) + " of " + steps.Count + "</i>", Ui.small);
			GUI.Label(new Rect(r.x + u * 0.6f, r.y + u * 1.25f, w - u * 1.2f, u * 1.4f), s.title, Ui.capsLabel);
			GUI.Label(new Rect(r.x + u * 0.6f, r.y + u * 2.4f, w - u * 1.2f, bh), body, Ui.small);
			GUI.color = old;
		}
	}
}
