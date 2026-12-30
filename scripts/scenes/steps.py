exec(open('./v9r/prim.py').read())
import os
ST=int(os.environ.get('ST','0'));Q='./v15r/';PH=os.environ.get('PHONE')=='1' # PHONE=1: portrait shot, board nearly square, faces from steps-phone-art.cjs
oak=M('8f5b34',.38,wood=True);wal=M('f1dbb4',.95);teal=M('0c3a42',.6);cream=M('fffaf0',.8);am=M('ffb020',.22);cl=M('c9502a',.5)
pic(-2.2,9,1.75,15.5,8.72,tex(D+'cairo/morning-f.png',1.12))
WX=.02
box(WX+2.5,2.7,-1,5,.14,5,wal,0);box(-3,2.7,-1,6.05,.14,1.55,teal,0);box(-3,2.62,.52,6.1,.3,.05,oak,.01)
for x in(-3.2,-2.2,-1.2,-.2): box(x,2.7,.5,.045,.08,3,blk,.006)
box(-3,2.7,1.95,6.05,.05,.04,blk,.006)
T=.62
box(0,.55,T-.07,6,1.5,.07,oak,.02);box(0,-.17,T-.4,6,.02,.4,teal,0);box(0,-.205,T-.045,6,.012,.02,brass,.004)

bx,by,bw,bh=-.40,.42,1.0 if PH else 1.05,1.08 if PH else .5906;z0=T+.12
U=lambda x,y:(bx-bw/2+x/1600*bw,z0+bh-y/900*bh)
fr=blk if ST==3 else M('6d4226',.4,wood=True)
box(bx,by+.03,z0-.022,bw+.044,.03,bh+.044,fr,.01)
if ST<2: pic(bx,by+.012,z0+bh/2,bw,bh,(lambda m:m)(tex(Q+('p%d.png'%ST if PH else 'ab'[ST]+'.png'),1.5 if ST==0 else 1.25)))
if ST==3: pic(bx,by+.012,z0+bh/2,bw,bh,tex(Q+('p2.png' if PH else 'live2.png'),1.35))
if ST==2:
    box(bx,by+.012,z0,bw,.006,bh,M('dfeae7',.6),0)
    def bl(x,y,w,h,c,d,m=.004):
        x0,z1=U(x,y);x1,zz=U(x+w,y+h);box((x0+x1)/2,by+.01-d/2,zz+m,x1-x0-2*m,d,z1-zz-2*m,M(c,.4),.01)
    if PH: U=lambda x,y:(bx-bw/2+x/1000*bw,z0+bh-y/1080*bh)
    if PH:
        bl(0,0,1000,130,'0c3a42',.05);bl(515,165,450,190,'ffb020',.06);bl(35,165,450,190,'9fcfc9',.05);bl(35,390,930,370,'fbf5e8',.045);bl(35,795,930,115,'c9502a',.055);bl(35,930,930,115,'1c6a70',.05)
        for i,h in enumerate((290,215,255,170,225,120)): bl(85+i*143,745-h*1.1,112,h*1.1,('0c4048','ffb020','2c7f78','0c4048','2c7f78','c9502a')[i],.08)
    else: bl(1294,0,306,900,'0c3a42',.05);bl(35,133,394,157,'ffb020',.06);bl(450,133,394,157,'9fcfc9',.045);bl(864,133,394,157,'c9502a',.05);bl(590,314,668,558,'fbf5e8',.05);bl(35,22,1223,90,'fbf5e8',.03)
    if not PH: bl(35,314,535,170,'fbf5e8',.05);bl(35,500,535,170,'1c6a70',.055)
    for i,h in enumerate(() if PH else (330,250,290,200,150)): bl(640+i*118,820-h,84,h,('0c4048','0c4048','2c7f78','2c7f78','ffb020')[i],.075)
# stand
for a in(-.3,.3): box(bx+a,by+.06,T,.045,.045,.2,brass if ST==3 else M('6d4226',.4,wood=True),.006)
box(bx,by+.02,T,.86,.2,.022,brass if ST==3 else M('6d4226',.4,wood=True),.006)
def cup(x,y):
    cyl(x,y,T,.075,.008,cream,.08);cyl(x,y,T+.008,.034,.07,cream,.047,.008);cyl(x,y,T+.07,.043,.003,M('3a1c0e',.2),bev=0);bpy.ops.mesh.primitive_torus_add(location=(x+.053,y,T+.044),major_radius=.02,minor_radius=.006,rotation=(math.pi/2,0,0));fin(bpy.context.object,cream)
def rod(x,y,l,r,m,a):
    cyl(0,0,0,r,l,m);o=bpy.context.object;o.location=(x,y,T+r);o.rotation_euler=(0,math.pi/2,a)
if ST==0:
    cup(.02,.1);box(-.42,.08,T,.3,.17,.018,cl,.004,-.1);rod(-.40,.07,.26,.008,am,.25);bpy.context.object.location.z+=.02;rod(-.72,.1,.24,.008,teal,-.3)
if ST==1:
    rod(-.35,.1,.52,.03,cream,.08);rod(-.35,.1,.05,.032,am,.08);box(-.78,.1,T,.28,.05,.006,am,.002,.2)
if ST==2:
    for x,c,h,r in((-.7,am,.09,.3),(-.53,cl,.07,-.2),(-.2,M('9fcfc9',.4),.08,.15),(-.02,teal,.1,.5),(-.38,cream,.06,.1)): box(x,.1,T,h*1.25,h*1.1,h,c,.012,r)
PX,LX=(.155,-1.03) if PH else (.03,-.86)
if ST==3:
    box(PX,.1,T+.012,.13,.012,.25,blk,.012,0,-.14);pic(PX,.1-.0075,T+.137,.118,.232,tex(D+'v8r/ph.png',1.05),0,-.14);box(PX,.14,T,.1,.1,.014,brass,.004)
    cyl(LX,.12,T,.05,.1,M('f3ecdf',.6),.06,.008);g=M('2c7a4c',.6)
    for i in range(16):
        a=i*2.4;l=.1+random.random()*.12;bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=1,location=(LX+math.cos(a)*l*.45,.12+math.sin(a)*l*.35,T+.1+l*.6));o=bpy.context.object;o.scale=(.02,.006,l*.62);o.rotation_euler=(0,.55*math.cos(a),a);fin(o,g)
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
r=sc.render;r.resolution_x,r.resolution_y=W,H;bpy.context.view_layer.update()
from bpy_extras.object_utils import world_to_camera_view as wv
for n,a,b in PT:
    p,q=wv(sc,co,Vector(a)),wv(sc,co,Vector(b));print('RECT','left:%.3f%%;top:%.3f%%;width:%.3f%%;height:%.3f%%'%(p[0]*100,(1-q[1])*100,(q[0]-p[0])*100,(q[1]-p[1])*100))
r.engine='CYCLES';sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.max_bounces=7;sc.cycles.sample_clamp_indirect=4;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.5;r.filepath=out;bpy.ops.render.render(write_still=True)
