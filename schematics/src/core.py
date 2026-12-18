"""Op-amp core: NMOS-input folded cascode with tail-triode CMFB (Ma, Mb)."""
from sch import *
with schemdraw.Drawing(show=False) as d:
    VDD = 15; G = 5.6
    xl, xr = 2.0, 22.0; x1i, x2i = 9.0, 15.0; xt = 12.0; xa, xb = 10.2, 13.8
    W(d, (0.4, VDD), (23.6, VDD)); txt(d, (0.3, VDD), 'vdd', 'right', fs=11)
    W(d, (0.4, G), (23.6, G)); txt(d, (0.3, G), 'vss', 'right', fs=11)
    for x, s in [(xl, 'L'), (xr, 'R')]:
        L = s == 'L'; tag = '1' if L else '2'
        M = fet(d, 'p', x, VDD, s, 'M3' if L else 'M4', '10u/0.36u ×54  (2.0 mA)'); glabel(d, M, 'vbp1', s)
        W(d, (x, VDD-1.5), (x, 13.0)); dot(d, (x, 13.0))
        M = fet(d, 'p', x, 13.0, s, 'M5' if L else 'M6', '10u/0.36u ×50  (0.6 mA)'); glabel(d, M, 'vbp2', s)
        W(d, (x, 11.5), (x, 11.0)); dot(d, (x, 11.0))
        M = fet(d, 'n', x, 11.0, s, 'M7' if L else 'M8', '10u/0.36u ×24  (0.6 mA)'); glabel(d, M, 'vbn2', s)
        W(d, (x, 9.5), (x, 9.0)); dot(d, (x, 9.0))
        M = fet(d, 'n', x, 9.0, s, 'M9' if L else 'M10', '10u/0.5u ×24  (0.6 mA)'); glabel(d, M, 'vbn1', s)
        W(d, (x, 7.5), (x, G))
        nl(d, (x+(0.15 if L else -0.15), 13.25), 'x'+tag, 'left' if L else 'right')
        nl(d, (x-(0.15 if L else -0.15), 9.28), 'y'+tag, 'right' if L else 'left')
        xo = x+(1.5 if L else -1.5); W(d, (x, 11.0), (xo, 11.0)); d.add(elm.Dot(open=True).at((xo, 11.0)))
        txt(d, (xo+(0.15 if L else -0.15), 11.0), 'out'+tag, 'left' if L else 'right', fs=11, color='#b03a2e')
    M1 = fet(d, 'n', x1i, 12.4, 'L', 'M1 (1.4 mA)', '10u/0.18u ×16'); glabel(d, M1, 'in1', 'L')
    M2 = fet(d, 'n', x2i, 12.4, 'R', 'M2 (1.4 mA)', '10u/0.18u ×16'); glabel(d, M2, 'in2', 'R')
    W(d, (x1i, 12.4), (x1i, 13.0)); W(d, (x1i, 13.0), (xl, 13.0))
    W(d, (x2i, 12.4), (x2i, 13.0)); W(d, (x2i, 13.0), (xr, 13.0))
    W(d, (x1i, 10.9), (x1i, 10.4)); W(d, (x2i, 10.9), (x2i, 10.4)); W(d, (x1i, 10.4), (x2i, 10.4)); dot(d, (xt, 10.4))
    nl(d, (xt+0.15, 10.62), 'tail')
    M11 = fet(d, 'n', xt, 10.4, 'L', 'M11 (tail, 2.8 mA)', '10u/0.36u ×84'); glabel(d, M11, 'vtail', 'L')
    W(d, (xt, 8.9), (xt, 8.4)); W(d, (xa, 8.4), (xb, 8.4)); dot(d, (xt, 8.4)); nl(d, (xt+0.15, 8.6), 'ncm')
    Ma = fet(d, 'n', xa, 8.4, 'L', '', '', ann=None); glabel(d, Ma, 'out1', 'L')
    Mb = fet(d, 'n', xb, 8.4, 'R', '', '', ann=None); glabel(d, Mb, 'out2', 'R')
    txt(d, (xa+0.2, 7.75), 'Ma', fs=10); txt(d, (xb-0.2, 7.75), 'Mb', 'right', fs=10)
    W(d, (xa, 6.9), (xa, G)); W(d, (xb, 6.9), (xb, G))
    txt(d, (xt, 5.05), 'Ma, Mb: nmosmvt2v 10u/0.36u ×3 (triode CMFB devices).   All others: nmos2v / pmos2v, bulk to vss / vdd.   W/L ×m', 'center', color='#555', fs=9)
    d.save('../core.png', transparent=False, dpi=170)
