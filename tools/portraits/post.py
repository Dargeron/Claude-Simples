#!/usr/bin/env python3
"""Two-colour post-process for the portrait cards.
usage: post.py name try [T=auto] [crop=x0,y0,x1,y1] [ay=0.3] [ax=0.5] [inset=4] [save=1]
"""
import sys, os, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
from skimage.filters import threshold_otsu
S=os.path.dirname(os.path.abspath(__file__))
DEST='/home/user/Claude-Simples/unity/Assets/Simples/Resources/Portraits'
INK=np.array([0x36,0x27,0x1D],float); PAPER=np.array([0xF1,0xEA,0xD9],float)
W,H=384,512; SS=2

def lum(im):
    a=np.asarray(im.convert('RGB'),float)
    return 0.299*a[...,0]+0.587*a[...,1]+0.114*a[...,2]

def print_area(im, inset=4):
    """bbox of the inked print, without the cream paper margin"""
    L=lum(im); d=L<120
    rows=d.mean(1); cols=d.mean(0)
    ys=np.where(rows>0.2)[0]; xs=np.where(cols>0.2)[0]
    return (xs[0]+inset, ys[0]+inset, xs[-1]+1-inset, ys[-1]+1-inset)

def fit34(box, ax=0.5, ay=0.3):
    x0,y0,x1,y1=box; w=x1-x0; h=y1-y0
    if w/h>0.75:
        nw=h*0.75; x0=x0+(w-nw)*ax; x1=x0+nw
    else:
        nh=w/0.75; y0=y0+(h-nh)*ay; y1=y0+nh
    return (x0,y0,x1,y1)

def despeckle(m, n):
    # remove connected blobs smaller than n pixels, in both polarities
    for pol in (True, False):
        lab,k=ndi.label(m==pol)
        if k==0: continue
        sizes=ndi.sum(np.ones_like(lab),lab,index=np.arange(1,k+1))
        small=np.isin(lab, np.where(sizes<n)[0]+1)
        m=np.where(small, not pol, m)
    return m

def process(im, T=None, crop=None, ax=0.5, ay=0.3, inset=4, blur=0.8, speck=6):
    box=crop if crop else print_area(im, inset)
    box=fit34(box, ax, ay)
    big=im.convert('RGB').resize((W*SS,H*SS), Image.LANCZOS, box=box)
    L=lum(big)
    L=ndi.gaussian_filter(L, blur)                 # very slight blur (0.4 px at final size)
    if T is None:
        T=float(threshold_otsu(L.astype(np.uint8)))
    dark=L<T
    dark=despeckle(dark, speck*SS*SS)              # specks under ~6 final pixels
    # light edge smoothing: round the contour a little at 2x, then box down = 1 px of anti-aliasing
    sm=ndi.gaussian_filter(dark.astype(float), 0.9)>0.5
    sm=despeckle(sm, speck*SS*SS)
    a=sm.astype(float).reshape(H,SS,W,SS).mean(axis=(1,3))   # 0..1 ink coverage
    out=PAPER[None,None,:]*(1-a[...,None])+INK[None,None,:]*a[...,None]
    return Image.fromarray(np.round(out).astype(np.uint8),'RGB'), T, box, a

if __name__=='__main__':
    name,t=sys.argv[1:3]; kw={}; save=True
    for s in sys.argv[3:]:
        k,v=s.split('=')
        if k=='T': kw['T']=None if v=='auto' else float(v)
        elif k=='crop': kw['crop']=tuple(float(x) for x in v.split(','))
        elif k=='save': save=bool(int(v))
        else: kw[k]=float(v)
    im=Image.open(f'{S}/raw/{name}_t{t}.png')
    out,T,box,a=process(im, **kw)
    out.save(f'{S}/final/{name}.png')
    if save:
        os.makedirs(DEST,exist_ok=True); out.save(f'{DEST}/{name}.png')
    mid=((a>0.01)&(a<0.99)).mean()
    print(f'{name} t{t}: T={T:.0f} box={tuple(round(b) for b in box)} ink={a.mean():.2f} edge-pixels={mid:.3f} saved={save}')
