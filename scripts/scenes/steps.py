exec(open('./v9r/prim.py').read())
import os
ST=int(os.environ.get('ST','0'));Q='./v15r/';PH=os.environ.get('PHONE')=='1' # ST: stage 0-3. PHONE=1: portrait shot, board nearly square. MASK=1: only the visible part of the screen, in white. steps-post.py joins them with steps-art.cjs
oak=M('8f5b34',.38,wood=True);wal=M('f1dbb4',.95);teal=M('0c3a42',.6);cream=M('fffaf0',.8);am=M('ffb020',.22);cl=M('c9502a',.5)
pic(-2.2,9,1.75,15.5,8.72,tex(D+'cairo/morning-f.png',1.12))
WX=.02
box(WX+2.5,2.7,-1,5,.14,5,wal,0);box(-3,2.7,-1,6.05,.14,1.55,teal,0);box(-3,2.62,.52,6.1,.3,.05,oak,.01)
for x in(-3.2,-2.2,-1.2,-.2): box(x,2.7,.5,.045,.08,3,blk,.006)
box(-3,2.7,1.95,6.05,.05,.04,blk,.006)
T=.62
box(0,.55,T-.07,6,1.5,.07,oak,.02);box(0,-.17,T-.4,6,.02,.4,teal,0);box(0,-.205,T-.045,6,.012,.02,brass,.004)

bx,by,bw,bh=-.40,.42,1.0 if PH else 1.12,1.08 if PH else .63;z0=T+.12
U=lambda x,y:(bx-bw/2+x/1600*bw,z0+bh-y/900*bh)
fr=blk if ST else M('6d4226',.4,wood=True)
box(bx,by+.03,z0-.022,bw+.044,.03,bh+.044,fr,.01)
box(bx,by+.012,z0,bw,.004,bh,M('f3f1ea' if ST==0 else '0b1214',.85 if ST==0 else .3),0);SCR=bpy.context.object
# stand
for a in(-.3,.3): box(bx+a,by+.06,T,.045,.045,.2,brass if ST==3 else blk if ST else M('6d4226',.4,wood=True),.006)
box(bx,by+.02,T,.86,.2,.022,brass if ST==3 else blk if ST else M('6d4226',.4,wood=True),.006)
def cup(x,y):
    cyl(x,y,T,.075,.008,cream,.08);cyl(x,y,T+.008,.034,.07,cream,.047,.008);cyl(x,y,T+.07,.043,.003,M('3a1c0e',.2),bev=0);bpy.ops.mesh.primitive_torus_add(location=(x+.053,y,T+.044),major_radius=.02,minor_radius=.006,rotation=(math.pi/2,0,0));fin(bpy.context.object,cream)
def rod(x,y,l,r,m,a):
    cyl(0,0,0,r,l,m);o=bpy.context.object;o.location=(x,y,T+r);o.rotation_euler=(0,math.pi/2,a)
if ST==0:
    cup(.02,.1);box(-.42,.08,T,.3,.17,.018,cl,.004,-.1);rod(-.40,.07,.26,.008,am,.25);bpy.context.object.location.z+=.02;rod(-.72,.1,.24,.008,teal,-.3)
def keys(x,y,w,d,n,m,dark=1): # low keyboard: a tray and rows of caps
    box(x,y,T,w,d,.014,blk if dark else cream,.006);k=w/n
    for r in range(4):
        yy=y+d/2-(r+.62)*d/4.25
        if r==3:
            for a,l in((-.36,.2),(0,.42),(.36,.2)): box(x+a*w,yy,T+.013,l*w,d/5.4,.011,m[0] if a else m[1],.003)
        else:
            for i in range(n):
                if i<n-1 or r%2==0: box(x-w/2+(i+.5+(.18 if r%2 else 0))*k,yy,T+.013,k*.84,d/5.4,.011,m[1] if (r,i)==(0,0) else m[0],.003)
if ST==1: # pen tablet and colour cards
    box(-.42,.09,T,.46,.2,.012,blk,.012);box(-.42,.09,T+.0115,.36,.15,.002,M('24464c',.35),.004);rod(-.34,.08,.2,.007,cream,.5);bpy.context.object.location.z+=.016
    for i,q in enumerate((teal,am,cl,cream)): box(-.80+i*.022,.10+i*.012,T+i*.004,.09,.15,.004,q,.002,.35-i*.16)
if ST==2: # keyboard, mouse, coffee
    keys(-.46,.08,.50,.17,13,(M('27474d',.5),am))
    box(-.10,.08,T,.062,.105,.03,M('1b2a2d',.4),.026);box(-.10,.105,T+.028,.008,.022,.006,am,.003);cup(.07,.1)
PX,LX=(.155,-1.03) if PH else (.03,-1.0)
if ST==3:
    box(PX,.1,T+.012,.13,.012,.25,blk,.012,0,-.14);pic(PX,.1-.0075,T+.137,.118,.232,tex(D+'v8r/ph.png',1.05),0,-.14);box(PX,.14,T,.1,.1,.014,brass,.004)
    cyl(LX,.12,T,.05,.1,M('f3ecdf',.6),.06,.008);g=M('2c7a4c',.6)
    for i in range(16):
        a=i*2.4;l=(.1+random.random()*.12)*(1 if PH else .8);bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=1,location=(LX+math.cos(a)*l*.45,.12+math.sin(a)*l*.35,T+.1+l*.6));o=bpy.context.object;o.scale=(.02,.006,l*.62);o.rotation_euler=(0,.55*math.cos(a),a);fin(o,g)
PT=[('B',(bx-bw/2,by+.01,z0),(bx+bw/2,by+.01,z0+bh))]
bpy.ops.object.light_add(type='SUN');s=bpy.context.object;s.data.energy=3.4;s.data.angle=.016;s.data.color=(1,.84,.62);s.rotation_euler=(math.radians(54),0,math.radians(-42))
e=bpy.data.objects.new('g',None);sc.collection.objects.link(e);e.rotation_euler=s.rotation_euler;e.location=Vector((1.2,2.6,1.8))+s.rotation_euler.to_matrix()@Vector((0,0,6));n0=set(o.name for o in bpy.data.objects)
for i in range(-5,6): box(i*.9,0,0,.17 if i%2 else .05,8,.03,blk,0)
for j in range(-4,5): box(0,j*.8,0,14,.06,.03,blk,0)
for o in list(bpy.data.objects):
    if o.name not in n0: o.parent=e;o.visible_camera=False
light(.3,-2.6,2.4,38,2.6,(.9,.95,1),(.2,.4,.8));light(-1.4,2.3,2.2,26,1.6,(1,.86,.7),(0,.4,.6))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.62,.6,.58,1);w.node_tree.nodes['Background'].inputs[1].default_value=.55
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;co.rotation_euler=(math.pi/2,0,0);cam.sensor_fit='HORIZONTAL';cam.lens=36;co.location=(0,-1.9,1.10)

if PH: cam.lens=48.7;co.location.x=bx;cam.shift_y=.07
cam.dof.use_dof=True;cam.dof.focus_distance=2.25;cam.dof.aperture_fstop=2.8
if os.environ.get('MASK')=='1':
    def em(v):
        k=bpy.data.materials.new('e');k.use_nodes=True;n=k.node_tree;n.nodes.clear();e=n.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(v,v,v,1);o=n.nodes.new('ShaderNodeOutputMaterial');n.links.new(e.outputs[0],o.inputs[0]);return k
    B,Wh=em(0),em(1)
    for o in list(bpy.data.objects):
        if o.type=='LIGHT': bpy.data.objects.remove(o)
        elif o.type=='MESH':
            o.data.materials.clear();o.data.materials.append(Wh if o==SCR else B)
    w.node_tree.nodes['Background'].inputs[1].default_value=0
r=sc.render;r.resolution_x,r.resolution_y=W,H;bpy.context.view_layer.update()
from bpy_extras.object_utils import world_to_camera_view as wv
for n,a,b in PT:
    p,q=wv(sc,co,Vector(a)),wv(sc,co,Vector(b));print('RECT','left:%.3f%%;top:%.3f%%;width:%.3f%%;height:%.3f%%'%(p[0]*100,(1-q[1])*100,(q[0]-p[0])*100,(q[1]-p[1])*100))
r.engine='CYCLES';sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.max_bounces=7;sc.cycles.sample_clamp_indirect=4;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.5
if os.environ.get('MASK')=='1': sc.view_settings.view_transform='Standard';sc.view_settings.look='None';sc.view_settings.exposure=0;sc.cycles.use_denoising=False
r.filepath=out;bpy.ops.render.render(write_still=True)
