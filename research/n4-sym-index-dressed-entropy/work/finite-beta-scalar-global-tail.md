# Global scalar tail at a large real field

Date: 2026-10-20. A double Laplace expansion of the scalar Cauchy determinant controls every outlier sector relative to the short-arc modulus partition. An outlier costs only two potentially singular Cauchy entries after this expansion. The remaining determinant contains a principal minor supported on the safe arc. This proves exponential suppression of the complete complement for every sufficiently large fixed positive real field, including the sector with a single outlying eigenvalue.

At the fifth-root benchmark, the explicit choices $a=1/2$ and $c\ge200$ satisfy the sufficient conditions below. Combining the tail estimate with the phase-sector estimate in [finite-beta-conditional-chamber.md](finite-beta-conditional-chamber.md) proves a lower bound for the complete signed scalar integral. The result concerns the scalar one-mode conditional function with both linear source coefficients equal to $Nc$; it does not control the physical complex ray or the higher-mode average. The derivation has not received an independent review.

## Convention

Fix

$$
0<\alpha\le\pi,\qquad \beta>0,\qquad
q=q_N=re^{i\alpha},\qquad r=e^{-\delta},\qquad
\delta=\frac\beta{N^2}.
\tag{1}
$$

The estimate does not require $e^{i\alpha}$ to be a root of unity. Choose

$$
0<a<\frac\alpha2,\qquad A=[-a,a],\qquad
c\ge\max(1,a^{-2}),\qquad \lambda=2Nc.
\tag{2}
$$

Angles belong to $[-\pi,\pi)$ and $d\mu(\theta)=d\theta/(2\pi)$. For $u_i=e^{i\theta_i}$, define the Cauchy matrix

$$
\mathsf C_{ij}=\frac1{1-qu_i/u_j}.
\tag{3}
$$

Its determinant has the exact scalar-density identity

$$
\det\mathsf C_m
=q^{\binom m2}(1-q)^{-m}
\prod_{i<j}
\frac{(1-u_i/u_j)(1-u_j/u_i)}
{(1-qu_i/u_j)(1-qu_j/u_i)}.
\tag{4}
$$

All auxiliary ranks in this note use the same $q_N$ and the same external field $Nc$. In particular, define the labeled inside partition, with no factorial normalization, by

$$
Q_m=\int_{A^m}|\det\mathsf C_m|
e^{\lambda\sum_{i=1}^m\cos\theta_i}\,d\mu^m,
\qquad 0\le m\le N,\qquad Q_0=1.
\tag{5}
$$

Let $Q_{N,k}$ be the same modulus integral over all configurations with exactly $k$ angles outside $A$. Thus $Q_{N,0}=Q_N$; the definition of $Q_{N,k}$ already includes all choices of the $k$ labels. The complete modulus partition is $\sum_{k=0}^NQ_{N,k}$.

The conventional scalar function and its short-arc contribution are

$$
\mathcal H_N^0(N^2c^2;q)
=\frac{q^{-\binom N2}}{N!}
\int_{\mathbb T^N}\det\mathsf C_N\,
e^{\lambda\sum_i\cos\theta_i}\,d\mu^N,
\qquad
\mathcal C_N(c;a)
=\frac{q^{-\binom N2}}{N!}
\int_{A^N}\det\mathsf C_N\,
e^{\lambda\sum_i\cos\theta_i}\,d\mu^N.
\tag{6}
$$

The modulus integral over the arc is consequently

$$
\mathcal A_N(c;a)=\frac{r^{-\binom N2}}{N!}Q_N.
\tag{7}
$$

The identical rank-$N$ prefactor multiplies the modulus integral of every outlier sector. It cancels from all sector ratios below.

## Finite-rank bound

Set

$$
\begin{aligned}
\gamma&=1-\cos a,\qquad
D=2+2\log\pi,\\
d_0&=2e^{-\beta/2}\sin\frac{\alpha-2a}{2},\qquad
C_0=\frac4{\min(1,d_0)^2},\qquad
h_N=(1-r)^{-1},\\
\mathcal E_N&=\log(2\pi\sqrt c)+\frac N3
+(N-1)(\log c+D)+\delta(N-1),\\
\mathfrak b_N&=N^4h_N^2
\exp\!\left[N\log C_0+3\mathcal E_N-2Nc\gamma\right].
\end{aligned}
\tag{8}
$$

Then, for every $N\ge1$ and every $1\le k\le N$,

$$
\boxed{\frac{Q_{N,k}}{Q_N}\le\mathfrak b_N^k.}
\tag{9}
$$

In particular, if $\mathfrak b_N<1$,

$$
\boxed{
\frac{\sum_{k=1}^NQ_{N,k}}{Q_N}
\le\frac{\mathfrak b_N}{1-\mathfrak b_N}.}
\tag{10}
$$

The constants are intentionally coarse. Their relevant feature is that the regulator loss is $h_N^{2k}$ and not $h_N^{kN}$.

## Uniform inside insertion

For fixed inside angles $\theta_1,\ldots,\theta_{m-1}$, equation (4) gives, away from coincident angles,

$$
\frac{|\det\mathsf C_m|}{|\det\mathsf C_{m-1}|}
=\frac{r^{m-1}}{|1-q|}
\prod_{i=1}^{m-1}
\frac{|e^{iy}-e^{i\theta_i}|^2}
{|1-qe^{i(y-\theta_i)}|\,|1-qe^{-i(y-\theta_i)}|}.
\tag{11}
$$

Each denominator product is at most $(1+r)^2\le4$, and $|1-q|\le2$. Restrict $y$ to $[-b,b]$, with $b=c^{-1/2}\le a$, and average with the uniform probability measure on that interval. Since $|y-\theta_i|\le2a<\pi$,

$$
|e^{iy}-e^{i\theta_i}|\ge\frac2\pi|y-\theta_i|.
\tag{12}
$$

For every real $x$, the elementary logarithmic-potential bound is

$$
\frac1{2b}\int_{-b}^b\log|y-x|\,dy\ge\log b-1.
\tag{13}
$$

The minimum occurs at $x=0$: after scaling $x=bs$, the derivative of the resulting even function is $\tfrac12\log|(s+1)/(s-1)|>0$ for $s>0$. Combining (12)--(13) with the factor $1/4$ in (11) yields

$$
\mathbb E_y\log\frac{|e^{iy}-e^{ix}|^2}{4}
\ge-\log c-D.
\tag{14}
$$

Also, $\cos y\ge1-y^2/2$ implies

$$
\lambda\mathbb E_y\cos y\ge2Nc-\frac N3.
\tag{15}
$$

Jensen's inequality applied to the complete insertion integrand, with $d\mu$-mass $b/\pi$ for the trial interval, now gives

$$
\frac{Q_m}{Q_{m-1}}
\ge\frac1{2\pi\sqrt c}
\exp\!\left[
2Nc-\frac N3-(m-1)(\log c+D)-\delta(m-1)
\right]
\ge e^{2Nc-\mathcal E_N},
\qquad 1\le m\le N.
\tag{16}
$$

The first inequality holds uniformly in the old inside angles before their integration. Coincident old angles cause no difficulty: the determinant identity is continuous and the set of coincidences has zero measure. Iterating the uniform estimate gives

$$
e^{2Nc(N-p)}\frac{Q_p}{Q_N}
\le e^{(N-p)\mathcal E_N},
\qquad 0\le p\le N.
\tag{17}
$$

## A mixed minor retains a principal core

Every inside-inside matrix denominator is bounded away from zero. Indeed, for $\theta,\varphi\in A$,

$$
|1-qe^{i(\theta-\varphi)}|
\ge2\sqrt r\sin\frac{\alpha-2a}{2}
\ge d_0.
\tag{18}
$$

The first inequality uses $\alpha\le\pi$ and $2a<\alpha$, so the minimum of the relevant absolute sine over the angular interval occurs at its lower endpoint. The second uses $r\ge e^{-\beta}$.

Let $R,T$ be inside row and column label sets of the same size. Write

$$
J=R\cap T,\qquad p=|J|,\qquad
d=|R\setminus J|=|T\setminus J|.
\tag{19}
$$

The Cauchy product formula for a possibly nonprincipal minor is

$$
|\det\mathsf C_{R,T}|
=r^{\binom{p+d}{2}}
\frac{
\displaystyle\prod_{i<i'\in R}|u_i-u_{i'}|
\prod_{j<j'\in T}|u_j-u_{j'}|
}{\displaystyle\prod_{i\in R,j\in T}|u_j-qu_i|}.
\tag{20}
$$

Dividing out the principal minor on $J$, bounding all extra numerator chords by $2$, and applying (18) to the extra denominators proves

$$
\begin{aligned}
|\det\mathsf C_{R,T}|
&\le |\det\mathsf C_{J,J}|
r^{pd+d(d-1)/2}
2^{2pd+d(d-1)}d_0^{-(2pd+d^2)}\\
&\le C_0^{Nd}|\det\mathsf C_{J,J}|,
\qquad p+d\le N.
\end{aligned}
\tag{21}
$$

The last inequality uses $r\le1$ and bounds both nonnegative exponents by $2Nd$. Equation (21) extends by continuity to collisions. Empty principal minors have determinant $1$.

## Double Laplace expansion

Fix a set $B$ of $k$ outside labels and let $I$ be its inside complement, of size $n=N-k$. Expand $\det\mathsf C_N$ along the rows in $B$. A term selects a column set $S$ of size $k$. Put

$$
\ell=|S\cap I|=|B\setminus S|\le\min(k,n).
\tag{22}
$$

The first removed block is $\mathsf C_{B,S}$, of size $k$. The remaining determinant has inside rows but still has the $\ell$ outside columns $B\setminus S$. Expand along those columns, choosing $\ell$ inside rows $U\subset I$. The second removed block is $\mathsf C_{U,B\setminus S}$, of size $\ell$. The residual minor has row and column sets

$$
R=I\setminus U,
\qquad T=I\setminus(S\cap I).
\tag{23}
$$

Its principal core is $J=R\cap T$. Therefore

$$
p=|J|=n-|U\cup(S\cap I)|,
\qquad
s:=N-p=k+|U\cup(S\cap I)|\le3k.
\tag{24}
$$

In particular, $p\ge\max(0,N-3k)$, and the difference parameter in (19) satisfies $d\le\ell\le k$. This remains valid when $N<3k$; the argument then retains a possibly empty principal core.

Every Cauchy entry anywhere on the torus has modulus at most $h_N$. Hadamard's inequality consequently bounds the two removed blocks by

$$
|\det\mathsf C_{B,S}|\,
|\det\mathsf C_{U,B\setminus S}|
\le k^{k/2}\ell^{\ell/2}h_N^{k+\ell}
\le N^kh_N^{2k}.
\tag{25}
$$

For $\ell=0$, its determinant and its factor $\ell^{\ell/2}$ are both interpreted as $1$. There are at most $\binom Nk\le N^k$ choices in the first expansion and at most $\binom n\ell\le N^k$ in the second. The number of choices of the initial outside label set is at most $N^k$. Thus the complete expansion and label count, including (25), costs at most

$$
N^{4k}h_N^{2k}.
\tag{26}
$$

By (21), every residual minor costs at most $C_0^{Nk}$ times its principal core determinant. All $k$ outside particles belong to the $s$ discarded variables. Their cosines are at most $\cos a$, while each discarded inside particle has cosine at most $1$. Integrating the discarded variables over their respective domains, whose normalized measure is at most one, bounds the field factor and the retained integral by

$$
e^{2Nc(s-\gamma k)}Q_{N-s}.
\tag{27}
$$

Use (17), $s\le3k$, and $\mathcal E_N>0$ to obtain

$$
e^{2Nc(s-\gamma k)}\frac{Q_{N-s}}{Q_N}
\le e^{-2Nc\gamma k+3k\mathcal E_N}.
\tag{28}
$$

Combining (21), (26), and (28) proves (9), including every $k\le N$.

## Large-rank consequence

Define the explicit positive-gap condition

$$
\Gamma(c;a,\alpha,\beta)
:=2c(1-\cos a)-3\log c-3D-1-\log C_0>0.
\tag{29}
$$

For every fixed admissible arc, this holds for all sufficiently large $c$. Since $1-e^{-x}\ge x/(1+x)$,

$$
h_N\le\frac{1+\beta}{\beta}N^2.
\tag{30}
$$

Equations (8) and (29)--(30) therefore imply, at fixed $a,\alpha,\beta,c$,

$$
\mathfrak b_N=O\!\left(N^8e^{-\Gamma N}\right),
\qquad
\boxed{
\frac{\sum_{k=1}^NQ_{N,k}}{Q_N}
=O\!\left(N^8e^{-\Gamma N}\right).}
\tag{31}
$$

This is a relative estimate at the single-outlier scale. It does not rely on a macroscopic empirical-measure deficit, a limiting equilibrium measure, or an absolute pairwise bound of order $\delta^{-kN}$.

For the fifth-root benchmark,

$$
\alpha=\frac{2\pi}{5},\qquad
\beta=\frac\pi{\sqrt{15}},\qquad a=\frac12,
\tag{32}
$$

the sufficient condition holds for every $c\ge200$. For example, the elementary broad inequalities $1-\cos(1/2)>0.12$, $D<5$, $\log C_0<6$, and $\log200<6$ give $\Gamma(200)>8$. Also, $\partial_c\Gamma=2(1-\cos a)-3/c>0$ on $c\ge200$. Illustrative evaluations of the exact formulas give $C_0=137.4316179426\ldots$ and $\Gamma(200)=14.2805173597\ldots$; the strict formula (29) defines the condition.

## Complete signed scalar integral

Retain the fifth-root benchmark (32) and any fixed $c\ge200$. The short-arc sector estimate in equations (4)--(6) of [finite-beta-conditional-chamber.md](finite-beta-conditional-chamber.md) gives

$$
|\mathcal C_N(c;1/2)|
\ge\eta_N\mathcal A_N(c;1/2),
\qquad
\eta_N=\cos\frac{W_N(1/2)}2
\longrightarrow
\eta=\cos\frac{W(1/2)}2>0,
\tag{33}
$$

where $W(1/2)=1.109525989\ldots<\pi$. Combining the actual signed decomposition of (6) with (10) proves, for sufficiently large $N$,

$$
\left|
\mathcal H_N^0(N^2c^2;q_N)-\mathcal C_N(c;1/2)
\right|
\le\frac{\mathfrak b_N}{1-\mathfrak b_N}
\mathcal A_N(c;1/2).
\tag{34}
$$

Consequently,

$$
\boxed{
\left(\eta_N-\frac{\mathfrak b_N}{1-\mathfrak b_N}\right)
\mathcal A_N(c;1/2)
\le |\mathcal H_N^0(N^2c^2;q_N)|
\le\frac{\mathcal A_N(c;1/2)}{1-\mathfrak b_N}.}
\tag{35}
$$

In particular the complete scalar function is nonzero for all sufficiently large $N$, and

$$
\boxed{
\mathcal H_N^0(N^2c^2;q_N)
=\mathcal C_N(c;1/2)
\left[1+O\!\left(N^8e^{-\Gamma N}\right)\right].}
\tag{36}
$$

This upgrades the prior signed chamber lower bound to a full real-field scalar lower bound. For example, $[-2/\sqrt c,2/\sqrt c]\subset[-1/2,1/2]$ when $c\ge200$. The positive modulus integral is monotone under this inclusion. Equations (9)--(12) of the chamber note therefore yield

$$
\liminf_{N\to\infty}\frac1{N^2}
\log|\mathcal H_N^0(N^2c^2;q_N)|
\ge
S_0(c)+\log\frac{\sin(2/\sqrt c)}{2/\sqrt c},
\tag{37}
$$

with $S_0(c)=2c-\tfrac12\log(2c)-\tfrac34-\log|1-e^{2\pi i/5}|$. This last implication uses only the existing positive Gaussian lower bound and the global signed comparison proved here. It makes no claim about the physical complex ray or the full higher-mode average.
