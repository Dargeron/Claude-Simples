#!/usr/bin/env python3
"""Three-colour post-process for the title picture.
usage: post_title.py try [T=auto] [sat=0.42] [crop=x0,y0,x1,y1] [save=1]"""
import sys, os, numpy as np
from PIL import Image
from scipy import ndimage as ndi
from skimage.filters import threshold_otsu
from skimage.color import rgb2hsv
S=os.path.dirname(os.path.abspath(__file__))
DEST='/home/user/Claude-Simples/unity/Assets/Simples/Resources/Title.png'
NAVY=np.array([0x1E,0x24,0x48],float); PAPER=np.array([0xF1,0xEA,0xD9],float); AMBER=np.array([0xEC,0x96,0x34],float)
W,H=1920,1080; SS=2
def despeckle_lab(lab, n):
    # a blob of one class smaller than n pixels takes the class most common around it
    out=lab.copy()
    for c in range(3):
        l,k=ndi.label(lab==c)
        if k==0: continue
        sizes=ndi.sum(np.ones_like(l),l,index=np.arange(1,k+1))
        small=np.isin(l,np.where(sizes<n)[0]+1)
        if not small.any(): continue
        # nearest pixel that is not in a small blob
        idx=ndi.distance_transform_edt(small,return_distances=False,return_indices=True)
        out[small]=lab[idx[0][small],idx[1][small]]
    return out
def process(im,T=None,sat=0.42,crop=None,speck=8):
    im=im.convert('RGB'); w,h=im.size
    if crop is None:
        # centre crop to 16:9
        if w/h>16/9: nw=h*16/9; crop=((w-nw)/2,0,(w+nw)/2,h)
        else: nh=w*9/16; crop=(0,(h-nh)/2,w,(h+nh)/2)
    big=im.resize((W*SS,H*SS),Image.LANCZOS,box=crop)
    a=np.asarray(big,float)/255
    a=ndi.gaussian_filter(a,(0.8,0.8,0))
    hsv=rgb2hsv(a); hue=hsv[...,0]*360; s=hsv[...,1]; v=hsv[...,2]
    L=0.299*a[...,0]+0.587*a[...,1]+0.114*a[...,2]
    amber=(hue>12)&(hue<52)&(s>sat)&(v>0.5)          # clearly orange/yellow and saturated
    if T is None: T=threshold_otsu((L[~amber]*255).astype(np.uint8))/255
    lab=np.where(amber,2,np.where(L<T,0,1))
    lab=despeckle_lab(lab,speck*SS*SS)
    # light edge smoothing: per-class soft vote at 2x, then box down = 1 px of anti-aliasing
    votes=np.stack([ndi.gaussian_filter((lab==c).astype(float),0.9) for c in range(3)],-1)
    lab=votes.argmax(-1); lab=despeckle_lab(lab,speck*SS*SS)
    pal=np.stack([NAVY,PAPER,AMBER])
    rgb=pal[lab].reshape(H,SS,W,SS,3).mean(axis=(1,3))
    frac=[(lab==c).mean() for c in range(3)]
    return Image.fromarray(np.round(rgb).astype(np.uint8),'RGB'),T,frac
if __name__=='__main__':
    t=sys.argv[1]; kw={}; save=True
    for sarg in sys.argv[2:]:
        k,v=sarg.split('=')
        if k=='T': kw['T']=None if v=='auto' else float(v)
        elif k=='crop': kw['crop']=tuple(float(x) for x in v.split(','))
        elif k=='save': save=bool(int(v))
        else: kw[k]=float(v)
    im=Image.open(f'{S}/raw/title_t{t}.png'); print('raw size',im.size)
    out,T,frac=process(im,**kw); out.save(f'{S}/final/Title.png')
    if save: out.save(DEST)
    print(f'title t{t}: T={T:.2f} navy={frac[0]:.2f} paper={frac[1]:.2f} amber={frac[2]:.3f} saved={save}')
