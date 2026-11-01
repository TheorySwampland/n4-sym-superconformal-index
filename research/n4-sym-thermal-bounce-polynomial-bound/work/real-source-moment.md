# Real source moment bound

This note weakens the complex-source criterion in [metric-cumulant.md](metric-cumulant.md). A centered real exponential-moment bound gives a sharp growing-order moment window without requiring a zero-free complex logarithm. For a finite-dimensional quantum regulator, the Bessis–Moussa–Villani theorem extends the argument to moments of an affine Gibbs source. These are Duhamel moments, not ordinary measurement moments. A positivity-preserving continuum limit and a real susceptibility bound for the actual local SYM source remain unproved.

## Positive observable theorem

Let $X_N$ be self-adjoint in a state, write $c=c_N$, $\mu_N=\langle X_N\rangle$, and suppose

\[
\log\left\langle e^{t(X_N-\mu_N)}\right\rangle
\leq Ac\,t^2,\qquad |t|\leq t_0,
\tag{1}
\]

with positive constants $A,t_0$ independent of rank. This is an assumption about the ordinary spectral measure of one observable. It does not require the state to commute with $X_N$.

If $X_N\geq0$ and $\mu_N>0$, spectral calculus and $\log y\leq y-1$ give

\[
X_N^n\leq\mu_N^n
\exp\left[\frac n{\mu_N}(X_N-\mu_N)\right].
\]

Jensen's inequality supplies the lower bound. Hence, for integers $1\leq n\leq t_0\mu_N$,

\[
\boxed{
1\leq\frac{\langle X_N^n\rangle}{\mu_N^n}
\leq\exp\left[\frac{Ac\,n^2}{\mu_N^2}\right].
}
\tag{2}
\]

If $\mu_N\geq mc$ with $m>0$, the upper exponent is at most $A n^2/(m^2c)$. The enhancement is bounded for $n=O(\sqrt c)$, tends to one for $n=o(\sqrt c)$, and is polynomial in $c$ for $n=O(\sqrt{c\log c})$. The hypothesis $\mu_N=O(c)$ alone does not give this relative window; a lower bound on the magnitude of the mean is needed.

The scale is sharp under these assumptions. A positive Gamma random variable of shape $c$ and scale one has mean $c$ and satisfies (1) on every fixed interval $|t|\leq t_0<1$. Its exact ratio is

\[
\frac{\langle X_c^n\rangle}{c^n}
=\prod_{j=0}^{n-1}\left(1+\frac jc\right),
\qquad
\log\frac{\langle X_c^n\rangle}{c^n}
=\frac{n(n-1)}{2c}+O(n^3/c^2)
\]

for $n=o(c)$. Thus the quadratic dependence on $n$ is not merely a loss from the estimate.

As in the connected-source note, this is a bound relative to $\mu_N^n$. It is not yet a polynomial bound on the raw moment or on the probe's thermal OPE coefficient.

## Signed observable and absolute moment

A lower spectral bound is not essential if the mean is positive and of order $c$. Let $\mu_N\geq mc$, put

\[
t_*=\min\{t_0,m/(2A)\},\qquad
\kappa=mt_*/2>0,
\]

and define $X_-=\max(-X_N,0)$. The elementary inequality
$u^n\leq[n/(et_*)]^ne^{t_*u}$ gives

\[
\langle X_-^n\rangle
\leq\left(\frac n{et_*}\right)^n
e^{-t_*\mu_N+Ac t_*^2}
\leq\left(\frac n{et_*}\right)^ne^{-\kappa c}.
\tag{3}
\]

The positive part obeys the upper estimate used in (2), while
$\langle X_+^n\rangle\geq\langle X_+\rangle^n\geq\mu_N^n$.
Consequently, for $n\leq t_0\mu_N$,

\[
\left|\frac{\langle X_N^n\rangle}{\mu_N^n}-1\right|
\leq
e^{Ac n^2/\mu_N^2}-1+
\left(\frac n{et_*\mu_N}\right)^ne^{-\kappa c}.
\tag{4}
\]

The second term is exponentially small throughout the stated square-root order window. A negative mean can be handled by replacing $X_N$ with $-X_N$.

For components with small or zero mean, (1) instead gives the usual two-sided tail estimate

\[
\Pr(|X_N-\mu_N|\geq s)
\leq2\exp\left[
-\min\left\{\frac{s^2}{4Ac},\frac{t_0s}{2}\right\}\right].
\tag{5}
\]

Integrating this tail yields, for $p\geq1$,

\[
\langle|X_N-\mu_N|^p\rangle^{1/p}
\leq4\left(\sqrt{Ac\,p}+\frac p{t_0}\right).
\tag{6}
\]

These are estimates on one self-adjoint observable or its scalar spectral measure. Mixed noncommuting products require an appropriate ordered or noncommutative Hölder estimate; ordinary scalar moment bounds cannot simply be multiplied to control them.

## Observable exponential versus Gibbs source

At a finite regulator let $\rho=e^{-\beta H}/Z$, and distinguish

\[
M_X(t)=\operatorname{Tr}(\rho e^{tX}),
\qquad
F_X(t)=\frac{\operatorname{Tr}e^{-\beta H+tX}}{Z}.
\tag{7}
\]

They coincide when $[H,X]=0$. In general the [Golden–Thompson inequality](https://doi.org/10.1063/1.1704727) gives

\[
\boxed{F_X(t)\leq M_X(t),}
\tag{8}
\]

the wrong direction for converting an upper pressure bound into an upper bound on ordinary measurement moments.

For example, take $\beta H=\operatorname{diag}(0,E)$ and $X=x\sigma_x$. Then $\mu=0$ and

\[
M_X(t)=\cosh(tx),\qquad
F_X(t)=
\frac{\cosh\sqrt{(E/2)^2+t^2x^2}}{\cosh(E/2)}.
\]

Their logarithmic curvatures at zero are $x^2$ and
$2x^2\tanh(E/2)/E$, respectively. Choosing $E=c^3$ and $x=c$ gives the exact upper bound $\log F_X(t)\leq t^2/c$, whereas the ordinary variance is $c^2$. Thus even a very strong real pressure estimate need not imply (1) for the measured observable.

The Gibbs variational principle has the same distinction:

\[
\log F_X(t)
=\sup_\sigma
\left[t\,\operatorname{Tr}(\sigma X)-D(\sigma\Vert\rho)\right].
\tag{9}
\]

It follows directly by applying nonnegativity of relative entropy to the tilted state proportional to $e^{\log\rho+tX}$. A suitable entropy/concentration inequality can bound the right side, but an energy lower bound alone is not such an inequality.

## Positive measure for the affine Gibbs source

There is nevertheless a route using $F_X$ itself. [Stahl, arXiv:1107.4875v3, Theorems 1–2](https://arxiv.org/html/1107.4875v3), proves that $\operatorname{Tr}e^{A-tB}$ is the Laplace transform of a positive measure when $A$ is Hermitian and $B\geq0$.

For a bounded Hermitian $X$, take $x_{\max}=\max\operatorname{spec}X$ and $B=x_{\max}I-X\geq0$. Applying the theorem and translating the representing measure back gives

\[
\boxed{F_X(t)=\int e^{ty}\,d\nu_{H,X}(y),}
\tag{10}
\]

where $\nu_{H,X}$ is a probability measure supported in
$[\min\operatorname{spec}X,\max\operatorname{spec}X]$. The shift is only a device for obtaining (10). Bounds must be applied to the translated measure, whose mean is $\operatorname{Tr}(\rho X)$, rather than to the cutoff-dependent shift $x_{\max}-X$.

The moments of (10) are the derivatives $F_X^{(n)}(0)$, namely integrated Duhamel response moments. They are generally different from $\operatorname{Tr}(\rho X^n)$. If $X\geq0$, the measure in (10) has positive support. Otherwise the signed-mean estimate (4) applies.

Put $W(t)=\log F_X(t)$ on the real axis. Its exact second derivative is the Kubo–Mori susceptibility

\[
W''(t)=
\int_0^1ds\,
\operatorname{Tr}\left(
\rho_t^{\,1-s}\delta X_t\,\rho_t^{\,s}\delta X_t
\right)\geq0,
\tag{11}
\]

where $\rho_t\propto e^{-\beta H+tX}$ and
$\delta X_t=X-\operatorname{Tr}(\rho_tX)$.
Thus a uniform real bound

\[
W''(t)\leq2Ac,\qquad |t|\leq t_0
\tag{12}
\]

implies, by integrating twice,

\[
\log F_X(t)-t\,\operatorname{Tr}(\rho X)\leq Ac t^2.
\tag{13}
\]

Equations (10) and (13) allow (2)–(6) to be applied directly to Duhamel moments. No zero-free complex logarithm is needed. This is a genuinely weaker analytic input than the complex disk in [metric-cumulant.md](metric-cumulant.md), although it retains a nontrivial positivity requirement.

## Several source directions

No multivariate BMV theorem is required to bound symmetrized mixed responses in a fixed real source space. Let $X(f)$ depend linearly on $f$ and assume the centered real bound and $|\langle X(f)\rangle|\leq Mc$ hold uniformly for $\|f\|\leq1$. Each direction separately has its BMV probability measure. Since $|y|\leq Mc+|y-\mu_f|$,

\[
\begin{aligned}
|P_{n,N}(f)|
&:=|D^nF_N(0)[f,\ldots,f]|\\
&\leq2(Mc)^n\exp\left[\frac{A n^2}{M^2c}\right],
\qquad n\leq Mct_0.
\end{aligned}
\tag{14}
\]

Here one uses $e^{t|y-\mu_f|}\leq e^{t(y-\mu_f)}+e^{-t(y-\mu_f)}$. This absolute estimate needs no lower bound on the directional mean.

For the symmetric $n$-linear derivative $B_{n,N}=D^nF_N(0)$, real polarization gives

\[
B_{n,N}(f_1,\ldots,f_n)
=\frac1{2^n n!}\sum_{\epsilon_j=\pm1}
\left(\prod_j\epsilon_j\right)
P_{n,N}\!\left(\sum_j\epsilon_j f_j\right).
\]

Therefore

\[
\boxed{
\|B_{n,N}\|
\leq2\frac{n^n}{n!}(Mc)^n
e^{A n^2/(M^2c)}
\leq2(eMc)^n e^{A n^2/(M^2c)}.
}
\tag{15}
\]

The polarization cost is geometric rather than a new factorial. These are symmetrized Duhamel source derivatives, not unordered products of noncommuting observables. Separate directional probability measures do not assert a common multivariate classical distribution. If the source space or momentum bandwidth grows, uniformity of $A,M,t_0$ must be re-established; this result does not replace the local-coincidence or spectral-packet transfer.


## Unbounded limit and vacuum subtraction

The finite-matrix shift in (10) may diverge as bosonic occupation cutoffs are removed. That does not prevent a limit if the *unshifted, centered* functions satisfy (13) uniformly. At each fixed rank, the bounds at $\pm t_0$ give tightness and uniform exponential integrability of the representing measures after centering by their convergent means. Weak subsequences then have convergent moments of every fixed order. If the real source functions converge on an interval around zero, their Laplace transforms identify the limiting measure uniquely. The same inequalities survive; one can then choose an order $n_N$ after the regulator limit at that rank.

This argument requires a positivity-preserving source family. It cannot be applied solely to an arbitrarily renormalized logarithm. Subtracting a linear constant from $X$ translates $\nu$ and is harmless. A nonlinear source counterterm changes

\[
F_X(t)\longmapsto e^{-C_\Lambda(t)}F_X(t),
\]

which need not remain a positive-measure MGF. For instance, a positive Gaussian MGF multiplied by $e^{-Ct^2}$ can acquire negative second derivative at the origin. Similarly, $e^{W_\beta(t)-W_{\rm vac}(t)}$ is a ratio of two MGFs; positivity does not follow.

This matters for a local metric source. Nonlinear vacuum-energy and curvature counterterms, together with the metric contact terms described in the earlier note, can be essential in the continuum limit. A finite renormalized metric pressure bound therefore does not by itself establish a continuum BMV measure. One must either show that only positivity-preserving subtractions are required for the chosen source or independently prove the positive-measure property of the renormalized response. Global conserved generators provide special cases with a fixed vacuum and no local vacuum response, but they are not compact local stress sources.

## A real hydrostatic benchmark

The homogeneous conformal pressure gives an explicit commuting example. With $A_N=\mathfrak p_NV\beta^{-3}$ and $X=\beta H$,

\[
\log F_X(t)=A_N[(1-t)^{-3}-1],
\qquad
\mu_N=3A_N.
\]

For $|t|\leq t_0<1$,

\[
W''(t)\leq\frac{12A_N}{(1-t_0)^5},
\]

so the centered bound follows with
$Ac=6A_N/(1-t_0)^5$. This controls all orders of the integrated energy response in the ordinary extensive thermodynamic approximation. It does not control a fixed local stress region, and its volume dependence must not be removed by hand.

A local analogue exists at retained hydrostatic order. For lapse
$N_t(\mathbf x)=1-tf(\mathbf x)>0$, the zeroth-gradient functional in
[Banerjee et al., arXiv:1203.3544v2, Eq. (1.5)](https://arxiv.org/html/1203.3544v2#S1.SS1) gives

\[
W_0(t)-W_0(0)
=\mathfrak p_N\beta^{-3}
\int d^3x\,[(1-tf)^{-3}-1],
\]

and

\[
0\leq W_0''(t)
\leq
\frac{12\mathfrak p_N\beta^{-3}\|f\|_2^2}
{(1-t_0\|f\|_\infty)^5}.
\tag{16}
\]

At fixed support, $\mathfrak p_N=O(c_N)$ gives precisely a real curvature bound of the needed rank order. This is all-order in lapse amplitude but only zeroth order in gradients. It does not prove (12) for the full local SYM source. Identifying a true metric perturbation with an affine Hamiltonian source also requires its improvement, contact, and vacuum-counterterm contributions to be treated. No uniform higher-gradient or finite-rank remainder is supplied by (16).

## Why a QEI is insufficient

A quantum energy inequality constrains a negative tail or lower spectral support. It does not bound the positive tail or the real susceptibility throughout a source interval. Conformal improvement is another obstacle: [Fewster and Osterbrink, arXiv:0708.2450v2](https://arxiv.org/html/0708.2450v2), construct nonminimally coupled free-scalar examples whose local energy averages are unbounded below across Hadamard states. Their replacement inequality is state-dependent and includes the conformal coupling $\xi=1/6$. The state-independent minimally coupled inequality cannot simply be assigned to the SYM stress tensor.

Even smooth fixed spacetime smearing does not universally imply an ordinary exponential moment. [Fewster and Ford, arXiv:1909.07295v1, §III and Appendix A](https://arxiv.org/html/1909.07295v1), give compact time and spatial samplers with nonnegative Fourier transforms and stretched-exponential Fourier decay. For their averaged free quadratic field $Q=\int f(t)g(\mathbf x):\dot\phi^2:$, a positive chain of Wick contractions already yields a superfactorial moment lower bound.

One can see the relevant growth without adopting a fitted probability tail. In that chain, restrict one momentum to magnitude $P$ and the others to a fixed small ball around it. The number-conserving factors have a positive lower bound; the two pair-creation ends contribute $P^{-3}e^{-C\sqrt P}$, while the frequency factors and remaining measure give $P^nP^2dP$. Therefore, for fixed positive constants and all large $n$,

\[
\langle Q^n\rangle\geq C_0C_1^n
\int_{P_0}^\infty P^{n-1}e^{-C_2\sqrt P}\,dP
\geq C_3C_4^n\Gamma(2n).
\tag{17}
\]

The even moments in (17) preclude a two-sided ordinary MGF on any real interval. These are free quadratic-field examples, not the full interacting SYM stress tensor and not Duhamel source moments. They show why finite moments, smearing, or a lower-energy inequality cannot automatically supply (1).

## Consequence for the thermal bounce task

The positive real-MGF criterion can replace a complex zero-free hypothesis for growing moments. For an affine Gibbs source, the BMV representation makes a real, uniform susceptibility bound a concrete alternative input. This is a useful possible route to smeared multistress response, but it requires a positivity-preserving ultraviolet and flat-volume limit.

No actual SYM estimate of that kind has been established here. Bounds on real pressure values alone do not control its curvature; Golden–Thompson cannot reverse the observable/source distinction; QEI data do not control the positive tail. Even a successful smeared response theorem would still need the local coincidence, complete-packet, probe-coupling, and complementary-tail transfers identified in [metric-cumulant.md](metric-cumulant.md). The polynomial enhancement window above should not be read as a polynomial bound on the selected continued correlator.

## Reflection continuation

The resumed calculation establishes an exact [finite-regulator chessboard transfer](chessboard-energy.md) for a quantum scalar source whose crossing bonds carry geometric-mean lapse factors. Linear vacuum subtraction preserves that transfer and removes the exterior volume. The source is nonlinear, however: its second derivative contains an indispensable contact term, and its centered Gibbs function can have negative curvature. It therefore does not supply the positive affine Duhamel measure used above.

For an affine source confined to the block algebra, the same reflection proof leaves interblock bonds unscaled. Comparison with homogeneous pressure then retains an explicit boundary vacuum-energy term. The [two-oscillator calculation](local-energy-chessboard-obstruction.md) independently shows that the desired homogeneous-pressure upper bound fails for the physical affine half-bond energy, even before a continuum limit. Gauge projection and graded fermion crossings require additional reflection data and are not covered by the scalar proof.

A [free positive energy source](free-positive-energy-source.md) realizes the desired centered real-source estimate after a different modification: it retains only a spatially smoothed number-conserving one-particle energy. Its susceptibility has an exact bound proportional to the physical support volume and the number of free species, with no nonlinear vacuum subtraction. This is an explicit positive construction, but the resulting observable is nonlocal and is not the interacting SYM stress source.

The [exact stress-spectrum calculation](static-stress-source.md) now rules out the sharply timed compact affine energy source as a cutoff-uniform realization of (12), including in interacting SYM. On a finite sphere its vacuum conformal-family weights give a positive logarithmic static susceptibility. Keeping only positive vacuum transitions in the Gibbs spectral sum forces divergence at every fixed rank and sphere radius. Linear centering does not change it. A separate time filter converts the zero-source Duhamel curvature to a separated midpoint correlator and removes this particular divergence, while leaving the source-interval bound and its localization unproved.
