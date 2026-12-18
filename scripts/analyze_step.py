"""Measure gain error and 1% settling time from the exported step waveform, and draw the result plots.

Usage:  python analyze_step.py [../results/step_waveform.csv]

The CSV is an ADE Explorer export with columns "Vod X, Vod Y, Vocm X, Vocm Y, out1w X, out1w Y, out2w X, out2w Y".
Vod = Vout1 - Vout2.  The input steps at T_STEP; the output starts near +0.8 V and ends near -0.8 V.
"""
import sys, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt

T_STEP = 5e-9          # input step time (s)
T_FINAL = 55e-9        # time used as the settled value VF
IDEAL_STEP = 1.6       # ideal output change (V): gain 4 x 0.4 V differential input

path = sys.argv[1] if len(sys.argv) > 1 else '../results/step_waveform.csv'
d = np.genfromtxt(path, delimiter=',', names=True)
t, v = d['Vod_X'], d['Vod_Y']

V0 = np.interp(T_STEP - 0.1e-9, t, v)        # output just before the step
VF = np.interp(T_FINAL, t, v)                # settled output
band = 0.01 * abs(VF)                        # +/-1% of the final value
gain_err = 100 * (IDEAL_STEP - (V0 - VF)) / IDEAL_STEP

after = t > T_STEP
outside = np.where(after & (np.abs(v - VF) > band))[0]
i = outside[-1]                               # last sample outside the band
e0, e1 = abs(v[i] - VF), abs(v[i+1] - VF)
t_cross = t[i] + (e0 - band) / (e0 - e1) * (t[i+1] - t[i])   # interpolate the exit
ts = t_cross - T_STEP

print(f'V0 = {V0*1e3:.1f} mV   VF = {VF*1e3:.1f} mV   change = {(V0-VF):.4f} V')
print(f'gain error      = {gain_err:.2f} %')
print(f'1% settling     = {ts*1e9:.2f} ns  (band +/-{band*1e3:.2f} mV around VF)')

B, G = '#2a78d6', '#6b6a64'
plt.rcParams.update({'font.size': 9.5, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True,
                     'grid.color': '#e4e3dd', 'grid.linewidth': 0.6, 'axes.edgecolor': '#9a998f', 'lines.linewidth': 1.8,
                     'savefig.dpi': 200})
tn = (t - T_STEP) * 1e9; tsn = ts * 1e9
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.9))
a1.plot(tn, v*1e3, color=B); a1.axvline(0, color=G, lw=0.8, ls=':'); a1.axvline(tsn, color=G, lw=0.8, ls='--')
a1.set_xlim(-3, 30); a1.set_xlabel('time after step (ns)'); a1.set_ylabel('V$_{out1}$ − V$_{out2}$ (mV)')
a1.text(12, 700, f'V$_0$ = {V0*1e3:.1f} mV\nV$_F$ = {VF*1e3:.1f} mV\ngain error = {gain_err:.2f}%', fontsize=8.5, va='top')
a1.text(tsn+0.6, -300, f't$_s$ = {tsn:.2f} ns', fontsize=8.5); a1.set_title('(a) full-scale step', fontsize=9.5, loc='left')
a2.axhspan((VF-band)*1e3, (VF+band)*1e3, color=B, alpha=0.08, lw=0)
for s in (1, -1): a2.axhline((VF+s*band)*1e3, color=B, lw=0.7, ls='--', alpha=0.7)
a2.axhline(VF*1e3, color=G, lw=0.7); a2.plot(tn, v*1e3, color=B)
a2.axvline(tsn, color=G, lw=0.8, ls='--'); a2.text(tsn+0.4, (VF+band)*1e3+8, f't$_s$ = {tsn:.2f} ns', fontsize=8.5)
a2.text(15, (VF-band)*1e3-5, f'±1% band (±{band*1e3:.2f} mV)', fontsize=8.5)
a2.set_ylim((VF-0.03)*1e3, (VF+0.045)*1e3); a2.set_xlim(0, 30); a2.set_xlabel('time after step (ns)')
a2.set_title('(b) settling into the ±1% band', fontsize=9.5, loc='left')
fig.tight_layout(); fig.savefig('../results/step_response.png')

# single-ended outputs and output CM
fig, ax = plt.subplots(figsize=(6.4, 2.8))
for k, c, lab in [('out1w', B, 'V$_{out1}$'), ('out2w', '#eb6834', 'V$_{out2}$'), ('Vocm', '#1baf7a', 'output CM')]:
    ax.plot((d[k+'_X']-T_STEP)*1e9, d[k+'_Y'], color=c, label=lab)
ax.set_xlim(-3, 45); ax.set_xlabel('time after step (ns)'); ax.set_ylabel('V')
ax.legend(fontsize=8, frameon=False, ncol=3, loc='center', bbox_to_anchor=(0.62, 0.3))
fig.tight_layout(); fig.savefig('../results/single_ended_cm.png')
