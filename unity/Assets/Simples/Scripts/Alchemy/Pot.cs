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

		Transform plantRoot, body, seedTr;
		MeshFilter soil, leaves;
		readonly List<GameObject> parts = new List<GameObject>();
		readonly List<GameObject> aphids = new List<GameObject>();
		float picking, wetSeen = -1f;
		string builtPlant;
		int builtLook = -1;
		float shownWet = -1f;
		Garden.Mood shownMood = (Garden.Mood)(-1);
		bool looking, lookingAtSeed;
		float cutAt = -9f;
		Quaternion droopRot = Quaternion.identity;
		float swayPhase;

		const float SoilY = 0.125f;
		public static readonly Color LeafGreen = new Color(0.36f, 0.56f, 0.26f, 0.5f);

		PotSave P => Garden.Pot(index);
		public PotSave State => P;

		void Awake()
		{
			useGUILayout = false;
			swayPhase = Random.value * 10f;
		}

		void Start()
		{
			var w = transform.localToWorldMatrix;
			ApparatusKit.Use(ink, null, living, null);
			if (ApparatusKit.Has("Pot") && ApparatusKit.Has("PotSoil"))
			{
				// the modelled clay pot, its saucer and its soil (the game repaints the soil as it wets)
				ApparatusKit.Attach("Pot", transform);
				ApparatusKit.Attach("PotSaucer", transform, null, false);
				soil = ApparatusKit.MeshOf(ApparatusKit.Attach("PotSoil", transform, null, false));
				if (soil != null)
				{
					// soil is indoors: no outdoor flag in its second UVs, whatever the export said
					var sm = soil.mesh;
					sm.SetUVs(1, new Vector2[sm.vertexCount]);
				}
			}
			else
			{
				var pot = new MeshKit(w).Paint(MeshKit.Ink(0.62f, 3), MeshKit.Uv.Lines, Vector3.up);
				pot.Cylinder(Vector3.zero, 0.085f, 0.14f, 18, 0.11f);
				pot.Paint(MeshKit.Ink(0.15f, 5), MeshKit.Uv.Lines, Vector3.right);
				pot.Cylinder(new Vector3(0, 0.12f, 0), 0.1f, 0.012f, 18);
				// the saucer under it, where water stands and seed falls
				pot.Paint(MeshKit.Ink(0.5f, 3), MeshKit.Uv.Lines, Vector3.up);
				pot.Cylinder(new Vector3(0, -0.004f, 0), 0.13f, 0.016f, 20, 0.14f);
				pot.Make("Pot", transform, ink);
				var s = new MeshKit(w).Paint(MeshKit.Ink(0.4f, 5), MeshKit.Uv.Lines, Vector3.right);
				s.Cylinder(new Vector3(0, SoilY - 0.004f, 0), 0.098f, 0.008f, 18);
				soil = s.Make("Soil", transform, ink).GetComponent<MeshFilter>();
			}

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
			int look = Garden.Empty(p) ? -1 : p.stage < Garden.Bearing ? p.stage : 3;
			if (p.plant != builtPlant || look != builtLook)
				Rebuild(p, look);
			for (int i = 0; i < parts.Count; i++)
				parts[i].SetActive(p.stage == Garden.Bearing && i < p.parts);
			ShowAphids(p);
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
			body = new GameObject("Body").transform;
			body.SetParent(plantRoot, false);
			if (look < 0)
				return;
			if (look == Garden.Sown)
			{
				// a little mound where the seed went in
				var m = new MeshKit(transform.localToWorldMatrix).Paint(MeshKit.Ink(0.3f, 5), MeshKit.Uv.Lines, Vector3.right);
				m.Sphere(new Vector3(0, 0.002f, 0), 0.03f, 4, 8, new Vector3(1f, 0.3f, 1f));
				m.Make("Mound", body, ink);
				return;
			}
			var made = PlantShapes.Make(p.plant, look, body, living);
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
				PlantShapes.Paint(soil, MeshKit.Ink(tone, 5));
			}
			if (leaves == null || p.stage == Garden.Sown)
				return;
			var mood = Garden.MoodOf(p);
			if (mood == shownMood)
				return;
			shownMood = mood;
			Color f = Color.white;
			float droop = 0f;
			switch (mood)
			{
				case Garden.Mood.Thirsty: f = new Color(1.12f, 1f, 0.72f); droop = 9f; break;
				case Garden.Mood.Parched: f = new Color(1.35f, 1.05f, 0.5f); droop = 20f; break;
				case Garden.Mood.Wet: f = new Color(1.2f, 1.12f, 0.6f); break;
				case Garden.Mood.Sodden: f = new Color(1.55f, 1.3f, 0.38f); droop = 7f; break;
			}
			PlantShapes.Tint(leaves, f);
			// a strong plant stands taller; a thirsty one leans and sags
			float size = p.stage == Garden.Bearing ? 0.72f + 0.07f * p.vigour : 1f;
			droopRot = Quaternion.Euler(droop, 0f, droop * 0.4f);
			body.localRotation = droopRot;
			body.localScale = new Vector3(size, size * (1f - droop / 90f), size);
		}

		void Update()
		{
			looking = lookingAtSeed = false;
			if (Workplace.Cam == null || Workplace.Busy)
				return;
			if (P.wet != wetSeen)
			{
				wetSeen = P.wet;
				ShowWater();
			}
			// the plant stirs in the draught from the window, and shakes when a part is cut
			if (body != null && builtLook > 0)
			{
				float t = Time.time + swayPhase;
				float shake = Mathf.Max(0f, 1f - (Time.time - cutAt) / 0.6f);
				body.localRotation = droopRot * Quaternion.Euler(Mathf.Sin(t * 0.9f) * 1.6f + Mathf.Sin(Time.time * 31f) * 7f * shake, 0f, Mathf.Sin(t * 0.7f + 1f) * 1.2f + Mathf.Sin(Time.time * 27f) * 5f * shake);
			}
			looking = Look.At(this, reach);
			// a finger held on a plant with greenfly picks them, wherever it is on the screen
			if (!looking && !WateringCan.InHand && P.aphids > 0 && FingerOn())
			{
				Picking(true);
				return;
			}
			if (!looking || WateringCan.InHand)
				return;
			lookingAtSeed = P.seed && Look.Hit != null && Look.Hit.transform == seedTr;
			// greenfly must be picked off before anything is cut: hold E (or a finger) on the plant
			if (P.aphids > 0 && !lookingAtSeed)
			{
				Picking(HoldingOn());
				return;
			}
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

		void Picking(bool hold)
		{
			picking = hold ? picking + Time.deltaTime : 0f;
			if (hold && Random.value < Time.deltaTime * 5f)
				Sfx.Play("crunch", 0.18f, Random.Range(1.6f, 2.0f));
			if (picking >= Rules.AphidPick)
			{
				picking = 0f;
				PickAphids();
			}
		}

		bool FingerOn()
		{
			foreach (var f in UnityEngine.InputSystem.EnhancedTouch.Touch.activeTouches)
				if (Physics.Raycast(Workplace.Cam.ScreenPointToRay(f.screenPosition), out var h, reach) && h.collider.GetComponentInParent<Pot>() == this)
					return true;
			return false;
		}

		bool HoldingOn()
		{
			var kb = UnityEngine.InputSystem.Keyboard.current;
			var m = UnityEngine.InputSystem.Mouse.current;
			if ((kb != null && kb.eKey.isPressed) || (m != null && m.leftButton.isPressed && Cursor.lockState == CursorLockMode.Locked))
				return true;
			foreach (var f in UnityEngine.InputSystem.EnhancedTouch.Touch.activeTouches)
				if (Physics.Raycast(Workplace.Cam.ScreenPointToRay(f.screenPosition), out var h, reach) && h.collider.GetComponentInParent<Pot>() == this)
					return true;
			return false;
		}

		/// Pick one colony of greenfly off the plant.
		public bool PickAphids()
		{
			var p = P;
			if (p.aphids <= 0)
				return false;
			p.aphids--;
			Sfx.Play("leaf_rustle", 1f, 1.2f);
			Fx.Splash(transform.TransformPoint(new Vector3(0f, 0.25f, 0f)), new Color(0.55f, 0.72f, 0.3f), 4, 0.3f, 0.006f);
			Pouch.News(p.aphids > 0 ? "You pick a colony of greenfly off the " + p.plant + "; there are more." : "The " + p.plant + " is clean of greenfly.");
			ShowAphids(p);
			Game.Touch();
			return true;
		}

		/// Greenfly: small pale-green specks crowding the stems, more for each colony.
		void ShowAphids(PotSave p)
		{
			if (plantRoot == null)
				return;
			int want = p.stage == Garden.Bearing ? p.aphids * 9 : 0;
			while (aphids.Count < want)
			{
				var k = new MeshKit(Matrix4x4.identity).Paint(new Color(0.62f, 0.78f, 0.34f, 0.5f), MeshKit.Uv.None);
				k.Sphere(Vector3.zero, 0.0035f, 3, 5, new Vector3(1f, 0.7f, 1.4f));
				var g = k.Make("Greenfly", plantRoot, living, false);
				int i = aphids.Count;
				float a = i * 2.39996f, h = 0.06f + (i * 0.37f % 1f) * 0.22f, r = 0.012f + (i * 0.53f % 1f) * 0.05f;
				g.transform.localPosition = new Vector3(Mathf.Cos(a) * r, h, Mathf.Sin(a) * r);
				aphids.Add(g);
			}
			for (int i = 0; i < aphids.Count; i++)
				aphids[i].SetActive(i < want);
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
			bool wasFull = p.wet >= 1f;
			p.wet = Mathf.Min(1.1f, p.wet + amount);
			ShowWater();
			if (!wasFull && p.wet >= 1f)
			{
				// it can hold no more: the water runs out into the saucer
				Sfx.Play("drip_2", 0.9f);
				Fx.Splash(transform.TransformPoint(new Vector3(0.11f, 0.01f, 0f)), new Color(0.55f, 0.66f, 0.78f), 5, 0.3f, 0.008f);
				Pouch.News("The soil can hold no more: water runs into the saucer.");
			}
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
			else if (p.aphids > 0)
				text = "Greenfly crowd the " + p.plant + "'s stems. " + (Application.isMobilePlatform ? "Hold a finger on it" : "Hold E") + " to pick them off" + (p.aphids > 1 ? " (" + p.aphids + " colonies)" : "") + "; nothing can be cut till it is clean.";
			else
			{
				var data = System.Array.Find(AlchemyData.Plants, x => x.name == p.plant);
				string part = data != null ? data.part : "part";
				text = (p.parts > 0 ? Ui.Use + "cut a " + p.plant + " " + part : p.plant + ": cut bare tonight") + ".  " + Garden.MoodWords(p) + (p.fed ? " Fed with ash tonight." : "") + (p.seed ? " A seed lies in the saucer." : "");
			}
			Ui.Prompt(text);
		}
	}
}
