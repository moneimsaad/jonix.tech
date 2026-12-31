# Puts a flat screen (steps-art.cjs) on the rendered desk (steps.py), so its text stays sharp
# steps-post.py <plate.png> <mask.png> <art.png> <left,top,width,height in %> <paper 0|1> <out.webp>
import sys
import numpy as np
from PIL import Image
pl,mk,ar,rc,paper,out=sys.argv[1:7]
P=np.asarray(Image.open(pl).convert('RGB'),float)/255;H,W=P.shape[:2]
M=np.asarray(Image.open(mk).convert('L'),float)/255
l,t,w,h=[float(v)/100 for v in rc.split(',')]
A=Image.open(ar).convert('RGB');sx,sy=A.width/(w*W),A.height/(h*H)
# area-average down first, then place on the exact sub-pixel position
nw,nh=round(w*W),round(h*H);a=A.resize((nw,nh),Image.LANCZOS)
A=np.asarray(a.transform((W,H),Image.AFFINE,(nw/(w*W),0,-l*W*nw/(w*W),0,nh/(h*H),-t*H*nh/(h*H)),Image.BICUBIC),float)/255
y,x=np.mgrid[0:H,0:W];u=(x/W-l)/w;v=(y/H-t)/h
if paper=='1':
    L=P.mean(2)/max(.01,np.percentile(P.mean(2)[M>.9],80));A=A*np.clip(L,.55,1.04)[...,None] # the light and shadows of the room fall on the paper
else:
    g=np.clip(1-np.abs(u*.9+v*.55-.28)/.16,0,1)*.03+.018;A=A*.985+g[...,None] # a faint reflection
O=P*(1-M[...,None])+np.clip(A,0,1)*M[...,None]
Image.fromarray((np.clip(O,0,1)*255+.5).astype('uint8')).save(out,quality=78,method=6)
