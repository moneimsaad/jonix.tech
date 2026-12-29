"""Renders the Jonix scene: glass screens that take turns on stage as the page scrolls, then join up as one system.
Usage: python screens.py <outdir> <width> <samples> <frame,frame|start:end[:step]>   (needs: pip install bpy)"""
import bpy, math, sys, os
from mathutils import Vector
OUT, W, SPP, SEL = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
H = round(W * 1.15)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene

def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1,)
def mat(name, color, metal=0, rough=.4, coat=0, trans=0, emit=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF'].inputs
    b['Base Color'].default_value = lin(color); b['Metallic'].default_value = metal; b['Roughness'].default_value = rough
    b['Coat Weight'].default_value = coat; b['Coat Roughness'].default_value = .06; b['Transmission Weight'].default_value = trans; b['IOR'].default_value = 1.46
    if emit: b['Emission Color'].default_value = lin(color); b['Emission Strength'].default_value = emit
    return m
CERAMIC = mat('ceramic', '#e4e8f0', rough=.3, coat=.5)
ALU = mat('alu', '#d5dae3', 1, .24)
BLUE = mat('blue', '#2a53ea', .55, .3, .4)
NAVY = mat('navy', '#16233f', .6, .34, .25)
GLASS = mat('glass', '#eef4ff', rough=.03, trans=1)
SCREEN = mat('screen', '#0f1a33', rough=.12, coat=1)
CORE = mat('core', '#ff6a45', rough=.3, emit=.9)
OPAL = mat('opal', '#d3deff', .1, .22, 1)
DEEP = mat('deep', '#1c3fd0', .35, .2, 1)
SKY = mat('sky', '#a9c0ff', .1, .35, .4)

def outline(pts, h, z, m, parent, bevel=.018, closed=True, thick=0):
    """Extruded 2D outline standing on z, or a stroked line when thick is set"""
    c = bpy.data.curves.new('c', 'CURVE')
    if thick:
        c.dimensions = '3D'; c.bevel_mode = 'ROUND'; c.bevel_depth = thick; c.bevel_resolution = 4; c.use_fill_caps = True
    else:
        c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.bevel_depth = bevel; c.bevel_resolution = 4; c.extrude = h / 2 - bevel; c.offset = -bevel
    s = c.splines.new('POLY'); s.points.add(len(pts) - 1)
    for p, (x, y) in zip(s.points, pts): p.co = (x, y, 0, 1)
    s.use_cyclic_u = closed
    o = bpy.data.objects.new('o', c); S.collection.objects.link(o); c.materials.append(m)
    o.location = (0, 0, z + (0 if thick else h / 2)); o.parent = parent
    return o
def rr(w, d, r, x=0, y=0, n=14):
    r = min(r, w / 2 - 1e-4, d / 2 - 1e-4); P = []
    for cx, cy, a in ((w/2-r, d/2-r, 0), (-w/2+r, d/2-r, 90), (-w/2+r, -d/2+r, 180), (w/2-r, -d/2+r, 270)):
        P += [(x + cx + r * math.cos(math.radians(a + 90 * i / n)), y + cy + r * math.sin(math.radians(a + 90 * i / n))) for i in range(n + 1)]
    return P
def ring(r, x=0, y=0, n=72): return [(x + r * math.cos(2 * math.pi * i / n), y + r * math.sin(2 * math.pi * i / n)) for i in range(n)]

def group(parent=None):
    e = bpy.data.objects.new('g', None); S.collection.objects.link(e); e.parent = parent; return e
POP = []  # (object, resting height, lift): interface pieces that float off their screen
def ui(pts, h, z, m, g, lift=0, bevel=.008):
    o = outline(pts, h, z, m, g, bevel); POP.append((o, o.location.z, lift)); return o
def slab(w, h, r, back, g, t=.17):
    """A thick polished glass plate with a coloured plate set behind it"""
    outline(rr(w, h, r), t, -t, GLASS, g, .035).visible_shadow = False
    outline(rr(w - .1, h - .1, r - .03), .05, -t - .055, back, g, .014)
bar = lambda w, h, x, y: rr(w, h, min(w, h) / 2.01, x, y, 6)
def jay(r, off):
    c = (-.02, .02); P = [(-.62, c[1] - r)] + [(c[0] + r * math.sin(math.radians(a)), c[1] - r * math.cos(math.radians(a))) for a in range(0, 91, 5)] + [(c[0] + r, .62)]
    return P
def stroke(pts, w):
    A, B = [], []
    for i, p in enumerate(pts):
        q0, q1 = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]; t = Vector((q1[0] - q0[0], q1[1] - q0[1])).normalized()
        A.append((p[0] - t.y * w / 2, p[1] + t.x * w / 2)); B.append((p[0] + t.y * w / 2, p[1] - t.x * w / 2))
    return A + B[::-1]

# Every flat piece is drawn in the plane of its screen: x right, y up, z towards the viewer
# Laptop: keyboard deck, hinged lid, and a website on the screen
laptop = group()
outline(rr(2.9, 1.9, .16), .11, -.11, ALU, laptop, .03)
outline(rr(2.56, .86, .06, 0, .36), .012, -.004, NAVY, laptop, .003)
for j in range(4):
    for i in range(12): outline(rr(.17, .16, .035, (i - 5.5) * .209, .68 - j * .208), .03, .006, CERAMIC if (i, j) != (11, 1) else BLUE, laptop, .008)
outline(rr(.95, .56, .06, 0, -.5), .012, -.004, CERAMIC, laptop, .004)
lid = group(laptop); lid.location = (0, .93, .02); lid.rotation_euler = (math.radians(78), 0, 0)
outline(rr(2.9, 1.92, .16, 0, .96), .07, -.07, ALU, lid, .02)
outline(rr(2.78, 1.8, .11, 0, .96), .02, -.004, SCREEN, lid, .006)
ui(rr(2.56, .16, .05, 0, 1.68), .02, .02, NAVY, lid, .05)
for i, m in enumerate((CORE, SKY, CERAMIC)): ui(ring(.028, -1.18 + i * .09, 1.68, 24), .02, .04, m, lid, .07, .004)
ui(bar(.9, .06, .1, 1.68), .015, .04, SKY, lid, .07, .004)
ui(rr(1.32, .84, .07, -.6, 1.1), .03, .02, BLUE, lid, .22)
for i, (w, m) in enumerate(((.86, CERAMIC), (.62, CERAMIC), (.4, SKY))): ui(bar(w, .085 if i < 2 else .05, -1.12 + w / 2, 1.34 - i * .15), .025, .05, m, lid, .32)
ui(bar(.34, .13, -.95, .86), .035, .05, CORE, lid, .4, .012)
for i in range(2): ui(rr(1.12, .38, .06, .7, 1.33 - i * .46), .03, .02, CERAMIC, lid, .16 + i * .12); ui(rr(.24, .24, .05, .3, 1.33 - i * .46), .03, .05, (SKY, BLUE)[i], lid, .22 + i * .12); [ui(bar(w, .045, .5 + w / 2, 1.39 - i * .46 - k * .11), .015, .05, NAVY if k == 0 else SKY, lid, .22 + i * .12, .004) for k, w in enumerate((.6, .42))]
for i in range(3): ui(rr(.8, .36, .06, -.86 + i * .86, .36), .03, .02, (CERAMIC, SKY, CERAMIC)[i], lid, .1 + i * .06)
# Code tile: the sign that this is software
code = group(lid); ui(rr(1.0, .62, .09, -.95, .2), .06, .16, GLASS, code, .55, .02).visible_shadow = False; ui(rr(.92, .54, .07, -.95, .2), .015, .14, OPAL, code, .55, .004)
for p in ([(-1.2, .32), (-1.32, .2), (-1.2, .08)], [(-1.02, .34), (-1.1, .06)], [(-.92, .32), (-.8, .2), (-.92, .08)]):
    o = outline(p, 0, .25, BLUE, code, closed=False, thick=.024); POP.append((o, .25, .55))
for i, (w, m) in enumerate(((.16, CORE), (.1, NAVY))): ui(bar(w, .045, -.72 + w / 2, .27 - i * .13), .02, .22, m, code, .55, .004)

# Phone
phone = group()
outline(rr(.86, 1.74, .17), .1, -.1, ALU, phone, .03)
outline(rr(.79, 1.67, .14), .015, -.003, SCREEN, phone, .005)
ui(bar(.2, .05, 0, .74), .01, .012, NAVY, phone, 0, .003)
ui(rr(.68, .52, .08, 0, .37), .03, .015, BLUE, phone, .16)
outline_ring = outline(ring(.13, 0, .4), 0, .06, CERAMIC, phone, thick=.018); POP.append((outline_ring, .06, .22))
for i in range(3): ui(rr(.68, .2, .05, 0, -.03 - i * .25), .025, .015, CERAMIC, phone, .08 + .05 * i); ui(ring(.055, -.24, -.03 - i * .25, 28), .025, .04, (CORE, SKY, BLUE)[i], phone, .1 + .05 * i, .006); ui(bar(.32, .045, .05, -.03 - i * .25), .015, .04, NAVY if i == 0 else SKY, phone, .1 + .05 * i, .004)
ui(bar(.3, .035, 0, -.77), .01, .012, CERAMIC, phone, 0, .003)

# Operations: a board where one task is on its way to the next column
board = group()
slab(2.32, 1.86, .2, OPAL, board)
for c, x in enumerate((-.7, 0, .7)):
    ui(bar(.36, .07, x - .1, .7), .025, 0, (SKY, BLUE, NAVY)[c], board, .02); ui(rr(.62, 1.36, .08, x, -.1), .02, 0, NAVY if c == 1 else CERAMIC, board, .04)
def card(x, y, m, dot, lift):
    ui(rr(.52, .34, .06, x, y), .04, .02, m, board, lift, .012); ui(ring(.05, x - .16, y + .06, 28), .02, .06, dot, board, lift, .005)
    for k, w in enumerate((.24, .34)): ui(bar(w, .035, (x - .06 + w / 2) if k == 0 else x, y + .06 - k * .13), .012, .06, SKY if m is not SKY else CERAMIC, board, lift, .003)
card(-.7, .37, BLUE, CERAMIC, .14); card(-.7, -.05, SKY, NAVY, .2); card(-.7, -.47, BLUE, CERAMIC, .2)
card(0, .37, CERAMIC, BLUE, .16); card(0, -.47, CERAMIC, CORE, .12)
card(.7, .37, SKY, BLUE, .16); card(.7, -.05, BLUE, CERAMIC, .2)
card(.34, -.12, CERAMIC, CORE, .62)
ui(ring(.13, .7, -.5, 40), .04, .02, BLUE, board, .12, .01); o = outline([(.64, -.5), (.685, -.55), (.765, -.455)], 0, .075, CERAMIC, board, closed=False, thick=.015); POP.append((o, .075, .12))

# Data: a dashboard whose values stand up from the glass
dash = group()
slab(2.4, 1.8, .2, DEEP, dash)
for i, v in enumerate((.3, .46, .4, .66, .58, .86)):
    ui(rr(.13, v, .04, -.92 + i * .2, -.66 + v / 2), .1, 0, CORE if i == 5 else CERAMIC if i % 2 else SKY, dash, .12 + i * .08, .014)
def arc(r, a, b, x, y, w): return stroke([(x + r * math.sin(t), y + r * math.cos(t)) for t in [math.radians(a + (b - a) * k / 40) for k in range(41)]], w)
for a, b, m, l in ((0, 215, CERAMIC, .26), (222, 300, SKY, .14), (307, 353, CORE, .42)): ui(arc(.3, a, b, .72, .36, .14), .08, 0, m, dash, l, .014)
o = outline([(-.95, .3), (-.72, .46), (-.5, .38), (-.26, .6), (-.05, .52), (.16, .72)], 0, .05, CERAMIC, dash, closed=False, thick=.022); POP.append((o, .05, .2))
o = outline(ring(.05, .16, .72, 32), .06, .03, CORE, dash, .012); POP.append((o, o.location.z, .2))
for i in range(3): ui(rr(.66, .17, .05, .72, -.2 - i * .23), .03, 0, CERAMIC, dash, .08); ui(bar((.5, .34, .42)[i], .05, .45 + (.5, .34, .42)[i] / 2, -.2 - i * .23), .015, .03, (BLUE, SKY, BLUE)[i], dash, .08, .004)

# Integration: the mark, wired to what it connects
hub = group()
tile = group(hub)
slab(1.42, 1.42, .4, NAVY, tile, .24)
mark = group(tile); mark.scale = (.62, .62, 1); mark.location = (.03, -.02, .0)
outline(stroke(jay(.6, 0), .19), .07, 0, BLUE, mark, .012); outline(stroke(jay(.33, 0), .19), .07, 0, ALU, mark, .012)
d = .17; outline([(-.36, .36 + d), (-.36 - d, .36), (-.36, .36 - d), (-.36 + d, .36)], .09, 0, CORE, mark, .012)
sats = []
for x, y, m in ((-1.15, 1.1, BLUE), (1.15, 1.2, CERAMIC), (-1.2, -1.1, CERAMIC), (1.15, -1.15, SKY)):
    g = group(hub); outline(rr(.6, .6, .17), .14, -.1, m, g, .03); sats.append((g, x, y))
g = sats[0][0]; [outline(rr(.08, v, .02, -.13 + i * .13, -.15 + v / 2), .05, .04, CERAMIC, g, .008) for i, v in enumerate((.14, .22, .32))]
g = sats[1][0]; outline(rr(.38, .27, .05), .04, .04, BLUE, g, .008); outline([(-.15, .09), (0, -.03), (.15, .09)], 0, .085, CERAMIC, g, closed=False, thick=.014)
g = sats[2][0]; outline(rr(.38, .26, .05), .04, .04, CORE, g, .008); outline(rr(.38, .05, .004), .012, .08, NAVY, g, .001); outline(bar(.14, .035, -.08, -.07), .012, .08, CERAMIC, g, .003)
g = sats[3][0]; [outline(p, 0, .06, NAVY, g, closed=False, thick=.02) for p in ([(-.09, .12), (-.19, 0), (-.09, -.12)], [(.09, .12), (.19, 0), (.09, -.12)])]
def wire(m, thick):
    c = bpy.data.curves.new('w', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = thick; c.bevel_resolution = 5; s = c.splines.new('POLY'); s.points.add(40)
    o = bpy.data.objects.new('w', c); S.collection.objects.link(o); c.materials.append(m); return o
def lay(o, a, b, na, nb):
    """Cable from a to b that leaves along na and arrives against nb"""
    for i, p in enumerate(o.data.splines[0].points):
        t = i / 40; q = (1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * (a + na) + 3 * (1 - t) * t * t * (b + nb) + t ** 3 * b; p.co = (*q, 1)
short = [wire(ALU, .03) for _ in sats]
for o in short: o.parent = hub
long = [wire(m, .03) for m in (ALU, BLUE, ALU, BLUE)]

# Light: a studio of large soft boxes
def area(loc, size, power, color=(1, 1, 1), target=(0, 0, .8)):
    d = bpy.data.lights.new('a', 'AREA'); d.shape = 'RECTANGLE'; d.size, d.size_y = size; d.energy = power; d.color = color
    o = bpy.data.objects.new('a', d); o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(o); return o
area((-4.5, -2.5, 6), (4, 4), 400); area((5, -3.5, 3.2), (1.4, 5), 190, (.86, .92, 1)); area((1.5, 5.5, 4.5), (6, 2), 260); area((-5, 3, 1.5), (1, 4), 150, (.8, .88, 1))
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.86, .9, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .42
bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, -.42)); fl = bpy.context.object; fl.visible_camera = fl.visible_transmission = fl.visible_shadow = False; fl.data.materials.append(mat('floor', '#ffffff', rough=.9))  # bounce light only; the page draws the shadow

cam = bpy.data.cameras.new('cam'); cam.lens = 85; cam.sensor_width = 36; cam.sensor_fit = 'HORIZONTAL'; co = bpy.data.objects.new('cam', cam); S.collection.objects.link(co); S.camera = co
S.render.engine = 'CYCLES'; C = S.cycles; C.samples = SPP; C.use_denoising = True; C.denoiser = 'OPENIMAGEDENOISE'; C.max_bounces = 14; C.transmission_bounces = 14; C.caustics_reflective = C.caustics_refractive = False; C.use_adaptive_sampling = True; C.adaptive_threshold = .05
C.sample_clamp_indirect = 4; S.render.use_persistent_data = True
S.render.film_transparent = True; C.film_transparent_glass = False
S.render.resolution_x, S.render.resolution_y = W, H; S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'
S.view_settings.view_transform = 'Khronos PBR Neutral'; S.view_settings.exposure = .1

ease = lambda x: (lambda k: k * k * k * (k * (k * 6 - 15) + 10))(max(0, min(1, x)))
mix = lambda a, b, k: a + (b - a) * k
def key(ks, f):
    """Smooth interpolation through (frame, value...) keys"""
    if f <= ks[0][0]: return ks[0][1:]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: k = ease((f - a[0]) / (b[0] - a[0])); return [mix(p, q, k) for p, q in zip(a[1:], b[1:])]
    return ks[-1][1:]
# The page holds on frames 0, 32, 42, 52, 62 and 76 and scrubs between them.
# Pieces leave upwards, as the page does; a one-frame jump happens only out of sight.
#        frame  x  y  z  yaw  tilt back  scale
POSE = {
    laptop: [(0, .05, 0, 0, 0, 0, 1), (32, -.32, 0, .05, 14, 0, 1), (43, -.3, 0, 5.2, 26, 0, 1), (44, 0, 0, -4.5, -24, 0, 1), (62, 0, 0, -4.5, -24, 0, 1), (76, 0, 0, 0, 0, 0, 1)],
    phone: [(0, 1.5, -1.0, .66, 14, 6, 1), (32, 1.3, -1.05, .8, 24, 4, 1), (43, 1.3, -1, 6.2, 40, 4, 1), (44, 1.5, -1, -3.9, -10, 4, 1), (62, 1.5, -1, -3.9, -10, 4, 1), (76, 1.66, -.95, .5, 10, 6, 1)],
    board: [(0, 1.02, .7, 2.6, 6, 0, .8), (24, 1.4, .7, 6.2, 30, 0, .8), (26, 0, 0, -4.4, -34, 0, 1.3), (32, 0, 0, -4.4, -34, 0, 1.3), (42, 0, 0, 1.05, -4, 16, 1.3), (53, 0, 0, 5.2, 30, 0, 1.3), (62, 1.6, .9, 6, 10, 0, .8), (76, 1.46, .95, 2.74, 0, 0, .78)],
    dash: [(0, -1.04, .75, 2.52, -4, 0, .8), (24, -1.3, .75, 6, -26, 0, .8), (26, 0, 0, -4.4, 66, 0, 1.3), (42, 0, 0, -4.4, 66, 0, 1.3), (52, 0, 0, 1.05, 46, 14, 1.25), (63, 0, 0, 5.2, 10, 0, 1.25), (64, -1.6, .9, 6, -10, 0, .8), (76, -1.46, .95, 2.74, 0, 0, .78)],
    hub: [(0, -1.3, -1.2, .42, 0, 8, .56), (18, -1.6, -1.1, -2.6, -30, 0, .56), (26, 0, 0, -4.6, -30, 0, 1.05), (52, 0, 0, -4.6, -30, 0, 1.05), (62, 0, 0, 1.05, 2, 10, 1.05), (70, 0, .9, 3.1, 0, 0, .56), (76, 0, .9, 2.74, 0, 0, .5)],
}
#      frame azimuth elevation distance look-at-height
CAM = [(0, 22, 16, 11.5, 1.42), (32, 28, 22, 9.4, 1.0), (42, 26, 14, 9.4, 1.05), (52, 16, 14, 9.4, 1.05), (62, 26, 14, 9.4, 1.05), (76, 10, 13, 12.7, 1.5)]
LIFT = [(0, .35), (32, 1), (62, 1), (76, .25)]
SPREAD = [(54, 0), (62, 1), (71, 0)]
a, *b = SEL.split(':')
frames = [int(x) for x in SEL.split(',')] if not b else range(int(a), int(b[0]), int(b[1]) if len(b) > 1 else 1)
os.makedirs(OUT, exist_ok=True)
for f in frames:
    path = f'{OUT}/{f:03d}.png'
    if os.path.exists(path): continue
    for g, ks in POSE.items():
        x, y, z, yaw, tilt, sc = key(ks, f)
        g.location = (x, y, z); g.scale = (sc,) * 3
        g.rotation_euler = (0 if g is laptop else math.radians(90 - tilt), 0, math.radians(yaw))
    k = key(LIFT, f)[0]
    for o, z, l in POP: o.location.z = z + l * k
    k = key(SPREAD, f)[0]
    for (g, x, y), w in zip(sats, short):
        g.location = (x * k, y * k, -.12); g.scale = (max(k, .01),) * 3; w.hide_render = k < .05
        lay(w, Vector((0, 0, -.34)), Vector((x * k, y * k, -.12)), Vector((x * k * .9, 0, 0)), Vector((0, -y * k * .5, 0)))
    bpy.context.view_layer.update()
    k = ease((f - 70) / 6); at = lambda g, *v: g.matrix_world @ Vector(v)
    h = at(hub, 0, 0, -.34); far = [(at(dash, 1.1, 0, -.05), (-.2, 0, 0), (.2, 0, 0)), (at(board, -1.05, 0, -.05), (.2, 0, 0), (-.2, 0, 0)), (at(lid, 0, 1.9, -.04), (0, 0, -.3), (0, 0, .3)), (at(phone, .1, .86, -.05), (.4, 0, 0), (0, 0, .3))]
    for o, (p, na, nb) in zip(long, far): o.hide_render = k < .02; o_h = at(lid, 1.42, 1.62, -.04) if o is long[3] else h; lay(o, o_h, o_h.lerp(p, k), Vector(na), Vector(nb) * k)
    az, el, dist, look = key(CAM, f)
    az, el = math.radians(az - 90), math.radians(el)
    t = Vector((0, 0, look)); p = t + dist * Vector((math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el)))
    co.location = p; co.rotation_euler = (t - p).to_track_quat('-Z', 'Y').to_euler()
    S.render.filepath = path; bpy.ops.render.render(write_still=True)
