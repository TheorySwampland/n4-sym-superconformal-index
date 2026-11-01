# Free four-dimensional local Rényi upper bound

This note derives a positive upper bound for the ordinary thermal state of a real free massless conformal scalar, restricted to a fixed ball, relative to the vacuum restriction of the same theory. The bound has a nonzero interval of Rényi orders above one, is uniform in ultraviolet cutoff, and is additive in the number of independent scalar species. It complements the large-order divergence example in [local-modular-renyi.md](local-modular-renyi.md).

The derivation uses the actual four-dimensional one-particle conformal representation, its exact scalar character, and a thermal covariance estimate. The Gaussian determinant and continuum passage used below are established separately in [quasifree-renyi-continuum.md](quasifree-renyi-continuum.md). No interacting SYM estimate is inferred.

## Statement

Let $\omega_\beta$ be the translation-invariant ordinary thermal state at inverse temperature $\beta>0$ of one real free massless conformal scalar in four spacetime dimensions, and let $\omega_0$ be the vacuum. Restrict both states to the algebra of the causal completion of the ball $B_R$, with $R>0$. Define

\[
z=\frac{\beta}{2R},\qquad
a=\frac{\arctan z}{2\pi}\in\left(0,\frac14\right),
\qquad
K(z)=8\left(1+\frac1a\right)\frac{\sqrt{1+z^2}}{z^3},
\tag{1}
\]

and

\[
\gamma_* =\min\left\{a,\frac1{2K(z)}\right\}>0,
\qquad q_*=(1-\gamma_*)^{-1}>1.
\tag{2}
\]

Then the argument below gives

\[
\boxed{
\widetilde D_q^{B_R}(\omega_\beta\Vert\omega_0)
\leq K(z),\qquad 1<q\leq q_*.
}
\tag{3}
\]

For $m$ independent copies, the same interval applies and

\[
\boxed{
\widetilde D_q^{B_R}(\omega_\beta^{\otimes m}
\Vert\omega_0^{\otimes m})\leq mK(z).
}
\tag{4}
\]

The constants are intentionally nonoptimal. In the large-ball regime,

\[
K(z)\sim16\pi z^{-4}
=256\pi(R/\beta)^4,
\qquad z\downarrow0.
\tag{5}
\]

The available interval can shrink with $R/\beta$; it remains nonzero at every fixed positive ratio. This does not conflict with the geometry-dependent divergence threshold in [local-modular-renyi.md](local-modular-renyi.md).

## One-particle formulation

Let $\mathfrak h$ be the scalar vacuum one-particle Hilbert space, $p\geq0$ its Minkowski Hamiltonian, and $H_B\subset\mathfrak h$ the closed real standard subspace associated with the ball algebra. Its scalar product is $\mu(f,g)=\operatorname{Re}\langle f,g\rangle$. Normalize Weyl operators so that

\[
\omega_0(W(f))=e^{-\|f\|^2/2},
\qquad
\omega_\beta(W(f))=
\exp\left[-\frac12\left\langle f,
\coth\frac{\beta p}{2}\,f\right\rangle\right],
\qquad f\in H_B.
\tag{6}
\]

Thus the relative extra covariance on the real Hilbert space $H_B$ is the positive quadratic form

\[
\mathcal R=2E_B n_\beta(p)E_B\big|_{H_B},
\qquad
n_\beta(p)=\frac1{e^{\beta p}-1}
=\sum_{j\geq1}e^{-j\beta p},
\tag{7}
\]

where $E_B$ is the real orthogonal projection onto $H_B$. The trace estimate below proves the necessary boundedness and trace properties; they are not assumed despite the infrared singularity of $n_\beta(p)$ on the unrestricted one-particle space.

Let $\delta_B$ and $J_B$ be the one-particle modular operator and conjugation and put $k=-\log\delta_B$. The projection formula is

\[
E_B=A(k)+J_BB(k),
\qquad
A(k)=\frac1{1+e^{-k}},\qquad
B(k)=\frac1{2\cosh(k/2)}.
\tag{8}
\]

This is the standard-subspace identity $E_B=(1+S_B)(1+\delta_B)^{-1}$; see [Longo, *Modular Structure of the Weyl Algebra*, Eq. (11)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9018671/). Since $B$ is even and $J_BkJ_B=-k$, $J_BB(k)=B(k)J_B$. The formula concerns real-linear projection on the one-particle space, not projection on a chiral sector.

For $0<\gamma<1$ define the positive even function

\[
f_\gamma(k)=
\tanh(k/2)\coth(\gamma k/2)-1,
\qquad f_\gamma(0)=\frac{1-\gamma}{\gamma}.
\tag{9}
\]

In a finite oscillator decomposition, $1+f_\gamma$ is the covariance of the normalized $\gamma$th power of the reference Gaussian density matrix, measured relative to its original covariance. This characterization is only used as a way to derive the function: on the continuum local algebra, (9) is defined by one-particle modular spectral calculus, without asserting that a normalized power of a type-III density matrix exists.

To match the real Gaussian covariance convention precisely, define the skew-adjoint polarizer $D_B$ by $\mu(f,D_Bg)=\operatorname{Im}\langle f,g\rangle$ for $f,g\in H_B$, with the complex inner product linear in its second argument. Then

\[
D_B=-E_Bi\big|_{H_B}
=i\frac{\delta_B-1}{\delta_B+1}\bigg|_{H_B}
=-i\tanh(k/2)\big|_{H_B}.
\tag{9a}
\]

The Gaussian formulation on the complexification of the real space uses $d=iD_B$ and the even function $F_\gamma(d)=d\coth(\gamma\operatorname{artanh}d)-1$. Since $d^2=-D_B^2=\tanh^2(k/2)|_{H_B}$, its real restriction is exactly $f_\gamma(k)|_{H_B}$. Thus (10) is the weighted noise operator appearing in the Gaussian determinant and compression theorem, with no factor-of-two change in the covariance or trace.

An even function of $k$ preserves $H_B$ and commutes with $E_B$. The weighted noise form of interest is therefore

\[
T_\gamma=f_\gamma(k)^{-1/2}\mathcal R
f_\gamma(k)^{-1/2}
\quad\text{on }H_B.
\tag{10}
\]

We will prove

\[
\boxed{\operatorname{Tr}_{H_B,\mathbb R}T_\gamma
\leq K(z)\gamma,\qquad0<\gamma\leq a.}
\tag{11}
\]

The real trace is appropriate because the Gaussian displacement covariance is a covariance of real variables.

## Exact modular smoothing

The ball modular semigroup result in [local-modular-renyi.md, Eq. (5d)](local-modular-renyi.md) applies to this one-particle representation. For

\[
M_j=e^{ak}e^{-j\beta p/2},
\tag{12}
\]

the strict inequality $j\beta/2>R\tan(\pi a)$ holds with the choice in (1), including $j=1$. Its squared Hilbert–Schmidt norm is

\[
\|M_j\|_{\mathcal S_2(\mathfrak h)}^2
=\chi_1(2s_j),\qquad
\cosh s_j=\cos(2\pi a)
+\frac{j\beta}{2R}\sin(2\pi a).
\tag{13}
\]

Here $\chi_1$ is the **one-particle** character. For a real conformal scalar on the unit three-sphere, energy $n\geq1$ has degeneracy $n^2$, so

\[
\chi_1(t)=\sum_{n\geq1}n^2e^{-nt}
=\frac{e^{-t}(1+e^{-t})}{(1-e^{-t})^3}.
\tag{14}
\]

This use of the one-particle character is essential: no full Fock partition function appears. The representation-theoretic heat-product singular-value identity used in (13) is given in [Buchholz, D'Antoni and Longo, math-ph/0603083, Propositions 3.1–3.2](https://arxiv.org/html/math-ph/0603083v2#S3.SS2), with the explicit ball factorization and normalization derived in the linked note.

Set $x_j=\cosh s_j$. With $z$ and $a$ as in (1),

\[
x_j=\frac{1+jz^2}{\sqrt{1+z^2}},
\qquad x_1=\sqrt{1+z^2},
\qquad x_{j+1}-x_j=b_z:=\frac{z^2}{\sqrt{1+z^2}}.
\tag{15}
\]

Equation (14) gives the particularly simple expression

\[
\chi_1(2s_j)=\frac{x_j}{4(x_j^2-1)^{3/2}}.
\tag{16}
\]

The function $x/(x^2-1)^{3/2}$ decreases on $x>1$. Comparison of its sum with its integral proves the finite bound

\[
\begin{aligned}
S(z)&:=\sum_{j\geq1}\chi_1(2s_j)\\
&\leq\frac14\left[
\frac{x_1}{(x_1^2-1)^{3/2}}
+\frac1{b_z}\int_{x_1}^{\infty}
\frac{x\,dx}{(x^2-1)^{3/2}}\right]\\
&=\frac{\sqrt{1+z^2}}{2z^3}.
\end{aligned}
\tag{17}
\]

In particular, the thermal occupation-number sum is controlled at its massless infrared end: individual large-$j$ terms decay as $j^{-2}$.

## Weighted covariance estimate

For $t\geq0$ and $0<\gamma\leq1/2$, elementary hyperbolic-function identities give

\[
\frac1{f_\gamma(t)}
=\frac{(1+e^{-t})(1-e^{-\gamma t})}
{2(e^{-\gamma t}-e^{-t})}
\leq2\gamma(1+t)e^{\gamma t}.
\tag{18}
\]

For example, use $1-e^{-\gamma t}\leq\gamma t$ and $1-e^{-u}\geq u/(1+u)$; the limit at $t=0$ is included. Define bounded real-valued spectral functions

\[
D_1=f_\gamma(k)^{-1/2}A(k)e^{-ak},
\qquad
D_2=f_\gamma(k)^{-1/2}B(k)e^{-ak}.
\tag{19}
\]

Since $A^2+B^2=A$,

\[
D_1^2+D_2^2
=f_\gamma(k)^{-1}A(k)e^{-2ak}.
\tag{20}
\]

Assume $0<\gamma\leq a<1/4$. For $k\geq0$, (18) bounds (20) by $2\gamma(1+k)e^{-ak}$. For $k=-t\leq0$, use $A(-t)\leq e^{-t}$ to bound it by

\[
2\gamma(1+t)e^{-(1-2a-\gamma)t}
\leq2\gamma(1+t)e^{-at}.
\]

The last step uses $1-3a\geq a$. Therefore

\[
\boxed{
D_1^2+D_2^2
\leq C_a\gamma\,\mathbf1,
\qquad C_a=2\left(1+\frac1a\right).
}
\tag{21}
\]

On the common spectral core, (8) and (19) give

\[
e^{-j\beta p/2}E_B f_\gamma(k)^{-1/2}
=M_j^*(D_1+D_2J_B).
\tag{22}
\]

The right side extends to a real Hilbert–Schmidt operator, so (22) also supplies a precise closed realization of the left side. Using the real Hilbert–Schmidt triangle inequality, the fact that the real Hilbert–Schmidt norm squared of a complex-linear operator is twice its complex Hilbert–Schmidt norm squared, and (21),

\[
\begin{aligned}
\|M_j^*(D_1+D_2J_B)\|_{\mathrm{HS},\mathbb R}^2
&\leq4\operatorname{Tr}_{\mathfrak h}
\bigl[M_jM_j^*(D_1^2+D_2^2)\bigr]\\
&\leq4C_a\gamma\,\chi_1(2s_j).
\end{aligned}
\tag{23}
\]

Because $E_B f_\gamma^{-1/2}$ vanishes on the real orthogonal complement of $H_B$, its Hilbert–Schmidt norm with domain $\mathfrak h$ viewed as a real Hilbert space equals that with domain $H_B$. Positivity of the thermal expansion (7) and monotone convergence now give

\[
\begin{aligned}
\operatorname{Tr}_{H_B,\mathbb R}T_\gamma
&=2\sum_{j\geq1}
\|e^{-j\beta p/2}E_B f_\gamma^{-1/2}\|_{\mathrm{HS},\mathbb R}^2\\
&\leq8C_a\gamma S(z)\\
&\leq8\left(1+\frac1a\right)
\frac{\sqrt{1+z^2}}{z^3}\,\gamma
=K(z)\gamma.
\end{aligned}
\tag{24}
\]

This proves (11). It establishes a trace-class positive operator $T_\gamma$, not merely a formal covariance inequality. Since $f_\gamma$ is bounded, $\mathcal R=f_\gamma^{1/2}T_\gamma f_\gamma^{1/2}$ is also trace class on the real space. The restricted thermal state can therefore be represented as a normal Gaussian mixture of coherent vacuum restrictions, with a genuine Hilbert-space-valued classical displacement distribution.

## From covariance to divergence

The finite-mode calculation is useful for fixing every normalization. Let $\sigma$ be a Gaussian reference with covariance $V$ in the ordinary convention $V_{ij}=\langle\{x_i,x_j\}\rangle/2$, and let $\sigma_m$ be the same Gaussian covariance displaced by mean $m$. Put $\gamma=(q-1)/q$. The Gaussian formula in [Seshadreesan, Lami and Wilde, arXiv:1706.09885, Theorem 22](https://arxiv.org/html/1706.09885#S6.SS2) reduces to

\[
\left\|\sigma^{-\gamma/2}\sigma_m
\sigma^{-\gamma/2}\right\|_q
=\exp\left[\frac12
m^{\mathsf T}V^{-1/2}f_\gamma^{-1}V^{-1/2}m\right].
\tag{25}
\]

For a single oscillator with $\sigma\propto e^{-tN}$, this follows by completing the displacement in the sandwiched Gaussian operator; its exponent is

\[
\frac{2\sinh(t/2)\sinh(\gamma t/2)}
{\sinh((1-\gamma)t/2)}\,|\alpha|^2,
\]

where $\alpha$ is the usual complex displacement amplitude. This agrees with (9) and (25). The normalization factor of the undisplaced reference has unit $q$-norm.

If $m$ is a centered Gaussian mean with covariance $C$, the Schatten triangle inequality, followed by its ordinary Gaussian exponential integral, gives

\[
\left\|\sigma^{-\gamma/2}
\left(\mathbb E\sigma_m\right)
\sigma^{-\gamma/2}\right\|_q
\leq\det(1-T_\gamma)^{-1/2},
\quad
T_\gamma=f_\gamma^{-1/2}V^{-1/2}CV^{-1/2}f_\gamma^{-1/2},
\tag{26}
\]

provided $\|T_\gamma\|<1$. Consequently

\[
\widetilde D_q
\leq-\frac1{2\gamma}\operatorname{Tr}\log(1-T_\gamma)
\leq\frac{\operatorname{Tr}T_\gamma}
{2\gamma(1-\|T_\gamma\|)}.
\tag{27}
\]

The passage from this finite-mode inequality to the actual local algebra is not inferred from an uncontrolled lattice limit. As proved in [quasifree-renyi-continuum.md](quasifree-renyi-continuum.md), operator concavity of the Gaussian covariance function under symplectic compression bounds the finite-subalgebra weighted noises by contractions of the full $T_\gamma$; the full determinant therefore bounds every finite-subalgebra divergence. Increasing-algebra convergence of sandwiched Rényi divergence then gives the same bound on the continuum algebra. This also explains why the real trace in (24) matches the determinant in (26).

For $0<\gamma\leq\gamma_*$, equation (24) implies $\|T_\gamma\|\leq\operatorname{Tr}T_\gamma\leq1/2$. Substitution into (27) proves (3).

For $m$ independent species, the real one-particle space, thermal noise and $T_\gamma$ are direct sums of $m$ identical copies. The operator norm is unchanged and the trace/determinant logarithm multiplies by $m$. Thus the same $\gamma_*$ works for all $m$, and (4) follows either directly from (27) or from tensor-product additivity of the divergence. There is no shrinking of the allowed interval merely from adding species.

## Relevance and limit

For this exact local four-dimensional CFT family, $c=m/120$, so (4) gives a uniform $O(c)$ near-one Rényi budget at fixed $R/\beta$. In particular, it applies to $q_c=1+c^{-1}$ for all sufficiently large $c$. This verifies the entropy side of the sufficient criterion in [entropy-to-moment.md](entropy-to-moment.md) for a genuine continuum thermal-versus-vacuum comparison, rather than only for a finite Gaussian regulator.

The mechanism is specific: the thermal covariance is positive Gaussian displacement noise; its occupation number is a positive sum of Euclidean heat kernels; the ball modular projector converts these into trace-class conformal semigroup products; and their cost is a one-particle character. Interacting SYM has neither the same displacement-mixture representation nor a one-particle reduction. The local partition in [conformal-moment-localization.md](conformal-moment-localization.md) permits use of this fixed-ball estimate for the exact noncompact midpoint filter when the corresponding all-state energy bound holds; that bound is available for the free cubic. No interacting SYM Rényi estimate or continued-endpoint bound follows from the present result.

The upper-bound derivation and its companion continuum argument are new work in this research unit and remain subject to independent mathematical review.
