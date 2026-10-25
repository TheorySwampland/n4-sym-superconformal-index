"""Canonical integral cone gauges from finite difference constraints.

The core solver uses only Python's standard library and sparse integer
polynomials.  Run the demonstration with ``uv run --with sympy <this-file>``;
sympy is used only to read an already-saved batch-38 polynomial artifact.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass
import json
from pathlib import Path


Polynomial = dict[tuple[int, int], int]
ROOT = (-1, -1)


def clean(value: Polynomial) -> Polynomial:
    return {degree: int(coefficient) for degree, coefficient in value.items()
            if coefficient}


def linear(*terms: tuple[int, Polynomial]) -> Polynomial:
    result = defaultdict(int)
    for scalar, polynomial in terms:
        for degree, coefficient in polynomial.items():
            result[degree] += scalar * coefficient
    return clean(dict(result))


def shift(polynomial: Polynomial, a: int, b: int) -> Polynomial:
    return {(i + a, j + b): coefficient
            for (i, j), coefficient in polynomial.items()}


def dimensions(A: Polynomial, B: Polynomial) -> tuple[int, int]:
    support = set(A) | set(B) | {(0, 0)}
    return max(i for i, j in support), max(j for i, j in support)


def signed_gauge(A: Polynomial, B: Polynomial
                 ) -> tuple[Polynomial, Polynomial, Polynomial]:
    """Construct one integral polynomial gauge whenever A(1,1)=B(1,1)."""
    if sum(A.values()) != sum(B.values()):
        raise ValueError("The two component multiplicities are unequal.")
    H, U = dimensions(A, B)
    difference = linear((1, A), (-1, B))
    at_h_one = {j: sum(difference.get((i, j), 0) for i in range(H + 1))
                for j in range(U + 1)}
    S = {}
    cumulative = 0
    for j in range(U):
        cumulative -= at_h_one[j]
        S[0, j] = cumulative
    R = {}
    for j in range(U + 1):
        cumulative = -at_h_one[j]
        for i in range(H):
            cumulative += difference.get((i, j), 0)
            R[i, j] = cumulative
    R, S = clean(R), clean(S)
    C = linear((1, A), (-1, R), (-1, shift(S, 0, 1)))
    assert linear((1, C), (1, shift(R, 1, 0)), (1, S)) == B
    return C, R, S


@dataclass(frozen=True)
class Edge:
    source: tuple[int, int]
    target: tuple[int, int]
    weight: int
    generator: str
    coefficient: tuple[int, int]


def constraint_graph(H: int, U: int, C: Polynomial, R: Polynomial,
                     S: Polynomial) -> tuple[list[tuple[int, int]], list[Edge]]:
    vertices = [ROOT] + [(i, j) for i in range(H) for j in range(U)]

    def vertex(i: int, j: int) -> tuple[int, int]:
        return (i, j) if 0 <= i < H and 0 <= j < U else ROOT

    edges = []
    for i in range(H + 1):
        for j in range(U + 1):
            v = vertex(i, j)
            edges.append(Edge(v, vertex(i - 1, j - 1), C.get((i, j), 0),
                              "C", (i, j)))
            edges.append(Edge(vertex(i, j - 1), v, R.get((i, j), 0),
                              "R", (i, j)))
            edges.append(Edge(vertex(i - 1, j), v, S.get((i, j), 0),
                              "S", (i, j)))
    return vertices, edges


def shortest_path(vertices: list[tuple[int, int]], edges: list[Edge]
                  ) -> tuple[dict[tuple[int, int], int] | None, list[Edge]]:
    """Bellman--Ford, returning either exact distances or a negative cycle."""
    distance = {ROOT: 0}
    predecessor = {}
    updated = None
    for iteration in range(len(vertices)):
        updated = None
        for edge in edges:
            if edge.source not in distance:
                continue
            candidate = distance[edge.source] + edge.weight
            if edge.target not in distance or candidate < distance[edge.target]:
                distance[edge.target] = candidate
                predecessor[edge.target] = edge
                updated = edge.target
        if updated is None:
            assert set(distance) == set(vertices)
            assert distance[ROOT] == 0
            return distance, []
    assert updated is not None
    vertex = updated
    for _ in vertices:
        vertex = predecessor[vertex].source
    first = vertex
    cycle = []
    while True:
        edge = predecessor[vertex]
        cycle.append(edge)
        vertex = edge.source
        if vertex == first:
            break
    cycle.reverse()
    assert all(edge.target == cycle[(i + 1) % len(cycle)].source
               for i, edge in enumerate(cycle))
    assert sum(edge.weight for edge in cycle) < 0
    return None, cycle


def apply_gauge(C: Polynomial, R: Polynomial, S: Polynomial,
                f: Polynomial) -> tuple[Polynomial, Polynomial, Polynomial]:
    return (
        linear((1, C), (1, f), (-1, shift(f, 1, 1))),
        linear((1, R), (-1, f), (1, shift(f, 0, 1))),
        linear((1, S), (-1, f), (1, shift(f, 1, 0))),
    )


def check_cone(A: Polynomial, B: Polynomial,
               cone: tuple[Polynomial, Polynomial, Polynomial]) -> None:
    C, R, S = cone
    assert all(coefficient >= 0 for polynomial in cone
               for coefficient in polynomial.values())
    assert linear((1, C), (1, R), (1, shift(S, 0, 1))) == A
    assert linear((1, C), (1, shift(R, 1, 0)), (1, S)) == B


def solve(A: Polynomial, B: Polynomial,
          initial: tuple[Polynomial, Polynomial, Polynomial] | None = None
          ) -> dict:
    """Return two canonical extremal cones, or an exact negative-cycle witness."""
    A, B = clean(A), clean(B)
    if any(i < 0 or j < 0 or coefficient < 0
           for polynomial in (A, B) for (i, j), coefficient in polynomial.items()):
        raise ValueError("The components must be nonnegative integer polynomials.")
    C, R, S = initial if initial is not None else signed_gauge(A, B)
    assert linear((1, C), (1, R), (1, shift(S, 0, 1))) == A
    assert linear((1, C), (1, shift(R, 1, 0)), (1, S)) == B
    H, U = dimensions(A, B)
    # The graph uses a support-normalized signed gauge.  This is automatic for
    # signed_gauge() and for the HHL gauges used in the accompanying artifact.
    assert all(0 <= i <= H and 0 <= j <= U for i, j in C)
    assert all(0 <= i < H and 0 <= j <= U for i, j in R)
    assert all(0 <= i <= H and 0 <= j < U for i, j in S)
    vertices, edges = constraint_graph(H, U, C, R, S)
    upper, cycle = shortest_path(vertices, edges)
    if upper is None:
        return {"feasible": False, "H": H, "U": U,
                "cycle": [asdict(edge) for edge in cycle],
                "cycle_weight": sum(edge.weight for edge in cycle)}
    reversed_edges = [Edge(edge.target, edge.source, edge.weight,
                           edge.generator, edge.coefficient) for edge in edges]
    lower_distance, reverse_cycle = shortest_path(vertices, reversed_edges)
    assert lower_distance is not None and not reverse_cycle
    upper_f = clean({v: upper[v] for v in vertices if v != ROOT})
    lower_f = clean({v: -lower_distance[v] for v in vertices if v != ROOT})
    upper_cone = apply_gauge(C, R, S, upper_f)
    lower_cone = apply_gauge(C, R, S, lower_f)
    check_cone(A, B, upper_cone)
    check_cone(A, B, lower_cone)
    return {"feasible": True, "H": H, "U": U,
            "upper_potential": upper_f, "lower_potential": lower_f,
            "upper_cone": upper_cone, "lower_cone": lower_cone}


def encode(polynomial: Polynomial) -> list[list[int]]:
    return [[i, j, coefficient] for (i, j), coefficient
            in sorted(polynomial.items())]


def serializable(result: dict) -> dict:
    converted = dict(result)
    if result["feasible"]:
        for name in ("upper_potential", "lower_potential"):
            converted[name] = encode(result[name])
        for name in ("upper_cone", "lower_cone"):
            converted[name] = {label: encode(polynomial)
                               for label, polynomial in zip("CRS", result[name])}
    return converted


def demonstration() -> None:
    import sympy as sympy

    h, u = sympy.symbols("h u")

    def parse(expression: str) -> Polynomial:
        return {degree: int(coefficient) for degree, coefficient in
                sympy.Poly(sympy.sympify(expression), h, u).terms()}

    saved = json.loads(Path(__file__).with_name(
        "ward_native_hhl_gauge_obstruction_38.json").read_text())
    A, B = parse(saved["A"]), parse(saved["B"])
    initial = tuple(parse(saved[name]) for name in ("C0", "R0", "S0"))
    physical = solve(A, B, initial)
    assert physical["feasible"]
    other_start = solve(A, B)
    assert physical["upper_cone"] == other_start["upper_cone"]
    assert physical["lower_cone"] == other_start["lower_cone"]

    # Native reversal of the exact alternating inverse-system obstruction
    # Atilde=1+h*t+t**2, Btilde=h+t+h*t**2, recorded in batch 37.
    obstruction = solve({(0, 0): 1, (1, 1): 1, (0, 2): 1},
                        {(1, 0): 1, (0, 1): 1, (1, 2): 1})
    assert not obstruction["feasible"]

    # Boundary family with no potential vertices, checking the degenerate case.
    boundary = solve({(0, 0): 1, (1, 0): 1},
                     {(1, 0): 1, (2, 0): 1})
    assert boundary["feasible"]
    result = {
        "purpose": "Exact algorithm checks on existing inputs; no new endpoint scan",
        "physical_partition": saved["partition"],
        "physical": serializable(physical),
        "initial_gauge_independence": True,
        "inverse_system_obstruction": serializable(obstruction),
        "boundary": serializable(boundary),
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print("Existing physical gauge repaired; both extremal cones are exact.")
    print("Changing the signed starting gauge gives the same extremal cones.")
    print("Known noncone input returns a negative cycle of weight",
          obstruction["cycle_weight"])


if __name__ == "__main__":
    demonstration()
