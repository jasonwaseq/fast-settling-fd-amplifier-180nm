# Fast-Settling Fully Differential Folded-Cascode Amplifier (180 nm CMOS)

A gain-of-4 capacitive-feedback amplifier built around an NMOS-input folded-cascode op amp with tail-triode common-mode feedback, designed and simulated in **TSMC 180 nm CMOS** at 1.8 V.

**Objective:** minimize the 1% large-signal settling time of a full-scale 1.6 V differential step within an 8 mW power budget.
**Result:** **6.18 ns** settling, **0.48 %** gain error, **7.91 mW**.

![Step response](results/step_response.png)

## Requirements and results

| Metric | Requirement | Result |
|---|---|---|
| Power | ≤ 8 mW | **7.91 mW** |
| Closed-loop gain | 4 (C1/C3) | 4 (1.2 pF / 0.3 pF) |
| Gain error, full-scale step | < 2 % | **0.48 %** |
| Differential output swing | 1.6 Vpp | +0.797 V → −0.795 V |
| 1% large-signal settling | minimize | **6.18 ns** |
| Load | 3 pF per side | 3 pF + 0.03 pF parasitic |
| Capacitor bottom-plate parasitics | 10 % of each capacitor | modeled |
| On-chip resistance | ≤ 100 kΩ | 89.4 kΩ |
| Bias reference | single current reference | 50 µA, all other currents mirrored |

## Architecture

![Op-amp core](schematics/core.png)

- **Single-stage folded cascode.** It reaches A0 ≈ 10³ with one dominant pole at the output, so the 3 pF load compensates the loop by itself. The folding-node pole sits far above the ~100 MHz loop crossover.
- **NMOS input pair** (M1/M2, 1.4 mA each) running at gm/ID ≈ 18 V⁻¹: gm1 = 21.2 mS.
- **Tail-triode CMFB.** Ma/Mb sit in triode under the tail with their gates on the outputs, so the tail current tracks the output common mode. A scaled replica (M12, Mar/Mbr, gates at vcm = 0.9 V) sets the tail gate so the output CM lands at 0.9 V. Ma/Mb are low-Vt devices so they stay on when an output swings down to 0.5 V.
- **Bias from one reference.** A single 50 µA source sets every current through mirrors. Small series resistors (RB1, RB2) drop the reference drains so the mirror references run at the same V_DS as the large current sources they control.

![Bias network](schematics/bias.png)

## Hand analysis

With a first-order op-amp model, the closed-loop time constant is

τ = C_L,eff / (β · gm1),  β = C3 / (C1 + C3 + Cin)

Because C1 = 4·C3, β can never exceed 0.2. With C3 at the 0.3 pF minimum and Cin = 0.21 pF, β = 0.175, C_L,eff = 3.28 pF and τ ≈ 0.89 ns, so linear 1% settling takes 4.6τ ≈ 4.1 ns. The remaining ~2 ns of the 6.18 ns is slewing.

Gain error ≈ 1/(β·A0), so the 2 % limit needs A0 > 290. The measured 0.48 % corresponds to an effective large-signal A0 of about 1,200 over the full swing.

## Optimizing settling at fixed power

Power is set by the PMOS sources M3/M4 (2.0 mA each). The CMFB forces the tail current to I_SS = 2(2.0 mA − Ic), so shrinking the cascode-branch current Ic moves current into the input pair. That raises gm1 and cuts settling time. Below Ic ≈ 0.6 mA it stops working: the falling output can only sink Ic, so it slews too slowly and settling time climbs sharply.

![Settling-time sweep](results/settling_sweep.png)

| Step | Change | 1% settling |
|---|---|---|
| Start | I_SS = 2.0 mA, M1/M2 m = 8 | 9.85 ns |
| Input-pair width | m = 8 → 24 (gm 13.3 → 18.3 mS), flattens in weak inversion | 8.51 ns |
| Current split | Ic = 0.6 mA, I_SS = 2.8 mA, m = 16 | 6.16 ns |
| CM centering | replica width Wr = 1.45 µm (CM 0.914 V, 95 mV tail margin) | **6.18 ns** |

Every device is saturated with at least 95 mV of margin (|V_DS| − V_DS,sat). The sweep variables are still parameters in the netlist (`m1`, `m9`, `m11 = 120 − 1.5·m9`, `Wr`, `Wb6`, `Wb8`).

## Test setup

![Testbench](schematics/testbench.png)

The outputs start at +0.8 V differential (initial conditions). At 5 ns, Vin1 steps 0.9 → 1.1 V and Vin2 steps 0.9 → 0.7 V, a 0.4 V differential step that drives the full 1.6 V output swing. 1 GΩ resistors across C3/C4 set the DC input level (droop < 0.1 mV over the test). Spectre transient: 60 ns, conservative accuracy, 5 ps maximum step.

Settling time is the last time |Vod − VF| leaves a band of ±1 % of VF (±7.95 mV). `scripts/analyze_step.py` measures it from the exported waveform:

```
cd scripts
python analyze_step.py      # prints V0, VF, gain error, settling time; writes the plots
python plot_sweep.py        # redraws the current-split sweep
```

![Single-ended outputs and CM](results/single_ended_cm.png)

While the outputs slew, the output CM rises to 1.16 V, because the falling side can only sink 0.6 mA while the rising side gets 1.4 mA. It recovers within ~20 ns, and its coupling into the differential output stays inside the 1 % band.

## Repository layout

```
netlist/      amplifier.scs  — full Spectre netlist (op amp, bias, testbench); foundry model includes removed
schematics/   core.png, bias.png, testbench.png  (+ src/ scripts that draw them)
results/      step_waveform.csv (Spectre export), result plots
scripts/      analyze_step.py, plot_sweep.py, strip_pdk.py
```

## Notes

- The TSMC 180 nm PDK is under NDA and is **not** included. The netlist refers to its device models (`nch` = nmos2v, `pch` = pmos2v, `mench` = nmosmvt2v), so simulating it requires the PDK.
- `scripts/strip_pdk.py` produced `netlist/amplifier.scs` from the raw ADE netlist by removing the model includes and server paths.

Tools: Cadence Virtuoso, ADE Explorer, Spectre, Python (NumPy, Matplotlib, schemdraw).
