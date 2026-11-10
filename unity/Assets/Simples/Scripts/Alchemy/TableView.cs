using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.InputSystem;

namespace Simples.Alchemy
{
	/// Working the Alchemy Table. Walk up to it and press E, or click (tap) it: the
	/// view settles over the plate and the pointer is free.
	/// - Drag a token from the tray onto the map. It clicks into its exact point if
	///   dropped near its stamped square; elsewhere it slides back to the tray.
	/// - The silver compass: click it, then two tokens. It opens across them and
	///   drives a nail at their exact middle.
	/// - The silk: click the spool, then a token and a nail. Two threads cross at
	///   the potion, and its square lights up.
	/// - The dish of nails clears the nails and threads.
	/// - Esc, the right button or "Step back" returns to walking.
	/// Until the path minigames exist, the pantry on the left makes Ingredients, and
	/// "Brew" sends the player to the cauldron, which brews the three tokens on the map.
	public class TableView : MonoBehaviour
	{
		public AlchemyTable table;
		public FirstPersonWalker walker;
		public Camera cam;
		public float reach = 2.6f;

		public bool Active { get; private set; }
		public static bool InUse { get; private set; }
		public static void Forget() { InUse = false; }
		enum Tool { None, Compass, Thread, Incense, Chalk }
		Tool tool;
		AlchemyTable.Token picked;          // first token chosen for the compass or a thread
		AlchemyTable.Token dragging;
		Vector3 dragOffset;
		bool lookingAtTable;
		string message = "";
		float messageTime;
		string result;
		Vector2 pressedAt;
		readonly List<Rect> guiRects = new List<Rect>();
		Vector3 walkPos;
		Quaternion walkRot;
		Coroutine moving;
		// the view over the plate, and how close it leans in (0 = the whole field, 1 = a few squares)
		Vector3 viewEye, viewAt;
		float zoom, zoomGoal;
		Vector3 focus;
		float pinchFrom = -1f;
		const float FarFov = 56f, NearFov = 17f;

		void Say(string s) { message = s; messageTime = Time.time; }

		void Update()
		{
			var kb = Keyboard.current;
			var pointer = Pointer.current;
			if (!Active)
			{
				lookingAtTable = false;
				if (table == null || cam == null || Workplace.Current != null || Night.Blocking)
					return;
				var ray = new Ray(cam.transform.position, cam.transform.forward);
				if (Physics.Raycast(ray, out var hit, reach) && hit.collider.GetComponentInParent<AlchemyTable>() == table)
					lookingAtTable = true;
				bool tapped = false;
				if (pointer is Touchscreen && pointer.press.wasPressedThisFrame)
				{
					var r = cam.ScreenPointToRay(pointer.position.ReadValue());
					tapped = Physics.Raycast(r, out var h2, reach) && h2.collider.GetComponentInParent<AlchemyTable>() == table;
				}
				bool clicked = lookingAtTable && Mouse.current != null && Mouse.current.leftButton.wasPressedThisFrame && Cursor.lockState == CursorLockMode.Locked;
				if ((lookingAtTable && kb != null && kb.eKey.wasPressedThisFrame) || clicked || tapped)
					Enter();
				return;
			}

			if ((kb != null && kb.escapeKey.wasPressedThisFrame) || (Mouse.current != null && Mouse.current.rightButton.wasPressedThisFrame))
			{
				if (tool != Tool.None || picked != null)
				{
					tool = Tool.None;
					picked = null;
					Say("");
				}
				else
					Exit();
				return;
			}
			if (kb != null && kb.f8Key.wasPressedThisFrame)
			{
				// for testing: every Ingredient's proof in the drawer
				foreach (var pl in AlchemyData.Plants)
					foreach (var pa in AlchemyData.Paths)
						if (!Game.S.proofs.Contains(pl.name + "|" + pa))
							Game.S.proofs.Add(pl.name + "|" + pa);
				Say("(testing) Every proof is in the drawer.");
			}
			if (pointer == null || moving != null)
				return;
			Vector2 pos = pointer.position.ReadValue();
			Zooming(pos);
			if (pointer.press.wasPressedThisFrame && !OverGui(pos) && UnityEngine.InputSystem.EnhancedTouch.Touch.activeTouches.Count < 2)
				Press(pos);
			if (dragging != null)
			{
				if (pointer.press.isPressed)
					Drag(pos);
				else
					Drop(pos);
			}
		}

		bool OverGui(Vector2 screen)
		{
			var p = new Vector2(screen.x, Screen.height - screen.y);
			foreach (var r in guiRects)
				if (r.Contains(p))
					return true;
			return false;
		}

		// ---------------------------------------------------------------- entering and leaving

		public void Enter()
		{
			if (Active || Workplace.Current != null)
				return;
			Active = InUse = true;
			if (walker != null)
				walker.enabled = false;
			Cursor.lockState = CursorLockMode.None;
			Cursor.visible = true;
			walkPos = cam.transform.position;
			walkRot = cam.transform.rotation;
			// stand on the near side, looking down over the plate
			viewEye = table.transform.TransformPoint(new Vector3(0, AlchemyTable.PlateTop + 1.42f, -0.8f));
			viewAt = table.transform.TransformPoint(new Vector3(0, AlchemyTable.PlateTop, -0.13f));
			zoom = zoomGoal = 0f;
			focus = viewAt;
			moving = StartCoroutine(MoveCamera(viewEye, Quaternion.LookRotation(viewAt - viewEye, table.transform.forward), FarFov, null));
			Say("Click a token on the tray to set it on its square. Then the compass, twice, and the silk, twice.");
		}

		public void Exit()
		{
			if (!Active)
				return;
			tool = Tool.None;
			picked = null;
			if (dragging != null)
			{
				table.SetOnPlate(dragging, dragging.onPlate);
				dragging = null;
			}
			zoom = zoomGoal = 0f;
			moving = StartCoroutine(MoveCamera(walkPos, walkRot, 62f, () =>
			{
				cam.transform.localPosition = new Vector3(0, 0.7f, 0);
				Active = InUse = false;
				if (walker != null)
					walker.enabled = true;
				Cursor.lockState = CursorLockMode.Locked;
				Cursor.visible = false;
			}));
		}

		IEnumerator MoveCamera(Vector3 to, Quaternion rot, float fov, System.Action done)
		{
			Vector3 p0 = cam.transform.position;
			Quaternion r0 = cam.transform.rotation;
			float f0 = cam.fieldOfView;
			for (float s = 0; s < 1f; s += Time.deltaTime / 0.6f)
			{
				float e = s * s * (3 - 2 * s);
				cam.transform.position = Vector3.Lerp(p0, to, e);
				cam.transform.rotation = Quaternion.Slerp(r0, rot, e);
				cam.fieldOfView = Mathf.Lerp(f0, fov, e);
				yield return null;
			}
			cam.transform.position = to;
			cam.transform.rotation = rot;
			cam.fieldOfView = fov;
			moving = null;
			done?.Invoke();
		}

		/// Lean in toward a map point (zoom 1) or back out to the whole field (zoom 0).
		public void ZoomTo(float z, Vector2 map)
		{
			zoomGoal = Mathf.Clamp01(z);
			if (zoomGoal > 0f)
				focus = table.MapToWorld(map);
		}

		void Zooming(Vector2 pos)
		{
			// the wheel leans in toward what is under the pointer
			if (Mouse.current != null)
			{
				float wheel = Mouse.current.scroll.ReadValue().y;
				if (Mathf.Abs(wheel) > 0.01f)
				{
					if (wheel > 0 && zoomGoal < 0.01f && MapUnder(pos, out var m))
						focus = table.MapToWorld(m);
					zoomGoal = Mathf.Clamp01(zoomGoal + Mathf.Sign(wheel) * 0.25f);
				}
			}
			// two fingers pinch in and out
			var ts = UnityEngine.InputSystem.EnhancedTouch.Touch.activeTouches;
			if (ts.Count >= 2)
			{
				float d = Vector2.Distance(ts[0].screenPosition, ts[1].screenPosition);
				if (pinchFrom < 0f)
				{
					pinchFrom = d;
					if (zoomGoal < 0.01f && MapUnder((ts[0].screenPosition + ts[1].screenPosition) * 0.5f, out var m))
						focus = table.MapToWorld(m);
				}
				zoomGoal = Mathf.Clamp01(zoomGoal + (d - pinchFrom) / (Screen.height * 0.6f));
				pinchFrom = d;
			}
			else
				pinchFrom = -1f;
			zoom = Mathf.MoveTowards(zoom, zoomGoal, Time.deltaTime * 3f);
			Vector3 at = Vector3.Lerp(viewAt, focus, Mathf.SmoothStep(0, 1, zoom));
			cam.transform.position = viewEye;
			cam.transform.rotation = Quaternion.LookRotation(at - viewEye, table.transform.forward);
			cam.fieldOfView = Mathf.Lerp(FarFov, NearFov, Mathf.SmoothStep(0, 1, zoom));
		}

		// ---------------------------------------------------------------- pointer on the Table

		TablePart PartUnder(Vector2 screen, out RaycastHit hit)
		{
			var ray = cam.ScreenPointToRay(screen);
			TablePart best = null;
			float bestD = float.MaxValue;
			hit = default;
			foreach (var h in Physics.RaycastAll(ray, 6f))
			{
				var part = h.collider.GetComponent<TablePart>();
				if (part != null && h.distance < bestD)
				{
					best = part;
					bestD = h.distance;
					hit = h;
				}
			}
			return best;
		}

		bool MapUnder(Vector2 screen, out Vector2 map)
		{
			var ray = cam.ScreenPointToRay(screen);
			var plane = new Plane(table.transform.up, table.transform.TransformPoint(new Vector3(0, AlchemyTable.PlateTop, 0)));
			map = default;
			if (!plane.Raycast(ray, out float d))
				return false;
			map = table.WorldToMap(ray.GetPoint(d));
			return true;
		}

		/// Burn a cone on the square under the pointer.
		void BurnIncense(Vector2 screen)
		{
			tool = Tool.None;
			if (!MapUnder(screen, out var m) || !AlchemyData.OnGrid(AlchemyData.SquareOf(m)))
			{
				Say("Incense burns on a square of the map.");
				return;
			}
			if (Game.S.incense <= 0)
				return;
			var sq = AlchemyData.SquareOf(m);
			Game.S.incense--;
			Sfx.Play("hiss", 0.6f);
			var at = table.Incense(sq);
			Say(at.HasValue ? "The smoke gathers over " + AlchemyData.SquareName(at.Value) + ": something lies there."
				: "The smoke thins away. Nothing lies in " + AlchemyData.SquareName(sq) + " or the eight squares round it.");
			Game.Touch();
		}

		void Press(Vector2 screen)
		{
			pressedAt = screen;
			if (tool == Tool.Incense)
			{
				BurnIncense(screen);
				return;
			}
			if (tool == Tool.Chalk)
			{
				// the player's own marks: the tool stays in hand until another is chosen
				if (MapUnder(screen, out var cm) && AlchemyData.OnGrid(AlchemyData.SquareOf(cm)))
				{
					var csq = AlchemyData.SquareOf(cm);
					string now = table.CycleChalk(csq);
					Sfx.Play("rustle2", 0.3f);
					Say(now == "" ? "Rubbed out at " + AlchemyData.SquareName(csq) + "." : "Chalked " + now + " at " + AlchemyData.SquareName(csq) + ". Chalk again to change it.");
				}
				return;
			}
			var part = PartUnder(screen, out var hit);
			if (part == null)
				return;
			switch (part.kind)
			{
				case TablePart.Kind.Compass:
					tool = Tool.Compass;
					picked = null;
					Say("The compass: choose two tokens on the map.");
					return;
				case TablePart.Kind.Thread:
					tool = Tool.Thread;
					picked = null;
					Say("The silk: choose a token, then a nail.");
					return;
				case TablePart.Kind.Clear:
					table.ClearConstruction();
					tool = Tool.None;
					picked = null;
					Say("Nails and threads taken up.");
					return;
				case TablePart.Kind.Nail:
					if (tool == Tool.Thread && picked != null)
					{
						table.Tie(picked, part.nail);
						picked = null;
						Say(table.CrossedSquare.HasValue ? "The threads cross." : "Tied. Tie another token to another nail.");
					}
					return;
				case TablePart.Kind.Token:
					var t = part.token;
					if (tool == Tool.Compass && t.onPlate)
					{
						if (picked == null || picked == t)
						{
							picked = t;
							Say("And the second token.");
						}
						else
						{
							table.Halve(picked, t);
							picked = null;
							Say("A nail at their exact middle.");
						}
						return;
					}
					if (tool == Tool.Thread && t.onPlate)
					{
						picked = t;
						Say("Now the nail to tie it to.");
						return;
					}
					// otherwise pick it up
					dragging = t;
					tool = Tool.None;
					picked = null;
					dragOffset = Vector3.zero;
					return;
			}
		}

		void Drag(Vector2 screen)
		{
			var ray = cam.ScreenPointToRay(screen);
			var plane = new Plane(table.transform.up, table.transform.TransformPoint(new Vector3(0, AlchemyTable.PlateTop + 0.025f, 0)));
			if (plane.Raycast(ray, out float d))
				dragging.go.transform.position = ray.GetPoint(d) + dragOffset;
		}

		void Drop(Vector2 screen)
		{
			var t = dragging;
			dragging = null;
			bool click = (screen - pressedAt).magnitude < Screen.height * 0.015f;
			if (t.proof)
			{
				// a proof picked up is put away, unless it was only moved back onto its square
				if (click || !MapUnder(screen, out var pm) || !AlchemyTable.NearItsPlace(t, pm))
					table.Remove(t);
				else
					table.SetOnPlate(t, true);
				return;
			}
			if (click)
			{
				// a click sends a token to its square, or back to the tray
				table.SetOnPlate(t, !t.onPlate);
				if (t.onPlate)
					Say(t.ing.Name + " rests on " + t.ing.Stamp + ".");
				Sfx.Play("clink", 0.35f);
				return;
			}
			if (!MapUnder(screen, out var m) || !AlchemyTable.OnField(m))
			{
				table.SetOnPlate(t, false);
				return;
			}
			if (AlchemyTable.NearItsPlace(t, m))
			{
				table.SetOnPlate(t, true);
				Say(t.ing.Name + " rests on " + t.ing.Stamp + ".");
			}
			else
			{
				table.SetOnPlate(t, false);
				Say("That token is stamped " + t.ing.Stamp + ".");
			}
		}

		// ---------------------------------------------------------------- brewing (for now, at once)

		/// The instant brew of the first Table prototype (the test demo still uses it).
		void Brew()
		{
			var on = table.tokens.FindAll(t => t.onPlate);
			if (on.Count != 3)
			{
				Say("A brew takes exactly three tokens on the map.");
				return;
			}
			Vector2 c = (on[0].ing.Point + on[1].ing.Point + on[2].ing.Point) / 3f;
			var sq = AlchemyData.SquareOf(c);
			var region = AlchemyData.RegionOf(sq);
			var potion = AlchemyData.PotionAt(sq);
			string where = AlchemyData.SquareName(sq) + (region != null ? ", in " + region.name : "");
			if (!AlchemyData.OnGrid(sq))
				result = "The brew boils over: it falls off the map.";
			else if (potion != null)
			{
				result = potion.name + "\n" + potion.effect + "\n(" + where + ")";
				table.MarkFound(sq);
			}
			else if (region != null && region.ring == 0)
				result = "Nothing takes form.\n(" + where + ": too little magic here)";
			else
				result = "A useless brew.\n(" + where + ": nothing lives on this square)";
			foreach (var t in on)
				table.Remove(t);
			table.ClearConstruction();
		}

		// ---------------------------------------------------------------- the screen

		static GUIStyle box => Ui.box;
		static GUIStyle label => Ui.label;
		static GUIStyle small => Ui.small;
		static GUIStyle button => Ui.button;
		static GUIStyle big => Ui.big;
		Vector2 drawerScroll;

		void OnGUI()
		{
			Ui.Begin();
			guiRects.Clear();
			if (!Active)
			{
				if (lookingAtTable && !Workplace.Busy)
					Ui.Prompt(Ui.Use + "use the Alchemy Table");
				return;
			}
			float u = Ui.U;

			// token labels: the square stamped on each (a proof's in brackets)
			foreach (var t in table.tokens)
			{
				Vector3 sp = cam.WorldToScreenPoint(t.go.transform.position + table.transform.up * 0.012f);
				if (sp.z <= 0)
					continue;
				string s = t.proof ? "(" + t.ing.Stamp + ")" : t.ing.Stamp;
				var size = small.CalcSize(new GUIContent(s));
				var r = new Rect(sp.x - size.x * 0.5f, Screen.height - sp.y - size.y - u * 0.4f, size.x + 4, size.y);
				GUI.color = new Color(1, 1, 1, 0.8f);
				GUI.Box(r, GUIContent.none, box);
				GUI.color = Color.white;
				GUI.Label(r, s, small);
			}

			// the drawer of proofs: every Ingredient made so far, to plan with for nothing
			var proofs = Game.S.proofs;
			var pr = new Rect(u * 0.4f, u * 0.4f, u * 12f, Screen.height - u * 0.8f);
			guiRects.Add(pr);
			Ui.Panel(pr);
			GUI.Label(new Rect(pr.x + u * 0.6f, pr.y + u * 0.4f, pr.width - u * 1.2f, u * 1.5f), "The drawer of proofs", new GUIStyle(label) { font = Ui.caps != null ? Ui.caps : Ui.roman });
			GUI.Label(new Rect(pr.x + u * 0.6f, pr.y + u * 1.8f, pr.width - u * 1.2f, u * 3.2f),
				proofs.Count == 0 ? "<i>Empty. Every Ingredient you make leaves its tin proof here, stamped with its square.</i>"
				: "<i>Lay proofs on the map to try a brew for nothing. A real brew wants the brass tokens.</i>", small);
			var list = new Rect(pr.x + u * 0.5f, pr.y + u * 5.2f, pr.width - u * 1.0f, pr.height - u * 8f);
			var sorted = new List<string>(proofs);
			sorted.Sort(System.StringComparer.Ordinal);
			drawerScroll = GUI.BeginScrollView(list, drawerScroll, new Rect(0, 0, list.width - u, sorted.Count * u * 1.75f));
			for (int i = 0; i < sorted.Count; i++)
			{
				var bits = sorted[i].Split('|');
				var plant = System.Array.Find(AlchemyData.Plants, x => x.name == bits[0]);
				if (plant == null || !System.Enum.TryParse(bits[1], out AlchemyData.Path path))
					continue;
				var ing = new Ingredient(plant, path);
				var laid = table.tokens.Find(t => t.proof && t.ing.plant == plant && t.ing.path == path);
				bool on = laid != null;
				bool now = GUI.Toggle(new Rect(0, i * u * 1.75f, list.width - u * 1.2f, u * 1.55f), on, plant.name + ", " + AlchemyData.PathPast[(int)path] + "  " + ing.Stamp, button);
				if (now != on)
				{
					if (on)
						table.Remove(laid);
					else
						table.AddProof(ing);
					Sfx.Play("clink", 0.35f);
				}
			}
			GUI.EndScrollView();
			if (GUI.Button(new Rect(pr.x + u * 0.5f, pr.yMax - u * 2.3f, pr.width - u, u * 1.6f), "Take up the proofs", button))
				table.ClearProofs();

			// tools along the bottom
			var tools = new List<(string name, System.Action act)>();
			tools.Add((tool == Tool.Compass ? "[Compass]" : "Compass", () => { tool = Tool.Compass; picked = null; Say("The compass: choose two tokens on the map."); }));
			tools.Add((tool == Tool.Thread ? "[Silk]" : "Silk", () => { tool = Tool.Thread; picked = null; Say("The silk: choose a token, then a nail."); }));
			if (Game.S.trigon)
				tools.Add(("Trigon", () => { Say(table.Trigon() ? "The trigon finds the middle of the three." : "The trigon wants three tokens on the map."); }));
			tools.Add((tool == Tool.Incense ? "[Incense]" : "Incense: " + Game.S.incense, () =>
			{
				if (Game.S.incense <= 0) Say("No incense. The pedlar sells cones.");
				else { tool = Tool.Incense; picked = null; Say("Incense: choose the square to burn it on. The smoke searches that square and the eight around it."); }
			}));
			tools.Add((tool == Tool.Chalk ? "[Chalk]" : "Chalk", () =>
			{
				if (tool == Tool.Chalk) { tool = Tool.None; Say("Chalk put down."); }
				else { tool = Tool.Chalk; picked = null; Say("Chalk: mark any square for yourself. A tick, a query, a cross; the game reads none of them."); }
			}));
			tools.Add(("Take up", () => { table.ClearConstruction(); tool = Tool.None; picked = null; Say("Nails and threads taken up."); }));
			tools.Add(("Brew", () =>
			{
				var on = table.tokens.FindAll(t => t.onPlate);
				if (on.Exists(t => t.proof))
					Say("Proofs only plan a brew. Make the Ingredients themselves, and take up the proofs.");
				else if (on.Count != 3)
					Say("A brew takes exactly three brass tokens on the map.");
				else
				{
					Exit();
					Pouch.News("Three on the map: now to the cauldron, to brew them.");
				}
			}));
			tools.Add((zoomGoal > 0.5f ? "Whole field" : "Closer", () =>
			{
				if (zoomGoal > 0.5f)
					zoomGoal = 0f;
				else
				{
					var on = table.tokens.FindAll(t => t.onPlate);
					Vector2 c = Vector2.zero;
					foreach (var t in on) c += t.ing.Point;
					ZoomTo(1f, on.Count > 0 ? c / on.Count : Vector2.zero);
				}
			}));
			tools.Add(("Step back", Exit));
			float bh = u * 1.6f, by = Screen.height - bh - u * 0.4f;
			float bw = Mathf.Min(u * 5f, (Screen.width - pr.xMax - u * 0.6f) / tools.Count - u * 0.25f);
			float bx = Screen.width - (bw + u * 0.25f) * tools.Count - u * 0.15f;
			for (int i = 0; i < tools.Count; i++)
			{
				var r = new Rect(bx + i * (bw + u * 0.25f), by, bw, bh);
				guiRects.Add(r);
				if (GUI.Button(r, tools[i].name, button))
					tools[i].act();
			}

			// what the threads point at
			if (table.CrossedSquare.HasValue)
			{
				var sq = table.CrossedSquare.Value;
				var reg = AlchemyData.RegionOf(sq);
				string s = AlchemyData.SquareName(sq) + (reg != null ? "  ·  " + reg.name : "")
					+ (table.found.Contains(sq) ? "  ·  " + AlchemyData.PotionAt(sq)?.name : Game.S.hints.Contains(Game.Sq(sq)) ? "  ·  something lies here" : "");
				var r = new Rect(Screen.width * 0.5f - u * 8, u * 0.4f, u * 16, u * 1.8f);
				guiRects.Add(r);
				Ui.Panel(r);
				GUI.Label(r, s, big);
			}

			// a line of help or news
			if (!string.IsNullOrEmpty(message) && Time.time - messageTime < 8f)
			{
				var r = new Rect(pr.xMax + u * 0.6f, by - u * 2.1f, Screen.width - pr.xMax - u * 1.2f, u * 1.7f);
				GUI.Box(r, GUIContent.none, box);
				GUI.Label(r, message, Ui.centre);
			}

			// the instant brew's outcome (only the Table's own test demo brews here)
			if (result != null)
			{
				var r = new Rect(Screen.width * 0.5f - u * 7, Screen.height * 0.3f, u * 14, u * 6);
				guiRects.Add(r);
				Ui.Panel(r);
				GUI.Label(new Rect(r.x + u * 0.5f, r.y + u * 0.4f, r.width - u, r.height - u * 2), result, new GUIStyle(big) { wordWrap = true });
				if (GUI.Button(new Rect(r.center.x - u * 2.5f, r.yMax - u * 1.8f, u * 5, u * 1.4f), "Good", button))
					result = null;
			}
		}
	}
}
