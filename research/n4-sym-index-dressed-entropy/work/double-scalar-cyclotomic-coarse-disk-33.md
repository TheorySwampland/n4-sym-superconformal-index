# Full cyclotomic normal disk with a coarse physical bound

Date: 2026-10-23. The completed cycle formula bounds the entire pole-cleared cyclotomic current on a full complex normal disk of radius \(c/N\) by \(\exp[C N^2+O(N\log N)]\). The constants can be uniform for every \(2\le d\le N\), every primitive \(d\)-th root, the original central or diffuse binomial filter of degree \(K_N=O(N^2)\), and the actual scalar Laurent weights with \(|k|=O(N^2)\).

The bound retains all original roots, all physical pair factors, and every normal order. Its quadratic constant is coarse, so it is not a higher-wall pressure gap. It supplies a full analytic-disk norm that can be combined with a sharper interior-approach bound by a separate analytic interpolation argument. The exact current and its Fourier action are those of [cyclotomic theta contact](double-scalar-cyclotomic-theta-current.md).

## Common physical annulus

Fix a compact physical parameter set on which

\[
0<p,q<1,\qquad u>1,\qquad pu<1,\qquad qu<p^{2a},
\qquad a\ge1.
\tag{1}
\]

The same statement holds on a sufficiently small fixed complex neighborhood, using the corresponding strict inequalities in modulus. Keep the original scalar balance \(w=pq/(tu)\). Write

\[
t=p^{-a}\lambda,\qquad
\lambda=\omega(1-h)^{1/d},
\qquad \omega^d=1,\quad \operatorname{ord}\omega=d.
\tag{2}
\]

The physical factorization is

\[
\mathfrak K(z;t,u)=U(z,\lambda)Q_\lambda(z),
\qquad
Q_\lambda(z)=
\frac{(1-z)(1-z^{-1})}
{(1-\lambda z)(1-\lambda/z)}.
\tag{3}
\]

There are fixed \(\rho>0\) and \(\eta>0\), independent of \(d,N,\omega\), for which \(U\) is holomorphic and uniformly bounded on

\[
|\log|z||\le4\rho,\qquad |\log|\lambda||\le\eta.
\tag{4}
\]

Here the angular coordinate of \(\lambda\) ranges over the entire unit circle. To see the common annulus, the two forced poles at \(z=\lambda^{\pm1}\) have already been removed by (3). The other poles of \(\Gamma(tz)\) have radial locations \(p^{a-j}q^{-l}\), with the forced pair \(j=a,l=0\) excluded. Those with \(l=0\) differ from one by at least one power of \(p\); those with \(l\ge1\) stay uniformly outside because \(q<p^{2a}/u\). The corresponding inverse-ratio factors give the reciprocal separation. The nearest \(\Gamma(uz)\) layers have radii \(1/u<1\) and \(1/(pu)>1\). The remaining gamma zeros and poles are separated by the same strict radial inequalities. Shrinking \(\rho,\eta\) makes these separations uniform on the compact parameter set.

The Cartan factor \(\mathfrak c(\lambda)=\kappa\Gamma(p^{-a}\lambda)\Gamma(u)/\Gamma(p^{-a}\lambda u)\) has its forced pole at \(\lambda=1\). Its regular combination

\[
\widetilde{\mathfrak c}(\lambda)
=(1-\lambda)\mathfrak c(\lambda)
\tag{5}
\]

is uniformly bounded on the same \(\lambda\)-annulus after reducing \(\eta\). Keeping this cancellation is useful when primitive roots approach one as \(d\) grows.

## Exact source and cycle formula

Let \(B_N\) be one or either original binomial filter with fixed threshold and degree \(K_N\). Define the complete regular source

\[
\widetilde F_N(Z;h)=
\widetilde{\mathfrak c}(\lambda(h))^N
\prod_{i<j}U(z_i/z_j,\lambda(h))\,B_N(Z).
\tag{6}
\]

No reduced-rank source is used. Put \(m=\lfloor N/d\rfloor\) and

\[
J_N[B](h)=h^m\mathcal I_N^{\rm cl}(h;B).
\]

For a permutation \(\sigma\), let \(k_\sigma\) be its number of cycles with length divisible by \(d\). Since \(k_\sigma\le m\), the completed current is exactly

\[
\begin{aligned}
J_N[B](h)
={}&\frac{\lambda(h)^{-\binom N2}}{N!}
\sum_{\sigma\in S_N}\operatorname{sgn}(\sigma)\,
h^{m-k_\sigma}\\
&\times
\prod_{\substack{C\in\sigma\\d\mid |C|}}
\frac1{[|C|/d]_{1-h}}
\prod_{\substack{C\in\sigma\\d\nmid |C|}}
\frac1{1-\omega^{|C|}(1-h)^{|C|/d}}\,
\left\langle\prod_{C\in\sigma}\mathcal P_C(h),
\widetilde F_N(h)\right\rangle .
\end{aligned}
\tag{7}
\]

On a cycle-balanced Fourier monomial with exponent vector \(\alpha\), the normalized cycle product acts by \(\lambda^{L_\sigma(\alpha)}\), where

\[
0\le L_\sigma(\alpha)
\le\frac N2\|\alpha\|_1.
\tag{8}
\]

Unbalanced monomials have zero pairing. Formula (7) has already canceled all forced normal poles. It is not a pointwise estimate of the original singular root kernel.

## A uniform normal radius

Choose a sufficiently small constant \(c>0\), depending on the common source annulus but not on \(d,N,\omega\), and set

\[
R_N=\frac cN.
\tag{9}
\]

For \(|h|\le R_N\), equation (8) gives

\[
|\lambda^{L_\sigma(\alpha)}|
\le \exp\!\left[\frac{N|h|}{d}\|\alpha\|_1\right]
\le e^{\rho\|\alpha\|_1}
\tag{10}
\]

after decreasing \(c\). Thus every normalized cycle product has norm at most one against the angular Wiener norm

\[
\|F\|_\rho
=\sum_{\alpha\in\mathbb Z^N}
|\widehat F_\alpha|e^{\rho\|\alpha\|_1}.
\]

The full root-of-unity denominator gap has a uniform elementary bound:

\[
\min_{\substack{1\le l\le N\\d\nmid l}}
|1-\omega^l|
\ge2\sin(\pi/d)\ge\frac4d.
\tag{11}
\]

Since

\[
|(1-h)^{l/d}-1|
\le C\frac ld|h|
\le\frac{Cc}{d},
\]

the nonresonant denominator in (7) has modulus at least \(2/d\) for small fixed \(c\). For a resonant cycle of length \(ds\),

\[
|[s]_{1-h}|\ge s/2,
\qquad
|[s]_{1-h}^{-1}|\le2.
\tag{12}
\]

The entire product of these regular denominators is consequently at most \((Cd)^N\). Also \(|h^{m-k_\sigma}|\le1\), and

\[
|\lambda|^{-\binom N2}
\le\exp[C N^2|h|/d]
\le e^{CN/d}.
\tag{13}
\]

All bounds hold on the full complex disk, including its portion outside the original \(|\lambda|<1\) approach sector. Analytic continuation there is fixed by (7).

## Full physical source norm and original filter

On the root tube \(|\log|z_i||\le2\rho\), each ratio lies in (4), so the regular pair source contributes at most \(e^{CN^2}\), and the Cartan factor at most \(e^{CN}\).

For the original statistic

\[
Q_N(Z)=1-\frac{p_1(Z)p_{-1}(Z)}{N^2},
\]

the same tube gives \(|1-Q_N|\le e^{4\rho}\) and

\[
|Q_N|+|1-Q_N|\le1+2e^{4\rho}.
\tag{14}
\]

Each binomial filter is a subsum of the full binomial expansion. Its absolute value is therefore at most

\[
(|Q_N|+|1-Q_N|)^{K_N}\le e^{C_\rho K_N}.
\tag{15}
\]

The original threshold, degree, and rank normalization are unchanged. Fourier coefficient extraction from the larger \(2\rho\)-tube gives

\[
\|\widetilde F_N(h)\|_\rho
\le
\left(\frac{1+e^{-\rho}}{1-e^{-\rho}}\right)^N
\sup_{|\log|z_i||\le2\rho}|\widetilde F_N(Z;h)|
\le \exp[C(N^2+K_N)+CN].
\tag{16}
\]

Equations (7), (10)–(13), and (16) now prove

\[
\boxed{
\sup_{|h|\le R_N}|J_N[B](h)|
\le
\exp\!\left[C(N^2+K_N)+N\log d+CN\right].
}
\tag{17}
\]

The \(N!\) in the current cancels the crude permutation count exactly. In particular, for \(K_N\le C_*N^2\) and \(2\le d\le N\), the right side is \(\exp[C' N^2+O(N\log N)]\), with constants uniform in \(d,\omega,N\).

## Scalar Laurent weight

For an actual scalar charge \(k\), the logarithmic residue is

\[
R_N[B](k)
=-\frac{t_0^{-k}}d
[h^{m-1}]J_N[B](h)(1-h)^{-k/d-1},
\qquad t_0=p^{-a}\omega.
\tag{18}
\]

If \(|k|\le C_1N^2\), then on the full disk (9),

\[
|(1-h)^{-k/d-1}|
\le \exp[C(|k|/d+1)R_N]
\le e^{CN/d+C}.
\tag{19}
\]

Thus the same coarse full-disk bound applies with the entire original Laurent and logarithmic-Jacobian factor included. Direct Cauchy extraction gives the coarse residue bound

\[
|R_N[B](k)|
\le |t_0|^{-k}
\exp[C'N^2+O(N\log N)].
\tag{20}
\]

The useful conclusion for a sharper argument is (17), with (19), rather than the coarse rate in (20). A sharp approach-sector estimate can now be compared to a full analytic norm without omitting any macroscopic normal order, changing the physical source, or introducing a new filter.
