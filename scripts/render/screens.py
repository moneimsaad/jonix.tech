"""Renders the Jonix scene: glass screens that take turns on stage as the page scrolls, then join up as one system.
Usage: python screens.py <outdir> <width> <samples> <n,n|start:end|sharp> <texture dir from ui.cjs, one language> <wide|tall>   (needs: pip install bpy)
"wide" frames the scene for a desktop layout, "tall" for phones and tablets, where it sits under the text."""
import bpy, math, sys, os, json
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
OUT, W, SPP, SEL, TEX = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], os.path.abspath(sys.argv[5])
TALL = sys.argv[6] == 'tall'
H = W if TALL else round(W * 1.15)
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
CORE = mat('core', '#ff6a45', rough=.3, emit=.3)
SKY = mat('sky', '#a9c0ff', .1, .35, .4)

FADE = {}
def img(name, box, glow, rough=.25, coat=.6, then=None):
    """A material showing one interface texture inside box (centre x, centre y, width, height) of the piece's own plane"""
    m = mat(name, '#ffffff', rough=rough, coat=coat); t = m.node_tree; b = t.nodes['Principled BSDF']
    i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(f'{TEX}/{name}.png'); i.extension = 'EXTEND'; c = t.nodes.new('ShaderNodeTexCoord'); p = t.nodes.new('ShaderNodeMapping'); x, y, w, h = box
    p.inputs['Scale'].default_value = (1 / w, 1 / h, 1); p.inputs['Location'].default_value = (.5 - x / w, .5 - y / h, 0)
    t.links.new(c.outputs['Object'], p.inputs['Vector']); t.links.new(p.outputs['Vector'], i.inputs['Vector'])
    out = i.outputs['Color']
    if then:  # a second texture this one can fade to
        j = t.nodes.new('ShaderNodeTexImage'); j.image = bpy.data.images.load(f'{TEX}/{then}.png'); j.extension = 'EXTEND'; t.links.new(p.outputs['Vector'], j.inputs['Vector'])
        x = t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[0].default_value = 0; t.links.new(out, x.inputs[6]); t.links.new(j.outputs['Color'], x.inputs[7]); out = x.outputs[2]; FADE[name] = x.inputs[0]
    if glow < .9: t.links.new(out, b.inputs['Base Color'])
    else: b.inputs['Base Color'].default_value = (0, 0, 0, 1)  # a lit display: colours come from the screen alone
    t.links.new(out, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = glow
    return m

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
# Laptop: keyboard deck, hinged lid, a shop on the screen, and the code behind it floating off
KEY = mat('key', '#1a2338', rough=.45, coat=.2); BODY = mat('body', '#c9cfda', 1, .3); PAD = mat('pad', '#d6dbe5', 1, .36); EDGE = mat('edge', '#dfe5f2', rough=.25, coat=.8)
laptop = group()
outline(rr(2.94, 1.96, .17), .085, -.085, BODY, laptop, .024)
outline(rr(2.6, .92, .05, 0, .37), .008, -.004, mat('well', '#aeb6c5', 1, .4), laptop, .002)
for j in range(4):
    for i in range(13): outline(rr(.175, .185, .03, (i - 6) * .197, .72 - j * .213), .016, .003, KEY, laptop, .005)
outline(rr(1.14, .74, .05, 0, -.52), .008, -.004, PAD, laptop, .002)
lid = group(laptop); lid.location = (0, .95, .0); lid.rotation_euler = (math.radians(78), 0, 0)
outline(rr(2.94, 1.96, .13, 0, .98), .045, -.045, BODY, lid, .014)
outline(rr(2.9, 1.92, .115, 0, .98), .008, -.003, SCREEN, lid, .002)
outline(rr(2.78, 1.8, .07, 0, .98), .006, .004, img('site', (0, .98, 2.78, 1.8), .95, .16, .35), lid, .001)
def card(name, w, h, x, y, z, lift, g, glow=.12, r=.06, t=.035, then=None): return ui(rr(w, h, r, x, y), t, z, img(name, (x, y, w, h), glow, then=then), g, lift, .008)
card('code', 1.06, .65, -1.12, .32, .04, .62, lid, .9, .08)

# Phone
phone = group()
outline(rr(.87, 1.75, .17), .085, -.085, BODY, phone, .022)
outline(rr(.845, 1.725, .16), .008, -.003, SCREEN, phone, .002)
outline(rr(.79, 1.67, .135), .006, .004, img('app', (0, 0, .79, 1.67), .95, .16, .35), phone, .001)
outline(bar(.22, .06, 0, .765), .004, .01, mat('island', '#05070d', rough=.3), phone, .001)
note = card('note', .84, .254, -.12, 1.04, 0, .12, phone, r=.075)

MARK = json.load(open(TEX + '/marks.json')); onapp = lambda x, y: Vector(((x - 237) / 600, (501 - y) / 600, 0))
ROUTE = [onapp(MARK['map'][0] + x * MARK['map'][2] / 418, MARK['map'][1] + y * MARK['map'][3] / 290) for x, y in ((72, 224), (270, 206), (262, 108), (366, 122))]
courier = group(phone); outline(ring(.042), .02, .012, CERAMIC, courier, .004); outline(ring(.027), .02, .024, BLUE, courier, .004)
done = group(phone); done.location = onapp(MARK['last'][0] + MARK['last'][2] / 2, MARK['last'][1] + MARK['last'][3] / 2)
outline(ring(.038), .012, .01, BLUE, done, .003); outline([(-.016, 0), (-.004, -.012), (.018, .013)], 0, .025, CERAMIC, done, closed=False, thick=.005)

# Operations: a board where one order is on its way to the next column
board = group()
slab(2.34, 1.88, .2, img('board', (0, 0, 2.24, 1.78), .3, .5, .1), board)
FLIP = -1 if TEX.endswith('ar') else 1  # columns run in reading direction
for n, c, y in ((1, 0, .28), (2, 0, -.12), (3, 0, -.52), (4, 1, .28), (6, 2, .28), (7, 2, -.12)): card(f'c{n}', .58, .348, FLIP * (c - 1) * .71, y, .012, .09, board)
mover = card('c5', .58, .348, 0, -.12, .012, .09, board, then='c5b')

# Data: a dashboard whose values stand up from the glass
dash = group()
slab(2.42, 1.82, .2, img('dash', (0, 0, 2.32, 1.72), .4, .5, .1), dash)
def arc(r, a, b, x, y, w): return stroke([(x + r * math.sin(t), y + r * math.cos(t)) for t in [math.radians(a + (b - a) * k / 40) for k in range(41)]], w)
bars = [ui(rr(.125, v, .035, -.95 + i * .21, -.66 + v / 2), .07, .004, CORE if i == 5 else SKY, dash, .04 + i * .03, .014) for i, v in enumerate((.3, .42, .38, .58, .66, .86))]
rings = [(ui(arc(.25, a, b, .7, .16, .115), .06, .004, m, dash, l, .014), a, b) for a, b, m, l in ((0, 196, CERAMIC, .1), (203, 290, SKY, .06), (297, 353, CORE, .16))]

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
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.86, .9, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .5

cam = bpy.data.cameras.new('cam'); cam.lens = 85; cam.sensor_width = 36; cam.sensor_fit = 'HORIZONTAL'; co = bpy.data.objects.new('cam', cam); S.collection.objects.link(co); S.camera = co
S.render.engine = 'CYCLES'; C = S.cycles; C.samples = SPP; C.use_denoising = True; C.denoiser = 'OPENIMAGEDENOISE'; C.max_bounces = 14; C.transmission_bounces = 14; C.caustics_reflective = C.caustics_refractive = False; C.use_adaptive_sampling = True; C.adaptive_threshold = .05
C.sample_clamp_indirect = 4; S.render.use_persistent_data = True
S.render.film_transparent = True; C.film_transparent_glass = False
S.render.resolution_x, S.render.resolution_y = W, H; S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'
S.view_settings.view_transform = 'Khronos PBR Neutral'; S.view_settings.exposure = .1

ease = lambda x: (lambda k: k * k * k * (k * (k * 6 - 15) + 10))(max(0, min(1, x)))
spring = lambda x: (lambda k: 1 + 2.4 * (k - 1) ** 3 + 1.4 * (k - 1) ** 2)(max(0, min(1, x)))
mix = lambda a, b, k: a + (b - a) * k
def key(ks, f):
    """Smooth interpolation through (time, value...) keys"""
    if f <= ks[0][0]: return ks[0][1:]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: k = ease((f - a[0]) / (b[0] - a[0])); return [mix(p, q, k) for p, q in zip(a[1:], b[1:])]
    return ks[-1][1:]
# The camera and the pieces move along a stage time with stops at 0, 32, 42, 52, 62 and 76.
# At each stop the page plays a clip, in which only the interface moves; between stops it scrubs.
STOPS = [0, 32, 42, 52, 62, 76]; CLIPS = [14, 18, 18, 16, 18, 14]
MOVES = [[2, 4, 6, 8, 10, 12, 14, 17, 20, 24, 28], *[[a + 10 * i / 14 for i in range(1, 14)] for a in (32, 42, 52)], [62 + 14 * i / 16 for i in range(1, 16)]]
FRAMES, SPANS = [], []
for i, (t, n) in enumerate(zip(STOPS, CLIPS)):
    SPANS.append((len(FRAMES), len(FRAMES) + n)); FRAMES += [(t, i, k / n) for k in range(n + 1)]
    if i < 5: FRAMES += [(x, i + 1, 0) for x in MOVES[i]]
# Pieces leave upwards, as the page does; a jump happens only out of sight.
#        time  x  y  z  yaw  tilt back  scale
POSE = {
    laptop: [(0, .05, 0, 0, 0, 0, 1), (32, -.32, 0, .05, 14, 0, 1), (43, -.3, 0, 5.2, 26, 0, 1), (44, 0, 0, -4.5, -24, 0, 1), (62, 0, 0, -4.5, -24, 0, 1), (76, 0, 0, 0, 0, 0, 1)],
    phone: [(0, 1.5, -1.0, .66, 14, 6, 1), (32, 1.3, -1.05, .8, 24, 4, 1), (43, 1.3, -1, 6.2, 40, 4, 1), (44, 1.5, -1, -3.9, -10, 4, 1), (62, 1.5, -1, -3.9, -10, 4, 1), (76, 1.66, -.95, .5, 10, 6, 1)],
    board: [(0, 1.02, .7, 2.6, 6, 0, .8), (24, 1.4, .7, 6.2, 30, 0, .8), (26, 0, 0, -4.4, -34, 0, 1.3), (32, 0, 0, -4.4, -34, 0, 1.3), (42, 0, 0, 1.05, -4, 16, 1.3), (53, 0, 0, 5.2, 30, 0, 1.3), (62, 1.6, .9, 6, 10, 0, .8), (76, 1.46, .95, 2.74, 0, 0, .78)],
    dash: [(0, -1.04, .75, 2.52, -4, 0, .8), (24, -1.3, .75, 6, -26, 0, .8), (26, 0, 0, -4.4, -52, 0, 1.3), (42, 0, 0, -4.4, -52, 0, 1.3), (52, 0, 0, 1.05, -10, 15, 1.25), (63, 0, 0, 5.2, 10, 0, 1.25), (64, -1.6, .9, 6, -10, 0, .8), (76, -1.46, .95, 2.74, 0, 0, .78)],
    hub: [(0, -1.3, -1.2, .42, 0, 8, .56), (18, -1.6, -1.1, -2.6, -30, 0, .56), (26, 0, 0, -4.6, -30, 0, 1.05), (52, 0, 0, -4.6, -30, 0, 1.05), (62, 0, 0, 1.05, 2, 10, 1.05), (70, 0, .9, 3.1, 0, 0, .56), (76, 0, .9, 2.74, 0, 0, .5)],
}
#      frame azimuth elevation distance look-at-height
CAM = [(0, 22, 16, 11.5, 1.42), (32, 28, 22, 9.4, 1.0), (42, 26, 14, 9.4, 1.05), (52, 16, 14, 9.4, 1.05), (62, 26, 14, 9.4, 1.05), (76, 10, 13, 12.7, 1.5)]
if TALL:  # closer, and stacked so that the phone and the boards fill the width of a small screen
    POSE[laptop][0] = (0, -.05, .1, -.1, 0, 0, .96); POSE[laptop][1] = (32, -.3, .1, .02, 12, 0, .92); POSE[laptop][-1] = (76, 0, 0, -.1, 0, 0, .98)
    POSE[phone][0] = (0, 1.12, -1.15, .78, 12, 6, 1.12); POSE[phone][1] = (32, 1.02, -1.2, .86, 18, 4, 1.12); POSE[phone][-1] = (76, 1.34, -1.05, .56, 10, 6, 1.08)
    POSE[board][0] = (0, .92, .7, 2.2, 6, 0, .74); POSE[dash][0] = (0, -.98, .8, 2.14, -4, 0, .74); POSE[hub][0] = (0, -1.18, -1.2, .2, 0, 8, .5)
    POSE[board][-1] = (76, 1.27, .95, 2.42, 0, 0, .7); POSE[dash][-1] = (76, -1.27, .95, 2.42, 0, 0, .7); POSE[hub][-1] = (76, 0, .9, 2.42, 0, 0, .46)
    CAM = [(0, 20, 15, 9.9, 1.15), (32, 24, 18, 9.0, .92), (42, 20, 13, 8.5, 1.05), (52, 12, 13, 8.5, 1.05), (62, 20, 12, 8.6, 1.05), (76, 8, 12, 10.4, 1.2)]
LIFT = [(0, .35), (32, 1), (62, 1), (76, .25)]
def state(t, stop, k):
    """How far each interface has got: note, bars, card, route, icons, wires. Clip `stop` runs k from 0 to 1."""
    d = lambda i, a=0., b=1.: a if stop < i else b if stop > i else mix(a, b, k)
    return dict(note=d(0), bars=d(0, .72) if t < 30 else d(3, .1), card=d(2), route=d(0, 0, .35) if stop < 1 else d(1, .35), icons=0 if stop < 4 else k if stop == 4 else 1 - ease((t - 62) / 9), out=stop == 4, wires=0 if stop < 5 or t < 76 else k)
def place(t, stop, k):
    for g, ks in POSE.items():
        x, y, z, yaw, tilt, sc = key(ks, t)
        g.location = (x, y, z); g.scale = (sc,) * 3
        g.rotation_euler = (0 if g is laptop else math.radians(90 - tilt), 0, math.radians(yaw))
    q = key(LIFT, t)[0]; u = state(t, stop, k)
    for o, z, l in POP: o.location.z = z + l * q
    n = max(.001, spring(u['note'] * 1.6)); note.scale = (n, n, 1); note.location.x, note.location.y = -.12 * (1 - n), .93 * (1 - n); note.hide_render = n < .02
    for i, o in enumerate(bars): h = mix(.0, 1, ease((u['bars'] - i * .05) / .75)) if t >= 30 else u['bars'] + (1 - u['bars']) * ease(1 - i / 5); h = max(h, .06); o.scale.y = h; o.location.y = -.66 * (1 - h)
    for o, a, b in rings:
        h = max(.04, ease(u['bars'] / .95)) if t >= 30 else 1
        o.hide_render = h < .1
        for p, (x, y) in zip(o.data.splines[0].points, arc(.25, a * h, mix(a, b, 1) * h, .7, .16, .115)): p.co = (x, y, 0, 1)
    c = ease(u['card']); mover.location.x = FLIP * .71 * c; mover.location.y = -.4 * c; mover.location.z += .5 * math.sin(math.pi * c); FADE['c5'].default_value = ease((u['card'] - .55) / .3)
    legs = [(b - a).length for a, b in zip(ROUTE, ROUTE[1:])]; w = ease(min(1, u['route'] / .85) if stop == 1 else u['route']) * sum(legs) if stop != 1 else mix(ease(.35) * sum(legs), sum(legs), ease(k / .75))
    for a, b, l in zip(ROUTE, ROUTE[1:], legs):
        if w <= l or b is ROUTE[-1]: courier.location = a.lerp(b, min(1, w / l)); break
        w -= l
    n = spring((k - .72) / .28) if stop == 1 else 0 if stop < 1 else 1; done.scale = (max(.001, n),) * 3
    for o in done.children: o.hide_render = n < .02
    for i, ((g, x, y), o) in enumerate(zip(sats, short)):
        n = spring((u['icons'] - i * .1) / .7) if u['out'] else u['icons']; n = max(0, n)
        g.location = (x * n, y * n, -.12); g.scale = (max(n, .01),) * 3; o.hide_render = n < .05
        for m in g.children: m.hide_render = n < .03
        lay(o, Vector((0, 0, -.34)), Vector((x * n, y * n, -.12)), Vector((x * n * .9, 0, 0)), Vector((0, -y * n * .5, 0)))
    bpy.context.view_layer.update()
    at = lambda g, *v: g.matrix_world @ Vector(v)
    h = at(hub, 0, 0, -.34); far = [(at(dash, 1.16, 0, -.1), (-.2, 0, 0), (.2, 0, 0)), (at(board, -1.12, 0, -.1), (.2, 0, 0), (-.2, 0, 0)), (at(lid, 0, 1.94, -.03), (0, 0, -.3), (0, 0, .3)), (at(phone, .37, .8, -.05), (.4, 0, 0), (0, 0, .3))]
    for i, (o, (p, na, nb)) in enumerate(zip(long, far)):
        n = ease((u['wires'] - i * .12) / .6); o.hide_render = n < .02; o_h = at(lid, 1.42, 1.62, -.04) if i == 3 else h; lay(o, o_h, p, Vector(na), Vector(nb)); o.data.bevel_factor_end = max(.001, n)
    az, el, dist, look = key(CAM, t)
    az, el = math.radians(az - 90), math.radians(el)
    a = Vector((0, 0, look)); p = a + dist * Vector((math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el)))
    co.location = p; co.rotation_euler = (a - p).to_track_quat('-Z', 'Y').to_euler(); bpy.context.view_layer.update()
# What moves in each clip: only that part of the picture is rendered and shipped
bars_all = bars + [o for o, *_ in rings]
ACTORS = [[note, *bars_all, *courier.children], [*courier.children, *done.children], [mover], bars_all, [o for g, *_ in sats for o in g.children] + short, long]
GRID = 20
def region(i):
    P = []
    for k in range(9):
        place(STOPS[i], i, k / 8); dg = bpy.context.evaluated_depsgraph_get()
        for o in ACTORS[i]:
            e = o.evaluated_get(dg)
            if o.hide_render: continue
            P += [world_to_camera_view(S, co, e.matrix_world @ Vector(c)) for c in e.bound_box]
    pad = .03; f = lambda v, n, up: max(0, min(n, (math.ceil if up else math.floor)(v * n / GRID) * GRID))
    x0, x1 = f(min(p.x for p in P) - pad, W, 0), f(max(p.x for p in P) + pad, W, 1); y0, y1 = f(1 - max(p.y for p in P) - pad, H, 0), f(1 - min(p.y for p in P) + pad * 1.6, H, 1)
    return x0, y0, x1, min(y1, H)
SHARP = SEL == 'sharp'
a, *b = SEL.split(':')
picks = [0] + [b for _, b in SPANS] if SHARP else [int(x) for x in SEL.split(',')] if not b else range(int(a), min(int(b[0]), len(FRAMES)))
os.makedirs(OUT, exist_ok=True)
boxes = [region(i) for i in range(6)]
if not SHARP: json.dump(dict(size=[W, H], count=len(FRAMES), clips=[dict(from_=a, to=b, box=x) for (a, b), x in zip(SPANS, boxes)]), open(OUT + '/frames.json', 'w'))
for n in picks:
    path = f'{OUT}/{n:03d}.png'
    if os.path.exists(path): continue
    t, stop, k = FRAMES[n]; place(t, stop, k)
    part = k > 0 and not SHARP and not os.environ.get('WHOLE'); S.render.use_border = S.render.use_crop_to_border = part
    if part: x0, y0, x1, y1 = boxes[stop]; e = 1e-4; S.render.border_min_x, S.render.border_max_x, S.render.border_min_y, S.render.border_max_y = x0 / W + e / W, x1 / W + e / W, 1 - y1 / H + e / H, 1 - y0 / H + e / H
    S.render.filepath = path; bpy.ops.render.render(write_still=True)
