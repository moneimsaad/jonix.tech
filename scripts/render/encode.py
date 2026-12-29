"""PNG renders → the AVIF files the page loads, plus the WebP stills for browsers without AVIF.
Usage: python encode.py <render dir holding key/ and seq/> <ar|en> <wide|tall>   (needs: pillow 11.3+, numpy)"""
import glob, json, os, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
src, lang, view = sys.argv[1:4]
info = json.load(open(src + '/seq/frames.json')); W, H = info['size']; clips = info['clips']
out = f'public/core/{lang}'; name = lambda f: os.path.basename(f)[:3]
for d in (view, 'still', 'step'): os.makedirs(f'{out}/{d}', exist_ok=True)
FEATHER = 14
SCALE = .85 if view == 'tall' else 1  # frames in motion can be softer than the stills; boxes sit on a 20 px grid, so they stay whole
scaled = lambda v: [round(x * SCALE) for x in v]
def frame(f):
    im = Image.open(f).convert('RGBA'); n = int(name(f))
    c = next((c for c in clips if c['from_'] < n <= c['to']), None)
    if c:  # a patch: its rim fades into the frame it lies on, so no seam can show
        x0, y0, x1, y1 = c['box']; assert im.size == (x1 - x0, y1 - y0), (f, im.size, c)
        base = np.asarray(Image.open(f"{src}/seq/{c['from_']:03d}.png").convert('RGBA').crop(c['box'])).astype(float); top = np.asarray(im).astype(float)
        ramp = lambda n, a, b: np.minimum(np.ones(n) if a else np.arange(n) / FEATHER, np.ones(n) if b else np.arange(n)[::-1] / FEATHER).clip(0, 1)
        k = np.minimum(ramp(y1 - y0, y0 == 0, y1 == H)[:, None], ramp(x1 - x0, x0 == 0, x1 == W)[None])[..., None]
        a = base[..., 3:] * (1 - k) + top[..., 3:] * k; rgb = (base[..., :3] * base[..., 3:] * (1 - k) + top[..., :3] * top[..., 3:] * k) / np.maximum(a, 1)
        im = Image.fromarray(np.concatenate([rgb, a], 2).round().clip(0, 255).astype('uint8'))
    if SCALE != 1: im = im.resize(scaled(im.size), Image.LANCZOS)
    im.save(f'{out}/{view}/{name(f)}.avif', quality=48, speed=3)
def still(f):
    im = Image.open(f).convert('RGBA'); p = f'{out}/still/{view}-{name(f)}'
    im.save(p + '.avif', quality=60, speed=3); im.save(p + '.webp', quality=82, alpha_quality=80, method=6)
    stop = {c['to']: i for i, c in enumerate(clips)}.get(int(name(f)))
    if view == 'wide' and stop in (1, 2, 3, 4):
        s = im.resize((600, 690), Image.LANCZOS); s.save(f'{out}/step/{stop}.avif', quality=58, speed=3); s.save(f'{out}/step/{stop}.webp', quality=78, method=6)
with ThreadPoolExecutor(3) as ex: list(ex.map(frame, sorted(glob.glob(src + '/seq/*.png')))); list(ex.map(still, glob.glob(src + '/key/*.png')))
path = 'src/data/frames.json'; data = json.load(open(path)) if os.path.exists(path) else {}
data.setdefault(lang, {})[view] = dict(size=scaled([W, H]), clips=[dict(first=c['from_'], last=c['to'], box=scaled(c['box'])) for c in clips])
json.dump(data, open(path, 'w'), separators=(',', ':'))
kb = lambda g: sum(map(os.path.getsize, glob.glob(g))) // 1024
print(lang, view, 'frames', kb(f'{out}/{view}/*.avif'), 'KB; stills', kb(f'{out}/still/{view}-*.avif'), 'KB')
