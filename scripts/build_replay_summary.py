#!/usr/bin/env python3
"""Build tables and figures from the independently saved Monte Carlo output."""
from pathlib import Path
import json
import re
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
if ROOT.name == 'scripts':
    ROOT = ROOT.parent
OUT = ROOT if (ROOT / 'sections').is_dir() else ROOT / 'package'
LOGS = ROOT / 'replay_logs'
cue = json.loads((LOGS / 'cue_N4096.json').read_text())
gauss = json.loads((LOGS / 'gaussian_N256.json').read_text())
pure = json.loads((LOGS / 'pure_chaos_K65536_extended.json').read_text())
heats = np.array(cue['heats'])
rows = []
for i, h in enumerate(heats):
    rows.append(f"{h:.1f} & {cue['scaled_counts']['mean'][i]:.5f} & {cue['scaled_counts']['se'][i]:.5f} & {cue['scaled_model']['mean'][i]:.5f} & {gauss['scaled_counts']['mean'][i]:.5f} & {gauss['scaled_counts']['se'][i]:.5f} \\")
(OUT / 'sections' / 'cue_table.tex').write_text('\n'.join(r + '\\' for r in rows) + '\n')
prows = []
for w, m, e in zip(pure['widths_in_cutoff_units'], pure['mean'], pure['standard_error_across_samples']):
    prows.append(f"{w:g} & {m[0]:.5f} & {e[0]:.5f} & {m[2]:.5f} \\")
(OUT / 'sections' / 'pure_table.tex').write_text('\n'.join(r + '\\' for r in prows) + '\n')

section = OUT / 'sections' / 'numerics.tex'
if section.exists():
    content = section.read_text()
    for name in ['cue', 'pure']:
        body = (OUT / 'sections' / f'{name}_table.tex').read_text().rstrip()
        marker = name.upper()
        pattern = rf'% BEGIN {marker} TABLE.*?% END {marker} TABLE'
        replacement = f'% BEGIN {marker} TABLE\n{body}\n% END {marker} TABLE'
        content = re.sub(pattern, lambda match: replacement, content, flags=re.S)
    section.write_text(content)

plt.rcParams.update({'font.size': 12, 'axes.spines.top': False, 'axes.spines.right': False})
fig, ax = plt.subplots(1, 2, figsize=(8.0, 4.6), constrained_layout=True)
ax[0].errorbar(heats, cue['scaled_counts']['mean'], yerr=cue['scaled_counts']['se'], fmt='o', capsize=3, color='#1c5685', label='CUE, N = 4096 (260 draws)')
ax[0].plot(heats, cue['scaled_model']['mean'], color='#c15b23', marker='s', markersize=4, label='Conditional-noise prediction')
ax[0].errorbar(heats, gauss['scaled_counts']['mean'], yerr=gauss['scaled_counts']['se'], fmt='^', capsize=3, color='#567b44', label='Gaussian control (1600 draws)')
ax[0].axhline(1, color='grey', linewidth=.8, linestyle=':')
ax[0].set_xscale('log', base=2)
ax[0].set_xlabel(r'Heat parameter $\kappa$')
ax[0].set_ylabel(r'Scaled count $\sqrt{\kappa}\,\mathbb{E}R_N/N$')
ax[0].set_title('Finite matrix replay')
ax[0].legend(fontsize=9.5, loc='upper right')
pm = np.array(pure['mean']); pe = np.array(pure['standard_error_across_samples'])
ax[1].errorbar(pure['widths_in_cutoff_units'], pm[:, 0], yerr=pe[:, 0], fmt='o-', capsize=3, color='#69458b')
ax[1].set_xscale('log', base=2)
ax[1].set_xlabel(r'Window width in cutoff units, $Ks$')
ax[1].set_ylabel(r'Model Rice coefficient')
ax[1].set_title('Fourier chaos\nK = 65536, 32 fields')
for a in ax: a.grid(axis='y', alpha=.2)
fig.savefig(OUT / 'figures' / 'large_heat_replay.pdf')
fig.savefig(OUT / 'figures' / 'large_heat_replay.png', dpi=180)
summary = {
    'CUE': {name: json.loads((LOGS / f'{name}.json').read_text()) for name in ['cue_N256', 'cue_N1024', 'cue_N4096']},
    'gaussian_control': gauss,
    'pure_chaos': pure,
    'initial_pure_chaos_failure': 'The first double-precision FFT run stopped at sample 30 on a negative weighted variance. No output from that failed run was used. Replaying the same seed with extended-precision FFT completed; max spatial mean-V residual was 1.205e-8.',
    'interpretation': 'Sampling errors are across independent matrices or fields. Heats within one sample are correlated. These are finite-size measurements, not a proof of the CUE limit or an enclosure of c_crit.'
}
(OUT / 'replay_logs' / 'replay_summary.json').write_text(json.dumps(summary, indent=2) + '\n')
print(json.dumps({'cue_samples': 1960, 'gaussian_samples': 1600, 'chaos_samples': 32, 'figure': 'figures/large_heat_replay.pdf'}))
