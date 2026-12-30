import bpy,sys,math,random
from mathutils import Vector
out,view,W,H,spp=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);TEX=sys.argv[6]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;random.seed(11)
import os
night=view=='night';morn=view=='morning';LIT=os.environ.get('LIT','1')=='1'
HAZE=(1,.72,.47,1) if morn else (.10,.13,.25,1) if night else (.95,.42,.20,1)
def mat(n): m=bpy.data.materials.new(n);m.use_nodes=True;return m,m.node_tree.nodes,m.node_tree.links
def haze(m,N,L,sh,far):
    o=N['Material Output'];c=N.new('ShaderNodeCameraData');r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=350;r.inputs[2].default_value=far;r.inputs[4].default_value=.93
    e=N.new('ShaderNodeEmission');e.inputs[0].default_value=HAZE;e.inputs[1].default_value=.85 if morn else .5 if not night else .35
    x=N.new('ShaderNodeMixShader');L.new(c.outputs['View Distance'],r.inputs[0]);L.new(r.outputs[0],x.inputs[0]);L.new(sh,x.inputs[1]);L.new(e.outputs[0],x.inputs[2]);L.new(x.outputs[0],o.inputs[0])
def simple(n,col,rough=.6,metal=0,em=0,far=0):
    if em and not LIT: em=0;col=tuple(c*.25 for c in col)
    m,N,L=mat(n);b=N['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if em: b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=em
    if far: haze(m,N,L,b.outputs[0],far)
    return m
def building():
    m,N,L=mat('city');b=N['Principled BSDF'];g=N.new('ShaderNodeNewGeometry');sp=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],sp.inputs[0])
    M=lambda op,a,bb=0:(lambda n:(setattr(n,'operation',op),L.new(a,n.inputs[0]) if hasattr(a,'node') else None,(L.new(bb,n.inputs[1]) if hasattr(bb,'node') else setattr(n.inputs[1],'default_value',bb)),n.outputs[0])[-1])(N.new('ShaderNodeMath'))
    nn=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Normal'],nn.inputs[0]);u=M('ADD',sp.outputs[0],sp.outputs[1])
    ax=M('ABSOLUTE',nn.outputs[0]);u=N.new('ShaderNodeMix');L.new(ax,u.inputs[0]);L.new(sp.outputs[0],u.inputs[2]);L.new(sp.outputs[1],u.inputs[3]);u=u.outputs[0]
    su,sz=M('DIVIDE',u,3.4),M('DIVIDE',sp.outputs[2],3.3);fu,fz=M('FRACT',su),M('FRACT',sz)
    win=M('MULTIPLY',M('MULTIPLY',M('GREATER_THAN',fu,.28),M('LESS_THAN',fu,.74)),M('MULTIPLY',M('GREATER_THAN',fz,.3),M('LESS_THAN',fz,.78)))
    up=M('LESS_THAN',M('ABSOLUTE',nn.outputs[2]),.5);win=M('MULTIPLY',win,up)
    oi=N.new('ShaderNodeObjectInfo');cv=N.new('ShaderNodeCombineXYZ');L.new(M('FLOOR',su),cv.inputs[0]);L.new(M('FLOOR',sz),cv.inputs[1]);L.new(M('MULTIPLY',oi.outputs['Random'],97),cv.inputs[2])
    w=N.new('ShaderNodeTexWhiteNoise');L.new(cv.outputs[0],w.inputs[0]);lit=M('MULTIPLY',win,M('GREATER_THAN',w.outputs[0],.55 if night else .66))
    r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(1,.36,.09,1);r.color_ramp.elements[1].color=(1,.72,.38,1);L.new(w.outputs[1],r.inputs[0])
    cr=N.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(.16,.10,.075,1);cr.color_ramp.elements[1].color=(.40,.29,.21,1);L.new(oi.outputs['Random'],cr.inputs[0])
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L.new(win,mx.inputs[0]);L.new(cr.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(.03,.035,.05,1);L.new(mx.outputs[2],b.inputs['Base Color'])
    L.new(r.outputs[0],b.inputs['Emission Color']);L.new(M('MULTIPLY',lit,2.6 if LIT else 0),b.inputs['Emission Strength']);b.inputs['Roughness'].default_value=.75;haze(m,N,L,b.outputs[0],5200);return m
def mesh(n,v,f,m):
    d=bpy.data.meshes.new(n);d.from_pydata(v,[],f);o=bpy.data.objects.new(n,d);sc.collection.objects.link(o);d.materials.append(m);return o
CF=[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]
def box(x,y,z,sx,sy,sz,m,rot=0):
    c,s=math.cos(rot),math.sin(rot);v=[]
    for zz in(z+sz,z):
        for a,b in((-1,-1),(1,-1),(1,1),(-1,1)): px,py=a*sx/2,b*sy/2;v.append((x+px*c-py*s,y+px*s+py*c,zz))
    return mesh('b',v,CF,m)
city=building();xc=lambda y:-170+95*math.sin(y/900-.4)+y*.02;half=165
# water
m,N,L=mat('w');b=N['Principled BSDF'];b.inputs['Base Color'].default_value=(.012,.03,.045,1);b.inputs['Roughness'].default_value=.09
n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.09;n.inputs['Detail'].default_value=5;g=N.new('ShaderNodeNewGeometry');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,.42,1);L.new(g.outputs['Position'],mp.inputs[0]);L.new(mp.outputs[0],n.inputs[0]);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.22;bp.inputs['Distance'].default_value=2;L.new(n.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);haze(m,N,L,b.outputs[0],6500)
mesh('water',[(-9000,-200,0),(9000,-200,0),(9000,14000,0),(-9000,14000,0)],[(0,1,2,3)],m)
land=simple('land',(.05,.045,.04),.95,far=5200);green=simple('green',(.018,.045,.02),.95,far=5200);lamp=simple('lamp',(1,.58,.22),em=26)
ys=list(range(0,12200,60))
for s in(-1,1):
    v=[];f=[]
    for i,y in enumerate(ys): e=xc(y)+s*half;v+=[(e,y,3),(e+s*9000,y,3),(e,y,-2)]
    for i in range(len(ys)-1): a=3*i;f+=[(a,a+1,a+4,a+3),(a,a+3,a+5,a+2)]
    mesh('bank',v,f,land)
for y in range(150,3600,14):
    for s in(-1,1):
        x=xc(y)+s*(half+12+random.random()*9);h=5+random.random()*6;bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=h*.7,location=(x,y,3+h*.6)) if y<1500 else None
        if y<1500: bpy.context.object.data.materials.append(green)
        if y%42<14:
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.9+y/1500,location=(xc(y)+s*(half+3),y,11));bpy.context.object.data.materials.append(lamp)
tw=(-385,900) if view!='night' else (-345,900)
for i in range(3400):
    y=170+random.random()**1.5*7500;s=random.choice((-1,1));off=half+45+random.random()**1.25*(420+y*.95);x=xc(y)+s*off
    if math.hypot(x-tw[0],y-tw[1])<95 or (abs(x)<75 and y<260): continue
    front=off<half+130;h=random.choice((16,22,28,34,42))*(1.35 if front else 1)*(random.random()*.5+.75)
    if random.random()<.035: h=random.uniform(80,125)
    if y<520: h=min(h,58)
    w,d=random.uniform(16,34),random.uniform(16,34);r=random.uniform(-.2,.2);box(x,y,3,w,d,h,city,r)
    if y<1800: box(x+w*.1,y,3+h,w*.3,d*.3,3.5,city,r)
# Cairo Tower: slim lattice tube flaring into a lotus crown
stone=simple('tower',(.62,.47,.34),.6,far=7000);glow=simple('glow',(1,.55,.2),em=9);prof=[(0,9.5),(40,7.6),(95,6.6),(135,7),(150,8.6),(160,11.5),(163,11.5)]
def rad(z):
    for (a,p),(c,q) in zip(prof,prof[1:]):
        if a<=z<=c:return p+(q-p)*(z-a)/(c-a)
    return prof[-1][1]
K=28;Z=[i*3.26 for i in range(51)];cu=bpy.data.curves.new('lat','CURVE');cu.dimensions='3D';cu.bevel_depth=.5;cu.bevel_resolution=0
for k in range(K):
    for d in(-1,1):
        p=cu.splines.new('POLY');p.points.add(len(Z)-1)
        for i,z in enumerate(Z): a=2*math.pi*k/K+d*i*math.pi/K;r=rad(z);p.points[i].co=(tw[0]+r*math.cos(a),tw[1]+r*math.sin(a),z+3,1)
o=bpy.data.objects.new('lat',cu);sc.collection.objects.link(o);cu.materials.append(stone)
def cyl(r1,r2,z,h,m):bpy.ops.mesh.primitive_cone_add(vertices=40,radius1=r1,radius2=r2,depth=h,location=(tw[0],tw[1],z+h/2));bpy.context.object.data.materials.append(m)
core=simple('core',(1,.42,.13),em=1.5);cyl(6,4.6,3,155,core);cyl(11.5,12,166,2,stone);cyl(9,9,168,4,glow);cyl(11,11,172,1.4,stone);cyl(6.5,6.5,173.4,4,glow);cyl(8,7,177.4,1.4,stone);cyl(1.2,.3,178,24,stone)
# bridge
by=560;bx=xc(by);conc=simple('conc',(.22,.18,.15),.8,far=6000);box(bx,by,11,2*half+140,20,2.4,conc)
for i in range(-4,5): box(bx+i*40,by,-2,5,18,13,conc)
for i in range(-13,14):
    for s in(-9,9):
        box(bx+i*17,by+s,13,.35,.35,8,conc);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.85,location=(bx+i*17,by+s,21.4));bpy.context.object.data.materials.append(lamp)
for i in range(26 if night else 0): box(bx+random.uniform(-230,230),by+random.choice((-4,4)),13.4,4,1.9,1.4,simple('car',random.choice([(1,.08,.03),(1,.85,.6)]),em=5))
# pyramids on the horizon
pm,N,L=mat('pyr');e=N.new('ShaderNodeEmission');e.inputs[0].default_value=(.62,.50,.46,1) if morn else (.40,.13,.085,1) if not night else (.045,.06,.12,1);L.new(e.outputs[0],N['Material Output'].inputs[0])
for x,y,s in((1500,9300,430),(2230,9800,440),(2760,10300,240)) if view=='tall' else ((-2700,9300,430),(-1960,9800,440),(-1420,10300,240)):mesh('p',[(x-s,y-s,0),(x+s,y-s,0),(x+s,y+s,0),(x-s,y+s,0),(x,y,s*1.27)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],pm)
# sky
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;N,L=w.node_tree.nodes,w.node_tree.links;tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],sp.inputs[0]);cr=N.new('ShaderNodeValToRGB');L.new(sp.outputs[2],cr.inputs[0]);e=cr.color_ramp.elements
stops=[(0,(.10,.13,.25)),(.08,(.05,.085,.19)),(.3,(.014,.03,.085)),(1,(.004,.01,.03))] if night else [(0,(1,.40,.14)),(.05,(.98,.33,.15)),(.13,(.60,.20,.20)),(.27,(.14,.13,.24)),(.5,(.02,.06,.12)),(1,(.006,.02,.045))]
stops=[(0,(1,.66,.38)),(.05,(1,.70,.46)),(.14,(.74,.74,.74)),(.32,(.30,.52,.74)),(1,(.10,.28,.52))] if morn else stops
e[0].position,e[0].color=stops[0][0],(*stops[0][1],1);e[1].position,e[1].color=stops[-1][0],(*stops[-1][1],1)
for p,c in stops[1:-1]: q=e.new(p);q.color=(*c,1)
L.new(cr.outputs[0],N['Background'].inputs[0]);N['Background'].inputs[1].default_value=.8
if not night:
    bpy.ops.object.light_add(type='SUN',rotation=(math.radians(66),0,math.radians(128)) if morn else (math.radians(83),0,math.radians(196)));l=bpy.context.object.data;l.energy=6 if morn else 1.5;l.color=(1,.70,.40) if morn else (1,.45,.2);l.angle=.05
# interior
Z0=92;ch=Z0+1.5;CH=9 if view=='tall' else 3.6;dark=simple('dark',(.012,.016,.018),.35);floor=simple('floor',(.03,.028,.026),.16);wood=simple('wood',(.13,.055,.025),.32);alu=simple('alu',(.45,.46,.48),.28,1);key=simple('key',(.02,.02,.024),.5)
if view not in('night','morning'):
    box(0,-3,Z0-.2,30,15.2,.2,floor);box(0,-3,Z0+CH,30,15.2,.3,dark)
    for i in range(-6,7): box(i*2.6+(1.2 if view=="tall" else float(os.environ.get("MX",".6"))),4.5,Z0,.09,.22,CH,dark)
    box(0,4.5,Z0,30,.24,.12,dark);box(0,4.5,Z0+CH-.1,30,.24,.12,dark)
    pass
import json
ON=os.environ.get('ON','012');TALL=view=='tall'
# the lamp: the three diamonds of the logo, one per service
YL=2.7;T=Z0+.72;S=.222;d=S*math.sqrt(2)/2*1.055;zc=T+.075+S*math.sqrt(2)/2
def rbox(x,y,z,sx,sy,sz,m,bev=.004,seg=4):
    o=box(0,0,-sz/2,sx,sy,sz,m);o.location=(x,y,z+sz/2)
    if bev: b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=seg;b.limit_method='NONE';[setattr(p,'use_smooth',True) for p in o.data.polygons]
    return o
def lgt(x,y,z,e,size,col,to):
    bpy.ops.object.light_add(type='AREA',location=(x,y,z));l=bpy.context.object;l.data.energy=e;l.data.size=size;l.data.color=col;l.rotation_euler=(Vector(to)-l.location).to_track_quat('-Z','Y').to_euler();l.visible_camera=False;return l
brass=simple('brass',(.62,.36,.10),.24,1);unl=simple('unl',(.012,.135,.15),.13);amb=simple('amb',(1,.235,0),.4,em=.82);gd=simple('gd',(.004,.022,.028),.35);gc=simple('gc',(1,.86,.6),.4,em=.22)
wd,N,L=mat('tbl');b=N['Principled BSDF'];b.inputs['Roughness'].default_value=.3
tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.1,14,1);nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=3.2;nz.inputs['Detail'].default_value=9;nz.inputs['Distortion'].default_value=.7;L.new(tc.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],nz.inputs[0]);cr=N.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.32;cr.color_ramp.elements[0].color=(.035,.012,.006,1);cr.color_ramp.elements[1].position=.72;cr.color_ramp.elements[1].color=(.17,.066,.028,1);L.new(nz.outputs[0],cr.inputs[0]);L.new(cr.outputs[0],b.inputs['Base Color'])
rbox(0,YL-.62,T-.05,4.6,2.3,.05,wd,.008)
G=json.load(open('hero-lamp-glyphs.json'));PT=[]
for k,(x,z) in enumerate(((d,d),(-d,d),(0,0))):
    on=str(k) in ON
    o=rbox(x,YL,zc+z-S/2,S,.1,S,amb if on else unl,.026,8);o.rotation_euler=(0,math.pi/4,0)
    c=bpy.data.curves.new('g','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=.006;c.bevel_depth=.002;c.bevel_resolution=2;q=.125
    for P in G[k]:
        s=c.splines.new('POLY');s.points.add(len(P)-1);s.use_cyclic_u=True
        for i,(a,e) in enumerate(P): s.points[i].co=(a*q,e*q,0,1)
    g=bpy.data.objects.new('g',c);sc.collection.objects.link(g);g.rotation_euler=(math.pi/2,0,0);g.location=(x,YL-.056,zc+z);c.materials.append(gd if on else gc)
    PT.append((x-d,x+d,zc+z-d,zc+z+d))
    if on: lgt(x*.6,YL-.09,zc+z*.4-d*.8,1.0 if ON!='012' else .5,.2,(1,.52,.14),(x*.6,YL-.45,T)).data.specular_factor=.1
rbox(0,YL,T,.40,.19,.032,brass,.006);bpy.ops.mesh.primitive_cylinder_add(radius=.015,depth=.06,location=(0,YL,T+.05));bpy.context.object.data.materials.append(brass)
lx=0 if TALL else .9
# a phone face down, a pen and a cup, off to the sides
cup=simple('cup',(.75,.70,.62),.3);cx,cy=(.36,YL-.02) if TALL else (-.41,YL-.12)
for r,h,z in((.066,.007,0),(.034,.062,.007)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=h,location=(cx,cy,T+z+h/2));o=bpy.context.object;o.data.materials.append(cup);b=o.modifiers.new('b','BEVEL');b.width=.0025;b.segments=3;[setattr(p,'use_smooth',True) for p in o.data.polygons]
bpy.ops.mesh.primitive_torus_add(location=(cx+.04,cy,T+.04),major_radius=.018,minor_radius=.005,rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(cup)
lgt(-1.1,YL-1.5,Z0+2.3,5,1.1,(1,.80,.60),(0,YL,Z0+1));lgt(1.3,YL-1.0,Z0+1.7,3.5,.7,(.55,.82,1),(0,YL,Z0+1));lgt(0,YL+1.1,Z0+2.2,11,1.4,(1,.55,.30),(0,YL,Z0+.9)).data.specular_factor=.05
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.clip_end=20000;cam.sensor_fit='HORIZONTAL'
hz=float(os.environ.get('HZ','.60' if TALL else '.62'));rz=float(os.environ.get('RZ','3'));D=float(os.environ.get('CD','1.2' if TALL else '2.1'));cam.lens=38 if TALL else 35
ch=T+float(os.environ.get('CH','.25'));px=0 if TALL else float(os.environ.get('PX','.54'))
a=math.radians(rz);co.location=(px+D*math.sin(a),YL-D*math.cos(a),ch);co.rotation_euler=(math.pi/2,0,a)
cam.shift_y=(hz-.5)*H/W
r=sc.render;r.resolution_x,r.resolution_y=W,H
from bpy_extras.object_utils import world_to_camera_view as wv
bpy.context.view_layer.update();pc=lambda x,y,z:(lambda c:(round(c[0]*100,2),round(100-c[1]*100,2)))(wv(sc,co,Vector((x,y,z))))
for x0,x1,z0,z1 in PT: print('DIA',pc(x0,YL-.05,(z0+z1)/2),pc(x1,YL-.05,(z0+z1)/2),pc((x0+x1)/2,YL-.05,z1),pc((x0+x1)/2,YL-.05,z0))
for lane in(-4,4): print('LANE',lane,[pc(bx+dd,by+lane,14.2) for dd in(-235,0,235)])
if os.environ.get('BD'):
    q=[float(v) for v in os.environ['BD'].split(',')];r.use_border=True;r.use_crop_to_border=True;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=q[0],q[2],1-q[3],1-q[1]
for o in bpy.data.objects:
    if o.type=='LIGHT' and o.data.type=='SUN': o.data.specular_factor=.12
r.engine='CYCLES';r.resolution_x,r.resolution_y=W,H;sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.max_bounces=6;sc.cycles.sample_clamp_indirect=4;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.75 if morn else .35;r.filepath=out;r.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True)
