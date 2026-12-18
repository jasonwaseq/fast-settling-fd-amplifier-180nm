"""Bias network: one ideal 50 uA reference sets every current."""
from sch import *
with schemdraw.Drawing(show=False) as d:
    VDD = 15; G = 6.0
    W(d, (0.5, VDD), (38.5, VDD)); txt(d, (0.4, VDD), 'vdd', 'right', fs=11)
    W(d, (0.5, G), (38.5, G)); txt(d, (0.4, G), 'vss', 'right', fs=11)
    def tie(x, yg, ynode):  # diode connection: gate tied to a node on the drain side
        W(d, (x+1.37, yg), (x+1.9, yg)); W(d, (x+1.9, yg), (x+1.9, ynode)); W(d, (x, ynode), (x+1.9, ynode)); dot(d, (x, ynode))
    x = 3
    d.add(elm.SourceI().theta(0).at((x, VDD)).down().to((x, 12.6)).label('I0\n50 µA (ideal)', loc='bottom', fontsize=10))
    d.add(elm.Resistor().theta(0).at((x, 12.6)).down().to((x, 10.6)).label('RB1\n6 kΩ', loc='bottom', fontsize=10))
    fet(d, 'n', x, 10.6, 'R', 'MB1', '10u/0.5u ×2'); tie(x, 9.85, 12.6); nl(d, (x-0.15, 12.85), 'vbn1', 'right')
    W(d, (x, 9.1), (x, G)); nl(d, (x-0.15, 10.85), 'nr1', 'right'); txt(d, (x+0.2, 6.5), '50 µA', fs=9, color='#555')
    x = 9
    fet(d, 'p', x, VDD, 'R', 'MB3', '10u/0.36u ×3'); dot(d, (x, 13.5)); nl(d, (x-0.15, 13.3), 'nr2', 'right')
    d.add(elm.Resistor().theta(0).at((x, 13.5)).down().to((x, 11.6)).label('RB2\n3.4 kΩ', loc='bottom', fontsize=10))
    tie(x, 14.25, 11.6); nl(d, (x-0.15, 11.35), 'vbp1', 'right')
    W(d, (x, 11.6), (x, 10.6)); e = fet(d, 'n', x, 10.6, 'R', 'MB2', '10u/0.5u ×4'); glabel(d, e, 'vbn1', 'R'); W(d, (x, 9.1), (x, G))
    txt(d, (x+0.2, 6.5), '111 µA', fs=9, color='#555')
    x = 15
    e = fet(d, 'p', x, VDD, 'R', 'MB5', '10u/0.36u ×1'); glabel(d, e, 'vbp1', 'R'); W(d, (x, 13.5), (x, 10.6))
    fet(d, 'n', x, 10.6, 'R', 'MB6', '1.6u/1u ×1'); tie(x, 9.85, 11.2); nl(d, (x-0.15, 11.45), 'vbn2', 'right'); W(d, (x, 9.1), (x, G))
    txt(d, (x+0.2, 6.5), '40 µA', fs=9, color='#555')
    x = 21
    fet(d, 'p', x, VDD, 'R', 'MB8', '3.5u/1u ×1'); tie(x, 14.25, 13.0); nl(d, (x-0.15, 12.75), 'vbp2', 'right'); W(d, (x, 13.5), (x, 10.6))
    e = fet(d, 'n', x, 10.6, 'R', 'MB7', '10u/0.5u ×1'); glabel(d, e, 'vbn1', 'R'); W(d, (x, 9.1), (x, G))
    txt(d, (x+0.2, 6.5), '27 µA', fs=9, color='#555')
    x = 27
    e = fet(d, 'p', x, VDD, 'R', 'MB4', '10u/0.36u ×3'); glabel(d, e, 'vbp1', 'R'); W(d, (x, 13.5), (x, 12.2))
    fet(d, 'n', x, 12.2, 'R', 'M12', '10u/0.36u ×3'); tie(x, 11.45, 12.6); nl(d, (x-0.15, 12.85), 'vtail', 'right')
    W(d, (x, 10.7), (x, 10.0)); dot(d, (x, 10.0)); nl(d, (x-0.15, 10.25), 'ncmr', 'right')
    x2 = x+4.5; W(d, (x, 10.0), (x2, 10.0))
    a = fet(d, 'n', x, 10.0, 'L', '', '', ann=None); glabel(d, a, 'vcm', 'L')
    b = fet(d, 'n', x2, 10.0, 'R', '', '', ann=None); glabel(d, b, 'vcm', 'R')
    txt(d, (x+0.2, 9.25), 'Mar', fs=10); txt(d, (x2-0.2, 9.25), 'Mbr', 'right', fs=10)
    W(d, (x, 8.5), (x, G)); W(d, (x2, 8.5), (x2, G))
    txt(d, (x+2.25, 7.6), 'mvt 1.45u/0.36u ×1 each', 'center', fs=8.5, color='#555'); txt(d, (x+2.25, 6.5), '123 µA', 'center', fs=9, color='#555')
    x = 37
    d.add(elm.Resistor().theta(0).at((x, VDD)).down().to((x, 10.5)).label('RCM1\n40 kΩ', loc='bottom', fontsize=10))
    dot(d, (x, 10.5)); nl(d, (x-0.15, 10.75), 'vcm (0.9 V)', 'right')
    d.add(elm.Resistor().theta(0).at((x, 10.5)).down().to((x, G)).label('RCM2\n40 kΩ', loc='bottom', fontsize=10))
    d.save('../bias.png', transparent=False, dpi=160)
