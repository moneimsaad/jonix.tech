# Backdrop of the work section: Mafatih means keys, so a wall of brass keys on hooks with amber tags
import bpy,sys,math,random
out,W,H,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def M(c,r,m=0,bump=0):
    k=bpy.data.materials.new('m');k.use_nodes=True;N,L=k.node_tree.nodes,k.node_tree.links;b=N['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if bump:
        t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=60;p=N.new('ShaderNodeBump');p.inputs['Strength'].default_value=bump;L.new(t.outputs[0],p.inputs['Height']);L.new(p.outputs[0],b.inputs['Normal'])
    return k
wall=M((.008,.05,.058),.62,0,.12);rail=M((.005,.03,.035),.4);brass=[M((.80,.46,.13),.24,1),M((.62,.36,.12),.32,1),M((.9,.62,.28),.2,1)];amber=M((1,.36,.02),.4);teal=M((.03,.22,.23),.45);cream=M((.75,.66,.5),.5)
def add(m,p):
    o=bpy.context.object;o.data.materials.append(m);o.parent=p
    for f in o.data.polygons:f.use_smooth=True
    return o
def box(x,y,z,a,b,c,m,p=None,bv=.004):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(a,b,c);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);v=o.modifiers.new('b','BEVEL');v.width=bv;v.segments=3;o.data.materials.append(m);o.parent=p;return o
def cyl(x,y,z,r,h,m,p,rx=0,ry=0):
    bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=r,depth=h,location=(x,y,z),rotation=(rx,ry,0));return add(m,p)
def tor(x,y,z,R,r,m,p,rx=math.pi/2,rz=0):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=48,minor_segments=14,location=(x,y,z),rotation=(rx,0,rz));return add(m,p)
def key(x,z,s):
    e=bpy.data.objects.new('e',None);sc.collection.objects.link(e);m=random.choice(brass);k=random.random()
    cyl(0,-.03,.0,.009,.07,rail,e,math.pi/2)
    if k<.5: tor(0,-.045,-.055,.052,.013,m,e)
    elif k<.8:
        for a in(-.032,.032):tor(a,-.045,-.06,.032,.011,m,e)
        tor(0,-.045,-.028,.03,.011,m,e)
    else: tor(0,-.045,-.055,.05,.012,m,e);cyl(0,-.045,-.055,.02,.012,m,e,math.pi/2)
    L=random.uniform(.17,.24);cyl(0,-.045,-.105-L/2,.0115,L,m,e);cyl(0,-.045,-.115,.019,.014,m,e)
    for i in range(random.choice((2,3))): box(.026,-.045,-.105-L+.018+i*.03,.04 if i%2 else .052,.012,.017,m,e,.002)
    if random.random()<.55:
        t=box(-.03,-.058,-.17,.075,.008,.075,random.choice((amber,amber,teal,cream)),e,.006);t.rotation_euler=(0,math.radians(45+random.uniform(-7,7)),0)
    e.location=(x,0,z);e.scale=(s,s,s);e.rotation_euler[1]=math.radians(random.uniform(-5,5))
box(0,.05,0,6,.1,8,wall)
for r in range(-2,4) if W>H else range(-5,6):
    z=r*.46+.16;box(0,-.012,z,6,.03,.07,rail)
    for c in range(-7,8) if W>H else range(-5,6): key(c*.27+(.135 if r%2 else 0),z,1.05)
def area(x,y,z,s,e,c,rx,rz):
    bpy.ops.object.light_add(type='AREA',location=(x,y,z),rotation=(math.radians(rx),0,math.radians(rz)));l=bpy.context.object.data;l.size=s;l.energy=e;l.color=c
area(-1.6,-1.3,1.9,.5,62,(1,.68,.34),52,-48);area(1.7,-1.5,.2,.8,20,(.4,.85,.95),88,48);area(0,-2.2,2.6,1.2,24,(1,.8,.6),42,0)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.05,.12,.14,1);w.node_tree.nodes['Background'].inputs[1].default_value=.35
c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);sc.collection.objects.link(o);sc.camera=o;o.location=(0,-3.4,0);o.rotation_euler=(math.pi/2,0,0);c.sensor_fit='VERTICAL';c.lens=50;c.dof.use_dof=True;c.dof.focus_distance=3.0;c.dof.aperture_fstop=1.6
r=sc.render;r.engine='CYCLES';r.resolution_x,r.resolution_y=W,H;sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';r.filepath=out;bpy.ops.render.render(write_still=True)
