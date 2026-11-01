# Ball modular control and Rényi domain

The vacuum modular Hamiltonian of a ball supplies a useful energy-damping estimate, but it does not directly bound the local thermal sandwiched Rényi divergence required in [entropy-to-moment.md](entropy-to-moment.md). This note identifies the precise missing step. It also gives an obstruction within an actual four-dimensional local CFT: for a free conformal scalar, the local thermal-versus-vacuum sandwiched divergence is infinite above a geometry-dependent order, despite finite ball modular energy. This is not a counterexample to problem 117 or to the proposed near-one criterion at a fixed ball-to-temperature ratio. A complementary positive result, obtained by exploiting the free theory's Gaussian covariance rather than the modular contraction alone, is derived in [free-local-renyi-upper.md](free-local-renyi-upper.md).

## Modular contraction

Write $\Delta_B$ for the vacuum modular operator of the causal completion of the ball $B_R$, and let $P=H\geq0$ be the Minkowski Hamiltonian. The operator $-\log\Delta_B$ is the **full** modular generator. In a conformal representation it is

\[
-\log\Delta_B=\pi(RP-C/R),
\qquad C=K_0\geq0.
\tag{1}
\]

It differs from the one-sided modular Hamiltonian appearing in a density-matrix formula. The latter is formally

\[
K_B^{\rm loc}=2\pi\int_{|\mathbf x|<R}
\frac{R^2-|\mathbf x|^2}{2R}\,T_{00}(0,\mathbf x)\,d^3x
+\text{constant}.
\tag{2}
\]

The conformal-ball modular flow is established by the conformal mapping in [Casini, Huerta and Myers, arXiv:1102.0440](https://arxiv.org/abs/1102.0440). The full generator subtracts the corresponding complement term. In particular, knowing (1) does not identify the modular Hamiltonian of a thermal state restricted to $B_R$.

There is an all-dimensional theorem stronger than the formal generator inequality. [Longo, arXiv:2409.14408, Theorem 2.10](https://arxiv.org/html/2409.14408v1#S2.Thmtheorem2.10) proves, for a local positive-energy translation-covariant net and a region of width $2R$,

\[
e^{-2R\tan(2\pi a)P}\leq\Delta_B^{2a},
\qquad 0<a<\frac14,
\tag{3}
\]

in quadratic-form order when the local standard subspace is standard. Equivalently, taking the bounded closure and then the adjoint gives

\[
\boxed{
\|\Delta_B^{-a}e^{-bP}\|\leq1,
\qquad b\geq R\tan(2\pi a).
}
\tag{4}
\]

No two-dimensional chiral-CFT assumption enters that theorem: its appendix obtains the arbitrary-dimensional result by projecting the original net onto a time-space plane. Equation (4) follows from a genuine modular/positive-energy argument, not from exponentiating $-\log\Delta_B\leq2\pi RP$; exponential is not operator monotone.

For a conformal ball, the sharper condition $b\geq R\tan(\pi a)$ follows from the positive-energy conformal semigroup and the exact $SL(2,\mathbb R)$ factorization. With $c=\cos(\pi a)$, $s=\sin(\pi a)$, $d=c+bs/R$, its matrix factorization is

\[
\begin{pmatrix}c&i(bc-Rs)\\-is/R&d\end{pmatrix}
=
\begin{pmatrix}1&iu\\0&1\end{pmatrix}
\begin{pmatrix}d^{-1}&0\\0&d\end{pmatrix}
\begin{pmatrix}1&0\\-iv&1\end{pmatrix},
\quad
u=\frac{bc-Rs}{d},\quad v=\frac{s}{Rd}.
\tag{5}
\]

The two triangular factors represent $e^{-uP}$ and $e^{-vC}$; the real diagonal factor is a unitary dilation. For $0<a<1/2$ and $b\geq R\tan(\pi a)$, both semigroup parameters are nonnegative. In a positive-energy conformal representation with its standard contractive holomorphic semigroup extension, (5) therefore gives

\[
\Delta_B^{-a}e^{-bP}=e^{-uP}U_d e^{-vC},
\qquad
\boxed{\|\Delta_B^{-a}e^{-bP}\|\leq1}.
\tag{5a}
\]

The equality is first the analytic continuation of the group identity on a common analytic-vector domain and then identifies its bounded closure with the contractive right side. The lift is chosen continuously from $a=0$, fixing any universal-cover ambiguity. The required representation theorem is [Morinelli, Tanimoto and Weiner, arXiv:1609.02196, Theorem 4.2](https://arxiv.org/html/1609.02196v2#S4): a positive-energy unitary Möbius representation extends continuously to the closed complex contraction semigroup, holomorphically on its interior. Their proof uses dense analytic vectors and identifies the continuation with contractions; their preceding paragraph explicitly identifies the universal-cover version as [Olshanskii, *Invariant cones in Lie algebras, Lie semigroups, and the holomorphic discrete series*, Theorem 4.5](https://doi.org/10.1007/BF01106156). The universal-cover form is the appropriate input when conformal dimensions are not integral. This is a representation theorem for the time-axis conformal subgroup in four dimensions; no chiral net, diffeomorphism covariance, or chiral split-property conclusion is being imported. Equations (5)–(5a) consequently apply under the usual positive-energy conformal-representation and geometric-ball-modularity hypotheses. The general all-dimensional estimate (4) remains available without conformal symmetry. Both have the near-zero scale $b=O(Ra)$.

## Conformal character refinement

The same factorization gives an exact Schatten statement when the conformal character is finite. Set $M=\Delta_B^{-a}e^{-bP}$ and impose the strict condition $b>R\tan(\pi a)$. Moving the unitary dilation to the right in (5a) gives

\[
M=e^{-uP}e^{-wC}U_d,
\qquad w=vd^2,
\qquad uw=\frac{\sin(\pi a)}R\bigl(b\cos(\pi a)-R\sin(\pi a)\bigr)>0.
\tag{5b}
\]

Consequently $M^*M$ is unitarily conjugate to $e^{-wC}e^{-2uP}e^{-wC}$. Its positive semigroup matrix has trace $2+4uw$. Positive-energy representation theory identifies this operator, up to a unitary conjugation, with $e^{-2sL_0}$, where

\[
L_0=\frac{RP+C/R}{2},\qquad
s=2\operatorname{arsinh}\sqrt{uw},
\qquad
\cosh s=\cos(2\pi a)+\frac bR\sin(2\pi a).
\tag{5c}
\]

Thus, for any Schatten order $\ell>0$ for which the trace exists,

\[
\boxed{
\|M\|_{\mathcal S_\ell}
=\left[\operatorname{Tr}e^{-\ell sL_0}\right]^{1/\ell}.
}
\tag{5d}
\]

The normalization agrees with [Buchholz, D'Antoni and Longo, math-ph/0603083, Propositions 3.1–3.2 and Eq. (3.4)](https://arxiv.org/html/math-ph/0603083v2#S3.SS2): the singular values of a two-generator heat product are those of $e^{-2\operatorname{arsinh}\sqrt{uw}\,L_0}$. Those statements concern any positive-energy representation of the universal cover of the Möbius group. The source's subsequent local-net consequences require additional trace/nuclearity hypotheses; its explicit higher-dimensional application treats the free massless scalar.

This refinement identifies a trace cost rather than eliminating it. For $m$ independent four-dimensional free conformal scalars,

\[
\operatorname{Tr}e^{-sL_0}
=\prod_{n\geq1}(1-e^{-sn})^{-mn^2},
\qquad
\log\operatorname{Tr}e^{-sL_0}
\sim\frac{m\pi^4}{45s^3}\quad(s\downarrow0).
\tag{5e}
\]

The last asymptotic follows by expanding the logarithm and using $\sum_n n^2e^{-skn}\sim2/(sk)^3$, so its coefficient is $2\zeta(4)=\pi^4/45$. At fixed $b/R$, $s\sim2\sqrt{\pi ab/R}$ as $a\downarrow0$. A trace estimate therefore becomes more costly near order one: if $a\asymp c^{-\kappa}$ and $m\asymp c$, the logarithm of this trace scales as $c^{1+3\kappa/2}$. This is a statement about the unrestricted character in the exact free CFT comparison; it is not a lower bound on a fixed-probe thermal moment or on the sought SYM divergence. No step in (5b)–(5e) controls the relative-modular supremum below.

That scaling concerns trace order one, or a fixed Schatten order. If an application uses a rank-dependent Schatten order $\ell$, equation (5d) must instead retain both $\ell s$ and the prefactor $1/\ell$; the fixed-order estimate is not an obstruction to every possible choice of norm.

## Why the contraction is not a thermal Rényi bound

Let $\Psi$ represent the compared state on the local algebra, and let $\Omega$ be the vacuum. The sandwiched divergence has the variational formula

\[
\widetilde D_q^B(\Psi\Vert\Omega)
=\frac{q}{q-1}\sup_{\|\chi\|=1}
\log\langle\Psi,
\Delta_{\chi|\Omega}^{-(q-1)/q}\Psi\rangle,
\qquad q>1.
\tag{6}
\]

The convention here is $\Delta_{\chi|\Omega}=\sigma_B\otimes\rho_{\chi,B'}^{-1}$ in a type-I approximation. Taking $\chi=\Omega$ shows

\[
\widetilde D_q^B(\Psi\Vert\Omega)
\geq\frac{q}{q-1}
\log\|\Delta_B^{-(q-1)/(2q)}\Psi\|^2.
\tag{7}
\]

These are [Moosa, Rath and Su, arXiv:2007.15025, Eqs. (16) and (23)–(24)](https://arxiv.org/html/2007.15025v2#S2.SS2). Thus (4) bounds a necessary modular norm, one particular term **below** the supremum in (6). An upper bound on that term does not upper-bound the divergence. The same source describes Euclidean states whose angular support makes the norm in (7), hence the divergence, infinite; the relevant domain issue is present in relativistic QFT itself.

A useful algebraic check is the following conditional upper-bound implication. Its global exponential-energy assumption will turn out to be too strong for nontrivial exactly localized states, as explained after (9). Suppose $\Psi=U_B\Omega$, where $U_B$ is a unitary in the ball algebra. Its complement state is exactly the vacuum, so its relative modular operator is $\Delta_B$. The Petz divergence is consequently

\[
D_q^{\rm P}(\Psi\Vert\Omega)
=\frac1{q-1}\log
\|\Delta_B^{-(q-1)/2}\Psi\|^2.
\tag{8}
\]

Using $\widetilde D_q\leq D_q^{\rm P}$, (4), and $a=(q-1)/2$ proves the precise sufficient statement

\[
\boxed{
\widetilde D_q^B(U_B\Omega\Vert\Omega)
\leq\frac1{q-1}\log\langle U_B\Omega,
e^{2bP}U_B\Omega\rangle,
\quad
b=R\tan\!\bigl(\pi(q-1)\bigr),\quad1<q<\frac32.
}
\tag{9}
\]

The right side must be finite; ordinary finite energy is insufficient. Using the sharper conformal contraction changes $b$ to $R\tan[\pi(q-1)/2]$ and permits $q<2$. Under the usual positive-energy and timelike-tube assumptions, however, exact vacuum agreement outside a bounded region plus any positive exponential moment of global energy forces the global vacuum; [split-collar-renyi.md](split-collar-renyi.md) proves this statement for normal states, including localized isometry preparations. Thus (9) does not furnish a nontrivial exactly localized preparation method. A split inclusion cannot produce the required nonvacuum purification with this global exponential-energy property. Any useful thermal application has to retain a finite-collar relative-modular estimate or relax exact localization with a quantitative comparison, rather than assume the right side of (9) finite.

Similarly, the identity $D=\Delta\langle K_B^{\rm loc}\rangle-\Delta S_B$ controls order one only after the entropy term is handled. It does not give a right-neighborhood of order one, uniformly in rank, regulator, or volume.

## Same-theory thermal obstruction in four dimensions

Consider one real free massless conformal scalar in four-dimensional Minkowski space, with its ordinary translation-invariant thermal state at inverse temperature $\beta$ and its vacuum. These are states of the same local CFT. Let $f\in C_c^\infty(B_1)$ be real and nonzero, and define the spatially smeared local field

\[
X_R=\int R^{-3}f(\mathbf x/R)\phi(0,\mathbf x)\,d^3x.
\tag{10}
\]

The spectral projections of $X_R$ belong to the ball algebra. Its vacuum and thermal measurement distributions are centered Gaussians, of variances

\[
V_0(R)=\int\frac{d^3k}{(2\pi)^3}
\frac{|\widehat f(R\mathbf k)|^2}{2|\mathbf k|}
=\frac{A_f}{R^2},
\tag{11}
\]

\[
V_\beta(R)=\frac1{R^2}\int\frac{d^3u}{(2\pi)^3}
\frac{|\widehat f(\mathbf u)|^2}{2|\mathbf u|}
\coth\frac{\beta|\mathbf u|}{2R}.
\tag{12}
\]

These formulas follow directly from the oscillator occupation number $n_\beta(k)=(e^{\beta k}-1)^{-1}$ and $2n_\beta+1=\coth(\beta k/2)$. Define

\[
B_f=\int\frac{d^3u}{(2\pi)^3}
\frac{|\widehat f(\mathbf u)|^2}{|\mathbf u|^2},
\qquad \kappa_f=B_f/A_f>0.
\]

Both constants are finite in three spatial dimensions. Since $\coth x\geq1/x$,

\[
r_R:=\frac{V_\beta(R)}{V_0(R)}
\geq\kappa_f\frac R\beta,
\qquad
r_R\sim\kappa_f\frac R\beta
\quad(R/\beta\to\infty).
\tag{13}
\]

The asymptotic follows by dominated convergence using $\coth x\leq1+x^{-1}$. For centered normal distributions of variances $rV$ and $V$, elementary Gaussian integration gives

\[
D_q^{\rm cl}(\mathcal N(0,rV)\Vert\mathcal N(0,V))
=-\frac12\log r
-\frac1{2(q-1)}\log\bigl[q-(q-1)r\bigr]
\tag{14}
\]

when $q-(q-1)r>0$, and $+\infty$ otherwise. At order one the same measurement has finite relative entropy $(r-1-\log r)/2$. Data processing under the measurement of $X_R$ therefore proves

\[
\boxed{
\widetilde D_q^{B_R}(\omega_\beta\Vert\omega_0)=\infty
\quad\text{if}\quad
r_R\geq\frac q{q-1}.
}
\tag{15}
\]

In particular, it is sufficient that

\[
\frac R\beta\geq\frac q{\kappa_f(q-1)}.
\tag{16}
\]

This conclusion uses one bounded-region measurement and hence does not rely on global disjointness of the vacuum and thermal representations. It survives the continuum limit. The known ball modular energy is nevertheless finite:

\[
\Delta\langle K_B^{\rm loc}\rangle
=\frac{8\pi^2}{15}\epsilon_\beta R^4
=\frac{4\pi^4}{225}\left(\frac R\beta\right)^4,
\qquad
\epsilon_\beta=\frac{\pi^2}{30\beta^4}.
\tag{17}
\]

Equation (17) is just integration of (2) against the homogeneous thermal stress tensor. This note does not need an independent theorem about the full continuum order-one entropy to establish (15): finite modular energy alone is already inadequate as a universal finite upper bound on order-$q$ divergence. In a finite-mode Gaussian regulator the thermal covariance differs from the vacuum covariance by positive classical displacement noise; entropy concavity then also gives $\Delta S_B\geq0$ and $D_1\leq\Delta K_B$. Passing that latter statement to a continuum local algebra requires the usual approximation argument and is not used as an extra assumption in (15).

For $m$ independent scalar copies, sandwiched divergences add whenever finite, while a divergence in one copy remains infinite. The central charge is $c=m/120$. Thus the example retains exact four-dimensional locality, unitarity, conformal symmetry, and a controllable central-charge parameter.

## Consequence for the midpoint route

At fixed $R/\beta$, (15) does not show divergence at $q_N=1+c_N^{-\kappa}$ for large $N$. Its content is the necessary dependence of the allowed right-neighborhood of one on localization geometry. In particular, a radius sent to infinity to capture the exact noncompact time filter cannot be ignored while controlling the Rényi order.

The semigroup contraction and the thermal example fit together: imaginary modular evolution has an energy scale of order $R(q-1)$, and a finite-temperature comparison has an available Euclidean scale of order $\beta$. A rank-uniform thermal theorem would have to combine this domain information with control of the supremum in (6), or equivalently the appropriate local noncommutative $L^q$ norm. A ball modular-energy expectation and finite conformal nuclearity alone are not that theorem. No such thermal estimate for the prescribed interacting SU($N$) sequence is proved here.
