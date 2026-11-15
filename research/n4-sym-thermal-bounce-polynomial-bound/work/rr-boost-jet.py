# /// script
# dependencies = ["numpy>=2.0"]
# ///
"""Canonical RR directional boost trace, with inverse-picture reduction.

The B x B dual selects the B x B component of the G0-image ket. At rest
its induced Hermitian metric is Euclidean on the transverse coefficient
space. Transport of the ket before pairing conjugates each spin boost
by Gamma0, changing its sign. The two cross-spin signs cancel. This is
why the coefficient trace below is valid; it is not a raw U-ket norm.

Conventions: eta=(-,+,...,+), m=1, J_B^{0i} alpha^j=delta_ij alpha^0.
Physical vector coefficients are covariant e_M, so their momentum jet
is -J^{0i}, even though the contravariant frame has e_i^0=p_i/m.
"""
from fractions import Fraction as F
import json
import numpy as np

I2 = np.eye(2, dtype=complex)
pauli = (np.array([[0, 1], [1, 0]], complex),
         np.array([[0, -1j], [1j, 0]], complex))
Z = np.diag([1, -1]).astype(complex)

def kron(items):
    out = np.ones((1, 1), complex)
    for item in items:
        out = np.kron(out, item)
    return out

E = [kron([Z] * n + [s] + [I2] * (4 - n))
     for n in range(5) for s in pauli]
g = [1j * E[9], *E[:9]]
I = np.eye(32, dtype=complex)
C = g[0] @ g[2] @ g[4] @ g[6] @ g[8]
chi = g[0]
for a in range(1, 10):
    chi = chi @ g[a]
pos = np.flatnonzero(np.diag(chi).real == 1)
H = 1j * g[0] @ g[1] @ g[2] @ g[3] @ g[4]
r = (-1,) * 4 + (1,) * 5
T = np.array([[r[i] * C.conj().T @ H @
               (9 * int(i == j) * I - g[i + 1] @ g[j + 1])
               for j in range(9)] for i in range(9)])
T = T[:, :, pos, :][:, :, :, pos].transpose(0, 2, 1, 3)

def integer_real(x):
    assert x.imag == 0 and x.real == round(x.real)
    return int(x.real)

norm = integer_real(np.vdot(T, T))
rows = []
for a in range(1, 10):
    K2 = (g[0] @ g[a])[np.ix_(pos, pos)]
    left = np.einsum('ab,ibjc->iajc', K2, T)
    right = np.einsum('ab,icjb->icja', K2, T)
    cross = F(integer_real(np.vdot(left, right)), 4 * norm)
    first = np.vdot(T, left + right)
    assert first == 0
    assert cross == r[a - 1] * F(77, 324)
    h = F(2, 9) + F(1, 2) + 2 * cross
    assert h == (F(20, 81) if a <= 4 else F(97, 81))
    rows.append({'direction': a, 'spin_cross': str(cross),
                 'boost_hessian': str(h)})

# Explicit covariant vector ket e_M alpha^M, on p=(sqrt(1+p_i^2),p_i).
Jboost = np.array([[0, 1], [1, 0]])
rest_vector = np.array([0, 1])
spatial_jet = np.array([-1, 0])
assert np.array_equal(spatial_jet, -Jboost @ rest_vector)

# Rest mixed TT symbol: A_ii=-k*m^2*j_i/70,
# B_i=-k*m*j_i*J^{0i}/10, and u_,i=-J^{0i}u/m.
weighted_h = 4 * F(20, 81) - 4 * F(97, 81)
principal = -weighted_h / 70
spin_transport = weighted_h / 10
local = principal + spin_transport
assert weighted_h == -F(308, 81)
assert local == -F(44, 135)
print(json.dumps({'directional_jet': rows,
                  'sum_Jii_h_i': str(weighted_h),
                  'principal_divided_by_k': str(principal),
                  'spin_transport_divided_by_k': str(spin_transport),
                  'local_frame_divided_by_k': str(local),
                  'scope': 'Directional RR frame in the stated G0-image and TT convention; not a covariant mass'}, indent=2))
