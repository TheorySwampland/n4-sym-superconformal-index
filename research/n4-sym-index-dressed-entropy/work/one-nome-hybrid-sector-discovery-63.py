# /// script
# dependencies = ["numpy", "scipy", "cvxpy"]
# ///
"""Bounded finite-feature dual discovery for a complete low-trace sector.

The source and analytic error formulas are complete. Floating matrix tests
and sampled dual maxima remain discovery until outward certification.
"""

import json
import time
from pathlib import Path

import cvxpy as cp
import numpy as np
from scipy.linalg import block_diag
from scipy.special import iv


def source(count):
    alpha = 3209109977740863 / 10**16
    beta = -16732632256093569 / 10**16
    p = np.exp(-1 / 17 + 1j * alpha)
    x = np.exp(-1 + 1j * beta)
    q = x**3 / p
    mm = np.arange(1, count + 1)
    pp, qq, xx = p**mm, q**mm, x**mm
    gg = -qq / (1 - qq) + (3*xx-3*xx**2)/((1-pp)*(1-qq))
    return alpha, gg


def fit(r, drive, sigma, head, cutoff, gg):
    b = drive*r
    dim = 2*(cutoff-1)
    B = np.zeros((4*head, dim))
    L = np.zeros((4*head, 3))
    H = np.zeros((4*head, 4*head))
    fit_error = 0.0
    for m in range(1, head+1):
        indices = np.arange(-cutoff, cutoff+1)
        plus = (1j)**(indices-m)*iv(np.abs(indices-m),m*b)
        minus = plus[::-1]
        for sign_index, coefficient in enumerate([plus,minus]):
            row = 4*(m-1)+2*sign_index
            constant = coefficient[cutoff]
            cosine = coefficient[cutoff+1]+coefficient[cutoff-1]
            sine = 1j*(coefficient[cutoff+1]-coefficient[cutoff-1])
            L[row] = [constant.real,cosine.real,sine.real]
            L[row+1] = [constant.imag,cosine.imag,sine.imag]
            for k in range(2,cutoff+1):
                scale = np.sqrt(sigma**k/(2*k))
                cc = (coefficient[cutoff+k]+coefficient[cutoff-k])/scale
                ss = 1j*(coefficient[cutoff+k]-coefficient[cutoff-k])/scale
                B[row,2*(k-2):2*(k-1)] = [cc.real,ss.real]
                B[row+1,2*(k-2):2*(k-1)] = [cc.imag,ss.imag]
        c,d = gg[m-1].real,gg[m-1].imag
        block = np.array([[0,0,c,-d],[0,0,-d,-c],[c,-d,0,0],[-d,-c,0,0]])/(2*m)
        H[4*(m-1):4*m,4*(m-1):4*m]=block
        z=m*b
        residual=0.0
        for order in [cutoff+1-m,cutoff+1+m]:
            ratio=z/(2*(order+1))
            residual+=iv(order,z)/(1-ratio)
        fit_error += abs(gg[m-1])/m*(2*np.exp(m*b)*residual+residual**2)
    c = L @ np.array([1,r,0])
    A = np.eye(dim)-B.T@H@B
    linear = B.T@H@c
    constant = c@H@c
    return (A+A.T)/2,linear,float(constant),float(fit_error),B,L,H


def green_data(alpha, heat):
    first,second,weight=[],[],[]
    ell=1/17
    for m in range(41):
        for n in [-1,0,1]:
            if m==0 and n<=0:
                continue
            ky=(2*np.pi*n-m*alpha)/ell
            lam=m*m+ky*ky
            first.append(m)
            second.append(ky)
            weight.append(np.exp(-heat*lam)/(ell*lam))
    return np.asarray(first),np.asarray(second),np.asarray(weight)


def features(theta,r,drive,sigma,cutoff,green):
    b=drive*r
    kk=np.arange(2,cutoff+1)
    basis=np.stack([np.cos(kk[:,None]*theta),np.sin(kk[:,None]*theta)],axis=1)
    basis=(basis*np.sqrt(sigma**kk/(2*kk))[:,None,None]).reshape(2*(cutoff-1),len(theta))
    m,ky,weight=green
    phase=m[:,None]*theta+ky[:,None]*b*np.sin(theta)
    gre=np.stack([np.cos(phase),np.sin(phase)],axis=1)*np.sqrt(weight)[:,None,None]
    return np.vstack([basis,gre.reshape(2*len(m),len(theta))])


def main():
    started=time.monotonic()
    drive,sigma,heat=0.4,0.9999,0.0001
    head,cutoff,grid=16,24,256
    alpha,gg=source(head)
    green=green_data(alpha,heat)
    theta=-np.pi+(np.arange(grid)+.5)*2*np.pi/grid
    checktheta=np.linspace(-np.pi,np.pi,8192,endpoint=False)
    records=[]
    for r in [0.4]:
        A,linear,c0,fit_error,B,L,H=fit(r,drive,sigma,head,cutoff,gg)
        eig=np.linalg.eigvalsh(A)
        b=drive*r
        tail=130*np.exp(-(1-2*b)*(head+1))/((head+1)*(1-np.exp(-1+2*b)))
        constant=1/(17*24)+b*b*(1+r*r)/8-np.log(sigma)/4+17*heat/2-sigma*r*r/2+c0+tail+fit_error
        point=17*b*b*np.sin(theta)**2/2
        G=features(theta,r,drive,sigma,cutoff,green)
        fullA=block_diag(A,np.eye(G.shape[0]-len(A)))
        fulllinear=np.pad(linear,(0,G.shape[0]-len(A)))
        if eig[0]<=0:
            records.append({'r':r,'minimum_fitted_concavity_eigenvalue':float(eig[0]),'status':'finite PSD test fails'})
            continue
        z=cp.Variable(G.shape[0])
        multiplier=cp.Variable(2)
        level=cp.Variable()
        objective=constant+cp.quad_form(z,cp.psd_wrap(fullA))+r*multiplier[0]+level
        potential=point+2*(fulllinear-fullA@z)@G-multiplier[0]*np.cos(theta)-multiplier[1]*np.sin(theta)
        problem=cp.Problem(cp.Minimize(objective),[potential<=level])
        problem.solve(solver='CLARABEL',tol_gap_abs=1e-9,tol_gap_rel=1e-9,tol_feas=1e-10,max_iter=100)
        if z.value is None:
            raise RuntimeError(problem.status)
        z0=np.asarray(z.value)
        lambdas=np.asarray(multiplier.value)
        Gcheck=features(checktheta,r,drive,sigma,cutoff,green)
        V=17*b*b*np.sin(checktheta)**2/2+2*(fulllinear-fullA@z0)@Gcheck-lambdas[0]*np.cos(checktheta)-lambdas[1]*np.sin(checktheta)
        upper=constant+z0@fullA@z0+lambdas[0]*r+np.max(V)
        record={'r':r,'status':problem.status,'minimum_fitted_concavity_eigenvalue':float(eig[0]),'fit_error_bound_float':fit_error,'complete_fast_tail_float':float(tail),'sampled_dual_upper':float(upper),'optimization_value':float(problem.value),'dual_z0':z0.tolist(),'dual_multipliers':lambdas.tolist(),'dual_potential_maximum':float(np.max(V)),'constant':float(constant),'A':A.tolist(),'linear':linear.tolist(),'B':B.tolist(),'L':L.tolist(),'H':H.tolist()}
        records.append(record)
        print(json.dumps({key:record[key] for key in ['r','status','minimum_fitted_concavity_eigenvalue','fit_error_bound_float','complete_fast_tail_float','sampled_dual_upper','optimization_value']}),flush=True)
    output=Path(__file__).with_suffix('.json')
    payload={'status':'floating discovery only; final PSD, residual and continuum supremum require outward certification','drive':drive,'sigma':sigma,'heat':heat,'source_head':head,'fourier_cutoff':cutoff,'grid':grid,'green_m':green[0].tolist(),'green_ky':green[1].tolist(),'green_weight':green[2].tolist(),'records':records,'elapsed_seconds':time.monotonic()-started}
    output.write_text(json.dumps(payload,indent=2)+'\n')
    print(json.dumps({'seconds':payload['elapsed_seconds'],'output':str(output)}),flush=True)


if __name__=='__main__':
    main()
