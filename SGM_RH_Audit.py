#!/usr/bin/env python3
"""SGM V2.0 additive RH numerical audit. Finite diagnostics, not a proof.
Requires NumPy and SciPy. Fixed source benchmark: m=1, sigma=1/2, cell [0,1], t=1.
"""
import argparse, json, math
from pathlib import Path
import numpy as np
import scipy
from scipy.linalg import eigvalsh
from scipy.optimize import brentq

BANNER = 'PREPRINT, NOT PEER-REVIEWED, FOR INDEPENDENT VERIFICATION ONLY'


def mobius(n):
    a = np.ones(n+1, dtype=np.int64)
    a[0] = 0
    prime = np.ones(n+1, dtype=bool)
    prime[:2] = False
    for p in range(2,n+1):
        if prime[p]:
            prime[2*p::p] = False
            a[p::p] *= -1
            a[p*p::p*p] = 0
    return a[1:]


def operator(q):
    if type(q) is not int or not 3 <= q <= 1024:
        raise ValueError('Q must be an integer from 3 through 1024')
    j = np.arange(1,q+1,dtype=float)
    w = np.log(j[:,None]/j[None,:])
    # Integral sin(t*w) dt on [0,1]; np.sinc uses sin(pi*x)/(pi*x).
    integ = np.sin(w/2)*np.sinc(w/(2*np.pi))
    a = mobius(q)/np.sqrt(j)
    h = 1j*(a[:,None]*a[None,:])*integ
    # Set one triangle from the other to enforce the exact antisymmetry identity.
    upper = np.triu(h,1)
    return upper+upper.conj().T


def therm(e,t):
    if not math.isfinite(t) or t<=0: raise ValueError('positive finite T required')
    shifted = -(e-e.min())/t
    w = np.exp(shifted); total = w.sum(); p=w/total
    u = float(p@e)
    logz = float(np.log(total)-e.min()/t)
    # Use shifted energies for entropy and centered variance.
    entropy = float(np.log(total)-p@shifted)
    cv = float(p@((e-u)**2)/t**2)
    return dict(Z=math.exp(logz),U=u,S=entropy,Cv=cv)


def peak(e):
    # Explicit finite search domain; multiple local maxima are allowed.
    ts=np.geomspace(0.001,10,801)
    cs=np.array([cv_only(e,float(t)) for t in ts])
    candidates=[(float(ts[0]),float(cs[0])),(float(ts[-1]),float(cs[-1]))]
    for i in range(1,len(ts)-1):
        if cs[i]>cs[i-1] and cs[i]>=cs[i+1]:
            root=brentq(lambda t:peak_condition(e,t),float(ts[i-1]),float(ts[i+1]),xtol=1e-15)
            candidates.append((root,cv_only(e,root)))
    t,c=max(candidates,key=lambda p:p[1])
    return dict(peak_T=t,peak_Cv=c,search_interval=[0.001,10],grid_points=801,interior_candidates=len(candidates)-2)


def peak_condition(e,t):
    w=np.exp(-(e-e.min())/t); p=w/w.sum(); x=e-p@e
    return float(p@(x**3)-2*t*(p@(x**2)))


def cv_only(e,t):
    w=np.exp(-(e-e.min())/t); p=w/w.sum(); u=p@e
    return float(p@((e-u)**2)/t**2)


def audit(q):
    h=operator(q); e=eigvalsh(h,check_finite=True)
    a=mobius(q)*np.exp(-(.5+1j)*np.log(np.arange(1,q+1,dtype=float)))
    delta=np.diff(a); faces=np.imag(np.conj(delta[:-1])*delta[1:])
    return dict(Q=q,spectral_radius=float(np.max(np.abs(e))),F1=float(faces[0]),F2=float(faces[1]) if q>=4 else None,
                hermitian_residual=float(np.max(np.abs(h-h.conj().T))),
                spectral_pair_residual=float(np.max(np.abs(e+e[::-1]))),
                T2=therm(e,2),**peak(e))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--q',nargs='+',type=int,default=[4,16,64,256,1024]); p.add_argument('--out',type=Path)
    args=p.parse_args()
    rows=[audit(q) for q in args.q]
    report=dict(banner=BANNER,status='REVIEW_PENDING',proves_RH=False,source='RH v1.3, RH.05–08; numerical benchmark',
                parameters=dict(m=1,sigma=.5,cell=[0,1],t=1,energy_scale=1),
                table_schema={'spectral':['Q','spectral_radius','F1','F2','peak_T'], 'thermodynamic':['Q','Z','U','S','Cv']},
                numpy=np.__version__,scipy=scipy.__version__,rows=rows,limitations='Binary64 finite cutoff and sampled numerical peak search; no global peak or infinite-limit proof.')
    raw=json.dumps(report,indent=2,sort_keys=True,allow_nan=False)+'\n'
    if args.out:
        with args.out.open('x',encoding='utf-8') as f:f.write(raw)
    print(raw,end='')

if __name__=='__main__':main()
