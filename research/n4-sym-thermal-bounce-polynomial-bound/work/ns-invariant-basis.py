# /// script
# dependencies = ["numpy>=2.0"]
# ///
"""Finite invariant NSNS channel projectors for constant-F5 calculations.

Import via importlib or runpy; importing performs no verification or prior
research computation. All returned projectors are integer numerators.
The 44 arrays have shape (9,9,9,9), denominator180, and use the full
symmetric-matrix Frobenius metric. The84 arrays have shape (84,84),
denominator2, on lexicographic increasing spatial triples.

A unit reflected closed scalar is reflection*projector/sqrt(dimension).
Indices0..3 are AdS spatial; indices4..8 are sphere spatial.
"""
from itertools import combinations, product
import json
import numpy as np

TRIPLES = tuple(combinations(range(9), 3))
META_44 = (
    ("ads_tensor", 9, 1),
    ("sphere_tensor", 14, 1),
    ("mixed_tensor", 20, -1),
    ("relative_trace", 1, 1),
)
META_84 = (
    ("ads_three_form", 4, -1),
    ("ads_selfdual_sphere", 15, 1),
    ("ads_antiselfdual_sphere", 15, 1),
    ("ads_sphere_two_form", 40, -1),
    ("sphere_three_form", 10, 1),
)


def projectors_44_scaled():
    """Return(name->integer numerator, common denominator180)."""
    out = {name: np.zeros((9, 9, 9, 9), dtype=np.int64)
           for name, _, _ in META_44}
    def a(i, j):
        return int(i == j and i < 4)
    def s(i, j):
        return int(i == j and i >= 4)
    for i, j, k, l in product(range(9), repeat=4):
        out['ads_tensor'][i,j,k,l] = (90*(a(i,k)*a(j,l)+a(i,l)*a(j,k))
                                      -45*a(i,j)*a(k,l))
        out['sphere_tensor'][i,j,k,l] = (90*(s(i,k)*s(j,l)+s(i,l)*s(j,k))
                                         -36*s(i,j)*s(k,l))
        out['mixed_tensor'][i,j,k,l] = 90*(a(i,k)*s(j,l)+a(i,l)*s(j,k)
                                           +s(i,k)*a(j,l)+s(i,l)*a(j,k))
        out['relative_trace'][i,j,k,l] = (5*a(i,j)-4*s(i,j))*(5*a(k,l)-4*s(k,l))
    return out, 180


def permutation_sign(values):
    return -1 if sum(values[i] > values[j] for i in range(len(values))
                    for j in range(i + 1, len(values))) % 2 else 1


def projectors_84_scaled():
    """Return(name->integer numerator, common denominator2)."""
    out = {name: np.zeros((84, 84), dtype=np.int64)
           for name, _, _ in META_84}
    lookup = {triple: number for number, triple in enumerate(TRIPLES)}
    for number, triple in enumerate(TRIPLES):
        na = sum(index < 4 for index in triple)
        if na == 3:
            out['ads_three_form'][number, number] = 2
        elif na == 1:
            out['ads_sphere_two_form'][number, number] = 2
        elif na == 0:
            out['sphere_three_form'][number, number] = 2
        else:
            pair = triple[:2]
            sphere = triple[2]
            complement = tuple(index for index in range(4) if index not in pair)
            other = lookup[complement + (sphere,)]
            sign = permutation_sign(pair + complement)
            out['ads_selfdual_sphere'][number, number] = 1
            out['ads_antiselfdual_sphere'][number, number] = 1
            out['ads_selfdual_sphere'][number, other] = sign
            out['ads_antiselfdual_sphere'][number, other] = -sign
    return out, 2


def closed_scalar_channels():
    """Return the nine exact channels and normalization metadata.

    Each record's unit coefficient array is
    reflection*numerator/(denominator*sqrt(dimension)).
    """
    result = []
    for sector, factory, metadata in (
        (44, projectors_44_scaled, META_44),
        (84, projectors_84_scaled, META_84),
    ):
        arrays, denominator = factory()
        result.extend({'sector': sector, 'name': name, 'dimension': dimension,
                       'reflection': reflection, 'numerator': arrays[name],
                       'denominator': denominator}
                      for name, dimension, reflection in metadata)
    return result


def verify():
    p44, d44 = projectors_44_scaled()
    p84, d84 = projectors_84_scaled()
    for arrays, denominator, metadata in ((p44, d44, META_44), (p84, d84, META_84)):
        matrices = {name: arr.reshape(81,81) if arr.ndim == 4 else arr
                    for name, arr in arrays.items()}
        for name, dimension, reflection in metadata:
            p = matrices[name]
            assert np.array_equal(p, p.T)
            assert np.array_equal(p @ p, denominator * p)
            assert int(np.trace(p)) == denominator * dimension
            for other, q in matrices.items():
                if name != other:
                    assert not np.any(p @ q)
        total = sum(matrices.values())
        assert int(np.trace(total)) == denominator * sum(row[1] for row in metadata)
    total44 = sum(p44.values())
    expected44 = np.zeros_like(total44)
    for i,j,k,l in product(range(9), repeat=4):
        expected44[i,j,k,l] = 90*(int(i==k and j==l)+int(i==l and j==k))-20*int(i==j and k==l)
    assert np.array_equal(total44, expected44)
    assert np.array_equal(sum(p84.values()), 2*np.eye(84,dtype=np.int64))
    reflection = (-1,)*4 + (1,)*5
    for name, _, sign in META_44:
        reflected = p44[name] * np.array(reflection)[None,None,:,None] * np.array(reflection)[None,None,None,:]
        assert np.array_equal(reflected, sign*p44[name])
    triple_reflection = np.array([np.prod([reflection[i] for i in t]) for t in TRIPLES])
    for name, _, sign in META_84:
        assert np.array_equal(p84[name]*triple_reflection[None,:], sign*p84[name])
    return {'44': [{'name': n, 'dimension': d, 'reflection': r} for n,d,r in META_44],
            '84': [{'name': n, 'dimension': d, 'reflection': r} for n,d,r in META_84],
            'denominator_44': 180, 'denominator_84': 2,
            'orthogonal_idempotent_and_complete': True,
            'closed_invariant_dimension': 9}


if __name__ == '__main__':
    print(json.dumps(verify(), indent=2))
