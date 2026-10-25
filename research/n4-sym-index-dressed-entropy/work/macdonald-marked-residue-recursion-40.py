"""Bounded exact checks for decorated Cartan and thermal block identities."""

from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
import json
from pathlib import Path

import sympy as sp


P, T = F(1, 2), F(1, 3)


def partition(degree, rank, ceiling=None):
    if rank == 0:
        if degree == 0:
            yield ()
        return
    ceiling = degree if ceiling is None else min(ceiling, degree)
    for first in range(ceiling, -1, -1):
        for rest in partition(degree-first, rank-1, first):
            yield (first,) + rest


def content(rows, index):
    return P**rows[index] * T**(len(rows)-index-1)


def addable(rows, index):
    return index == 0 or rows[index] < rows[index-1]


def removable(rows, index):
    return rows[index] > (rows[index+1] if index+1 < len(rows) else 0)


def shifted(rows, index, step):
    result = list(rows)
    result[index] += step
    return tuple(result)


@lru_cache(None)
def pieri(rows, index):
    if not addable(rows, index):
        return F(0)
    result = F(1)
    for above in range(index):
        gap, distance = rows[above]-rows[index], index-above
        result *= (1-P**gap*T**(distance-1))*(1-P**(gap-1)*T**(distance+1))
        result /= (1-P**gap*T**distance)*(1-P**(gap-1)*T**distance)
    return result


@lru_cache(None)
def weight(rows, index):
    result = F(1)
    for other in range(len(rows)):
        if other != index:
            ratio = content(rows, index)/content(rows, other)
            result *= (1-T*ratio)*(1-P/T*ratio)/((1-ratio)*(1-P*ratio))
    return result


@lru_cache(None)
def finite_r(rows):
    result = F(1)
    for index, width in enumerate(rows):
        for k in range(width):
            result *= (1-P**k*T**(len(rows)-index))/(1-P**(k+1)*T**(len(rows)-index-1))
    return result


def act(state, kind, decoration):
    result = defaultdict(F)
    for rows, coefficient in state.items():
        for index in range(len(rows)):
            if kind == "E" and addable(rows, index):
                target = shifted(rows, index, 1)
                result[target] += coefficient*pieri(rows, index)*decoration(content(rows, index))
            elif kind == "A" and removable(rows, index):
                target = shifted(rows, index, -1)
                result[target] += coefficient*weight(target, index)/pieri(target, index)*decoration(content(target, index))
    return {rows: value for rows, value in result.items() if value}


def word(rows, operators):
    state = {rows: F(1)}
    for kind, decoration in reversed(operators):
        state = act(state, kind, decoration)
    return state


def diagonal(rows, operators):
    return word(rows, operators).get(rows, F(0))


def product_phi(rows, phi):
    result = F(1)
    for index in range(len(rows)):
        result *= phi(content(rows, index))
    return result


def main():
    f = lambda x: (1+2*x)/(1+3*x)
    g = lambda x: 1+x*x
    z = sp.Symbol("z")
    p, t = sp.Rational(P.numerator, P.denominator), sp.Rational(T.numerator, T.denominator)
    h = (1+2*z)*(1+z*z)/(1+3*z)
    constant = t*(p-1)/((t-1)*(p-t))
    cartan = []
    residue = []
    for rank in (1, 2, 3):
        for degree in range(4):
            for rows in partition(degree, rank):
                ae = word(rows, [("A", f), ("E", g)])
                ea = word(rows, [("E", g), ("A", f)])
                difference = {target: ae.get(target, F(0))-ea.get(target, F(0)) for target in set(ae)|set(ea)}
                assert all(value == 0 for target, value in difference.items() if target != rows)
                expected = sum(weight(rows, i)*f(content(rows, i))*g(content(rows, i)) for i in range(rank) if addable(rows, i))
                expected -= sum(weight(shifted(rows, i, -1), i)*f(content(rows, i)/P)*g(content(rows, i)/P) for i in range(rank) if removable(rows, i))
                assert difference.get(rows, F(0)) == expected
                cartan.append({"rank": rank, "partition": rows, "diagonal": str(expected)})
                if degree == 2:
                    q = sp.prod(z-sp.Rational(content(rows, i)) for i in range(rank))
                    current = sp.cancel(q.subs(z,t*z)*q.subs(z,p*z/t)/(q*q.subs(z,p*z)))
                    integrand = sp.cancel(h*current/z)
                    external = sum(sp.residue(integrand,z,point) for point in (sp.Integer(0),1/p,-sp.Rational(1,3)))
                    infinity = -sp.residue(integrand.subs(z,1/z)/z**2,z,0)
                    check = sp.factor(-constant*(external+infinity))
                    assert check == sp.Rational(expected)
                    residue.append({"rank": rank, "partition": rows, "diagonal": str(check)})
    thermal = []
    for marks in (2, 3):
        for label, phi in (("unit", lambda x: F(1)), ("rational", lambda x: (1+5*x)/(1+7*x))):
            raising = [("E", g)]*marks
            lowering = [("A", f)]*marks
            edge_ratio = lambda x: (1-T*x)/(1-P*x)*phi(P*x)/phi(x)
            for degree in range(4):
                left = sum(finite_r(rows)*product_phi(rows,phi)*diagonal(rows,lowering+raising) for rows in partition(degree,2))
                right = F(0)
                for n in range(degree//marks+1):
                    decorated = lambda x, n=n: g(x)*edge_ratio(x)**n
                    dressed = [("E",decorated)]*marks
                    for rows in partition(degree-marks*n,2):
                        right += finite_r(rows)*product_phi(rows,phi)*(diagonal(rows,lowering+dressed)-diagonal(rows,dressed+lowering))
                assert left == right
                thermal.append({"rank":2,"marks":marks,"weight":label,"degree":degree,"value":str(left)})
    result = {"status":"passed", "parameters":{"p":"1/2","t":"1/3"}, "cartan_check_count":len(cartan), "external_residue_check_count":len(residue), "thermal_block_check_count":len(thermal), "cartan":cartan,"residue":residue,"thermal":thermal}
    Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({key:value for key,value in result.items() if key not in ("cartan","residue","thermal")},indent=2))


if __name__ == "__main__":
    main()
