exec(open('./v9r/prim.py').read())
import json,os
# argv kind: "<glyph>:<lit 0|1>" or "shelf:0"
g,lit=kind.split(':');lit=lit=='1';S=.62;zc=.10+S*math.sqrt(2)/2
sc.view_settings.view_transform='AgX'
if g=='shelf':
    oak=M('8f5b34',.32,wood=True)
    box(0,.1,-.12,9,1.5,.12,oak,.018);box(0,-.655,-.075,9,.012,.03,brass,.004);box(0,-.6,-.6,9,.05,.48,M('0a333a',.7),0)
else:
    gm=M('ff8a00',.34,em=.75) if lit else M('17626a',.14)
    b=box(0,0,zc-S/2,S,.26,S,gm,.075);b.rotation_euler=(0,math.pi/4,0);b.modifiers['b'].segments=8
    c=bpy.data.curves.new('g','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=.022;c.bevel_depth=.006;c.bevel_resolution=3;k=.40 if g not in('tel',) else .35
    for P in json.load(open('gly.json'))[g]:
        s=c.splines.new('POLY');s.points.add(len(P)-1);s.use_cyclic_u=True
        for i,(x,z) in enumerate(P): s.points[i].co=(x*k,z*k,0,1)
    o=bpy.data.objects.new('g',c);sc.collection.objects.link(o);o.rotation_euler=(math.pi/2,0,0);o.location=(0,-.13-.018,zc);c.materials.append(M('06282d',.3) if lit else M('fff3da',.35,em=.25))
    box(0,0,0,.62,.36,.055,brass,.014);cyl(0,0,.05,.035,.09,brass)
K=.3 if lit else 1
light(-1.6,-2.4,2.6,95*K,1.5,(1,.9,.76),(0,0,.5));light(2,-1.6,1.5,38*K,.9,(.6,.85,1),(0,0,.5));light(0,1.6,2.2,70*(.5 if lit else 1),1.2,(1,.72,.42),(0,0,.5));light(0,-3,.2,9*K,2.4,(1,.8,.6),(0,0,.45))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.06,.12,.15,1);w.node_tree.nodes['Background'].inputs[1].default_value=.7
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.type='ORTHO';e=math.radians(7);dd=6
co.rotation_euler=(math.pi/2-e,0,0)
if g=='shelf': cam.ortho_scale=6;tz=-.13
else: cam.ortho_scale=1.1;tz=.505;cam.sensor_fit='HORIZONTAL'
co.location=(0,-dd*math.cos(e),tz+dd*math.sin(e))
r=sc.render;r.resolution_x,r.resolution_y=W,H;r.film_transparent=True;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA'
r.engine='CYCLES';sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.max_bounces=6;sc.cycles.sample_clamp_indirect=4;sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.35;r.filepath=out
bpy.ops.render.render(write_still=True)
