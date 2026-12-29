#!/usr/bin/env python3
"""Replay the conditional Gaussian example with deterministic Phi_K*=1."""
from pathlib import Path
import json
import numpy as np

rng=np.random.default_rng(2026122924)
N=256
K=N//4
samples=12000
values=[]
for off in range(0,samples,64):
    coeff=np.zeros((min(64,samples-off),N),complex)
    coeff[:,0]=1
    for j in range(K,N-1):
        alpha=np.sqrt(-np.expm1(np.log(rng.random(coeff.shape[0]))/(j+1)))
        alpha=alpha*np.exp(2j*np.pi*rng.random(coeff.shape[0]))
        coeff[:,1:j+2]-=alpha[:,None]*np.conj(coeff[:,:j+1][:,::-1]).copy()
    values.append(coeff[:,N//2]*np.sqrt(K+2))
z=np.concatenate(values)
x=np.sqrt(2)*z.real
out=dict(N=N,K=K,samples=samples,seed=2026122924,prefix='Phi_K*=1',
         abs_square_mean=float(np.mean(abs(z)**2)),
         abs_fourth_mean=float(np.mean(abs(z)**4)),
         real_characteristic_at_1=float(np.mean(np.cos(x))),
         standard_error=float(np.std(np.cos(x),ddof=1)/np.sqrt(samples)),
         gaussian_target=float(np.exp(-.5)))
print(json.dumps(out,indent=2))
here=Path(__file__).resolve().parent
logdir=here.parent/'replay_logs' if (here.parent/'replay_logs').is_dir() else here
(logdir/'flat_prefix_replay.json').write_text(json.dumps(out,indent=2)+'\n')
