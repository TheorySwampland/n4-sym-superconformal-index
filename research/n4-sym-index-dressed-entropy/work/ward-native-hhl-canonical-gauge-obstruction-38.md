# HHL canonical gauge obstruction

Date: 2026-10-25. Batch 38. The two sufficient inequalities proposed for the specific canonical HHL cone in batch 37 are not valid for every physical endpoint. At \(\lambda=(2,2,1)\), the canonical common coefficient has \([h^0u^1]C_0=-1\). The same complete endpoint vector has a positive cone after a single monomial gauge change. Thus the counterexample concerns the proposed canonical gauge, not the endpoint kernel or the full second thermal packet.

## Exact physical endpoint

Use the complete HHL decomposition and canonical conversion from [the vertical-pair reduction](ward-native-hhl-vertical-pair-reduction-37.md). At \(\lambda=(2,2,1)\), all \(5!/2=60\) fillings with two equal smallest labels give

\[
\begin{aligned}
C_0={}&-u+h(3u+9u^2+4u^3+u^4)
+h^2(u+3u^2+2u^3+2u^4),\\
R_0={}&2+4u+h(1+2u+3u^3),\\
S_0={}&3+6u+3u^2+u^3
+h(1+2u+2u^2+2u^3)+h^2(3u^2+u^3).
\end{aligned}
\tag{1}
\]

They satisfy the exact complete-vector identity

\[
(A_{221},B_{221})=C_0(1,1)+R_0(1,h)+S_0(u,1).
\tag{2}
\]

In particular, the sufficient inequality \(C_0\ge_{\rm coeff}0\) fails at an actual transformed Macdonald endpoint:

\[
\boxed{[h^0u^1]C_0=-1.}
\tag{3}
\]

There is a short local accounting for this coefficient. At \(h=0\), the primitive common filling polynomial is \(2u+3u^2\). The vertical cell with arm one and leg-plus-one two has \(T=3+3u\). Its canonical common subtraction is \(-uT=-3u-3u^2\). The other vertical cells have leg-plus-one one, and contribute no such negative term. The positive arm contribution is divisible by \(h\). Hence the complete canonical common coefficient specializes to \(-u\), exactly as in (1).

The [targeted script](ward_native_hhl_gauge_obstruction_38.py) evaluates this one endpoint using the full HHL statistics. Its [saved artifact](ward_native_hhl_gauge_obstruction_38.json) contains the complete \(A,B,C_0,R_0,S_0\), all vertical primitive polynomials, and the alternate cone below. No geometric or thermal series is truncated.

## Positive alternate gauge

The generator relation

\[
(1-hu)(1,1)-(1-u)(1,h)-(1-h)(u,1)=0
\tag{4}
\]

permits the gauge \(g=u\). Set

\[
C_1=C_0+(1-hu)u,\qquad
R_1=R_0-(1-u)u,\qquad
S_1=S_0-(1-h)u.
\]

The resulting coefficients are

\[
\begin{aligned}
C_1={}&h(3u+8u^2+4u^3+u^4)
+h^2(u+3u^2+2u^3+2u^4),\\
R_1={}&2+3u+u^2+h(1+2u+3u^3),\\
S_1={}&3+5u+3u^2+u^3
+h(1+3u+2u^2+2u^3)+h^2(3u^2+u^3).
\end{aligned}
\tag{5}
\]

Every coefficient in (5) is nonnegative, and (2) holds with subscript one in place of zero. Thus the [universal endpoint criterion](ward-native-universal-endpoint-cone-36.md) proves the full kernel \(\mathcal Q_{221}\ge_{\rm coeff}0\) with its actual denominator. That positivity was already known from the transposed two-row family; (5) identifies precisely how the failed HHL gauge can be repaired at this endpoint.

## Interpretation

Equation (3) disproves the all-shape canonical common inequality from batch 37. It does not disprove existence of a positive cone, and (5) explicitly supplies one. It also gives no negative coefficient of \(\mathcal Q_{221}\) or of the complete finite-rank packet. The full bath and boundary weights are untouched.

The [arbitrary-hook theorem](ward-native-arbitrary-hook-positive-cone-38.md) proves the canonical hook inequality with an explicit positive remainder. For general shapes, however, vertical pairs with nonzero upper-cell arms require a different gauge or a grouping beyond the canonical conversion. A proof of the original two canonical inequalities cannot be the universal continuation, because one of those inequalities is false.

## Reproduction

```sh
uv run --with sympy python research/n4-sym-index-dressed-entropy/work/ward_native_hhl_gauge_obstruction_38.py
```

The completed execution verifies the full polynomial vector identities, the coefficient (3), and positivity of all three repaired coefficients. This is a targeted exact counterexample to a newly proposed sufficient condition, with its scope distinguished from the physical endpoint and packet claims.
