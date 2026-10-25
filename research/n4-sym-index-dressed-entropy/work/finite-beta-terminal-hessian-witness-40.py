# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4", "python-flint==0.9.0"]
# ///
"""A bounded semicircle-density variation and its complete real Hessian."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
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
NODES = HERE / "finite-beta-terminal-hessian-node-40.json"
REFINED = HERE / "finite-beta-terminal-density-refined-40.json"
CDF = HERE / "finite-beta-terminal-cdf-40.json"
HOMOTOPY = HERE / "finite-beta-terminal-homotopy-40.json"


def parse_complex(value):
    if value.endswith("j"):
        re,im = value.rsplit(" + ",1)
        return acb(arb(re),arb(im[:-1]))
    return acb(arb(value))


def module(name,path):
    spec = importlib.util.spec_from_file_location(name,path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def prepare(count):
    cdf = module("terminal_cdf40",HERE/"finite-beta-terminal-cdf-40.py")
    refined = json.loads(REFINED.read_text())
    cover = json.loads(CDF.read_text())
    homotopy = json.loads(HOMOTOPY.read_text())
    assert refined["passed"] and cover["passed"] and homotopy["passed"]
    cdf.record = refined
    density = cdf.TerminalDensity()
    epsilon = arb(refined["density_sup_error"])
    diagnostic = json.loads((HERE/"finite-beta-outer-stability-crossing-37.json").read_text())["refinement"][-1]
    assert diagnostic["s"] == 0.78
    modes = np.arange(2,33,2)
    v = np.array(diagnostic["spectrum"]["minimum_vector"])[modes-1]
    d = np.sqrt(modes)*v
    d -= modes*np.sum(d)/np.sum(modes)
    # Exact dyadic U-coefficients define a bounded zero-mean perturbation.
    c_float = np.cumsum(d)[:-1].tolist()
    c = [arb(value) for value in c_float]
    dd = [c[0]]+[c[j]-c[j-1] for j in range(1,len(c))]+[-c[-1]]
    norm = sum((value*value/(2*(j+1)) for j,value in enumerate(dd)),arb(0))
    polynomial_bound = sum((value.abs_upper()*(2*(j+1)+1) for j,value in enumerate(c)),arb(0))
    ellipse = arb(cover["ellipse"])
    qbound = sum((value.abs_upper()*(ellipse**(2*(j+1))+ellipse**(-2*(j+1)))/2
                  for j,value in enumerate(dd)),arb(0))
    m = arb(cover["exact_transport_derivative_real_lower"])
    upper = arb(cover["exact_transport_derivative_absolute_upper"])
    log_divided = 2*(m.log().abs_upper().max(upper.log().abs_upper())+arb.pi()/2)
    guard = {row["divisor"]:arb(row["angular_modulus_margin"]) for row in homotopy["shifted_divisor_guard"]}
    diameter = density.b.abs_upper()*(arb("1.11")+1/arb("1.11"))
    regular_bound = diameter*(arb(599)+2/guard["scalar"]+4/guard["vector_one"]+4/guard["vector_two"])
    kernel_bound = log_divided+regular_bound
    geometric = ellipse**(-2*count)
    quadrature_error = 4*kernel_bound*qbound*qbound*geometric/(1-geometric)**2
    phases = np.pi*(2*np.arange(count//2)+1)/(2*count)
    approximate = density.approximate_q(phases)
    old = {tuple(row["index"]):row for row in cover["patch"]}
    result_nodes = []
    max_radius,minimum_identification = arb(0),None
    started = time.monotonic()
    for j,guess in enumerate(approximate):
        phi = acb(arb.pi()*(2*j+1)/(2*count))
        qcenter = complex(guess)
        row = density.validate_patch(phi,qcenter,arb("1e-7"),epsilon,arb(0))
        assert row["valid"] and row["perturbation_valid"]
        radius = arb(row["perturbed_posterior_radius"])
        qroot = cdf.base.cball(qcenter,radius)
        theta = qroot*phi
        assert theta.imag.abs_upper().exp() < arb(refined["density_radius"])
        center_index = min(cover["grid"][0]-1,cover["grid"][0]*(2*j+1)//count)
        old_center = old[center_index,cover["grid"][1]//2]["q_center"]
        identification = arb(cover["newton_radius"])-(acb(qcenter.real,qcenter.imag)-acb(*old_center)).abs_upper()-radius
        assert identification > 0
        minimum_identification = identification if minimum_identification is None else minimum_identification.min(identification)
        max_radius = max_radius.max(radius)
        image = density.b*theta.cos()
        err = theta.imag.abs_upper().cosh()*epsilon
        denominator = density.density(theta)+acb(arb(0,err),arb(0,err))
        derivative = 2*density.b*phi.sinc()/(qroot*denominator)
        weight = sum((coefficient*(2*(k+1)*phi.real).cos() for k,coefficient in enumerate(dd)),arb(0))
        result_nodes.append({"x":str(phi.real.cos()),"image":str(image),"derivative":str(derivative),"weight":str(weight)})
    result = {
        "scope":"Exact CDF values for a scalar real-Hessian witness; centers identify with the existing terminal CDF cover.",
        "refined_sha256":hashlib.sha256(REFINED.read_bytes()).hexdigest(),
        "cdf_sha256":hashlib.sha256(CDF.read_bytes()).hexdigest(),
        "homotopy_sha256":hashlib.sha256(HOMOTOPY.read_bytes()).hexdigest(),
        "nodes":count,"positive_nodes":count//2,"precision_bits":ctx.prec,
        "bounded_variation_U_coefficient_exact_float":c_float,
        "arcsine_T_coefficient":[str(z) for z in dd],
        "logarithmic_energy":str(norm),"variation_sup_bound":str(polynomial_bound.upper()),
        "admissible_epsilon":str((1/(2*polynomial_bound)).lower()),
        "analytic_weight_bound":str(qbound.upper()),"analytic_kernel_bound":str(kernel_bound.upper()),
        "analytic_quadrature_error":str(quadrature_error.upper()),
        "point_root_radius_upper":str(max_radius.upper()),
        "point_root_identification_margin":str(minimum_identification.lower()),
        "point":result_nodes,"elapsed_seconds":round(time.monotonic()-started,2),"passed":True,
    }
    NODES.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k not in ["point","bounded_variation_U_coefficient_exact_float","arcsine_T_coefficient"]},indent=2),flush=True)


class RealKernel:
    def __init__(self):
        force = module("force_for_hessian40",HERE/"finite-beta-linear-endpoint-continuation-39.py")
        self.alpha = force.alpha
        self.scalar = (force.alpha/2).sin()**2
        self.factor = []
        for depth,exponents in [(1,[2,-2,-2,2,0]),(2,[2,-3,-4,4,1])]:
            for r,e in enumerate(exponents):
                if e:
                    a = force.p**depth*force.q**r
                    self.factor.append((2*a/(1-a)**2,e))
        self.coefficient = [(m,-coefficient/m) for m,coefficient in force.FOURIER]
        self.head = force.c1
        ratio = force.p.abs_upper()**3*force.YG.exp()
        constant = 8*(6+4*force.p.abs_upper())/(1-force.p.abs_upper())**2
        self.tail = 2*constant*ratio**65/(65*(1-ratio))

    def value(self,d):
        half = d/2
        sh = half.sin()
        delta = 2*sh*sh
        cosine = 1-delta
        value = 2*abs(sh/half).log()-abs(1-sh*sh/self.scalar).log()
        for coefficient,e in self.factor:
            value += e*abs(1+coefficient*delta).log()
        previous,current = acb(1),cosine
        for m,coefficient in self.coefficient:
            if m%5:
                value += (coefficient*(current-1)).real
            previous,current = current,2*cosine*current-previous
        value += (2*self.head*delta).real
        return value


def part(start,stop):
    saved = json.loads(NODES.read_text())
    assert saved["passed"] and 0 <= start < stop <= saved["positive_nodes"]
    xx = [arb(row["x"]) for row in saved["point"]]
    zz = [parse_complex(row["image"]) for row in saved["point"]]
    dz = [parse_complex(row["derivative"]) for row in saved["point"]]
    weights = [arb(row["weight"]) for row in saved["point"]]
    kernel = RealKernel()
    total,evaluations = arb(0),0
    started = time.monotonic()
    for i in range(start,stop):
        row_sum = arb(0)
        for j in range(i,len(xx)):
            if i == j:
                difference = 2*abs(dz[i]).log()
            else:
                d = zz[i]-zz[j]
                difference = 2*abs(d/(xx[i]-xx[j])).log()+kernel.value(d)
            d = zz[i]+zz[j]
            summed = 2*abs(d/(xx[i]+xx[j])).log()+kernel.value(d)
            value = difference+summed
            assert value.is_finite(),(i,j)
            row_sum += (1 if i == j else 2)*weights[i]*weights[j]*value
            evaluations += 2-(i == j)
        total += row_sum
        if (i-start+1)%16 == 0:
            print(json.dumps({"row":i+1,"stop":stop,"evaluations":evaluations,
                              "elapsed_seconds":round(time.monotonic()-started,2)}),flush=True)
    result = {"node_sha256":hashlib.sha256(NODES.read_bytes()).hexdigest(),"start":start,"stop":stop,
              "engine_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "force_engine_sha256":hashlib.sha256((HERE/"finite-beta-linear-endpoint-continuation-39.py").read_bytes()).hexdigest(),
              "unscaled_quadrature_sum":str(total),"kernel_evaluations":evaluations,
              "logarithm_product_tail":str(kernel.tail.upper()),
              "elapsed_seconds":round(time.monotonic()-started,2),"passed":True}
    (HERE/f"finite-beta-terminal-hessian-part-{start:04d}-{stop:04d}-40.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2),flush=True)


def aggregate():
    saved = json.loads(NODES.read_text())
    digest = hashlib.sha256(NODES.read_bytes()).hexdigest()
    parts = sorted((json.loads(path.read_text()) for path in HERE.glob("finite-beta-terminal-hessian-part-*-40.json")),key=lambda row:row["start"])
    assert parts and parts[0]["start"] == 0 and parts[-1]["stop"] == saved["positive_nodes"]
    assert all(parts[j]["stop"] == parts[j+1]["start"] for j in range(len(parts)-1))
    assert all(row["passed"] and row["node_sha256"] == digest for row in parts)
    engine_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    force_hash = hashlib.sha256((HERE/"finite-beta-linear-endpoint-continuation-39.py").read_bytes()).hexdigest()
    assert all(row["engine_sha256"] == engine_hash and row["force_engine_sha256"] == force_hash for row in parts)
    total = 2*sum((arb(row["unscaled_quadrature_sum"]) for row in parts),arb(0))/saved["nodes"]**2
    tail = max((arb(row["logarithm_product_tail"]) for row in parts),key=lambda z:float(z.mid()))
    weight_norm = 2*sum((arb(row["weight"]).abs_upper() for row in saved["point"]),arb(0))/saved["nodes"]
    product_error = tail*weight_norm*weight_norm
    quadrature_error = arb(saved["analytic_quadrature_error"])
    energy = arb(saved["logarithmic_energy"])-total
    error = product_error+quadrature_error
    upper = (energy.upper()+error).upper()
    result = {"scope":"A bounded real zero-mass semicircle-density variation at the exact terminal equilibrium.",
              "node_sha256":digest,"nodes":saved["nodes"],"parts":[[row["start"],row["stop"]] for row in parts],
              "engine_sha256":engine_hash,"force_engine_sha256":force_hash,
              "logarithmic_energy":saved["logarithmic_energy"],"analytic_kernel_integral":str(total),
              "represented_hessian_energy":str(energy),"analytic_quadrature_error":str(quadrature_error),
              "complete_product_error":str(product_error.upper()),"exact_hessian_upper":str(upper),
              "admissible_epsilon":saved["admissible_epsilon"],"passed":bool(upper < 0)}
    (HERE/"finite-beta-terminal-hessian-witness-40.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2),flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--prepare",action="store_true")
    parser.add_argument("--nodes",type=int,default=2048)
    parser.add_argument("--start",type=int)
    parser.add_argument("--stop",type=int)
    parser.add_argument("--aggregate",action="store_true")
    args = parser.parse_args()
    if args.prepare:
        prepare(args.nodes)
    elif args.aggregate:
        aggregate()
    else:
        part(args.start,args.stop)
