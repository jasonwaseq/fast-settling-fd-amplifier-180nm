"""Shared schemdraw helpers for the amplifier schematics."""
import schemdraw, schemdraw.elements as elm
schemdraw.config(fontsize=11, lw=1.3)
FS = 9.5
def txt(d, xy, s, ha='left', va='center', fs=FS, color='black'):
    d.add(elm.Label().at(xy).label(s, halign=ha, valign=va, fontsize=fs, color=color))
def W(d, a, b):
    d.add(elm.Line().at(a).to(b))
def dot(d, xy):
    d.add(elm.Dot().at(xy))
def fet(d, kind, x, ytop, side, name, size, ann='opp'):
    """Place an N/P FET with its top terminal at (x, ytop). side='L' puts the gate on the left."""
    e = elm.NFet() if kind == 'n' else elm.PFet()
    if side == 'L':
        e = e.reverse()
    e = e.theta(0).at((x, ytop)).anchor('drain' if kind == 'n' else 'source'); d.add(e)
    ym = ytop - 0.75
    if ann == 'opp':
        if side == 'L':
            txt(d, (x+0.25, ym+0.22), name, fs=10); txt(d, (x+0.25, ym-0.25), size, color='#555', fs=8.5)
        else:
            txt(d, (x-0.25, ym+0.22), name, 'right', fs=10); txt(d, (x-0.25, ym-0.25), size, 'right', color='#555', fs=8.5)
    return e
def glabel(d, e, net, side):
    g = e.absanchors['gate']
    if side == 'L':
        W(d, g, (g[0]-0.4, g[1])); txt(d, (g[0]-0.45, g[1]), net, 'right', color='#1a5fa8', fs=10)
    else:
        W(d, g, (g[0]+0.4, g[1])); txt(d, (g[0]+0.45, g[1]), net, 'left', color='#1a5fa8', fs=10)
def nl(d, xy, net, ha='left'):
    txt(d, xy, net, ha, color='#1a5fa8', fs=10)
