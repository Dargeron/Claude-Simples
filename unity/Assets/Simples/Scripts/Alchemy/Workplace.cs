using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.EnhancedTouch;
using Finger = UnityEngine.InputSystem.EnhancedTouch.Touch;

namespace Simples.Alchemy
{
	/// A place in the Lab you walk up to and work: a path's station or the
	/// cauldron. Look at it and press E, click, or tap it: the view settles on it
	/// and the pointer is free. Esc, the right button or "Step back" leaves.
	/// (The Alchemy Table works the same way, in TableView.)
	public abstract class Workplace : MonoBehaviour
	{
		public static Workplace Current { get; private set; }
		public static bool Busy => Current != null || TableView.InUse;
		public static Camera Cam;
		public static FirstPersonWalker Walker;

		public string title = "the station";
		public float reach = 2.6f;
		protected bool Active => Current == this;
		protected readonly List<Rect> guiRects = new List<Rect>();
		bool looking;
		Vector3 walkPos;
		Quaternion walkRot;
		protected bool Moving { get; private set; }

		/// Where the eye goes, and what it looks at, while working here (world space).
		protected abstract Vector3 ViewEye { get; }
		protected abstract Vector3 ViewAt { get; }
		protected virtual float ViewFov => 48f;

		protected virtual void ActiveUpdate() { }
		protected virtual void ActiveGUI() { }
		protected virtual void OnEnter() { }
		protected virtual void OnExit() { }

		protected virtual void Update()
		{
			if (Cam == null)
				return;
			if (!Busy)
			{
				looking = false;
				var ray = new Ray(Cam.transform.position, Cam.transform.forward);
				if (Physics.Raycast(ray, out var hit, reach) && hit.collider.GetComponentInParent<Workplace>() == this)
					looking = true;
				bool tapped = false;
				var pointer = Pointer.current;
				if (pointer is Touchscreen && pointer.press.wasPressedThisFrame)
				{
					var r = Cam.ScreenPointToRay(pointer.position.ReadValue());
					tapped = Physics.Raycast(r, out var h2, reach) && h2.collider.GetComponentInParent<Workplace>() == this;
				}
				var kb = Keyboard.current;
				bool clicked = looking && Mouse.current != null && Mouse.current.leftButton.wasPressedThisFrame && Cursor.lockState == CursorLockMode.Locked;
				if ((looking && kb != null && kb.eKey.wasPressedThisFrame) || clicked || tapped)
					Enter();
				return;
			}
			if (!Active || Moving)
				return;
			var k = Keyboard.current;
			if ((k != null && k.escapeKey.wasPressedThisFrame) || (Mouse.current != null && Mouse.current.rightButton.wasPressedThisFrame && !WantsRightButton))
			{
				Exit();
				return;
			}
			ActiveUpdate();
		}

		/// Minigames that use the right button themselves say so.
		protected virtual bool WantsRightButton => false;

		public void Enter()
		{
			if (Busy)
				return;
			Current = this;
			if (Walker != null)
				Walker.enabled = false;
			Cursor.lockState = CursorLockMode.None;
			Cursor.visible = true;
			walkPos = Cam.transform.position;
			walkRot = Cam.transform.rotation;
			StartCoroutine(MoveCamera(ViewEye, Quaternion.LookRotation(ViewAt - ViewEye), ViewFov, null));
			OnEnter();
		}

		public void Exit()
		{
			if (!Active)
				return;
			OnExit();
			StartCoroutine(MoveCamera(walkPos, walkRot, 62f, () =>
			{
				Cam.transform.localPosition = new Vector3(0, 0.7f, 0);
				Current = null;
				if (Walker != null)
					Walker.enabled = true;
				Cursor.lockState = CursorLockMode.Locked;
				Cursor.visible = false;
			}));
		}

		IEnumerator MoveCamera(Vector3 to, Quaternion rot, float fov, System.Action done)
		{
			Moving = true;
			Vector3 p0 = Cam.transform.position;
			Quaternion r0 = Cam.transform.rotation;
			float f0 = Cam.fieldOfView;
			for (float s = 0; s < 1f; s += Time.deltaTime / 0.6f)
			{
				float e = s * s * (3 - 2 * s);
				Cam.transform.position = Vector3.Lerp(p0, to, e);
				Cam.transform.rotation = Quaternion.Slerp(r0, rot, e);
				Cam.fieldOfView = Mathf.Lerp(f0, fov, e);
				yield return null;
			}
			Cam.transform.position = to;
			Cam.transform.rotation = rot;
			Cam.fieldOfView = fov;
			Moving = false;
			done?.Invoke();
		}

		// ---------------------------------------------------------------- the screen

		protected static GUIStyle box, label, small, big, button;

		public static void Styles()
		{
			if (box != null)
				return;
			Texture2D Flat(Color c) { var t = new Texture2D(1, 1); t.SetPixel(0, 0, c); t.Apply(); return t; }
			int fs = Mathf.Max(13, Screen.height / 52);
			var ink = new Color(0.21f, 0.15f, 0.11f);
			var paperInk = new Color(0.95f, 0.92f, 0.85f);
			box = new GUIStyle(GUI.skin.box) { normal = { background = Flat(new Color(0.95f, 0.92f, 0.85f, 0.93f)) } };
			label = new GUIStyle(GUI.skin.label) { fontSize = fs, wordWrap = true, normal = { textColor = ink } };
			small = new GUIStyle(label) { fontSize = Mathf.Max(11, fs * 4 / 5) };
			big = new GUIStyle(label) { fontSize = fs * 3 / 2, alignment = TextAnchor.MiddleCenter, fontStyle = FontStyle.Bold };
			var face = Flat(new Color(0.86f, 0.8f, 0.68f, 0.97f));
			var hover = Flat(new Color(0.8f, 0.72f, 0.58f, 0.97f));
			var down = Flat(new Color(0.21f, 0.15f, 0.11f, 0.97f));
			button = new GUIStyle(GUI.skin.button)
			{
				fontSize = fs,
				normal = { background = face, textColor = ink },
				hover = { background = hover, textColor = ink },
				active = { background = down, textColor = paperInk },
				focused = { background = face, textColor = ink },
				onNormal = { background = down, textColor = paperInk },
				onHover = { background = down, textColor = paperInk },
				border = new RectOffset(2, 2, 2, 2),
				padding = new RectOffset(fs / 2, fs / 2, fs / 4, fs / 4),
			};
		}

		protected bool OverGui(Vector2 screen)
		{
			var p = new Vector2(screen.x, Screen.height - screen.y);
			foreach (var r in guiRects)
				if (r.Contains(p))
					return true;
			return false;
		}

		protected bool Button(Rect r, string text)
		{
			guiRects.Add(r);
			return GUI.Button(r, text, button);
		}

		protected void Panel(Rect r)
		{
			guiRects.Add(r);
			GUI.Box(r, GUIContent.none, box);
		}

		void OnGUI()
		{
			Styles();
			if (!Active)
			{
				if (looking && !Busy)
				{
					var r = new Rect(Screen.width * 0.3f, Screen.height * 0.62f, Screen.width * 0.4f, Screen.height * 0.06f);
					GUI.Box(r, GUIContent.none, box);
					GUI.Label(r, (Application.isMobilePlatform ? "Tap: use " : "E or click: use ") + title, new GUIStyle(label) { alignment = TextAnchor.MiddleCenter });
				}
				return;
			}
			guiRects.Clear();
			if (Moving)
				return;
			ActiveGUI();
			float u = Screen.height / 30f;
			if (Button(new Rect(Screen.width - u * 5.4f, Screen.height - u * 1.9f, u * 5f, u * 1.5f), "Step back"))
				Exit();
		}
	}

	/// What has been harvested and not yet prepared: plant parts, by plant.
	public static class Pouch
	{
		public static readonly Dictionary<string, int> parts = new Dictionary<string, int>();
		public static int Count(string plant) => parts.TryGetValue(plant, out int n) ? n : 0;
		public static void Add(string plant, int n = 1) => parts[plant] = Count(plant) + n;
		public static bool Take(string plant, int n)
		{
			if (Count(plant) < n)
				return false;
			parts[plant] -= n;
			return true;
		}

		public static string news;
		public static float newsTime = -99f;
		public static void News(string s) { news = s; newsTime = Time.time; }
	}

	/// One frame of a minigame's input, from the mouse, keys, a finger or the test bot.
	public struct MiniInput
	{
		public bool press, held, release;    // the main action: left button, a finger, Space
		public bool left, right;             // two hands: left/right button or side of the screen, A and L
		public Vector2 pos;                  // pointer on the screen

		public static MiniInput Read(MiniInput last)
		{
			var m = new MiniInput();
			var mouse = Mouse.current;
			var kb = Keyboard.current;
			if (mouse != null)
			{
				m.held |= mouse.leftButton.isPressed;
				m.left |= mouse.leftButton.isPressed;
				m.right |= mouse.rightButton.isPressed;
				m.pos = mouse.position.ReadValue();
			}
			if (kb != null)
			{
				m.held |= kb.spaceKey.isPressed;
				m.left |= kb.aKey.isPressed;
				m.right |= kb.lKey.isPressed;
			}
			foreach (var t in Finger.activeTouches)
			{
				m.held = true;
				m.pos = t.screenPosition;
				if (t.screenPosition.x < Screen.width * 0.5f) m.left = true;
				else m.right = true;
			}
			m.press = m.held && !last.held;
			m.release = !m.held && last.held;
			return m;
		}
	}
}
