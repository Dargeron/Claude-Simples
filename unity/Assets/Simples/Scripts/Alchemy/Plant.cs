using UnityEngine;
using UnityEngine.InputSystem;

namespace Simples.Alchemy
{
	/// A potted plant on the bench. Look at it and press E, click or tap: its
	/// magical part (root, berry, flower or seed) goes into the pouch, and the
	/// game says what the part carries, in words. It bears a few cuttings a night
	/// (Rules.PartsPerNight) and grows them back by the next dusk.
	public class Plant : MonoBehaviour
	{
		public string plantName;
		public Material ink, living;
		public float reach = 2.2f;
		/// A plant bought as seed from the pedlar stays an empty pot until then.
		public bool fromSeed;

		AlchemyData.Plant data;
		Transform part, leaves;
		int parts = Rules.PartsPerNight;     // cuttings left tonight; they regrow at dusk (Game.PartsTonight)
		bool looking;
		bool Growing => !fromSeed || Game.S.seeds.Contains(plantName);

		static readonly Color Leaf = new Color(0.36f, 0.56f, 0.26f, 0.5f);

		void Start()
		{
			data = System.Array.Find(AlchemyData.Plants, p => p.name == plantName);
			Build();
			var c = gameObject.AddComponent<BoxCollider>();
			c.center = new Vector3(0, 0.22f, 0);
			c.size = new Vector3(0.3f, 0.46f, 0.3f);
			Refresh();
		}

		void Build()
		{
			var w = transform.localToWorldMatrix;
			var pot = new MeshKit(w).Paint(MeshKit.Ink(0.62f, 3), MeshKit.Uv.Lines, Vector3.up);
			pot.Cylinder(Vector3.zero, 0.085f, 0.14f, 18, 0.11f);
			pot.Paint(MeshKit.Ink(0.15f, 5), MeshKit.Uv.Lines, Vector3.right);
			pot.Cylinder(new Vector3(0, 0.12f, 0), 0.1f, 0.012f, 18);
			pot.Make("Pot", transform, ink);

			var r = new System.Random(plantName.GetHashCode());
			float F() => (float)r.NextDouble();
			var green = new MeshKit(Matrix4x4.identity).Paint(Leaf, MeshKit.Uv.None);
			int stems = plantName == "Fern" ? 7 : 5;
			for (int s = 0; s < stems; s++)
			{
				float a = s * Mathf.PI * 2 / stems + F() * 0.6f;
				float h = 0.22f + F() * 0.14f;
				Vector3 b = new Vector3(0, 0.13f, 0);
				Vector3 t = b + new Vector3(Mathf.Cos(a) * 0.08f, h, Mathf.Sin(a) * 0.08f);
				green.Rod(b, t, 0.006f, 4);
				// leaves along the stem: flat lozenges
				for (int k = 1; k <= 3; k++)
				{
					Vector3 p = Vector3.Lerp(b, t, k / 4f);
					Vector3 d = new Vector3(Mathf.Cos(a + k), 0.3f, Mathf.Sin(a + k)).normalized;
					float len = plantName == "Fern" ? 0.09f : 0.06f;
					green.Box(p + d * len * 0.5f, new Vector3(len, 0.004f, len * 0.35f), Quaternion.LookRotation(Vector3.Cross(d, Vector3.up), Vector3.up) * Quaternion.Euler(0, 90, 15));
				}
			}
			leaves = green.Make("Leaves", transform, living).transform;

			// the part that is harvested
			part = new GameObject("Part").transform;
			part.SetParent(transform, false);
			MeshKit k2;
			switch (plantName)
			{
				case "Mandrake":    // a pale, forked root heaving out of the soil
					k2 = new MeshKit(Matrix4x4.identity).Paint(new Color(0.78f, 0.66f, 0.48f, 0.5f), MeshKit.Uv.None);
					k2.Sphere(new Vector3(0, 0.16f, 0), 0.05f, 6, 10, new Vector3(1f, 1.3f, 1f));
					k2.Rod(new Vector3(-0.02f, 0.14f, 0), new Vector3(-0.06f, 0.13f, 0.03f), 0.016f);
					k2.Rod(new Vector3(0.02f, 0.14f, 0), new Vector3(0.06f, 0.13f, -0.02f), 0.016f);
					break;
				case "Wolfsbane":   // a dark tuber and tall hooded blue flowers
					k2 = new MeshKit(Matrix4x4.identity).Paint(new Color(0.42f, 0.32f, 0.5f, 0.5f), MeshKit.Uv.None);
					k2.Sphere(new Vector3(0.02f, 0.15f, 0), 0.035f, 6, 10, new Vector3(1.4f, 1f, 1f));
					for (int i = 0; i < 6; i++)
						k2.Sphere(new Vector3(0.03f * Mathf.Cos(i), 0.36f + i * 0.025f, 0.03f * Mathf.Sin(i)), 0.014f, 5, 8, new Vector3(1f, 1.4f, 1f));
					break;
				case "Belladonna":  // glossy black-purple berries
					k2 = new MeshKit(Matrix4x4.identity).Paint(new Color(0.24f, 0.1f, 0.28f, 0.5f), MeshKit.Uv.None);
					for (int i = 0; i < 7; i++)
					{
						float a = i * 2.4f;
						k2.Sphere(new Vector3(0.08f * Mathf.Cos(a), 0.25f + 0.06f * (i % 3), 0.08f * Mathf.Sin(a)), 0.016f, 6, 10);
					}
					break;
				case "Vervain":     // slender spikes of pale lilac flowers
					k2 = new MeshKit(Matrix4x4.identity).Paint(new Color(0.72f, 0.6f, 0.86f, 0.5f), MeshKit.Uv.None);
					for (int i = 0; i < 4; i++)
					{
						float a = i * 1.6f;
						Vector3 b2 = new Vector3(0.05f * Mathf.Cos(a), 0.3f, 0.05f * Mathf.Sin(a));
						for (int j = 0; j < 5; j++)
							k2.Sphere(b2 + new Vector3(0, j * 0.02f, 0), 0.008f, 4, 6);
					}
					break;
				case "Yarrow":      // flat white umbels
					k2 = new MeshKit(Matrix4x4.identity).Paint(new Color(0.94f, 0.92f, 0.84f, 0.5f), MeshKit.Uv.None);
					for (int i = 0; i < 4; i++)
					{
						float a = i * 1.7f;
						k2.Cylinder(new Vector3(0.06f * Mathf.Cos(a), 0.34f + 0.03f * i, 0.06f * Mathf.Sin(a)), 0.035f, 0.012f, 12, 0.03f);
					}
					break;
				case "Henbane":     // pale funnel flowers with dark hearts, and the seed pods under them
					k2 = new MeshKit(Matrix4x4.identity).Paint(new Color(0.86f, 0.8f, 0.5f, 0.5f), MeshKit.Uv.None);
					for (int i = 0; i < 5; i++)
					{
						float a = i * 1.9f;
						Vector3 c = new Vector3(0.07f * Mathf.Cos(a), 0.26f + 0.035f * (i % 3), 0.07f * Mathf.Sin(a));
						k2.Cylinder(c, 0.008f, 0.03f, 8, 0.024f);
					}
					k2.Paint(new Color(0.35f, 0.15f, 0.4f, 0.5f), MeshKit.Uv.None);
					for (int i = 0; i < 5; i++)
					{
						float a = i * 1.9f;
						k2.Sphere(new Vector3(0.07f * Mathf.Cos(a), 0.275f + 0.035f * (i % 3), 0.07f * Mathf.Sin(a)), 0.008f, 4, 6);
					}
					break;
				case "Mugwort":     // sprays of silver-backed leaves
					k2 = new MeshKit(Matrix4x4.identity).Paint(new Color(0.72f, 0.8f, 0.72f, 0.5f), MeshKit.Uv.None);
					for (int i = 0; i < 9; i++)
					{
						float a = i * 2.4f;
						Vector3 d = new Vector3(Mathf.Cos(a), 0.5f, Mathf.Sin(a)).normalized;
						k2.Box(new Vector3(0, 0.3f + 0.02f * (i % 4), 0) + d * 0.07f, new Vector3(0.07f, 0.004f, 0.02f), Quaternion.LookRotation(Vector3.Cross(d, Vector3.up), Vector3.up) * Quaternion.Euler(0, 90, 20));
					}
					break;
				case "Rue":         // blue-green leaf and small yellow flowers
					k2 = new MeshKit(Matrix4x4.identity).Paint(new Color(0.5f, 0.7f, 0.62f, 0.5f), MeshKit.Uv.None);
					for (int i = 0; i < 8; i++)
					{
						float a = i * 2.2f;
						k2.Sphere(new Vector3(0.07f * Mathf.Cos(a), 0.27f + 0.03f * (i % 3), 0.07f * Mathf.Sin(a)), 0.016f, 4, 6, new Vector3(1.3f, 0.5f, 1f));
					}
					k2.Paint(new Color(0.9f, 0.8f, 0.3f, 0.5f), MeshKit.Uv.None);
					for (int i = 0; i < 4; i++)
						k2.Sphere(new Vector3(0.04f * Mathf.Cos(i * 1.6f), 0.37f, 0.04f * Mathf.Sin(i * 1.6f)), 0.008f, 4, 6);
					break;
				case "Hellebore":   // a black root, and pale green nodding flowers
					k2 = new MeshKit(Matrix4x4.identity).Paint(new Color(0.22f, 0.18f, 0.2f, 0.5f), MeshKit.Uv.None);
					k2.Sphere(new Vector3(0, 0.15f, 0.02f), 0.04f, 6, 10, new Vector3(1.3f, 0.9f, 1f));
					k2.Paint(new Color(0.74f, 0.84f, 0.62f, 0.5f), MeshKit.Uv.None);
					for (int i = 0; i < 4; i++)
					{
						float a = i * 1.7f;
						k2.Sphere(new Vector3(0.07f * Mathf.Cos(a), 0.3f + 0.02f * i, 0.07f * Mathf.Sin(a)), 0.02f, 5, 8, new Vector3(1f, 0.6f, 1f));
					}
					break;
				default:            // Fern: rusty spore dots under the fronds
					k2 = new MeshKit(Matrix4x4.identity).Paint(new Color(0.62f, 0.38f, 0.18f, 0.5f), MeshKit.Uv.None);
					for (int i = 0; i < 14; i++)
					{
						float a = i * 2.39f, rr = 0.05f + (i % 4) * 0.02f;
						k2.Sphere(new Vector3(rr * Mathf.Cos(a), 0.22f + 0.04f * (i % 3), rr * Mathf.Sin(a)), 0.007f, 4, 6);
					}
					break;
			}
			k2.Make("Part", part, living);
		}

		void Update()
		{
			looking = false;
			var cam = Workplace.Cam;
			if (cam == null || Workplace.Busy)
				return;
			var ray = new Ray(cam.transform.position, cam.transform.forward);
			if (Physics.Raycast(ray, out var hit, reach) && hit.collider.GetComponentInParent<Plant>() == this)
				looking = true;
			bool tapped = false;
			var pointer = Pointer.current;
			if (pointer is Touchscreen && pointer.press.wasPressedThisFrame)
			{
				var r = cam.ScreenPointToRay(pointer.position.ReadValue());
				tapped = Physics.Raycast(r, out var h2, reach) && h2.collider.GetComponentInParent<Plant>() == this;
			}
			var kb = Keyboard.current;
			bool clicked = looking && Mouse.current != null && Mouse.current.leftButton.wasPressedThisFrame && Cursor.lockState == CursorLockMode.Locked;
			if ((looking && kb != null && kb.eKey.wasPressedThisFrame) || clicked || tapped)
				Harvest();
		}

		/// Dusk: the plant has grown its cuttings back.
		public void Regrow()
		{
			parts = Game.PartsTonight;
			Refresh();
		}

		public void SeedBought(string plant)
		{
			if (plant != plantName)
				return;
			parts = 0;          // sown tonight: it bears from the next dusk
			Refresh();
		}

		/// Show the plant as it stands: grown or an empty pot, with as much of its part as is left.
		public void Refresh()
		{
			if (part == null)
				return;
			leaves.gameObject.SetActive(Growing);
			part.gameObject.SetActive(Growing && parts > 0);
			part.localScale = Vector3.one * Mathf.Lerp(0.6f, 1f, Mathf.Clamp01(parts / (float)Rules.PartsPerNight));
		}

		public void Harvest()
		{
			if (parts <= 0 || data == null || !Growing)
				return;
			parts--;
			Refresh();
			Pouch.Add(plantName);
			Sfx.Play("snip", 0.6f);
			Pouch.News(data.name + " " + data.part + " into the pouch: Fire " + AlchemyData.Word(data.fire) + ", Water " + AlchemyData.Word(data.water) +
				", Air " + AlchemyData.Word(data.air) + ", Earth " + AlchemyData.Word(data.earth) + ".");
			Game.Touch();
		}

		void OnGUI()
		{
			if (!looking)
				return;
			string what = data != null ? data.name + " " + data.part : plantName;
			Ui.Prompt(!Growing ? "An empty pot. The pedlar sells seed."
				: parts > 0 ? Ui.Use + "cut " + what + "  (" + parts + " left tonight)"
				: data.name + ": cut bare. It grows back by dusk.");
		}
	}
}
