// Brass and silver: the Alchemy Table and its instruments, hand-tinted like the
// living things, so the magic stands out from the printed room. The tint comes
// from the vertex colour; an engraving map (white metal, black cuts) in _MainTex
// prints its lines in ink; a polished face catches the lamps as a bright glint.
Shader "Simples/Print Metal"
{
	Properties
	{
		_MainTex ("Engraving (white = metal, black = cut)", 2D) = "white" {}
		_Glow ("Unused", Float) = 0
	}
	SubShader
	{
		Tags { "RenderType" = "Opaque" "RenderPipeline" = "UniversalPipeline" "Queue" = "Geometry" }

		Pass
		{
			Name "ForwardLit"
			Tags { "LightMode" = "UniversalForward" }
			Cull Back
			HLSLPROGRAM
			#pragma vertex PrintVert
			#pragma fragment Frag
			#pragma multi_compile _ _MAIN_LIGHT_SHADOWS _MAIN_LIGHT_SHADOWS_CASCADE _MAIN_LIGHT_SHADOWS_SCREEN
			#pragma multi_compile _ _ADDITIONAL_LIGHTS_VERTEX _ADDITIONAL_LIGHTS
			#pragma multi_compile_fragment _ _ADDITIONAL_LIGHT_SHADOWS
			#pragma multi_compile_fragment _ _SHADOWS_SOFT _SHADOWS_SOFT_LOW _SHADOWS_SOFT_MEDIUM _SHADOWS_SOFT_HIGH
			#include "PrintLit.hlsl"
			TEXTURE2D(_MainTex);
			SAMPLER(sampler_MainTex);

			// how strongly the lamps glance off a polished face toward the eye
			float Glint(float3 positionWS, float3 n, float3 v)
			{
				float g = 0.0;
				Light mainLight = GetMainLight();
				g += PrintLum(mainLight.color) * pow(saturate(dot(n, normalize(mainLight.direction + v))), 120.0);
			#if defined(_ADDITIONAL_LIGHTS)
				uint count = GetAdditionalLightsCount();
				for (uint i = 0u; i < count; ++i)
				{
					Light l = GetAdditionalLight(i, positionWS, half4(1, 1, 1, 1));
					g += PrintLum(l.color) * l.distanceAttenuation * pow(saturate(dot(n, normalize(l.direction + v))), 900.0);
				}
			#endif
				return g;
			}

			half4 Frag(Varyings i) : SV_Target
			{
				float3 tint = SRGBToLinear(i.color.rgb);
				float3 n = normalize(i.normalWS);
				float3 v = normalize(GetWorldSpaceViewDir(i.positionWS));
				float lit = PrintLight(i.positionWS, n);
				// metal reads darker than paint: two flat steps, the dark one leaning to ink
				float step1 = smoothstep(_PrintTone.x * 1.1, _PrintTone.x * 1.1 + 0.05, lit);
				float3 shade = lerp(tint * 0.5 + PrintInkFor(i.outside) * 0.2, tint, step1);
				// beaten metal is never quite even
				shade *= 0.94 + 0.06 * PrintNoise(i.positionWS.xz * 61.0 + i.positionWS.y * 17.0);
				// a glint, flat and sharp-edged like a highlight left uncut in the block
				float glint = smoothstep(0.45, 0.55, Glint(i.positionWS, n, v) * _PrintTone.z);
				// not on the broad flat faces, where the lamp would sit as a white blot over the engraving
				glint *= 1.0 - smoothstep(0.96, 0.99, n.y);
				shade = lerp(shade, lerp(tint, _PrintPaper.rgb, 0.6), glint * 0.6);
				// the engraving: cuts hold ink
				float cut = 1.0 - SAMPLE_TEXTURE2D(_MainTex, sampler_MainTex, i.uv).r;
				shade = lerp(shade, PrintInkFor(i.outside), saturate(cut * 1.15) * 0.88);
				return half4(shade, 1.0);
			}
			ENDHLSL
		}
		Pass
		{
			Name "ShadowCaster"
			Tags { "LightMode" = "ShadowCaster" }
			ZWrite On ZTest LEqual ColorMask 0 Cull Back
			HLSLPROGRAM
			#pragma vertex PrintShadowVert
			#pragma fragment PrintShadowFrag
			#pragma multi_compile_vertex _ _CASTING_PUNCTUAL_LIGHT_SHADOW
			#include "PrintLit.hlsl"
			#include "PrintPasses.hlsl"
			ENDHLSL
		}
		Pass
		{
			Name "DepthOnly"
			Tags { "LightMode" = "DepthOnly" }
			ZWrite On ColorMask R Cull Back
			HLSLPROGRAM
			#pragma vertex PrintDepthVert
			#pragma fragment PrintDepthFrag
			#include "PrintLit.hlsl"
			#include "PrintPasses.hlsl"
			ENDHLSL
		}
		Pass
		{
			Name "DepthNormals"
			Tags { "LightMode" = "DepthNormals" }
			ZWrite On Cull Back
			HLSLPROGRAM
			#pragma vertex PrintNormalsVert
			#pragma fragment PrintNormalsFrag
			#pragma multi_compile_fragment _ _GBUFFER_NORMALS_OCT
			#include "PrintLit.hlsl"
			#include "PrintPasses.hlsl"
			ENDHLSL
		}
	}
}
