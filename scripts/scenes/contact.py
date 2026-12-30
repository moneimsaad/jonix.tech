exec(open('./v9r/prim.py').read())
import os
LIT=os.environ.get('LIT')=='1';EM=float(os.environ.get('EM','.6'));PH=os.environ.get('PHONE')=='1' # PHONE=1: portrait shot, the lamp in front of the night window
oak=M('8f5b34',.38,wood=True);wal=M('155058',.95);teal=M('0c3a42',.6);cream=M('fffaf0',.8);am=M('ffb020',.22);cl=M('c9502a',.5)
pic(-2.2,9,1.75,15.5,8.72,tex(D+'cairo/night.png',1.5))
WX=.02
box(WX+2.5,2.7,-1,5,.14,5,wal,0);box(-3,2.7,-1,6.05,.14,1.55,teal,0);box(-3,2.62,.52,6.1,.3,.05,oak,.01)
for x in(-3.2,-2.2,-1.2,-.2): box(x,2.7,.5,.045,.08,3,blk,.006)
box(-3,2.7,1.95,6.05,.05,.04,blk,.006)
T=.62
box(0,.55,T-.07,6,1.5,.07,oak,.02);box(0,-.17,T-.4,6,.02,.4,teal,0);box(0,-.205,T-.045,6,.012,.02,brass,.004)
S=.2;gx,gy=-.7 if PH else .56,.42;d=S*math.sqrt(2)/2*1.06;zc=T+.05+S*math.sqrt(2)/2
PT=[]
for k,(x,z) in enumerate(((d,d),(-d,d),(0,0))):
    m=M('ff9a0a',.6,em=EM) if LIT else M('1c6a70',.16)
    o=box(gx+x,gy,zc+z-S/2,S,.12,S,m,.018);o.rotation_euler=(0,math.pi/4,0)
    PT.append(('G%d'%k,(gx+x-d,gy-.06,zc+z-d),(gx+x+d,gy-.06,zc+z+d)))
    if LIT and k==2: light(gx+x,gy-.1,zc+z-d*1.05,2.2,.3,(1,.58,.18),(gx+x,gy-.3,T));bpy.context.object.data.specular_factor=.12
box(gx,gy,T,.4,.2,.035,brass,.008);cyl(gx,gy,T+.03,.016,.04,brass)
# cup, pen, notebooks
CX=gx-.33 if PH else .12
cyl(CX,.2,T,.075,.008,cream,.08);cyl(CX,.2,T+.008,.034,.07,cream,.047,.008);cyl(CX,.2,T+.07,.043,.003,M('3a1c0e',.2),bev=0)
bpy.ops.mesh.primitive_torus_add(location=(CX+.053,.2,T+.044),major_radius=.02,minor_radius=.006,rotation=(math.pi/2,0,0));fin(bpy.context.object,cream)
if not PH:
  for k,(c,r) in enumerate((('c9502a',.12),('9fcfc9',-.06))): box(-.42,.42,T+k*.032,.34,.24,.03,M(c,.6),.005,r)
  cyl(0,0,0,.007,.2,am);o=bpy.context.object;o.location=(-.4,.40,T+.072);o.rotation_euler=(0,math.pi/2,.4)
  cyl(-.95,.75,T,.085,.17,M('f3ecdf',.6),.1,.01);g=M('2c7a4c',.6)
  for i in range(18):
    a=i*2.4;l=.16+random.random()*.2;bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=1,location=(-.95+math.cos(a)*l*.45,.75+math.sin(a)*l*.35,T+.17+l*.6));o=bpy.context.object;o.scale=(.035,.01,l*.62);o.rotation_euler=(0,.55*math.cos(a),a);fin(o,g)
bpy.ops.object.light_add(type='SUN');s=bpy.context.object;s.data.energy=.5;s.data.angle=.016;s.data.color=(1,.7,.45);s.rotation_euler=(math.radians(54),0,math.radians(-42))
e=bpy.data.objects.new('g',None);sc.collection.objects.link(e);e.rotation_euler=s.rotation_euler;e.location=Vector((1.2,2.6,1.8))+s.rotation_euler.to_matrix()@Vector((0,0,6));n0=set(o.name for o in bpy.data.objects)
for i in range(-5,6): box(i*.9,0,0,.17 if i%2 else .05,8,.03,blk,0)
for j in range(-4,5): box(0,j*.8,0,14,.06,.03,blk,0)
for o in list(bpy.data.objects):
    if o.name not in n0: o.parent=e;o.visible_camera=False
light(.3,-2.6,2.4,17,2.6,(.8,.92,1),(.2,.4,.8));light(1.6,.6,2.3,16,.7,(1,.72,.42),(.5,.5,.6));light(-1.2,1.2,2.2,9,1,(1,.74,.46),(-.5,.5,.6))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.05,.1,.13,1);w.node_tree.nodes['Background'].inputs[1].default_value=.55
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;co.rotation_euler=(math.pi/2,0,0);cam.sensor_fit='HORIZONTAL';cam.lens=36;co.location=(0,-1.9,1.10)

if PH: cam.lens=74;co.location.x=gx;cam.shift_y=.02
cam.dof.use_dof=True;cam.dof.focus_distance=2.25;cam.dof.aperture_fstop=2.8
r=sc.render;r.resolution_x,r.resolution_y=W,H;bpy.context.view_layer.update()
from bpy_extras.object_utils import world_to_camera_view as wv
for n,a,b in PT:
    p,q=wv(sc,co,Vector(a)),wv(sc,co,Vector(b));print('RECT','left:%.3f%%;top:%.3f%%;width:%.3f%%;height:%.3f%%'%(p[0]*100,(1-q[1])*100,(q[0]-p[0])*100,(q[1]-p[1])*100))
r.engine='CYCLES';sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.max_bounces=7;sc.cycles.sample_clamp_indirect=4;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.35;r.filepath=out;bpy.ops.render.render(write_still=True)
