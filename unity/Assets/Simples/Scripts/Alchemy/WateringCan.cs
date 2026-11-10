using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.EnhancedTouch;
using Finger = UnityEngine.InputSystem.EnhancedTouch.Touch;

namespace Simples.Alchemy
{
	/// The watering can by the bench, and the water butt beside it. Take the can (E, click or tap), fill
	/// it at the butt, and hold E or the mouse button (or a finger on the pot) to pour while looking at a
	/// pot: the soil darkens as it wets. Set it down with Q (or its button on a touch screen), or it goes
	/// back by itself when you start work anywhere else.
	public class WateringCan : MonoBehaviour
	{
		public static WateringCan Instance { get; private set; }
		public static bool InHand => Instance != null && Instance.held;

		public Material ink, living;
		public Transform butt;          // the water butt (a collider): fill the can there
		public float reach = 2.3f;

		Transform body, spout, stream;
		Vector3 restPos;
		Quaternion restRot;
		Transform restParent;
		bool held, looking, lookingAtButt;
		float tilt;
		Pot pouringInto;
		AudioSource pourLoop;
		float filledAt = -9f;

		void Awake()
		{
			Instance = this;
			useGUILayout = false;
		}

		void Start()
		{
			ApparatusKit.Use(ink, null, living, null);
			var anchors = new System.Collections.Generic.Dictionary<string, Vector3>();
			body = ApparatusKit.Attach("Can", transform, anchors);
			if (body == null)
			{
				var k = new MeshKit(transform.localToWorldMatrix).Paint(MeshKit.Ink(0.42f, MeshKit.Iron), MeshKit.Uv.Lines, Vector3.up);
				k.Cylinder(Vector3.zero, 0.09f, 0.17f, 18, 0.08f);
				k.Rod(new Vector3(0, 0.17f, -0.05f), new Vector3(0, 0.24f, 0.0f), 0.008f);      // the handle
				k.Rod(new Vector3(0, 0.24f, 0.0f), new Vector3(0, 0.17f, 0.06f), 0.008f);
				k.Rod(new Vector3(0, 0.05f, 0.085f), new Vector3(0, 0.2f, 0.26f), 0.011f);      // the spout
				k.Cylinder(new Vector3(0, 0.2f, 0.26f), 0.022f, 0.016f, 10, 0.03f, true, Quaternion.Euler(50f, 0, 0));
				body = k.Make("Can", transform, ink).transform;
			}
			spout = new GameObject("Spout").transform;
			spout.SetParent(transform, false);
			spout.localPosition = anchors.TryGetValue("Spout", out var sp) ? sp : new Vector3(0, 0.205f, 0.27f);
			// the water bucket the can is filled from
			if (butt != null && ApparatusKit.Attach("Bucket", butt) != null)
				ApparatusKit.Attach("BucketLadle", butt);
			var sk = new MeshKit(Matrix4x4.identity).Paint(new Color(0.62f, 0.74f, 0.86f, 0.5f), MeshKit.Uv.None);
			sk.Cylinder(Vector3.zero, 0.006f, 1f, 6, 0.009f);
			stream = sk.Make("Stream", null, living, false).transform;
			stream.gameObject.SetActive(false);
			var c = gameObject.AddComponent<BoxCollider>();
			c.center = new Vector3(0, 0.12f, 0.08f);
			c.size = new Vector3(0.22f, 0.26f, 0.42f);
			restParent = transform.parent;
			restPos = transform.localPosition;
			restRot = transform.localRotation;
			pourLoop = gameObject.AddComponent<AudioSource>();
			pourLoop.clip = Sfx.Clip("water_pour_loop");
			pourLoop.loop = true;
			pourLoop.playOnAwake = false;
			pourLoop.volume = 0.6f * Sfx.volume;
		}

		public void PickUp()
		{
			if (held || Workplace.Cam == null)
				return;
			held = true;
			transform.SetParent(Workplace.Cam.transform, false);
			transform.localPosition = new Vector3(0.26f, -0.3f, 0.5f);
			transform.localRotation = Quaternion.Euler(0f, -12f, 0f);
			transform.localScale = Vector3.one * 0.8f;
			foreach (var col in GetComponents<Collider>())
				col.enabled = false;
			Sfx.Play("can_set", 0.5f, 1.15f);
			Pouch.News(Game.S.can > 0.05f ? "The watering can. Look at a pot and hold E or the mouse button to water it." : "The watering can, empty. Fill it at the water butt.");
			Game.Touch();
		}

		public void PutDown()
		{
			if (!held)
				return;
			StopPouring();
			held = false;
			transform.SetParent(restParent, false);
			transform.localPosition = restPos;
			transform.localRotation = restRot;
			transform.localScale = Vector3.one;
			foreach (var col in GetComponents<Collider>())
				col.enabled = true;
			Sfx.Play("can_set", 0.7f);
			Game.Touch();
		}

		public void Fill()
		{
			Game.S.can = 1f;
			filledAt = Time.time;
			Sfx.Play("water_fill", 0.8f);
			if (Game.S.ash > 0 && !Game.S.canFed)
			{
				// the furnace's ash, stirred in: what this water touches is fed
				Game.S.ash--;
				Game.S.canFed = true;
				Sfx.Play("seed_rattle", 0.6f, 0.7f);
				Pouch.News("The can is full, and you stir a pinch of ash into it: what it waters tonight is fed.");
			}
			else
				Pouch.News(Game.S.canFed ? "The can is full of ash-water." : "The can is full.");
			Game.Touch();
		}

		/// Pour into a pot for dt seconds (the bots call this; the player holds the button).
		public bool Pour(Pot pot, float dt)
		{
			if (pot == null || Game.S.can <= 0f)
				return false;
			float amount = Mathf.Min(Game.S.can, Rules.CanPerSecond * dt);
			Game.S.can -= amount;
			pot.Water(amount / Rules.CanPerSecond * Rules.PourPerSecond);
			if (Game.S.canFed)
				pot.State.fed = true;
			if (Game.S.can <= 0f)
			{
				Game.S.canFed = false;
				Pouch.News("The can is empty. Fill it at the bucket.");
			}
			return true;
		}

		void StopPouring()
		{
			pouringInto = null;
			if (pourLoop != null && pourLoop.isPlaying)
				pourLoop.Stop();
			if (stream != null)
				stream.gameObject.SetActive(false);
		}

		void Update()
		{
			looking = lookingAtButt = false;
			if (!held)
			{
				if (Workplace.Cam == null || Workplace.Busy)
					return;
				looking = Look.At(this, reach);
				if (Look.Used(this, reach))
					PickUp();
				return;
			}
			if (Workplace.Busy)
			{
				PutDown();
				return;
			}
			if (Keyboard.current != null && Keyboard.current.qKey.wasPressedThisFrame)
			{
				PutDown();
				return;
			}
			lookingAtButt = butt != null && Look.At(butt, reach);
			if (lookingAtButt && Look.Used(butt, reach))
			{
				Fill();
				return;
			}
			// pour: E or the mouse button held while looking at a pot, or a finger held on a pot
			Pot target = null;
			var kb = Keyboard.current;
			var m = Mouse.current;
			bool hold = (kb != null && kb.eKey.isPressed) || (m != null && m.leftButton.isPressed && Cursor.lockState == CursorLockMode.Locked);
			if (hold && Look.Hit != null && Look.Distance <= reach)
				target = Look.Hit.GetComponentInParent<Pot>();
			if (target == null)
				foreach (var f in Finger.activeTouches)
				{
					if (Physics.Raycast(Workplace.Cam.ScreenPointToRay(f.screenPosition), out var h, reach))
						target = h.collider.GetComponentInParent<Pot>();
					if (target != null)
						break;
				}
			bool pouring = target != null && Game.S.can > 0f;
			tilt = Mathf.MoveTowards(tilt, pouring ? 1f : 0f, Time.deltaTime * 4f);
			transform.localRotation = Quaternion.Euler(tilt * 48f, -12f + tilt * 8f, tilt * -6f);
			if (pouring && tilt > 0.7f)
			{
				Pour(target, Time.deltaTime);
				pouringInto = target;
				if (Random.value < Time.deltaTime * 9f)
					Fx.Splash(target.SoilPoint, new Color(0.55f, 0.66f, 0.78f), 2, 0.3f, 0.006f);
				if (!pourLoop.isPlaying)
					pourLoop.Play();
				// the stream, from the spout to the soil
				Vector3 a = spout.position, b = target.SoilPoint;
				stream.gameObject.SetActive(true);
				stream.position = a;
				stream.rotation = Quaternion.FromToRotation(Vector3.up, b - a);
				stream.localScale = new Vector3(1f, (b - a).magnitude, 1f);
			}
			else if (pouringInto != null || (pourLoop != null && pourLoop.isPlaying))
				StopPouring();
		}

		void OnGUI()
		{
			Ui.Begin();
			if (!held)
			{
				if (looking)
					Ui.Prompt(Ui.Use + "take the watering can");
				return;
			}
			float u = Ui.U;
			string state = Game.S.can <= 0.01f ? "empty" : Game.S.can < 0.35f ? "nearly empty" : Game.S.can < 0.7f ? "half full" : "full";
			if (lookingAtButt)
				Ui.Prompt(Ui.Use + "fill the can at the bucket (it is " + state + ")");
			else if (Look.Hit != null && Look.Distance <= reach && Look.Hit.GetComponentInParent<Pot>() != null && pouringInto == null)
				Ui.Prompt((Application.isMobilePlatform ? "Hold a finger on the pot" : "Hold E or the mouse button") + " to water it (the can is " + state + ")");
			// with the mouse held by the walker there is no pointer to press a button with: Q sets the can down
			if (Application.isMobilePlatform || Cursor.lockState != CursorLockMode.Locked)
			{
				if (Ui.Button(new Rect(Screen.width - u * 9.4f, Screen.height - u * 2.2f, u * 9f, u * 1.7f), "Set the can down"))
					PutDown();
			}
			else
				GUI.Label(new Rect(Screen.width - u * 12f, Screen.height - u * 2.2f, u * 11.4f, u * 1.7f), "<i>Q: set the can down</i>", Ui.smallCentre);
		}
	}
}
