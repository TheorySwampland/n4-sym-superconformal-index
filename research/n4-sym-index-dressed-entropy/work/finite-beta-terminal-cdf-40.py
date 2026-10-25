# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4", "python-flint==0.9.0"]
# ///
"""Exact terminal cumulative-mass transport and full pair-domain certificate."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import math
import os
import sys
import time
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
sys.dont_write_bytecode = True
import numpy as np
from flint import acb, arb, ctx

ctx.prec = 128
ctx.threads = 1
HERE = Path(__file__).parent
BASE = HERE / "finite-beta-cdf-enclosure-35.py"
SOURCE = HERE / "finite-beta-terminal-density-bootstrap-40.json"
spec = importlib.util.spec_from_file_location("cdf35", BASE)
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
ctx.prec = 128
record = json.loads(SOURCE.read_text())
assert record["passed"]


def parse_complex(value):
    if value.endswith("j"):
        re, im = value.rsplit(" + ", 1)
        return acb(arb(re), arb(im[:-1]))
    return acb(arb(value))


class TerminalDensity(base.Density):
    def __init__(self):
        self.a = [parse_complex(z) for z in record["reconstructed_coefficient"]]
        self.b = acb(arb("0.7444828430811031"),arb("-0.7302720623697617"))
        self.af = np.array([base.complex_center(z) for z in self.a])
        self.bf = base.complex_center(self.b)
        self.size, self.order = len(self.a), 48
        self.taylor_radius = arb(1)/32
        self.gcoef = []
        for n in range(self.order):
            moment = sum((a*((2*j+2)**(2*n+2)-(2*j)**(2*n+2))
                          for j,a in enumerate(self.a)),acb(0))
            self.gcoef.append(moment*(-1)**n/(2*math.factorial(2*n+3)))
        remainder = arb(0)
        n = self.order
        for j,a in enumerate(self.a):
            for degree in [2*j,2*j+2]:
                if degree:
                    z = degree*self.taylor_radius
                    ratio = z*z/((2*n+4)*(2*n+5))
                    assert ratio < 1
                    remainder += a.abs_upper()*degree**2*z**(2*n)/(2*math.factorial(2*n+3)*(1-ratio))
        self.g_remainder = remainder.upper()

    def g(self,t):
        if t.abs_upper() <= self.taylor_radius:
            value = acb(0)
            for c in reversed(self.gcoef):
                value = value*t*t+c
            return value+acb(arb(0,self.g_remainder),arb(0,self.g_remainder))
        return self.mass_numerator(t)/t**3

    def f_fixed_q(self,q,phi):
        if (q*phi).abs_upper() <= self.taylor_radius and phi.abs_upper() <= self.taylor_radius:
            return self.f(q,phi)
        center,delta,order = phi.mid(),phi-phi.mid(),6
        value = acb(0)
        for n in range(order-1,-1,-1):
            coefficient = (q**n*self.mass_derivative(q*center,n)-self.sc_derivative(center,n))/math.factorial(n)
            value = value*delta+coefficient
        tail = (q.abs_upper()**order*self.mass_derivative_bound(q*phi,order)
                +2**(order-1)*(2*phi.imag.abs_upper()).cosh())
        tail *= delta.abs_upper()**order/math.factorial(order)
        return (value+acb(arb(0,tail.upper()),arb(0,tail.upper())))/phi**3

    def validate_patch(self,phi,qcenter,radius,density_error,endpoint_error):
        assert endpoint_error == 0
        q0 = acb(qcenter.real,qcenter.imag)
        inverse = (1/self.fq(q0,phi.mid())).mid()
        residual = (inverse*self.f_fixed_q(q0,phi)).abs_upper()
        fullq = base.cball(qcenter,radius)
        contraction = (1-inverse*self.fq(fullq,phi)).abs_upper()
        uniqueness = (1-inverse*self.fq(base.cball(qcenter,2*radius),phi)).abs_upper()
        valid = bool(residual+contraction*radius < radius and uniqueness < 1)
        fulltheta = fullq*phi
        cosh = fulltheta.imag.abs_upper().cosh()
        perturbation = inverse.abs_upper()*fullq.abs_upper()**3*cosh*cosh/3
        pert_l = contraction+inverse.abs_upper()*fullq.abs_upper()**2*cosh*cosh*density_error
        pert_e = residual+perturbation*density_error
        pert_valid = bool(pert_l < 1 and pert_e+pert_l*radius < radius)
        pert_post = pert_e/(1-pert_l) if pert_l < 1 else arb("inf")
        root = base.cball(qcenter,pert_post.upper())
        theta = root*phi
        # Evaluate the exact derivative directly at the enclosed exact root.
        # The error in sin(theta) A(cos(theta))/theta is bounded by
        # cosh(|Im theta|) epsilon_A, including the removable endpoint value.
        den_error = theta.imag.abs_upper().cosh()*density_error
        denominator = self.density(theta)+acb(arb(0,den_error),arb(0,den_error))
        derivative = 2*self.b*phi.sinc()/(root*denominator)
        return {
            "valid":valid,"residual":base.upper(residual),"contraction":base.upper(contraction),
            "uniqueness_contraction":base.upper(uniqueness),
            "posterior_radius":base.upper(residual/(1-contraction)),
            "perturbation_valid":pert_valid,"perturbed_posterior_radius":base.upper(pert_post),
            "perturbed_contraction":base.upper(pert_l),
            "exact_transport_derivative_real_lower":base.lower(derivative.real),
            "exact_transport_derivative_absolute_upper":base.upper(derivative.abs_upper()),
            "density_domain_radius_upper":base.upper(theta.imag.abs_upper().exp()),
            "newton_density_domain_radius_upper":base.upper(fulltheta.imag.abs_upper().exp()),
        }


def pair_box_clearance(images,pole):
    """Directed-rounded coordinate bounds for every ordered pair of boxes."""
    neg_inf = -np.inf
    xlo = np.array([base.lower(z.real) for z in images])
    xhi = np.array([base.upper(z.real) for z in images])
    ylo = np.array([base.lower(z.imag) for z in images])
    yhi = np.array([base.upper(z.imag) for z in images])
    plo,phi = base.lower(pole.real),base.upper(pole.real)
    qlo,qhi = base.lower(pole.imag),base.upper(pole.imag)
    minimum,index = np.inf,None
    for j in range(len(images)):
        # Each subtraction is rounded downward once. These are lower bounds
        # for the two possible signed separations of the coordinate intervals.
        dx1 = np.nextafter(np.nextafter(xlo[j]-xhi,neg_inf)-phi,neg_inf)
        dx2 = np.nextafter(plo-np.nextafter(xhi[j]-xlo,np.inf),neg_inf)
        dy1 = np.nextafter(np.nextafter(ylo[j]-yhi,neg_inf)-qhi,neg_inf)
        dy2 = np.nextafter(qlo-np.nextafter(yhi[j]-ylo,np.inf),neg_inf)
        distance = np.maximum.reduce([np.zeros_like(dx1),dx1,dx2,dy1,dy2])
        k = int(np.argmin(distance))
        if distance[k] < minimum:
            minimum,index = float(distance[k]),[j,k]
    return {"coordinate_distance_lower":minimum,"minimum_pair":index}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ellipse",default="1.005")
    parser.add_argument("--real-grid",type=int,default=320)
    parser.add_argument("--imag-grid",type=int,default=4)
    parser.add_argument("--radius",default="0.005")
    parser.add_argument("--probe",action="store_true")
    args = parser.parse_args()
    started = time.monotonic()
    density = TerminalDensity()
    epsilon = arb(record["density_sup_error"])
    domain = arb(record["density_radius"])
    height = arb(args.ellipse).log()
    step_real = arb.pi()/(2*args.real_grid)
    step_imag = 2*height/args.imag_grid
    centers = np.array([float((j+arb(1)/2)*step_real) for j in range(args.real_grid)])[:,None]
    centers = centers+1j*np.array([float(-height+(k+arb(1)/2)*step_imag) for k in range(args.imag_grid)])[None,:]
    approximate = density.approximate_q(centers)
    radius = arb(args.radius)
    indices = list(np.ndindex(centers.shape))
    if args.probe:
        indices = [(j,k) for j in [0,1,5,15,40,80,120,160,240,args.real_grid-1]
                   for k in [0,args.imag_grid//2,args.imag_grid-1] if j < args.real_grid]
    worst = {}
    derivative_lower = math.inf
    derivative_upper = 0.0
    failures,images,patch_rows = [],[],[]
    for index,(j,k) in enumerate(indices):
        phi = acb((j+arb(1)/2)*step_real+arb(0,step_real*arb("0.51")),
                  -height+(k+arb(1)/2)*step_imag+arb(0,step_imag*arb("0.51")))
        row = density.validate_patch(phi,approximate[j,k],radius,epsilon,arb(0))
        fullq = base.cball(approximate[j,k],radius)
        actual_domain = (fullq*phi).imag.abs_upper().exp()
        row["newton_density_domain_radius_upper"] = base.upper(actual_domain)
        row["perturbation_valid"] = row["perturbation_valid"] and bool(actual_domain < domain)
        true_lower = row["exact_transport_derivative_real_lower"]
        true_upper = row["exact_transport_derivative_absolute_upper"]
        derivative_lower = min(derivative_lower,true_lower)
        derivative_upper = max(derivative_upper,true_upper)
        for key,value in row.items():
            if not isinstance(value,bool):
                worst[key] = max(worst.get(key,-math.inf),value)
        if not row["valid"] or not row["perturbation_valid"]:
            failures.append({"index":[j,k],**row})
        qroot = base.cball(approximate[j,k],arb(row["perturbed_posterior_radius"]))
        images.append(density.b*(qroot*phi).cos())
        patch_rows.append({"index":[j,k],"q_center":[float(approximate[j,k].real),float(approximate[j,k].imag)],
                           "posterior_radius":row["perturbed_posterior_radius"]})
        if args.probe or (index+1)%128 == 0:
            print(json.dumps({"patch":index+1,"total":len(indices),"index":[j,k],
                              "valid":row["valid"],"perturbation_valid":row["perturbation_valid"],
                              "true_derivative_lower":true_lower,"density_radius":row["newton_density_domain_radius_upper"],
                              "elapsed_seconds":round(time.monotonic()-started,2)}),flush=True)
    adjacency = arb(0)
    for j,k in np.ndindex(centers.shape):
        for dj,dk in [(0,1),(1,-1),(1,0),(1,1)]:
            jj,kk = j+dj,k+dk
            if jj < args.real_grid and 0 <= kk < args.imag_grid:
                left,right = approximate[j,k],approximate[jj,kk]
                distance = (acb(left.real,left.imag)-acb(right.real,right.imag)).abs_upper()
                adjacency = adjacency.max(distance)
    glue = bool(adjacency+arb(worst["perturbed_posterior_radius"]) < radius)
    normalization = bool(density.a[0] == 2)
    for k in [args.imag_grid//2-1,args.imag_grid//2]:
        z = approximate[-1,k]
        normalization = normalization and bool((acb(z.real,z.imag)-1).abs_upper() < radius)
    pair_guard = {}
    if not args.probe and not failures and glue and normalization and derivative_lower > 0:
        images += [-z for z in images]
        beta,gamma = arb.pi()/arb(15).sqrt(),arb.pi()/5
        for name,pole in [("scalar",acb(2*gamma)),("vector_one",acb(gamma,-beta)),("vector_two",acb(2*gamma,-2*beta))]:
            pair_guard[name] = pair_box_clearance(images,pole)
            print(json.dumps({"pair_guard":name,**pair_guard[name]}),flush=True)
    passed = bool(not args.probe and not failures and glue and normalization and derivative_lower > 0
                  and pair_guard and all(z["coordinate_distance_lower"] > 0 for z in pair_guard.values()))
    result = {
        "scope":"Exact terminal positive-mass CDF transport on a filled complex ellipse, with full pair-divisor clearance.",
        "bootstrap_sha256":hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "cdf_base_sha256":hashlib.sha256(BASE.read_bytes()).hexdigest(),
        "ellipse":args.ellipse,"grid":[args.real_grid,args.imag_grid],"newton_radius":args.radius,
        "density_sup_error":str(epsilon),"density_domain":str(domain),
        "precision_bits":ctx.prec,"threads":ctx.threads,"complete_cover":not args.probe,
        "patches_checked":len(indices),"failure_count":len(failures),"failures":failures[:20],
        "worst":worst,"exact_transport_derivative_real_lower":derivative_lower,
        "exact_transport_derivative_absolute_upper":derivative_upper,
        "adjacent_center_distance_upper":str(adjacency.upper()),
        "perturbed_root_disks_glue_verified":glue,"central_root_normalization_verified":normalization,
        "g_taylor_radius":str(density.taylor_radius),"g_taylor_remainder":str(density.g_remainder),
        "full_pair_guard":pair_guard,"patch":patch_rows,
        "elapsed_seconds":round(time.monotonic()-started,2),"passed":passed,
    }
    destination = HERE/("finite-beta-terminal-cdf-probe-40.json" if args.probe else "finite-beta-terminal-cdf-40.json")
    destination.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k not in ["patch","failures"]},indent=2),flush=True)


if __name__ == "__main__":
    main()
