# colour the lit diamonds the brand amber, feather the state crops, write webp
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
S='./';O='../../public/img/'
C={'tall':((1000,1780),[(65.05,43.73,52.3,15.42),(34.7,43.97,52.45,15.1),(49.76,52.39,60.95,15.2)],(.02,.38,.98,.98)),
   'wide':((1920,1080),[(32.31,35.87,49.7,7.7),(17.05,36.09,49.8,7.56),(24.65,49.74,63.5,7.63)],(0,.3,.52,1))}
def sides(im,v,x0=0,y0=0):
    # on phones the window posts fell on the screen edges: strips rendered without them replace both sides
    if v!='tall': return im
    f=Image.new('RGB',C[v][0]);f.paste(im,(x0,y0))
    for n,x in(('sL',0),('sR',905)):
        t=Image.open(S+n+'.png').convert('RGB');w=t.width;a=np.ones(w);r=np.arange(w)/9
        a=np.minimum(1,(r[::-1] if x==0 else r));m=Image.fromarray(np.tile(a*255,(t.height,1)).astype('uint8'));f.paste(t,(x,0),m)
    return f.crop((x0,y0,x0+im.width,y0+im.height))
def calm(im,v):
    # the low sun leaves a burnt patch on the table: hold it down
    W,H=im.size;a=np.asarray(im,float);y,x=np.mgrid[0:H,0:W];x=x/W;y=y/H
    t=.688 if v=='tall' else .785
    w=np.clip((y-t)/.006,0,1)*(1-np.clip((x-(.285 if v=='tall' else .0))/.06,0,1)) if v=='tall' else 0*x
    l=a.max(-1);k=np.where(l>95,(95+(l-95)*.32)/np.maximum(l,1),1);k=1+(k-1)*w
    return Image.fromarray((a*k[...,None]).clip(0,255).astype('uint8'))
def amber(im,v,on):
    (W,H),D,_=C[v];m=Image.new('L',(W,H),0);dr=ImageDraw.Draw(m)
    for k in on:
        x,t,y,h=D[k];x*=W/100;y*=H/100;h*=W/100*.94;dr.polygon([(x-h,y),(x,y-h),(x+h,y),(x,y+h)],fill=255)
    if len(on)==3:  # the seams, where two lit diamonds meet
        for k,q in((0,1),(1,-1)):
            (x,_,y,h),(u,_,v2,_)=D[k],D[2];x*=W/100;y*=H/100;u*=W/100;v2*=H/100;h*=W/100*.46;cx,cy=(x+u)/2,(y+v2)/2
            dr.polygon([(x,y),(cx+h,cy+h*q),(u,v2),(cx-h,cy-h*q)],fill=255)
    m=np.asarray(m.filter(ImageFilter.GaussianBlur(1.2)),float)/255
    a=np.asarray(im,float);r,g,b=a[...,0],a[...,1],a[...,2]
    w=m*np.clip((r-110)/70,0,1)*np.clip((r-b-20)/50,0,1)
    n=np.stack([np.minimum(255,r*1.03),np.minimum(255,g*1.07),b*.42],-1);a=a*(1-w[...,None])+n*w[...,None]
    return Image.fromarray(a.clip(0,255).astype('uint8'))
for v,l in(('tall','t'),('wide','w')):
    (W,H),D,B=C[v]
    try: A=amber(calm(sides(Image.open(S+l+'A.png').convert('RGB'),v),v),v,(0,1,2))
    except FileNotFoundError: continue
    A.save(O+f'lamp-{v}.webp',quality=82 if v=='tall' else 80,method=6);A.save(S+l+'A2.png')
    x0,y0,x1,y1=round(B[0]*W),round(B[1]*H),round(B[2]*W),round(B[3]*H)
    for k in range(3):
        try: im=sides(Image.open(S+f'{l}{k}.png').convert('RGB'),v,x0,y0);z=Image.new('RGB',(W,H));z.paste(im,(x0,y0));im=calm(z,v).crop((x0,y0,x1,y1))
        except FileNotFoundError: continue
        f=A.copy();f.paste(im.resize((x1-x0,y1-y0)) if im.size!=(x1-x0,y1-y0) else im,(x0,y0));f=amber(calm(f,v) if 0 else f,v,(k,)).crop((x0,y0,x1,y1))
        w,h=f.size;e=60;X=np.minimum(np.arange(w)/e if x0 else np.ones(w),(w-1-np.arange(w))/e).clip(0,1);Y=np.minimum(np.arange(h)/e,(h-1-np.arange(h))/e if y1<H else np.ones(h)).clip(0,1)
        f.putalpha(Image.fromarray((np.outer(Y,X)*255).astype('uint8')));f.save(O+f'lamp-{v}-{k}.webp',quality=80,method=6)
