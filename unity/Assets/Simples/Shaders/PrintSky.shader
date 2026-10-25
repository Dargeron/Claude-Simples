// The night outside, cut as in the snow-hut print: wavy carved lines across
// the sky, darker overhead and paler toward the snowy horizon, the moon as bare
// paper with a few dark marks, broken halo rings around it, and sparse stars.
Shader "Simples/Print Sky"
{
	Properties
	{
		_MoonRadius ("Moon radius (radians)", Float) = 0.055
		_LineDensity ("Lines per radian", Float) = 150
	}
	SubShader
	{
		Tags { "Queue" = "Background" "RenderType" = "Background" "PreviewType" = "Skybox" "RenderPipeline" = "UniversalPipeline" }
		Cull Off ZWrite Off

		Pass
		{
			HLSLPROGRAM
			#pragma vertex Vert
			#pragma fragment Frag
			#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
			#include "PrintCommon.hlsl"

			CBUFFER_START(UnityPerMaterial)
				float _MoonRadius;
				float _LineDensity;
			CBUFFER_END

			struct Attributes { float4 positionOS : POSITION; };
			struct Varyings { float4 positionCS : SV_POSITION; float3 dir : TEXCOORD0; };

			Varyings Vert(Attributes v)
			{
				Varyings o;
				o.positionCS = TransformObjectToHClip(v.positionOS.xyz);
				o.dir = v.positionOS.xyz;
				return o;
			}

			float Band(float x, float centre, float width)
			{
				float aa = max(fwidth(x), 1e-5);
				return 1.0 - smoothstep(width - aa, width + aa, abs(x - centre));
			}

			half4 Frag(Varyings i) : SV_Target
			{
				float3 d = normalize(i.dir);
				float elev = asin(clamp(d.y, -1.0, 1.0));
				float az = atan2(d.x, d.z);
				float3 m = normalize(_MoonDir.xyz);
				float ang = acos(clamp(dot(d, m), -1.0, 1.0));
				float R = _MoonRadius;

				// how dark the sky is here: deep overhead, pale toward the horizon,
				// pale again in the glow round the moon
				float dark = 0.15 + 0.8 * smoothstep(-0.02, 0.6, elev);
				dark *= lerp(0.15, 1.0, smoothstep(R * 1.3, R * 7.0, ang));

				// wavy carved lines
				float y = elev * _LineDensity + sin(az * 6.0 + elev * 18.0) * 1.3 + sin(az * 19.0 + 1.7) * 0.45;
				float idx = round(y);
				float dl = abs(y - idx);
				float aa = max(fwidth(y), 1e-4);
				float w = saturate(dark) * 0.5;
				float ink = 1.0 - smoothstep(w - aa, w + aa, dl);
				ink *= 1.0 - step(0.86, PrintNoise(float2(az * 40.0, idx * 3.3)));

				// halo: thin broken rings cut out as paper
				float around = atan2(dot(cross(m, float3(0, 1, 0)), d), dot(float3(0, 1, 0) - m * m.y, d));
				for (int k = 1; k <= 4; k++)
				{
					float rk = R * (1.5 + 0.8 * k);
					float broken = step(0.35, PrintNoise(float2(around * (3.0 + k), k * 7.1)));
					ink *= 1.0 - Band(ang, rk, R * 0.06) * broken;
				}

				// the moon: paper, with a few dark marks
				float disc = 1.0 - smoothstep(R - max(fwidth(ang), 1e-4), R + max(fwidth(ang), 1e-4), ang);
				float3 local = d - m;
				float craters = step(0.72, PrintNoise(local.xy * 70.0 + 3.0)) * step(ang, R * 0.82);
				ink = lerp(ink, craters, disc);

				// sparse stars
				float2 cell = floor(float2(az, elev) * 90.0);
				float star = step(0.996, PrintHash(cell)) * step(R * 3.0, ang) * step(0.05, elev);
				ink *= 1.0 - star;

				// below the horizon: snow
				ink *= step(-0.01, elev);
				return half4(PrintColour(ink, 1.0), 1.0);
			}
			ENDHLSL
		}
	}
}
