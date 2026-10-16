# Light factorization on a compact contour

Date: 2026-10-17. The universal quadratic factor of each light hyperbolic gamma restores an integer Gaussian level exactly, with the permitted flavor-counted scalar cost. A linear-amplitude determinant estimate is also available. The remaining light block, however, cannot be represented uniformly near equal periods by finite alphabet rational factors and single-valued analytic fields on the full annuli of that theorem. This note gives the exact reduction and a divisor obstruction. The positive finite-section construction on a fixed saddle domain is proved separately in [squashed-geronimus.md](squashed-geronimus.md).

The target is [squashed-global.md, equation (23)](squashed-global.md). The integer-level input, including its linear-amplitude refinement (28), is [squashed-deficit.md](squashed-deficit.md).

## Integer level

Use the conventions of [squashed-wall.md](squashed-wall.md):

$$
\omega_1=ib,\qquad \omega_2=i/b,\qquad
\omega=\frac i2(b+b^{-1}),\qquad
\zeta_b=e^{\pi i(b^2+b^{-2})/24}.
\tag{1}
$$

Set

$$
C_b(u)=\zeta_b^{-1}e^{-\pi i(u-\omega)^2/2},
\qquad
\Psi_b(u)=\frac{\Gamma_b(u)}{C_b(u)}
=\zeta_b e^{\pi i(u-\omega)^2/2}\Gamma_b(u).
\tag{2}
$$

Thus \(\Psi_b\) is the light block \(\Phi_b\) of squashed-wall.md. For chirality \(\varepsilon_e\in\{1,-1\}\),

$$
\Gamma_b(\mu_e+\varepsilon_ex)
=C_b(\mu_e)e^{-\pi ix^2/2-\pi i\varepsilon_e(\mu_e-\omega)x}
\Psi_b(\mu_e+\varepsilon_ex).
\tag{3}
$$

Let \(f\) be the number of light factors, let \(K=M-f/2\), with \(M\) a positive integer, and put \(S_\varepsilon=\sum_e\varepsilon_e(\mu_e-\omega)\). Then

$$
\begin{aligned}
&e^{-\pi iKx^2-\pi iLx}
\prod_e\Gamma_b(\mu_e+\varepsilon_ex)\\
&\qquad=
\left[\prod_eC_b(\mu_e)\right]
e^{-\pi iMx^2-\pi i(L+S_\varepsilon)x}
\prod_e\Psi_b(\mu_e+\varepsilon_ex).
\end{aligned}
\tag{4}
$$

On the actual affine trace section \(\sum_jx_j=T\), the FI shift is exactly the scalar \(e^{-\pi iTS_\varepsilon}\). Uniformly for \(b\) near one,

$$
\log\left|
\left[\prod_eC_b(\mu_e)\right]^n e^{-\pi iTS_\varepsilon}
\right|
\le
Cn\sum_e(1+|\mu_e|^2)
+C|T|\sum_e(1+|\mu_e|).
\tag{5}
$$

For physical wall masses \(|\mu_e|\le C(1+D/\beta)\), this is \(O(Nf[1+D^2/\beta^2])+O(h^2/\beta^2)\) if \(|T|=O(h/\beta)\) and \(f\le3h\). At centered trace \(T=0\), the second term vanishes. Any previously extracted light scalar must be combined with (4) once.

## Linear determinant cost

For a field \(g\) with weighted norm \(F\), the finite shift matrices obey
\[
\|B_{e^g}\|
\le\sum_{|m|<M}|[e^g]_m|e^{C|m|}
\le e^{CF}.
\]
Using this bound in place of the corner singular-value bound gives the refinement in squashed-deficit.md, equation (28):

$$
\log\left|
\frac{J_{n,M,\mathcal S}^T[P Q e^{g+k}]}
{Z_{SU,M,b}^{\infty}}
\right|
\le
n\log(P_0Q_0)+C\delta_bMH
+C\left[1+\min\{HX+F^2+G^2,nX\}\right].
\tag{6}
$$

Here \(H=M-n\ge0\), \(n\asymp M\), \(X=F+G\), and all width and contour hypotheses are those of the cited theorem. The numerator cofactors \(P,Q\) may have zeros.

A valid light factorization of norm \(B=O(f[1+D^2/\beta^2])\) would therefore have the desired \(NB\) cost. Adding the small random modular field does not force an \(N^2\epsilon\) loss, since

$$
\min\{(B+X)^2,N(B+X)\}\le C NB+C X^2,
\qquad B,X\ge0.
\tag{7}
$$

Split into \(B\le N\) and \(B>N\). The deficit term \(H(B+X)\) is handled by \(HB\le CNB\) and the existing Gaussian estimate for \(HX\). Alternatively, if the complete light multiplier has annular analytic factors \(P,Q\) with \(\log(P_0Q_0)\le CB\), it can be placed directly in the cofactor part of (6). The missing input is consequently the factorization itself.

## Difference equation

The hyperbolic shift equations and (2) give

$$
\boxed{
\Psi_b(u+ib)=(1-e^{-2\pi bu})\Psi_b(u),\qquad
\Psi_b(u+i/b)=(1-e^{-2\pi u/b})\Psi_b(u).
}
\tag{8}
$$

For example, the factor \(2\sin(-i\pi bu)\) from the first gamma shift cancels the linear exponential and constant from the quadratic contact, leaving \(1-e^{-2\pi bu}\).

Consider one positive-chirality flavor. Write
\[
z=e^{2\pi bx},\quad w=e^{2\pi x/b},\quad
A=e^{-2\pi b\mu},\quad q_b=e^{2\pi ib^2}.
\]
Suppose on the common lifted annular domain that

$$
\Psi_b(\mu+x)=P(z)Q(w)e^{g(z)+k(w)},
\tag{9}
$$

where \(P,Q\) are finite nonzero rational functions and \(g,k\) are single-valued holomorphic functions on the full annuli. These cofactors are already more permissive than the analytic numerator cofactors in (6).

At \(b=1\), the right side is unchanged by \(x\mapsto x+i\), contradicting the multiplier \(1-A/z\) in (8). The contradiction is independent of coefficient size or polynomial degree.

For real irrational \(b^2\), the shift leaves \(w\) fixed and rotates \(z\) by \(q_b\). If \(|z|=|A|\) lies inside the annulus, (9) implies

$$
\frac{P(q_bz)}{P(z)}e^{g(q_bz)-g(z)}=1-\frac A z.
\tag{10}
$$

Let \(d_j\) be the divisor order of \(P\) at \(q_b^jA\). Then \(d_{j+1}-d_j=\mathbf1_{\{j=0\}}\). The orbit is dense, so a nonzero meromorphic function cannot have the required nonzero divisor on an infinite dense half-orbit. At rational real \(b^2\), iterating the finite orbit instead gives the equally impossible identity \(1=\prod_j(1-A/(q_b^jz))\).

For nonreal periods the orbit exits a bounded annulus, but if \(|A|\) has logarithmic distance \(\delta\) from both boundaries, the same recurrence requires at least

$$
\frac{c\delta}{|\log|q_b||}-C
\asymp\frac{\delta}{|\operatorname{Im}b^2|}
\tag{11}
$$

nonzero divisor orders before exiting. Ordinary finite \(q\)-product peeling thus has no uniform factor count near the real slice and generally introduces reciprocal pole factors.

## Pole clearing and surplus zero

There is a useful pole-clearing construction at the desired quadratic scale. A finite logarithmic box with \(|x|,|\mu|=O(R)\) contains only gamma poles with lattice indices \(r+s\le CR\). Put \(y=\mu+x\), \(z=e^{2\pi bx}\), and take \(M_0\asymp R\). Then

$$
P_{M_0}(z)=
\prod_{r=0}^{M_0}
\left(1-e^{2\pi b\mu+2\pi i r b^2}z\right)
\tag{12}
$$

cancels all those poles, including coalescent multiplicities. Its degree is \(O(R)\), and for \(h\asymp R\),

$$
\log\|P_{M_0}\|_h
\le
\sum_{r=0}^{M_0}
\log\left(1+e^{h+2\pi\operatorname{Re}(b\mu)
-2\pi r\operatorname{Im}b^2}\right)
=O(R^2).
\tag{13}
$$

Counting each lattice pair separately would lose an unnecessary power of \(R\). But clearing poles does not give a nonvanishing remainder. With \(L_0=M_0+1\), the shift equation gives exactly

$$
P_{M_0}(e^{2\pi bx})\Gamma_b(y)
=
i^{-L_0}
e^{\pi L_0by+\pi ib^2L_0(L_0-1)/2}
\Gamma_b(y+iL_0b).
\tag{14}
$$

The right side has surplus zeros. They cannot be discarded when solving for the original gamma.

In fact artificial zeros can lie on the physical contour. Choose real \(b<1\) satisfying
\(M_0(b^{-1}-b)=2/3\), so
\(b=1-1/(3M_0)+O(M_0^{-2})\).
The last factor in (12) vanishes at
\(y=2i/3=-iM_0b+iM_0/b\), whereas
\(\Gamma_b(2i/3)\) is finite and nonzero. Thus estimating the reciprocal polynomial independently introduces an actual spurious pole. The cancellation with (14) must remain grouped.

## Finite logarithmic box obstruction

A uniform exact divisor extraction also fails on a sufficiently large finite box. Set \(b=e^{i\epsilon}\), \(0<|\epsilon|\ll1\), and take \(|\operatorname{Re}u|,|\operatorname{Im}u|\le R\), \(R\ge3\). At generic periods the extended lattice points are distinct:

$$
u_{r,s}=-i(rb+s/b)
=(r-s)\sin\epsilon-i(r+s)\cos\epsilon,
\qquad r,s\in\mathbb Z.
\tag{15}
$$

The gamma divisor order is \(-1\) for \(r,s\ge0\), \(+1\) for \(r,s\le-1\), and zero in the mixed quadrants. A rational cofactor in the two alphabets has divisor order \(a_r+b_s\), since its first alphabet value depends only on \(r\), and its second only on \(s\).

If the remainder is holomorphic and nonvanishing in the box, these orders must agree at every enclosed point. For
\(J=\lfloor R/(4|\sin\epsilon|)\rfloor\),
the points on \(s=-r\) and \(s=-r-1\), \(|r|\le J\), lie in the box. Their equations give

$$
b_{-r}=b_{-r-1}\quad(r\ne0),\qquad
b_0-b_{-1}=-1.
\tag{16}
$$

Hence the positive and negative blocks of \(b_s\) are constant, with values differing by one. At least one block has nonzero divisor order at \(cJ\) distinct alphabet points. The total number of numerator or denominator factors must satisfy

$$
\deg_{\mathrm{divisor}}\ge \frac{cR}{|\epsilon|}-C.
\tag{17}
$$

This statement even permits a general nonperiodic, nonvanishing analytic remainder. The economical pole clearing (12) avoids the lower bound only by retaining surplus zeros. At \(b=1\), the same obstruction appears as the pole order \(k+1\) at \(u=-ik\), while a rational function of \(e^{2\pi u}\) has a periodic divisor.

## Physical contour

The physical contour remains uniformly separated from the genuine divisor. Let \(v_0=1-i\kappa\), with \(\kappa\) near \(1/\sqrt3\), and write
\[
\mu_e=2\omega/3-\varepsilon_ev_0a_e,\qquad x=v_0r.
\]
The functional \(\ell_{v_0}(u)=\operatorname{Im}u+\kappa\operatorname{Re}u\) annihilates \(v_0\). Every gamma argument therefore stays on the level \(\ell_{v_0}(2\omega/3)\). For \(b\) near one, both \(\ell_{v_0}(\omega_1)\) and \(\ell_{v_0}(\omega_2)\) have a positive lower bound. Poles lie at nonpositive levels, and zeros start at \(2\ell_{v_0}(\omega)\).

A fixed-width tube about the physical contour is thus zero-free and pole-free, independently of the physical displacement and rational approximation to the period ratio. Uniform sectorial estimates give a continued local logarithm of size
\(C\sum_e[1+(R+|a_e|)^2]\)
on a compact segment \(|r|\le R\). This local function is not the full-annulus field required by (6).

Nor can a rank-independent annular norm be rescued by approximation with a fixed finite cofactor. Normal-family compactness would produce an annular holomorphic limit agreeing with the gamma block on an arc, and analytic continuation would recover the forbidden representation. Moving reciprocal factors or cuts require their own operator estimate.

The established results here are the exact integer-level reduction (4), its correct flavor-counted cost (5), and the valid linear insertion interface (6)–(7). The full-annulus route is obstructed by (8)–(17). The fixed saddle-domain proof in [squashed-geronimus.md](squashed-geronimus.md) supplements polynomial pole clearing with an exact triangular matrix identity and an analytic moment-symbol estimate; it permits the surplus zeros instead of dividing by their polynomial.

