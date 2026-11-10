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

		const float Width = 1.0f, Height = 2.1f, HatchFrom = 1.04f;
		Transform hatch;
		Light spill;
		float open;                          // 0 shut, 1 open
		GameObject figure;
		Night.Visit shown, talking, confirm;
		int confirmBottle = -2;              // -2: nothing asked; -1: send away; else a bottle's place on the shelf
		float askedAt;                    // when "give this?" or "send away?" was asked
		bool choosing;
		string parting;
		float partingAt = -99f;

		// the eye stands a little to the hinge side and looks past the caller's shoulder, so the
		// caller stands right of the middle, clear of the words on the left
		protected override Vector3 ViewEye => transform.TransformPoint(new Vector3(0.1f, 1.52f, -0.62f));
		protected override Vector3 ViewAt => transform.TransformPoint(new Vector3(-0.32f, 1.24f, 1.75f));
		protected override float ViewFov => 50f;
		protected override string Verb => "open";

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
				{
					figure.transform.rotation = Quaternion.LookRotation(transform.position - callerSpot.WithY(transform.position.y), Vector3.up) * Quaternion.Euler(0, 180f, 0);
					if (!first.arrived)
					{
						first.arrived = true;
						arriving = StartCoroutine(WalkUp(figure));
					}
				}
			}
			if (figure != null && leaving == null && arriving == null)
			{
				// they breathe, and shift their weight
				var b = figure.transform.GetChild(0);
				b.localPosition = new Vector3(Mathf.Sin(Time.time * 0.6f) * 0.012f, Mathf.Sin(Time.time * 1.7f) * 0.004f, 0f);
			}
		}

		Coroutine leaving, arriving;

		/// Up the lane out of the dark, to the door.
		IEnumerator WalkUp(GameObject fig)
		{
			Vector3 away = transform.forward, to = fig.transform.position;
			for (float t = 0; t < 1f; t += Time.deltaTime / 3.2f)
			{
				if (fig == null)
					break;
				float back = (1f - t) * (1f - t);
				fig.transform.position = to + away * (back * 7f) + Vector3.up * (Mathf.Abs(Mathf.Sin(t * 20f)) * 0.03f * (1f - t) - back * 0.35f);
				yield return null;
			}
			if (fig != null)
				fig.transform.position = to;
			arriving = null;
		}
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
				if (arriving != null)
				{
					StopCoroutine(arriving);
					arriving = null;
				}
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
		public void TalkTo(Night.Visit v)
		{
			talking = v;
			v.heard = true;
			choosing = false;
			confirmBottle = -2;
		}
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

		/// A bottle of Truth on the shelf can be poured for a caller before answering them: they
		/// say what they were keeping back. It spends the bottle.
		bool CanOfferTruth => talking != null && !talking.toldTruth && !talking.caller.IsPedlar && Bottles.List.Exists(b => b.potion == "Truth" && !b.unknown);

		public void OfferTruth()
		{
			if (!CanOfferTruth)
				return;
			Bottles.RemoveAt(Bottles.List.FindIndex(b => b.potion == "Truth" && !b.unknown));
			talking.toldTruth = true;
			Sfx.Play("splash", 0.4f);
		}

		static readonly Dictionary<string, Texture2D> portraits = new Dictionary<string, Texture2D>();

		/// The caller's woodcut, if there is one in Resources/Portraits: by id ("agnes_child"),
		/// else by the id's first word ("agnes" for "agnes_widow").
		void Portrait(Caller c, float u)
		{
			if (!portraits.TryGetValue(c.id, out var tex))
			{
				tex = Resources.Load<Texture2D>("Portraits/" + c.id);
				if (tex == null)
					tex = Resources.Load<Texture2D>("Portraits/" + c.id.Split('_')[0]);
				portraits[c.id] = tex;
			}
			if (tex == null)
				return;
			float h = u * 11f, w = h * tex.width / tex.height, m = u * 0.35f;
			var r = new Rect(Screen.width - w - u * 1.2f - 2 * m, u * 1.2f, w + 2 * m, h + 2 * m);
			Panel(r);
			GUI.DrawTexture(new Rect(r.x + m, r.y + m, w, h), tex, ScaleMode.ScaleToFit);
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
			float w = Mathf.Min(Screen.width * 0.4f, u * 20f), x = u, pad = u * 0.9f;
			if (talking == null)
			{
				string s = Time.time - partingAt < 6f && parting != null ? parting
					: at.Count == 0 ? "Nobody is at the door. Snow, and the lights of the lane below." : "";
				float eh = Ui.label.CalcHeight(new GUIContent(s), w - 2 * pad) + 2 * pad;
				var e = new Rect(x, u * 2.2f, w, eh);
				Panel(e);
				GUI.Label(new Rect(e.x + pad, e.y + pad, e.width - 2 * pad, e.height - 2 * pad), s, Ui.label);
				return;
			}
			var c = talking.caller;
			Portrait(c, u);
			var head = new GUIStyle(Ui.label) { font = Ui.caps != null ? Ui.caps : Ui.roman, fontSize = Ui.label.fontSize * 6 / 5 };
			string says = c.says != null ? string.Join("\n\n", c.says) : "";
			if (talking.toldTruth)
				says += "\n\n<i>" + (c.truth != null && c.truth.Length > 0 ? string.Join("\n\n", c.truth)
					: "They drink, and say it all again in the same words. It was true the first time.") + "</i>";
			float saysH = Ui.note.CalcHeight(new GUIContent(says), w - 2 * pad);
			int n = Bottles.List.Count;
			int wares = c.wares != null ? c.wares.Length : 0;
			float below = c.IsPedlar ? u * 2.0f + wares * u * 2f + u * 2.2f
				: confirmBottle != -2 ? u * 4.4f
				: choosing ? u * 2.2f + Mathf.Max(1, n) * u * 2f + u * 2.2f
				: u * 5.6f + (CanOfferTruth ? u * 2f : 0f);
			float h = Mathf.Min(pad + u * 2f + saysH + u * 0.8f + below + pad, Screen.height - u * 4.6f);
			var r = new Rect(x, u * 2.2f, w, h);
			Panel(r);
			GUI.Label(new Rect(r.x + pad, r.y + pad * 0.7f, r.width - 2 * pad, u * 1.8f), c.name, head);
			GUI.Label(new Rect(r.x + pad, r.y + pad + u * 2f, r.width - 2 * pad, saysH), says, Ui.note);
			float y = r.y + pad + u * 2f + saysH + u * 0.8f, bw = r.width - 2 * pad, bx = r.x + pad;

			// others waiting behind them
			float ty = r.yMax + u * 0.4f;
			foreach (var v in at)
			{
				if (v == talking)
					continue;
				if (Button(new Rect(x, ty, w, u * 1.6f), "Also at the door: " + (v.heard ? v.caller.name.Split(',')[0] : "somebody else")))
				{
					talking = v;
					v.heard = true;
					choosing = false;
					confirmBottle = -2;
				}
				ty += u * 1.9f;
			}

			if (c.IsPedlar)
			{
				GUI.Label(new Rect(bx, y, bw, u * 1.6f), "<i>The pack. Your purse: " + Game.S.silver + " silver.</i>", Ui.label);
				y += u * 2.0f;
				if (c.wares != null)
					foreach (var wre in c.wares)
					{
						bool owned = (wre.item == "trigon" && Game.S.trigon) || (wre.item.StartsWith("seed:") && Game.S.seeds.Contains(wre.item.Substring(5)));
						GUI.enabled = wre.stock > 0 && !owned && Game.S.silver >= wre.price;
						string t = wre.text + ": " + wre.price + " silver" + (owned ? " (bought)" : wre.stock <= 0 ? " (gone)" : wre.stock > 1 ? "  (" + wre.stock + " left)" : "");
						if (Button(new Rect(bx, y, bw, u * 1.7f), t))
							night.Buy(wre);
						GUI.enabled = true;
						y += u * 2f;
					}
				if (Button(new Rect(bx, y + u * 0.2f, bw, u * 1.7f), "Nothing more tonight"))
					Give(-1);
				return;
			}

			string who = c.name.Split(',')[0];
			if (confirmBottle != -2)
			{
				string q = confirmBottle >= 0 ? "Give " + who + " the bottle of " + Bottles.Label(Bottles.List[confirmBottle]) + "?" : "Send " + who + " away with nothing?";
				GUI.Label(new Rect(bx, y, bw, u * 1.8f), "<i>" + q + "</i>", Ui.label);
				// the question comes up under the pointer: a double click or a double tap must not answer it
				GUI.enabled = Time.unscaledTime - askedAt > 0.45f;
				if (Button(new Rect(bx, y + u * 2.1f, bw * 0.56f, u * 1.7f), confirmBottle >= 0 ? "Hand it over" : "Shut the hatch"))
					Give(confirmBottle);
				GUI.enabled = true;
				if (Button(new Rect(bx + bw * 0.6f, y + u * 2.1f, bw * 0.4f, u * 1.7f), "Not yet"))
					confirmBottle = -2;
				return;
			}
			if (choosing)
			{
				GUI.Label(new Rect(bx, y, bw, u * 1.6f), n == 0 ? "<i>Nothing is bottled yet.</i>" : "<i>From the dresser:</i>", Ui.label);
				y += u * 2.0f;
				for (int i = 0; i < n && y < r.yMax - u * 4f; i++)
				{
					if (Button(new Rect(bx, y, bw, u * 1.7f), Bottles.Label(Bottles.List[i])))
					{
						confirmBottle = i;
						askedAt = Time.unscaledTime;
					}
					y += u * 2f;
				}
				if (n == 0)
					y += u * 2f;
				if (Button(new Rect(bx, y + u * 0.2f, bw, u * 1.7f), "Keep the bottles"))
					choosing = false;
				return;
			}
			if (Button(new Rect(bx, y, bw, u * 1.7f), "Give a bottle"))
				choosing = true;
			if (Button(new Rect(bx, y + u * 2f, bw, u * 1.7f), "Send them away with nothing"))
			{
				confirmBottle = -1;
				askedAt = Time.unscaledTime;
			}
			y += u * 4f;
			if (CanOfferTruth)
			{
				if (Button(new Rect(bx, y, bw, u * 1.7f), "First, pour them a cup of Truth"))
					OfferTruth();
				y += u * 2f;
			}
			GUI.Label(new Rect(bx, y - u * 0.1f, bw, u * 1.5f), "<i>or step back: they will wait till dawn</i>", new GUIStyle(Ui.small) { alignment = TextAnchor.MiddleCenter });
		}
	}

	static class VectorBits
	{
		public static Vector3 WithY(this Vector3 v, float y) => new Vector3(v.x, y, v.z);
	}
}
