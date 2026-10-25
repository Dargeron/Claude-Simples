// Most of the world: printed in ink on paper (indigo outdoors, the house's ink
// indoors). Tone comes from the light; it is cut as paper, carved lines along
// the surface's grain, or solid ink.
Shader "Simples/Print Ink"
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
			HLSLPROGRAM
			#pragma vertex PrintVert
			#pragma fragment Frag
			#pragma multi_compile _ _MAIN_LIGHT_SHADOWS _MAIN_LIGHT_SHADOWS_CASCADE _MAIN_LIGHT_SHADOWS_SCREEN
			#pragma multi_compile _ _ADDITIONAL_LIGHTS_VERTEX _ADDITIONAL_LIGHTS
			#pragma multi_compile_fragment _ _ADDITIONAL_LIGHT_SHADOWS
			#pragma multi_compile_fragment _ _SHADOWS_SOFT _SHADOWS_SOFT_LOW _SHADOWS_SOFT_MEDIUM _SHADOWS_SOFT_HIGH
			#include "PrintLit.hlsl"

			half4 Frag(Varyings i) : SV_Target
			{
				int cls = (int)floor(i.color.a * 16.0);
				float albedo = i.color.r;
				float tone = albedo * PrintLight(i.positionWS, i.normalWS);
				float ink = PrintInkCoverage(tone, i.uv, cls);
				return half4(PrintColour(ink, i.outside), 1.0);
			}
			ENDHLSL
		}

		Pass
		{
			Name "ShadowCaster"
			Tags { "LightMode" = "ShadowCaster" }
			ZWrite On ZTest LEqual ColorMask 0
			HLSLPROGRAM
			#pragma vertex PrintShadowVert
			#pragma fragment PrintShadowFrag
			#pragma multi_compile_vertex _ _CASTING_PUNCTUAL_LIGHT_SHADOW
			#include "PrintLit.hlsl"
			#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Shadows.hlsl"
			#include "PrintPasses.hlsl"
			ENDHLSL
		}

		Pass
		{
			Name "DepthOnly"
			Tags { "LightMode" = "DepthOnly" }
			ZWrite On ColorMask R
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
			ZWrite On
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
