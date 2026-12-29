#!/usr/bin/env python3
"""Independent replay of the exact normalisations and middle-coefficient law.

The simulation is a finite-size check, not a proof of an asymptotic theorem.
Run from any directory; output is written to the package replay_logs directory
when present, otherwise beside this script.
"""
from pathlib import Path
import argparse
import json
import math
import time
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma

ROOT = Path(__file__).resolve().parent

def analytic_checks():
    entropy = []
    for j in [0, 1, 3, 20, 100]:
        numerical = quad(lambda u: (j+1)*(1-u)**j *
                         (math.log((j+1)/(j+2)) + j*math.log1p(-u)+(j+2)*u),
                         0, 1, epsabs=2e-12)[0]
        exact = 1/(j+1)-math.log1p(1/(j+1))
        entropy.append(dict(j=j, numerical=numerical, exact=exact,
                            error=abs(numerical-exact)))
    ratios = []
    for drift, sigma in [(0.,1.),(.25,1.),(-1.,.5),(2.,.1)]:
        split = -drift/sigma
        fn = lambda x: abs(drift+sigma*x)/(2*(1+x*x)**1.5)
        numerical = quad(fn, -np.inf, split, epsabs=1e-11)[0]
        numerical += quad(fn, split, np.inf, epsabs=1e-11)[0]
        exact = math.hypot(drift,sigma)
        ratios.append(dict(drift=drift,sigma=sigma,numerical=numerical,
                           exact=exact,error=abs(numerical-exact)))
    moments=[]
    for p in [1.25,1.5,1.75]:
        numerical=quad(lambda x: x**p/(1+x*x)**1.5,0,np.inf,epsabs=1e-10)[0]
        exact=gamma((p+1)/2)*gamma(1-p/2)/math.sqrt(math.pi)
        moments.append(dict(p=p,numerical=numerical,exact=float(exact),
                            error=abs(numerical-exact)))
    assert max(x['error'] for x in entropy)<1e-10
    assert max(x['error'] for x in ratios)<1e-9
    assert max(x['error'] for x in moments)<1e-7
    return dict(entropy=entropy,gaussian_ratio=ratios,ratio_moments=moments)

def simulate(N, samples, seed):
    rng=np.random.default_rng(seed)
    K=N//4
    earlier=N//8
    chunks=[]
    for start in range(0,samples,64):
        count=min(64,samples-start)
        coeff=np.zeros((count,N),dtype=np.complex128)
        coeff[:,0]=1
        masses={}
        for j in range(N-1):
            radius=np.sqrt(-np.expm1(np.log(rng.random(count))/(j+1)))
            alpha=radius*np.exp(2j*np.pi*rng.random(count))
            reverse=np.conj(coeff[:,:j+1][:,::-1]).copy()
            coeff[:,1:j+2]-=alpha[:,None]*reverse
            degree=j+1
            if degree in [earlier,K]:
                masses[degree]=2*np.sum(abs(coeff[:,:degree+1])**2,axis=1)/(degree+2)
        z=coeff[:,N//2]/np.sqrt(masses[K]/2)
        psi=2*np.pi*rng.random(count)
        actual=coeff[:,N//2]-np.exp(1j*psi)*np.conj(coeff[:,N//2])
        phase_removed=np.exp(-1j*(psi/2+np.pi/2))*actual/np.sqrt(masses[K])
        scalar=np.sqrt(2)*np.imag(np.exp(-.5j*psi)*z)
        assert np.max(abs(phase_removed-scalar))<5e-13
        chunks.append((z,scalar,masses[K]/masses[earlier]))
    z=np.concatenate([x[0] for x in chunks])
    scalar=np.concatenate([x[1] for x in chunks])
    massratio=np.concatenate([x[2] for x in chunks])
    def estimate(values):
        return dict(mean=float(np.mean(values)),
                    standard_error=float(np.std(values,ddof=1)/np.sqrt(samples)))
    return dict(N=N,K=K,samples=samples,seed=seed,
                complex_abs_square=estimate(abs(z)**2),
                complex_abs_fourth=estimate(abs(z)**4),
                real_square=estimate(scalar**2),
                real_fourth=estimate(scalar**4),
                characteristic_function={str(t):dict(**estimate(np.cos(t*scalar)),
                    normal_limit=math.exp(-t*t/2)) for t in [.5,1.,2.]},
                real_quantiles={str(q):float(np.quantile(scalar,q)) for q in [.025,.25,.5,.75,.975]},
                mass_ratio_quantiles={str(q):float(np.quantile(massratio,q)) for q in [.05,.25,.5,.75,.95]},
                phase_identity_passed=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--analytic-only',action='store_true')
    args=ap.parse_args()
    started=time.time()
    out=dict(date='2026-12-29 AEDT',scope='Finite-size replay; no heat-window or ratio-UI inference.',
             analytic=analytic_checks(),simulations=[])
    if not args.analytic_only:
        for N,samples,seed in [(128,4000,2026122921),(512,2000,2026122922),(2048,500,2026122923)]:
            record=simulate(N,samples,seed)
            out['simulations'].append(record)
            print(json.dumps(record),flush=True)
    out['elapsed_seconds']=time.time()-started
    logdir=ROOT.parent/'replay_logs' if (ROOT.parent/'replay_logs').is_dir() else ROOT
    output=logdir/'central_coefficient_replay.json'
    output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(saved=str(output),elapsed_seconds=out['elapsed_seconds'])),flush=True)
