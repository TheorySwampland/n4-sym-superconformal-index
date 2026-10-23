# Phase-dependent seam correction in maximum norm

Date: 2026-10-23. The endpoint acoustic correction extends to every fixed lattice phase away from a seam particle. A non-midpoint phase has a nonzero zero-frequency defect and therefore requires a logarithmically growing correction, rather than the bounded odd profile of the midpoint lattice. This growth is mild enough to preserve the particle guard and to permit a slowly growing cutoff.

Combining the phase-dependent correction with the uniform endpoint quadrature bound gives a maximum-norm statement: the singular cotangent quadrature defect of the corrected quantile array tends to zero uniformly over all particles. This is the acoustic part of the force. The color-dependent optical force still requires its separate joined-cell correction. A stage-dependent offset makes the phase catalog finite and avoids particles exactly on a seam at every integer rank. The new deductions await separate independent review.

The inputs are [the endpoint defect and midpoint inverse](finite-beta-endpoint-quadrature-inner-correction-35.md), [the all-seam particle guard](finite-beta-seam-clearance-optical-scale-35.md), and [the uniform endpoint quadrature estimate](finite-beta-uniform-seam-quadrature-36.md). The entire physical source remains at $\delta_N=\beta/N^2$.

## Integer rank and phase

Fix a stage $M\ge4$. Replace the midpoint offset by

$$
\alpha_M=\frac1{2M},
\qquad
u_j=\frac{j+\alpha_M}{N},
\qquad0\le j<N.
\tag{1}
$$

This changes the mass grid by $O(N^{-1})$. All transport and smooth quadrature estimates of the bulk construction retain their order, and the final common trace subtraction remains available.

At the seam $u=p/M$, write

$$
a=j+\alpha_M-\frac{Np}{M},
\qquad K=\frac NM.
$$

The local parameter is $t=a/K$, and the signed labels lie on $\mathbb Z+\nu_p$, where

$$
\boxed{
\nu_p=\left(\frac{1-2Np}{2M}\right)\bmod1
\in\left\{\frac1{2M},\frac3{2M},\ldots,\frac{2M-1}{2M}\right\}.
}
\tag{2}
$$

Thus there are at most $M$ phases at a fixed stage, and
$\operatorname{dist}(\nu_p,\mathbb Z)\ge1/(2M)$. No particle is exactly at an endpoint, even when $M\nmid N$. The number $K$ in the local asymptotics may be real; a global divisibility assumption is unnecessary.

## Universal defect at a general phase

Let $0<\nu<1$, let $a\in\mathbb Z+\nu$, and put $g(s)=s\log|s|$, with $g(0)=0$. Define

$$
H_\nu(a)=
\sum_{\substack{b\in\mathbb Z+\nu\\b\ne a}}
\frac{g(a)-g(b)}{(a-b)^2}
+\frac{\pi^2}{2}\operatorname{sgn}(a).
\tag{3}
$$

Pairing $b=a+n$ and $b=a-n$ makes the series absolutely convergent. Changing to symmetric tails about zero gives the same limit. The continuum integral is unchanged from the midpoint calculation:

$$
\operatorname{PV}\int_{\mathbb R}
\frac{g(a)-g(s)}{(a-s)^2}\,ds
=-\frac{\pi^2}{2}\operatorname{sgn}(a).
$$

Consequently the logarithmic endpoint expansion of the actual coarse contour gives, for every fixed nonzero signed label,

$$
\boxed{
\Delta_{N,p}(a)+\frac2{C_{M,N}}H_{\nu_p}(a)\longrightarrow0,
\qquad C_{M,N}=-\frac{i\pi}{\gamma_{M,N}}.
}
\tag{4}
$$

Here $\Delta_{N,p}$ is the full cotangent sum-minus-coarse-integral defect at seam $p$, normalized by $N$. At integer $K$ and midpoint phase this is the quantity in the previous endpoint note. For arbitrary $N$, only a fixed neighborhood of this seam contributes to the singular limit. The other stage intervals are a fixed distance from this folded position and have ordinary $O_M(N^{-1})$ quadrature error. The local spacing remains $1/K$, so the same regularized-kernel proof gives (4). All statements are uniform over the finite phase catalog (2) and over the original regulators at fixed stage.

## Fourier description

Use the phase transform

$$
\widehat f(\theta)=\sum_{a\in\mathbb Z+\nu}f(a)e^{-ia\theta},
\qquad -\pi<\theta<\pi,
$$

and the lattice operator

$$
(\mathcal Lh)(a)=\sum_{b\ne a}\frac{h(a)-h(b)}{(a-b)^2},
\qquad
\ell(\theta)=\pi|\theta|-\frac{\theta^2}{2}.
\tag{5}
$$

Away from zero define the convergent alias series

$$
G_\nu(\theta)=i\pi\sum_{n\in\mathbb Z}
e^{2\pi in\nu}
\frac{\operatorname{sgn}(\theta+2\pi n)}{(\theta+2\pi n)^2}.
\tag{6}
$$

The Fourier description of (3) is

$$
\boxed{
\widehat H_\nu(\theta)
=\ell(\theta)G_\nu(\theta)
-\frac{i\pi^2e^{i(1/2-\nu)\theta}}{2\sin(\theta/2)}.
}
\tag{7}
$$

The derivation is the same regularized sampling argument used for the midpoint lattice, with alias factor $e^{2\pi in\nu}$. The continuous transform of $g$ away from zero is $i\pi\operatorname{sgn}\theta/\theta^2$. The sampled sign function now has the exact Abel boundary value

$$
\sum_{a\in\mathbb Z+\nu}\operatorname{sgn}(a)e^{-ia\theta}
=-\frac{i e^{i(1/2-\nu)\theta}}{\sin(\theta/2)}.
\tag{8}
$$

These two identities give (7). Equivalently, regularize the real-space paired sum in (3) and then remove the regularization. The discrete-minus-continuous difference removes the affine ambiguity in the transform of $g$.

Put $d_\nu=1/2-\nu$. At zero, the leading singular terms cancel and leave

$$
\boxed{
\widehat H_\nu(\theta)
=\pi^2d_\nu-\frac{i\pi}{2}\operatorname{sgn}\theta
+O_\nu(|\theta|).
}
\tag{9}
$$

In particular, the zero-frequency defect is nonzero unless $\nu=1/2$. The midpoint bounded-odd inverse cannot be transferred unchanged to another phase.

The jump in (9), together with smooth quasiperiodic boundary matching at $\pm\pi$, also gives

$$
H_\nu(a)=\frac1{2a}+O_\nu(|a|^{-2}),
\qquad
|H_\nu(a)|\le\frac{C_\nu}{1+|a|}.
\tag{10}
$$

For the bound, integrate the Fourier formula piecewise by parts. The only order-$a^{-1}$ contribution is the jump at zero; the remaining piecewise derivative has bounded variation. The phase catalog is finite, so all $C_\nu$ may be replaced by one stage constant.

## Logarithmic phase inverse

Choose one anchor $a_0\in\mathbb Z+\nu$. The integral

$$
\boxed{
h_\nu(a)=\frac1{2\pi}\int_{-\pi}^{\pi}
\bigl(e^{ia\theta}-e^{ia_0\theta}\bigr)
\left[-\frac{\widehat H_\nu(\theta)}{\ell(\theta)}\right]d\theta
}
\tag{11}
$$

is convergent as an ordinary improper integral. In fact

$$
-\frac{\widehat H_\nu(\theta)}{\ell(\theta)}
=-\frac{\pi d_\nu}{|\theta|}
+\frac{i}{2\theta}+O_\nu(1),
\tag{12}
$$

and the anchored exponential difference cancels both singularities. The conjugation symmetry makes $h_\nu$ real. It satisfies

$$
\boxed{
\mathcal Lh_\nu=-H_\nu,
\qquad
h_\nu(a_0)=0,
\qquad
|h_\nu(a)|\le C_\nu\log(2+|a|),
\qquad
\|\Delta h_\nu\|_\infty<\infty.
}
\tag{13}
$$

To justify the force identity, substitute (11) into (5). The sum of the absolute exponential differences divided by $n^2$ is $O(|\theta|\log(2/|\theta|))$. Multiplication by the $O(|\theta|^{-1})$ integrand in (12) is integrable, so Fubini applies. The multiplier is exactly $\ell$, leaving the Fourier coefficient $-H_\nu(a)$. The lattice force is absolutely convergent because $h_\nu$ grows only logarithmically.

Separating the two singular terms in (12) gives the more precise asymptotic

$$
\boxed{
h_\nu(a)
=\left(\frac12-\nu\right)\log|a|
-\frac14\operatorname{sgn}(a)+c_\nu+o(1).
}
\tag{14}
$$

The constant depends on the anchor. The logarithm follows from the cosine integral of $1/|\theta|$, and the quarter-shift from the sine integral of $i/(2\theta)$. The remaining integrand is integrable, so its oscillatory part tends to zero. At $\nu=1/2$, (14) recovers the bounded midpoint inverse up to an irrelevant constant.

## Uniform quadrature away from the first label

The uniform endpoint quadrature estimate has the following form. For a target at signed mass distance $t=a/K$ from a seam, subtract the exact singular parameter kernel:

$$
R_t(s)=2\pi\cot\pi(Y(t)-Y(s))
-\frac{2\pi}{Y'(t)}\cot\pi(t-s).
\tag{15}
$$

The pole is removable, and the endpoint logarithmic normal form implies

$$
|R_t(t)|+\operatorname{TV}_s(R_t)\le\frac{C_M}{|t|}
\tag{16}
$$

in a fixed seam neighborhood. The cancellation must be retained before differentiating: writing $\psi(s)=s/Y(s)$ gives
$\rho(Y(s))-\psi(s)=O_M(1)$ and $|s\psi'(s)|\le C_M$. Near $s=t$ these cancel the two poles; for $|s|>2|t|$ they give the integrable derivative bound $C_M[1+\log(|s|/|t|)]/s^2$. The regions $|s|<|t|/2$ and $s\asymp t$ contribute the same $O_M(|t|^{-1})$ total variation. The compact remaining region is easier.

Translated uniform quadrature has error at most its mesh times total variation. Its parameter cotangent sum and principal-value integral both vanish, for every grid phase. Including the omitted diagonal value therefore proves

$$
\boxed{
|\Delta_{N,p}(a)|\le\frac{C_M}{1+|a|}
}
\tag{17}
$$

for all sampled targets in that fixed seam neighborhood, with a stage constant enlarged for the finite smallest labels in (2). Off these neighborhoods, ordinary regularized quadrature gives $O_M(N^{-1})$. Thus the uncorrected defect is already small uniformly at every growing distance from a seam. The singular continuum force itself need not be small; (17) concerns its discretization error.

## Maximum-norm acoustic correction

Let $\chi$ be a fixed smooth even cutoff equal to one on $[-1,1]$ and zero outside $[-2,2]$. At every seam use its own phase profile from (11). For a cutoff radius $R$, define the physical displacement

$$
\delta r_{p,a}^{\mathrm{ac}}
=d_{N,M}\,h_{\nu_p}(a)\chi(a/R),
\qquad
d_{N,M}=\frac{Ns_{N,M}^2}{C_{M,N}},
\qquad
s_{N,M}=\frac1{N\rho(Y(1/(2K)))}.
\tag{18}
$$

The reference $1/(2K)$ need not be a sampled point. It merely fixes the common scale. As in the previous seam construction,

$$
s_{N,M}\sim\frac{C_{M,N}}{N\Lambda_K},
\qquad
d_{N,M}\sim\frac{C_{M,N}}{N\Lambda_K^2},
\qquad
\Lambda_K=\log K+\log\log K+O_M(1).
\tag{19}
$$

Let $\mathcal C_i$ be the coarse cotangent principal value at the original quantile position. There is an error $e_{N,M}(R)\to0$ for every fixed $R$, uniform over all integer-rank phases in (2), such that the nonlinear displaced cotangent sums obey

$$
\boxed{
\max_i\left|
\frac{2\pi}{N}\sum_{j\ne i}
\cot\pi(r_i^{\mathrm{ac}}-r_j^{\mathrm{ac}})
-\mathcal C_i
\right|
\le e_{N,M}(R)
+C_M\frac{\log^2(2+R)}R.
}
\tag{20}
$$

The positions may be given arbitrary integer lift colors and recentered to trace zero; the cotangent expression is unchanged. The complete smooth force changes by at most $O_M(\|\delta r^{\mathrm{ac}}\|_\infty)$, retaining every physical source mode.

Here is the maximum-norm argument. Inside $|a|\le R/2$, the fixed-label limit (4), the scaled lattice derivative, and (13) cancel the defect. Omitting the tail of $h_\nu$ costs at most $C_M\log(2+R)/R$, uniformly in these labels. For fixed $R$ there are finitely many labels and phases, so the finite-particle error tends to zero uniformly.

On $R/2\le|a|\le4R$, (17) is $O_M(R^{-1})$. The limiting force of the cutoff profile is bounded by

$$
\left|\mathcal L(\chi_Rh_\nu)(a)\right|
\le\frac{C_M\log^2(2+R)}R.
\tag{21}
$$

Indeed, $\chi_R\mathcal Lh_\nu=-\chi_RH_\nu=O_M(R^{-1})$, while the commutator is bounded by the Lipschitz constant $O(R^{-1})$ of $\chi_R$, the logarithmic size of $h_\nu$, and the harmonic sum of the nearby $1/|a-b|$ terms. The remaining tail is $O_M(\log R/R)$. Again, the finite set of scaled coefficients converges uniformly at fixed $R$.

For $|a|>4R$, the correction is supported at distance comparable with $|a|$ and has total size $O_M(R\log R)$ in scaled units. The all-seam gap bound therefore gives a force change at most $C_M R\log(2+R)/a^2$. Together with (17), this is uniformly $O_M(\log(2+R)/R)$ outside the annulus. Contributions from other seams have the same tail bound or ordinary compact separation.

Finally, the cotangent Taylor remainder is small uniformly over the finite inner and annular sets at each fixed $R$. It is protected by the original divisor guard. Its contribution, the finite-rank coefficient convergence, and the ordinary compact-region quadrature errors are included in $e_{N,M}(R)$. These estimates prove (20) for the actual nonlinear sum.

Choose an increasing integer function $R_N\to\infty$ sufficiently slowly that

$$
R_N\le(\log N)^{1/4},
\qquad
e_{N,M}(R_N)\le\frac1{R_N}.
\tag{22}
$$

This is possible because $e_{N,M}(R)\to0$ at every fixed $R$. Then (20) tends to zero in maximum norm. The displacement has the quantitative size

$$
\boxed{
\|\delta r^{\mathrm{ac}}\|_\infty
\le\frac{C_M\log(2+R_N)}{N(\log N)^2}.
}
\tag{23}
$$

It is $o(1/[N(1+M^{-1}\log N)])$, so the previously established all-translate vector guard survives after decreasing its constant. The additional common trace shift leaves all pair forces unchanged.

The same construction applies when the coarse contour has a fixed sufficiently small interior detour that leaves its endpoint model unchanged. Only the compact-region constants and the error $e_{N,M}$ change.

## Geometry for a local inverse

For every fixed $B$, the endpoint expansion is uniform on the finite phase catalog and on $|a|,|b|\le BR_N$, provided $R_N\le(\log N)^{1/4}$. It gives

$$
\frac{r_a^0-r_b^0\pmod{\mathbb Z}}{s_{N,M}(a-b)}
=1+O_M\!\left(\frac{\log(2+R_N)}{\log N}\right).
\tag{24}
$$

On one side of the seam this follows by differentiating the logarithmic inverse expansion; on opposite sides, add the two endpoint increments. The smallest nonzero label is bounded below by $1/(2M)$, so no derivative through the singular parameter value is used. The correction (23), divided by the smallest local gap, has the same order. Thus the corrected chords in this window share the limiting tangent phase with error

$$
\eta_N=O_M\!\left(\frac{\log(2+R_N)}{\log N}\right),
\qquad \eta_N^2R_N\longrightarrow0.
\tag{25}
$$

An optical correction of size $O_M(\log R_N/[N(\log N)^2])$, including the infinite joined-word correction, preserves (24)–(25). These are geometric inputs for a phase-rotated seam inverse. They do not assert a global Hermitian coercivity bound on the complex contour.

## Optical combination

Equation (20) closes the acoustic quadrature defect in maximum norm at every integer rank. The actual full force still contains the individual optical term $(x_p-e_i)[2\pi i+\omega(Y_i)]$. The separate optical join must be compared with the outer periodic cell family and blended across the cutoff. Its logarithmic tail has the same permissible displacement scale as (23), but its force cancellation is a separate equation.

The [growing optical match](finite-beta-growing-seam-optical-matching-36.md) now supplies that separate blending estimate. The [complete maximum-force construction](finite-beta-all-rank-max-force-matching-36.md) combines it with (20) and the outer estimate, obtaining vanishing complete maximum force at every integer rank after slow stage growth. Exact stationarity and the full global inverse remain additional tasks.
