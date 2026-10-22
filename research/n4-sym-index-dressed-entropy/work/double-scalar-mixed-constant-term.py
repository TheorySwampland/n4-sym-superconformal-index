#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Exact small-rank mixed scalar constant term, using rational residues.

Run with:
    uv run research/n4-sym-index-dressed-entropy/work/double-scalar-mixed-constant-term.py

The normalization is
    K_N = (1/N!) CT prod_{i != j}
          (1-z_i/z_j)(1-c*z_i/z_j)
          / ((1-a*z_i/z_j)(1-b*z_i/z_j)).
For |a|, |b| < 1 the poles used below are precisely the poles inside
the unit circles; c is a polynomial numerator parameter. Formulas then
extend as rational identities. The mixed relation is c=a/b (a=b*c).

Only bare constant terms are computed: no physical source or trace
constraint is inserted. The N=4 calculation at the end is a formal local
leading density, not an estimate of the complete physical integral.
"""

import sympy as sp

a, b, c, x, y, z = sp.symbols("a b c x y z")


def pair(v):
    """Product of the two oriented factors for one unordered pair."""
    return ((1-v)*(1-c*v)*(v-1)*(v-c)
            / ((1-a*v)*(1-b*v)*(v-a)*(v-b)))


def simple_residue(expression, variable, pole):
    """Cancel before substituting so the removable 0/0 is evaluated."""
    return sp.factor(sp.cancel(expression*(variable-pole)).subs(variable, pole))


def rank_two():
    integrand = pair(x)/x
    value = sp.factor(sum(simple_residue(integrand, x, p)
                          for p in (0, a, b))/2)
    expected = ((1+c+c**2-c*(a+b+a*b))
                / ((1+a)*(1+b)*(1-a*b)))
    assert sp.cancel(value-expected) == 0
    return value


def rank_three():
    # Fix z_3=1. Integrate x=z_1/z_3 before y=z_2/z_3.
    # The poles a*y,b*y lie inside |x|=1 when |y|=1.
    first = pair(x)*pair(x/y)/x
    inner = sp.factor(sum(simple_residue(first, x, p)
                          for p in (0, a, b, a*y, b*y)))
    outer = sp.factor(inner*pair(y)/y/6)
    # Summing x residues cancels apparent a/b and b/a poles. All remaining
    # interior y poles are the following monomials, as the denominator
    # factorization confirms; the reciprocal monomials are exterior.
    denominator = sp.denom(outer)
    allowed = (y*(y-a)*(y-b)*(y-a*a)*(y-b*b)*(y-a*b)
               *(1-a*y)*(1-b*y)*(1-a*a*y)*(1-b*b*y)*(1-a*b*y))
    assert not sp.cancel(denominator/allowed).has(y)
    return sp.factor(sum(simple_residue(outer, y, p)
                         for p in (0, a, b, a*a, b*b, a*b)))


def mixed_pole(value):
    mixed = sp.factor(value.subs(c, a/b))
    coefficient = sp.factor(sp.cancel((1-a*b)*mixed).subs(b, 1/a))
    return mixed, coefficient


def rank_four_local_moment():
    # q=a*b=1-epsilon, c=a^2/q; ladder populations (1,2,1).
    # Re x=Re y=p in (1/2,1), Re z=2p. The leading density is
    # (x-y)^2 (z-1) F_z(x) F_z(y), with F below.
    # Closing x to the left encloses 0 and z-1. Moments through degree 2
    # decay at infinity sufficiently to close their contour.
    f = 1/(x*(1-x)*(z-x)*(1-z+x))
    moment = [sp.factor(sum(simple_residue(x**j*f, x, p)
                             for p in (0, z-1))) for j in range(3)]
    reduced = sp.factor(2*(z-1)*(moment[0]*moment[2]-moment[1]**2))
    assert sp.cancel(reduced-(1/z+1/(z-2))) == 0
    # This remaining z integral is not absolutely convergent. With
    # symmetric vertical truncation it vanishes: the two simple kernels
    # have opposite half-residue limits. Closing z and discarding its
    # infinity arc would give an incorrect nonzero coefficient.
    return moment, reduced


def main():
    k2 = rank_two()
    print("K_2 =", k2, flush=True)
    _, residue2 = mixed_pole(k2)
    print("mixed lim_(ab -> 1) (1-ab) K_2 =", residue2, flush=True)
    print("Computing K_3 by exact iterated residue...", flush=True)
    k3 = rank_three()
    print("generic K_3 denominator =", sp.factor(sp.denom(k3)), flush=True)
    double = sp.factor(sp.cancel((1-a*b)**2*k3).subs(b, 1/a))
    print("generic lim_(ab -> 1) (1-ab)^2 K_3 =", double, flush=True)
    mixed3, residue3 = mixed_pole(k3)
    print("mixed K_3 denominator =", sp.factor(sp.denom(mixed3)), flush=True)
    print("mixed lim_(ab -> 1) (1-ab) K_3 =", residue3, flush=True)
    assert sp.cancel(residue3-a**4*residue2) == 0
    moment, reduced = rank_four_local_moment()
    print("formal N=4 local x moments =", moment, flush=True)
    print("formal N=4 reduced local density =", reduced, flush=True)
    print("Its symmetrically truncated vertical z integral vanishes.", flush=True)


if __name__ == "__main__":
    main()
