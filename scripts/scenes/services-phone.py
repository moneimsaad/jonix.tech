# The phone of the services section: front face parallel to the camera (screen stays a true rectangle), lens shift shows its left side
import bpy,sys,math
out,W,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(n,col,rough,metal=0,coat=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Coat Weight'].default_value=coat;return m
def slab(w,h,r,y0,y1,m,bev=.0):
    c=bpy.data.curves.new('s','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=(y1-y0)/2-bev;c.bevel_depth=bev;c.bevel_resolution=6
    w-=2*bev;h-=2*bev;r-=bev;P=[]
    for cx,cz,a in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(17):
            t=math.radians(a+i*90/16);P.append((cx+r*math.cos(t),cz+r*math.sin(t)))
    s=c.splines.new('POLY');s.points.add(len(P)-1);s.use_cyclic_u=True
    for p,(x,z) in zip(s.points,P):p.co=(x,z,0,1)
    o=bpy.data.objects.new('s',c);sc.collection.objects.link(o);o.rotation_euler=(math.pi/2,0,0);o.location=(0,(y0+y1)/2,0);c.materials.append(m);return o
H=2.04
metal=mat('metal',(.20,.33,.34),.24,1);glass=mat('glass',(.002,.004,.005),.08,0,1);btn=mat('btn',(.9,.45,.06),.25,1)
slab(1,H,.155,0,.105,metal,.022);slab(.962,H-.038,.137,-.003,.02,glass)
for z,h in((.55,.09),(.32,.17),(.11,.17)):
    o=slab(.03,h,.012,.035,.07,metal if h<.1 else btn,.004);o.location.x=-.503;o.location.z=z
def area(loc,size,e,col,rx,rz):
    bpy.ops.object.light_add(type='AREA',location=loc,rotation=(math.radians(rx),0,math.radians(rz)));l=bpy.context.object.data;l.shape='RECTANGLE';l.size,l.size_y=size;l.energy=e;l.color=col
area((-2.2,-.8,.4),(.5,3.4),70,(1,.62,.22),90,-70)
area((2.3,-.6,.5),(.4,3.2),46,(.35,.85,.95),90,75)
area((-.3,-.6,2.6),(2.4,.5),34,(1,.85,.7),20,0)
area((-2.0,3.2,.3),(1.6,3.6),60,(1,.70,.36),90,212)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.05,.13,.15,1);w.node_tree.nodes['Background'].inputs[1].default_value=.7
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
vw,vh=1.10,2.10;d=4.0;ox=-1.35;cx=-.025;cam.sensor_fit='HORIZONTAL';cam.sensor_width=36;cam.lens=36*d/vw
co.location=(ox,-d,0);co.rotation_euler=(math.pi/2,0,0);cam.shift_x=(cx-ox)/vw
r=sc.render;r.engine='CYCLES';r.resolution_x=W;r.resolution_y=int(W*vh/vw);r.film_transparent=True;sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
r.image_settings.color_mode='RGBA';r.filepath=out;bpy.ops.render.render(write_still=True)
sw=.915;sh=H-.085
print('SCREEN left%% %.3f width%% %.3f top%% %.3f'%((-sw/2-(cx-vw/2))/vw*100,sw/vw*100,(vh/2-sh/2)/vh*100))
