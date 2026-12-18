"""Closed-loop testbench (matches netlist/amplifier.scs): gain = C1/C3 = 4, fully differential."""
from sch import *
with schemdraw.Drawing(show=False) as d:
    d.config(fontsize=10)
    bx0, bx1, by0, by1 = 8.0, 12.0, 2.2, 9.8          # fdamp block
    for a, b in [((bx0, by0), (bx1, by0)), ((bx1, by0), (bx1, by1)), ((bx1, by1), (bx0, by1)), ((bx0, by1), (bx0, by0))]:
        W(d, a, b)
    txt(d, (10, 6.4), 'fdamp', 'center', fs=11); txt(d, (10, 5.6), '(op-amp core\n+ bias network)', 'center', fs=8.5, color='#555')
    W(d, (10, by1), (10, 10.4)); txt(d, (10.15, 10.4), 'vdd = 1.8 V', fs=9)
    W(d, (10, by0), (10, 1.6)); d.add(elm.Ground().at((10, 1.6)))
    for (y, side, n, vin, step, cpi, ci, cf, rf, cpo, cl) in [
            (9.0, +1, '1', 'Vin1', '0.9 → 1.1 V', 'Cp1', 'C1', 'C3', 'R1', 'Cp3', 'CL1'),
            (3.0, -1, '2', 'Vin2', '0.9 → 0.7 V', 'Cp2', 'C2', 'C4', 'R2', 'Cp4', 'CL2')]:
        txt(d, (bx0+0.15, y), 'in'+n, fs=9); txt(d, (bx1-0.15, y), 'out'+n, 'right', fs=9)
        yg = y - 2.4
        d.add(elm.SourceV().up().at((0, yg)).to((0, y))); d.add(elm.Ground().at((0, yg)))
        txt(d, (-0.6, y-1.2), f'{vin}\n{step}\nat 5 ns', 'right', fs=8.5)
        W(d, (0, y), (1.8, y)); dot(d, (1.8, y))
        d.add(elm.Capacitor().down().at((1.8, y)).to((1.8, yg)).label(f'{cpi}\n120 fF', loc='bottom', fontsize=8.5)); d.add(elm.Ground().at((1.8, yg)))
        d.add(elm.Capacitor().right().at((1.8, y)).to((5.0, y)).label(f'{ci}  1.2 pF', loc='top', fontsize=9))
        W(d, (5.0, y), (bx0, y)); dot(d, (6.0, y))
        yf = y + 2.5*side; yr = y + 3.8*side
        W(d, (6.0, y), (6.0, yf)); W(d, (6.0, yf), (6.8, yf))
        d.add(elm.Capacitor().right().at((6.8, yf)).to((13.2, yf)).label(f'{cf}  300 fF', loc='top' if side > 0 else 'bottom', fontsize=9))
        W(d, (6.8, yf), (6.8, yr)); d.add(elm.Resistor().right().at((6.8, yr)).to((13.2, yr)).label(f'{rf}  1 GΩ', loc='top' if side > 0 else 'bottom', fontsize=9))
        W(d, (13.2, yr), (13.2, yf)); W(d, (13.2, yf), (14.0, yf)); W(d, (14.0, yf), (14.0, y))
        W(d, (bx1, y), (17.6, y)); dot(d, (14.0, y)); dot(d, (16.0, y))
        txt(d, (14.2, y+0.35), 'out'+n, color='#b03a2e', fs=10.5)
        for x, nm, val in [(16.0, cpo, '30 fF'), (17.6, cl, '3 pF')]:
            d.add(elm.Capacitor().down().at((x, y)).to((x, y-2.0)).label(f'{nm}\n{val}', loc='bottom', fontsize=8.5)); d.add(elm.Ground().at((x, y-2.0)))
    txt(d, (8.5, -2.0), 'Gain = C1/C3 = 4: a 0.4 V differential input step gives a 1.6 V differential output step.\nInitial conditions: out1 = 1.31 V, out2 = 0.51 V, in1 = in2 = 0.91 V (output starts at +0.8 V).', 'center', color='#555', fs=8.5)
    d.save('../testbench.png', transparent=False, dpi=160)
