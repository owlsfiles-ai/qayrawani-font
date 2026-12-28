#!/usr/bin/env python3
"""Build «القيرواني» (Qayrawani) alone — three visibly different weights.

OFL derivative of Noto Kufi Arabic (Light / SemiBold / ExtraBold).
Original transformations, inspired by Qayrawani Kufi of the Maghrebi
mushafs (e.g. the al-Hadina mushaf, Kairouan, c. 410 AH):
  * upright monumental stance (no Andalusi lean),
  * strongly elongated ascenders, deep descenders, per-weight proportions,
  * Maghrebi dots: fa with one dot below, qaf with one dot above,
  * hand-drawn meem (isolated + final): sharp triangular head, small
    triangular eye, straight tapering descending tail.
No proprietary font was copied. This is an initial derivative,
not a facsimile of any manuscript.
"""
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
from fontTools.ttLib.tables.ttProgram import Program
from fontTools.pens.ttGlyphPen import TTGlyphPen
import os

ROOT = os.path.join(os.path.dirname(__file__), '..')
OUT = os.path.join(ROOT, 'fonts')
os.makedirs(OUT, exist_ok=True)

FA = {'uni0641', 'uniFED2', 'uniFED4', 'uniFED3'}    # fa: isolated/final/medial/initial
QAF = {'uni0642', 'uniFED6', 'uniFED8', 'uniFED7'}   # qaf forms

# style: (source weight, arabic name, OS/2 weight, horizontal scale,
#         ascender stretch, descender stretch, meem params)
STYLES = {
    'Rafeeq':  dict(src='Light',     ar='رفيع', weight=300, hx=1.12, asc=1.24, desc=1.32,
                    meem=dict(apex=660, half=175, tail=-500, thick=64)),
    'Regular': dict(src='SemiBold',  ar='عادي', weight=500, hx=1.04, asc=1.20, desc=1.26,
                    meem=dict(apex=625, half=200, tail=-445, thick=92)),
    'Jali':    dict(src='ExtraBold', ar='جلي',  weight=800, hx=0.99, asc=1.28, desc=1.16,
                    meem=dict(apex=600, half=228, tail=-390, thick=128)),
}


def contours(gl, glyf):
    coords, end, flags = gl.getCoordinates(glyf)
    out, start = [], 0
    for e in end:
        out.append((start, e)); start = e + 1
    return coords, end, flags, out


def bbox(pts, s, e):
    xs = [pts[i][0] for i in range(s, e + 1)]
    ys = [pts[i][1] for i in range(s, e + 1)]
    return min(xs), min(ys), max(xs), max(ys)


def set_coords(gl, glyf, coords, end, flags):
    gl.coordinates = GlyphCoordinates(coords)
    gl.endPtsOfContours = list(end)
    gl.flags = bytearray(flags)
    gl.numberOfContours = len(end)
    gl.recalcBounds(glyf)


def meem_glyph(p, final=False):
    """Sharp triangular head, small triangular eye, straight tapering tail.

    Drawn with straight segments only — angular Kufi, not rounded.
    Final form adds a baseline connector entering from the right.
    """
    apex, half, tail, t = p['apex'], p['half'], p['tail'], p['thick']
    cx = 430                      # head centre x
    pen = TTGlyphPen(None)
    # head outer (clockwise): apex -> right shoulder -> lower right ->
    # bottom -> left side -> back to apex
    pen.moveTo((cx, apex))
    pen.lineTo((cx + half, 330))
    pen.lineTo((cx + half - 90, 120))
    pen.lineTo((cx - 60, 95))
    pen.lineTo((cx - half, 300))
    pen.closePath()
    # eye: small triangle, counter-clockwise (hole)
    ew = max(30, half - t - 88)   # eye half-width; stays open in Jali
    pen.moveTo((cx, apex - t - 155))
    pen.lineTo((cx - ew, 275))
    pen.lineTo((cx + ew, 275))
    pen.closePath()
    # descending tail: straight band tapering to a cut foot
    pen.moveTo((cx - half + 25, 320))
    pen.lineTo((cx - 72, 230))
    pen.lineTo((cx - 112, tail))
    pen.lineTo((cx - 112 - t, tail + 55))
    pen.closePath()
    if final:
        # connector along the baseline, entering from the right,
        # overlapping the tail so the join is solid
        pen.moveTo((cx - 130, t))
        pen.lineTo((810, t))
        pen.lineTo((810, 0))
        pen.lineTo((cx - 130, 0))
        pen.closePath()
    return pen.glyph()


def build(style, cfg):
    src = f"/usr/share/fonts/truetype/noto/NotoKufiArabic-{cfg['src']}.ttf"
    f = TTFont(src)
    glyf, hmtx = f['glyf'], f['hmtx']
    hx, asc, desc = cfg['hx'], cfg['asc'], cfg['desc']

    def warp_y(y):
        if y > 340:
            return 340 + (y - 340) * asc
        if y < 0:
            return y * desc
        return y

    for name in f.getGlyphOrder():
        gl = glyf[name]
        aw, lsb = hmtx[name]
        hmtx[name] = (round(aw * hx), round(lsb * hx))
        if gl.isComposite() or gl.numberOfContours <= 0:
            continue
        coords, end, flags, cs = contours(gl, glyf)
        pts = [list(p) for p in coords]
        # --- Maghrebi dots, before the warp ---
        if name in FA or name in QAF:
            boxes = [bbox(pts, s, e) for s, e in cs]
            dots = [i for i, (x0, y0, x1, y1) in enumerate(boxes)
                    if y0 > 250 and (x1 - x0) < 220 and (y1 - y0) < 220]
            if name in FA and dots:
                i = dots[0]; s, e = cs[i]
                dy = -120 - boxes[i][3]          # dot top below baseline
                for j in range(s, e + 1):
                    pts[j][1] += dy
            if name in QAF and len(dots) >= 2:
                body = [boxes[i] for i in range(len(cs)) if i not in dots]
                cx = (min(b[0] for b in body) + max(b[2] for b in body)) / 2
                keep = dots[0]; s, e = cs[keep]
                dx = cx - (boxes[keep][0] + boxes[keep][2]) / 2
                for j in range(s, e + 1):
                    pts[j][0] += dx
                newpts, newend, newflags = [], [], []
                for i, (s2, e2) in enumerate(cs):
                    if i in dots[1:]:
                        continue
                    for j in range(s2, e2 + 1):
                        newpts.append(pts[j]); newflags.append(flags[j])
                    newend.append(len(newpts) - 1)
                pts, end, flags = newpts, newend, newflags
        # --- warp: upright (no lean), elongated ascenders/descenders ---
        warped = [(round(x * hx), round(warp_y(y))) for x, y in pts]
        set_coords(gl, glyf, warped, end, flags)

    # composite glyphs: scale component offsets the same way
    for name in f.getGlyphOrder():
        gl = glyf[name]
        if gl.isComposite():
            for c in gl.components:
                c.x = round(c.x * hx)
                c.y = round(warp_y(c.y))
            gl.recalcBounds(glyf)

    # --- hand-drawn Qayrawani meem ---
    for gname, final in (('uni0645', False), ('uniFEE2', True)):
        if gname in glyf:
            glyf[gname] = meem_glyph(cfg['meem'], final=final)
            glyf[gname].recalcBounds(glyf)
            hmtx[gname] = (820 if final else 720, 200)

    # hinting is invalid after outline changes: strip it
    for name in f.getGlyphOrder():
        g = glyf[name]
        g.program = Program(); g.program.fromBytecode(b'')
    for t in ('fpgm', 'prep', 'cvt '):
        if t in f:
            del f[t]
    f['maxp'].maxZones = 1
    if 'DSIG' in f:
        del f['DSIG']

    # metrics follow the stretches
    f['hhea'].ascent = round(f['hhea'].ascent * asc)
    f['hhea'].descent = round(f['hhea'].descent * desc)
    os2 = f['OS/2']
    os2.sTypoAscender = round(os2.sTypoAscender * asc)
    os2.sTypoDescender = round(os2.sTypoDescender * desc)
    os2.usWinAscent = round(os2.usWinAscent * asc)
    os2.usWinDescent = round(os2.usWinDescent * desc)
    os2.sCapHeight = round((os2.sCapHeight or 700) * asc)
    os2.usWeightClass = cfg['weight']
    if style == 'Jali':
        os2.fsSelection = (os2.fsSelection | 0x20) & ~0x40   # bold, not regular
        f['head'].macStyle |= 0x01
    else:
        os2.fsSelection &= ~0x20
        f['head'].macStyle &= ~0x01

    family = 'Qayrawani'
    full = f'Qayrawani {style}'
    ps = f'Qayrawani-{style}'
    names = {
        1: family if style == 'Regular' else full,
        2: 'Bold' if style == 'Jali' else 'Regular',
        3: f'1.000;OWLS;{ps}',
        4: full,
        6: ps,
        7: 'Qayrawani is a trademark of its authors; derived under OFL from Noto Kufi Arabic.',
        8: 'Hamza (owlsfiles-ai)',
        9: 'Hamza (owlsfiles-ai)',
        10: ('Free Arabic font inspired by Qayrawani Kufi of the Maghrebi mushafs: '
             'upright stance, elongated ascenders, Maghrebi fa (dot below) and qaf '
             '(single dot above), hand-drawn triangular-headed meem. Derivative of '
             'Noto Kufi Arabic under SIL OFL 1.1; an initial derivative, not a '
             'facsimile, and not copied from any proprietary font.'),
        11: 'https://github.com/owlsfiles-ai/qayrawani-font',
        12: 'https://github.com/owlsfiles-ai/qayrawani-font',
        13: ('This Font Software is licensed under the SIL Open Font License, '
             'Version 1.1. This Font Software is distributed on an "AS IS" BASIS, '
             'WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or '
             'implied. See the SIL Open Font License for the specific language, '
             'permissions and limitations governing your use of this Font Software.'),
        14: 'https://openfontlicense.org',
        16: family,
        17: style,
        19: 'القيروان — م ف ق',
    }
    for nid, val in names.items():
        f['name'].setName(val, nid, 3, 1, 0x409)
        if all(ord(c) < 128 for c in val):
            f['name'].setName(val, nid, 1, 0, 0)
    f['name'].setName('القيرواني', 1, 3, 1, 0x401)
    f['name'].setName(f"القيرواني {cfg['ar']}", 4, 3, 1, 0x401)
    f['name'].setName(cfg['ar'], 17, 3, 1, 0x401)
    f['head'].fontRevision = 1.0

    ttf = os.path.join(OUT, f'{ps}.ttf')
    f.save(ttf)
    f.flavor = 'woff2'
    woff2 = os.path.join(OUT, f'{ps}.woff2')
    f.save(woff2)
    print('saved', ttf, os.path.getsize(ttf), '|', woff2, os.path.getsize(woff2))


if __name__ == '__main__':
    for style, cfg in STYLES.items():
        build(style, cfg)
