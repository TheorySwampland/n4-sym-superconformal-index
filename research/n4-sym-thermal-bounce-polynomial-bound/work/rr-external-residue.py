# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0"]
# ///
"""First-massive RR external state's complete null-flux cubic sources.

The coefficient zeta_B and common g_c^3 are stripped. The existing BMP
Clifford implementation supplies the physical state and current tensors.
All contractions below use Gaussian integers and explicit rational Gram
factors. No fitted mass or finite four-point subtraction is used.
"""

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from pathlib import Path
import json
import runpy

import numpy as np

with redirect_stdout(StringIO()):
    data = runpy.run_path(str(Path(__file__).with_name("konishi-flux-mixing.py")))

gamma = data["gamma"]
charge_dagger = data["charge_dagger"]
positive = data["positive"]
U = data["U"]
TM9 = data["TM9"]
right = data["right"]
symmetric_basis = data["symmetric_basis"]
Y = data["Y"]
triples = data["triples"]

A = gamma[1] @ gamma[2] @ gamma[3] @ gamma[4]
full_flux = data["flux"]
difference_flux = charge_dagger @ (1j * gamma[9] @ A)
fluxes = {
    "full": full_flux,
    "difference": difference_flux,
    "plus": (full_flux + difference_flux) / 2,
    "minus": (full_flux - difference_flux) / 2,
}

# Eighteen times the inverse Gram matrix of the integer 44 basis.
inverse_gram_18 = np.zeros((44, 44))
inverse_gram_18[:36, :36] = 9 * np.eye(36)
inverse_gram_18[36:, 36:] = 18 * np.eye(8) - 2 * np.ones((8, 8))


def source_maps(flux):
    left = np.array([positive @ flux @ matrix for matrix in U])
    trace = np.einsum("iab,ljkba->ijkl", left, right, optimize=True)
    map_44 = np.einsum(
        "aij,ijkl,bkl->ab", symmetric_basis, trace, symmetric_basis,
        optimize=True,
    )
    map_84 = np.zeros((84, 84), dtype=complex)
    for a, left_indices in enumerate(triples):
        for b, right_indices in enumerate(triples):
            for r in left_indices:
                first = positive @ flux @ Y[a, r]
                for s in right_indices:
                    second = TM9[s, r].T @ Y[b, s].T
                    map_84[a, b] += np.einsum("ab,ba->", first, second)
    for matrix in (map_44, map_84):
        assert np.array_equal(matrix.real, np.rint(matrix.real))
        assert np.array_equal(matrix.imag, np.rint(matrix.imag))
        assert np.max(np.abs(matrix)) < 2**40
    return map_44, map_84


def inner_products(first, second):
    a44, a84 = first
    b44, b84 = second
    value44 = np.einsum(
        "ab,ac,cd,db->", a44.conj(), inverse_gram_18,
        b44, inverse_gram_18,
    )
    value84 = np.vdot(a84, b84)
    assert value44.imag == value84.imag == 0
    assert value44.real == int(value44.real)
    assert value84.real == int(value84.real)
    # The normalized BMP cubic factors are -sqrt(2)/288 in the
    # symmetric-tensor basis and -sqrt(2)/576 in the unit three-form basis.
    return (
        Fraction(int(value44.real), 41472 * 18**2),
        Fraction(int(value84.real), 165888),
    )


maps = {name: source_maps(flux) for name, flux in fluxes.items()}
assert all(np.count_nonzero(matrix) == 0 for matrix in maps["difference"])
for index in (0, 1):
    assert np.array_equal(maps["plus"][index], maps["full"][index] / 2)
    assert np.array_equal(maps["minus"][index], maps["full"][index] / 2)

norms = {name: inner_products(value, value) for name, value in maps.items()}
mixed = inner_products(maps["plus"], maps["minus"])
assert norms["full"] == (22, 42)
assert norms["difference"] == (0, 0)
assert norms["plus"] == norms["minus"] == mixed == (Fraction(11, 2), Fraction(21, 2))

print(json.dumps({
    "normalization": "zeta_B and common cubic g_c^3 stripped",
    "RR_state": "V3 / 16",
    "complete_NSNS_source_norm_squared": {
        name: {"44": str(value[0]), "84": str(value[1]),
               "total": str(sum(value))}
        for name, value in norms.items()
    },
    "ordered_mixed_cubic_product": str(sum(mixed)),
    "difference_flux_complete_source_is_zero": True,
    "each_null_source": "4 * B, B=(sqrt(44)*44+sqrt(84)*84)/sqrt(128)",
}, indent=2))
