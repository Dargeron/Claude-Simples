using UnityEngine;
using UnityEngine.InputSystem;

namespace Simples
{
	/// Walk round the house: WASD or arrows to move, the mouse to look, Shift to
	/// hurry, Esc to free the mouse (click to take it back).
	[RequireComponent(typeof(CharacterController))]
	public class FirstPersonWalker : MonoBehaviour
	{
		public Transform head;
		public float walkSpeed = 1.6f;
		public float hurrySpeed = 3.0f;
		public float lookSpeed = 0.08f;
		public float eyeHeight = 1.6f;

		CharacterController body;
		float pitch;
		float fallSpeed;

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

		void Grab(bool on)
		{
			Cursor.lockState = on ? CursorLockMode.Locked : CursorLockMode.None;
			Cursor.visible = !on;
		}

		void Update()
		{
			var kb = Keyboard.current;
			var mouse = Mouse.current;
			if (kb == null || mouse == null)
				return;
			if (kb.escapeKey.wasPressedThisFrame)
				Grab(false);
			if (mouse.leftButton.wasPressedThisFrame && Cursor.lockState != CursorLockMode.Locked)
				Grab(true);

			if (Cursor.lockState == CursorLockMode.Locked)
			{
				Vector2 d = mouse.delta.ReadValue() * lookSpeed;
				transform.Rotate(0f, d.x, 0f);
				pitch = Mathf.Clamp(pitch - d.y, -80f, 80f);
				head.localEulerAngles = new Vector3(pitch, 0f, 0f);
			}

			Vector2 move = Vector2.zero;
			if (kb.wKey.isPressed || kb.upArrowKey.isPressed) move.y += 1;
			if (kb.sKey.isPressed || kb.downArrowKey.isPressed) move.y -= 1;
			if (kb.dKey.isPressed || kb.rightArrowKey.isPressed) move.x += 1;
			if (kb.aKey.isPressed || kb.leftArrowKey.isPressed) move.x -= 1;
			float speed = kb.leftShiftKey.isPressed ? hurrySpeed : walkSpeed;
			Vector3 v = (transform.forward * move.y + transform.right * move.x).normalized * speed;
			fallSpeed = body.isGrounded ? -1f : fallSpeed - 9.8f * Time.deltaTime;
			v.y = fallSpeed;
			body.Move(v * Time.deltaTime);
		}
	}
}
