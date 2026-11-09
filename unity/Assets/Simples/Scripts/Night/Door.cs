using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using Simples.Alchemy;

namespace Simples
{
	/// The front door. Its upper half is a hatch: use the door and the hatch swings
	/// in on the night, the snow lane and whoever has knocked. They say what they
	/// need; the player hands out one bottle from the dresser, sends them away, or
	/// steps back to brew while they wait. The pedlar sells through the same hatch.
	/// The door stands at its marker with +z pointing out of the house.
	public class Door : Workplace
	{
		public Material ink, flame;
		public Vector3 callerSpot;          // where a caller stands, in the world

		const float Width = 1.0f, Height = 2.1f, HatchFrom = 1.16f;
		Transform hatch;
		Light spill;
		float open;                          // 0 shut, 1 open
		GameObject figure;
		Night.Visit shown, talking, confirm;
		int confirmBottle = -2;              // -2: nothing asked; -1: send away; else a bottle's place on the shelf
		bool choosing;
		string parting;
		float partingAt = -99f;
		Vector2 bottleScroll;

		protected override Vector3 ViewEye => transform.TransformPoint(new Vector3(0f, 1.56f, -0.72f));
		protected override Vector3 ViewAt => transform.TransformPoint(new Vector3(0f, 1.36f, 1.6f));
		protected override float ViewFov => 52f;

		void Start()
		{
			title = "the door";
			reach = 2.8f;
			var w = transform.localToWorldMatrix;
			// the lower half: planks, a ledge across, and a shelf on top where bottles are handed out
			var wood = new MeshKit(w).Paint(MeshKit.Ink(0.3f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.up);
			Planks(wood, 0.02f, HatchFrom - 0.03f, 0.1f);
			wood.Paint(MeshKit.Ink(0.2f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.right);
			wood.Box(new Vector3(0, 0.38f, 0.06f), new Vector3(Width - 0.06f, 0.12f, 0.04f));
			wood.Box(new Vector3(0, HatchFrom - 0.02f, 0.06f), new Vector3(Width + 0.02f, 0.035f, 0.22f));
			wood.Make("Lower door", transform, ink);
			// the hatch, hung on the left jamb, swinging into the room
			hatch = new GameObject("Hatch").transform;
			hatch.SetParent(transform, false);
			hatch.localPosition = new Vector3(-Width * 0.5f, 0f, 0.1f);
			var hw = new MeshKit(w).Paint(MeshKit.Ink(0.3f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.up);
			float x = 0.004f;
			var rr = new System.Random(5);
			while (x < Width - 0.01f)
			{
				float pw = Mathf.Min(0.15f + (float)rr.NextDouble() * 0.07f, Width - x);
				hw.Box(new Vector3(x + pw * 0.5f, (HatchFrom + Height) * 0.5f, 0f), new Vector3(pw - 0.008f, Height - HatchFrom - 0.02f, 0.05f));
				x += pw;
			}
			hw.Paint(MeshKit.Ink(0.2f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.right);
			hw.Box(new Vector3(Width * 0.5f, Height - 0.3f, -0.04f), new Vector3(Width - 0.06f, 0.1f, 0.04f));
			hw.Paint(MeshKit.Ink(0.08f, MeshKit.Iron), MeshKit.Uv.Lines, Vector3.right);
			hw.Box(new Vector3(0.14f, HatchFrom + 0.16f, -0.035f), new Vector3(0.3f, 0.035f, 0.012f));
			hw.Box(new Vector3(0.14f, Height - 0.14f, -0.035f), new Vector3(0.3f, 0.035f, 0.012f));
			hw.Box(new Vector3(Width - 0.1f, HatchFrom + 0.4f, -0.04f), new Vector3(0.12f, 0.03f, 0.03f));
			hw.Make("Hatch leaf", hatch, ink);

			var c = gameObject.AddComponent<BoxCollider>();
			c.center = new Vector3(0, Height * 0.5f, 0.05f);
			c.size = new Vector3(Width, Height, 0.25f);

			// lamplight spilling out through the open hatch
			var lg = new GameObject("Hatch light");
			lg.transform.SetParent(transform, false);
			lg.transform.localPosition = new Vector3(0.1f, 1.7f, 0.55f);
			spill = lg.AddComponent<Light>();
			spill.type = LightType.Point;
			spill.color = new Color(1f, 0.74f, 0.46f);
			spill.range = 4.5f;
			spill.intensity = 0f;
			spill.shadows = LightShadows.None;
			if (Night.Instance != null)
				Night.Instance.doorPosition = transform.position + Vector3.up * 1.2f;
		}

		void Planks(MeshKit k, float y0, float y1, float z)
		{
			float x = -Width * 0.5f + 0.004f;
			var rr = new System.Random(3);
			while (x < Width * 0.5f - 0.01f)
			{
				float pw = Mathf.Min(0.15f + (float)rr.NextDouble() * 0.07f, Width * 0.5f - x);
				k.Box(new Vector3(x + pw * 0.5f, (y0 + y1) * 0.5f, z), new Vector3(pw - 0.008f, y1 - y0, 0.05f));
				x += pw;
			}
		}

		protected override void Update()
		{
			base.Update();
			float want = Active ? 1f : 0f;
			if (!Mathf.Approximately(open, want))
			{
				open = Mathf.MoveTowards(open, want, Time.deltaTime / 0.7f);
				float e = open * open * (3 - 2 * open);
				hatch.localRotation = Quaternion.Euler(0f, 104f * e, 0f);
				spill.intensity = 2.4f * e;
			}
			// whoever is at the door stands in the snow, whether or not the hatch is open
			var night = Night.Instance;
			Night.Visit first = null;
			if (night != null)
			{
				var at = night.AtDoor();
				first = talking != null && at.Contains(talking) ? talking : at.Count > 0 ? at[0] : null;
			}
			if (first != shown && leaving == null)
			{
				if (figure != null)
					Destroy(figure);
				shown = first;
				figure = first != null ? CallerFigure.Build(first.caller.look, callerSpot, ink, flame) : null;
				if (figure != null)
					figure.transform.rotation = Quaternion.LookRotation(transform.position - callerSpot.WithY(transform.position.y), Vector3.up) * Quaternion.Euler(0, 180f, 0);
			}
			if (figure != null && leaving == null)
			{
				// they breathe, and shift their weight
				var b = figure.transform.GetChild(0);
				b.localPosition = new Vector3(Mathf.Sin(Time.time * 0.6f) * 0.012f, Mathf.Sin(Time.time * 1.7f) * 0.004f, 0f);
			}
		}

		Coroutine leaving;
		IEnumerator WalkAway(GameObject fig)
		{
			// down the lane, into the dark
			Vector3 from = fig.transform.position, away = transform.forward;
			Quaternion r0 = fig.transform.rotation, r1 = r0 * Quaternion.Euler(0, 180f, 0);
			for (float t = 0; t < 1f; t += Time.deltaTime / 4.5f)
			{
				fig.transform.rotation = Quaternion.Slerp(r0, r1, Mathf.Clamp01(t * 4f));
				fig.transform.position = from + away * (t * t * 7f) + Vector3.up * (Mathf.Abs(Mathf.Sin(t * 22f)) * 0.03f - t * t * 0.35f);
				yield return null;
			}
			Destroy(fig);
			leaving = null;
		}

		void SendOff()
		{
			if (figure != null)
			{
				leaving = StartCoroutine(WalkAway(figure));
				figure = null;
			}
			shown = null;
			talking = null;
		}

		protected override void OnEnter()
		{
			Sfx.At("creak", transform.position + Vector3.up * 1.5f, 0.8f);
			choosing = false;
			confirmBottle = -2;
			var at = Night.Instance != null ? Night.Instance.AtDoor() : new List<Night.Visit>();
			talking = at.Find(v => !v.heard) ?? (at.Count > 0 ? at[0] : null);
			if (talking != null)
				talking.heard = true;
		}

		protected override void OnExit()
		{
			Sfx.At("thunk", transform.position + Vector3.up * 1.5f, 0.6f);
		}

		// ---------------------------------------------------------------- the talk

		/// For the tests: answer whoever is at the hatch as the buttons would.
		public Night.Visit Talking => talking;
		public void Give(int bottle)
		{
			var v = talking;
			if (v == null)
				return;
			string what = bottle >= 0 ? Bottles.Label(Bottles.List[bottle]) : null;
			Night.Instance.Answer(v, bottle);
			parting = v.caller.IsPedlar ? "The pedlar shoulders the pack and goes on down the lane."
				: what != null ? "A hand comes out of the dark and takes the bottle. You will hear in the morning what it did."
				: "You shut the hatch on them. You will hear in the morning what came of it.";
			partingAt = Time.time;
			SendOff();
			choosing = false;
			confirmBottle = -2;
			var at = Night.Instance.AtDoor();
			talking = at.Count > 0 ? at[0] : null;
			if (talking != null)
				talking.heard = true;
		}

		protected override void ActiveGUI()
		{
			float u = Ui.U;
			var night = Night.Instance;
			var at = night != null ? night.AtDoor() : new List<Night.Visit>();
			if (talking != null && !at.Contains(talking))
				talking = null;
			if (talking == null && at.Count > 0 && Time.time - partingAt > 2.5f)
			{
				talking = at[0];
				talking.heard = true;
			}
			var r = new Rect(u * 1.0f, Screen.height - u * 13.2f, Screen.width * 0.56f, u * 10.6f);
			if (talking == null)
			{
				var e = new Rect(r.x, Screen.height - u * 6.4f, r.width, u * 3.8f);
				Panel(e);
				string s = Time.time - partingAt < 6f && parting != null ? parting
					: at.Count == 0 ? "Nobody is at the door. Snow, and the lights of the lane below." : "";
				GUI.Label(new Rect(e.x + u, e.y + u * 0.5f, e.width - 2 * u, e.height - u), s, Ui.label);
				return;
			}
			var c = talking.caller;
			Panel(r);
			var head = new GUIStyle(Ui.label) { font = Ui.caps != null ? Ui.caps : Ui.roman, fontSize = Ui.label.fontSize * 6 / 5 };
			GUI.Label(new Rect(r.x + u, r.y + u * 0.5f, r.width - 2 * u, u * 1.7f), c.name, head);
			string says = c.says != null ? string.Join("\n\n", c.says) : "";
			GUI.Label(new Rect(r.x + u, r.y + u * 2.3f, r.width - 2 * u, r.height - u * 5f), says, Ui.note);
			// others waiting behind them
			if (at.Count > 1)
			{
				float tx = r.x;
				foreach (var v in at)
				{
					if (v == talking)
						continue;
					string n = v.caller.name.Split(',')[0];
					var tr = new Rect(tx, r.y - u * 1.9f, u * 9f, u * 1.6f);
					if (Button(tr, "Also waiting: " + n))
					{
						talking = v;
						v.heard = true;
						choosing = false;
						confirmBottle = -2;
					}
					tx += u * 9.3f;
				}
			}

			float by = r.yMax - u * 2.2f, bx = r.x + u;
			if (c.IsPedlar)
			{
				// the pedlar's wares, on the right
				var pr = new Rect(Screen.width - u * 17f, u * 3f, u * 16f, u * 3.2f + (c.wares != null ? c.wares.Length : 0) * u * 2f);
				Panel(pr);
				GUI.Label(new Rect(pr.x + u * 0.7f, pr.y + u * 0.4f, pr.width - u * 1.4f, u * 1.6f), "The pack  ·  your purse: " + Game.S.silver + " silver", Ui.label);
				float y = pr.y + u * 2.2f;
				if (c.wares != null)
					foreach (var wre in c.wares)
					{
						bool owned = (wre.item == "trigon" && Game.S.trigon) || (wre.item.StartsWith("seed:") && Game.S.seeds.Contains(wre.item.Substring(5)));
						GUI.enabled = wre.stock > 0 && !owned && Game.S.silver >= wre.price;
						string t = wre.text + ": " + wre.price + " silver" + (owned ? " (bought)" : wre.stock <= 0 ? " (gone)" : wre.stock > 1 ? "  (" + wre.stock + " left)" : "");
						if (Button(new Rect(pr.x + u * 0.7f, y, pr.width - u * 1.4f, u * 1.7f), t))
							night.Buy(wre);
						GUI.enabled = true;
						y += u * 2f;
					}
				if (Button(new Rect(bx, by, u * 9f, u * 1.7f), "Nothing more tonight"))
					Give(-1);
				return;
			}

			if (confirmBottle != -2)
			{
				string q = confirmBottle >= 0 ? "Give " + c.name.Split(',')[0] + " the bottle of " + Bottles.Label(Bottles.List[confirmBottle]) + "?" : "Send " + c.name.Split(',')[0] + " away with nothing?";
				GUI.Label(new Rect(bx, by - u * 1.7f, r.width - 2 * u, u * 1.6f), q, Ui.italic);
				if (Button(new Rect(bx, by, u * 8f, u * 1.7f), confirmBottle >= 0 ? "Hand it over" : "Shut the hatch"))
					Give(confirmBottle);
				if (Button(new Rect(bx + u * 8.4f, by, u * 6f, u * 1.7f), "Not yet"))
					confirmBottle = -2;
				return;
			}
			if (Button(new Rect(bx, by, u * 7.4f, u * 1.7f), choosing ? "Keep the bottles" : "Give a bottle"))
				choosing = !choosing;
			if (Button(new Rect(bx + u * 7.8f, by, u * 9.4f, u * 1.7f), "Send them away with nothing"))
				confirmBottle = -1;
			GUI.Label(new Rect(bx + u * 17.8f, by, r.xMax - bx - u * 18.4f, u * 1.7f), "<i>or step back: they will wait till dawn</i>", new GUIStyle(Ui.small) { alignment = TextAnchor.MiddleLeft });

			if (choosing)
			{
				int n = Bottles.List.Count;
				var pr = new Rect(Screen.width - u * 15f, u * 3f, u * 14f, Mathf.Min(u * 3f + Mathf.Max(1, n) * u * 2f, Screen.height - u * 8f));
				Panel(pr);
				GUI.Label(new Rect(pr.x + u * 0.7f, pr.y + u * 0.4f, pr.width - u * 1.4f, u * 1.6f), "On the dresser", Ui.label);
				if (n == 0)
					GUI.Label(new Rect(pr.x + u * 0.7f, pr.y + u * 2f, pr.width - u * 1.4f, u * 3f), "<i>Nothing is bottled yet.</i>", Ui.label);
				var view = new Rect(pr.x + u * 0.5f, pr.y + u * 2.1f, pr.width - u, pr.height - u * 2.6f);
				bottleScroll = GUI.BeginScrollView(view, bottleScroll, new Rect(0, 0, view.width - u, n * u * 2f));
				for (int i = 0; i < n; i++)
					if (GUI.Button(new Rect(0, i * u * 2f, view.width - u * 1.2f, u * 1.7f), Bottles.Label(Bottles.List[i]), Ui.button))
						confirmBottle = i;
				GUI.EndScrollView();
			}
		}
	}

	static class VectorBits
	{
		public static Vector3 WithY(this Vector3 v, float y) => new Vector3(v.x, y, v.z);
	}
}
