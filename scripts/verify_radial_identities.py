#!/usr/bin/env python3
"""Exact finite-matrix radial, moment and conformal identity checks."""
from pathlib import Path
import json
import sympy as s

def main():
    a,b,p,pb,u,ub,r,e=s.symbols('a b p pb u ub r e')
    pn,pbn=p-a*r*e*u,pb-b*r/e*ub
    un,ubn=r*u-b/e*p,r*ub-a*e*pb
    actual=s.Matrix([pn*pbn,un*ubn,pn*ubn,pbn*un])
    transfer=s.Matrix([
        [1,r*r*a*b,-r*b/e,-r*a*e],
        [a*b,r*r,-r*b/e,-r*a*e],
        [-a*e,-r*r*a*e,r,r*a*a*e*e],
        [-b/e,-r*r*b/e,r*b*b/(e*e),r]])
    initial=s.Matrix([p*pb,u*ub,p*ub,pb*u])
    assert all(s.factor(x)==0 for x in actual-transfer*initial)
    x=s.symbols('x')
    backward_checks=moment_checks=0
    for j in range(100):
        v=s.Rational(1,j+2)
        aj,bj=1+x/((j+2)*(1-x)),x/((j+2)*(1-x))
        an,bn=1+x/((j+3)*(1-x)),x/((j+3)*(1-x))
        assert s.cancel(aj-an-v*bn)==0
        assert s.cancel(bj-x*(v*an+bn))==0
        backward_checks+=2
        fourth=s.Rational(2,(j+2)*(j+3))
        centred=s.Rational(j+1,(j+2)**2*(j+3))
        assert fourth-v*v==centred
        assert fourth<=2*v*v and centred<=v*v
        moment_checks+=3
    z,wb,c=s.symbols('z wb c')
    phi_z,phi_wb=(z-c)/(1-c*z),(wb-c)/(1-c*wb)
    assert s.cancel(1-phi_z*phi_wb-(1-c*c)*(1-z*wb)/((1-c*z)*(1-c*wb)))==0
    j=s.symbols('j')
    assert s.cancel((1-r*r)+2*r*r/(j+2)-2/(j+2)-j*(1-r*r)/(j+2))==0
    aa,bb=s.symbols('aa bb',real=True)
    assert s.expand((1-r*aa)**2+(r*bb)**2-r*((1-aa)**2+bb*bb)-(1-r)*(1-r*(aa*aa+bb*bb)))==0
    result={'status':'PASS','arithmetic':'exact symbolic and rational',
        'radial_transfer_coordinate_identities':4,
        'conditional_kernel_backward_identities':backward_checks,
        'beta_innovation_moment_checks':moment_checks,
        'conformal_covariance_identity':True,
        'radial_mean_coefficient_identity':True,
        'minimum_phase_boundary_identity':True,
        'scope':'Finite algebra and indexing checks, not a numerical proof of the asymptotic or a decimal value of its constant.'}
    here = Path(__file__).resolve().parent
    out = here.parent / 'replay_logs' if here.name == 'scripts' else here
    out.mkdir(parents=True, exist_ok=True)
    (out / 'radial_identity_replay.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':
    main()
