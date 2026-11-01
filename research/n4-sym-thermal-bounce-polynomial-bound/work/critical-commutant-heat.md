# The critical complementary-region heat estimate

The polar factorization of Minkowski heat into a ball modular power and compact conformal heat suggests using a weighted norm on the complementary region. For the free four-dimensional conformal scalar, that route hits an exact boundary: the complementary Gaussian noise at the Hölder-required order is bounded but noncompact, with essential norm at least one. No positive extra imaginary modular margin remains at the actual polar heat time.

This is a failure of the proposed compact-Gibbs domination estimate. It is not a counterexample to a direct Minkowski heat-map bound on the ball, because the Hölder step discards a positive vacuum-weight factor on the ball side.

## The proposed transfer and its required order

Let $k_B=-\log\Delta_B=\pi(RP-C/R)$ for a ball of radius $R$. Fix

\[
0<a<\frac14,\qquad b>R\tan(\pi a).
\tag{1}
\]

Put $M=e^{ak_B}e^{-bP}$. Its positive polar factor is compact conformal heat,

\[
MM^*=e^{-2sL_\ell},\qquad
L_\ell=\frac12(\ell P+C/\ell),\qquad s>0,
\tag{2}
\]

where, writing $\theta=\pi a$ and $B=b/R$,

\[
\cosh s=\cos(2\theta)+B\sin(2\theta),
\qquad
\frac{\ell^2}{R^2}
=\frac{B\cos^2\theta-\sin\theta\cos\theta}
{\sin\theta\cos\theta+B\sin^2\theta}.
\tag{3}
\]

These are the positive-energy $SL(2,\mathbb R)$ semigroup identities underlying [local-modular-renyi.md](local-modular-renyi.md). The strict inequality in (1) ensures positive numerator and $s>0$. In particular, $\ell/R<\cot\theta$.

The polar factorization writes

\[
e^{-bP}=\Delta_B^a e^{-sL_\ell}V
\tag{4}
\]

with a unitary polar factor $V$. In a finite standard representation, a vector $\psi$ has coefficient matrix $C_\psi$, and $\Delta_B^a\psi$ has coefficient matrix $\sigma^aC_\psi\sigma^{-a}$. For a target ball order $q>1$, put $\gamma=(q-1)/q$. If $\gamma\leq2a$, Schatten Hölder gives

\[
\|\sigma^{a-\gamma/2}C_\psi\sigma^{-a}\|_{2q}
\leq\|C_\psi\sigma^{-a}\|_{2q'},
\qquad q'=\frac1{1-2a}.
\tag{5}
\]

The left multiplication factor has the required Schatten norm one. Thus the proposed transfer requires complementary-region order

\[
\boxed{\gamma'=\frac{q'-1}{q'}=2a,}
\tag{6}
\]

not an independently smaller order. The issue below occurs precisely at (6).

## An exact boundary identity

Let

\[
A=e^{-ak_B}e^{-sL_\ell}.
\]

From (2),

\[
\boxed{AA^*=e^{-2bP}.}
\tag{7}
\]

The closed product $A$ is therefore bounded. Equation (7) retains the entire translation-invariant heat operator, which is not compact in infinite volume.

At first sight $\ell/R<\cot\theta$ leaves room for a larger complementary modular exponent $a_0>a$. That inequality describes a limiting geometric window; it does not account for the finite heat time $s$ tied to the same $a,b$ in (2). At that actual heat time, every additional exponent is obstructed. The next two sections make this precise using free-field vectors localized far outside the ball.

## Far translated one-particle packets

Work on the one-particle Hilbert space $\mathfrak h$ of the free conformal scalar. Let $H_{B'}$ be the real standard subspace of the ball commutant. Its modular operator is $e^{k_B}$ and its modular conjugation is $J_B$. Hence every $h\in H_{B'}$ satisfies

\[
h=J_Be^{k_B/2}h.
\]

From this point, $A$, $P$, and the other conformal generators denote their one-particle restrictions. Identity (7) holds on this representation as well.

Since $J_Bk_BJ_B=-k_B$, the positive and negative modular spectral measures obey

\[
\boxed{d\mu_h(t)=e^{-t}d\mu_h(-t),\qquad t>0.}
\tag{8}
\]

This follows directly by applying spectral projections to the standard-subspace relation; the modular framework and its real-subspace construction are reviewed in [Longo, *Modular Structure of the Weyl Algebra*](https://pmc.ncbi.nlm.nih.gov/articles/PMC9018671/).

Choose a nonzero normalized real one-particle wave packet $h_0$ obtained from smooth compact Cauchy data. Translate it by spatial vectors $x_n$ tending to infinity. For sufficiently large $n$,

\[
h_n=U(x_n)h_0\in H_{B'}.
\tag{9}
\]

Locality gives (9), because the translated data are spacelike separated from the ball. In momentum space, the translations multiply by $e^{i\mathbf p\cdot\mathbf x_n}$; the Riemann–Lebesgue lemma therefore gives $h_n\rightharpoonup0$.

Their modular spectrum escapes to negative infinity. To prove this, take $x_n=L_ne_1$. The conformal translation law has the form

\[
U(x_n)^*CU(x_n)=C+2L_nB_1+L_n^2P,
\]

where $B_1$ is the self-adjoint boost generator with the sign fixed by this identity. Consequently

\[
L_n^{-2}U(x_n)^*k_BU(x_n)
=-\frac\pi R P-\frac{2\pi}{RL_n}B_1+L_n^{-2}k_B.
\tag{10}
\]

On the common smooth core of the conformal representation, the right side converges to $-\pi P/R$. These self-adjoint operators therefore converge in strong resolvent sense: apply the resolvent identity first to $(P+i)$ of a core vector and then use the uniform resolvent bound to extend by density. The one-particle massless translation generator has no zero-energy eigenvector. It follows, by first comparing to a fixed negative threshold and then letting that threshold approach zero, that for every finite $K$,

\[
\boxed{\mu_{h_n}([-K,\infty))\longrightarrow0.}
\tag{11}
\]

In contrast, spatial translation commutes with $P$, so

\[
\langle h_n,e^{-2bP}h_n\rangle
=\langle h_0,e^{-2bP}h_0\rangle>0.
\tag{12}
\]

This uses actual localized wave packets and the four-dimensional positive-energy conformal representation, not an unrelated matrix counterexample.

## No additional complementary modular margin

For $0<\delta<1/2$, equation (8) gives

\[
\|e^{\delta k_B}h_n\|^2
=\int_0^\infty
\left[e^{-2\delta t}+e^{-(1-2\delta)t}\right]d\mu_{h_n}(-t)
\longrightarrow0,
\tag{13}
\]

with a possible zero-spectral atom handled by (11). The integrand is bounded and vanishes at infinity, so the limit follows from (11).

If $e^{-\delta k_B}e^{-bP}$ had a bounded extension, its adjoint would imply

\[
\|e^{-bP}h\|\leq C\|e^{\delta k_B}h\|
\]

for $h$ in the indicated domain. Equations (12)–(13) contradict this. Thus

\[
\boxed{e^{-\delta k_B}e^{-bP}\ \text{is unbounded for }0<\delta<1/2.}
\tag{14}
\]

If $e^{-(a+\delta)k_B}e^{-sL_\ell}$ were bounded, its product with its adjoint, using (7), would be the bounded positive form

\[
e^{-\delta k_B}e^{-2bP}e^{-\delta k_B}.
\]

That would make the operator in (14) bounded as well. Equivalently, (7) gives a polar factorization $A=e^{-bP}V$ with a coisometry $VV^*=I$, since $e^{-2bP}$ has full support. Right multiplication of the proposed bounded operator by $V^*$ would then give the operator in (14). Therefore

\[
\boxed{e^{-a_0k_B}e^{-sL_\ell}\ \text{is unbounded whenever }a_0>a}
\tag{15}
\]

within the relevant range $a_0-a<1/2$. In particular there is no $a_0>a$ available to supply the positive margin needed by a trace-class complementary covariance estimate at $\gamma'=2a$.

## The weighted Gaussian noise is exactly noncompact

Consider the compact Gibbs state with density proportional to $e^{-2sL_\ell}$. Its one-particle added covariance on $H_{B'}$ is

\[
\mathcal R=2E_{B'}n_{2s}(l_\ell)E_{B'},
\qquad n_{2s}(l_\ell)=\sum_{j\geq1}e^{-2jsl_\ell}.
\]

The Gaussian margin at the required order is

\[
f_{2a}(k)=\tanh(k/2)\coth(ak)-1,
\qquad F=f_{2a}(k_B)^{-1/2}.
\]

Define

\[
d_a(k)=e^{ak}f_{2a}(k)^{-1/2}.
\tag{16}
\]

Its asymptotics are

\[
d_a(-t)\longrightarrow\frac1{\sqrt2},
\qquad
d_a(t)\sim\frac1{\sqrt2}e^{2at}
\quad(t\to\infty).
\tag{17}
\]

Because $a<1/4$, the real-standard balance (8) makes $d_a(k_B)$ bounded as a real-linear map from $H_{B'}$ into $\mathfrak h$. Moreover,

\[
\left\|\left(d_a(k_B)-\frac1{\sqrt2}\right)h_n\right\|^2
=\int_0^\infty w_a(t)\,d\mu_{h_n}(-t)\longrightarrow0,
\tag{18}
\]

where

\[
w_a(t)=\left|d_a(-t)-\frac1{\sqrt2}\right|^2
+e^{-t}\left|d_a(t)-\frac1{\sqrt2}\right|^2.
\]

This function is bounded and tends to zero: the second term decays as $e^{-(1-4a)t}$. Equation (18) follows from (11).

On even modular spectral cutoffs, which preserve $H_{B'}$,

\[
e^{-s l_\ell}F=A^*d_a(k_B).
\tag{19}
\]

The right side extends boundedly to all of $H_{B'}$. Thus (19) defines the closure of the first weighted occupation term even when $Fh$ alone is not a Hilbert-space vector.

The weighted extra covariance has the closed positive form

\[
T_{2a}=2\sum_{j\geq1}
\left(e^{-jsl_\ell}F|_{H_{B'}}\right)^*
\left(e^{-jsl_\ell}F|_{H_{B'}}\right).
\tag{20}
\]

Its $j=1$ term is bounded by (19). For $j\geq2$,

\[
e^{-jsl_\ell}F
=e^{-(j-1)sl_\ell}A^*d_a(k_B).
\]

The compact one-particle spectrum has a gap and finite heat traces, so the sum of these higher terms is trace class. Therefore (20) defines a bounded positive operator, with its possible noncompactness entirely in the first term.

Equations (7), (18), and (19) now give

\[
\begin{aligned}
\liminf_{n\to\infty}\langle h_n,T_{2a}h_n\rangle
&\geq\lim_{n\to\infty}2\|A^*d_a(k_B)h_n\|^2\\
&=\langle h_0,e^{-2bP}h_0\rangle>0.
\end{aligned}
\tag{21}
\]

Since $h_n\rightharpoonup0$, $T_{2a}$ is not compact and hence not trace class. By first dilating $h_0$ to an arbitrarily soft normalized compact-data packet, the right side of (21) can be made arbitrarily close to one. Translation far enough then again places it in $H_{B'}$. Consequently

\[
\boxed{
\|T_{2a}\|_{\rm ess}\geq1,
\qquad T_{2a}\notin\mathcal S_1.
}
\tag{22}
\]

Thus the sufficient Gaussian determinant estimate of [quasifree-renyi-continuum.md](quasifree-renyi-continuum.md) cannot be applied at the order forced by (5). Both of its decisive conditions fail: trace class is absent and the operator norm cannot be strictly below one.

## What this rules out

The compact conformal heat theorem already established on a ball remains unchanged. The new point is that the complementary-region order required to undo the modular power in (4) lands exactly on a noncompact boundary at the actual polar heat time. The apparent window inferred only from $\ell/R$ does not leave any usable extra heat margin.

Equation (22) establishes failure of this Gaussian displacement upper bound. No necessity theorem is invoked to conclude that the complementary compact-Gibbs Rényi divergence itself is infinite. Still less does it show that the desired ball Minkowski heat map is unbounded. In (5), the positive left factor $\sigma^{a-\gamma/2}$ was discarded through Hölder. That factor may retain correlations suppressing far-away excitations which the complementary-region norm detects. A successful direct proof would have to keep such two-sided information rather than bound the commutant factor alone.

The derivation is new work in this research unit and remains subject to independent mathematical review.
