# Massless cube boundary resolvent

The massless three-dimensional thermal covariance difference between the full space and a finite Dirichlet cube admits an exact positive boundary-mode decomposition. Impose the three pairs of walls successively. Each step has the same two normal profiles as the interval calculation, with a mixture of continuous and Dirichlet transverse modes. The only zero-frequency infrared corner is an integrable two-dimensional transverse integral.

This proves the signed relative trace-class covariance estimate for the full inner cube, including all momenta and Matsubara frequencies. Its profile representation is also the input for the fractional local-purity construction. No massless limit of the one-dimensional massive constants is used. The derivation remains subject to independent mathematical review.

## Domain and normalization

Fix $\beta>0$ and $0<R<L$. Let

\[
I=(-R,R)^3,\qquad J=(-L,L)^3,
\qquad\Omega_j=(-L,L)^j\times\mathbb R^{3-j},\quad j=0,1,2,3.
\tag{1}
\]

Let $H_j=-\Delta_{\Omega_j,D}$, with Dirichlet conditions on the finite coordinates. In particular, $H_0=-\Delta_{\mathbb R^3}$ and $H_3=-\Delta_{J,D}$. Write $h_j=\sqrt{H_j}$. The local target is the restriction to the full CCR algebra of $I$ of the massless full-space thermal state. The reference is the normalized Gibbs state of $h_3$, restricted to the same inner Cauchy data.

Their physical quadrature covariances, with unit-oscillator vacuum value $I/2$, are compressions of

\[
X_j=\frac1{2h_j}\coth\frac{\beta h_j}{2},\qquad
P_j=\frac{h_j}{2}\coth\frac{\beta h_j}{2}.
\tag{2}
\]

The cube has one-particle Dirichlet gap

\[
\mu_J=\frac{\sqrt3\pi}{2L}>0.
\tag{3}
\]

The massless full-space field covariance is well defined on compactly supported smooth smearings: near $k=0$, its Fourier multiplier is $1/(\beta|k|^2)+O(1)$, integrable against $d^3k$. Moreover,

\[
\boxed{P_0\geq\beta^{-1}I,\qquad P_3\geq\beta^{-1}I,}
\tag{4}
\]

by $x\coth x\geq1$. This thermal lower bound survives compression and replaces the mass-dependent bound used in one dimension.

## Successive wall decomposition

Set

\[
\nu_n=\frac{2\pi n}{\beta},\qquad n\in\mathbb Z,
\qquad p_\ell=\frac{\pi\ell}{2L},\quad\ell\in\mathbb N.
\tag{5}
\]

Use the normalized Dirichlet basis

\[
e_\ell(x)=L^{-1/2}\sin[p_\ell(x+L)]
\quad\text{on }(-L,L),
\tag{6}
\]

and the Fourier convention $e^{ikx}$ with measure $dk/(2\pi)$ on a full-line coordinate. At step $j$, coordinate $x_j$ receives its walls. The transverse mode is

\[
\Psi_{j,\ell,k}(x_\perp)
=\prod_{a<j}e_{\ell_a}(x_a)\prod_{a>j}e^{ik_ax_a},
\tag{7}
\]

with $\ell\in\mathbb N^{j-1}$, $k\in\mathbb R^{3-j}$, and

\[
\kappa=\kappa_{j,n,\ell,k}
=\left[\nu_n^2+\sum_{a<j}p_{\ell_a}^2+|k|^2\right]^{1/2}.
\tag{8}
\]

Empty products, sums, and integrations have their usual meanings. Thus step one has two continuous transverse variables; step two has one Dirichlet index and one continuous variable; step three has two Dirichlet indices.

For $\kappa>0$, define

\[
f_{e,\kappa}(x)=\cosh(\kappa x),\qquad
f_{o,\kappa}(x)=\frac{\sinh(\kappa x)}\kappa,
\tag{9}
\]

\[
c_e(\kappa)=\frac1{\kappa(e^{2L\kappa}+1)},\qquad
c_o(\kappa)=\frac{\kappa}{e^{2L\kappa}-1}.
\tag{10}
\]

The odd normalization is chosen to remain regular at zero: $f_{o,0}(x)=x$ and $c_o(0)=1/(2L)$. Let

\[
F_{j,v,n,\ell,k}(x)=\Psi_{j,\ell,k}(x_\perp)f_{v,\kappa}(x_j),
\qquad v\in\{e,o\}.
\tag{11}
\]

The resolvent difference associated with the new wall is, on the inner cube,

\[
\begin{aligned}
\mathcal D_{j,n}
&=\left[(H_{j-1}+\nu_n^2)^{-1}-(H_j+\nu_n^2)^{-1}\right]\big|_I\\
&=\sum_{\ell\in\mathbb N^{j-1}}
\int_{\mathbb R^{3-j}}\frac{d^{3-j}k}{(2\pi)^{3-j}}
\sum_{v=e,o}c_v(\kappa)
|F_{j,v,n,\ell,k}\rangle\langle F_{j,v,n,\ell,k}|\geq0.
\end{aligned}
\tag{12}
\]

The bras in the complex Fourier representation include complex conjugation. The full integral is the real covariance operator; $k$ and $-k$ pair automatically.

To prove (12), diagonalize the transverse coordinates with (6)–(7). The remaining normal resolvents are the full-line and Dirichlet-interval resolvents at mass $\kappa$. Their difference is exactly

\[
\frac{\cosh(\kappa x)\cosh(\kappa y)}{\kappa(e^{2L\kappa}+1)}
+\frac{\sinh(\kappa x)\sinh(\kappa y)}{\kappa(e^{2L\kappa}-1)},
\tag{13}
\]

as in [harmonic-boundary-resolvent.md](harmonic-boundary-resolvent.md). Rescaling the odd profile gives (12). The differences telescope because all kernels are restricted to $I$:

\[
\mathcal D_n
=\left[(H_0+\nu_n^2)^{-1}-(H_3+\nu_n^2)^{-1}\right]\big|_I
=\sum_{j=1}^3\mathcal D_{j,n}.
\tag{14}
\]

At $n=0$, the inverses in the unbounded domains are initially Green-function quadratic forms, or the limits with $\nu_n^2$ replaced by $\eta^2$ and $\eta\downarrow0$. The integrability proved below makes (12)–(14) valid on inner test functions in that limit.

## Covariance sign and momentum contact cancellation

The Matsubara identity for $X_j$ gives

\[
\boxed{
\Delta X=X_\rho-X_\sigma
=\frac1\beta\sum_{n\in\mathbb Z}\sum_{j=1}^3\mathcal D_{j,n}\geq0.
}
\tag{15}
\]

In the common interior, $(-\Delta+\nu_n^2)\mathcal D_{j,n}=0$. Consequently

\[
\boxed{
K_P=P_\sigma-P_\rho
=\frac1\beta\sum_{n\in\mathbb Z}\nu_n^2\sum_{j=1}^3\mathcal D_{j,n}\geq0.
}
\tag{16}
\]

One may obtain (16) by subtracting the momentum Matsubara expressions before removing a common frequency cutoff. Their identity contact terms cancel, leaving the convergent weighted resolvent difference. Thus the zero Matsubara mode contributes to $\Delta X$ but not to $K_P$. The full covariance correction is signed, with a positive position block and a negative momentum block.

## Infrared corner and mode counting

The coefficient bounds

\[
c_e(\kappa)\leq\kappa^{-1}e^{-2L\kappa},\qquad
c_o(\kappa)\leq\left(\kappa+\frac1{2L}\right)e^{-2L\kappa}
\tag{17}
\]

hold for every $\kappa>0$. The second follows from $x/(1-e^{-x})\leq1+x$. On a real cube $(-s,s)^3$,

\[
|\Psi_{j,\ell,k}|\leq L^{-(j-1)/2},\quad
|f_{e,\kappa}|\leq e^{s\kappa},\quad
|f_{o,\kappa}|\leq s e^{s\kappa}.
\tag{18}
\]

The only possible $\kappa\downarrow0$ corner is $j=1,n=0,k\to0$ in two continuous dimensions. There

\[
c_e(\kappa)=\frac1{2\kappa}+O(1),\quad
c_o(\kappa)=\frac1{2L}+O(\kappa),\quad
f_e\to1,\quad f_o\to x_1.
\tag{19}
\]

The even term is locally integrable because

\[
\boxed{
\int_{|k|\leq a}\frac{d^2k}{(2\pi)^2|k|}=\frac a{2\pi}<\infty.
}
\tag{20}
\]

The odd term has bounded coefficient and profile at zero. Estimating its unnormalized coefficient $1/[\kappa(e^{2L\kappa}-1)]$ without the vanishing $\sinh$ profile would create a false infrared divergence. At steps $j\geq2$, $\kappa\geq\pi/(2L)$; at step one with $n\ne0$, $\kappa\geq2\pi/\beta$.

For high frequencies, let $d=3-j$, $r=j-1$, and let $\mathcal N_j(K)$ count all Matsubara and transverse modes with $\kappa\leq K$, using their stated measure. If $v_d$ is the Euclidean unit-ball volume, with $v_0=1$, then

\[
\begin{aligned}
\mathcal N_j(K)
&:=\sum_{n\in\mathbb Z}\sum_{\ell\in\mathbb N^r}
\int\frac{d^dk}{(2\pi)^d}\mathbf1_{\{\kappa\leq K\}}\\
&\leq
\left(1+\frac{\beta K}\pi\right)
\left(1+\frac{2LK}\pi\right)^r
\frac{v_dK^d}{(2\pi)^d}
\leq C_{\beta,L}(1+K)^3.
\end{aligned}
\tag{21}
\]

The exponent three includes the Matsubara variable and two transverse spatial variables. This coarse count suffices: any polynomial in $\kappa$ times $e^{-a\kappa}$ is summable for $a>0$. Together with (20), it proves convergence of every mode integral used below. A tail restricted to $\kappa\geq K$ has an exponential bound $C_a e^{-aK/2}$ after retaining the other half of the exponential for summation.

## Relative covariance form

Write $X_\sigma$ and $P_\sigma$ for the compressed cube covariances. For any smooth extension $g$ to $J$ with $g|_I=f$, the same inverse-form variational argument as in the interval gives

\[
\|X_\sigma^{-1/2}f\|^2
\leq\langle g,X_3^{-1}g\rangle
\leq2\langle g,h_3g\rangle.
\tag{22}
\]

Fix $R<s<L$ and choose a smooth cutoff $\chi\in C_c^\infty((-s,s)^3)$ equal to one on a neighborhood of $\overline I$. Set $g=\chi F_{j,v,n,\ell,k}$. Since

\[
2h_3\leq\mu_J^{-1}(h_3^2+\mu_J^2),
\tag{23}
\]

it suffices to bound ordinary gradient and $L^2$ norms. Each transverse derivative costs at most $\kappa$, the normal even derivative costs at most $\kappa e^{s\kappa}$, and the normal odd derivative is bounded by $e^{s\kappa}$. Thus there is a constant $C_{R,s,L}$ independent of all mode labels such that

\[
\boxed{
\|X_\sigma^{-1/2}F_{j,v,n,\ell,k}\|^2
\leq C_{R,s,L}L^{-(j-1)}(1+\kappa^2)e^{2s\kappa},
\qquad v=e,o.
}
\tag{24}
\]

This also proves the required inverse-position-covariance domain assertion for every profile. No zero extension across the inner boundary is used.

From (4) and (18),

\[
\boxed{
\|P_\sigma^{-1/2}F_{j,v,n,\ell,k}\|^2
\leq C_{R}\beta L^{-(j-1)}e^{2R\kappa},
\qquad v=e,o.
}
\tag{25}
\]

Let

\[
\mathcal R=V_\sigma^{-1/2}(V_\rho-V_\sigma)V_\sigma^{-1/2},\qquad
V_\chi=\operatorname{diag}(X_\chi,P_\chi).
\tag{26}
\]

Applying (24)–(25) termwise to the positive decomposition, using $\nu_n^2\leq\kappa^2$, gives the finite bound

\[
\boxed{
\begin{aligned}
\|\mathcal R\|_1
\leq C_{\beta,R,s,L}\sum_{j=1}^3L^{-(j-1)}
\sum_{n\in\mathbb Z}\sum_{\ell\in\mathbb N^{j-1}}
\int_{\mathbb R^{3-j}}\frac{d^{3-j}k}{(2\pi)^{3-j}}
(1+\kappa^2)(\kappa^{-1}+1+\kappa)e^{-2(L-s)\kappa}
<\infty.
\end{aligned}
}
\tag{27}
\]

Its infrared convergence is exactly (19)–(20); its ultraviolet convergence follows from (21). Every omitted dimensional constant is fixed by $\beta,R,s,L$ and the chosen cutoff. The same calculation without inverse covariance factors proves that $\Delta X$ and $K_P$ are ordinary trace class on $L^2(I)$.

There is also a positive lower bound on the relative covariance. By (4),

\[
P_\sigma=P_\rho+K_P\leq(1+\beta\|K_P\|)P_\rho,
\]

while $X_\rho\geq X_\sigma$. Therefore

\[
\boxed{
B=I+\mathcal R\geq bI,\qquad
b=(1+\beta\|K_P\|)^{-1}>0.
}
\tag{28}
\]

Equations (27)–(28) also survive actual finite CCR restriction. They establish the ordinary normalization and covariance-topology ingredients of the Gaussian comparison without a mode-count cost.

## Use in the fractional local-gap estimate

The modes to approximate are exactly (11), with measure and coefficients (8), (10), and (12). They satisfy the frequency relation

\[
\sum_{a<j}p_{\ell_a}^2+\sum_{a>j}k_a^2\leq\kappa^2.
\tag{29}
\]

A fractional-gap profile estimate of the form

\[
\|G_\phi^{-\theta/2}X_\sigma^{-1/2}F_{j,v,n,\ell,k}\|^2
+\|G_\pi^{-\theta/2}P_\sigma^{-1/2}F_{j,v,n,\ell,k}\|^2
\leq C(1+\kappa)^M L^{-(j-1)}e^{2\ell_*\kappa},
\quad\ell_*<L,
\tag{30}
\]

with regular control at $\kappa=0$ in the normalized odd convention, is enough to sum the entire raw fractional trace budget. The proof uses exactly (17), (20), and (21), with $L-s$ replaced by $L-\ell_*$. No separate transverse multiplicity estimate is then missing.

For thin collars, a tensor approximation should retain the frequency dependence rather than absorb a fixed complex-domain exponential into an unspecified constant. An approximation beginning at a degree proportional to $\kappa$ can put its extra source cost under the small fractional exponent; this permits $\ell_*<L$ even when $L-R$ is small. The construction of (30) and the resulting full quantum Rényi theorem are separate from the boundary-resolvent derivation recorded here.

Independent scalar species give direct sums throughout. Their trace budgets add, while the relative lower bound is unchanged for identical copies. None of these free-field statements supplies the corresponding interacting SYM local thermal comparison.
