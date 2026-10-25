"""Exact two-path bridge checks at rank two, with no rank scan."""

from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path


def addable(rows, index):
    return index == 0 or rows[index] < rows[index - 1]


def added(rows, index):
    result = list(rows)
    result[index] += 1
    return tuple(result)


def pieri(rows, index, p, t):
    if not addable(rows, index):
        return F(0)
    coefficient = F(1)
    for above in range(index):
        gap = rows[above] - rows[index]
        distance = index - above
        coefficient *= (1-p**gap*t**(distance-1))*(1-p**(gap-1)*t**(distance+1))
        coefficient /= (1-p**gap*t**distance)*(1-p**(gap-1)*t**distance)
    return coefficient


def stable_b(rows, p, t):
    result = F(1)
    for row, width in enumerate(rows):
        for column in range(width):
            arm = width-column-1
            leg = sum(other > column for other in rows[row+1:])
            result *= (1-p**arm*t**(leg+1))/(1-p**(arm+1)*t**leg)
    return result


def finite_r(rows, p, t):
    rank = len(rows)
    result = F(1)
    for row, width in enumerate(rows):
        for k in range(width):
            result *= (1-p**k*t**(rank-row))/(1-p**(k+1)*t**(rank-row-1))
    return result


def a(ratio, p, t):
    return (1-t*ratio)*(1-p/t*ratio)/((1-ratio)*(1-p*ratio))


def weight(rows, index, p, t):
    rank = len(rows)
    x = [p**degree*t**(rank-row-1) for row,degree in enumerate(rows)]
    result = F(1)
    for other in range(rank):
        if other != index:
            result *= a(x[index]/x[other],p,t)
    return result


def current(rows, p, t):
    return sum(weight(rows,index,p,t) for index in range(len(rows)))


def verify(rows, p, t):
    rank = len(rows)
    paths = {}
    coefficients = Counter()
    for first in range(rank):
        if not addable(rows,first):
            continue
        middle = added(rows,first)
        for second in range(rank):
            if not addable(middle,second):
                continue
            final = added(middle,second)
            amplitude = pieri(rows,first,p,t)*pieri(middle,second,p,t)
            coefficients[final] += amplitude
            paths[f"{first+1},{second+1}"] = {
                "final": final,
                "amplitude": str(amplitude),
            }
    actual = sum(
        coefficient**2*stable_b(rows,p,t)/stable_b(final,p,t)
        *finite_r(final,p,t)/finite_r(rows,p,t)
        for final,coefficient in coefficients.items()
    )
    wi = [weight(rows,index,p,t) for index in range(rank)]
    w = sum(wi)
    chain = sum(
        wi[index]*current(added(rows,index),p,t)
        for index in range(rank) if addable(rows,index)
    )
    cross = w*w-sum(value*value for value in wi)
    assert actual == chain+cross
    return {
        "partition": rows,
        "one_box_weight": [str(value) for value in wi],
        "W": str(w),
        "actual_second_mark_kernel": str(actual),
        "forward_chain_PW": str(chain),
        "cross_path_term": str(cross),
        "W_squared": str(w*w),
        "actual_minus_W_squared": str(actual-w*w),
        "path": paths,
        "identity_verified": True,
    }


def main():
    p = F(1,2)
    inside = [verify(rows,p,F(1,3)) for rows in ((0,0),(1,0))]
    wall = [verify(rows,p,F(-2)) for rows in ((0,0),(1,0))]
    assert inside[0]["actual_second_mark_kernel"] == "76/55"
    assert inside[1]["cross_path_term"] == "408/275"
    assert wall[0]["actual_minus_W_squared"] == "1/16"
    assert wall[1]["cross_path_term"] == "1/8"
    htop = F(1,9)
    rownorm = finite_r((1,0),p,F(-2))
    discrepancy = htop*rownorm*F(wall[1]["cross_path_term"])
    assert discrepancy == F(-1,48)
    result = {
        "rank": 2,
        "nome": "1/2",
        "inside_parameter": "t=1/3",
        "inside": inside,
        "antipodal_parameter": "t=-2, depth=1",
        "antipodal": wall,
        "highest_vacuum_actual_minus_W_squared": str(htop*F(wall[0]["actual_minus_W_squared"])),
        "highest_u_coefficient_actual_minus_forward_chain": str(discrepancy),
        "normalized_second_mark_u_discrepancy": "-3/8",
        "status": "Exact rational path identity and complete low-degree discrepancy.",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()
