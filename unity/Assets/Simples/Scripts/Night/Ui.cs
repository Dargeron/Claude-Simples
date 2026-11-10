using System.Collections.Generic;
using UnityEngine;
using UnityEngine.InputSystem;

namespace Simples
{
	/// The one look of every panel: cream paper, bistre ink, IM Fell English (an
	/// old-style face cut in the 1670s; SIL Open Font Licence, in Resources/Fonts).
	/// Every OnGUI calls Ui.Begin() first and then uses these styles, so nothing in
	/// the game is drawn in Unity's default skin. Buttons and scrolling areas are
	/// Ui.Button and Ui.BeginScroll: they read the pointer from the Input System,
	/// because IMGUI's own controls get no input in a built player here.
	public static class Ui
	{
		public static readonly Color Ink = new Color(0.21f, 0.15f, 0.11f);
		public static readonly Color Paper = new Color(0.95f, 0.92f, 0.85f);
		public static readonly Color Amber = new Color(0.78f, 0.42f, 0.1f);

		public static GUIStyle box, label, small, italic, big, title, button, centre, note;
		/// Variants, made once with the rest (never make a GUIStyle in OnGUI: it is called several times a frame).
		public static GUIStyle smallCentre, labelLeft, capsLabel, capsLeft, smallItalic, head, bigWrap;
		public static Font roman, italicFont, caps;
		static int builtFor;
		static Texture2D paper, face, hover, down, dark;

		/// The unit every panel is laid out in: a thirtieth of the screen's height.
		public static float U => Screen.height / 30f;

		static Texture2D Flat(Color c)
		{
			var t = new Texture2D(1, 1) { hideFlags = HideFlags.HideAndDontSave };
			t.SetPixel(0, 0, c);
			t.Apply();
			return t;
		}

		public static void Begin()
		{
			Poll();
			if (box != null && builtFor == Screen.height)
				return;
			builtFor = Screen.height;
			if (roman == null)
			{
				roman = Resources.Load<Font>("Fonts/IMFeENrm28P");
				italicFont = Resources.Load<Font>("Fonts/IMFeENit28P");
				caps = Resources.Load<Font>("Fonts/IMFeENsc28P");
				paper = Flat(new Color(Paper.r, Paper.g, Paper.b, 0.95f));
				face = Flat(new Color(0.86f, 0.8f, 0.68f, 0.97f));
				hover = Flat(new Color(0.8f, 0.72f, 0.58f, 0.97f));
				down = Flat(new Color(Ink.r, Ink.g, Ink.b, 0.97f));
				dark = Flat(new Color(0.08f, 0.06f, 0.05f, 1f));
			}
			int fs = Mathf.Max(14, Screen.height / 44);
			box = new GUIStyle(GUI.skin.box) { normal = { background = paper }, border = new RectOffset(0, 0, 0, 0) };
			label = new GUIStyle(GUI.skin.label) { font = roman, fontSize = fs, wordWrap = true, richText = true, normal = { textColor = Ink } };
			small = new GUIStyle(label) { fontSize = Mathf.Max(12, fs * 5 / 6) };
			italic = new GUIStyle(label) { font = italicFont != null ? italicFont : roman };
			centre = new GUIStyle(label) { alignment = TextAnchor.MiddleCenter };
			note = new GUIStyle(label) { fontSize = fs * 11 / 10, padding = new RectOffset(0, 0, 0, 0) };
			big = new GUIStyle(label) { font = caps != null ? caps : roman, fontSize = fs * 3 / 2, alignment = TextAnchor.MiddleCenter };
			title = new GUIStyle(big) { fontSize = fs * 3 };
			smallCentre = new GUIStyle(small) { alignment = TextAnchor.MiddleCenter };
			labelLeft = new GUIStyle(label) { alignment = TextAnchor.MiddleLeft };
			capsLabel = new GUIStyle(label) { font = caps != null ? caps : roman };
			capsLeft = new GUIStyle(capsLabel) { alignment = TextAnchor.MiddleLeft };
			smallItalic = new GUIStyle(small) { font = italicFont != null ? italicFont : roman };
			head = new GUIStyle(capsLabel) { fontSize = fs * 6 / 5 };
			bigWrap = new GUIStyle(big) { wordWrap = true };
			button = new GUIStyle(GUI.skin.button)
			{
				font = roman, fontSize = fs, wordWrap = false, richText = true,
				normal = { background = face, textColor = Ink },
				hover = { background = hover, textColor = Ink },
				active = { background = down, textColor = Paper },
				focused = { background = face, textColor = Ink },
				onNormal = { background = down, textColor = Paper },
				onHover = { background = down, textColor = Paper },
				border = new RectOffset(2, 2, 2, 2),
				padding = new RectOffset(fs / 2, fs / 2, fs / 5, fs / 4),
			};
		}

		public static void Panel(Rect r)
		{
			GUI.Box(r, GUIContent.none, box);
			// a thin ink rule just inside the edge, as on a printed card
			var old = GUI.color;
			GUI.color = new Color(Ink.r, Ink.g, Ink.b, 0.55f);
			float t = Mathf.Max(1f, Screen.height / 700f), m = Mathf.Round(U * 0.18f);
			GUI.DrawTexture(new Rect(r.x + m, r.y + m, r.width - 2 * m, t), Texture2D.whiteTexture);
			GUI.DrawTexture(new Rect(r.x + m, r.yMax - m - t, r.width - 2 * m, t), Texture2D.whiteTexture);
			GUI.DrawTexture(new Rect(r.x + m, r.y + m, t, r.height - 2 * m), Texture2D.whiteTexture);
			GUI.DrawTexture(new Rect(r.xMax - m - t, r.y + m, t, r.height - 2 * m), Texture2D.whiteTexture);
			GUI.color = old;
		}

		/// A whole-screen sheet of dark (the night between scenes) or of paper.
		public static void Sheet(float alpha, bool ofPaper = false)
		{
			var old = GUI.color;
			GUI.color = new Color(1, 1, 1, alpha);
			GUI.DrawTexture(new Rect(0, 0, Screen.width, Screen.height), ofPaper ? paper : dark);
			GUI.color = old;
		}

		/// The prompt under the crosshair while walking: "E or click: use the cauldron".
		public static void Prompt(string text)
		{
			Begin();
			var size = centre.CalcSize(new GUIContent(text));
			var r = new Rect(Screen.width * 0.5f - size.x * 0.5f - U, Screen.height * 0.62f, size.x + 2 * U, U * 1.7f);
			GUI.Box(r, GUIContent.none, box);
			GUI.Label(r, text, centre);
		}

		public static string Use => Application.isMobilePlatform ? "Tap: " : "E or click: ";

		// ---------------------------------------------------------------- buttons and scrolling
		//
		// Unity sends IMGUI no input events in a built player when only the Input System package is
		// active (as it is here): GUI.Button would draw and never fire. So the panels draw with IMGUI
		// but read the pointer themselves, from the Input System, once a frame. Never call GUI.Button,
		// GUI.Toggle, GUILayout.Button or GUI.BeginScrollView in this project: use these.

		static int polled = -1, consumed = -1;
		static Vector2 pointer, pointerWas, pressAt;   // in GUI space: pixels, y down
		static bool pressed, held, released, moved, finger;
		static int slot = -1;                     // which touch of the screen is the one being followed
		static int pressFrame = -1, armedFrame = -2;
		static string armed;                      // the button the pointer went down on
		static float wheel;
		static bool clipping;
		static Rect clip;                         // the scroll area being drawn, in screen GUI space
		static Rect scrollArea;
		static float scrollMax, scrollAt;

		/// While a page lies over everything (the title, dawn, the pause), only its own buttons live.
		public static bool Page;

		/// Where each button was last drawn (in screen GUI space) and in which frame, by its text:
		/// for the input probe, which clicks them as a player would.
		public static readonly Dictionary<string, (Rect rect, int frame)> Drawn = new Dictionary<string, (Rect, int)>();

		static void Take(Vector2 at, bool down, bool isHeld, bool up)
		{
			pointer = new Vector2(at.x, Screen.height - at.y);
			pressed = down;
			held = isHeld;
			released = up;
		}

		/// Read the pointer, once a frame: a finger if one is on the screen, else the mouse.
		static void Poll()
		{
			if (polled == Time.frameCount)
				return;
			polled = Time.frameCount;
			pointerWas = pointer;
			pressed = held = released = false;
			wheel = 0f;
			bool got = false;
			var ts = Touchscreen.current;
			if (ts != null)
			{
				// any finger may press a button, not only the first one down (another may be walking)
				for (int i = 0; i < ts.touches.Count; i++)
					if (ts.touches[i].press.wasPressedThisFrame)
						slot = i;
				if (slot >= 0)
				{
					var t = ts.touches[slot];
					bool down = t.press.wasPressedThisFrame, on = t.press.isPressed, up = t.press.wasReleasedThisFrame;
					if (down || on || up)
					{
						Take(t.position.ReadValue(), down, on, up);
						finger = true;
						got = true;
					}
					else
						slot = -1;
				}
			}
			var m = Mouse.current;
			if (!got && m != null)
			{
				bool down = m.leftButton.wasPressedThisFrame, on = m.leftButton.isPressed, up = m.leftButton.wasReleasedThisFrame;
				if (down || on || up || !finger || m.delta.ReadValue() != Vector2.zero)
				{
					Take(m.position.ReadValue(), down, on, up);
					finger = false;
				}
				wheel = m.scroll.ReadValue().y;
			}
			else if (!got && ts == null && Pointer.current != null)
			{
				var p = Pointer.current;   // a pen
				Take(p.position.ReadValue(), p.press.wasPressedThisFrame, p.press.isPressed, p.press.wasReleasedThisFrame);
			}
			if (pressed)
			{
				pressAt = pointer;
				pressFrame = Time.frameCount;
				moved = false;
			}
			if ((held || released) && (pointer - pressAt).sqrMagnitude > U * U * 0.36f)
				moved = true;
		}

		/// A button. True when the pointer (mouse or finger) went down on it and comes up on it, as
		/// buttons do. `on` draws it as chosen, for a toggle. It respects GUI.enabled.
		public static bool Button(Rect r, string text, bool on = false, string id = null)
		{
			Begin();
			if (Event.current.type != EventType.Repaint)
				return false;
			var screen = GUIUtility.GUIToScreenRect(r);
			Drawn[id ?? text] = (screen, Time.frameCount);
			bool live = GUI.enabled && (Page || !Night.Blocking);
			bool over = live && screen.Contains(pointer) && (!clipping || clip.Contains(pointer));
			var old = GUI.color;
			if (!GUI.enabled)
				GUI.color = new Color(old.r, old.g, old.b, old.a * 0.45f);
			// a finger leaves no pointer hovering where it last was
			button.Draw(r, new GUIContent(text), over && (!finger || held), over && held && armed == (id ?? text), on, false);
			GUI.color = old;
			if (!over)
				return false;
			string key = id ?? text;
			if (pressed)
			{
				armed = key;
				armedFrame = pressFrame;
			}
			// inside a scrolling list, a drag scrolls: only a still tap presses
			if (released && armed == key && armedFrame == pressFrame && consumed != Time.frameCount && !(clipping && moved))
			{
				consumed = Time.frameCount;
				armed = null;
				return true;
			}
			return false;
		}

		/// Begin a scrolling area: draw the content after this in the area's own space, from (0, 0)
		/// down to contentHeight, then call EndScroll. The wheel scrolls it, and so does dragging.
		public static Vector2 BeginScroll(Rect area, Vector2 scroll, float contentHeight)
		{
			Begin();
			float max = Mathf.Max(0f, contentHeight - area.height);
			var screen = GUIUtility.GUIToScreenRect(area);
			if (Event.current.type == EventType.Repaint && (Page || !Night.Blocking))
			{
				if (screen.Contains(pointer) && Mathf.Abs(wheel) > 0.01f)
					scroll.y -= Mathf.Sign(wheel) * U * 2.2f;
				if (held && !pressed && screen.Contains(pressAt))
					scroll.y += pointerWas.y - pointer.y;
				// a page (dawn's notes, the thaw) also turns by the arrows and Page Up and Down
				var kb = Keyboard.current;
				if (Page && kb != null)
				{
					float k = (kb.downArrowKey.isPressed || kb.pageDownKey.isPressed ? 1f : 0f) - (kb.upArrowKey.isPressed || kb.pageUpKey.isPressed ? 1f : 0f);
					scroll.y += k * U * 16f * Time.unscaledDeltaTime;
				}
			}
			scroll.y = Mathf.Clamp(scroll.y, 0f, max);
			scrollArea = area;
			scrollMax = max;
			scrollAt = scroll.y;
			clipping = true;
			clip = screen;
			GUI.BeginGroup(area);
			GUI.BeginGroup(new Rect(0f, -scroll.y, area.width, Mathf.Max(contentHeight, area.height)));
			return scroll;
		}

		public static void EndScroll()
		{
			GUI.EndGroup();
			GUI.EndGroup();
			clipping = false;
			if (scrollMax <= 0f || Event.current.type != EventType.Repaint)
				return;
			// a thin thumb at the right edge shows where one is
			float w = Mathf.Max(4f, Screen.height / 180f);
			float h = scrollArea.height * scrollArea.height / (scrollArea.height + scrollMax);
			float y = scrollArea.y + (scrollArea.height - h) * (scrollAt / scrollMax);
			var old = GUI.color;
			GUI.color = new Color(Ink.r, Ink.g, Ink.b, 0.18f);
			GUI.DrawTexture(new Rect(scrollArea.xMax - w, scrollArea.y, w, scrollArea.height), Texture2D.whiteTexture);
			GUI.color = new Color(Ink.r, Ink.g, Ink.b, 0.75f);
			GUI.DrawTexture(new Rect(scrollArea.xMax - w, y, w, h), Texture2D.whiteTexture);
			GUI.color = old;
		}
	}
}
