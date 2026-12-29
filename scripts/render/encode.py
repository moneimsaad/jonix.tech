"""PNG renders → the WebP files the page loads. Usage: python encode.py <key dir> <seq dir> <ar|en>   (needs: pillow)"""
import glob, os, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
key, seq, lang = sys.argv[1:4]
def save(job):
    src, dst, w, q = job
    im = Image.open(src).convert('RGBA'); os.makedirs(os.path.dirname(dst), exist_ok=True)
    im.resize((w, round(w * 1.15)), Image.LANCZOS).save(dst, quality=q, alpha_quality=80, method=6)
name = lambda f: os.path.basename(f)[:3]
jobs = [(f, f'public/core/{lang}/still/{name(f)}-{w}.webp', w, 84) for f in glob.glob(key + '/*.png') for w in (700, 1400)]
jobs += [(f, f'public/core/{lang}/{w}/{name(f)}.webp', w, 74) for f in glob.glob(seq + '/*.png') for w in (540, 900)]
with ThreadPoolExecutor(3) as ex: list(ex.map(save, jobs))
print(len(jobs), 'files', sum(os.path.getsize(j[1]) for j in jobs) // 1024, 'KB')
