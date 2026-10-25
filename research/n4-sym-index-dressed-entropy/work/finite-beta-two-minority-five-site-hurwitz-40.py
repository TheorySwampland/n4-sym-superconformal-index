# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0", "python-flint>=0.8"]
# ///
"""Exact Hurwitz certificate for the two-minority five-site Bloch norm.

Run with uv run <this-file>.  The optional --reuse-minor-file argument packages
already computed exact minor polynomials; it does not claim to recompute them.
The default mode computes every determinant over ZZ[s].  There is no rank,
frequency, coupling, or root scan.

For f(h)=a_0 h^8+...+a_8=R(s,1-h), H_ij=a_(2j-i+1) (zero-based i,j).
Hurwitz's criterion gives Re h<0 when a_0 and all leading minors are positive.
Primary source: A. Hurwitz, Math. Ann. 46 (1895), 273-284,
https://gdz.sub.uni-goettingen.de/download/pdf/PPN235181684_0046/LOG_0026.pdf
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import sympy as sp
from sympy.polys.matrices import DomainMatrix

s, u, h, y = sp.symbols("s u h y")


def branch_norm():
    """Return R=20736 P(y_1)P(y_2), retaining both accessory branches."""
    A = 9*u**2 - 340*u + 576
    B = -72*u**2 + 1540*u - 1728
    C = 144*(u - 1)*(u - 4)
    N0 = (
        82944*s**4 - 2488320*s**3*u + 3317760*s**3
        - 155520*s**2*u**3 + 21306240*s**2*u**2
        - 60963840*s**2*u + 42135552*s**2
        - 2880*s*u**4 - 29534400*s*u**3 + 218649600*s*u**2
        - 378224640*s*u + 191102976*s
        + 340020*u**5 - 1472580*u**4 - 58253040*u**3
        + 353007360*u**2 - 532500480*u + 238878720
    )
    N1 = 5*u*(u - 36)*(9*u - 16)*(
        864*s**2 + 16*s*u + 6912*s - 1889*u**2 + 6260*u + 5184
    )
    # F=A*y^2+B*y+C; N=82944*P=N0+N1*y.
    # Res_y(F,N)=A*N0^2-B*N0*N1+C*N1^2=331776*A*R.
    R = sp.cancel((A*N0**2 - B*N0*N1 + C*N1**2)/(331776*A))
    assert sp.denom(R) == 1
    R = sp.Poly(R, s, u, domain=sp.ZZ).as_expr()
    return A*y**2+B*y+C, N0+N1*y, R


def polynomial_record(expr):
    p = sp.Poly(sp.expand(expr), s, domain=sp.ZZ)
    content, primitive = p.primitive()
    coeff = [int(primitive.nth(j)) for j in range(primitive.degree()+1)]
    valuation = next(j for j, c in enumerate(coeff) if c)
    return {
        "degree": int(p.degree()),
        "content": int(content),
        "lowest_nonzero_power": valuation,
        "primitive_coefficients_ascending_s": coeff,
        "all_coefficients_nonnegative": all(c >= 0 for c in coeff),
        "all_coefficients_from_lowest_power_positive": all(c > 0 for c in coeff[valuation:]),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--reuse-minor-file", type=Path)
    parser.add_argument("--compare-resultant", type=Path)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    F, N, R = branch_norm()
    if args.compare_resultant:
        supplied = sp.sympify(args.compare_resultant.read_text(), locals={"s": s, "u": u})
        assert sp.expand(supplied - 331776*(u-36)*(9*u-16)*R) == 0
    f = sp.Poly(sp.expand(R.subs(u, 1-h)), h, domain=sp.ZZ[s])
    a = f.all_coeffs()
    assert f.degree() == 8 and a[0] == 57992400
    H = sp.Matrix(8, 8, lambda i, j: a[2*j-i+1] if 0 <= 2*j-i+1 <= 8 else 0)
    if args.reuse_minor_file:
        lines = [line for line in args.reuse_minor_file.read_text().splitlines() if line.strip()]
        assert len(lines) == 8
        minors = [sp.sympify(line, locals={"s": s}) for line in lines]
        generation = "packaged existing exact Hurwitz determinant output"
    else:
        minors = []
        for order in range(1, 9):
            matrix = DomainMatrix.from_Matrix(H[:order, :order])
            minors.append(matrix.domain.to_sympy(matrix.det()))
        generation = "computed exact Hurwitz determinants over ZZ[s]"
    records = [dict(order=j+1, **polynomial_record(d)) for j, d in enumerate(minors)]
    assert all(r["content"] > 0 for r in records)
    assert all(r["all_coefficients_nonnegative"] for r in records)
    assert all(r["all_coefficients_from_lowest_power_positive"] for r in records)
    assert [r["degree"] for r in records] == [1, 3, 6, 10, 15, 21, 28, 36]
    assert [r["lowest_nonzero_power"] for r in records] == [0, 0, 0, 0, 0, 0, 0, 1]
    assert sp.expand(minors[0] - a[1]) == 0
    assert sp.expand(minors[7] - a[8]*minors[6]) == 0
    payload = {
        "batch": 40,
        "generation": generation,
        "variables": {"s": "theta*(1-theta)", "u": "lambda^2", "h": "1-u", "y": "a^2"},
        "accessory_polynomial_F": str(F),
        "bloch_numerator_N_equals_82944_P": str(N),
        "norm_identity": "R=20736*P(s,u,y1)*P(s,u,y2), where F(yi,u)=0",
        "acoustic_factor": "det(H_theta)/det(K)=-s*P(s,u,y) for l=5",
        "resultant_identity": "Res_y(F,N)=331776*(u-36)*(9*u-16)*R",
        "degree_u_R": int(sp.degree(R, u)),
        "R_at_s_zero": str(sp.factor(R.subs(s, 0))),
        "R_at_u_one": str(sp.factor(R.subs(u, 1))),
        "hurwitz_matrix_entry": "H[i,j]=a[2*j-i+1] using zero-based indices and zero outside 0..8",
        "f_coefficients_descending_h": [polynomial_record(v) for v in a],
        "hurwitz_leading_minor": records,
        "criterion_source": "https://gdz.sub.uni-goettingen.de/download/pdf/PPN235181684_0046/LOG_0026.pdf",
        "conclusion": "For every real s>0 all roots u of R(s,u) satisfy Re(u)>1.",
        "scope": "This certifies the supplied complete two-branch Bloch norm; it does not replace the coefficient-pencil derivation of P or assert stability for other fractions.",
        "scan_used": False,
    }
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({
        "output": str(args.output),
        "minor_degrees": [r["degree"] for r in records],
        "minor_lowest_powers": [r["lowest_nonzero_power"] for r in records],
        "positive_coefficient_certificates": all(r["all_coefficients_nonnegative"] for r in records),
        "conclusion": payload["conclusion"],
    }, indent=2))


if __name__ == "__main__":
    main()
