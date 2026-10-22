# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""A posteriori complex-polydisk contraction for saved physical critical points."""

import json
from pathlib import Path

from flint import acb, acb_mat, arb, ctx


def exact_midpoint(z):
    return acb(z.real.mid(), z.imag.mid())


def enlarge(z, radius):
    return z+acb(arb(0, radius), arb(0, radius))


def coefficients(rank, count):
    imaginary = acb(0, 1)
    pi = arb.pi()
    beta = pi/arb(15).sqrt()
    tau = acb(-arb(1)/10, arb(1)/(2*arb(15).sqrt()))
    delta = beta/rank**2
    flavor = [
        acb(arb(1)/5, delta/(2*pi)),
        acb(arb(3)/10, (beta-delta/2)/(2*pi)),
        acb(arb(3)/10, (beta-delta/2)/(2*pi)),
    ]
    nome = (-2*imaginary*pi/tau).exp()
    a = [(-2*imaginary*pi*d/tau).exp() for d in flavor]
    b = [(-2*imaginary*pi*(1-d)/tau).exp() for d in flavor]
    result = []
    for m in range(1, count+1):
        am, bm, qm = [x**m for x in a], [x**m for x in b], nome**m
        c = (sum(am, acb(0))-sum(bm, acb(0)))/(m*(1-qm))
        v = (sum(((1-d/tau)*aa+(1+(1-d)/tau)*bb
                  for d, aa, bb in zip(flavor, am, bm)), acb(0))-2*qm)/(m*(1-qm))
        v += (sum(bm, acb(0))-sum(am, acb(0)))/(2*imaginary*pi*m*m*(1-qm))
        v += qm*(sum(bm, acb(0))-sum(am, acb(0)))/(tau*m*(1-qm)**2)
        result.append((m, c, v))
    rho = max([abs(x).upper() for x in a+b])
    qabs = abs(nome).upper()
    kc = 6/(1-qabs)
    kv = (
        sum((abs(1-d/tau) for d in flavor), arb(0))
        +sum((abs(1+(1-d)/tau) for d in flavor), arb(0))
        +2+3/pi
    )/(1-qabs)+6*qabs/(abs(tau)*(1-qabs)**2)
    return result, rho, kc, kv


def pair(z, coefficient):
    pi, imaginary = arb.pi(), acb(0, 1)
    sine = (pi*z).sin()
    force = 2*pi*(pi*z).cos()/sine+2*imaginary*pi*z
    derivative = -2*pi*pi/sine**2+2*imaginary*pi
    for m, c, v in coefficient:
        k = 2*imaginary*pi*m
        wave = (k*z).exp()
        odd, even = wave-1/wave, wave+1/wave
        force += c*odd+k*z*c*even+k*v*odd
        derivative += 2*k*c*even+k*k*(z*c*odd+v*even)
    return force, derivative


def system(root, rank, coefficient):
    size = len(root)
    force = [acb(0) for _ in root]
    matrix = [[acb(0) for _ in root] for _ in root]
    for i in range(size):
        f, d = pair(2*root[i], coefficient)
        force[i] += f
        matrix[i][i] += 2*d
        for j in range(size):
            if i == j:
                continue
            fm, dm = pair(root[i]-root[j], coefficient)
            fp, dp = pair(root[i]+root[j], coefficient)
            force[i] += fm+fp
            matrix[i][i] += dm+dp
            matrix[i][j] += -dm+dp
    return (
        acb_mat([[x/rank] for x in force]),
        acb_mat([[x/rank for x in row] for row in matrix]),
    )


def certify(record):
    rank = record["rank"]
    count = 16
    radius = arb("1e-9")
    root = [acb(arb(str(x)), arb(str(y)))
            for x, y in record["root"][rank//2:]]
    size = len(root)
    coefficient, rho, kc, kv = coefficients(rank, count)
    zmax = 2*max([abs(z).upper() for z in root])+2*radius
    ymax = 2*max([abs(z.imag).upper() for z in root])+2*radius
    ratio = rho*(2*arb.pi()*ymax).exp()
    assert ratio.upper() < arb("0.01")
    tail = ratio**(count+1)/(1-ratio)
    weighted = tail*((count+1)+ratio/(1-ratio))
    force_tail = (2*kc/(count+1)+4*arb.pi()*(zmax*kc+kv))*tail
    derivative_tail = (
        8*arb.pi()*kc*tail
        +8*arb.pi()**2*(zmax*kc+kv)*weighted
    )
    residual, center_hessian = system(root, rank, coefficient)
    for i in range(size):
        residual[i, 0] = enlarge(residual[i, 0], force_tail.upper())
    inverse = center_hessian.inv()
    preconditioner = acb_mat(
        [[exact_midpoint(inverse[i, j]) for j in range(size)]
         for i in range(size)]
    )
    box = [enlarge(z, radius) for z in root]
    _, hessian_box = system(box, rank, coefficient)
    for i in range(size):
        for j in range(size):
            error = derivative_tail if i == j else 2*derivative_tail/rank
            hessian_box[i, j] = enlarge(hessian_box[i, j], error.upper())
    defect = acb_mat([[int(i == j) for j in range(size)]
                     for i in range(size)])-preconditioner*hessian_box
    contraction = max([
        sum((abs(defect[i, j]) for j in range(size)), arb(0)).upper()
        for i in range(size)
    ])
    displacement = preconditioner*residual
    eta = max([abs(displacement[i, 0]).upper() for i in range(size)])
    total = eta+contraction*radius
    assert contraction < arb("0.01")
    assert total < radius
    result = {
        "rank": rank,
        "precision_bits": ctx.prec,
        "modular_mode_cutoff": count,
        "complex_polydisk_radius": str(radius),
        "normalized_force_tail_bound": str(force_tail.upper()),
        "normalized_hessian_row_tail_bound": str((2*derivative_tail).upper()),
        "preconditioned_center_residual_bound": str(eta),
        "contraction_norm_bound": str(contraction),
        "image_radius_bound": str(total.upper()),
        "certified_distance_to_critical_point": str((eta/(1-contraction)).upper()),
        "status": "Unique reflected critical point in the stated complex polydisk; by oddness this is a full trace-constrained critical point.",
    }
    print(json.dumps(result), flush=True)
    return result


def main():
    ctx.prec = 160
    base = Path(__file__).parent
    source = json.loads((base/"finite_beta_triangular_stationary.json").read_text())
    records = [certify(record) for record in source["record"]]
    output = {
        "scope": "Local finite-rank existence by complex Banach contraction only. No all-rank construction, asymptotic pressure, or physical-cycle contribution.",
        "record": records,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2)+"\n")


if __name__ == "__main__":
    main()
