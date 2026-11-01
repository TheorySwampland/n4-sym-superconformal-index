# A full local weighted-norm bound for compact conformal heat

For a family of free four-dimensional conformal scalars, compact conformal heat evolution does satisfy the stronger map identified in [heat-map-renyi.md](heat-map-renyi.md). The bound applies to every global vector, including arbitrary coherent superpositions and particle numbers. It is obtained from a controlled local comparison of the compact conformal Gibbs state, followed by a positive global operator inequality. It does not replace the full local weighted norm by one vacuum modular norm.

## A sufficient spectral sum

First work in a finite tensor-factor regulator with local vacuum density $\sigma$. Identify a global vector $\psi$ with its coefficient matrix $C_\psi$, so its local density is $C_\psi C_\psi^*$. For $q>1$ put $\gamma=(q-1)/q$ and define

\[
\|\psi\|_{2q,\omega}^{\rm vec}
=\|\sigma^{-\gamma/2}C_\psi\|_{2q},
\qquad
\bigl(\|\psi\|_{2q,\omega}^{\rm vec}\bigr)^2
=\|\omega_\psi|_B\|_{q,\omega}.
\tag{1}
\]

For normalized $\psi$, the square is $\exp[\gamma\widetilde D_q^B(\psi\Vert\omega)]$. This vector norm is the corresponding noncommutative $L^{2q}$ norm in the standard-representation formulation; see [Berta, Scholz and Tomamichel, arXiv:1608.05317](https://arxiv.org/abs/1608.05317).

Let a positive global generator $L$ have an orthonormal energy eigenbasis $\psi_n$, with energies $E_n$. Define

\[
a_n^2=\exp[\gamma\widetilde D_q^B(\psi_n\Vert\omega)].
\]

The triangle inequality and Cauchy–Schwarz give the precise sufficient criterion

\[
\boxed{
\sum_n e^{-2bE_n}a_n^2<\infty
\quad\Longrightarrow\quad
\|e^{-bL}\xi\|_{2q,\omega}^{\rm vec}
\leq
\left(\sum_n e^{-2bE_n}a_n^2\right)^{1/2}\|\xi\|.
}
\tag{2}
\]

This includes cross terms and arbitrary superpositions: it is a linear vector-map estimate, not an estimate only on diagonal mixtures. A bound on the number of energy states without an estimate on $a_n$ does not establish (2).

There is a stronger useful route when $e^{-sL}$ is trace class. Put $\tau_s=e^{-sL}/\chi(s)$, with $\chi(s)=\operatorname{Tr}e^{-sL}$. The elementary rank-one operator inequality

\[
|e^{-sL/2}\xi\rangle\langle e^{-sL/2}\xi|
\leq\|\xi\|^2e^{-sL}
\tag{3}
\]

implies, after restricting to the local algebra and using monotonicity of the positive weighted $L^q$ norm,

\[
\boxed{
\|e^{-sL/2}\xi\|_{2q,\omega}^{\rm vec}\!{}^2
\leq\chi(s)
\exp[\gamma\widetilde D_q^B(\tau_s\Vert\omega)]\,\|\xi\|^2.
}
\tag{4}
\]

Unlike a generic global canonical-mixture estimate, (4) uses a trace-class compact generator and a separately established local Rényi bound. The calculation below provides that bound for an actual CFT family.

## The free conformal family

Take $m$ independent real massless conformal scalars in four dimensions, in the vacuum Fock representation. For a ball of radius $R$, define the adapted compact conformal generator

\[
L_R=\frac12(RP+C/R),
\qquad C=K_0\geq0.
\tag{5}
\]

The vacuum full modular generator of this ball is

\[
k_B=\pi(RP-C/R).
\]

The one-particle compact generator $l_R$ has eigenvalues $n\geq1$ with multiplicities $n^2$. Its character and the full Fock character are

\[
\chi_1(t)=\sum_{n\geq1}n^2e^{-nt}
=\frac{e^{-t}(1+e^{-t})}{(1-e^{-t})^3},
\qquad
\chi_m(t)=\prod_{n\geq1}(1-e^{-nt})^{-mn^2}.
\tag{6}
\]

The compact Gibbs state $\tau_s=e^{-sL_R}/\chi_m(s)$ is quasifree. Its added covariance relative to vacuum on the real ball subspace is

\[
\mathcal R_s=2E_B n_s(l_R)E_B,
\qquad
n_s(l_R)=\sum_{j\geq1}e^{-jsl_R}.
\tag{7}
\]

This is a compact conformal Gibbs state, not a Minkowski-translation KMS state. The following proof concerns exactly this state.

For $s>0$ choose

\[
a_s=\frac1\pi\arctan\!\left[\tanh(s/16)\right]
\in(0,1/4),
\tag{8}
\]

and put

\[
K_s=16\left(1+\frac1{a_s}\right)
\frac{\chi_1(s/2)}{1-e^{-s}},
\qquad
\gamma_s=\min\left\{a_s,\frac1{2K_s}\right\}.
\tag{9}
\]

Then

\[
\boxed{
\widetilde D_q^{B_R}(\tau_s\Vert\omega)
\leq mK_s,
\qquad
0<\gamma=\frac{q-1}{q}\leq\gamma_s.
}
\tag{10}
\]

All constants are independent of an ultraviolet cutoff and of $R$; the latter is removed by conformal scaling.

## Compact heat controls the weighted covariance

The positive-energy conformal factorization of [Buchholz, D'Antoni and Longo, math-ph/0603083v2, Theorem 3.3](https://arxiv.org/html/math-ph/0603083v2#S3.SS2) gives

\[
e^{-t l_R}
=e^{-\tanh(t/4)Rp}
 e^{-\sinh(t/2)c/R}
 e^{-\tanh(t/4)Rp},
\tag{11}
\]

where $p,c$ are the positive one-particle translation and special-conformal generators. The ball modular contraction in [local-modular-renyi.md](local-modular-renyi.md) says that $e^{ak_B}e^{-uRp}$ is contractive for $u\geq\tan(\pi a)$.

By construction, $\tan(\pi a_s)=\tanh(s/16)$. Taking $t=s/4$ in (11) therefore proves

\[
\boxed{\|e^{a_s k_B}e^{-s l_R/4}\|\leq1.}
\tag{12}
\]

Consequently, for $j\geq1$,

\[
M_j=e^{a_s k_B}e^{-jsl_R/2}
=\left(e^{a_s k_B}e^{-sl_R/4}\right)
 e^{-(j/2-1/4)sl_R}
\]

satisfies

\[
\|M_j\|_{\mathrm{HS}}^2
\leq\chi_1((j-1/2)s).
\tag{13}
\]

The positive occupation sum is thus bounded explicitly:

\[
\sum_{j\geq1}\|M_j\|_{\mathrm{HS}}^2
\leq\sum_{n\geq1}\frac{n^2e^{-ns/2}}{1-e^{-ns}}
\leq\frac{\chi_1(s/2)}{1-e^{-s}}.
\tag{14}
\]

Use the real standard-subspace projector

\[
E_B=A(k_B)+J_BB(k_B),
\qquad
A(k)=\frac1{1+e^{-k}},\quad B(k)=\frac1{2\cosh(k/2)},
\]

and the weighted covariance margin

\[
f_\gamma(k)=\tanh(k/2)\coth(\gamma k/2)-1.
\]

The purely spectral estimate proved in [free-local-renyi-upper.md, equations (18)–(24)](free-local-renyi-upper.md) applies to any positive heat generator in (7). Namely, for $0<\gamma\leq a<1/4$,

\[
\operatorname{Tr}_{H_B,\mathbb R}
\left[f_\gamma(k_B)^{-1/2}\mathcal R_s
 f_\gamma(k_B)^{-1/2}\right]
\leq16\left(1+\frac1a\right)\gamma
\sum_{j\geq1}\|e^{ak_B}e^{-jsl_R/2}\|_{\mathrm{HS}}^2.
\tag{15}
\]

The real trace normalization is the same as in the Gaussian displacement determinant. Combining (14) and (15), with $a=a_s$, gives $\operatorname{Tr}T_\gamma\leq K_s\gamma$ for one species. The determinant and finite-subalgebra compression theorem in [quasifree-renyi-continuum.md](quasifree-renyi-continuum.md) then proves (10). For $m$ species the weighted noise is a direct sum: its norm is unchanged, while its trace and determinant logarithm multiply by $m$. Thus the order interval in (10) does not shrink with $m$.

## The full heat-map theorem

Substituting (10) into the rank-one domination (4) proves

\[
\boxed{
\|e^{-sL_R/2}\xi\|_{2q,\omega}^{\rm vec}
\leq C_{m,s,q}^{1/2}\|\xi\|,
\qquad
C_{m,s,q}=\chi_m(s)e^{\gamma mK_s},
\quad 0<\gamma\leq\gamma_s.
}
\tag{16}
\]

Equivalently, for every positive local observable $A$,

\[
\boxed{
\|e^{-sL_R/2}Ae^{-sL_R/2}\|_\infty
\leq C_{m,s,q}\|A\|_{p,\omega}^{\rm obs},
\qquad p=\frac1\gamma.
}
\tag{17}
\]

This is the actual two-sided weighted-observable estimate from [heat-map-renyi.md](heat-map-renyi.md), specialized to compact conformal heat. It bounds the whole vector map, rather than the single norm $\|\Delta_B^{-a}\psi\|$.

Every normalized compact-energy eigenstate $\psi_n$ satisfies the explicit family bound

\[
\exp[\gamma\widetilde D_q^B(\psi_n\Vert\omega)]
\leq C_{m,s,q}e^{sE_n}.
\tag{18}
\]

Indeed, $|\psi_n\rangle\langle\psi_n|\leq e^{sE_n}e^{-sL_R}$. Thus the spectral sum (2) also converges for heat parameter $b>s/2$, with upper bound $C_{m,s,q}\chi_m(2b-s)$. Equation (16) is stronger because it avoids this extra character factor. The family (18) includes the complete free Fock spectrum and all its conformal descendants, not only one protected-primary block.

For a normalized global vector $\psi\in\operatorname{Dom}e^{sL_R/2}$, equation (16) gives

\[
\boxed{
\widetilde D_q^B(\psi\Vert\omega)
\leq\frac1\gamma\log C_{m,s,q}
+\frac1\gamma\log\langle\psi,e^{sL_R}\psi\rangle.
}
\tag{19}
\]

In particular, a vector with compact energy at most $E$ has the bound $\gamma^{-1}(\log C_{m,s,q}+sE)$. No strict local preparation hypothesis is used.

## Vacuum-projector limit in the stronger norm

As $s\to\infty$,

\[
a_s\to\frac14,
\qquad K_s\sim80e^{-s/2},
\qquad\log\chi_m(s)\sim m e^{-s}.
\tag{20}
\]

For every fixed $q<4/3$, the order condition eventually holds and $C_{m,s,q}\to1$ at fixed $m$. In particular, taking $s=2\log m+O(1)$ makes the constant in (16) bounded as the species number grows, once the additive constant is chosen sufficiently large.

An explicit uniform formulation is available. Fix $0<\gamma<1/4$ and choose $s_c>0$ with $\gamma\leq a_{s_c}$ and $K_{s_c}\gamma\leq1/2$. Such an $s_c$ exists by (20); the first condition is equivalent to $s_c\geq16\operatorname{artanh}(\tan\pi\gamma)$. Set

\[
s_m=s_c+2\log(m+1),\qquad
B_c=\frac{\chi_1(s_c)}{1-e^{-s_c}}.
\tag{20a}
\]

The positive character formula shows $K_{s_m}\leq K_{s_c}/(m+1)$, while

\[
\log\chi_m(s_m)
\leq m\frac{\chi_1(s_m)}{1-e^{-s_m}}
\leq\frac{m}{(m+1)^2}B_c\leq\frac{B_c}{4}.
\]

Thus the same $q=(1-\gamma)^{-1}$ works for all $m\geq1$ and

\[
\boxed{C_{m,s_m,q}\leq\exp(B_c/4+\gamma K_{s_c}),}
\tag{20b}
\]

which is independent of species number. Both inequalities follow because $r(1+r)/(1-r)^3$ divided by $r$ increases with $r\in(0,1)$; here $r=e^{-s/2}$ for $K_s$ and $r=e^{-s}$ for $B_c$. This supplies a concrete logarithmic compact-heat scale for uniform full-map control.

There is also convergence of the entire vector map to the vacuum projection. Fix $s_0$ for which (16) holds at the chosen $q$, and let $P_0=|\Omega\rangle\langle\Omega|$. The free compact spectrum has gap one, so for $s\geq s_0$,

\[
e^{-sL_R}(I-P_0)
\leq e^{-(s-s_0)}e^{-s_0L_R}.
\]

Repeating the rank-one domination argument on $(I-P_0)\xi$ gives

\[
\boxed{
\|e^{-sL_R/2}-P_0\|_{
\mathcal H\to L^{2q}_{\rm vec}(\mathcal M,\omega)}
\leq C_{m,s_0,q}^{1/2}e^{-(s-s_0)/2}.
}
\tag{21}
\]

This proves the suggested large-heat vacuum-projector mechanism in the full local weighted norm for this CFT family.

## Scope relative to Minkowski thermal states

The generator $L_R=(RP+C/R)/2$ is compact and adapted to the ball. The estimate does not establish the analogous map for $e^{-bP}$. Compact heat damps the positive special-conformal generator as well as translations; the order and factorization inequalities point toward stronger damping, not toward an upper bound for the less-damped Minkowski semigroup.

For the confining family $H_\epsilon=P+\epsilon^2C\simeq2\epsilon D$, fixed physical heat time corresponds to a compact heat parameter tending to zero as $\epsilon\to0$. The character factor in (16) then becomes expensive, and the canonical ratio issue in [heat-map-renyi.md](heat-map-renyi.md) remains. Likewise, choosing a small ball does not allow one to replace the physical Hamiltonian by $L_R/R$ without changing the state or observable dynamics.

For interacting CFTs, the spectral sum (2) and rank-one implication (4) remain exact sufficient criteria. The proved local compact-Gibbs bound (10), however, uses the free Gaussian displacement representation. A character by itself does not replace that step. No full interacting SYM heat-map or continued-bounce bound is inferred.

The free-CFT estimate is a new derivation in this research unit and inherits the continuum Gaussian argument in the linked note; it remains subject to independent mathematical review.
