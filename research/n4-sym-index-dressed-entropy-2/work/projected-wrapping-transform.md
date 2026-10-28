# Stable transform for the projected wrapping sum

Date: 2026-10-28. Status: exact norm comparison and a signed upper-bound reduction; the original fixed-rank local entropy remains unresolved. The derivation awaits independent review.

The complete projected wrapping sum has two useful stable transforms. First, its scalar length moments and complete Newton kernels have the same vector quadratic pressure on the legal scalar regulator, uniformly in every scalar phase. Second, the exact rank convolution and its inverse have subquadratic operator norms after cumulative scalar localization and arbitrary transverse Gaussian localization. The second statement is a coefficient bound in the original chamber, and supplies a valid upper bound for the original fixed-rank local norm. It does not replace that local norm by a cumulative one in a lower-bound argument.

## Setting

The unit [entry](../ENTRY.md) was reread in full for this continuation. Use the authoritative [original index](../input/81-n4-sym-index-dressed-entropy.md), with \(n=N^2\), independent fugacities \((x,u,v,p)\), and \(q=xuv/p\). Keep

\[
 f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,\qquad
 G=\sum_{m\ge1}\frac{g_m}{m}.
\]

Let \(B_\ell=e^{-G}\sum_{\ell(\lambda)=\ell}a_\lambda\) be the complete signed Newton kernel. Its definition retains the full physical \(h_m\) and the original SU singlet factor. The [assembly theorem](giant-graviton-assembly.md) proves

\[
 I_r=(1-x)\sum_{\ell=0}^{r}\frac{B_\ell}{(x;x)_{r-\ell}},
 \qquad r\ge0,
 \tag{1}
\]

where \(I_r\) is the specified SU index for \(r\ge2\), \(I_1=1\), and \(I_0=(1-x)e^{-G}\) is an algebraic convention. The same identity holds coefficientwise with insertion markers, including the marker once per source occurrence, and with any complete marked source before its physical specialization.

The exact projected wrapping sum at original rank \(r\) is simply another expression for the right side of (1). The estimates below are therefore for its complete signed sum, rather than for the original unprojected brane contributions.

Every \(B_\ell\), \(I_r\), and \(I_r/(1-x)\) has nonnegative scalar support in the original coefficient chamber. No coefficient positivity is assumed.

## Uniform moment inversion

At a fixed original rank \(N\), put

\[
 M_{N,k}(x,u,v,p)=\sum_{d=0}^{N}x^{kd}B_{N-d}(x,u,v,p),
 \qquad 0\le k\le N.
 \tag{2}
\]

The projected wrapping contribution is

\[
 \widetilde{\mathcal G}_{N,k}
 =\frac{(-1)^kx^{k(k+1)/2}}
 {(x^2;x)_\infty(x;x)_k}M_{N,k}.
 \tag{3}
\]

Equation (2) evaluates the polynomial
\(F_N(z)=\sum_{d=0}^{N}B_{N-d}z^d\) at \(z=x^k\). For \(0<|x|<1\), these \(N+1\) nodes are distinct, so ordinary Lagrange interpolation gives

\[
 F_N(z)=\sum_{k=0}^{N}M_{N,k}
 \prod_{\substack{0\le j\le N\\j\ne k}}
 \frac{z-x^j}{x^k-x^j}.
 \tag{4}
\]

This is an exact full-source inverse, with no rank or source truncation beyond the original projector.

Fix \(\tau>0\), and use the legal regulator

\[
 |x|=\rho_N=e^{-\tau/n}.
\]

For all sufficiently large \(N\), all scalar phases, and every \(k\),

\[
 \prod_{j\ne k}|x^k-x^j|
 \ge e^{-2\tau}\left(\frac{\tau}{n}\right)^N
 k!(N-k)!.
 \tag{5}
\]

Indeed,

\[
 |x^k-x^j|\ge
 \rho_N^{\min(k,j)}(1-\rho_N^{|k-j|}),
 \qquad
 1-e^{-y}\ge ye^{-y}.
\]

The sum of all radial exponents from these two estimates is
\[
 \sum_{j\ne k}\min(k,j)+\sum_{j\ne k}|k-j|
 =\sum_{j\ne k}\max(k,j)\le N^2,
\]
so \(e^{-\tau}\) would already suffice; (5) leaves a harmless larger constant.

The numerator of each Lagrange polynomial has coefficient \(\ell^1\) norm at most \(2^N\). Consequently, with the vector maximum norm,

\[
 \max_k|M_{N,k}|\le(N+1)\max_{\ell\le N}|B_\ell|,
\]
\[
 \boxed{
 \max_{\ell\le N}|B_\ell|
 \le (N+1)2^Ne^{2\tau}
       \left(\frac{n}{\tau}\right)^N
       \max_k|M_{N,k}|.}
 \tag{6}
\]

Both comparison constants have logarithm \(O_\tau(N\log(N+1))=o(n)\). These pointwise inequalities are uniform in the independent transverse phases and also hold after integrating any nonnegative transverse or scalar weight. In particular, the two finite vectors have the same added-one quadratic pressure in a full legal-torus \(L^2\) norm.

This is not a local coefficient comparison: the multiplier \(x^{kd}\) in (2) shifts scalar charge by as much as \(N^2\). Also, (6) compares vectors; it gives no lower bound for the particular signed linear combination in (1). The next comparison instead works directly with coefficients and states its localization precisely.

## Cumulative scalar localization

Let \(\gamma=(b,c,d)\) denote the three transverse charges. Fix \(A\ge0\), \(\kappa>0\), and an arbitrary nonnegative transverse weight \(\omega_N(\gamma)\). For a scalar-nonnegative array \(F\), set

\[
 \|F\|_{A,\kappa;\omega}^2
 =\sum_{a\ge0}\sum_{\gamma}
 |F(a,\gamma)|^2\omega_N(\gamma)^2
 \exp\left[-\frac{2\kappa}{n}(a-A)_+^2\right].
 \tag{7}
\]

The scalar weight equals one below \(A\) and decays as a Gaussian above \(A\). Examples of \(\omega_N\) include a transverse window indicator or the exact transverse localization

\[
 \omega_N(\gamma)=
 \exp\left[-\frac{\kappa}{n}
 |\gamma-n\alpha_\perp|_2^2\right].
 \tag{8}
\]

For the actual index family with \(r\le N\), (7) with (8) is finite. The original legal-torus coefficient bound gives exponential growth at most linear in all charges, which the Gaussian tails control. The finite inverse in the next section then proves finiteness for every \(B_\ell\), without an independent assumption on its coefficients.

Let \(S_mF\) shift scalar charge up by \(m\). Nonnegative scalar support implies

\[
 \boxed{
 \|S_mF\|_{A,\kappa;\omega}
 \le e^{-\kappa(m-A)_+^2/n}\|F\|_{A,\kappa;\omega}.}
 \tag{9}
\]

For \(a\ge0\), the difference
\[
 (a+m-A)_+^2-(a-A)_+^2
 \ge(m-A)_+^2
\]
proves (9). The argument leaves the transverse weight untouched.

Write \(p(m)\) for the ordinary partition number. Every coefficient of
\((x;x)_j^{-1}\) is at most \(p(m)\). The same bound holds for the absolute coefficients of
\[
 \frac{(-1)^jx^{j(j-1)/2}}{(x;x)_j}.
\]
Thus either scalar multiplier has norm at most

\[
 C_{n,A,\kappa}:=
 \sum_{m\ge0}p(m)e^{-\kappa(m-A)_+^2/n}.
 \tag{10}
\]

For integer \(A\ge0\), the elementary partition estimate
\(\log p(m)\le3\sqrt{m+1}\), proved in the [boundary-resummation note](giant-graviton-resummation-detail.md), gives

\[
 \boxed{
 \log C_{n,A,\kappa}
 \le3\sqrt{A+1}+c_\kappa n^{1/3}
 +\log\left(A+2+\sqrt{\frac{2\pi n}{\kappa}}\right),}
 \tag{11}
\]
\[
 c_\kappa=\frac94\left(\frac3{2\kappa}\right)^{1/3}.
\]

To see this, for \(m=A+s>A\), use
\(\sqrt{A+s+1}\le\sqrt{A+1}+\sqrt{s}\) and
\[
 3\sqrt{s}-\frac{\kappa s^2}{2n}
 \le c_\kappa n^{1/3}.
\]
The remaining sum is bounded by a Gaussian lattice sum. The terms \(m\le A\) cost at most \((A+1)e^{3\sqrt{A+1}}\). A noninteger \(A\) may be replaced by \(\lceil A\rceil\).

For \(A\le C_0n\) and \(\kappa\ge\kappa_0>0\), (11) is \(O_{C_0,\kappa_0}(N+\log(N+1))\), uniformly in every transverse weight.

## Invertible coefficient transform

Put \(\mathcal A_r=I_r/(1-x)\). Euler's scalar generating identities turn (1) into an exactly invertible triangular convolution:

\[
 \mathcal A_r=\sum_{\ell=0}^{r}
 \frac{B_\ell}{(x;x)_{r-\ell}},
\]
\[
 \boxed{
 B_r=\sum_{j=0}^{r}
 \frac{(-1)^jx^{j(j-1)/2}}{(x;x)_j}\,
 \mathcal A_{r-j}.}
 \tag{12}
\]

For example, multiply the two rank generating series by
\[
 \sum_{j\ge0}\frac{z^j}{(x;x)_j}
 =\frac1{(z;x)_\infty},
 \qquad
 \sum_{j\ge0}\frac{(-1)^jx^{j(j-1)/2}z^j}{(x;x)_j}
 =(z;x)_\infty.
\]
This is a formal rank identity; no convergence of a grand rank sum is assumed.

Give a finite rank vector the norm
\[
 \|\boldsymbol F\|_{A,\kappa;\omega}
 =\left(\sum_{r=0}^{N}\|F_r\|_{A,\kappa;\omega}^2\right)^{1/2}.
\]
Minkowski's inequality, (10), and the finite rank convolution yield

\[
 \boxed{
 \|\boldsymbol{\mathcal A}\|_{A,\kappa;\omega}
 \le (N+1)C_{n,A,\kappa}
       \|\boldsymbol B\|_{A,\kappa;\omega},
 \qquad
 \|\boldsymbol B\|_{A,\kappa;\omega}
 \le (N+1)C_{n,A,\kappa}
       \|\boldsymbol{\mathcal A}\|_{A,\kappa;\omega}.}
 \tag{13}
\]

The SU factor remains harmless in this same norm. Multiplication by \(1-x\) has norm at most two, while multiplication by \((1-x)^{-1}\) has norm at most

\[
 C^{(0)}_{n,A,\kappa}
 :=\sum_{m\ge0}e^{-\kappa(m-A)_+^2/n}
 \le A+2+\sqrt{\pi n/\kappa}.
 \tag{14}
\]

It follows that the complete projected index vector and the complete Newton vector have exactly equal upper and lower added-one quadratic pressures:

\[
 \boxed{
 \limsup_N\frac1n\log(1+\|\boldsymbol I\|_{A_N,\kappa_N;\omega_N})
 =\limsup_N\frac1n\log(1+\|\boldsymbol B\|_{A_N,\kappa_N;\omega_N}),}
 \tag{15}
\]

and likewise with \(\liminf\), whenever \(A_N\le C_0n\) and \(\kappa_N\ge\kappa_0>0\). The transverse weights may depend arbitrarily on \(N\); the only requirement is that the displayed norms are defined. All rank limits remain through all integers.

This comparison retains signs within every coefficient and within every complete \(B_\ell\). Absolute values are introduced only when bounding the norm of a scalar linear operator. Its inverse is estimated explicitly, so (15) is an equality of exponential envelopes, not merely an upper bound on one auxiliary quantity.

The same proof with a scalar cutoff indicator in place of the Gaussian tail gives a simpler prefix version: on \(0\le a\le A\), every scalar convolution factor has coefficient \(\ell^1\) norm at most \((A+1)p(A)\). Thus the complete rank-prefix/scalar-prefix coefficient norms of \(\boldsymbol I\) and \(\boldsymbol B\) also differ by at most \(\exp[O(N)]\), with arbitrary transverse windows retained.

## Consequence for the original local norm

Take \(A_N=n\alpha_1\ge0\), and choose (8). The full four-charge Gaussian norm of the original index satisfies

\[
 \|I_N\|^{\mathrm{four}}_{\kappa,\alpha}
 \le\|I_N\|_{A_N,\kappa;\omega_N}
 \le 2(N+1)C_{n,A_N,\kappa}
       \|\boldsymbol B\|_{A_N,\kappa;\omega_N}.
 \tag{16}
\]

The first inequality follows because
\((a-A_N)^2\ge(a-A_N)_+^2\); the second is the exact scalar convolution bound. This is a valid upper estimate for the actual signed coefficient norm at the desired rank and four charges. By the [four-charge localization theorem](four-charge-localization.md), any strict upper bound below the proposed gravitational entropy for the right side of (16) would therefore give a counterexample at that target.

For a complete Newton selection \(\Lambda_N\), including only macroscopic lengths, the same fixed-rank bound holds with \(\boldsymbol B\) restricted to that selection. A marked source selection can likewise be made before applying the scalar convolution estimate. One may therefore apply the upper bound to an already selected rank/source remainder and add the unit's established negligible error only on the original local-norm side. No new cumulative-error estimate is needed for that use. The inverse statement (15), however, uses the full triangular rank vector and is not asserted for arbitrary selections.

## Remaining concentration requirement

The norm in (15) allows every rank \(r\le N\) and every scalar charge below \(A_N\). It can therefore detect an exponential coefficient at a smaller rank or lower scalar charge. Those possibilities are not removed by the subquadratic condition number. In particular, (15) is not a lower bound for the original fixed-rank, fixed-center Gaussian norm.

The projected wrapping formulation now has a precise constructive alternative to estimating an unprojected brane tail: bound the complete Newton vector in (16), or establish rank and scalar concentration sufficient to use (15) as a lower-bound transfer. The same complete source and SU factor appear throughout. No asymptotic value at the gravitational benchmark, new interior equality region, or counterexample is claimed here, and no numerical experiment was used.
