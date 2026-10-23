"""Finite tridegree cohomology of the full N=2 skew-current complex.

Run with ``uv run <this-file> --q <degree> --u <degree> --h <degree>``.
No dependencies. Modular ranks give exact upper bounds on characteristic-zero
Betti numbers at the chosen integral parameter point. Invariant multiplicities
use the sl_2 weight-zero minus weight-two formula; nonzero answers require a
characteristic-zero follow-up before being treated as a mathematical witness.
"""

from collections import defaultdict
from itertools import combinations, combinations_with_replacement, product
import argparse
import json


PRIME = 1000003


def add_poly(out, term, value):
    out[term] = (out.get(term, 0) + value) % PRIME
    if not out[term]:
        del out[term]


def mul_monomial(left, right):
    lb, lo = left
    rb, ro = right
    if set(lo).intersection(ro):
        return None, 0
    sign = (-1) ** sum(x > y for x in lo for y in ro)
    return (tuple(sorted(lb + rb)), tuple(sorted(lo + ro))), sign


def mul_poly(left, right):
    out = {}
    for ka, va in left.items():
        for kb, vb in right.items():
            key, sign = mul_monomial(ka, kb)
            if sign:
                add_poly(out, key, sign * va * vb)
    return out


def matrix_product(left, right):
    out = [[{} for _ in range(2)] for _ in range(2)]
    for i, j, k in product(range(2), repeat=3):
        for key, value in mul_poly(left[i][k], right[k][j]).items():
            add_poly(out[i][j], key, value)
    return out


def matrix_add(target, source, scale=1):
    for i, j in product(range(2), repeat=2):
        for key, value in source[i][j].items():
            add_poly(target[i][j], key, scale * value)


class Complex:
    def __init__(self, qdegree, udegree, hdegree, a=2, b=3, kappa=5):
        self.bounds = qdegree, udegree, hdegree
        self.a, self.b, self.kappa = a, b, kappa
        self.variable = []
        self.lookup = {}
        for family in ("X", "Y", "theta"):
            for mode in range(hdegree + 1):
                for i, j in product(range(2), repeat=2):
                    q = int(family != "Y")
                    u = int(family != "X")
                    odd = family == "theta"
                    weight = 2 * (j - i)
                    self.append(family, mode, (i, j), (q, u, mode), weight, odd)
        for mode in range(1, hdegree + 1):
            for label, weight in (("H", 0), ("E", 2), ("F", -2)):
                self.append("c", mode, label, (0, 0, mode), weight, True)
        self.dvar = {index: {} for index in range(len(self.variable))}
        self.prepare_differential()

    def append(self, family, mode, label, degree, weight, odd):
        index = len(self.variable)
        self.lookup[family, mode, label] = index
        self.variable.append((family, mode, label, degree, weight, odd))

    def atom(self, index, scale=1):
        return {((), (index,)) if self.variable[index][-1] else ((index,), ()): scale % PRIME}

    def matrix(self, family, mode):
        if family == "c":
            h = self.lookup[family, mode, "H"]
            e = self.lookup[family, mode, "E"]
            f = self.lookup[family, mode, "F"]
            return [[self.atom(h), self.atom(e)], [self.atom(f), self.atom(h, -1)]]
        return [[self.atom(self.lookup[family, mode, (i, j)]) for j in range(2)] for i in range(2)]

    def prepare_differential(self):
        H = self.bounds[2]
        for n in range(H + 1):
            for family, speed in (("X", self.a), ("Y", self.b), ("theta", self.a * self.b)):
                out = [[{} for _ in range(2)] for _ in range(2)]
                if family == "theta":
                    for i in range(n + 1):
                        j = n - i
                        matrix_add(out, matrix_product(self.matrix("X", i), self.matrix("Y", j)), self.a ** j)
                        matrix_add(out, matrix_product(self.matrix("Y", i), self.matrix("X", j)), -self.kappa * self.b ** j)
                for m in range(1, n + 1):
                    matrix_add(out, matrix_product(self.matrix("c", m), self.matrix(family, n - m)))
                    sign = 1 if family == "theta" else -1
                    matrix_add(out, matrix_product(self.matrix(family, n - m), self.matrix("c", m)), sign * speed ** m)
                for i, j in product(range(2), repeat=2):
                    self.dvar[self.lookup[family, n, (i, j)]] = out[i][j]
        for n in range(1, H + 1):
            out = [[{} for _ in range(2)] for _ in range(2)]
            for i in range(1, n):
                matrix_add(out, matrix_product(self.matrix("c", i), self.matrix("c", n - i)))
            self.dvar[self.lookup["c", n, "H"]] = out[0][0]
            self.dvar[self.lookup["c", n, "E"]] = out[0][1]
            self.dvar[self.lookup["c", n, "F"]] = out[1][0]

    def differential(self, monomial):
        boson, odd = monomial
        out = {}
        for index in set(boson):
            remaining = list(boson)
            remaining.remove(index)
            coefficient = boson.count(index)
            for term, value in self.dvar[index].items():
                key, sign = mul_monomial(term, (tuple(remaining), odd))
                if sign:
                    add_poly(out, key, coefficient * sign * value)
        for position, index in enumerate(odd):
            remaining = odd[:position] + odd[position + 1:]
            for term, value in self.dvar[index].items():
                key, sign = mul_monomial(term, (boson, remaining))
                if sign:
                    add_poly(out, key, (-1) ** position * sign * value)
        return out

    def verify_square(self):
        for index in self.dvar:
            out = {}
            for key, value in self.dvar[index].items():
                for target, scale in self.differential(key).items():
                    add_poly(out, target, value * scale)
            if out:
                raise AssertionError((self.variable[index], out))

    def metadata(self, indices):
        q = u = h = weight = 0
        for index in indices:
            degree = self.variable[index][3]
            q += degree[0]
            u += degree[1]
            h += degree[2]
            weight += self.variable[index][4]
        return q, u, h, weight

    def bases(self):
        Q, U, H = self.bounds
        groups = {family: [i for i, item in enumerate(self.variable) if item[0] == family]
                  for family in ("X", "Y", "theta", "c")}
        ghosts = defaultdict(list)
        # Dynamic exterior enumeration, retaining only modes up to the target.
        ghost_list = [((), 0, 0)]
        for index in groups["c"]:
            mode = self.variable[index][1]
            weight = self.variable[index][4]
            ghost_list += [(seq + (index,), h + mode, w + weight)
                           for seq, h, w in ghost_list if h + mode <= H]
        for seq, h, weight in ghost_list:
            ghosts[h].append((seq, weight))
        result = defaultdict(list)
        for number_theta in range(min(Q, U) + 1):
            for theta in combinations(groups["theta"], number_theta):
                _, _, ht, wt = self.metadata(theta)
                if ht > H:
                    continue
                for xx in combinations_with_replacement(groups["X"], Q - number_theta):
                    _, _, hx, wx = self.metadata(xx)
                    if ht + hx > H:
                        continue
                    for yy in combinations_with_replacement(groups["Y"], U - number_theta):
                        _, _, hy, wy = self.metadata(yy)
                        remaining = H - ht - hx - hy
                        if remaining < 0:
                            continue
                        for cc, wc in ghosts[remaining]:
                            weight = wt + wx + wy + wc
                            if weight in (0, 2):
                                degree = len(cc) - number_theta
                                result[weight, degree].append((tuple(sorted(xx + yy)), theta + cc))
        return dict(result)


def sparse_rank(columns):
    pivot = {}
    for original in columns:
        column = dict(original)
        while column:
            row = min(column)
            scale = column[row]
            if row not in pivot:
                inverse = pow(scale, PRIME - 2, PRIME)
                pivot[row] = {i: value * inverse % PRIME for i, value in column.items()}
                break
            for i, value in pivot[row].items():
                new = (column.get(i, 0) - scale * value) % PRIME
                if new:
                    column[i] = new
                else:
                    column.pop(i, None)
    return len(pivot)


def calculate(qdegree, udegree, hdegree, a, b, kappa):
    complex_ = Complex(qdegree, udegree, hdegree, a, b, kappa)
    complex_.verify_square()
    bases = complex_.bases()
    rank = {}
    dimensions = {key: len(value) for key, value in bases.items()}
    for weight, degree in sorted(bases):
        target = {value: i for i, value in enumerate(bases.get((weight, degree + 1), []))}
        columns = []
        for monomial in bases[weight, degree]:
            differential = complex_.differential(monomial)
            columns.append({target[key]: value for key, value in differential.items()})
        rank[weight, degree] = sparse_rank(columns)
    cohomology = {}
    for key, dimension in dimensions.items():
        weight, degree = key
        cohomology[key] = dimension - rank.get(key, 0) - rank.get((weight, degree - 1), 0)
        assert cohomology[key] >= 0
    degrees = sorted({degree for _, degree in bases})
    invariant = {degree: cohomology.get((0, degree), 0) - cohomology.get((2, degree), 0)
                 for degree in degrees}
    assert all(value >= 0 for value in invariant.values())
    return {
        "N": 2,
        "q_u_h_degree": [qdegree, udegree, hdegree],
        "parameter_a_b_kappa": [a, b, kappa],
        "prime": PRIME,
        "differential_squared_zero": True,
        "chain_dimensions_weight_degree": [[*key, value] for key, value in sorted(dimensions.items())],
        "differential_rank_weight_degree": [[*key, value] for key, value in sorted(rank.items())],
        "invariant_betti_by_total_cohomological_degree": invariant,
        "invariant_euler": sum((-1) ** degree * value for degree, value in invariant.items()),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--q", type=int, default=1)
    parser.add_argument("--u", type=int, default=1)
    parser.add_argument("--h", type=int, default=2)
    parser.add_argument("--a", type=int, default=2)
    parser.add_argument("--b", type=int, default=3)
    parser.add_argument("--kappa", type=int, default=5)
    args = parser.parse_args()
    print(json.dumps(calculate(args.q, args.u, args.h, args.a, args.b, args.kappa), indent=2))


if __name__ == "__main__":
    main()
