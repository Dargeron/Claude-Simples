// The last pass over the whole frame (run by URP's Full Screen Pass renderer
// feature): key lines where depth jumps or surfaces fold, ink on light ground
// and carved white across solid ink; a slight hand wobble; paper grain, ink
// speckle and roller streaks; and the corners sinking into shadow.
Shader "Simples/Print Post"
{
	Properties
	{
		_EdgeDepth ("Depth edge (share of distance)", Float) = 0.035
		_EdgeNormal ("Crease edge (cosine)", Float) = 0.7
		_Vignette ("Vignette", Float) = 0.35
	}
	SubShader
	{
		Tags { "RenderType" = "Opaque" "RenderPipeline" = "UniversalPipeline" }
		ZWrite Off ZTest Always Cull Off Blend Off

		Pass
		{
			Name "PrintPost"
			HLSLPROGRAM
			#pragma vertex Vert
			#pragma fragment Frag
			#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
			#include "Packages/com.unity.render-pipelines.core/Runtime/Utilities/Blit.hlsl"
			#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/DeclareDepthTexture.hlsl"
			#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/DeclareNormalsTexture.hlsl"
			#include "PrintCommon.hlsl"

			float _EdgeDepth;
			float _EdgeNormal;
			float _Vignette;

			float EyeDepth(float2 uv)
			{
				return LinearEyeDepth(SampleSceneDepth(uv), _ZBufferParams);
			}

			half4 Frag(Varyings input) : SV_Target
			{
				float2 uv = input.texcoord;
				float3 c = SAMPLE_TEXTURE2D_X(_BlitTexture, sampler_LinearClamp, uv).rgb;
				float2 px = 1.0 / _ScreenParams.xy;
				float2 pix = uv * _ScreenParams.xy;

				// key lines, drawn with a slightly unsteady hand
				float2 wob = (float2(PrintNoise(pix * 0.021), PrintNoise(pix * 0.019 + 5.3)) - 0.5) * px * 1.6;
				float2 uvw = uv + wob;
				float dC = EyeDepth(uvw);
				float3 nC = SampleSceneNormals(uvw);
				float thick = 1.15;
				float edge = 0.0;
				float2 offs[4] = { float2(px.x, 0), float2(-px.x, 0), float2(0, px.y), float2(0, -px.y) };
				[unroll]
				for (int k = 0; k < 4; k++)
				{
					float2 o = offs[k] * thick;
					float dN = EyeDepth(uvw + o);
					float3 nN = SampleSceneNormals(uvw + o);
					// only the nearer side of a depth jump draws, so lines stay one pixel wide
					edge = max(edge, step(_EdgeDepth * dC + 0.01, dN - dC));
					edge = max(edge, step(dot(nC, nN), _EdgeNormal) * step(dC, 60.0));
				}
				float l = PrintLum(c);
				float paperL = PrintLum(_PrintPaper.rgb);
				float darkGround = step(l, paperL * 0.35);
				float3 lineCol = lerp(_PrintInk.rgb, _PrintPaper.rgb, darkGround);
				c = lerp(c, lineCol, edge * 0.94);

				// paper grain, ink speckle and roller streaks
				float grain = PrintNoise(pix * 0.7) * 0.6 + PrintNoise(pix * 0.11) * 0.4;
				c *= 0.955 + 0.045 * grain;
				float inkness = saturate(1.0 - distance(c, _PrintInk.rgb) * 5.0);
				float speck = step(0.9988, PrintHash(floor(pix / 1.6)));
				c = lerp(c, _PrintPaper.rgb, speck * inkness * 0.75);
				float streak = PrintNoise(float2(pix.x * 0.003, pix.y * 0.12));
				c = lerp(c, lerp(c, _PrintPaper.rgb, 0.06), inkness * smoothstep(0.8, 0.97, streak));

				// the corners sink into shadow
				float2 q = (uv - 0.5) * float2(1.0, 0.85);
				float r = length(q);
				c = lerp(c, _PrintInk.rgb, smoothstep(0.5, 0.85, r) * _Vignette);
				return half4(c, 1.0);
			}
			ENDHLSL
		}
	}
}
