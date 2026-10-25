// Shadow caster, depth and depth-normals passes for the printed surfaces.
// Included inside each pass after PrintLit.hlsl.
#ifndef SIMPLES_PRINT_PASSES
#define SIMPLES_PRINT_PASSES

float3 _LightDirection;
float3 _LightPosition;

struct ShadowAttributes
{
	float4 positionOS : POSITION;
	float3 normalOS : NORMAL;
};

float4 PrintShadowVert(ShadowAttributes v) : SV_POSITION
{
	float3 positionWS = TransformObjectToWorld(v.positionOS.xyz);
	float3 normalWS = TransformObjectToWorldNormal(v.normalOS);
#if defined(_CASTING_PUNCTUAL_LIGHT_SHADOW)
	float3 lightDirectionWS = normalize(_LightPosition - positionWS);
#else
	float3 lightDirectionWS = _LightDirection;
#endif
	float4 positionCS = TransformWorldToHClip(ApplyShadowBias(positionWS, normalWS, lightDirectionWS));
#if UNITY_REVERSED_Z
	positionCS.z = min(positionCS.z, UNITY_NEAR_CLIP_VALUE);
#else
	positionCS.z = max(positionCS.z, UNITY_NEAR_CLIP_VALUE);
#endif
	return positionCS;
}

half4 PrintShadowFrag() : SV_Target
{
	return 0;
}

float4 PrintDepthVert(ShadowAttributes v) : SV_POSITION
{
	return TransformObjectToHClip(v.positionOS.xyz);
}

half4 PrintDepthFrag() : SV_Target
{
	return 0;
}

struct NormalVaryings
{
	float4 positionCS : SV_POSITION;
	float3 normalWS : TEXCOORD0;
};

NormalVaryings PrintNormalsVert(ShadowAttributes v)
{
	NormalVaryings o;
	o.positionCS = TransformObjectToHClip(v.positionOS.xyz);
	o.normalWS = TransformObjectToWorldNormal(v.normalOS);
	return o;
}

half4 PrintNormalsFrag(NormalVaryings i) : SV_Target
{
#if defined(_GBUFFER_NORMALS_OCT)
	float3 n = normalize(i.normalWS);
	float2 oct = PackNormalOctQuadEncode(n);
	return half4(PackFloat2To888(saturate(oct * 0.5 + 0.5)), 0.0);
#else
	return half4(NormalizeNormalPerPixel(i.normalWS), 0.0);
#endif
}

#endif
