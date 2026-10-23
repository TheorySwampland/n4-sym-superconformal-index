# Complete cyclotomic residue as a graded transfer

Date: 2026-10-23. The full logarithmic scalar residue admits an exact finite transfer in the rank grading. The singular part of the coherent Cauchy Fredholm logarithm is a projected dilogarithm; every remaining cycle, every normal derivative required by the residue, and the complete physical pair source stay in an explicit regular operator. No low-normal-order truncation is made.

The root-of-unity split also gives a precise limitation. It produces a \(d\)-component Hardy operator, not a finite-dimensional spectral block. Each root-of-unity eigenspace has infinite multiplicity at the wall, and the corresponding spectral projections grow without bound on approach. Thus projection onto residues modulo \(d\) does not remove the Abel tail. The new representation has no large-rank norm estimate, and the deduction awaits independent review.

The physical source and normal coordinate are those of [cyclotomic theta contact](double-scalar-cyclotomic-theta-current.md). The [finite exposed-source theorem](double-scalar-cyclotomic-defect-current-29.md) is a different, low-order reduction; the present formula retains the full order needed by the actual scalar residue.

## Coherent Cauchy determinant

Fix \(d\ge2\), a primitive \(d\)-th root \(\omega\), and \(N\ge d\). Set

\[
\lambda(h)=\omega(1-h)^{1/d},\qquad m=\lfloor N/d\rfloor.
\tag{1}
\]

For an analytic coherent symbol

\[
g(z)=e^{V(z)},\qquad
V(z)=\sum_{n\ge1}(x_nz^n+y_nz^{-n}),
\tag{2}
\]

define, initially on \(|\lambda|<1\),

\[
C_\lambda(z,w)=\frac1{1-\lambda z/w}
=\sum_{n\ge0}\lambda^n(z/w)^n,
\qquad
\mathfrak D(\kappa,h;V)=\det(1+\kappa M_gC_\lambda).
\tag{3}
\]

The operator is trace class on the unit circle. The Fredholm coefficient is

\[
[\kappa^N]\mathfrak D
=\frac1{N!}\int_{\mathbb T^N}
\prod_i g(z_i)\det_{i,j}\!\left[\frac1{1-\lambda z_i/z_j}\right]d\mu(Z).
\tag{4}
\]

All manipulations near \(h=0\) below take place first in the finite algebra
\(\mathbb C[\kappa]/(\kappa^{N+1})\). This order is essential: poles from arbitrarily long cycles accumulate at a root of unity, so no common normal disk for the untruncated infinite grand series is asserted.

For a cycle of length \(l\), let

\[
\tau_l(h;V)=
\left\langle\mathcal P_{l,\lambda(h)},\prod_{i=1}^l g(z_i)\right\rangle,
\tag{5}
\]

where \(\mathcal P\) is the normalized closed cycle current. Its Fourier formula proves that \(\tau_l\) is holomorphic near \(h=0\). The exact trace is

\[
\operatorname{Tr}(M_gC_\lambda)^l
=\frac{\tau_l(h;V)}{1-\omega^l(1-h)^{l/d}}.
\tag{6}
\]

This is the whole cycle pairing; no absolute value or separate denominator bound is involved.

## Projected singular logarithm

Put \(A=z^d\) and define the full polygon product

\[
G_d(A)=\prod_{r=0}^{d-1}g(\omega^rz)
=\exp\!\left[d\sum_{n\ge1}(x_{dn}A^n+y_{dn}A^{-n})\right].
\tag{7}
\]

For \(l=ds\), the limiting cycle is \(s\) copies of the same regular \(d\)-gon. Therefore

\[
\tau_{ds}(0;V)=\operatorname{CT}_A G_d(A)^s,
\qquad
1-(1-h)^s=sh+O(h^2).
\tag{8}
\]

The logarithmic Fredholm expansion now gives the exact identity modulo \(\kappa^{N+1}\),

\[
\boxed{
\log\mathfrak D(\kappa,h;V)
=\frac{\Psi_d(\kappa,V)}h+\mathcal R_N(\kappa,h;V),
}
\tag{9}
\]

where

\[
\begin{aligned}
\Psi_d(\kappa,V)
&=\sum_{s=1}^{m}
\frac{(-1)^{ds+1}\kappa^{ds}}{d s^2}
\operatorname{CT}_A G_d(A)^s\\
&=-\frac1d\operatorname{CT}_A
\operatorname{Li}_2\!\left((-\kappa)^dG_d(A)\right)
\pmod{\kappa^{N+1}},
\end{aligned}
\tag{10}
\]

and the regular part is explicitly

\[
\boxed{
\begin{aligned}
\mathcal R_N(\kappa,h;V)
=\sum_{l=1}^{N}\frac{(-1)^{l+1}\kappa^l}{l}
\left[
\frac{\tau_l(h;V)}{1-\omega^l(1-h)^{l/d}}
-\mathbf1_{d\mid l}\frac{\tau_l(0;V)}{(l/d)h}
\right].
\end{aligned}
}
\tag{11}
\]

Every bracket in (11) is holomorphic in \(h\) at zero. At fixed rank, the normalized-cycle estimates provide a common normal disk of size comparable to the supplied source width divided by \(N\). The projected singular logarithm depends only on coherent modes divisible by \(d\); all other modes remain in \(\mathcal R_N\).

Exponentiating (9) in the finite graded algebra is exact:

\[
\boxed{
\mathfrak D
=\sum_{r=0}^{m}\frac{\Psi_d^r}{r!h^r}
e^{\mathcal R_N}
\pmod{\kappa^{N+1}}.
}
\tag{12}
\]

The termination uses the minimum rank degree \(d\) of \(\Psi_d\), not a truncation of the normal expansion. Equation (12) retains the complete Laurent principal part through order \(m\).

## Full physical source

Write the regular pair multiplier from the physical factorization as \(\mathcal U(z,h)\), to distinguish it from a gauge group. It is symmetric under \(z\mapsto z^{-1}\), holomorphic and nonzero on the stated isolated annulus. A logarithm continued on this patch has the normally convergent expansion

\[
\log\mathcal U(z,h)=u_0(h)+\sum_{n\ge1}v_n(h)(z^n+z^{-n}).
\tag{13}
\]

The physical source is

\[
F_N(Z;h)=\mathfrak c(h)^N
\prod_{i<j}\mathcal U(z_i/z_j,h)\,B_N(Z).
\]

Introduce the exact signed heat operator

\[
\mathsf H_v(h)=
\exp\!\left[\sum_{n\ge1}v_n(h)\partial_{x_n}\partial_{y_n}\right],
\tag{14}
\]

and let \(\mathscr B_N\) be the insertion operator for the original \(B_N\). For the actual collective binomial filter, for example,

\[
B_N(Z)=C_K\!\left(1-\frac{p_1(Z)p_{-1}(Z)}{N^2}\right)
\quad\Longrightarrow\quad
\mathscr B_N=C_K\!\left(1-\frac{\partial_{x_1}\partial_{y_1}}{N^2}\right).
\tag{15}
\]

The uninserted case is \(\mathscr B_N=1\). Define the full regular rank scalar

\[
\Xi_N(h)=
\lambda(h)^{-\binom N2}(1-\lambda(h))^N
\mathfrak c(h)^N
\exp\!\left[\binom N2u_0(h)-N\sum_{n\ge1}v_n(h)\right].
\tag{16}
\]

Then the complete closed physical component is

\[
\boxed{
\mathcal I_N^{\rm cl}(h)
=\Xi_N(h)[\kappa^N]
\left.\mathscr B_N\mathsf H_v(h)
\mathfrak D(\kappa,h;V)\right|_{x=y=0}.
}
\tag{17}
\]

To verify the source normalization, use

\[
\sum_{i<j}\log\mathcal U(z_i/z_j,h)
=\binom N2u_0(h)
+\sum_{n\ge1}v_n(h)\bigl(p_n(Z)p_{-n}(Z)-N\bigr).
\tag{18}
\]

The heat operator inserts exactly the quadratic power-sum term. The remaining factor in (16) is the original Cauchy double-alternant scalar. At fixed rank, convergence of the heat action follows from \(\sum|v_n|<\infty\) and \(|p_n|\le N\) on the initial torus. Applying it first on that torus and then using the analytic normalized-cycle continuation justifies (17) through the isolated wall. It does not provide a subquadratic-rank bound.

## Actual logarithmic residue

The original scalar variable satisfies
\(dt/t=-dh/[d(1-h)]\). Combining (12) and (17) gives the full residue, with all required normal orders:

\[
\boxed{
\begin{aligned}
\operatorname*{Res}_{t=t_0}\mathcal I_N^{\rm cl}(t)\frac{dt}{t}
={}&-\frac1d[\kappa^N]
\sum_{r=1}^{m}\frac1{r!}[h^{r-1}]\\
&\left.\frac{\Xi_N(h)}{1-h}\,
\mathscr B_N\mathsf H_v(h)
\left[\Psi_d(\kappa,V)^r e^{\mathcal R_N(\kappa,h;V)}\right]
\right|_{x=y=0}.
\end{aligned}
}
\tag{19}
\]

The order of operations in (19) is part of the identity. In particular, the heat operator acts on the product containing \(\Psi_d^r\), and its coefficients depend on \(h\). It cannot be pulled out of the normal coefficient extraction or replaced by its wall value. The \(r=m\) term retains normal order \(m-1\); no endpoint coefficient is omitted.

There is an equivalent finite Borel form. For a coherent function \(F\), define the regular functional

\[
\mathcal L_N(h)[F]
=\left.\frac{\Xi_N(h)}{1-h}\mathscr B_N\mathsf H_v(h)
\bigl[e^{\mathcal R_N(\kappa,h;V)}F\bigr]\right|_{x=y=0}.
\tag{20}
\]

If \(M_{\Psi_d}\) denotes multiplication by \(\Psi_d\) in the truncated rank algebra, then \(M_{\Psi_d}^{m+1}=0\), and (19) is

\[
-\frac1d[\kappa^N]
\sum_{k=0}^{m-1}\frac1{(k+1)!}
\bigl([h^k]\mathcal L_N(h)\bigr)
M_{\Psi_d}^{k+1}1.
\tag{21}
\]

Thus the singular part is one explicit nilpotent multiplication operator, with a finite Borel-weighted transfer against the complete regular physical functional. Finiteness here refers to the rank grading. The coherent source and its Hardy degrees of freedom have not become finite dimensional.

## Exact residue-class Hardy block

Let \(H^2\) be the nonnegative Fourier space, and let \(T_g\) be Toeplitz multiplication by \(g\) compressed to \(H^2\). The same Fredholm determinant can be written

\[
\mathfrak D=\det_{H^2}(1+\kappa D_\lambda T_g),
\qquad D_\lambda z^n=\lambda^nz^n.
\tag{22}
\]

This follows either from its minors or by moving the Hardy inclusion and projection across the Fredholm product. Split

\[
H^2_z=\bigoplus_{r=0}^{d-1}z^rH^2_A,\qquad A=z^d.
\tag{23}
\]

If \(g(z)=\sum_{k\in\mathbb Z}g_kz^k\), introduce the exact matrix symbol

\[
\mathsf G_{rs}(A)=\sum_{k\in\mathbb Z}g_{r-s+dk}A^k,
\quad 0\le r,s<d,
\qquad
\Lambda(h)=\operatorname{diag}(\lambda(h)^r)_{r=0}^{d-1}.
\tag{24}
\]

Then

\[
\boxed{
\mathfrak D
=\det_{H^2_A\otimes\mathbb C^d}
\left[1+\kappa(D_{1-h}\otimes\Lambda(h))T_{\mathsf G}\right].
}
\tag{25}
\]

No Fourier level is removed in this \(d\)-component transfer. At the level of the finite matrix symbol, \(\Omega=\Lambda(0)\) obeys

\[
(\Omega\mathsf G(A))^d=G_d(A)I_d,
\qquad
\det\bigl(I_d+\kappa\Omega\mathsf G(A)\bigr)
=1-(-\kappa)^dG_d(A).
\tag{26}
\]

One way to prove (26) is to evaluate a polynomial representative on the \(d\) roots of \(A\): multiplication by \(g\) is diagonal there and rotation by \(\omega\) is one weighted cycle. Its product around that cycle is exactly (7). The projected dilogarithm can consequently also be written

\[
\Psi_d
=\int_0^1\frac{ds}{s}\operatorname{CT}_A
\log\det\bigl(I_d+s\kappa\Omega\mathsf G(A)\bigr),
\tag{27}
\]

again in the finite rank grading. Equation (27) identifies the finite residue-class symbol behind the singular term. The Hardy compression and \(D_{1-h}\) still determine the regular part (11).

## Obstruction to a finite spectral projector

Already for \(g=1\), the limiting operator in (22) is

\[
D_\omega z^{r+dk}=\omega^rz^{r+dk},\qquad k\ge0.
\tag{28}
\]

Every root-of-unity eigenvalue has infinite multiplicity. Along real \(h\downarrow0\), \(D_{1-h}\to I\) strongly, but

\[
\|D_{1-h}-I\|_{H^2\to H^2}=1.
\tag{29}
\]

Indeed, high Fourier levels have \((1-h)^k\to0\) at every fixed positive \(h\). A small spectral disk about \(\omega^r\), excluding the other root rays, contains a number of eigenvalues asymptotic to a positive constant times \(h^{-1}\). For a radial cutoff \(1-\epsilon\), the corresponding count is

\[
\#\{k\ge0:(1-h)^{k+r/d}>1-\epsilon\}
=\frac{-\log(1-\epsilon)}h+O(1).
\tag{30}
\]

Thus no fixed finite-rank Riesz block captures even the unmarked singularity uniformly near the wall. The residue-class projections in (23) have infinite rank. A finite matrix built only from the \(d\) root labels would discard exactly the accumulating Hardy levels responsible for the normal pole.

For example, the unmarked determinant is \(\prod_{n\ge0}(1+\kappa\lambda^n)\), and its canonical rational current is

\[
\mathcal I_N^{\rm cl}[F_N=1]
=\frac{(1-\lambda)^N}{\prod_{j=1}^N(1-\lambda^j)}.
\tag{31}
\]

At \(d=2\), \(N=4\), the full logarithmic residue at \(\lambda=-1\) equals \(-3/2\); using only the highest \(h^{-2}\) coefficient would instead give \(-1\). This elementary case already requires the normal transfer retained in (19).

The useful remaining object is therefore the complete regular functional in (20), coupled to the projected singular multiplication. Formula (19) packages the actual scalar residue without exposing one root after another, but it proves no cancellation or growth estimate for its macroscopic heat and normal contraction. Any replacement by a finite spectral projector would need an additional theorem controlling the omitted Hardy tail; the root-of-unity decomposition alone does not supply one.
