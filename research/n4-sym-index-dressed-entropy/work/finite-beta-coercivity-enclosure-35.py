# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4", "python-flint==0.9.0"]
# ///
"""Finite block plus analytic-tail certificate for the represented real gas."""

from __future__ import annotations

import argparse
import importlib.util
import json
import math
from pathlib import Path
import time

import numpy as np
from flint import acb, arb, arb_mat, ctx

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("kernel35", HERE / "finite-beta-kernel-enclosure-35.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
ctx.prec = 110
ctx.threads = 1


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--nodes", type=int, default=512)
    parser.add_argument("--block", type=int, default=256)
    args = parser.parse_args()
    n, size = args.nodes, args.block
    assert 0 < size < n and n % 2 == 0
    analytic = json.loads((HERE / "finite-beta-kernel-enclosure-35.json").read_text())
    assert analytic["all_divisors_separated"]
    assert analytic["analytic_bound"]["complete_boundary_cover"]
    assert analytic["analytic_bound"]["complete_real_kernel_bound_upper"] < 10
    assert 2*analytic["image_imaginary_absolute_upper"] < 1.3
    start = time.monotonic()
    transport = module.Transport()
    kernel = module.Kernel()
    x, chi, derivative = [None]*n, [None]*n, [None]*n
    for j in range(n//2):
        z, image = transport.point(2*j+1, 2*n, 0)
        x[j], chi[j] = z.real, image
        derivative[j] = transport.derivative_point[2*j+1, 2*n, 0]
        x[n-1-j], chi[n-1-j], derivative[n-1-j] = -x[j], -image, derivative[j]
    matrix = arb_mat(n, n)
    evaluations = 0
    for i in range(n):
        for j in range(i, n):
            reflected = (n-1-j, n-1-i)
            if (i, j) > reflected:
                continue
            d = chi[i]-chi[j]
            divided = derivative[i] if i == j else d/(x[i]-x[j])
            value = 2*abs(divided).log()+kernel.real_value(d)
            assert value.is_finite()
            matrix[i, j] = matrix[j, i] = value
            matrix[reflected[0], reflected[1]] = matrix[reflected[1], reflected[0]] = value
            evaluations += 1
        if i % 32 == 0:
            print(json.dumps({"progress": "Arb real kernel", "row": i, "evaluations": evaluations,
                              "elapsed_seconds": round(time.monotonic()-start, 2)}), flush=True)
    transform = arb_mat(size, n)
    for k in range(1, size+1):
        for j in range(n):
            transform[k-1, j] = arb(k).sqrt()/n*(arb.pi()*k*(2*j+1)/(2*n)).cos()
    dmatrix = transform*matrix*transform.transpose()
    h = arb_mat(size, size)
    for i in range(size):
        for j in range(size):
            h[i, j] = (1 if i == j else 0)-dmatrix[i, j]
    lower_gap = arb("0.34")
    a = arb_mat(size, size)
    midpoint = np.empty((size, size))
    for i in range(size):
        for j in range(size):
            a[i, j] = h[i, j]-(lower_gap if i == j else 0)
            midpoint[i, j] = float(a[i, j].mid())
    cholesky = np.linalg.cholesky((midpoint+midpoint.T)/2)
    inverse = np.tril(np.linalg.solve(cholesky, np.eye(size)))
    # The triangular floating-point matrix is exact dyadic input to the ball
    # calculation; its nonzero diagonal proves invertibility independently.
    preconditioner = arb_mat([[float(v) for v in row] for row in inverse])
    assert all(preconditioner[j, j] > 0 for j in range(size))
    residual = preconditioner*a*preconditioner.transpose()
    row_bounds = []
    for i in range(size):
        bound = sum(((residual[i, j]-(1 if i == j else 0)).abs_upper()
                     for j in range(size)), arb(0))
        assert bound < 1
        row_bounds.append(module.cdf.upper(bound))
    ellipse, majorant = arb("1.075"), arb(10)
    u2 = v2 = arb(0)
    for k in range(1, size+1):
        u = ellipse**(-k)
        v = (ellipse**k+ellipse**(-k))*ellipse**(-2*n)/(1-ellipse**(-2*n))
        u2 += k*u*u
        v2 += k*v*v
    alias_bound = majorant*(2*(u2*v2).sqrt()+v2)
    point_tail = kernel.fourier_tail(arb("1.3"))
    product_operator_error = point_tail*size*(size+1)/2
    r2 = ellipse**(-2)
    sinfinity = r2/(1-r2)**2
    stail = r2**(size+1)*((size+1)-size*r2)/(1-r2)**2
    infinite_tail = majorant*(stail*(2*sinfinity-stail)).sqrt()
    result = {
        "status": "Verified real-energy coercivity for the exact represented polynomial transport; no exact-equilibrium assertion.",
        "nodes": n, "block": size, "precision_bits": ctx.prec,
        "verified_finite_discrete_gap": str(lower_gap),
        "preconditioned_residual_row_norm_upper": max(row_bounds),
        "analytic_alias_operator_error_upper": module.cdf.upper(alias_bound),
        "product_operator_error_upper": module.cdf.upper(product_operator_error),
        "analytic_infinite_tail_upper": module.cdf.upper(infinite_tail),
        "infinite_coercivity_lower": module.cdf.lower(lower_gap-alias_bound-product_operator_error-infinite_tail),
        "kernel_evaluations": evaluations, "elapsed_seconds": round(time.monotonic()-start, 2),
    }
    print(json.dumps(result), flush=True)
    (HERE / "finite-beta-coercivity-enclosure-35.json").write_text(json.dumps(result, indent=2)+"\n")


if __name__ == "__main__":
    main()
