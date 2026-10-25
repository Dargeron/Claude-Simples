// Frost, steam and glints: flat paper white whatever the light.
Shader "Simples/Print Bright"
{
	Properties
	{
		_Glow ("Unused", Float) = 0
	}
	SubShader
	{
		Tags { "RenderType" = "Opaque" "RenderPipeline" = "UniversalPipeline" "Queue" = "Geometry" }

		HLSLINCLUDE
		#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
		#include "PrintCommon.hlsl"
		CBUFFER_START(UnityPerMaterial)
			float _Glow;
		CBUFFER_END
		struct Attributes { float4 positionOS : POSITION; float3 normalOS : NORMAL; };
		struct Varyings { float4 positionCS : SV_POSITION; float3 normalWS : TEXCOORD0; };
		Varyings Vert(Attributes v)
		{
			Varyings o;
			o.positionCS = TransformObjectToHClip(v.positionOS.xyz);
			o.normalWS = TransformObjectToWorldNormal(v.normalOS);
			return o;
		}
		ENDHLSL

		Pass
		{
			Name "ForwardLit"
			Tags { "LightMode" = "UniversalForward" }
			Cull Off
			HLSLPROGRAM
			#pragma vertex Vert
			#pragma fragment Frag
			half4 Frag(Varyings i) : SV_Target { return half4(_PrintPaper.rgb, 1.0); }
			ENDHLSL
		}

		Pass
		{
			Name "DepthOnly"
			Tags { "LightMode" = "DepthOnly" }
			ZWrite On ColorMask R Cull Off
			HLSLPROGRAM
			#pragma vertex Vert
			#pragma fragment FragD
			half4 FragD(Varyings i) : SV_Target { return 0; }
			ENDHLSL
		}

		Pass
		{
			Name "DepthNormals"
			Tags { "LightMode" = "DepthNormals" }
			ZWrite On Cull Off
			HLSLPROGRAM
			#pragma vertex Vert
			#pragma fragment FragN
			#pragma multi_compile_fragment _ _GBUFFER_NORMALS_OCT
			half4 FragN(Varyings i) : SV_Target
			{
			#if defined(_GBUFFER_NORMALS_OCT)
				float2 oct = PackNormalOctQuadEncode(normalize(i.normalWS));
				return half4(PackFloat2To888(saturate(oct * 0.5 + 0.5)), 0.0);
			#else
				return half4(NormalizeNormalPerPixel(i.normalWS), 0.0);
			#endif
			}
			ENDHLSL
		}
	}
}
