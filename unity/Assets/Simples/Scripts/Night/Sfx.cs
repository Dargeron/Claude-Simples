using System.Collections.Generic;
using UnityEngine;

namespace Simples
{
	/// Sounds, by name, from Resources/Audio (synthesised by tools/sfx*.py for the Godot game).
	///   Sfx.Play("cork");                      a sound with no place
	///   Sfx.At("plop", position);              a sound in the room
	///   var a = Sfx.Loop("boil_loop", brew);   a loop on a thing; set a.volume as it changes
	public static class Sfx
	{
		static readonly Dictionary<string, AudioClip> clips = new Dictionary<string, AudioClip>();
		static AudioSource flat;
		public static float volume = 1f;

		public static AudioClip Clip(string name)
		{
			if (!clips.TryGetValue(name, out var c))
			{
				c = Resources.Load<AudioClip>("Audio/" + name);
				if (c == null)
					Debug.LogWarning("Sfx: no sound called " + name);
				clips[name] = c;
			}
			return c;
		}

		static AudioSource Flat()
		{
			if (flat == null)
			{
				var go = new GameObject("Sfx");
				Object.DontDestroyOnLoad(go);
				flat = go.AddComponent<AudioSource>();
				flat.spatialBlend = 0f;
			}
			return flat;
		}

		public static void Play(string name, float vol = 1f, float pitch = 1f)
		{
			var c = Clip(name);
			if (c == null)
				return;
			var a = Flat();
			a.pitch = pitch;
			a.PlayOneShot(c, vol * volume);
		}

		public static void At(string name, Vector3 where, float vol = 1f)
		{
			var c = Clip(name);
			if (c != null)
				AudioSource.PlayClipAtPoint(c, where, vol * volume);
		}

		public static AudioSource Loop(string name, Transform on, float vol, float spatial = 1f, float reach = 9f)
		{
			var a = on.gameObject.AddComponent<AudioSource>();
			a.clip = Clip(name);
			a.loop = true;
			a.volume = vol * volume;
			a.spatialBlend = spatial;
			a.rolloffMode = AudioRolloffMode.Linear;
			a.minDistance = 1f;
			a.maxDistance = reach;
			a.playOnAwake = false;
			if (a.clip != null)
				a.Play();
			return a;
		}
	}
}
