# Three-row augmented-family cone

Date: 2026-10-25. Batch 41. Every endpoint \((a,3,1)\), \(a\ge3\), and its transpose has a positive three-generator cone and a positive complete second-thermal kernel. The proof keeps the arm symbolic and uses an explicit reciprocal gauge, exact coefficient identities on the whole arm--degree plane, and the necessary finite bases. The new \((3,3,1)\), \((3,2,2)\) boundary pair completes source degree five at every rank. Arbitrary three-row partitions remain open.

## Statement

Retain
\[
\mathsf H_\lambda[X]=J_\lambda[X/(1-u);h,u],\qquad
\partial_{p_1}^{|\lambda|-2}\mathsf H_\lambda
=A_\lambda s_2+B_\lambda s_{11}.
\]
For every \(a\ge3\), the vector for \(\lambda=(a,3,1)\) has
\[
\boxed{(A_\lambda,B_\lambda)=C(1,1)+R(1,h)+S(u,1),
\qquad C,R,S\ge_{\rm coeff}0.}
\tag{1}
\]
The coefficients constructed below are rational polynomials; the existing [integral potential theorem](ward-native-cone-potential-lattice-39.md) also gives integral cone existence. Consequently
\[
\boxed{\mathcal Q_{(a,3,1)},\quad
\mathcal Q_{(3,2,2,1^{a-3})}\in\mathbb Z_{\ge0}[[h,u]]
\qquad(a\ge3).}
\tag{2}
\]

## Exact arm reduction

Write \([k]=[k]_h\), \(d=a-3\), \(t=h^d\). For \(a\ge5\), remove the positive factor
\[
\Gamma_d=\frac{[d]!}{1+h},\qquad
(A,B)=\frac{(A_{(a,3,1)},B_{(a,3,1)})}{\Gamma_d}.
\tag{3}
\]
The complete normalized vector is derived from one-box native Pieri:
\[
p_1\mathsf H_{(a,3)}
=p_a\mathsf H_{(a+1,3)}+q_a\mathsf H_{(a,4)}
+r_a\mathsf H_{(a,3,1)},
\tag{4}
\]
where
\[
\begin{aligned}
p_a&=\frac{(1-u)(1-h^{a-3}u^2)}{(1-h^au^2)(1-h^{a-3}u)},\\
q_a&=\frac{(1-u)(1-h^{a-3})}{(1-h^3u)(1-h^{a-3}u)},\\
r_a&=\frac{(1-h^au)(1-h^3)}{(1-h^au^2)(1-h^3u)}.
\end{aligned}
\tag{5}
\]
At \(a=3\), the middle branch is absent. These coefficients follow by canceling the changed row and column hook factors in the ordinary one-box rule after the substitution \(X/(1-u)\). Differentiating (4) to degree two gives the exact specification
\[
r_aV_{(a,3,1)}
=(a+2)V_{(a,3)}+F_{(a,3)}(1,1)
-p_aV_{(a+1,3)}-q_aV_{(a,4)}.
\tag{6}
\]
The subtractions in (6) are retained; they are not used as a positivity induction.

The necessary two-row inputs are determined symbolically from [the native Garsia--Haglund recursion](ward-native-two-row-ballot-reduction-39.md). Put
\(X_{d,b}=V_{(b+d,b)}/([b]![d]!)\), and expand its entries in \(u\). Each coefficient satisfies
\[
X_{d,b,j}-h^jX_{d-1,b,j}
=[d+1]\bigl(X_{d+1,b-1,j}+X_{d+1,b-1,j-1}\bigr).
\tag{7}
\]
The row input is \((1,h)/(1+h)\); the degree-two column boundary is \(X_{0,1}=(u,1)\); for \(b\ge2\), \(X_{0,b}=(1+u)X_{1,b-1}\). Solving (7) in exponential-polynomials for \(b\le4\) specifies every input of (6), with no sampled arm values.

Substitution in (6) cancels the full mixed Pieri denominator exactly. Each normalized entry is polynomial of degree at most five in \(u\), and is a sum of modes
\[
\sum_{j=0}^3 h^{jd}\sum_{k=0}^4 d^k f_{jk}(h,u),
\tag{8}
\]
where the remaining denominators depend only on \(h\). The complete expressions are in [the certificate](ward_native_three_row_a31_cone_41.json). The [proof script](ward_native_three_row_a31_cone_41.py) derives them by polynomial division over \(\mathbb Q(h)\), rather than interpolation.

## Reciprocal gauge

Write \(A=\sum_{j=0}^5A_ju^j\), \(B=\sum_{j=0}^5B_ju^j\), and \(D_j=B_j-hA_j\). Let
\[
H=3d+7=3a-2,\qquad \rho f(h)=h^Hf(h^{-1}).
\]
Native reciprocity, including the removed factorial, gives \(B_j=\rho A_{5-j}\). In symbolic calculations \(\rho\) is implemented by \(t^3h^7 f(h^{-1},t^{-1})\).

The successful column allocation is
\[
\boxed{
\begin{aligned}
S_0&=D_0,\\
S_1&=(h+h^3+h^{a-1})D_0,\\
S_2&=2h^{a-1}D_0+2\rho(h^{a-1}D_0),\\
S_3&=\rho S_1,\qquad S_4=\rho S_0.
\end{aligned}}
\tag{9}
\]
The arm-dependent shifts in (9) are essential to the construction. The additional third-row capacity cannot be placed entirely at a fixed distance from the lowest geometric degree.

Set
\[
C_1=\frac{D_1-S_1+hS_0}{1-h},\qquad
C_2=\frac{D_2-S_2+hS_1}{1-h},
\]
\[
\boxed{
C=uC_1+u^2C_2+u^3\rho C_2+u^4\rho C_1,
\quad S=\sum_{j=0}^4u^jS_j,
\quad R=A-C-uS.
}
\tag{10}
\]
These formulas give \(D=(1-h)C+(1-hu)S\): the first three layers follow directly, and reciprocity gives the remaining layers. Hence they prove the exact vector identity (1) after restoring \(\Gamma_d\).

Moreover \(R_{5-j}=h^{H-1}R_j(h^{-1})\). It therefore suffices to prove positivity of six polynomials:
\[
\boxed{S_0,\ C_1,\ C_2,\ R_0=A_0,\
R_1=A_1-C_1-S_0,\ R_2=A_2-C_2-S_1.}
\tag{11}
\]

## Complete coefficient certificate

Each primitive in (11) has the exact form
\[
P=\frac{\sum_{j=0}^3\sum_k p_{jk}(d)h^kt^j}
{c_P(h-1)^{r_P}},\qquad t=h^d.
\tag{12}
\]
The denominator data are

| Primitive | \(c_P\) | \(r_P\) |
| --- | --- | --- |
| \(S_0\) | 6 | 5 |
| \(C_1,C_2\) | 6 | 6 |
| \(R_0,R_1,R_2\) | 24 | 7 |

All numerator offsets satisfy \(0\le k\le14\). For each primitive, the script proves the finite identities
\[
\sum_{j,k}p_{jk}(d)\binom{jd+k}{v}=0
\qquad(0\le v<r_P)
\tag{13}
\]
as polynomial identities in \(d\). These cancel every apparent pole at \(h=1\); there is no pole at zero. The resulting degrees are at most \(H\) for \(C_1,C_2\), at most \(H-1\) for the three row primitives, and at most \(2d+5\) for \(S_0\). These bounds also make all reciprocal expressions in (9)--(10) polynomial for \(d\ge2\).

The exact geometric coefficient is
\[
[h^k]P
=\frac{(-1)^{r_P}}{c_P}
\sum_{j,\ell:\ k\ge jd+\ell}
p_{j\ell}(d)\binom{k-jd-\ell+r_P-1}{r_P-1}.
\tag{14}
\]
For \(d\ge31\), the following regions cover every \(0\le k\le3d+7\). Here \(x,m\) are arbitrary nonnegative integers.

| Region | Parametrization | Count |
| --- | --- | --- |
| Lowest band | \(d=31+m\), fixed \(k=0,\ldots,14\) | 15 |
| Interior band | \(d=31+m\), \(k=jd+c\), \(j=1,2\), \(-14\le c\le14\) | 58 |
| Highest band | \(d=31+m\), \(k=3d+c\), \(-14\le c\le7\) | 22 |
| Interior interval | \(d=30+x+m\), \(k=jd+15+x\), \(j=0,1,2\) | 3 |

The interval parametrization includes the harmless additional point \(d=30,x=m=0\). For any fixed \(d\ge31\), it covers exactly the interval from \(jd+15\) through \((j+1)d-15\), so no edge of a band is omitted.

On each region the script verifies every active or inactive shift condition in (14). The coefficient then becomes an ordinary polynomial in \(x,m\), and **all coefficients of all 588 resulting polynomials are nonnegative**. Their full formulas and substitutions are saved in the JSON artifact. This establishes all six signs simultaneously at every geometric degree for \(a=d+3\ge34\).

The necessary joining bases are \(2\le d\le30\), equivalently \(5\le a\le33\): 29 arm values. Exact cancellation to polynomials and all coefficients of the six primitives are recorded for every base. These bases complete the symbolic region proof; they are not evidence extrapolated to larger arms.

## Small boundary

At \(a=4\), the same gauge is polynomial after restoring \(\Gamma_1=1/(1+h)\), and the full restored \(C,R,S\) have nonnegative coefficients. The certificate records this separate normalization boundary directly.

At \(a=3\), use the exact boundary version of (6):
\[
\boxed{
V_{(3,3,1)}
=\frac{(1-h^3u^2)\bigl(5V_{(3,3)}+F_{(3,3)}(1,1)\bigr)
-(1-u^2)V_{(4,3)}}{1-h^3}.
}
\tag{15}
\]
The two inputs are the exact two-row forms from (7). The existing integral potential algorithm gives a positive integral cone for this boundary vector. The saved lower extremal cone has 29, 25, and 23 nonzero terms in \(C,R,S\), respectively; the artifact contains every coefficient and verifies both component identities exactly. This is the single necessary boundary of the unbounded family, not a separate endpoint survey.

Equations (9)--(15), together with the restored positive factor in (3), prove (1) for every \(a\ge3\).

## Complete kernel and source order

Every \((a,3,1)\) is nonrectangular of size at least seven. The [universal endpoint criterion](ward-native-universal-endpoint-cone-36.md) therefore applies with the complete denominator
\(c_\lambda c'_\lambda/[(1-h)(1-u)]\), proving (2). Native transposition exchanges \(h,u\) and \(A,B\); the transpose is exactly \((3,2,2,1^{a-3})\).

At source degree five, the endpoints have size seven. Their inventory is now exhausted by the following pairs and the self-transpose hook:

| Endpoint | Existing or new family |
| --- | --- |
| \((7),(1^7)\); \((6,1),(2,1^5)\) | Row, column and hook |
| \((5,2),(2,2,1^3)\); \((4,3),(2,2,2,1)\) | All-two-row and transpose |
| \((5,1,1),(3,1^4)\); \((4,1,1,1)\) | Arbitrary hook |
| \((4,2,1),(3,2,1,1)\) | Augmented hook from batch 37 |
| \((3,3,1),(3,2,2)\) | The present family boundary |

The exact endpoint sum retains every bath factor and the finite-rank cutoff. Each included complete kernel is positive, hence
\[
\boxed{[q^2]\mathcal F_{N,5}\ge_{\rm coeff}0
\qquad\text{for every rank }N\ge1.}
\tag{16}
\]
This does not prove all source orders at arbitrary rank or all three-row cones.

## Reproduction and status

```sh
uv run --with sympy research/n4-sym-index-dressed-entropy/work/ward_native_three_row_a31_cone_41.py
```

The self-contained script derives the two-row exponential-polynomials, cancels the full Pieri denominator, constructs the reciprocal gauge, proves the vector and reciprocity identities, verifies the polynomial-cancellation and support bounds, writes all 588 uniform coefficient identities, and completes the 29 joining bases and two small boundaries. It uses one symbolic worker. The new family theorem is recorded subject to separate review; no additional independent audit or broad endpoint scan was performed. The general all-shape cone and the original entropy proposition remain open.
