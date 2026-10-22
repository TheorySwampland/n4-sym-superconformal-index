# Wall-mode theta pencil and nodal cancellation

Date: 2026-10-22. The complete first cyclic locking coefficient has an exact recursion through the hard harmonics. More substantially, an actual pure-character soft vector has an explicit theta-section interpolant. Whether its entire linear pencil solves the Bethe equations is a fixed degree-twelve theta identity on the three-center quotient, independent of the character order.

At the nodal mass crossing, this identity vanishes exactly. Its two discrete Wronskians factor as a square and two adjacent translates of the same cubic. Thus the full nodal pencil, including every nonlinear hard correction, has no angular locking. This prevents a nonzero leading nodal coefficient from supplying the requested finite-nome locking lower bound. The exact finite-nome pencil identity remains unproved; a finite-theta numerical probe supports it, including away from the inversion-fixed fiber. No compact physical source trace is established here. These deductions await independent review.

## Exact cover and character

Use the [actual smaller-packet model](finite-beta-cyclic-soft-mode-vertex.md), retaining its original flavor. After choosing a period basis in which its residual cyclic subgroup is horizontal, write

$$
\zeta=e^{2\pi i/d},\qquad z_{a,r}=q_a\zeta^r,\qquad 0\le r<d,
$$
$$
p_0=\text{cover nome},\qquad b=\text{actual cover flavor},
\qquad P=p_0^d,\quad A=b^d.
\tag{1}
$$

The quotient has three centers \(Y_a=q_a^d\). Let \(j\) be a primitive character, \(1\le j<d\), and put

$$
Z=p_0^j,\qquad B=b^j.
\tag{2}
$$

The cover coordinates in (1) are convenient for the exact finite-theta construction. In the nodal Bloch calculation, \(A,B,Z\) can first be treated as independent variables before imposing their actual marked-cover relations. No regulator is replaced by a regulator at a different rank.

Use an unnormalized soft vector

$$
e_{+,a,r}=v_a\zeta^{jr}.
\tag{3}
$$

Its exact mass condition is \(M_jv=0\), where

$$
(M_jv)_a=\sum_{b',r}'D_b(q_a/q_{b'}\,\zeta^{-r};p_0)
\left(v_a-\zeta^{jr}v_{b'}\right).
\tag{4}
$$

Here \(D_b=x\partial_x\log R_b\), the prime omits \(a=b',r=0\), and \(R_b\) is the balanced multiplier with nome \(p_0\). All coefficients below are at the auxiliary complex mass crossing, under the single-pair kernel hypothesis. They are not evaluated at a physical crossing that has been independently shown to occur.

## Complete first-locking recursion

On the pure soft axis use

$$
u_{a,r}(x)=\sum_{m\ge1}x^m v_{m,a}\zeta^{jmr},
\qquad v_1=v.
\tag{5}
$$

For \(2\le m\le d-2\), the coefficient \(v_m\) belongs to a hard harmonic. If \(N_m\) is the degree-\(m\) nonlinear part of the actual logarithmic Bethe map at site \((a,0)\), then

$$
\boxed{v_m=-M_{jm}^{-1}N_m(v_1,\ldots,v_{m-1}).}
\tag{6}
$$

An explicit coefficient formula, retaining every vertex, is

$$
(N_m)_a=
\sum_{b',r}'\sum_{s=2}^m
\frac{D_b^{[s-1]}(q_a/q_{b'}\,\zeta^{-r};p_0)}{s!}
[x^m]
\left[\sum_{h=1}^{m-1}x^h
\left(v_{h,a}-\zeta^{jhr}v_{h,b'}\right)\right]^s.
\tag{7}
$$

The first resonant output has charge \(-j\), at order \(d-1\). With the unnormalized convention (3), the coefficient of \(x^d\) in the reduced potential is exactly

$$
\boxed{\gamma_+=v^TN_{d-1}.}
\tag{8}
$$

Indeed the derivative of the reduced potential pairs the degree-\(d-1\) gradient with \(e_+\). Summing the packet index contributes \(d\), which cancels the derivative of \(\gamma_+x^d\). The left kernel removes the regular complement in the resonant block. A hard zero harmonic first occurs at order \(d\), so it does not enter (8). The packet tangent also first receives a pure-axis target at that order; vanishing of (8) alone would therefore not prove that the axis consists of Bethe solutions.

Formula (6) is the full implicit hard graph through the required order. It is not a bare degree-\(d\) vertex. Every intermediate harmonic \(2j,\ldots,(d-2)j\) must be invertible. If another such harmonic is soft, this one-pair recursion does not apply.

## Exact theta interpolant

Set \(X=x^d\), and use the standard product normalization for \(\theta\). The packet root section is

$$
Q_0(x)=f_0(X),\qquad
f_0(X)=\prod_{a=1}^3\theta(X/Y_a;P).
\tag{9}
$$

Let \(E(P)=(P;P)_\infty\). The first variation of the root section for (3) is exactly

$$
\boxed{
Q_1(x)=x^j f_1(X),\qquad
f_1(X)=\frac{dE(P)^2}{\theta(Z;P)}
\sum_{a=1}^3\frac{v_a}{q_a^j}
\theta(ZX/Y_a;P)
\prod_{c\ne a}\theta(X/Y_c;P).
}
\tag{10}
$$

To prove (10), evaluate at \(x=q_a\zeta^r\). Differentiating the corresponding moving root gives

$$
Q_1(q_a\zeta^r)
=-d\,v_a\zeta^{jr}Y_af_0'(Y_a).
\tag{11}
$$

Since \(\theta'(1;P)=-E(P)^2\), (10) has precisely these values. Put \(C_0=-Y_1Y_2Y_3\). The two quotient sections obey

$$
f_0(PX)=C_0X^{-3}f_0(X),\qquad
f_1(PX)=C_0Z^{-1}X^{-3}f_1(X).
\tag{12}
$$

The factor \(x^j\) cancels \(Z^{-1}\) under \(x\mapsto p_0x\), so \(Q_0,Q_1\) have the same degree-\(3d\) characteristic. Their deck characters are zero and \(j\). The difference between (10) and the genuine first variation vanishes at all \(3d\) roots of \(Q_0\). Its quotient by \(Q_0\) is therefore a holomorphic elliptic function, hence constant, and its nonzero deck character forces that constant to vanish.

This proves the interpolant for any regular three-center Bethe point, not only the inversion-fixed fiber.

## Fixed-degree complete-pencil test

Consider the pencil

$$
Q_\varepsilon(x)=Q_0(x)+\varepsilon Q_1(x).
\tag{13}
$$

Define four exact quotient sections

$$
H_h(X)=f_1(X)f_0(A^hX)-B^hf_0(X)f_1(A^hX),
\qquad h=\pm1,\pm2.
\tag{14}
$$

At a generic root of \(Q_\varepsilon\), one has \(\varepsilon x^j=-f_0/f_1\), and

$$
Q_\varepsilon(b^hx)=H_h(X)/f_1(X).
$$

Consequently the entire pencil satisfies the exact theta divisibility equation if and only if

$$
\boxed{\mathcal C(X):=H_2(X)H_{-1}(X)^2+H_{-2}(X)H_1(X)^2\equiv0.}
\tag{15}
$$

The implication from (15) holds first at regular simple roots. The polynomial identity in \(\varepsilon\) and holomorphic section division extend it to the pencil closure. If \(Q_0,Q_1\) have no common root, the resulting auxiliary section is a quadratic polynomial in \(\varepsilon\). In particular, (15) includes the endpoint \(Q_1\) and every original Bethe target. It does not freeze the packet tangent.

The identity has fixed dimension. From (12),

$$
H_h(PX)=C_0^2Z^{-1}A^{-3h}X^{-6}H_h(X),
$$
$$
\mathcal C(PX)=C_0^6Z^{-3}X^{-18}\mathcal C(X).
\tag{16}
$$

Moreover, the original Bethe equation and the genuine linearized kernel imply

$$
\boxed{f_0^2\mid\mathcal C.}
\tag{17}
$$

For an explicit algebraic derivation, expand the cubic theta expression as \(F_0+\varepsilon x^jF_1+\varepsilon^2x^{2j}F_2+\varepsilon^3x^{3j}F_3\). The base and linearized equations give \(F_0=f_0T_0\) and \(F_1=f_1T_0+f_0T_1\), with holomorphic sections \(T_0,T_1\). Substitution of \(\varepsilon x^j=-f_0/f_1\), followed by multiplication by \(f_1^3\), yields

$$
\mathcal C=f_0^2\left[f_1(F_2-f_1T_1)-f_0F_3\right].
\tag{18}
$$

Thus the remaining obstruction is a degree-twelve theta section, with transformation factor \(C_0^4Z^{-3}X^{-12}\). It lies in a twelve-dimensional space regardless of \(d\). The cubic degree of the original theta equation has not been used as an unsupported bound on a Schur-reduced map: (15) is a specific candidate full solution, and (18) is its exact remaining condition.

There is also a useful discrete Wronskian form:

$$
H_{-h}(X)=-B^{-h}H_h(X/A^h),
$$
$$
\mathcal C=B^{-2}\left[H_2(X)H_1(X/A)^2-H_2(X/A^2)H_1(X)^2\right].
\tag{19}
$$

A factorization \(H_2=c_2R_3(X)^2\), \(H_1=c_1R_3(X)R_3(X/A)\) therefore proves the complete pencil immediately. Such a finite-theta factorization has not been established here.

## Exact nodal factorization

At the inversion-fixed fiber, use the exact nodal mass surface and kernel frame from [the complete quartic calculation](finite-beta-wall-soft-quartic.md):

$$
Z=\left[\frac{(B-A)(B-A^2)}{(AB-1)(A^2B-1)}\right]^2,
\qquad
p_+=\frac{2(A^2-B)^2}{(A^2+1)(AB-1)^2}.
\tag{20}
$$

In a nodal frame \(f=X^2(X-1)\). The actual interpolant (10), using the regular kernel \((1,1/p_+,1/p_+)\), has the form

$$
g=X^2(\alpha X+\beta),\qquad
\alpha=Z(1+2/p_+),\qquad \beta=-(1+2Z/p_+),
\tag{21}
$$

up to a common nonzero scalar. Indeed the nodal Kronecker function at the two neck centers has the same limit \(Z/(1-Z)\), while the outer center contributes \((1-ZX)/[(1-X)(1-Z)]\). Their sum gives (21). On (20), direct rational simplification gives

$$
\frac\alpha\beta=-\left(\frac{A-B}{AB-1}\right)^2.
\tag{22}
$$

Normalize

$$
\kappa=\frac{A-B}{AB-1},\qquad
g=X^2(\kappa^2X-1),\qquad
R_3(X)=X^2\left[A(A-B)X+AB-1\right].
\tag{23}
$$

The Wronskians (14) factor exactly as

$$
\boxed{
H_1=\frac{A^4(1-B)}{(AB-1)^2}R_3(X)R_3(X/A),
\qquad
H_2=\frac{A^4(1-B^2)}{(AB-1)^2}R_3(X)^2.
}
\tag{24}
$$

Equations (19), (24) prove \(\mathcal C\equiv0\) in the complete nodal model. A second certificate removes the common nodal factor: for \(f=1-X\), \(g=1+uX\), and the corresponding \(h_j\),

$$
\boxed{
h_2h_{-1}^2+h_{-2}h_1^2
=\frac{X(A-1)^2(B-1)^2(X-1)(uX+1)(uX^2+1)}{A^2B^2}
\left[(AB-1)^2u+(A-B)^2\right].
}
\tag{25}
$$

The actual interpolant has \(u=-\kappa^2\), so its complete obstruction vanishes. The [symbolic helper](finite_beta_wall_nodal_pencil.py) verifies (22), (24), (25), and the vanishing of (15) exactly. Its [certificate](finite-beta-wall-nodal-pencil-certificate.json) can be reproduced with

    uv run --with sympy python research/n4-sym-index-dressed-entropy/work/finite_beta_wall_nodal_pencil.py

The common factor \(X^2\) in (23) represents roots that have reached the nodal boundary. Thus this theorem is about the complete leading nodal equation. It does not itself produce a regular finite-nome Bethe family. In particular, a locking term that first appears at positive nome order is consistent with (24).

## Finite-theta probe and remaining identity

The [finite-theta helper](finite_beta_wall_phase_locking_probe.py) implements (4), (6), (7), and (10) with normally convergent theta products. Its selected example has

$$
d=6,\quad j=1,\quad
b=a e^{\nu/6},\quad a=e^{-4\pi i/5},\quad
A=ae^\nu,\ B=b,\ Z=p_0,\ P=p_0^6.
\tag{26}
$$

For \(p_0=10^{-6}\), the actual simple mass crossing is

$$
\nu_*=0.000871553347894748544029444692819866445776681063057331\ldots\,i.
$$

At 100 working digits, the full-recursion \(\gamma_6\) has magnitude \(1.2\times10^{-97}\), and the mass residual is below \(4.4\times10^{-100}\). The largest inverse norm among the required hard blocks is about \(2.72\times10^4\). The cancellation persists off the inversion-fixed fiber, on the actual rank-three quotient Bethe curve. At \(p_0=10^{-3}\) and packet coordinate \(q=0.03\), the complete-pencil expression (15), tested at three generic spectral points, has relative residual below \(5\times10^{-67}\) at 70 working digits. The second theta coefficient obtained from the nonlinear root graph also vanishes to working precision.

These observations support an exact finite-theta pencil. They do not prove it or supply a lower bound on a nonzero locking coefficient. The fixed degree-twelve identity (18), or the Wronskian factorization suggested by (24), is the precise remaining target. If proved, it would give actual complete Bethe curves, including the tangent equation, at the auxiliary mass crossing. Extending the physical source over their compact closure and estimating its trace would still be required.
