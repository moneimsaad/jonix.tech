exec(open('./v9r/prim.py').read())
# kinds: night, dawn (wide), nightsq, dawnsq (short phones held sideways), nighttall, dawntall (phones: the clock alone)
tall=kind.endswith('tall');sq=kind.endswith('sq') or tall;dawn=kind.startswith('dawn')
wall=M('0c3a42',.85);oak=M('8f5b34',.4,wood=True);lin=M('e9dfcd',.9);ter=M('b8492a',.9);teal=M('0f4d57',.6);cream=M('f3ecdf',.6)
# window wall
pic(-.57 if tall else -.4,7.5,2.0,15,8.44,tex(D+('cairo/morning-f.png' if dawn else 'cairo/night.png'),1.5 if dawn else 1.35))
box(0,3.4,-1,9,.12,1.45,wall,0);box(0,3.4,2.75,9,.12,1,wall,0)
for x in(-3.1,-1.55,0,1.55,3.1): box(x+(.61 if tall else 0),3.4,.4,.05,.1,2.4,blk,.006)
# curtains
cu=M('d8b98a' ,.95)
for s0,s1 in((-3.4,-2.35),(1.75,3.4)):
    n=int((s1-s0)/.085)
    for i in range(n): cyl(s0+i*.085,3.1+(i%2)*.05,-.6,.055,3.7,cu,bev=0)
# bed
box(-1.75,2.0,.1,2.0,2.3,.42,lin,.14);box(-1.75,1.9,.42,2.06,1.7,.2,ter,.1)
for i in range(7): box(-1.75+random.uniform(-.03,.03),1.15+i*.24,.585,2.0,.2,.07,ter,.035,random.uniform(-.03,.03))
box(-1.3,2.85,.55,.85,.45,.28,lin,.13,.1);box(-2.2,2.85,.55,.85,.45,.28,M('ffb020',.9),.13,-.12)
# night table: wide top across the front
box(.2,.42,.60,3.4,.78,.06,oak,.025);box(.2,.5,.1,3.2,.6,.48,M('0c3036',.5),.02)
T=.66;ys=.25;PT=[]
em=M('12343a',em=.35)
# phone
PW,PH=(.215,.435);px=.30 if not sq else .285;pz=T+.035+PH/2
if not tall:
  box(px,ys+.012,pz-PH/2-.011,PW+.022,.02,PH+.022,blk,.026);box(px,ys+.0005,pz-PH/2,PW,.002,PH,em,0);box(px,ys+.03,T,.17,.17,.03,brass,.012);box(px,ys+.045,T+.02,.1,.02,.2,brass,.008)
if not tall: PT.append(('PHONE',(px-PW/2,ys-.0006,pz-PH/2),(px+PW/2,ys-.0006,pz+PH/2)))
# clock
CW,CH=.40,.165;cx=-.25 if not sq else -.17;cz=T+.055+CH/2
box(cx,ys+.09,cz-CH/2-.035,CW+.07,.16,CH+.07,M('ffb020',.35),.05);box(cx,ys+.0115,cz-CH/2,CW,.004,CH,em,0)
for a in(-.15,.15): cyl(cx+a,ys+.09,T,.022,.025,brass)
PT.append(('CLOCK',(cx-CW/2,ys+.009,cz-CH/2),(cx+CW/2,ys+.009,cz+CH/2)))
# lamp, glass, books
lx=-.36 if tall else -.62 if not sq else -.44;ly=.62
cyl(lx,ly,T,.085,.02,brass);cyl(lx,ly,T+.02,.008,.30,brass);sh=M('f6dcae' if not dawn else 'efe3cc',.8,em=1.5 if not dawn else 0);cyl(lx,ly,T+.27,.15,.2,sh,.105,.004)
if not dawn: bpy.ops.object.light_add(type='POINT',location=(lx,ly-.1,T+.24));l=bpy.context.object.data;l.energy=5;l.color=(1,.66,.34);l.shadow_soft_size=.08
gl=bpy.data.materials.new('g');gl.use_nodes=True;b=gl.node_tree.nodes['Principled BSDF'];b.inputs['Transmission Weight'].default_value=1;b.inputs['Roughness'].default_value=.02;b.inputs['Base Color'].default_value=(.85,.95,.95,1)
if not sq:
    cyl(.60,.30,T,.038,.13,gl,.043)
    for k,c in enumerate(('0c4048','c9502a','f3ecdf')): box(.86+random.uniform(-.01,.01),.42,T+k*.036,.30,.21,.034,M(c,.6),.005,random.uniform(-.15,.15))
    box(.86,.40,T+.108,.15,.012,.012,blk,.004)
light(px-.05,ys-.25,T+.42,.7,.3,(.7,.95,1),(cx+.2,.3,T))
if dawn:
    bpy.ops.object.light_add(type='SUN');s=bpy.context.object;s.data.energy=3.6;s.data.angle=.03;s.data.color=(1,.72,.42);s.rotation_euler=(math.radians(66),0,math.radians(205))
    light(0,-2.4,2.6,34,3,(1,.9,.78),(0,.6,.7));light(-1.5,2.8,2.6,60,2,(1,.8,.6),(-1.5,1.6,.5))
else:
    light(-.5,-1.3,1.7,5,.8,(1,.74,.5),(-.1,.25,.75));light(.4,-2.2,2.6,8,2.4,(.62,.75,1),(0,.6,.7));light(-1.6,2.9,2.6,16,1.8,(.5,.68,1),(-1.6,1.6,.5))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.45,.4,1) if dawn else (.02,.04,.07,1);w.node_tree.nodes['Background'].inputs[1].default_value=.7 if dawn else 1
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;co.rotation_euler=(math.pi/2,0,0);cam.sensor_fit='HORIZONTAL';cam.lens=36
if sq: co.location=(.06,-.80,1.04);cam.shift_y=-.05
else: co.location=(.02,-1.42,1.06);cam.shift_x=.175;cam.shift_y=-.02
if tall: co.location=(cx,-1.2,1.0);cam.lens=73;cam.shift_y=0
cam.dof.use_dof=True;cam.dof.focus_distance=ys-co.location.y;cam.dof.aperture_fstop=3.2 if not sq else 4
r=sc.render;r.resolution_x,r.resolution_y=W,H;bpy.context.view_layer.update()
from bpy_extras.object_utils import world_to_camera_view as wv
for n,a,b in PT:
    p,q=wv(sc,co,Vector(a)),wv(sc,co,Vector(b));print('RECT',kind,n,'left:%.3f%%;top:%.3f%%;width:%.3f%%;height:%.3f%%'%(p[0]*100,(1-q[1])*100,(q[0]-p[0])*100,(q[1]-p[1])*100))
r.engine='CYCLES';sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.max_bounces=7;sc.cycles.sample_clamp_indirect=4;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.45 if not dawn else .25;r.filepath=out;bpy.ops.render.render(write_still=True)
