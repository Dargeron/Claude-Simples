using System.Collections.Generic;
using UnityEngine;

namespace Simples.Alchemy
{
	/// A clay pot on the bench, and whatever grows in it (Garden keeps the state; this shows it and
	/// answers the player). Look at it and press E, click or tap:
	///   a bearing plant: cut one of its parts (count the berries, flowers or roots: that is what it gives tonight);
	///   an empty pot, with a seed in the pouch: sow it;
	///   the seed lying in the saucer: pick it up.
	/// The watering can waters it. The soil darkens as it wets; the plant droops when thirsty and yellows
	/// when drowned.
	public class Pot : MonoBehaviour
	{
		public int index;
		public Material ink, living;
		public float reach = 2.2f;

		Transform plantRoot, partsRoot, seedTr;
		MeshFilter soil, leaves;
		readonly List<GameObject> parts = new List<GameObject>();
		string builtPlant;
		int builtLook = -1;
		float shownWet = -1f;
		Garden.Mood shownMood = (Garden.Mood)(-1);
		bool looking, lookingAtSeed;
		float cutAt = -9f;

		const float SoilY = 0.125f;
		public static readonly Color LeafGreen = new Color(0.36f, 0.56f, 0.26f, 0.5f);

		PotSave P => Garden.Pot(index);
		public PotSave State => P;

		void Awake() { useGUILayout = false; }

		void Start()
		{
			var w = transform.localToWorldMatrix;
			var pot = new MeshKit(w).Paint(MeshKit.Ink(0.62f, 3), MeshKit.Uv.Lines, Vector3.up);
			pot.Cylinder(Vector3.zero, 0.085f, 0.14f, 18, 0.11f);
			pot.Paint(MeshKit.Ink(0.15f, 5), MeshKit.Uv.Lines, Vector3.right);
			pot.Cylinder(new Vector3(0, 0.12f, 0), 0.1f, 0.012f, 18);
			// the saucer under it, where water stands and seed falls
			pot.Paint(MeshKit.Ink(0.5f, 3), MeshKit.Uv.Lines, Vector3.up);
			pot.Cylinder(new Vector3(0, -0.004f, 0), 0.13f, 0.016f, 20, 0.14f);
			pot.Make("Pot", transform, ink);
			var s = new MeshKit(w).Paint(MeshKit.Ink(0.4f, 6), MeshKit.Uv.Lines, Vector3.right);
			s.Cylinder(new Vector3(0, SoilY - 0.004f, 0), 0.098f, 0.008f, 18);
			soil = s.Make("Soil", transform, ink).GetComponent<MeshFilter>();

			plantRoot = new GameObject("Plant").transform;
			plantRoot.SetParent(transform, false);
			plantRoot.localPosition = new Vector3(0, SoilY, 0);

			// a seed, when one has been set, lies in the saucer
			var sk = new MeshKit(Matrix4x4.identity).Paint(new Color(0.55f, 0.4f, 0.24f, 0.5f), MeshKit.Uv.None);
			sk.Sphere(Vector3.zero, 0.014f, 5, 8, new Vector3(1.4f, 0.8f, 1f));
			sk.Sphere(new Vector3(0.018f, 0.002f, 0.008f), 0.011f, 5, 8, new Vector3(1.3f, 0.8f, 1f));
			var sg = sk.Make("Seed", transform, living);
			seedTr = sg.transform;
			seedTr.localPosition = new Vector3(0.105f, 0.016f, -0.04f);
			var sc = sg.AddComponent<SphereCollider>();
			sc.radius = 0.045f;

			var c = gameObject.AddComponent<BoxCollider>();
			c.center = new Vector3(0, 0.22f, 0);
			c.size = new Vector3(0.28f, 0.46f, 0.28f);
			Refresh();
		}

		/// Bring the model in line with the garden's state (after a dawn, a load, a cut, a sowing).
		public void Refresh()
		{
			if (plantRoot == null)
				return;
			var p = P;
			int look = Garden.Empty(p) ? -1 : p.stage < Garden.Bearing ? p.stage : (p.vigour <= 2 ? 2 : 3);
			if (p.plant != builtPlant || look != builtLook)
				Rebuild(p, look);
			for (int i = 0; i < parts.Count; i++)
				parts[i].SetActive(p.stage == Garden.Bearing && i < p.parts);
			seedTr.gameObject.SetActive(p.seed);
			shownWet = -1f;
			shownMood = (Garden.Mood)(-1);
			ShowWater();
		}

		void Rebuild(PotSave p, int look)
		{
			foreach (Transform t in plantRoot)
				Destroy(t.gameObject);
			parts.Clear();
			leaves = null;
			builtPlant = p.plant;
			builtLook = look;
			if (look < 0)
				return;
			if (look == Garden.Sown)
			{
				// a little mound where the seed went in
				var m = new MeshKit(transform.localToWorldMatrix).Paint(MeshKit.Ink(0.3f, 6), MeshKit.Uv.Lines, Vector3.right);
				m.Sphere(new Vector3(0, 0.002f, 0), 0.03f, 4, 8, new Vector3(1f, 0.3f, 1f));
				m.Make("Mound", plantRoot, ink);
				return;
			}
			var made = PlantShapes.Make(p.plant, look, plantRoot, living);
			leaves = made.leaves;
			parts.AddRange(made.parts);
		}

		/// The soil's tone follows its wetness; the leaves droop or yellow by the plant's mood.
		void ShowWater()
		{
			var p = P;
			float w = Mathf.Round(Mathf.Clamp01(p.wet) * 40f) / 40f;
			if (!Mathf.Approximately(w, shownWet))
			{
				shownWet = w;
				// above 0.45 the print shows bare paper: dry soil is lightly hatched, wet soil is black
				float tone = Mathf.Lerp(0.44f, 0.05f, w);
				PlantShapes.Paint(soil, MeshKit.Ink(tone, 6));
			}
			if (leaves == null || p.stage == Garden.Sown)
				return;
			var mood = Garden.MoodOf(p);
			if (mood == shownMood)
				return;
			shownMood = mood;
			Color c = LeafGreen;
			float droop = 0f;
			switch (mood)
			{
				case Garden.Mood.Thirsty: c = new Color(0.46f, 0.55f, 0.3f, 0.5f); droop = 10f; break;
				case Garden.Mood.Parched: c = new Color(0.58f, 0.55f, 0.34f, 0.5f); droop = 22f; break;
				case Garden.Mood.Wet: c = new Color(0.52f, 0.6f, 0.24f, 0.5f); break;
				case Garden.Mood.Sodden: c = new Color(0.72f, 0.68f, 0.26f, 0.5f); droop = 8f; break;
			}
			PlantShapes.Paint(leaves, c);
			leaves.transform.localRotation = Quaternion.Euler(droop, 0f, droop * 0.4f);
			leaves.transform.localScale = new Vector3(1f, 1f - droop / 90f, 1f);
		}

		void Update()
		{
			looking = lookingAtSeed = false;
			if (Workplace.Cam == null || Workplace.Busy)
				return;
			if (P.wet != shownWet)
				ShowWater();
			looking = Look.At(this, reach);
			if (!looking || WateringCan.InHand)
				return;
			lookingAtSeed = P.seed && Look.Hit != null && Look.Hit.transform == seedTr;
			if (!Look.Used(this, reach))
				return;
			if (lookingAtSeed)
				TakeSeed();
			else if (P.stage == Garden.Bearing && P.parts > 0)
				Cut();
			else if (Garden.Empty(P) && Game.S.seedsHeld.Count > 0)
				Sow(Game.S.seedsHeld[Game.S.seedsHeld.Count - 1]);
			else if (P.seed)
				TakeSeed();
		}

		/// Cut one part: it goes into the pouch.
		public bool Cut()
		{
			var p = P;
			if (p.stage != Garden.Bearing || p.parts <= 0)
				return false;
			var data = System.Array.Find(AlchemyData.Plants, x => x.name == p.plant);
			p.parts--;
			int gone = p.parts;
			if (gone < parts.Count)
				StartCoroutine(Fly(parts[gone]));
			Pouch.Add(p.plant);
			Sfx.Play("snip", 0.6f);
			Sfx.Play("leaf_rustle", 0.9f, Random.Range(0.9f, 1.1f));
			cutAt = Time.time;
			if (data != null)
				Pouch.News(data.name + " " + data.part + " into the pouch: Fire " + AlchemyData.Word(data.fire) + ", Water " + AlchemyData.Word(data.water) +
					", Air " + AlchemyData.Word(data.air) + ", Earth " + AlchemyData.Word(data.earth) + "." + (p.parts == 0 ? " The plant is cut bare: it will be weaker tomorrow." : ""));
			Game.Touch();
			return true;
		}

		/// The cut part lifts toward the eye and is gone.
		System.Collections.IEnumerator Fly(GameObject part)
		{
			var copy = Instantiate(part, part.transform.parent);
			copy.SetActive(true);
			part.SetActive(false);
			var t = copy.transform;
			Vector3 from = t.position;
			for (float k = 0; k < 1f; k += Time.deltaTime / 0.35f)
			{
				var cam = Workplace.Cam;
				Vector3 to = cam != null ? cam.transform.position + cam.transform.forward * 0.3f - cam.transform.up * 0.25f : from;
				t.position = Vector3.Lerp(from, to, k * k) + Vector3.up * Mathf.Sin(k * Mathf.PI) * 0.08f;
				t.localScale = Vector3.one * (1f - k * 0.7f);
				yield return null;
			}
			Destroy(copy);
		}

		public bool Sow(string plant)
		{
			var p = P;
			if (!Garden.Empty(p) || !Game.S.seedsHeld.Remove(plant))
				return false;
			p.plant = plant;
			p.stage = Garden.Sown;
			p.vigour = Rules.VigourNew;
			p.parts = 0;
			p.seed = false;
			Sfx.Play("soil_pat", 0.8f);
			Pouch.News(plant + " seed sown. Keep its soil damp: it comes up at dawn, and bears the dawn after. It likes its soil " + Garden.LikingWord(plant) + ".");
			Refresh();
			Game.Touch();
			return true;
		}

		public bool TakeSeed()
		{
			var p = P;
			if (!p.seed)
				return false;
			p.seed = false;
			Game.S.seedsHeld.Add(p.plant);
			Sfx.Play("seed_rattle", 1f);
			Pouch.News(p.plant + " seed into the pouch. Sow it in an empty pot.");
			Refresh();
			Game.Touch();
			return true;
		}

		/// The can pours into this pot (wetness from 0 to 1; more runs out into the saucer).
		public void Water(float amount)
		{
			var p = P;
			p.wet = Mathf.Min(1.1f, p.wet + amount);
			ShowWater();
			if (Lesson.Instance != null)
				Lesson.Instance.Watered(this);
		}

		/// Where the can's stream lands.
		public Vector3 SoilPoint => transform.TransformPoint(new Vector3(0, SoilY, 0));

		void OnGUI()
		{
			if (!looking || WateringCan.InHand)
				return;
			var p = P;
			string text;
			if (lookingAtSeed)
				text = Ui.Use + "pick up the " + p.plant + " seed";
			else if (Garden.Empty(p))
				text = Game.S.seedsHeld.Count > 0 ? Ui.Use + "sow the " + Game.S.seedsHeld[Game.S.seedsHeld.Count - 1] + " seed" + (Game.S.seedsHeld.Count > 1 ? "  (the pouch holds " + Game.S.seedsHeld.Count + " seeds)" : "")
					: "An empty pot. A plant that is kept well sets seed; the pedlar sells some.";
			else if (p.stage == Garden.Sown)
				text = p.plant + ", sown: keep its soil damp.";
			else if (p.stage == Garden.Sprout)
				text = p.plant + ", a sprout. It bears from the next dawn. " + Garden.MoodWords(p);
			else
			{
				var data = System.Array.Find(AlchemyData.Plants, x => x.name == p.plant);
				string part = data != null ? data.part : "part";
				text = (p.parts > 0 ? Ui.Use + "cut a " + p.plant + " " + part : p.plant + ": cut bare tonight") + ".  " + Garden.MoodWords(p) + (p.seed ? " A seed lies in the saucer." : "");
			}
			Ui.Prompt(text);
		}
	}
}
