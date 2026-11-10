using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.EnhancedTouch;
using Finger = UnityEngine.InputSystem.EnhancedTouch.Touch;
using TouchPhase = UnityEngine.InputSystem.TouchPhase;

namespace Simples
{
	/// Walk round the house: WASD or arrows to move, the mouse to look, Shift to
	/// hurry, Esc to free the mouse (click to take it back). On a touch screen,
	/// a finger on the left half walks (like a stick, from where it landed) and a
	/// finger on the right half looks.
	[RequireComponent(typeof(CharacterController))]
	public class FirstPersonWalker : MonoBehaviour
	{
		public Transform head;
		public float walkSpeed = 1.6f;
		public float hurrySpeed = 3.0f;
		public float lookSpeed = 0.08f;
		public float eyeHeight = 1.6f;
		[Tooltip("Degrees turned by a finger dragged across the whole screen width")]
		public float touchLook = 200f;
		[Tooltip("How far a walking finger moves for full speed, as a share of screen height")]
		public float touchReach = 0.12f;

		CharacterController body;
		float pitch;
		float stride;            // metres walked since the last step
		float bob;               // the head's rise and fall with the stride
		float headY = float.NaN; // where the head sits when standing still
		int lastBoard = int.MinValue;
		float fallSpeed;
		int walkFinger = -1;
		int lookFinger = -1;
		Vector2 walkFrom;

		void OnEnable() => EnhancedTouchSupport.Enable();


		void Start()
		{
			body = GetComponent<CharacterController>();
			if (head == null)
				head = GetComponentInChildren<Camera>().transform;
			pitch = head.localEulerAngles.x;
			if (pitch > 180f)
				pitch -= 360f;
			Grab(true);
		}

		/// Stand at feet (a point on the floor) and look at target: for tests.
		public void Face(Vector3 feet, Vector3 target)
		{
			if (body == null)
				body = GetComponent<CharacterController>();
			body.enabled = false;
			transform.position = feet + Vector3.up * 0.9f;
			body.enabled = true;
			Vector3 d = target - head.position;
			Vector3 flat = new Vector3(d.x, 0f, d.z);
			transform.rotation = Quaternion.LookRotation(flat);
			pitch = -Mathf.Atan2(d.y, flat.magnitude) * Mathf.Rad2Deg;
			head.localEulerAngles = new Vector3(pitch, 0f, 0f);
		}

		void Grab(bool on)
		{
			Cursor.lockState = on ? CursorLockMode.Locked : CursorLockMode.None;
			Cursor.visible = !on;
		}

		void Update()
		{
			var kb = Keyboard.current;
			var mouse = Mouse.current;
			if (kb != null && kb.escapeKey.wasPressedThisFrame)
				Grab(false);
			if (mouse != null && mouse.leftButton.wasPressedThisFrame && Cursor.lockState != CursorLockMode.Locked)
				Grab(true);

			Vector2 look = Vector2.zero;
			if (mouse != null && Cursor.lockState == CursorLockMode.Locked)
				look = mouse.delta.ReadValue() * lookSpeed;

			Vector2 move = Vector2.zero;
			bool hurry = false;
			if (kb != null)
			{
				if (kb.wKey.isPressed || kb.upArrowKey.isPressed) move.y += 1;
				if (kb.sKey.isPressed || kb.downArrowKey.isPressed) move.y -= 1;
				if (kb.dKey.isPressed || kb.rightArrowKey.isPressed) move.x += 1;
				if (kb.aKey.isPressed || kb.leftArrowKey.isPressed) move.x -= 1;
				hurry = kb.leftShiftKey.isPressed;
			}
			Fingers(ref move, ref look);

			transform.Rotate(0f, look.x, 0f);
			pitch = Mathf.Clamp(pitch - look.y, -80f, 80f);
			head.localEulerAngles = new Vector3(pitch, 0f, 0f);

			float speed = hurry ? hurrySpeed : walkSpeed;
			Vector3 v = Vector3.ClampMagnitude(transform.forward * move.y + transform.right * move.x, 1f) * speed;
			fallSpeed = body.isGrounded ? -1f : fallSpeed - 9.8f * Time.deltaTime;
			v.y = fallSpeed;
			Vector3 before = transform.position;
			body.Move(v * Time.deltaTime);
			Steps(before, hurry);
		}

		/// Footsteps on the old boards, a little rise and fall of the head, and the boards that creak
		/// (always the same ones: the house is old, not haunted).
		void Steps(Vector3 before, bool hurry)
		{
			if (float.IsNaN(headY))
				headY = head.localPosition.y;
			Vector3 d = transform.position - before;
			d.y = 0f;
			float moved = body.isGrounded ? d.magnitude : 0f;
			float length = hurry ? 0.78f : 0.62f;
			stride += moved;
			if (moved > 0.0005f)
				bob = Mathf.Sin(stride / length * Mathf.PI) * (hurry ? 0.018f : 0.011f);
			else
				bob = Mathf.MoveTowards(bob, 0f, Time.deltaTime * 0.05f);
			var hp = head.localPosition;
			head.localPosition = new Vector3(hp.x, headY - Mathf.Abs(bob), hp.z);
			if (stride < length)
				return;
			stride -= length;
			Sfx.Play("step_wood_" + Random.Range(1, 5), hurry ? 0.42f : 0.3f, Random.Range(0.92f, 1.08f));
			// a creaking board: about one in eight, fixed to its place on the floor
			int bx = Mathf.FloorToInt(transform.position.x / 0.22f), bz = Mathf.FloorToInt(transform.position.z / 0.9f);
			int board = bx * 7919 + bz * 104729;
			if (board != lastBoard && ((board ^ (board >> 3)) & 7) == 0)
				Sfx.Play(Random.value < 0.5f ? "board_creak_1" : "board_creak_2", 0.45f, Random.Range(0.9f, 1.1f));
			lastBoard = board;
		}

		void OnDisable()
		{
			EnhancedTouchSupport.Disable();
			// a workplace takes the head: leave it where it stands
			bob = 0f;
			stride = 0f;
		}

		void Fingers(ref Vector2 move, ref Vector2 look)
		{
			foreach (var t in Finger.activeTouches)
			{
				int id = t.touchId;
				Vector2 at = t.screenPosition;
				if (t.phase == TouchPhase.Began)
				{
					if (at.x < Screen.width * 0.5f && walkFinger < 0)
					{
						walkFinger = id;
						walkFrom = at;
					}
					else if (at.x >= Screen.width * 0.5f && lookFinger < 0)
						lookFinger = id;
				}
				bool gone = t.phase == TouchPhase.Ended || t.phase == TouchPhase.Canceled;
				if (id == walkFinger)
				{
					if (gone)
						walkFinger = -1;
					else
						move += Vector2.ClampMagnitude((at - walkFrom) / (Screen.height * touchReach), 1f);
				}
				else if (id == lookFinger)
				{
					if (gone)
						lookFinger = -1;
					else
						look += t.delta * (touchLook / Screen.width);
				}
			}
		}
	}
}
