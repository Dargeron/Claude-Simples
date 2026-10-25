using UnityEngine;

namespace Simples
{
	/// A fire, candle or lantern light that never quite holds still.
	[RequireComponent(typeof(Light))]
	public class Flicker : MonoBehaviour
	{
		public float amount = 0.15f;
		public float speed = 7f;

		Light lamp;
		float baseIntensity;
		float seed;

		void Awake()
		{
			lamp = GetComponent<Light>();
			baseIntensity = lamp.intensity;
			seed = Random.value * 100f;
		}

		void Update()
		{
			float n = Mathf.PerlinNoise(seed, Time.time * speed) - 0.5f;
			float m = Mathf.PerlinNoise(seed + 7.3f, Time.time * speed * 2.7f) - 0.5f;
			lamp.intensity = baseIntensity * (1f + amount * (n * 1.4f + m * 0.6f));
		}
	}
}
