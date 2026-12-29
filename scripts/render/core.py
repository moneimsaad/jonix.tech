"""Renders the Jonix core: a five-layer device that opens up as the page scrolls.
Usage: python core.py <outdir> <width> <samples> <frame,frame|start:end[:step]>   (needs: pip install bpy)"""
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
def gear(r, t, x, y):
    P = []
    for i in range(t):
        for k, q in ((0, r), (.24, r * 1.17), (.5, r * 1.17), (.74, r)):
            a = 2 * math.pi * (i + k) / t; P.append((x + q * math.cos(a), y + q * math.sin(a)))
    return P
root = bpy.data.objects.new('root', None); S.collection.objects.link(root)
def layer():
    e = bpy.data.objects.new('layer', None); S.collection.objects.link(e); e.parent = root; return e
L = [layer() for _ in range(5)]
R, Q = .46, 2.4

# 0 foundation: integration ports and rings
outline(rr(Q, Q, R), .34, 0, NAVY, L[0], .035)
for i, r in enumerate((.86, .68, .5, .32)): outline(ring(r), 0, .345, (ALU, SKY, ALU, SKY)[i], L[0], thick=.016)
outline(ring(.15), .05, .33, CORE, L[0], .012)
for a in range(4):
    for k in (-.42, 0, .42):
        o = outline(rr(.24, .1, .045), .05, 0, ALU, L[0], .008)
        o.rotation_euler = (math.pi / 2, 0, a * math.pi / 2)
        v = Vector((k, -Q / 2 + .012, .17)); v.rotate(o.rotation_euler.__class__((0, 0, a * math.pi / 2))); o.location = v
# 1 data: a landscape of values
outline(rr(Q, Q, R), .13, 0, CERAMIC, L[1], .03)
for i in range(11):
    for j in range(11):
        x, y = (i - 5) * .18, (j - 5) * .18
        v = .5 + .5 * math.sin(i * .62 + .5) * math.cos(j * .55 - .4)
        if abs(x) > .8 and abs(y) > .8: continue
        outline(ring(.058, x, y, 28), .05 + .3 * v ** 1.6, .125, BLUE if v > .8 else SKY if v > .56 else CERAMIC, L[1], .012)
# 2 operations: gears and a line carrying work
outline(rr(Q, Q, R), .17, 0, BLUE, L[2], .03)
outline(gear(.36, 18, -.52, .42), .1, .17, ALU, L[2], .012); outline(ring(.13, -.52, .42), .16, .17, CERAMIC, L[2], .012)
outline(gear(.22, 11, .115, .6), .1, .17, CERAMIC, L[2], .012); outline(ring(.08, .115, .6), .16, .17, ALU, L[2], .012)
outline(rr(1.95, .5, .25, 0, -.42), .05, .17, NAVY, L[2], .012)
for y in (-.62, -.22): outline(rr(1.7, .035, .017, 0, y), .1, .17, ALU, L[2], .008)
for i, x in enumerate((-.66, -.22, .22, .66)): outline(rr(.25, .25, .05, x, -.42), .2, .22, CORE if i == 2 else CERAMIC, L[2], .02)
outline(rr(.62, .5, .08, .68, .43), .13, .17, CERAMIC, L[2], .02)
for i in range(3): outline(rr(.42, .045, .022, .68, .55 - i * .12), .02, .3, BLUE if i == 0 else SKY, L[2], .006)
# 3 interfaces: window, phone, desktop in relief
outline(rr(Q, Q, R), .13, 0, CERAMIC, L[3], .03)
outline(rr(1.24, .94, .09, -.36, .4), .06, .13, SCREEN, L[3], .014)
outline(rr(1.12, .13, .04, -.36, .75), .02, .19, SKY, L[3], .006)
outline(rr(.52, .5, .04, -.66, .35), .035, .19, BLUE, L[3], .01)
for i in range(3): outline(rr(.42, .11, .03, -.1, .54 - i * .18), .025, .19, CERAMIC, L[3], .008)
outline(rr(.5, 1.02, .12, .73, .32), .09, .13, ALU, L[3], .02); outline(rr(.43, .94, .09, .73, .32), .02, .215, SCREEN, L[3], .008)
outline(rr(.33, .3, .04, .73, .52), .025, .23, CORE, L[3], .008)
for i in range(3): outline(rr(.33, .08, .03, .73, .24 - i * .13), .02, .23, SKY if i else CERAMIC, L[3], .006)
outline(rr(1.96, .52, .08, 0, -.62), .06, .13, ALU, L[3], .014)
for i in range(9):
    for j in range(2): outline(rr(.17, .17, .04, -.8 + i * .2, -.52 - j * .2), .045, .19, BLUE if (i, j) == (8, 0) else CERAMIC, L[3], .014)
# 4 cover: thick glass with the mark set into it
outline(rr(Q, Q, R), .26, 0, GLASS, L[4], .05).visible_shadow = False  # clear glass lights what is under it
def jay(r, off):
    c = (-.02, .02); P = [(-.62, c[1] - r)] + [(c[0] + r * math.sin(math.radians(a)), c[1] - r * math.cos(math.radians(a))) for a in range(0, 91, 5)] + [(c[0] + r, .62)]
    return P
def stroke(pts, w):
    A, B = [], []
    for i, p in enumerate(pts):
        q0, q1 = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]; t = Vector((q1[0] - q0[0], q1[1] - q0[1])).normalized()
        A.append((p[0] - t.y * w / 2, p[1] + t.x * w / 2)); B.append((p[0] + t.y * w / 2, p[1] - t.x * w / 2))
    return A + B[::-1]
outline(stroke(jay(.6, 0), .19), .05, .262, BLUE, L[4], .012)
outline(stroke(jay(.33, 0), .19), .05, .262, ALU, L[4], .012)
d = .17; outline([(-.36, .36 + d), (-.36 - d, .36), (-.36, .36 - d), (-.36 + d, .36)], .07, .262, CORE, L[4], .012)
# collars where the rods pass through
for l, z in zip(L, (.34, .13, .17, .13, .26)):
    for x in (-.93, .93):
        for y in (-.93, .93): outline(ring(.085, x, y, 32), .03, z - .005, ALU, l, .008)
# guide rods
rods = []
for x in (-.93, .93):
    for y in (-.93, .93): rods.append(outline(ring(.045, x, y, 28), 1, 0, ALU, root, .004))

# Light: a studio of large soft boxes
def area(loc, size, power, color=(1, 1, 1), target=(0, 0, .8)):
    d = bpy.data.lights.new('a', 'AREA'); d.shape = 'RECTANGLE'; d.size, d.size_y = size; d.energy = power; d.color = color
    o = bpy.data.objects.new('a', d); o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(o); return o
area((-4.5, -2.5, 6), (4, 4), 400); area((5, -3.5, 3.2), (1.4, 5), 190, (.86, .92, 1)); area((1.5, 5.5, 4.5), (6, 2), 260); area((-5, 3, 1.5), (1, 4), 150, (.8, .88, 1))
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.86, .9, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .42
bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, -.42)); fl = bpy.context.object; fl.visible_camera = False; fl.data.materials.append(mat('floor', '#ffffff', rough=.9))  # bounce light only; the page draws the shadow

cam = bpy.data.cameras.new('cam'); cam.lens = 85; cam.sensor_width = 36; cam.sensor_fit = 'HORIZONTAL'; co = bpy.data.objects.new('cam', cam); S.collection.objects.link(co); S.camera = co
S.render.engine = 'CYCLES'; C = S.cycles; C.samples = SPP; C.use_denoising = True; C.denoiser = 'OPENIMAGEDENOISE'; C.max_bounces = 14; C.transmission_bounces = 14; C.caustics_reflective = C.caustics_refractive = False; C.use_adaptive_sampling = True; C.adaptive_threshold = .05
C.sample_clamp_indirect = 4; S.render.use_persistent_data = True
S.render.film_transparent = True; C.film_transparent_glass = False
S.render.resolution_x, S.render.resolution_y = W, H; S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'
S.view_settings.view_transform = 'Khronos PBR Neutral'; S.view_settings.exposure = .1

ease = lambda x: (lambda k: k * k * k * (k * (k * 6 - 15) + 10))(max(0, min(1, x)))
mix = lambda a, b, k: a + (b - a) * k
CLOSED = [0, .375, .79, 1.17, 1.44]
OPEN = [0, .98, 2.02, 3.08, 4.0]
def key(ks, f):
    """Smooth interpolation through (frame, value...) keys"""
    if f <= ks[0][0]: return ks[0][1:]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: k = ease((f - a[0]) / (b[0] - a[0])); return [mix(p, q, k) for p, q in zip(a[1:], b[1:])]
    return ks[-1][1:]
# The page holds on frames 0, 32, 42, 52, 62 and 76 and scrubs between them
#      frame azimuth elevation distance look-at-height
CAM = [(0, 30, 28, 9.3, .8), (20, 48, 17, 13.8, 2.2), (32, 32, 40, 9.0, 3.25), (42, 24, 40, 9.0, 2.2), (52, 38, 38, 9.0, 1.2), (62, 30, 38, 9.0, .25), (76, 30, 28, 9.3, .8)]
#       how far the layers above each one are lifted clear while it is on show
LIFT = [(20, 0, 0, 0, 0), (32, 0, 0, 0, 1), (42, 0, 0, 1, 1), (52, 0, 1, 1, 1), (62, 1, 1, 1, 1), (72, 0, 0, 0, 0)]
a, *b = SEL.split(':')
frames = [int(x) for x in SEL.split(',')] if not b else range(int(a), int(b[0]), int(b[1]) if len(b) > 1 else 1)
os.makedirs(OUT, exist_ok=True)
for f in frames:
    path = f'{OUT}/{f:03d}.png'
    if os.path.exists(path): continue
    for i, l in enumerate(L):
        up = ease((f - (4 - i) * 1.4) / 14); down = ease((f - 62 - i * .8) / 11)
        l.location.z = mix(CLOSED[i], OPEN[i], up * (1 - down)) + (2.1 * key(LIFT, f)[i - 1] if i else 0)
    top = L[4].location.z + .02
    for r in rods: r.scale.z = top - .1; r.location.z = .1 + (top - .1) / 2
    az, el, dist, look = key(CAM, f)
    az, el = math.radians(az - 90), math.radians(el)
    t = Vector((0, 0, look)); p = t + dist * Vector((math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el)))
    co.location = p; co.rotation_euler = (t - p).to_track_quat('-Z', 'Y').to_euler()
    S.render.filepath = path; bpy.ops.render.render(write_still=True)
