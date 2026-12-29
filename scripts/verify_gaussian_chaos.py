#!/usr/bin/env python3
"""Independent finite-size checks of the conditional Gaussian chaos algebra."""
import itertools,json,math
from pathlib import Path
import numpy as np
rng=np.random.default_rng(2026122913)
records=[]
for N,K,W in [(10,2,1),(12,2,1),(14,3,1),(16,4,1)]:
    n=N//2
    p=np.array([1.+0j])
    for j in range(K):
        a=np.sqrt(rng.beta(1,j+1))*np.exp(2j*np.pi*rng.random())
        pp=np.zeros(j+2,dtype=complex); pp[:j+1]=p
        pp[1:]-=a*np.conj(p[::-1]);p=pp
    b=np.zeros(N,dtype=complex)
    for m in range(n-W,n+W+1): b[m]=np.exp(-((m-n)/(W+1))**2)
    # Gaussian continuation, with homogeneous-chaos grading implemented by u.
    qmax=N-1-K
    P=np.zeros((qmax+1,N),dtype=complex);P[0,:K+1]=p
    gs={j:(rng.normal()+1j*rng.normal())/np.sqrt(2*(j+2)) for j in range(K,N-1)}
    for j in range(K,N-1):
        old=P.copy()
        for q in range(1,j+2-K): P[q,1:j+2]-=gs[j]*np.conj(old[q-1,:j+1][::-1])
    recurrence=P@b
    expansion=np.zeros(qmax+1,dtype=complex)
    variances=np.zeros(qmax+1)
    count_bounds_ok=True
    exact_counts_ok=True
    for q in range(1,qmax+1):
        counts={}
        for asc in itertools.combinations(range(K,N-1),q):
            js=asc[::-1]
            d=sum((1 if r%2==0 else -1)*(j+1) for r,j in enumerate(js))
            if q%2==0:
                coeff=sum(b[m]*p[m-d] for m in range(N) if 0<=m-d<=K)
            else:
                coeff=sum(b[m]*np.conj(p[d-m]) for m in range(N) if 0<=d-m<=K)
            prod=(-1)**q
            for r,j in enumerate(js): prod*=gs[j] if r%2==0 else np.conj(gs[j])
            expansion[q]+=coeff*prod
            variances[q]+=abs(coeff)**2*np.prod([1/(j+2) for j in js])
            counts[d]=counts.get(d,0)+1
        if counts and max(counts.values())>(N-K)**(q-1)/math.factorial(q-1)+1e-10: count_bounds_ok=False
        def choose(a,r):
            return math.comb(a,r) if a>=0 and 0<=r<=a else 0
        for d in range(-N,2*N):
            r=q//2
            expected=(choose(d-1,r-1)*choose(N-1-K-d,r) if q%2==0
                      else choose(d-K-1,r)*choose(N-1-d,r))
            if counts.get(d,0)!=expected: exact_counts_ok=False
    # Exact Parseval energy of B(theta)*p(theta).
    C={d:sum(b[m]*p[m-d] for m in range(N) if 0<=m-d<=K) for d in range(-K,N)}
    E=sum(abs(v)**2 for v in C.values()); A=2*E/(K+2)
    record={'N':N,'K':K,'W':W,'chaos_expansion_error':float(np.max(abs(recurrence-expansion))),
            'variance':float(variances.sum()),'exact_conditional_variance':float(A/2),
            'relative_covariance_error':float(abs(variances.sum()-A/2)/(A/2)),
            'count_bounds_ok':count_bounds_ok,'exact_alternating_counts_ok':exact_counts_ok,
            'tail_bounds_ok':all(variances[q]<= E/(K+2)*((N-K)/(K+2))**(q-1)/math.factorial(q-1)+1e-12 for q in range(1,qmax+1))}
    assert record['chaos_expansion_error']<1e-11
    assert record['relative_covariance_error']<1e-11
    assert record['count_bounds_ok'] and record['exact_alternating_counts_ok'] and record['tail_bounds_ok']
    records.append(record)
out={'seed':2026122913,'cases':records,'passed':True,'scope':'Finite-size algebra checks, not a proof of local coarse diffuseness.'}
print(json.dumps(out,indent=2))
here=Path(__file__).resolve().parent
logdir=here.parent/'replay_logs' if (here.parent/'replay_logs').is_dir() else here
(logdir/'gaussian_chaos_verification.json').write_text(json.dumps(out,indent=2)+'\n')
