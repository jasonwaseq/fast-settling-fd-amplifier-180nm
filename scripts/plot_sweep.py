"""Settling-time sweep at fixed power (7.9 mW): cascode-branch current Ic vs input-pair size.

Each point is one transient run. Total M3/M4 current is fixed at 2.0 mA per side, so the CMFB
puts the rest into the tail: ISS = 2(2.0 mA - Ic).  Data typed in from the ADE parametric runs.
"""
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt

# input-pair multiplier m (10 um fingers) -> {NMOS sink multiplier m9: 1% settling time (ns)}
# Ic = 25 uA x m9
DATA = {32: {40: 8.545, 36: 7.82, 32: 7.18, 28: 6.756},
        24: {40: 8.513, 36: 7.772, 32: 7.081, 28: 6.529, 24: 6.493, 20: 7.743, 16: 10.59},
        16: {28: 6.495, 26: 6.202, 24: 6.157, 22: 6.562, 20: 7.37, 16: 10.22},
        12: {26: 6.323, 24: 6.116, 22: 6.452}}
plt.rcParams.update({'font.size': 9.5, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True,
                     'grid.color': '#e4e3dd', 'grid.linewidth': 0.6, 'axes.edgecolor': '#9a998f', 'lines.linewidth': 1.8,
                     'savefig.dpi': 200})
fig, ax = plt.subplots(figsize=(6.4, 3.0))
for m1, c in [(12, '#1baf7a'), (16, '#2a78d6'), (24, '#eb6834'), (32, '#8a5cc2')]:
    pts = sorted(DATA[m1].items())
    ax.plot([0.025*k for k, _ in pts], [ts for _, ts in pts], color=c, marker='o', ms=4.5, label=f'M1,M2: {m1}×10 µm')
ax.annotate('chosen: I$_c$ = 0.6 mA, I$_{SS}$ = 2.8 mA', (0.6, 6.157), xytext=(0.66, 9.3), fontsize=8.5,
            arrowprops=dict(arrowstyle='-', color='#777', lw=0.7))
ax.set_xlabel('cascode-branch current I$_c$ (mA)   [I$_{SS}$ = 2(2.0 mA − I$_c$)]'); ax.set_ylabel('1% settling time (ns)')
ax.legend(fontsize=8, frameon=False, loc='upper center', ncol=2); ax.set_ylim(5.5, 11)
fig.tight_layout(); fig.savefig('../results/settling_sweep.png')
