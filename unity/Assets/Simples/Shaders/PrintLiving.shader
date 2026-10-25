// Plants, herbs, brews and potions: hand-tinted in their own colours, as in a
// hand-coloured print. Two flat steps of shade, the edges a little darker where
// the pigment pools, and a brew that glows with its own light.
Shader "Simples/Print Living"
{
	Properties
	{
		_Glow ("Unused", Float) = 0
	}
	SubShader
	{
		Tags { "RenderType" = "Opaque" "RenderPipeline" = "UniversalPipeline" "Queue" = "Geometry" }

		Pass
		{
			Name "ForwardLit"
			Tags { "LightMode" = "UniversalForward" }
			Cull Off
			HLSLPROGRAM
			#pragma vertex PrintVert
			#pragma fragment Frag
			#pragma multi_compile _ _MAIN_LIGHT_SHADOWS _MAIN_LIGHT_SHADOWS_CASCADE _MAIN_LIGHT_SHADOWS_SCREEN
			#pragma multi_compile _ _ADDITIONAL_LIGHTS_VERTEX _ADDITIONAL_LIGHTS
			#pragma multi_compile_fragment _ _ADDITIONAL_LIGHT_SHADOWS
			#pragma multi_compile_fragment _ _SHADOWS_SOFT _SHADOWS_SOFT_LOW _SHADOWS_SOFT_MEDIUM _SHADOWS_SOFT_HIGH
			#include "PrintLit.hlsl"

			half4 Frag(Varyings i, bool front : SV_IsFrontFace) : SV_Target
			{
				float3 tint = SRGBToLinear(i.color.rgb);
				bool glow = i.color.a > 0.97;
				float3 n = front ? i.normalWS : -i.normalWS;
				float lit = PrintLight(i.positionWS, n);
				// two flat steps of shade; the dark step leans toward the ink
				float step1 = smoothstep(_PrintTone.x * 1.2, _PrintTone.x * 1.2 + 0.04, lit);
				float3 shade = lerp(tint * 0.55 + PrintInkFor(i.outside) * 0.18, tint, step1);
				// pigment pools at the edges
				float3 v = normalize(GetWorldSpaceViewDir(i.positionWS));
				float rim = 1.0 - saturate(abs(dot(normalize(n), v)));
				shade *= 1.0 - 0.25 * smoothstep(0.55, 0.95, rim);
				// a hand-laid wash is never quite even
				shade *= 0.93 + 0.07 * PrintNoise(i.positionWS.xz * 37.0 + i.positionWS.y * 11.0);
				if (glow)
					shade = tint * (1.05 + 0.08 * sin(_Time.y * 2.3 + i.positionWS.x * 9.0));
				return half4(shade, 1.0);
			}
			ENDHLSL
		}

		Pass
		{
			Name "ShadowCaster"
			Tags { "LightMode" = "ShadowCaster" }
			ZWrite On ZTest LEqual ColorMask 0 Cull Off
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
			ZWrite On ColorMask R Cull Off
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
			ZWrite On Cull Off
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
