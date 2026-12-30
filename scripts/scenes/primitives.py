import bpy,sys,math,random
from mathutils import Vector
kind,out,W,H,spp=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;random.seed(5)
hexc=lambda h:tuple(((int(h[i:i+2],16)/255)**2.2) for i in(0,2,4))
def M(h,rough=.55,metal=0,em=0,wood=False):
    c=hexc(h);m=bpy.data.materials.new('m');m.use_nodes=True;N,L=m.node_tree.nodes,m.node_tree.links;b=N['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if em:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=em
    if wood:
        t=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.2,9,9);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.2;n.inputs['Detail'].default_value=6;r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.72;r.color_ramp.elements[0].color=(*[x*.5 for x in c],1);r.color_ramp.elements[1].color=(*[min(1,x*1.35) for x in c],1)
        L.new(t.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],n.inputs[0]);L.new(n.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color'])
    return m
def tex(p,em=1.0):
    m=bpy.data.materials.new('t');m.use_nodes=True;N,L=m.node_tree.nodes,m.node_tree.links;i=N.new('ShaderNodeTexImage');i.image=bpy.data.images.load(p);e=N.new('ShaderNodeEmission');e.inputs[1].default_value=em;L.new(i.outputs[0],e.inputs[0]);L.new(e.outputs[0],N['Material Output'].inputs[0]);return m
def fin(o,m,bev=0,sm=True):
    o.data.materials.append(m)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4;b.limit_method='ANGLE'
    if sm:
        for p in o.data.polygons:p.use_smooth=True
        if bev: o.modifiers.new('n','WEIGHTED_NORMAL')
    return o
def box(x,y,z,a,b,c,m,bev=.012,rz=0,rx=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z+c/2),rotation=(rx,0,rz));o=bpy.context.object;o.scale=(a,b,c);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return fin(o,m,min(bev,min(a,b,c)*.49) if bev else 0,bool(bev))
def cyl(x,y,z,r,h,m,r2=None,bev=.006,rx=0,ry=0,v=48):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=h,location=(x,y,z+h/2),rotation=(rx,ry,0));return fin(bpy.context.object,m,min(bev,h*.4,r*.4))
def ball(x,y,z,r,m,sz=1):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=24,radius=r,location=(x,y,z));o=bpy.context.object;o.scale[2]=sz;return fin(o,m)
def pic(x,y,z,w,h,m,rz=0,rx=0):
    d=bpy.data.meshes.new('p');d.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]);o=bpy.data.objects.new('p',d);sc.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=(rx,0,rz);d.materials.append(m);uv=d.uv_layers.new()
    for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=c
def light(x,y,z,e,s=.5,c=(1,.76,.5),t=None):
    bpy.ops.object.light_add(type='AREA',location=(x,y,z));o=bpy.context.object;o.data.energy=e;o.data.size=s;o.data.color=c
    if t:o.rotation_euler=(Vector(t)-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler()
bulb=M('ffc46b',em=14);blk=M('14181a',.4);brass=M('c08a3a',.28,1);wh=M('efe9dd',.6);T45=math.radians(45)
def pend(x,y,z,m,r=.24,e=26,top=3.3):
    cyl(x,y,z+.2,.006,top-z-.2,blk,bev=0);cyl(x,y,z,r,.2,m,.05);cyl(x,y,z+.195,.055,.06,brass);ball(x,y,z+.03,.065,bulb);bpy.ops.object.light_add(type='POINT',location=(x,y,z-.1));l=bpy.context.object.data;l.energy=e;l.color=(1,.7,.4);l.shadow_soft_size=.1
def armchair(x,y,m,rz=0,s=1):
    e=bpy.data.objects.new('e',None);sc.collection.objects.link(e);leg=M('4a2415',.4)
    P=[box(0,0,.3,.72,.68,.2,m,.07),box(0,.33,.36,.74,.17,.66,m,.08,rx=-.16),box(-.41,.02,.24,.15,.72,.42,m,.07),box(.41,.02,.24,.15,.72,.42,m,.07)]+[cyl(a,b,0,.018,.3,leg,.03) for a in(-.33,.33) for b in(-.27,.3)]
    for o in P:o.parent=e
    e.location=(x,y,0);e.rotation_euler[2]=rz;e.scale=(s,s,s)
def chair(x,y,m,rz=0,leg=None):
    leg=leg or blk;e=bpy.data.objects.new('e',None);sc.collection.objects.link(e)
    P=[box(0,0,.44,.44,.42,.045,m,.02),box(0,.2,.62,.42,.035,.32,m,.016,rx=-.12)]+[cyl(a,b,0,.013,.45,leg) for a in(-.18,.18) for b in(-.17,.17)]+[cyl(a,.195,.45,.011,.3,leg) for a in(-.15,.15)]
    for o in P:o.parent=e
    e.location=(x,y,0);e.rotation_euler[2]=rz
def plant(x,y,s=1):
    cyl(x,y,0,.17*s,.36*s,M('d9d0bf',.7),.22*s,.02);g=M('1f5a3c',.5);
    for i in range(26):
        a=i*2.4;l=(.5+random.random()*.6)*s;t=.25+random.random()*.6;bpy.ops.mesh.primitive_uv_sphere_add(segments=14,ring_count=8,radius=1,location=(x+math.cos(a)*math.sin(t)*l*.6,y+math.sin(a)*math.sin(t)*l*.6,.4*s+math.cos(t)*l*.75));o=bpy.context.object;o.scale=(.055*s,.012,l*.42);o.rotation_euler=(0,t,a);fin(o,g)
def room(wall,fl,side=None,wood=True,lower=None):
    w=M(wall,.8);s=M(side or wall,.8);box(0,5.05,0,8.4,.1,3.4,w,0);box(-4.05,1.5,0,.1,7.4,3.4,s,0);box(4.05,1.5,0,.1,7.4,3.4,s,0);box(0,1.5,3.3,8.4,7.4,.1,M('101619',.9),0);f=M(fl,.28,wood=False)
    if wood:
        for i in range(43): box(-4.1+i*.195,1.3,-.05,.19,7.6,.05,M(random.choice((fl,fl,'%02x%02x%02x'%tuple(int(int(fl[j:j+2],16)*.86) for j in(0,2,4)))),.3),.003)
    else:
        for i in range(-5,6):
            for j in range(-3,7): box(i*.8,j*.8,-.05,.79,.79,.05,f,.004)
    if lower: box(0,4.99,0,8.2,.03,1.1,M(lower,.6),0);box(0,4.97,1.1,8.2,.05,.04,brass,.004)
D='./'

def markpts(n=10):
    P=[(24,10),(93,10),(93,27),(62,39)]
    def bz(a,b,c,d):
        for i in range(1,n+1):
            t=i/n;u=1-t;P.append(tuple(u**3*a[k]+3*u*u*t*b[k]+3*u*t*t*c[k]+t**3*d[k] for k in(0,1)))
    bz((62,39),(43,46.5),(35,53),(35,63.5));bz((35,63.5),(35,73),(43,77),(57,77));P.extend([(93,77),(77,93),(55,93)]);bz((55,93),(30,93),(17,81),(17,64));bz((17,64),(17,47),(27,36.5),(46,26));P.append((8,26));return P
def sculpt(x,y,z,h,letter,gem,base,rz=0,d=.16):
    k=h/83;e=bpy.data.objects.new('e',None);sc.collection.objects.link(e)
    def ex(pts,t,m,bev,yo=0):
        c=bpy.data.curves.new('m','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=t/2-bev;c.bevel_depth=bev;c.bevel_resolution=4;s=c.splines.new('POLY');s.points.add(len(pts)-1);s.use_cyclic_u=True
        for i,(a,b) in enumerate(pts):s.points[i].co=((a-50)*k,(93-b)*k,0,1)
        o=bpy.data.objects.new('m',c);sc.collection.objects.link(o);o.rotation_euler=(math.pi/2,0,0);o.location=(0,yo,0);c.materials.append(m);o.parent=e
    ex(markpts(),d*h,letter,.012*h);ex([(66,43.5),(80,57.5),(66,71.5),(52,57.5)],d*h*1.1,gem,.012*h)
    e.location=(x,y,z);e.rotation_euler[2]=rz
