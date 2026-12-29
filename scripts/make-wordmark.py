"""Extracts the wordmark outlines from Readex Pro (OFL) and splits the dots (nuqta) from the letters.
Usage: python3 scripts/make-wordmark.py   (needs: fonttools brotli uharfbuzz)"""
import io, json
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
import uharfbuzz as hb
D = "src/assets/fonts/readex-pro-%s-wght-normal.woff2"
out = {}
for key, text, sub, wght in [("ar", "جونيكس", "arabic", 600), ("en", "jonix", "latin", 600)]:
    f = instantiateVariableFont(TTFont(D % sub), {"wght": wght})
    f.flavor = None; b = io.BytesIO(); f.save(b)
    font = hb.Font(hb.Face(b.getvalue())); buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); hb.shape(font, buf)
    gs = f.getGlyphSet(); x = 0; body = []; dots = []; box = [1e9, 1e9, -1e9, -1e9]
    for i, p in zip(buf.glyph_infos, buf.glyph_positions):
        rec = DecomposingRecordingPen(gs); gs[f.getGlyphName(i.codepoint)].draw(rec)
        contour = []
        for op, a in rec.value:
            contour.append((op, tuple(None if q is None else (q[0] + x + p.x_offset, -(q[1] + p.y_offset)) for q in a)))
            if op in ("closePath", "endPath"):
                bp = BoundsPen(None); sp = SVGPathPen(None, ntos=lambda v: str(round(v)))
                for o, aa in contour: getattr(bp, o)(*aa); getattr(sp, o)(*aa)
                l, t, r, bt = bp.bounds; w, h = r - l, bt - t
                if max(w, h) < 260 and abs(w - h) < 30 and (key == "en" or abs(max(w, h) - 196) < 3): dots.append([round((l + r) / 2), round((t + bt) / 2), round(max(w, h) / 2)])
                else: body.append(sp.getCommands())
                box = [min(box[0], l), min(box[1], t), max(box[2], r), max(box[3], bt)]; contour = []
        x += p.x_advance
    out[key] = {"box": [round(v) for v in box], "path": "".join(body), "dots": dots}
    print(key, out[key]["box"], dots, f["head"].unitsPerEm)
json.dump(out, open("src/lib/wordmark.json", "w"))
