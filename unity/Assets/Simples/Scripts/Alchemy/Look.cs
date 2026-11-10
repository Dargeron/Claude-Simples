using UnityEngine;
using UnityEngine.InputSystem;

namespace Simples.Alchemy
{
	/// What the player is looking at, and what a finger tapped, worked out once a frame for
	/// everything that can be used (stations, plants, pots, bottles, the Table, the door...).
	/// Before this, each of them cast its own ray every frame.
	public static class Look
	{
		/// Nothing can be used from farther than this.
		public const float MaxReach = 3.2f;

		static int frame = -1;
		static Collider hit, tapHit;
		static float dist, tapDist;

		static void Refresh()
		{
			if (frame == Time.frameCount)
				return;
			frame = Time.frameCount;
			hit = tapHit = null;
			var cam = Workplace.Cam;
			if (cam == null)
				return;
			var t = cam.transform;
			if (Physics.Raycast(t.position, t.forward, out var h, MaxReach))
			{
				hit = h.collider;
				dist = h.distance;
			}
			var p = Pointer.current;
			if (p is Touchscreen && p.press.wasPressedThisFrame && Physics.Raycast(cam.ScreenPointToRay(p.position.ReadValue()), out var th, MaxReach))
			{
				tapHit = th.collider;
				tapDist = th.distance;
			}
		}

		/// The collider under the eye this frame (or null), and how far.
		public static Collider Hit { get { Refresh(); return hit; } }
		public static float Distance { get { Refresh(); return dist; } }

		/// The eye rests on this thing (or a part of it) within reach.
		public static bool At(Component c, float reach)
		{
			Refresh();
			return hit != null && dist <= reach && hit.transform.IsChildOf(c.transform);
		}

		/// A finger came down on this thing this frame.
		public static bool Tapped(Component c, float reach)
		{
			Refresh();
			return tapHit != null && tapDist <= reach && tapHit.transform.IsChildOf(c.transform);
		}

		/// "Use" this frame: E or a click while looking at it (the mouse held by the walker), or a tap on it.
		public static bool Used(Component c, float reach)
		{
			if (Tapped(c, reach))
				return true;
			if (!At(c, reach))
				return false;
			var kb = Keyboard.current;
			if (kb != null && kb.eKey.wasPressedThisFrame)
				return true;
			var m = Mouse.current;
			return m != null && m.leftButton.wasPressedThisFrame && Cursor.lockState == CursorLockMode.Locked;
		}
	}
}
