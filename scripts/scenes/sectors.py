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
if kind=='shop':
    room('14525c','8a5a36');wood=M('a8693a',.45,wood=True);cols=['ffb020','c9502a','f3ecdf','9fcfc9','0c4048','d98a5b']
    for X in(-2.7,2.7):
        for z in(.5,1.12,1.74,2.36):
            box(X,4.78,z,1.9,.4,.045,wood);
            for k in range(6):
                c=M(random.choice(cols),.35);x=X-.76+k*.3+random.uniform(-.03,.03);h=random.uniform(.16,.4)
                if random.random()<.45: cyl(x,4.76,z+.045,.075,h,c,.045,.02);
                elif random.random()<.5: ball(x,4.76,z+.045+.1,.1,c)
                else: box(x,4.76,z+.045,.15,.2,h*.8,c)
        for a in(-.96,.96): box(X+a,4.78,0,.04,.4,2.75,wood)
        light(X,4.2,3.2,28,.8,t=(X,4.8,1.4))
    cyl(0,4.98,1.25,.62,.03,brass,rx=0);bpy.context.object.rotation_euler[0]=math.pi/2;bpy.context.object.location=(0,4.97,1.95);cyl(0,4.9,1.9,.58,.012,M('e0a24a',.42,1));bpy.context.object.rotation_euler[0]=math.pi/2;bpy.context.object.location=(0,4.94,1.95)
    cyl(0,2.3,0,1.75,.02,M('e9dcc4',.95));cyl(0,2.3,.02,1.5,.006,M('c9502a',.95));cyl(0,2.3,.026,1.42,.006,M('e9dcc4',.95))
    armchair(0,2.3,M('ffb020',.75),.12,1.45);cyl(1.05,2.0,0,.22,.02,blk);cyl(1.05,2.0,.02,.02,.5,blk);cyl(1.05,2.0,.52,.32,.035,wood);cyl(1.05,2,.555,.07,.2,M('9fcfc9',.3),.045)
    cyl(-1.15,2.7,0,.18,.03,brass);cyl(-1.15,2.7,.03,.014,1.55,brass);cyl(-1.15,2.7,1.5,.27,.3,M('ffdca0',em=2.2),.19)
    armchair(-2.7,2.6,M('c9502a',.75),.5,1.2);box(2.75,2.5,0,1.5,.6,.95,M('0c4048',.4),.03);box(2.75,2.5,.95,1.6,.7,.05,wood);box(2.6,2.45,1.0,.2,.14,.02,blk);pic(2.6,2.4,1.24,.62,.38,tex(D+'cairo/dash.png',1.2),rx=-.15);box(2.6,2.44,1.05,.66,.03,.42,blk,.01,rx=-.15)
    for x in(-.7,.0,.7): pend(x,2.4,2.35+.18*(x==0),M('c9502a' if x else '0c4048',.4),.22,20)
elif kind=='clinic':
    room('a9d6cf','d9d6cc',wood=False);w=M('f6f4ee',.4);oak=M('c79a66',.45,wood=True);teal=M('0c4048',.5)
    for i in range(22): box(-1.65+i*.157,4.93,0,.075,.08,3.3,oak,.006)
    cr=M('ffffff',em=2.6);box(0,4.84,2.08,.6,.06,.2,cr,.02);box(0,4.84,1.88,.2,.06,.6,cr,.02);light(0,4.3,2.2,14,.8,(.9,1,.98),(0,5,2))
    box(0,3.0,0,2.7,.7,1.02,w,.06);box(0,2.64,.12,2.4,.03,.75,oak,.01);box(0,2.95,1.02,2.9,.85,.05,teal,.02);box(-.5,2.98,1.07,.25,.18,.02,blk);box(-.5,3.0,1.1,.04,.04,.2,blk);box(-.5,2.97,1.24,.86,.035,.48,blk,.015);pic(-.5,2.945,1.48,.82,.43,tex(D+'shops/clinic.png',1));cyl(.75,2.9,1.07,.055,.17,M('ffb020',.35),.04)
    for k in range(5): ball(.75+random.uniform(-.09,.09),2.9+random.uniform(-.06,.06),1.38+random.uniform(-.06,.08),.05,M('c9502a',.6))
    for x in(-3.0,-2.35): chair(x,2.6,M('ffb020',.6),math.radians(180+0)*0+math.pi*.0,brass)
    box(-2.7,4.4,.35,1.6,.55,.14,teal,.05);box(-2.7,4.68,.45,1.6,.12,.5,teal,.05);[cyl(-2.7+a,4.4,0,.02,.36,brass) for a in(-.65,.65)]
    plant(3.1,4.2,1.35);plant(-3.65,3.6,1.0);box(2.75,4.9,1.45,.9,.05,1.2,w,.02);pic(2.75,4.86,2.05,.78,1.06,None or M('0c4048',.6));ball(2.75,4.86,2.1,.2,M('ffb020',.6),1);
    chair(2.4,2.7,M('0c4048',.6),-.5,brass);chair(3.15,2.9,M('0c4048',.6),-.7,brass)
    for x in(-2.4,0,2.4): cyl(x,2.6,3.2,.55,.08,M('fff4e2',em=5));light(x,2.6,3.1,42,1,(1,.93,.84),(x,2.6,0))
elif kind=='food':
    room('a43e20','6e3d26');oak=M('9a5a30',.45,wood=True);tile=[M(c,.22) for c in('0c4048','9fcfc9','f3ecdf','ffb020')]
    for i in range(24):
        for j in range(7): box(-3.86+i*.336,4.96,1.05+j*.17,.325,.04,.16,tile[(i*2+j*3)%4 if (i+j)%3 else 2],.008)
    box(0,4.2,0,6.6,.75,1.0,M('2a1510',.5),.03);[box(-3.1+i*.27,3.81,.05,.13,.03,.9,oak,.01) for i in range(24)];box(0,4.15,1.0,6.8,.9,.06,oak,.02)
    steel=M('c9ccca',.22,1);cop=M('d0703c',.22,1)
    for x,r,h,m in((-2.6,.24,.36,cop),(-2.0,.19,.26,steel),(2.7,.26,.3,cop),(2.05,.16,.42,steel)): cyl(x,4.25,1.06,r,h,m,None,.02);cyl(x,4.25,1.06+h,r*1.03,.03,m);ball(x,4.25,1.1+h,.035,blk)
    for k in range(5): cyl(-1.35,4.1,1.06+k*.045,.09,.06,wh,.15)
    for k in range(4): cyl(1.35,4.1,1.06+k*.045,.09,.06,M('ffb020',.4),.15)
    box(0,4.86,2.33,2.9,.06,.9,oak,.02);pic(0,4.82,2.78,2.76,.78*1.05,tex(D+'shops/menu.png',1.5))
    for x,y in((0,2.0),(-2.35,2.2),(2.35,2.2)):
        cyl(x,y,0,.28,.03,blk);cyl(x,y,.03,.035,.7,blk);cyl(x,y,.73,.52,.045,oak);cyl(x-.12,y-.12,.775,.09,.075,wh,.16);ball(x-.12,y-.12,.84,.12,M('b5722d',.8),.5);[ball(x-.12+random.uniform(-.07,.07),y-.12+random.uniform(-.06,.06),.895,.02,M(random.choice(('c9301a','f0c060','5a2c12')),.6)) for _ in range(12)];cyl(x+.2,y+.05,.775,.045,.17,M('7c9a34',.15),.055);cyl(x+.05,y+.22,.775,.035,.09,M('b3321c',.3))
        for s in(-1,1): cyl(x+s*.78,y+.12,.42,.19,.06,M('ffb020',.6),None,.025);[cyl(x+s*.78+a,y+.12+b,0,.013,.43,blk) for a in(-.12,.12) for b in(-.12,.12)]
        pend(x,y,1.95,M('0c4048' if x else 'ffb020',.35),.3,26)
    light(0,3.4,3.2,110,2.5,t=(0,4.6,1.2))
elif kind=='school':
    room('f0b445','9b6b42',lower='0c4048');oak=M('c48b54',.45,wood=True)
    box(0,4.93,1.22,3.7,.07,1.9,oak,.02);pic(0,4.88,2.17,3.5,1.74,tex(D+'shops/board.png',.85));box(0,4.82,1.2,3.0,.14,.03,oak);[cyl(-.6+i*.16,4.8,1.23,.012,.09,M(c,.8)) for i,c in enumerate(('ffffff','ffb020','c9502a'))]
    for Y,xs in((3.35,(-2.3,0,2.3)),(1.75,(-2.3,0,2.3))):
        for x in xs:
            box(x,Y,.7,1.25,.5,.04,oak,.015);[cyl(x+a,Y+b,0,.016,.7,blk) for a in(-.55,.55) for b in(-.2,.2)];chair(x-.3,Y-.45,M('c9502a',.55),math.pi);chair(x+.3,Y-.45,M('0c4048',.55),math.pi)
            for k in range(3): box(x-.3+random.uniform(-.02,.02),Y,.74+k*.035,.26,.19,.034,M(random.choice(('9fcfc9','c9502a','f3ecdf','0c4048','ffb020')),.6),.005,random.uniform(-.2,.2))
            cyl(x+.35,Y+.05,.74,.035,.1,M('0c4048',.4));[cyl(x+.35+random.uniform(-.015,.015),Y+.05,.78,.005,.14,M(c,.5),rx=random.uniform(-.15,.15)) for c in('ffb020','c9502a')]
    box(3.35,4.7,0,1.1,.45,.9,oak,.02);cyl(3.35,4.7,.9,.12,.03,brass);ball(3.35,4.7,1.22,.24,M('2b8c9a',.35));box(-3.3,4.72,0,1.15,.4,1.05,oak,.02);[box(-3.72+i*.085,4.7,1.05,.07,.24,random.uniform(.24,.36),M(random.choice(('c9502a','0c4048','f3ecdf','9fcfc9')),.6),.006) for i in range(10)]
    cyl(3.0,4.95,2.4,.27,.05,M('0c4048',.4));bpy.context.object.rotation_euler[0]=math.pi/2;cyl(3.0,4.92,2.4,.235,.03,wh);bpy.context.object.rotation_euler[0]=math.pi/2;box(3.0,4.885,2.42,.018,.01,.15,blk,0);box(3.045,4.885,2.42,.1,.01,.018,blk,0)
    for x in(-2.3,2.3): pend(x,2.7,2.55,M('0c4048',.4),.32,42)
    light(0,3.2,3.2,42,2,t=(0,5,2))
elif kind=='eng':
    room('17616b','7d5535');oak=M('b98250',.45,wood=True);mw=M('f4f1e9',.7);lamp=M('ffcf86',em=3)
    box(0,4.93,1.0,3.5,.05,2.06,oak,.015);pic(0,4.89,2.03,3.36,1.96,tex(D+'shops/plan.png',.8));light(0,3.9,3.2,30,1.6,t=(0,5,1.8))
    for X in(-3.0,3.0):
        for z in(.45,1.05,1.65,2.25):
            box(X,4.78,z,1.4,.38,.045,oak)
            x=X-.62
            while x<X+.5:
                t=random.uniform(.05,.1);box(x+t/2,4.76,z+.045,t,.26,random.uniform(.27,.42),M(random.choice(('f3ecdf','0c4048','c9502a','ffb020','9fcfc9','d9d0bf')),.6),.004);x+=t+.004
                if random.random()<.08: x+=.22
        for a in(-.7,.7): box(X+a,4.78,0,.04,.38,2.65,oak)
    box(0,2.4,.8,3.5,1.5,.07,oak,.02);[box(a,2.4+b,0,.07,.07,.8,blk,.01) for a in(-1.6,1.6) for b in(-.6,.6)];box(0,2.4,.87,2.0,1.15,.035,M('d9d0bf',.7),.006)
    for x,y,a,b,h in((-.62,2.65,.26,.26,.62),(-.25,2.7,.28,.24,.95),(.12,2.72,.24,.24,.72),(.55,2.62,.34,.28,.5),(-.55,2.2,.4,.24,.26),(0,2.15,.34,.3,.34),(.5,2.15,.3,.3,.22)):
        n=int(h/.075)
        for k in range(n): box(x,y,.905+k*.075,a,b,.055,mw,.004);box(x,y,.96+k*.075,a*.9,b*.9,.02,lamp if (k*3+int(x*9))%4==0 else M('0c4048',.3),0)
    for i in range(12): ball(-.85+i*.155,1.93+(i%2)*.04,.935,.036,M('3a7a52',.8))
    for x,y in((-1.35,2.1),(1.35,2.2)): box(x,y,.87,.5,.36,.006,wh,.001,.15);cyl(x+.05,y+.33,.63,.035,.55,wh,ry=math.pi/2)
    box(1.35,2.65,.87,.22,.16,.02,blk);box(1.35,2.7,.89,.04,.04,.18,blk);box(1.35,2.68,1.02,.62,.03,.38,blk,.01);pic(1.35,2.66,1.21,.59,.35,tex(D+'cairo/dash.png',1.2))
    for x in(-1.1,0,1.1): chair(x,1.35,M('ffb020' if x==0 else 'c9502a',.6),math.pi,brass)
    for x in(-1.1,0,1.1): pend(x,2.4,2.4,M('0c2c32',.35),.27,30)
elif kind=='travel':
    room('7a2f22','6b452c',lower='0c3a40');oak=M('8b5230',.42,wood=True);teal=M('0c4048',.45);D2=D+'v8r/'
    def arch(x,z,w,h,m,fw=.05):
        r=w/2;pts=[(-r,0),(r,0),(r,h-r*1.25)];n=18
        for i in range(1,n+1):
            t=i/n;a=t*math.pi/2;pts.append((r*math.cos(a)**.8,h-r*1.25+r*1.25*math.sin(a)**1.12))
        pts+=[(-a,b) for a,b in reversed(pts[2:-1])]
        d=bpy.data.meshes.new('a');d.from_pydata([(a,0,b) for a,b in pts],[],[tuple(range(len(pts)))]);o=bpy.data.objects.new('a',d);sc.collection.objects.link(o);o.location=(x,4.9,z);d.materials.append(m);uv=d.uv_layers.new()
        for i,(a,b) in enumerate(pts):uv.data[i].uv=(a/w+.5,b/h)
        c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=fw;c.bevel_resolution=4;sp=c.splines.new('POLY');sp.points.add(len(pts)-1);sp.use_cyclic_u=True
        for i,(a,b) in enumerate(pts):sp.points[i].co=(a,0,b,1)
        o=bpy.data.objects.new('c',c);sc.collection.objects.link(o);o.location=(x,4.88,z);c.materials.append(brass)
    arch(0,.95,1.72,2.25,tex(D2+'mk.png',1.35));arch(-2.35,1.1,1.1,1.95,tex(D2+'md.png',1.15),.04);arch(2.35,1.1,1.1,1.95,tex(D2+'eg.png',1.15),.04)
    light(0,4.0,3.2,26,1.2,t=(0,5,1.6));[light(x,4.1,3.2,14,.8,t=(x,5,1.6)) for x in(-2.35,2.35)]
    box(0,2.95,0,3.3,.8,.98,teal,.06);[box(-1.5+i*.2,2.535,.1,.09,.03,.78,oak,.01) for i in range(16)];box(0,2.92,.98,3.5,.95,.055,M('f3ecdf',.25),.02)
    box(-.75,2.98,1.035,.25,.18,.02,blk);box(-.75,3.0,1.05,.04,.04,.2,blk);box(-.75,2.97,1.2,.84,.035,.5,blk,.015);pic(-.75,2.945,1.45,.8,.46,tex(D2+'tb.png',1.1))
    # plane model on stand
    pw=M('fbf7ee',.25);am=M('ffb020',.35);cyl(1.05,2.8,1.035,.13,.03,brass);cyl(1.05,2.8,1.06,.011,.3,brass)
    def P(o):o.rotation_mode='XYZ';return o
    e=bpy.data.objects.new('e',None);sc.collection.objects.link(e)
    f=ball(0,0,0,.075,pw);f.scale=(5.2,1,1);pr=[f]
    def slab(pts,t,m):
        d=bpy.data.meshes.new('w');d.from_pydata([(*p,) for p in pts]+[(p[0],p[1],p[2]+t) for p in pts],[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]);o=bpy.data.objects.new('w',d);sc.collection.objects.link(o);d.materials.append(m);return o
    for s in(-1,1): pr.append(slab([(.09,0,-.02),(-.09,0,-.02),(-.24,.5*s,.03),(-.15,.5*s,.03)],.012,am));pr.append(slab([(-.28,0,.02),(-.37,0,.02),(-.42,.17*s,.04),(-.37,.17*s,.04)],.01,am))
    d=bpy.data.meshes.new('t');d.from_pydata([(-.25,-.006,.04),(-.37,-.006,.04),(-.43,-.006,.25),(-.37,-.006,.25),(-.25,.006,.04),(-.37,.006,.04),(-.43,.006,.25),(-.37,.006,.25)],[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]);o=bpy.data.objects.new('t',d);sc.collection.objects.link(o);d.materials.append(am);pr.append(o)
    for o in pr:o.parent=e
    e.location=(1.05,2.8,1.42);e.rotation_euler=(.1,-.2,2.75)
    
    pass
    # suitcases
    def case(x,y,w,h,c,rz=0):
        q=bpy.data.objects.new('q',None);sc.collection.objects.link(q);m=M(c,.38);d=w*.48
        L=[box(0,0,.07,w,d,h,m,.07)]+[box(-w*.36+i*w*.12,-d/2,.14,.018,.02,h-.14,M(c,.55),.008) for i in range(7)]+[cyl(a,b,0,.035,.05,blk) for a in(-w*.36,w*.36) for b in(-d*.3,d*.3)]+[cyl(a,d*.3,h+.05,.011,.32,M('c9ccca',.25,1)) for a in(-w*.2,w*.2)]+[box(0,d*.3,h+.36,w*.48,.035,.035,blk,.012),box(0,-d*.05,h+.075,w*.3,.035,.03,blk,.01)]
        for o in L:o.parent=q
        q.location=(x,y,0);q.rotation_euler[2]=rz
    case(-1.62,1.75,.56,.82,'ffb020',.28);case(-2.2,2.0,.48,.62,'9fcfc9',.1);case(1.75,1.8,.56,.86,'0f5a63',-.25);case(2.3,2.1,.46,.6,'f3ecdf',-.05);case(1.3,1.45,.42,.52,'c9502a',-.4)
    armchair(-3.15,3.1,M('0f5a63',.7),math.pi/2+.2,1.0);armchair(3.2,3.2,M('0f5a63',.7),-math.pi/2-.2,1.0);plant(-3.5,4.4,1.25);plant(3.5,4.4,1.25)
    # brass lanterns
    for x,z in((-1.35,2.35),(1.35,2.35),(-3.1,2.5),(3.1,2.5)):
        g=M('ffc873',em=5);cyl(x,3.0,z+.3,.005,3.3-z-.3,brass,bev=0);cyl(x,3,z+.2,.12,.14,brass,.015,v=8);cyl(x,3,z,.085,.2,g,.085,v=8);cyl(x,3,z-.05,.09,.05,brass,.12,v=8)
        for i in range(8):
            a=i*math.pi/4+math.pi/8;cyl(x+.115*math.cos(a),3+.115*math.sin(a),z-.01,.008,.22,brass,bev=0)
        bpy.ops.object.light_add(type='POINT',location=(x,2.75,z+.05));l=bpy.context.object.data;l.energy=16;l.color=(1,.72,.42);l.shadow_soft_size=.12
    cyl(0,1.75,0,1.9,.012,M('0c4048',.95));cyl(0,1.75,.012,1.72,.005,M('d9b06a',.95));cyl(0,1.75,.017,1.64,.005,M('0c4048',.95))
elif kind=='law':
    room('54301f','5a3520');oak=M('8b5230',.42,wood=True);lea=M('8f3a20',.38);lea2=M('123f46',.4)
    pic(0,5.6,1.95,8,4.5,tex(D+'cairo/wide-l1.png' if False else D+'cairo/night.png',1.5));bpy.data.objects.remove(next(o for o in bpy.data.objects if o.type=='MESH' and abs(o.location.y-5.05)<.01))
    box(0,5.0,0,8.2,.12,.95,oak,.01);box(0,5.0,2.9,8.2,.12,.5,oak,.01);[box(x,5,0,.1,.14,3.3,oak,.01) for x in(-1.35,0,1.35)]
    for X in(-2.72,2.72):
        box(X,5.0,0,2.66,.1,3.3,oak,.01);[box(X+a,4.76,0,.06,.42,3.0,oak,.008) for a in(-1.28,-.43,.43,1.28)]
        for z in(.06,.6,1.14,1.68,2.22,2.9):
            box(X,4.76,z,2.6,.42,.045,oak,.008)
            if z>2.5: continue
            for s in range(3):
                x=X-1.24+s*.855;e=x+.78;col=random.choice(('8f2e1c','123f46','c08a3a','2b3a55','3b2a20'))
                while x<e-.07:
                    t=random.uniform(.045,.075)
                    if random.random()<.07: x+=.12;continue
                    h=random.uniform(.33,.42);box(x+t/2,4.72,z+.045,t,.26,h,M(col,.5),.006);box(x+t/2,4.588,z+.045+h*.72,t*.9,.004,.025,brass,0);x+=t+.003
        light(X,3.9,3.2,34,1.6,t=(X,4.8,1.2))
    box(0,2.7,0,2.5,.95,.76,oak,.03);box(0,2.7,.76,2.75,1.15,.06,M('3a1d12',.25),.02);[box(a,2.21,.12,.7,.03,.52,M('6e3c22',.4),.02) for a in(-.8,0,.8)]
    e=[box(0,3.75,.45,.72,.66,.16,lea,.07),box(0,4.08,.55,.7,.16,.95,lea,.08,rx=-.12),box(-.4,3.75,.58,.1,.55,.14,lea,.04),box(.4,3.75,.58,.1,.55,.14,lea,.04)]
    cyl(-.85,2.75,.82,.1,.03,brass);cyl(-.85,2.75,.85,.014,.3,brass);box(-.85,2.72,1.13,.42,.17,.09,M('1d6a4f',.2,em=.35),.04);bpy.ops.object.light_add(type='POINT',location=(-.85,2.68,1.08));bpy.context.object.data.energy=7;bpy.context.object.data.color=(1,.75,.4)
    box(.1,2.55,.82,.36,.28,.012,M('b9bcc0',.3,1),.004);box(.1,2.72,.83,.36,.012,.25,M('b9bcc0',.3,1),.004,rx=-.25);
    [box(.85+random.uniform(-.02,.02),2.7,.82+k*.05,.36,.27,.048,M(c,.5),.006,random.uniform(-.12,.12)) for k,c in enumerate(('8f2e1c','123f46','c08a3a'))]
    # scales of justice
    cyl(.5,2.9,.82,.09,.025,brass);cyl(.5,2.9,.84,.012,.42,brass);cyl(.5,2.9,1.03,.008,.44,brass,ry=math.pi/2)
    for a in(-.2,.2): cyl(.5+a,2.9,1.06,.002,.19,brass,bev=0);cyl(.5+a,2.9,1.05,.03,.02,brass,.075)
    for x,r in((-1.0,.28),(1.0,-.28)): armchair(x,1.35,lea2,math.pi+r,.98)
    cyl(0,1.9,0,2.2,.015,M('7a2c1c',.95));cyl(0,1.9,.015,2.0,.005,M('c79a5a',.95));cyl(0,1.9,.02,1.93,.005,M('7a2c1c',.95))
    for x in(-.7,.7): pend(x,2.6,2.45,brass,.22,30)
elif kind=='estate':
    room('d9b27a','8a6440',side='c99d62');oak=M('b98250',.45,wood=True);mw=M('fbf7ee',.6);teal=M('0c4048',.45);lamp=M('ffc873',em=5)
    for i in range(52): box(-4+i*.157,4.93,0,.07,.07,3.3,oak,.006)
    box(0,4.86,1.12,3.3,.06,1.72,blk,.02);pic(0,4.82,1.98,3.2,1.6,tex(D+'shops/rent.png',1.1))
    box(0,2.35,0,2.9,1.7,.72,teal,.05);box(0,2.35,.72,3.0,1.8,.05,mw,.015);box(0,2.35,.77,2.8,.16,.006,M('8f8b80',.8),0);box(-.35,2.35,.771,.16,1.6,.006,M('8f8b80',.8),0);box(1.05,2.72,.77,.55,.5,.008,M('2f9fb0',.06),0)
    B=[(-1.1,2.8,.36,.3,.62),(-.68,2.82,.24,.3,.85),(0,2.85,.3,.3,1.02),(.42,2.8,.26,.36,.7),(-1.12,1.95,.4,.34,.3),(-.7,1.93,.22,.3,.42),(.02,1.92,.34,.3,.34),(.5,1.93,.3,.32,.46),(1.05,1.92,.42,.3,.25)]
    for x,y,a,b,h in B:
        for k in range(int(h/.07)): box(x,y,.775+k*.07,a,b,.045,mw,.004);box(x,y,.82+k*.07,a*.92,b*.92,.025,lamp if (k*5+int(x*7))%3==0 else M('123f46',.25),0)
    for i in range(34):
        x=-1.35+random.random()*2.7;y=random.choice((2.5,2.2,2.52,2.18));ball(x,y,.81,.032,M('3f8a5a',.8))
    box(-3.0,2.6,.2,.85,1.9,.24,M('0c4048',.7),.09);box(-3.4,2.6,.2,.22,1.9,.7,M('0c4048',.7),.08);[box(-2.98,2.6+a,.44,.74,.86,.14,M('145560',.75),.06) for a in(-.45,.45)];box(-3.2,3.2,.58,.16,.42,.4,M('ffb020',.7),.07,.0)
    for y in(2.0,3.2): armchair(3.0,y,M('c9502a',.7),-math.pi/2,.98)
    plant(-3.3,4.35,1.3);plant(3.4,4.35,1.3)
    for x in(-.95,0,.95): pend(x,2.4,2.55,M('0c4048',.35),.25,30)
    for X in(-2.55,2.55):
        box(X,4.87,1.1,1.25,.06,1.66,blk,.02);box(X,4.83,1.15,1.16,.03,1.56,M('0c4048',.6),.01)
        for i in range(4):
            for j in range(4):
                if (i*3+j*5+int(X))%7==0: continue
                x=X-.42+i*.28;z=2.56-j*.37;cyl(x,4.79,z,.012,.05,brass,rx=math.pi/2);bpy.ops.mesh.primitive_torus_add(location=(x,4.775,z-.03),major_radius=.036,minor_radius=.006,rotation=(math.pi/2,0,0));fin(bpy.context.object,brass)
                box(x,4.77,z-.2,.085,.014,.13,M(random.choice(('ffb020','ffb020','f3ecdf','c9502a')),.4),.006);box(x+.052,4.765,z-.2,.02,.01,.15,brass,.003)
        light(X,3.9,3.2,26,1,t=(X,4.8,1.9))
    light(0,3.4,3.2,40,3,t=(0,4.8,1.6))
else:
    room('1f3560','2a3547',side='182a4e');oak=M('8a5534',.4,wood=True);W2=tex(D+'cairo/night.png',1.6);
    pic(0,5.6,1.75,11.5,6.45,W2);bpy.data.objects.remove(next(o for o in bpy.data.objects if o.type=='MESH' and abs(o.location.y-5.05)<.01))
    for i in range(6): box(-4+i*1.6,5,0,.07,.14,3.3,blk,.006)
    box(0,5,0,8.2,.2,.12,blk);box(0,5,2.95,8.2,.2,.4,blk)
    box(0,2.7,.72,3.7,1.25,.06,oak,.03);[box(a,2.7,0,.1,.8,.72,blk,.02) for a in(-1.4,1.4)]
    for x in(-1.25,0,1.25): chair(x,3.75,M('ffb020',.6),0,brass);chair(x+.0,1.75,M('c9502a' if x==0 else '9fcfc9',.6),math.pi,brass)
    for x in(-1.05,.35): box(x,2.62,.78,.42,.29,.014,M('b9bcc0',.3,1),.005);box(x,2.79,.79,.42,.012,.28,M('b9bcc0',.3,1),.005,rx=-.25);pic(x,2.745,.935,.39,.25,tex(D+'cairo/dash.png',1.3),rx=-.25)
    cyl(1.2,2.6,.78,.045,.1,wh);cyl(-.3,2.5,.78,.045,.1,M('c9502a',.4));box(.95,2.45,.78,.24,.32,.015,M('ffb020',.6),.004,.25)
    box(-3.3,3.9,1.15,.06,1.9,1.15,blk,.02,rz=-.35);pic(-3.255,3.88,1.725,1.8,1.05,tex(D+'cairo/dash.png',1.4),rz=math.pi/2-.35)
    plant(3.3,4.2,1.5)
    for x in(-1.1,0,1.1): pend(x,2.7,2.15,M('0c1626',.35),.26,24)
    light(0,1,3.2,26,2,t=(0,3,.6))
light(0,-3.2,3.6,{'food':190,'office':120,'eng':110,'law':150,'travel':120,'estate':70,'shop':120,'school':110}.get(kind,60),3,(1,.82,.66),(0,2.6,.6))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.035,.06,1)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;co.location=(0,-4.1,1.62);co.rotation_euler=(Vector((0,3,.92))-co.location).to_track_quat('-Z','Y').to_euler();cam.lens=37;cam.dof.use_dof=True;cam.dof.focus_distance=6.4;cam.dof.aperture_fstop=3.2
import os
if W/H>1.5: cam.lens=float(os.environ.get('LENS','31'));cam.shift_x=.13;cam.shift_y=-.01;co.rotation_euler=(Vector((0,3,1.25))-co.location).to_track_quat('-Z','Y').to_euler()
r=sc.render;r.engine='CYCLES';r.resolution_x,r.resolution_y=W,H;sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.max_bounces=6;sc.cycles.sample_clamp_indirect=4;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.5;r.filepath=out;bpy.ops.render.render(write_still=True)
