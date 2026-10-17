#!/usr/bin/env python3
"""Generate an image with Vertex AI Gemini image model. usage: gen.py out.png aspect size 'prompt' [ref.png ...]"""
import sys, json, base64, subprocess, urllib.request, os
out, aspect, size, prompt = sys.argv[1:5]; refs=sys.argv[5:]
P=os.environ.get('SIMPLES_GCP_PROJECT') or sys.exit('set SIMPLES_GCP_PROJECT to the Google Cloud project that has Vertex AI enabled')
env=dict(os.environ); env.pop('CLOUDSDK_AUTH_ACCESS_TOKEN',None)
tok=subprocess.check_output(['gcloud','auth','print-access-token'],env=env).decode().strip()
parts=[{'text':prompt}]
for r in refs: parts.append({'inlineData':{'mimeType':'image/png','data':base64.b64encode(open(r,'rb').read()).decode()}})
body={'contents':[{'role':'user','parts':parts}],'generationConfig':{'responseModalities':['IMAGE'],'imageConfig':{'aspectRatio':aspect,'imageSize':size}}}
model=os.environ.get('IMG_MODEL','gemini-3-pro-image')
req=urllib.request.Request(f'https://aiplatform.googleapis.com/v1/projects/{P}/locations/global/publishers/google/models/{model}:generateContent',data=json.dumps(body).encode(),headers={'Authorization':'Bearer '+tok,'Content-Type':'application/json'})
import time
d=None
for attempt in range(6):
    try:
        req=urllib.request.Request(req.full_url,data=req.data,headers=dict(req.header_items()))
        d=json.load(urllib.request.urlopen(req,timeout=300)); break
    except Exception as e:
        print('retry',attempt,e); time.sleep(15*(attempt+1))
if d is None: sys.exit(2)
for c in d.get('candidates',[]):
    for p in c['content']['parts']:
        if 'inlineData' in p:
            open(out,'wb').write(base64.b64decode(p['inlineData']['data'])); print('saved',out); sys.exit(0)
print('NO IMAGE', json.dumps(d)[:500]); sys.exit(1)
