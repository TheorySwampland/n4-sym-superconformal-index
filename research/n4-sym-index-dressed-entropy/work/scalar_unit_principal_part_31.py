"""Exact checks for the oriented scalar functional and endpoint positivity."""
from collections import defaultdict
from fractions import Fraction
import json
import math
from pathlib import Path

BASE = Path(__file__).resolve().parent


def adjoint_weights(n, m):
    zero = (0,)*n
    out = {zero: n-1}
    for i in range(n):
        for j in range(n):
            if i != j:
                v = [0]*n
                v[i], v[j] = m, -m
                out[tuple(v)] = 1
    return out


def product_weights(n, modes):
    out = {(0,)*n: 1}
    for m in modes:
        new = defaultdict(int)
        for v, a in out.items():
            for w, b in adjoint_weights(n, m).items():
                new[tuple(x+y for x, y in zip(v, w))] += a*b
        out = dict(new)
    return out


def flows(weight):
    n = len(weight)
    if n == 2:
        a = -weight[0]
        if a >= 0 and weight[1] == a:
            yield [a]
    elif n == 3:
        bound = -weight[0]
        for b in range(bound+1):
            a = bound-b
            c = a-weight[1]
            if c >= 0 and -b-c == -weight[2]:
                yield [a, b, c]
    else:
        raise ValueError("The exact checker uses ranks two and three.")


def moment(n, modes):
    out = defaultdict(int)
    for weight, mult in product_weights(n, modes).items():
        for flow in flows(weight):
            active = sum(x > 0 for x in flow)
            shift = sum(flow)-active
            for j in range(active+1):
                out[shift+j] += mult*math.comb(active,j)*(-1)**(active-j)
    if not out:
        return [0]
    return [out.get(j,0) for j in range(max(out)+1)]


def taylor_one(p):
    return [sum(p[l]*math.comb(l,j) for l in range(j,len(p)))
            for j in range(len(p))]


def convolution(a,b):
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out


def balanced_unit_part(n,p):
    d = [1]
    for k in range(2,n+1):
        factor = [0]*(2*k+1)
        factor[0], factor[-1] = 1,-1
        d = convolution(d,factor)
    td = taylor_one(d)
    assert td[:n-1] == [0]*(n-1)
    regular = td[n-1:]
    degree = n-2
    inv = [Fraction(1,regular[0])]
    for j in range(1,degree+1):
        inv.append(-sum(Fraction(regular[k])*inv[j-k]
                        for k in range(1,min(j,len(regular)-1)+1))/regular[0])
    numerator = taylor_one(p)
    # Coefficient of (z-1)^q divided by (z-1)^(N-1).
    jet = [sum(Fraction(numerator[k] if k<len(numerator) else 0)*inv[j-k]
               for k in range(j+1)) for j in range(degree+1)]
    return {n-1-j: value*(-1)**(n-1-j)
            for j,value in enumerate(jet) if value}


def main():
    moments = []
    for n in [2,3]:
        for modes in [[1],[2],[3],[1,1],[1,2],[2,2]]:
            p = moment(n,modes)
            t = taylor_one(p)
            assert min(t) >= 0
            if modes == [1]:
                assert p == [0]+[1]*(n-1)
            moments.append({"rank":n,"modes":modes,
                            "u_coefficient":p,"endpoint_coefficient":t})
    data = json.loads((BASE/"exact-scalar-extension-30.json").read_text())
    count = 0
    unit_data = []
    for ns,rows in data["numerator"].items():
        n = int(ns)
        for ks,p in rows.items():
            k = int(ks)
            t = taylor_one(p)
            assert min(t) >= 0
            part = balanced_unit_part(n,p)
            if k > 0 and n <= 3:
                assert not part
            count += 1
            unit_data.append({"rank":n,"transverse":k,
                              "unit_principal_part":{m:str(v) for m,v in part.items()}})
    result = {"oriented_moment_checks":len(moments),
              "balanced_endpoint_positivity_checks":count,
              "moment":moments,"unit_part":unit_data}
    (BASE/"scalar-unit-principal-part-31.json").write_text(
        json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items()
                      if k not in ["moment","unit_part"]},indent=2))


if __name__ == "__main__":
    main()
