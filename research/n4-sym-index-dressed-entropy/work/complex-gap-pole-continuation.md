# Pole subtraction for the complex gap

Date: 2026-10-20. Analytic integration of the low matter poles gives a convergent numerical implementation of the full straight-gap moment operator for \(\operatorname{Re}a>0\), including the region beyond \(|\operatorname{Im}a|<1\). The previously troublesome point \(a=0.05+3i\) is regular and has a nonzero soft-endpoint function. Its small value is consistent with a fractional-power degeneration as \(a\) approaches the boundary collision \(3i\). This calculation supplies neither a regular soft root nor a physical integration contour.

The results below are numerical evidence with explicit convergence diagnostics, not certified operator enclosures. They concern exactly the mass-normalized reduced equation in [the Fredholm formulation](complex-gap-fredholm.md). The leading local formulas near \(3i\) are observations, not proved asymptotics.

## Analytic integration

The exact partial fraction expansion is

$$
g(s)=g(0)-\sum_{m=1}^{\infty}c_m
\left[\frac1{(s-2im)^2}+\frac1{(s+2im)^2}+\frac1{2m^2}\right],
\qquad c_m=\frac{m^2+2}{4\pi^2}.
\tag{1}
$$

Fix an integer \(K\) with \(K+1>|a|\), and integrate the first \(K\) pole pairs analytically in the inner variable. For \(z\notin[-1,1]\), choose \(r(z)=\sqrt{z^2-1}\sim z\) at infinity and \(q(z)=z-r(z)\). Differentiating the Chebyshev Cauchy transform gives

$$
\int_{-1}^1\frac{\sqrt{1-y^2}\,U_n(y)}{(z-y)^2}\,dy
=\frac{\pi(n+1)q(z)^{n+1}}{r(z)}.
\tag{2}
$$

The implementation uses \(r(z)=\sqrt{z-1}\sqrt{z+1}\), with principal square roots, and the stable expression \(q(z)=1/(z+r(z))\). For even \(l,n\), parity makes the two members of each pole pair contribute equally. Thus their complete contribution to the original matrix is

$$
\mathsf M^{(m)}_{ln}
=-\frac{4c_m}{\pi a^2}
\int_{-1}^1\sqrt{1-x^2}\,U_l(x)
\frac{\pi(n+1)q(x-2im/a)^{n+1}}{r(x-2im/a)}\,dx.
\tag{3}
$$

No matter pole lies on the integration square when \(\operatorname{Re}a>0\). Formula (3) retains its actual right-half-plane prescription; it does not take a principal value at a pole crossing. The remaining one-dimensional quadrature uses \(x=\cos\theta\), composite Gauss–Legendre panels, and geometric refinement around the shifted endpoints \(x=\pm1\pm2im/a\).

The constant term accompanying the first \(K\) pairs is retained. The remaining smooth kernel is evaluated as the absolutely convergent series

$$
\begin{aligned}
g_{\rm rem}(s)
={}&g(0)-\sum_{m=1}^K\frac{c_m}{2m^2}\\
&+\sum_{k=1}^{\infty}
\frac{(-1)^k(2k+1)}{2^{2k+3}\pi^2}
\left[\zeta(2k,K+1)+2\zeta(2k+2,K+1)\right]s^{2k}.
\end{aligned}
\tag{4}
$$

Here \(\zeta(s,b)\) is the Hurwitz zeta function. In particular, the numerical method does not discard the higher matter poles. A polynomial truncation through \(k=N\) has zero Chebyshev projection outside modes \(0,2,\ldots,2N\); the implementation exploits only this exact polynomial fact.

Let \(b=K+1\) and \(r=(|a|/b)^2<1\). On the entire integration square, the omitted kernel tail is bounded by

$$
\epsilon_N\le
\frac{1+2/b^2}{8\pi^2}\,r^{N+1}
\left[\frac{2N+3+3b}{1-r}
+\frac{2r}{(1-r)^2}\right].
\tag{5}
$$

Indeed \(b^{2k}\zeta(2k,b)\le1+b/(2k-1)\), and the analogous bound for the second zeta term reduces the tail to the two geometric sums in (5). This bounds the analytic kernel truncation; it does not bound the floating-point, quadrature or finite-section inverse errors.

The mass normalization is unchanged: \(d_0=1\), \(c_0=-32/(\pi^2a)\). The high-mode equations solve

$$
A_{ln}=\delta_{ln}+\frac{2\pi a^2}{l+1}\mathsf M_{ln},
\qquad
A_{\rm high,high}d_{\rm high}=-A_{\rm high,0}.
$$

The endpoint function and intercept remain

$$
\mathcal S(a)=\sum_{n\ {
m even}}(n+1)d_n,
\qquad
B(a)=\frac{16}{\pi^3a^2}(Ad)_0.
\tag{6}
$$

## Resolved nonzero value

At \(a=0.05+3i\), the independent smooth-kernel decompositions with \(K=7,N=64\) and \(K=4,N=96\) produce 96-mode matrices differing by \(3.4\times10^{-16}\). Their uniform kernel-tail bounds are respectively \(1.02\times10^{-55}\) and \(4.25\times10^{-43}\). The maximum transpose asymmetry is \(4.3\times10^{-15}\).

Direct two-dimensional Gauss–Chebyshev quadrature at the same fixed 96 modes converges much more slowly near the interior shifted poles:

| Nodes per variable | Maximum matrix difference from analytic pole integration |
| --- | ---: |
| 384 | \(2.04\times10^{-3}\) |
| 768 | \(2.90\times10^{-7}\) |
| 1536 | \(7.14\times10^{-15}\) |

Thus low fixed quadrature can change the endpoint function substantially even before the Chebyshev expansion itself has converged. The [quadrature diagnostic](complex_gap_pole_diagnostic.json) records both sources of error separately.

The [initial 48-mode comparison](complex_gap_pole_initial.json) also checks \(a=0.3+0.7i\) and \(a=0.1+1.3i\), where the analytic-pole matrices agree with 768-node direct quadrature within \(4.2\times10^{-16}\). Its \(a=0.05+3i\) sample is an initial under-resolved coefficient expansion, retained to distinguish that error from the direct quadrature error.

The subsequent mode refinement uses resolved analytic pole quadrature:

| Even modes | \(\mathcal S(0.05+3i)\) | Sum of the last ten \(|(n+1)d_n|\) |
| --- | --- | ---: |
| 256 | \(-0.0039308137286+0.0041335617036i\) | \(1.96\times10^{-5}\) |
| 512 | \(-0.0039316939676+0.0041333437203i\) | \(2.99\times10^{-8}\) |
| 1024 | \(-0.0039316932728+0.0041333425057i\) | \(2.30\times10^{-13}\) |

At 1024 modes the matrix asymmetry is \(1.04\times10^{-14}\), the smallest singular value of the high-mode operator is about \(0.05180050\), its condition number is \(147.77\), and its solved equation residual is below \(4\times10^{-16}\). The nonzero endpoint value is separated from the observed refinement error by many orders of magnitude. These diagnostics show a resolved regular nonsoft point, not a Fredholm resonance misidentified as a zero.

The corresponding intercept is

$$
B(0.05+3i)\simeq
-1.5542467\times10^{-8}-0.30396355092701i.
$$

The [256-mode](complex_gap_pole_256.json), [512-mode](complex_gap_pole_512.json) and [1024-mode](complex_gap_pole_1024.json) records retain the complete point diagnostics. The earlier [128-mode record](complex_gap_pole_128.json) has visibly insufficient outer quadrature for its high matrix entries and is retained as a failed resolution diagnostic; it must not be used as converged evidence.

## Boundary scaling

Put \(\delta=a-3i\). The samples support the leading expressions

$$
\boxed{
\mathcal S(a)\sim\frac{\pi}{32}[a\delta]^{3/2},
\qquad
B(a)\sim-\frac{3i}{\pi^2}-\frac{\delta^4}{128\pi}.}
\tag{7}
$$

The branch in the first expression is the principal \((a\delta)^{3/2}\) on the displayed local sample sector. These formulas satisfy the exact shape identity \(B'=-32\mathcal S^2/(\pi^3a^3)\) at leading order.

For \(a=x+3i\), the ratios of the computed endpoint function to the first expression in (7) are

| \(x\) | Ratio |
| --- | --- |
| 0.2 | \(0.9998618625+O(10^{-12})i\) |
| 0.1 | \(0.9999909003-2.5\times10^{-7}i\) |
| 0.05 | \(0.9999994431-2.1\times10^{-11}i\) |
| 0.025 | \(0.9999998197-9.4\times10^{-8}i\) |

The last point retains a weighted coefficient tail of \(7.0\times10^{-9}\); it supports the scaling but not the last displayed ratio digits as an asymptotic coefficient. Off-axis samples \(a=0.05+(3\pm0.05)i\) and \(a=0.1+(3\pm0.1)i\) also agree with the leading expression, within approximately \(3.6\times10^{-5}\) relatively. Their intercepts show the same quartic scaling. The [off-axis record](complex_gap_pole_offaxis.json) and [scaling diagnostic](complex_gap_pole_diagnostic.json) give the numerical values and coefficient tails.

This is evidence for a boundary degeneration, which explains why minimizing a small endpoint value can drive an unresolved root search toward \(3i\). At that limit \(e^{\pi a}=e^{-\pi a}=-1\), the matter-shifted endpoint collides and the regular finite-arc geometry degenerates. The [Wronskian constraint](complex-gap-wronskian-equation.md) separately identifies odd imaginary values as exceptional for its zero-invariant soft limit. Neither observation proves (7), proves the absence of every nearby off-axis zero, or extends the regular finite-arc theorem through the collision.

The reliable conclusion is narrower: the previously problematic neighborhood has no accepted regular root from these calculations, and the resolved value at \(0.05+3i\) is nonzero. A root drifting into \(a=3i\) is not an established straight-gap soft solution.

## Reproduction

From the repository root, the primary calculation is

```sh
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 uv run --with numpy --with scipy research/n4-sym-index-dressed-entropy/work/complex_gap_pole_quadrature.py --modes 1024 --gap 0.05+3j,0.025+3j --output research/n4-sym-index-dressed-entropy/work/complex_gap_pole_1024.json
```

The same command with 256 or 512 modes produces the corresponding refinement. The default outer rule is order 32 with panel scale 3. The script preserves diagnostic parameters in its output. The separate comparison and scaling record is regenerated by

```sh
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 uv run --with numpy --with scipy research/n4-sym-index-dressed-entropy/work/complex_gap_pole_diagnostic.py
```

The implementation is [complex_gap_pole_quadrature.py](complex_gap_pole_quadrature.py). It resolves the actual reduced kernel and preserves its mass constraint and intercept. It makes no claim about the original finite-fugacity contour, signed microcanonical coefficient, or four-charge saddle.
