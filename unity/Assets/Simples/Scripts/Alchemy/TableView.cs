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
		enum Tool { None, Compass, Thread }
		Tool tool;
		AlchemyTable.Token picked;          // first token chosen for the compass or a thread
		AlchemyTable.Token dragging;
		Vector3 dragOffset;
		bool lookingAtTable;
		string message = "";
		float messageTime;
		string result;
		int pantryPlant = -1;
		bool doubleNext;
		Vector2 pantryScroll;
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

		bool pantryOpen;
		void Say(string s) { message = s; messageTime = Time.time; }

		void Update()
		{
			var kb = Keyboard.current;
			var pointer = Pointer.current;
			if (!Active)
			{
				lookingAtTable = false;
				if (table == null || cam == null || Workplace.Current != null)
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
			Say("Drag a token from the tray onto its square.");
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

		void Press(Vector2 screen)
		{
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

		GUIStyle box, label, small, button, big;
		static Texture2D paper;

		void Styles()
		{
			if (box != null)
				return;
			paper = new Texture2D(1, 1);
			paper.SetPixel(0, 0, new Color(0.95f, 0.92f, 0.85f, 0.93f));
			paper.Apply();
			int fs = Mathf.Max(13, Screen.height / 52);
			var ink = new Color(0.21f, 0.15f, 0.11f);
			box = new GUIStyle(GUI.skin.box) { normal = { background = paper } };
			label = new GUIStyle(GUI.skin.label) { fontSize = fs, wordWrap = true, normal = { textColor = ink } };
			small = new GUIStyle(label) { fontSize = Mathf.Max(11, fs * 4 / 5) };
			big = new GUIStyle(label) { fontSize = fs * 3 / 2, alignment = TextAnchor.MiddleCenter, fontStyle = FontStyle.Bold };
			// buttons: ink on a darker paper, ink reversed out when pressed
			Texture2D Flat(Color c) { var t = new Texture2D(1, 1); t.SetPixel(0, 0, c); t.Apply(); return t; }
			var face = Flat(new Color(0.86f, 0.8f, 0.68f, 0.97f));
			var hover = Flat(new Color(0.8f, 0.72f, 0.58f, 0.97f));
			var down = Flat(new Color(0.21f, 0.15f, 0.11f, 0.97f));
			button = new GUIStyle(GUI.skin.button)
			{
				fontSize = fs,
				normal = { background = face, textColor = ink },
				hover = { background = hover, textColor = ink },
				active = { background = down, textColor = new Color(0.95f, 0.92f, 0.85f) },
				focused = { background = face, textColor = ink },
				onNormal = { background = down, textColor = new Color(0.95f, 0.92f, 0.85f) },
				onHover = { background = down, textColor = new Color(0.95f, 0.92f, 0.85f) },
				border = new RectOffset(2, 2, 2, 2),
				padding = new RectOffset(fs / 2, fs / 2, fs / 4, fs / 4),
			};
		}

		void OnGUI()
		{
			Styles();
			guiRects.Clear();
			if (!Active)
			{
				if (lookingAtTable)
				{
					var r = new Rect(Screen.width * 0.3f, Screen.height * 0.62f, Screen.width * 0.4f, Screen.height * 0.06f);
					GUI.Box(r, GUIContent.none, box);
					GUI.Label(r, Application.isMobilePlatform ? "Tap the Alchemy Table to use it" : "E or click: use the Alchemy Table", new GUIStyle(label) { alignment = TextAnchor.MiddleCenter });
				}
				return;
			}
			float u = Screen.height / 30f;

			// token labels: what each is, and the square stamped on it
			foreach (var t in table.tokens)
			{
				Vector3 sp = cam.WorldToScreenPoint(t.go.transform.position + table.transform.up * 0.012f);
				if (sp.z <= 0)
					continue;
				string s = t.ing.Stamp;
				var size = small.CalcSize(new GUIContent(s));
				var r = new Rect(sp.x - size.x * 0.5f, Screen.height - sp.y - size.y - u * 0.4f, size.x + 4, size.y);
				GUI.color = new Color(1, 1, 1, 0.8f);
				GUI.Box(r, GUIContent.none, box);
				GUI.color = Color.white;
				GUI.Label(r, s, small);
			}

			// the pantry: make an Ingredient from a plant and a path
			var pr = new Rect(u * 0.4f, u * 0.4f, u * 9.5f, pantryOpen ? Screen.height - u * 0.8f : u * 1.9f);
			guiRects.Add(pr);
			GUI.Box(pr, GUIContent.none, box);
			if (GUI.Button(new Rect(pr.x + u * 0.3f, pr.y + u * 0.25f, pr.width - u * 0.6f, u * 1.4f), pantryOpen ? "Close the pantry" : "The pantry (for testing)", button))
				pantryOpen = !pantryOpen;
			if (pantryOpen)
			{
				GUILayout.BeginArea(new Rect(pr.x + u * 0.3f, pr.y + u * 1.9f, pr.width - u * 0.6f, pr.height - u * 2.2f));
				GUILayout.Label("Ingredients without the stations: for testing the Table.", small);
				doubleNext = GUILayout.Toggle(doubleNext, " Double the next Ingredient", label);
				pantryScroll = GUILayout.BeginScrollView(pantryScroll);
				var plants = AlchemyData.Plants;
				if (plants != null)
					for (int i = 0; i < plants.Length; i++)
					{
						var p = plants[i];
						if (GUILayout.Button(p.name + " " + p.part, button))
							pantryPlant = pantryPlant == i ? -1 : i;
						if (pantryPlant != i)
							continue;
						GUILayout.Label("Fire " + AlchemyData.Word(p.fire) + " · Water " + AlchemyData.Word(p.water) + "\nAir " + AlchemyData.Word(p.air) + " · Earth " + AlchemyData.Word(p.earth), small);
						for (int k = 0; k < AlchemyData.Paths.Length; k++)
						{
							if (GUILayout.Button(AlchemyData.Paths[k] + " (keeps " + AlchemyData.PathKeeps[k] + ")", button))
							{
								if (table.TrayFree <= 0)
									Say("The tray is full.");
								else
								{
									var ing = new Ingredient(p, AlchemyData.Paths[k]) { doubled = doubleNext };
									table.AddToken(ing);
									doubleNext = false;
									Say(ing.Name + ": its token is stamped " + ing.Stamp + ".");
								}
							}
						}
					}
				GUILayout.EndScrollView();
				GUILayout.EndArea();
			}

			// tools along the bottom
			float bw = u * 5f, bh = u * 1.5f, by = Screen.height - bh - u * 0.4f;
			float bx = Screen.width - (bw + u * 0.3f) * 5 - u * 0.1f;
			Rect B(int i) { var r = new Rect(bx + i * (bw + u * 0.3f), by, bw, bh); guiRects.Add(r); return r; }
			if (GUI.Button(B(0), tool == Tool.Compass ? "[Compass]" : "Compass", button)) { tool = Tool.Compass; picked = null; Say("The compass: choose two tokens on the map."); }
			if (GUI.Button(B(1), tool == Tool.Thread ? "[Silk]" : "Silk", button)) { tool = Tool.Thread; picked = null; Say("The silk: choose a token, then a nail."); }
			if (GUI.Button(B(2), "Brew", button))
			{
				if (table.tokens.FindAll(t => t.onPlate).Count != 3)
					Say("A brew takes exactly three tokens on the map.");
				else
				{
					Exit();
					Pouch.News("Three on the map: now to the cauldron, to brew them.");
				}
			}
			if (GUI.Button(B(3), zoomGoal > 0.5f ? "Whole field" : "Closer", button))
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
			}
			if (GUI.Button(B(4), "Step back", button)) Exit();

			// what the threads point at
			if (table.CrossedSquare.HasValue)
			{
				var sq = table.CrossedSquare.Value;
				var reg = AlchemyData.RegionOf(sq);
				string s = AlchemyData.SquareName(sq) + (reg != null ? "  ·  " + reg.name : "") + (table.found.Contains(sq) ? "  ·  " + AlchemyData.PotionAt(sq)?.name : "");
				var r = new Rect(Screen.width * 0.5f - u * 6, u * 0.4f, u * 12, u * 1.6f);
				guiRects.Add(r);
				GUI.Box(r, GUIContent.none, box);
				GUI.Label(r, s, big);
			}

			// a line of help or news
			if (!string.IsNullOrEmpty(message) && Time.time - messageTime < 8f)
			{
				var r = new Rect(pr.xMax + u * 0.6f, by - u * 1.9f, Screen.width - pr.xMax - u * 1.2f, u * 1.5f);
				GUI.Label(r, message, new GUIStyle(label) { alignment = TextAnchor.MiddleCenter });
			}

			// the brew's outcome
			if (result != null)
			{
				var r = new Rect(Screen.width * 0.5f - u * 7, Screen.height * 0.3f, u * 14, u * 6);
				guiRects.Add(r);
				GUI.Box(r, GUIContent.none, box);
				GUI.Label(new Rect(r.x + u * 0.5f, r.y + u * 0.4f, r.width - u, r.height - u * 2), result, new GUIStyle(big) { wordWrap = true });
				if (GUI.Button(new Rect(r.center.x - u * 2.5f, r.yMax - u * 1.8f, u * 5, u * 1.4f), "Good", button))
					result = null;
			}
		}
	}
}
