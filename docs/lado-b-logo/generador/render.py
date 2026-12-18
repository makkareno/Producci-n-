import marks as M
def vbs(vb): return " ".join(f"{v:.2f}" for v in vb)
def svg(vb, body, h=None, w=None, label="Lado B"):
    size = f' height="{h}"' if h else (f' width="{w}"' if w else "")
    return (f'<svg viewBox="{vbs(vb)}"{size} role="img" aria-label="{label}" '
            f'style="display: block; overflow: visible">{body}</svg>')

# Ruta 1
def r1_word(ink, red, h=None, w=None, word="LADO"):
    L = M.lockup1(word)
    return svg(L["vb"], f'<path d="{L["word"]}" fill="{ink}"></path><path d="{L["b"]}" fill="{red}"></path>', h, w)
def r1_mono(red, h=None, w=None, hubs=True):
    return svg((0, 0, M.B1_W, 120), f'<path d="{M.b_cassette(0, hubs)}" fill="{red}"></path>', h, w, "B")

# Ruta 2
def _r2_b(uid, bd, box, cutx, red, vb, outline=2.4):
    L, T, R, B = box
    big = 1000
    return (f'<clipPath id="{uid}i"><rect x="{L-big}" y="{T-big}" width="{R-L+big}" height="{B-T+2*big}"></rect></clipPath>'
            f'<clipPath id="{uid}o"><rect x="{R}" y="{T-big}" width="{big}" height="{B-T+2*big}"></rect></clipPath>'
            f'<path d="{bd}" fill="{red}" clip-path="url(#{uid}i)"></path>'
            f'<path d="{bd}" fill="none" stroke="{red}" stroke-width="{outline}" clip-path="url(#{uid}o)"></path>')
def r2_word(uid, ink, red, h=None, w=None, word="LADO"):
    L = M.lockup2(word)
    body = f'<path d="{L["word"]}" fill="{ink}"></path><path d="{L["frame"]}" fill="{ink}"></path>' + _r2_b(uid, L["b"], L["box"], L["cutx"], red, L["vb"])
    return svg(L["vb"], body, h, w)
def r2_mono(uid, ink, red, h=None, w=None, outline=3):
    m = M.mono2()
    body = f'<path d="{m["frame"]}" fill="{ink}"></path>' + _r2_b(uid, m["b"], m["box"], m["cutx"], red, m["vb"], outline)
    return svg(m["vb"], body, h, w, "B")

# Ruta 3
def _r3_b(uid, bd, bx, top, bottom):
    s0 = M.SPLIT - M.GAP / 2; s1 = M.SPLIT + M.GAP / 2
    return (f'<clipPath id="{uid}t"><rect x="-1000" y="-1000" width="4000" height="{1000+s0}"></rect></clipPath>'
            f'<clipPath id="{uid}b"><rect x="-1000" y="{s1}" width="4000" height="1000"></rect></clipPath>'
            f'<g transform="rotate({M.ANG} {bx:.2f} {s0:.2f})"><path d="{bd}" fill="{top}" clip-path="url(#{uid}t)"></path></g>'
            f'<path d="{bd}" fill="{bottom}" clip-path="url(#{uid}b)"></path>')
def r3_word(uid, ink, top, bottom, h=None, w=None, word="LADO"):
    L = M.lockup3(word)
    body = f'<path d="{L["word"]}" fill="{ink}"></path>' + _r3_b(uid, L["b"], L["bx"], top, bottom)
    return svg(L["vb"], body, h, w)
def r3_mono(uid, top, bottom, h=None, w=None):
    m = M.mono3()
    return svg(m["vb"], _r3_b(uid, m["b"], 0, top, bottom), h, w, "B")

def r2_mono_solid(ink, red, h=None, w=None):
    m = M.mono2()
    return svg(m["vb"], f'<path d="{m["frame"]}" fill="{ink}"></path><path d="{m["b"]}" fill="{red}"></path>', h, w, "B")
