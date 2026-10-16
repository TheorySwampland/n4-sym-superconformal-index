# Fifth-root fermion determinant

This note derives an exact relative Fredholm determinant at the scalar fifth root selected by the dressed benchmark. The operator retains every nonnegative Fourier level, including the levels that can support a macroscopic residual core. At the benchmark its Gaussian expectation exists separately at every rank, even though an expectation of the entire grand-rank determinant need not exist. A deterministic estimate isolates Gaussian fields of amplitude proportional to rank as the only possible source of positive $N^2$ growth in this representation. None of these statements controls their complex phase or gives a microcanonical lower bound.

The later [phase-sensitive root bound](root-gaussian-entropy.md) improves this note's benchmark upper estimate from $4.388662009$ to $3.531896315$ and supplies a uniform additive mode-truncation estimate. The explicit comparison model in [root-entropy.md](root-entropy.md) quantifies why a matching bound cannot follow by discarding all gauge-integrand phases at these fugacities.

The starting representation is [gaussian-fredholm.md](gaussian-fredholm.md). The use of a product of Hankel operators as the trace-class remainder is related to the operator method of [Basor and Widom, arXiv:math/9909010](https://arxiv.org/abs/math/9909010); the particular weighted-rotation similarity below is derived directly.

## Setup

Let $H^2=\ell^2(\mathbb Z_{\ge0})$, let $S e_n=e_{n+1}$, and let $D_t e_n=t^n e_n$. On this space the scalar kernel followed by multiplication by $e^V$ is

$$
D_tT(e^V),\qquad
V(u)=V_+(u)+V_-(u)=\sum_{m\ge1}(a_m u^m+b_m u^{-m}).
$$

Assume initially that only finitely many modes occur. The argument also works when, for some $R>1$, $\sum_m R^m(|a_m|+|b_m|)<\infty$, with the denominators in the transformations below bounded away from zero on the nonresonant modes.

Use the same rank normalization as in scalar-cycle.md:

$$
J_N(t)=t^{N(N-1)/2}I_{U(N)}(t),\qquad
\Xi_0(s,t)=\prod_{n\ge0}(1+st^n),\qquad
Q_N(t)=[s^N]\frac{\sum_{j\ge0}s^jJ_j(t)}{\Xi_0(s,t)}.
$$

For $|t|<1$, the sample determinant ratio is

$$
F_t(s;V)=\frac{\det(1+sD_tT(e^V))}{\det(1+sD_t)}.
\tag{1}
$$

With independent standard complex Gaussians $\xi_m$, take

$$
a_m=\sqrt{\frac{(1-t^m)h_m(t)}m}\,\xi_m,
\qquad
b_m=\sqrt{\frac{(1-t^m)h_m(t)}m}\,\overline\xi_m.
\tag{2}
$$

The same complex square root multiplies $\xi_m$ and $\overline\xi_m$; the two coefficients need not be complex conjugates. At each fixed rank, Gaussian decoupling gives $Q_N(t)=\mathbb E[s^N]F_t(s;V)$. No interchange with the full infinite rank sum is assumed.

## Exact similarity

Write

$$
A=e^{V_+(S)},\qquad B=e^{V_-(S^*)}.
$$

The triangular Toeplitz factorization is $T(e^V)=BA$. Whenever the following coefficients are defined, set

$$
W_+(u)=\sum_{m\ge1}\frac{a_m}{t^{-m}-1}u^m,\qquad
W_-(u)=\sum_{m\ge1}\frac{b_m}{t^m-1}u^{-m},
$$

$$
X_+=e^{W_+(S)},\qquad X_-=e^{W_-(S^*)},\qquad C=X_-X_+.
$$

All four triangular exponentials and their inverses are bounded. The shift relations give bounded-operator identities

$$
D_tB=X_-D_tX_-^{-1},\qquad D_tA=X_+D_tX_+^{-1}.
$$

They do not require a bounded inverse for $D_t$. Consequently

$$
\boxed{
C^{-1}D_tBA C=D_t+E_t,\qquad
E_t=X_+^{-1}D_tX_-^{-1}[A,X_-]X_+.
}
\tag{3}
$$

For an analytic symbol $a(u)=\sum_{j\ge0}a_ju^j$ and a coanalytic symbol $x(u)=\sum_{j\ge0}x_{-j}u^{-j}$, define the Hankel matrices

$$
H(a)_{ij}=a_{i+j+1},\qquad
H(\widetilde x)_{ij}=x_{-i-j-1}\qquad(i,j\ge0).
$$

An entrywise multiplication gives

$$
[T(a),T(x)]=-H(a)H(\widetilde x).
\tag{4}
$$

Apply this with $a=e^{V_+}$ and $x=e^{W_-}$. Their Hankel matrices are Hilbert–Schmidt under the analytic-annulus assumption, so $E_t$ is trace class. Therefore (1) becomes the exact relative determinant

$$
\boxed{
F_t(s;V)=\det\left(1+s(1+sD_t)^{-1}E_t\right).
}
\tag{5}
$$

This identity holds for $|t|<1$ away from the vacuum zeros. It also supplies a trace-class continuation to a root when the transformation coefficients have a limit. It is not a determinant of the non-trace-class operator $D_\zeta$ itself.

## Nonresonant root and five-channel form

Let $\zeta=e^{-2\pi i/5}$ and first impose $a_m=b_m=0$ for $5\mid m$. Then every denominator in $W_\pm$ is uniformly separated from zero along $t=\zeta e^{-\epsilon}$, $\epsilon\downarrow0$. Under a common analytic-annulus bound, $X_\pm$ converge in operator norm, their commutator converges in trace norm, and $D_t$ converges strongly to $D_\zeta$. Hence $E_t\to E_\zeta$ in trace norm. Equation (5) yields, locally uniformly for $|s|<1$,

$$
F_t(s;V_t)\longrightarrow
\mathcal D_\zeta(s;V)
:=\det\left(1+s(1+sD_\zeta)^{-1}E_\zeta\right).
\tag{6}
$$

Decompose the Hardy space as

$$
H^2=\bigoplus_{a=0}^4 H_a,\qquad
H_a=\overline{\operatorname{span}}\{e_{5j+a}:j\ge0\},
$$

and let $P_a$ project onto $H_a$. Then

$$
(1+sD_\zeta)^{-1}
=\sum_{a=0}^4\frac{P_a}{1+s\zeta^a}
=\frac{1-sD_\zeta+s^2D_\zeta^2-s^3D_\zeta^3+s^4D_\zeta^4}{1+s^5}.
\tag{7}
$$

Thus (6) is a five-by-five matrix of trace-class operator blocks, with block $(a,b)$ equal to $sP_aE_\zeta P_b/(1+s\zeta^a)$ inside the Fredholm determinant. Every channel remains infinite-dimensional. The only possible finite singularities in the continued sample determinant occur at $s^5=-1$; they need not be poles of bounded order.

The determinant can be defined without an infinite-dimensional ambiguity by first taking $P_{<L}=\sum_{n=0}^{L-1}|e_n\rangle\langle e_n|$ and then

$$
\mathcal D_\zeta(s;V)
=\lim_{L\to\infty}
\det_{P_{<L}H^2}\left[1+s(1+sD_\zeta)^{-1}P_{<L}E_\zeta P_{<L}\right].
\tag{8}
$$

The limit is locally uniform away from $s^5=-1$. One must compress the derived defect $E_\zeta$, rather than replace $S$ by a finite shift in (3) without accounting for the artificial upper boundary.

As a normalization check, the coefficient of $a_mb_m$ in (6) is

$$
\frac1{1-\zeta^m}\sum_{n=0}^{m-1}\frac{s\zeta^n}{1+s\zeta^n}\qquad(5\nmid m).
$$

Indeed $[S^m,(S^*)^m]=-P_{<m}$, so this follows from the first trace of the defect. Gaussian contraction turns it into $(h_m/m)\sum_{n=0}^{m-1}s\zeta^n/(1+s\zeta^n)$, agreeing with the exact first interaction cumulant in gaussian-fredholm.md. For $m=1$ it is $h_1s/(1+s)$.

## Resonant contribution

There is a separate finite limit from the modes divisible by five. It is useful to state it even though it disappears at the benchmark. For finitely many independent deterministic parameters $\alpha_m,\beta_m$, put

$$
a_m(t)=\sqrt{1-t^m}\,\alpha_m,\qquad
b_m(t)=\sqrt{1-t^m}\,\beta_m.
$$

Split $V_t=V_t^{\rm nr}+V_t^{\rm r}$ according to $5\nmid m$ and $5\mid m$. Along the radial approach, $V_t^{\rm r}=O(\sqrt\epsilon)$ in every fixed analytic norm. Let $\mathcal D_\zeta$ be formed from the nonresonant limiting field. Then

$$
\boxed{
F_t(s;V_t)\longrightarrow
\exp\left[\frac{s^5}{1+s^5}\sum_{5\mid m}m\alpha_m\beta_m\right]
\mathcal D_\zeta(s;V^{\rm nr}),\qquad |s|<1.
}
\tag{9}
$$

The convergence is locally uniform in $s$ and the finitely many field parameters. Here is a proof retaining the mixed interactions.

First conjugate only the nonresonant field by (3), and put $G_t=B_t^{\rm r}A_t^{\rm r}$. Analytic and coanalytic functions of the shift commute modulo a trace-class Hankel product. Every such commutator involving $G_t-1$ has trace norm $O(\sqrt\epsilon)$. Directly moving the resonant factors through the bounded conjugation therefore gives

$$
C_{\rm nr}^{-1}D_tT(e^{V_t})C_{\rm nr}
=D_tG_t+E_t^{\rm nr}+o_1(1),
$$

where $o_1(1)$ denotes trace-norm convergence to zero. The relative determinant factors into the resonant ratio and a determinant tending to $\mathcal D_\zeta$. This proves that the remaining mixed contribution vanishes; it is not discarded by an independence assumption.

For the resonant ratio, let $R_{s,t}=sD_t(1+sD_t)^{-1}$ and $\rho_n=st^n/(1+st^n)$. On a compact subdisk of $|s|<1$, $\|R_{s,t}\|$ is bounded and $\|R_{s,t}\|_1=O(\epsilon^{-1})$. Expanding the log determinant through second order in $V^{\rm r}=O(\sqrt\epsilon)$ leaves an error $O(\sqrt\epsilon)$. The linear trace vanishes, and the quadratic term is

$$
\sum_{5\mid m}a_m b_m\sum_{n\ge0}\rho_n(1-\rho_{n+m})
=\sum_{5\mid m}\alpha_m\beta_m\sum_{n=0}^{m-1}\rho_n.
$$

The equality follows from $(1-t^m)\rho_n(1-\rho_{n+m})=\rho_n-\rho_{n+m}$. At the root,

$$
\sum_{n=0}^{m-1}\frac{s\zeta^n}{1+s\zeta^n}
=m\frac{s^5}{1+s^5}\qquad(5\mid m),
$$

which proves (9).

After formal Gaussian contraction, (9) gives the root identity

$$
\boxed{
Q(s,\zeta)=
\prod_{k\ge1}\left(1-\frac{s^5}{1+s^5}h_{5k}(\zeta)\right)^{-1}
\mathbb E_{\rm nr}^{\rm formal}\mathcal D_\zeta(s;V^{\rm nr}).
}
\tag{10}
$$

This equality is always coefficientwise in rank and transverse fugacity. At each such coefficient only finitely many contractions occur, so no convergence of the full Gaussian expectation is required. An ordinary expectation of the resonant exponential additionally requires the relevant Gaussian integrability condition; an ordinary expectation of the nonresonant *entire rank series* needs its own control. Equation (10) does not assert either at the benchmark.

## Benchmark simplification and ordinary fixed-rank expectation

At the potentials in plateau-potential.md,

$$
t=\zeta,\quad z=w=r e^{-3\pi i/5},\quad p=q=r e^{\pi i/5},
\qquad r=e^{-\pi/\sqrt{15}},
$$

one has $z^{5k}=w^{5k}=p^{5k}=q^{5k}=(-1)^kr^{5k}$. Hence

$$
\boxed{h_{5k}(\zeta)=0\quad(k\ge1).}
\tag{11}
$$

This removes the entire resonant product in (10), not just its first term. On the physical radial path, keep $z,w,p$ fixed and set $q=tzw/p$. For $5\mid m$ and $Y_m=p^m$, the exact formulas are

$$
h_m(t)=\frac{Y_m(1-t^m)}{1-Y_mt^m},\qquad
\gamma_m(t)=(1-t^m)h_m(t)
=\frac{Y_m(1-t^m)^2}{1-Y_mt^m}.
\tag{12}
$$

Thus the resonant Gaussian amplitudes are $O(\epsilon)$, and the apparent denominators in $W_\pm$ are removable even on these modes. All the triangular transformations have bounds uniform near the root under a common geometrically decaying Gaussian majorant. The limiting sample determinant equals the nonresonant determinant (6); the vanishing resonant field contributes the factor one in (9).

Here is a bound that justifies taking the Gaussian expectation of each rank coefficient at arbitrary fixed benchmark couplings. For any trace-class $E$ and diagonal $D$ with $\|D\|\le1$, expansion in principal minors gives, for $N\ge1$,

$$
\left|[s^N]\det(1+s(1+sD)^{-1}E)\right|
\le\sum_{k=1}^N\binom{N-1}{k-1}\frac{\|E\|_1^k}{k!}
\le(1+\|E\|_1)^N.
\tag{13}
$$

Indeed, each size-$k$ minor is multiplied by a product of $k$ factors $s/(1+sd_n)$, whose coefficient is bounded by that of $(s/(1-s))^k$, and the sum of absolute principal minors is at most $\|\wedge^kE\|_1\le\|E\|_1^k/k!$.

For the transformed analytic field, choose an annulus strictly inside its common annulus of analyticity. There are constants independent of $N$ and of the Gaussian sample such that

$$
\|E_t\|_1\le C e^{C\mathcal A},\qquad
\mathcal A=\sum_{m\ge1}c_m|\xi_m|,\qquad
c_m\ge0,\quad \sum_mc_m<\infty.
\tag{14}
$$

For example the $c_m$ can be chosen as a fixed exponential weight times the absolute coefficients of $V_\pm$ and $W_\pm$ per unit $|\xi_m|$; they decay geometrically at the benchmark. Bounds (4) and the exponential series prove (14). The scalar random variable $\mathcal A$ has finite exponential moments of every linear order: for finite sums this is elementary Gaussian integration, and the infinite sum follows from $\sum c_m<\infty$ and $\sum c_m^2<\infty$.

Equations (13)–(14) bound each rank coefficient by $\exp[CN(1+\mathcal A)]$. They therefore give an integrable majorant at every fixed $N$, uniform along the physical radial path. Trace-norm convergence and dominated convergence yield the ordinary expectation identity

$$
\boxed{
Q_N(\zeta;z,w,p)
=\mathbb E_{5\nmid m}\,[s^N]\mathcal D_\zeta(s;V),
\qquad N\ge0,
}
\tag{15}
$$

at the full analytic benchmark data. The left side is the analytic scalar-root continuation of the normalized coefficient $Q_N$, not the divergent unnormalized index $I_{U(N)}$. Finite-mode truncation gives (15) first for finitely many Gaussians; the common geometric bound gives the same identity after taking the mode cutoff to infinity. Neither $|h_1|<1$ nor positivity is required for this rank-by-rank identity. The integrand is complex and $|h_1|\simeq3.153310$ at the benchmark.

## Deterministic rank growth

The analytic annulus gives more than trace class. After shrinking that annulus once, the Hankel coefficient bounds and the triangular multipliers in (3) imply

$$
|(E_\zeta)_{ij}|\le C e^{C\mathcal A}e^{-c(i+j)},\qquad
\sigma_j(E_\zeta)\le C e^{C\mathcal A}e^{-cj},
\tag{16}
$$

with fixed positive constants $C,c$. For the second inequality, approximate $E_\zeta$ by $P_{<j}E_\zeta P_{<j}$ and use the entrywise geometric tail. The first inequality follows directly from (4): both Hankel symbols have exponentially decaying coefficients, and multiplication by the analytic or coanalytic triangular factors preserves exponential decay on a smaller annulus. Thus the constants depend on the annulus and root, while the field dependence is confined to $e^{C\mathcal A}$.

For $|s|=1-\delta$, the resolvent norm in (6) is at most $\delta^{-1}$. The singular-value determinant inequality and (16) give

$$
\log|\mathcal D_\zeta(s;V)|
\le\sum_{j\ge0}\log\left(1+Ce^{C\mathcal A}\delta^{-1}e^{-cj}\right)
\le C\left(1+\mathcal A+\log\delta^{-1}\right)^2.
$$

The last estimate follows by splitting the sum where $cj$ crosses $\log C+C\mathcal A+\log\delta^{-1}$. Cauchy's inequality with $|s|=N/(N+1)$ now proves

$$
\boxed{
\log\left(1+\left|[s^N]\mathcal D_\zeta(s;V)\right|\right)
\le C\left(1+\mathcal A+\log(N+1)\right)^2.
}
\tag{17}
$$

In particular, every fixed field gives at most $\exp[O((\log N)^2)]$ rank growth. More uniformly, fields with $\mathcal A=o(N)$ have zero $N^2$ rate. If $a_N=o(N)$, the absolute Gaussian integral restricted to $\{\mathcal A\le a_N\}$ is bounded by the same subexponential quantity, because the Gaussian probability is at most one.

This identifies where a positive $N^2$ contribution to (15), if present, must occur: Gaussian amplitudes on the scale of $N$ or larger. The Gaussian cost and the determinant action then compete on the same $N^2$ scale. Equation (13) still controls the expectation, giving a coarse upper bound $\mathbb E|[s^N]\mathcal D_\zeta|\le e^{C N^2}$ after Gaussian integration. Neither estimate supplies the phase of a putative large-field saddle or a lower bound after averaging.

## Gaussian action and a fermion upper functional

The preceding scale statement has an exact finite-mode Laplace formulation. Retain a finite set $\mathcal M$ of nonresonant modes, let $M=|\mathcal M|$, and write

$$
c_m=\sqrt{\frac{(1-\zeta^m)h_m(\zeta)}m},\qquad
d_m=|1-\zeta^m|,\qquad
d_N(\xi)=[s^N]\mathcal D_\zeta(s;V_\xi).
$$

The change of variables $\xi=N\eta$ in (15) gives the exact identity

$$
Q_N^{(\mathcal M)}
=\frac{N^{2M}}{\pi^M}\int_{\mathbb C^M}
e^{-N^2\|\eta\|_2^2}d_N(N\eta)\,d^{2M}\eta.
\tag{18}
$$

Equivalently its integrand is $\exp\{N^2[\Phi_N(\eta)-\|\eta\|_2^2]\}\chi_N(\eta)$, where $\Phi_N=N^{-2}\log|d_N(N\eta)|$ and $\chi_N=d_N/|d_N|$ when the coefficient is nonzero. At a zero the integrand is zero. The phase $\chi_N$ is part of the exact formula; dropping it gives only an upper bound.

For $R>1$, define the explicit homogeneous function

$$
L_R(\eta)=\sum_{m\in\mathcal M}|c_m||\eta_m|
\left[R^m\left(1+\frac1{d_m}\right)+\frac3{d_m}\right],
\qquad \kappa_R=\log R.
\tag{19}
$$

Then the singular values of the defect at field $N\eta$ satisfy

$$
\sigma_j(E_\zeta[N\eta])
\le C_R e^{N L_R(\eta)}R^{-(j-1)}\qquad(j\ge1).
\tag{20}
$$

For completeness, a Hankel matrix with coefficients bounded by $e^{NP_R}R^{-n}$ has singular values bounded by $C_R e^{NP_R}R^{-(j-1)}$, by discarding its first $j-1$ rows. Here $P_R=\sum R^m|c_m||\eta_m|$ for $H(e^{V_+})$ and $W_R=\sum R^m|c_m||\eta_m|/d_m$ for $H(\widetilde e^{W_-})$. The product inequality $\sigma_{j+k-1}(AB)\le\sigma_j(A)\sigma_k(B)$ gives a decay factor $R^{-(n-1)}$ at index $n$. The outer multipliers in (3) contribute at most $\exp[N(2U_1+W_1)]$, with $U_1=W_1=\sum |c_m||\eta_m|/d_m$. Thus the exponent is $P_R+W_R+3W_1=L_R$.

Let $q=R^{-1}$. The elementary symmetric sum of the singular values in (20) is bounded by

$$
e_k(\sigma(E))
\le(C_Re^{NL_R})^k
\frac{q^{k(k-1)/2}}{\prod_{j=1}^k(1-q^j)}.
$$

Using this sharper exterior-power bound in the principal-minor argument (13), rather than $\|E\|_1^k/k!$, proves uniformly in $\eta$

$$
\limsup_{N\to\infty}\Phi_N(\eta)
\le\Phi_R(\eta)
:=\max_{0\le u\le1}
\left[uL_R(\eta)-\frac{\log R}{2}u^2\right].
\tag{21}
$$

More precisely, the finite-$N$ upper bound is the maximum over $u=k/N$, $1\le k\le N$, plus $O_R(N^{-1})$; adjoining $u=0$ only enlarges it. The binomial composition counts and $C_R^k$ contribute $O_R(N)$ before division by $N^2$, and $\prod_{j\ge1}(1-q^j)>0$. The cap $u\le1$ comes from the rank coefficient: at most $N$ Fredholm factors can contribute. The negative quadratic term records fermion exclusion through the singular-value tail.

Since $\Phi_R\le L_R$, the Gaussian integral is coercive and (18) yields

$$
\limsup_{N\to\infty}\frac1{N^2}
\log\bigl(1+|Q_N^{(\mathcal M)}|\bigr)
\le\sup_\eta[\Phi_R(\eta)-\|\eta\|_2^2]
=\left[\frac{B_R^2}{4}-\frac{\log R}{2}\right]_+,
\tag{22}
$$

where

$$
B_R^2=\sum_{m\in\mathcal M}|c_m|^2
\left[R^m\left(1+\frac1{d_m}\right)+\frac3{d_m}\right]^2.
\tag{23}
$$

To evaluate the supremum, first fix $u$. The supremum of $uL_R-\|\eta\|_2^2$ is $u^2B_R^2/4$, attained at $|\eta_m|=u w_m/2$, where $w_m$ is the coefficient of $|\eta_m|$ in (19). Maximizing the remaining $u^2(B_R^2/4-(\log R)/2)$ over $[0,1]$ proves (22). This is an explicit upper variational functional, rather than an assertion that a determinant saddle or its phase has been identified.

The full geometric mode sequence is also covered. Choose $R>1$ so that the weights $w_m$ decay geometrically, and take the sum in (23) over all $5\nmid m$. No infinite-dimensional Lebesgue integral is needed. For a standard complex Gaussian and $a\ge0$,

$$
\mathbb E e^{a|\xi|}\le(1+\sqrt\pi a)e^{a^2/4}.
$$

Independence and geometric decay imply

$$
\log\mathbb E e^{k\sum_mw_m|\xi_m|}
\le\frac{k^2B_R^2}{4}
+\sum_m\log(1+\sqrt\pi k w_m)
=\frac{k^2B_R^2}{4}+O_R((\log(k+2))^2).
$$

Inserting this in the finite-$N$ exterior-power bound proves (22) for the ordinary full-mode expectation (15) as well. This avoids an unproved interchange between a mode cutoff and a large-rank Laplace limit. The estimate also bounds the absolute expectation of the rank coefficient.

At the benchmark, $|c_m|^2=|(1-\zeta^m)h_m|/m$ decays geometrically; one may take $1<R<r^{-1/2}$. The limit $R\downarrow1$ of the right side of (22) is approximately $19.71937120$, and, for example, $R=1.1$ gives approximately $21.70159101$. These values are very loose. They are upper bounds for the normalized rank coefficients $Q_N$, not evaluations of the original index or its microcanonical entropy. In particular they do not approach the formal black-hole canonical action $3\pi/(2\sqrt{15})\simeq1.21673360$ quoted in plateau-potential.md.

## Sharper elementary upper at the root

A direct cycle bound gives a smaller explicit upper, while losing the fermion tail term in (21). Freeze a nonresonant field $V$ at the root and use it in the sample ratio $F_t(s;V)$ for nearby $t$. The logarithm of that ratio is the cycle series with its vacuum cycle subtracted. For every resonant cycle length $\ell$, the orbit sum $\sum_{j=0}^{\ell-1}V(\zeta^ju)$ vanishes. Its cycle numerator therefore equals one at the root, and its vacuum-subtracted cycle is holomorphic there. Thus each sample coefficient $[s^N]F_t(s;V)$ has a removable scalar singularity at $\zeta$.

Take the small scalar circle $|t-\zeta|=\delta_N$, with $\delta_N=N^{-3}$ for large $N$. For $1\le\ell\le N$, all its scalar denominators obey $|1-t^\ell|\ge c\delta_N$. For $5\mid\ell$, use $|1-(1+w)^\ell|\ge\ell|w|/2$ when $|w|=\delta_N$; for $5\nmid\ell$, use the positive distance $|1-\zeta^\ell|$ and $N\delta_N\to0$.

The exact cycle multiplier in scalar-cycle.md has $0\le M(n)\le(\ell-1)\sum_i|n_i|/2$. Taking absolute Fourier coefficients therefore bounds every rank-$j$ sample determinant by

$$
|J_j(t;V)|\le(C\delta_N^{-1})^j
\exp\left[j\sum_{m\ge1}(|a_m|+|b_m|)(1+\delta_N)^{Nm}\right].
$$

Use the exact inverse-vacuum convolution

$$
[s^N]F_t(s;V)=\sum_{j=0}^N
\frac{(-1)^{N-j}J_j(t;V)}{(t;t)_{N-j}}
$$

and Cauchy's inequality on the small scalar circle. Its denominator costs at most another $(C\delta_N^{-1})^{N-j}$. At $V=V_{N\eta}$ this proves the homogeneous deterministic bound

$$
\limsup_{N\to\infty}\Phi_N(\eta)
\le2\sum_{5\nmid m}|c_m||\eta_m|.
\tag{24}
$$

For fixed finitely many modes the error is $O((\log N)/N)$ plus a vanishing linear coefficient error. For the full geometric Gaussian sequence, apply the same argument before taking the expectation: the weights are $2|c_m|(1+N^{-3})^{Nm}$, their squared sum converges to $4\sum_m|c_m|^2$, and their Rayleigh moment prefactor is still $\exp[O((\log N)^2)]$. This proves

$$
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\left(1+\mathbb E|d_N(\xi)|\right)
\le\sum_{5\nmid m}\frac{|(1-\zeta^m)h_m(\zeta)|}{m}.
}
\tag{25}
$$

The sum is approximately $4.388662009$ at the benchmark. It is stronger there than (22), but remains an upper bound on a normalized rank coefficient and its absolute Gaussian majorant. It does not bound the required local coefficient entropy by this number, because the scalar rank convolution and charge extraction remain to be performed. Equations (21) and (24) may also be combined pointwise before the Gaussian variational optimization.

## Finite coefficient regulator and limitation

There is also an exact finite regulator for the formal expansion. Consider a Gaussian contraction monomial $\prod_m h_m^{j_m}$ with weighted mode degree $K=\sum_m m j_m$. In its operator expansion, the total positive shift length and total negative shift length both equal $K$. A coefficient of the commutator in (4) with positive shift length $P$ and negative shift length $Q$ is supported in its first $P$ rows and first $Q$ columns. The outer triangular factors in (3) preserve this statement with the corresponding total shift lengths. Consequently every term of this contraction coefficient in the Fredholm expansion is supported in the first $K$ Fourier levels.

Thus compression of the exact defect to $P_{<K}H^2$ gives that contraction coefficient without error. If it is implemented by truncated shift matrices, a cutoff $2K$ followed by projection to the first $K$ levels avoids a spurious upper boundary for every contributing word. At transverse grading $H$, one has $K\le H$, so a finite regulator of size $2H$ suffices coefficientwise. When $H\asymp N^2$, its size is macroscopic; the construction does not collapse the problem to the bounded residual rank in the highest scalar pole.

For a fixed total contraction count $J=\sum_mj_m$, each nonresonant defect factor contains at least one positive and one negative field coefficient. At most $J$ Fredholm factors therefore occur. Equation (7) shows that the resulting coefficient is rational in $s$, with denominator dividing $(1+s^5)^J$ and numerator degree at most $5J$. The resonant factor in (10) satisfies the same bound. This explains algebraically why fixed transverse-degree rank data admit finite interpolation, while allowing the interpolation order to grow with the extracted charge.

The new determinant resolves the lack of trace class of the bare scalar kernel at the root and retains all rank coefficients. It does not replace the signed scalar rank convolution by positive sectors. Even a controlled large-field asymptotic for (15) would first give scalar-root canonical information; the target still requires localization of scalar and transverse charges and control of cancellation in the exact coefficient.
