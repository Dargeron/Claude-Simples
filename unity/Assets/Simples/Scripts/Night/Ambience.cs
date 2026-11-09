using UnityEngine;

namespace Simples
{
	/// The room's own sounds: the fire under the cauldron, the winter night through the walls,
	/// a quiet thread of music, and now and then a log settling or an owl.
	public class Ambience : MonoBehaviour
	{
		public Transform fire;
		AudioSource music, harp;
		float nextSmall = 8f;
		public static bool musicOn = true;

		void Start()
		{
			if (fire != null)
				Sfx.Loop("fire_loop", fire, 0.55f, 1f, 11f);
			Sfx.Loop("night_winter", transform, 0.16f, 0f);
			music = Sfx.Loop("music_pad", transform, 0.0f, 0f);
			harp = Sfx.Loop("music_harp", transform, 0.0f, 0f);
		}

		void Update()
		{
			// music is quietest while working a station, fullest on the pages between nights
			float want = !musicOn ? 0f : Night.Blocking ? 0.3f : Alchemy.Workplace.Busy ? 0.07f : 0.13f;
			music.volume = Mathf.MoveTowards(music.volume, want * Sfx.volume, Time.unscaledDeltaTime * 0.15f);
			harp.volume = Mathf.MoveTowards(harp.volume, (Night.Blocking && musicOn ? 0.22f : 0f) * Sfx.volume, Time.unscaledDeltaTime * 0.1f);
			var kb = UnityEngine.InputSystem.Keyboard.current;
			if (kb != null && kb.mKey.wasPressedThisFrame && !Alchemy.Workplace.Busy)
				musicOn = !musicOn;
			nextSmall -= Time.deltaTime;
			if (nextSmall <= 0f && fire != null)
			{
				nextSmall = Random.Range(9f, 26f);
				float r = Random.value;
				if (r < 0.7f)
					Sfx.At("crackle" + Random.Range(1, 4), fire.position, 0.5f);
				else if (r < 0.8f)
					Sfx.Play("owl", 0.12f);
				else
					Sfx.At("creak", fire.position + new Vector3(Random.Range(-4f, 4f), 2.5f, Random.Range(-3f, 3f)), 0.3f);
			}
		}
	}
}
