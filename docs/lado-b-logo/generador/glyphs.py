from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import os
FD = os.path.join(os.path.dirname(__file__), "..", "fonts")
_cache = {}
def font(name):
    if name not in _cache:
        t = TTFont(os.path.join(FD, name))
        _cache[name] = (t, t.getGlyphSet(), t.getBestCmap(), t["OS/2"].sCapHeight)
    return _cache[name]

def kern_pairs(t):
    # simple GPOS pair kerning (format 1 only), best-effort
    pairs = {}
    if "GPOS" not in t: return pairs
    gpos = t["GPOS"].table
    for li in gpos.LookupList.Lookup:
        for st in li.SubTable:
            if li.LookupType == 9: st = st.ExtSubTable
            if getattr(st, "LookupType", li.LookupType) != 2: continue
            if st.Format == 1:
                cov = st.Coverage.glyphs
                for i, ps in enumerate(st.PairSet):
                    for pvr in ps.PairValueRecord:
                        v = pvr.Value1.XAdvance if pvr.Value1 and hasattr(pvr.Value1, "XAdvance") else 0
                        if v: pairs[(cov[i], pvr.SecondGlyph)] = v
            elif st.Format == 2:
                cov = st.Coverage.glyphs
                c1 = st.ClassDef1.classDefs; c2 = st.ClassDef2.classDefs
                for g1 in cov:
                    k1 = c1.get(g1, 0)
                    rec = st.Class1Record[k1]
                    for g2, k2 in list(c2.items()):
                        v = rec.Class2Record[k2].Value1
                        xa = getattr(v, "XAdvance", 0) if v else 0
                        if xa and (g1, g2) not in pairs: pairs[(g1, g2)] = xa
    return pairs
_kc = {}
def text_path(fname, s, cap=120, x0=0, track=0):
    """Return (d, width). Baseline at y=cap, cap top at y=0. track in font units."""
    t, gs, cmap, caph = font(fname)
    if fname not in _kc: _kc[fname] = kern_pairs(t)
    kp = _kc[fname]
    sc = cap / caph
    pen = SVGPathPen(gs, ntos=lambda v: ("%.2f" % v).rstrip("0").rstrip("."))
    x = 0; prev = None
    for ch in s:
        g = cmap[ord(ch)]
        if prev: x += kp.get((prev, g), 0)
        tp = TransformPen(pen, (sc, 0, 0, -sc, x0 + x * sc, cap))
        gs[g].draw(tp)
        x += gs[g].width + track
        prev = g
    return pen.getCommands(), (x - track) * sc

def glyph_bounds(fname, ch, cap=120):
    t, gs, cmap, caph = font(fname)
    sc = cap/caph
    bp = BoundsPen(gs); gs[cmap[ord(ch)]].draw(bp)
    xmin, ymin, xmax, ymax = bp.bounds
    return xmin*sc, cap - ymax*sc, xmax*sc, cap - ymin*sc

def ink_bounds(fname, s, cap=120, track=0):
    """left side bearing of first glyph and right extent of ink."""
    d, w = text_path(fname, s, cap, 0, track)
    t, gs, cmap, caph = font(fname); sc = cap/caph
    bp = BoundsPen(gs); gs[cmap[ord(s[0])]].draw(bp); lsb = bp.bounds[0]*sc
    bp = BoundsPen(gs); gs[cmap[ord(s[-1])]].draw(bp); rsb = (gs[cmap[ord(s[-1])]].width - bp.bounds[2])*sc
    return lsb, w - rsb
