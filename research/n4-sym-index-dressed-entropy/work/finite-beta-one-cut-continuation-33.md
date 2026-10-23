# Continued one-cut branch and its boundary

Date: 2026-10-23. The complete conditional one-cut equation can be continued numerically from a large positive real scalar source to

\[
 g_{\rm target}=c_1-\frac14
 =3.176135947962324+1.415266519319636i.
\tag{1}
\]

At this target the endpoint, density, and force on the curved positive-mass contour are resolved. The scalar pole has a substantial clearance, and the complete physical pair bath is retained by its product. This supplies a continuation candidate beyond the small complex domain proved in batch 32. It is not a finite-rank asymptotic or a unitary-cycle participation theorem.

The target is not an outer Gaussian stationary point. A further continuation reducing the outer stationary residual approaches the vector-zero geometry, with increasing difficulty in representing its curved contour. The final near-wall checkpoint is qualified separately below.

The numerical seed \(g=50\) is compatible with the large-source branch, but it has not been enclosed inside the very conservative explicit domain of the batch-32 theorem. Thus this calculation does not claim a rigorous continuation from that proved domain to the target.

## Exact conditional problem

Use

\[
 \beta=\frac{\pi}{\sqrt{15}},\quad
 \alpha=\frac{2\pi}{5},\quad
 \zeta=e^{i\alpha},\quad
 p=e^{-\beta-i\pi/5},\quad
 Q_\delta=\zeta e^{-\delta},\quad
 v_\delta=p\zeta^2e^{\delta/2}.
\tag{2}
\]

The physical Gaussian coefficients are

\[
 c_m(\delta)=
 \frac{1-Q_\delta^m}{m}
 \left[1-\frac{(1-v_\delta^m)^2}{(1-p^m)^2}\right].
\tag{3}
\]

Mode one is the leading conditional source \(2Ng\cos\theta\). Every mode \(m\ge2\) remains in the pair interaction. In the Fourier convergence domain that interaction is

\[
 B_{>1}(d)=2\sum_{m\ge2}c_m(\delta)\cos(md).
\tag{4}
\]

Beyond that domain it is evaluated through the exact product described in the [complete-kernel note](finite-beta-complete-pair-kernel-33.md). In particular, no higher physical mode is deleted.

Writing \(\mathcal D_\delta(z)=\partial_z\log K_\delta(e^z)\) for that product, the full conditional force is

\[
 \begin{aligned}
 \mathcal K_\delta(d)={}&
 \cot\frac d2
 -\frac12\cot\frac{d+\alpha+i\delta}{2}
 -\frac12\cot\frac{d-\alpha-i\delta}{2}\\
 &+i\big[\mathcal D_\delta(id)-\mathcal D_\delta(-id)\big]
 +2c_1(\delta)\sin d .
 \end{aligned}
\tag{5}
\]

The last term removes mode one from the deterministic bath. The equation being solved is

\[
 \operatorname{PV}\int\mathcal K_\delta(\theta-\eta)\,d\mu(\eta)
 =2g\sin\theta,\qquad \mu[1]=1.
\tag{6}
\]

The additional outer Gaussian condition would be

\[
 R(g):=g-c_1(\delta)\mu[\cos\theta]=0.
\tag{7}
\]

It is never included merely by choosing the approximate target (1).

## Representation and singular integration

The symmetric one-cut representation is

\[
 \theta=bx,\qquad
 d\mu(x)=\frac{\sqrt{1-x^2}}{\pi}
 \sum_{j=0}^{L-1}a_jU_{2j}(x)\,dx,\qquad a_0=2.
\tag{8}
\]

For a fixed complex endpoint \(b\), the density coefficients and the source \(g(b)\) solve a linear collocation system. The normalization in (8) is exact. A complex endpoint solve then imposes the desired \(g\). This is the endpoint/Tricomi formulation in a Chebyshev basis.

The implementation improves the scalar endpoint calculation by integrating the two nearest scalar force poles exactly. Their residues are \(-1\), at \(d=\pm(\alpha+i\delta)\). The corresponding Stieltjes transform uses

\[
 \int_{-1}^1
 \frac{\sqrt{1-y^2}}{\pi}
 \frac{U_n(y)}{z-y}\,dy
 =\big(z-\sqrt{z^2-1}\big)^{n+1},
\tag{9}
\]

with the branch having modulus at most one. The vector-zero force poles at \(\pm b_v,\pm2b_v\), where

\[
 b_v=\frac{\pi}{5}-i\beta,
\tag{10}
\]

have residue \(2\) and are integrated in the same way. The remaining smooth force is quadrature-integrated. These subtractions change neither the model nor its pole positions.

The auxiliary product cutoff is \(k=64\). On the target curve its omitted force bound is below \(5.6\times10^{-20}\); a uniform all-family bound at imaginary span \(1.24\) is below \(6.4\times10^{-20}\). Quadrature, density approximation, and continuation errors are separate and are not interval-enclosed.

The [continuation script](finite-beta-one-cut-continuation-33.py) produces [the branch data](finite-beta-one-cut-continuation-33.json) and [the scalar boundary data](finite-beta-scalar-endpoint-boundary-33.json). The [geometry script](finite-beta-one-cut-geometry-33.py) produces [the contour and outer-residual data](finite-beta-one-cut-geometry-33.json). Existing full-product evaluators are reused; the physical-ray and tail-coupling continuations from earlier batches are not repeated.

## Real scalar endpoint boundary

First set \(\delta=0\) and omit the Gaussian bath while retaining the exact scalar force. Along the real branch from large \(g\), the endpoint grows toward

\[
 b_c=\frac{\alpha}{2}=\frac{\pi}{5}.
\tag{11}
\]

At this value the two endpoints are separated by the scalar pole. The new exact-pole quadrature gives:

| \(b_c-b\) | \(g(b)\) | Basis size | Edge factor \(A(1)\) | Independent relative force residual |
|---:|---:|---:|---:|---:|
| \(10^{-2}\) | \(6.7643734543\) | 64 | \(1.43120\) | \(9.4\times10^{-15}\) |
| \(3\times10^{-3}\) | \(6.7057342441\) | 64 | \(1.19648\) | \(1.3\times10^{-11}\) |
| \(10^{-3}\) | \(6.6942483929\) | 96 | \(1.00489\) | \(8.1\times10^{-11}\) |
| \(3\times10^{-4}\) | \(6.6914662009\) | 128 | \(0.82553\) | \(3.8\times10^{-9}\) |
| \(10^{-4}\) | \(6.6909261607\) | 128 | \(0.68880\) | \(4.1\times10^{-7}\) |

The source decreases and no earlier density zero or fold is seen on the sampled real branch. At the collision itself the soft-edge basis ceases to converge geometrically:

| Basis size | \(g(b_c)\) | Edge factor \(A(1)\) | Independent relative force residual |
|---:|---:|---:|---:|
| 32 | \(6.6907463948\) | \(0.686733\) | \(1.9\times10^{-3}\) |
| 64 | \(6.6907607732\) | \(0.545273\) | \(6.5\times10^{-4}\) |
| 96 | \(6.6907625391\) | \(0.476390\) | \(3.1\times10^{-4}\) |
| 128 | \(6.6907630238\) | \(0.432848\) | \(1.7\times10^{-4}\) |

Thus \(g_c\approx6.69076\) is a numerical boundary estimate, not a certified critical source. The finite basis edge factor cannot be interpreted as a nonzero limiting soft-edge coefficient. This is the first observed obstruction of this local real branch, not a statement about dominance of the full unitary integral.

## Local collision exponent

There is a direct indicial explanation for the loss of a square-root edge. Assume a symmetric critical density with a nonzero leading coefficient

\[
 \rho(b_c-x)\sim Cx^\sigma,\qquad 0<\sigma<1.
\tag{12}
\]

Near the right endpoint, the same-edge Cauchy singularity contributes \(2/(y-x)\). The scalar pole joining the opposite endpoint contributes \(1/(x+y)\). After subtracting terms analytic in \(x\), their local nonanalytic contribution is

\[
 Cx^\sigma\left[
 2\,\operatorname{FP}\int_0^\infty\frac{t^\sigma}{t-1}\,dt
 +\operatorname{FP}\int_0^\infty\frac{t^\sigma}{1+t}\,dt
 \right]
 =
 -\pi Cx^\sigma\,
 \frac{2\cos(\pi\sigma)+1}{\sin(\pi\sigma)}.
\tag{13}
\]

The remaining force and \(2g\sin\theta\) are analytic at the endpoint. Under the power-law premise (12), cancellation of the nonanalytic term therefore requires

\[
 \boxed{\sigma=\frac23.}
\tag{14}
\]

This is a conditional local indicial deduction, not an existence proof for the critical density. If the two endpoint amplitudes are independent, their equations are \(2\cos(\pi\sigma)C_++C_-=0\) and \(C_++2\cos(\pi\sigma)C_-=0\); the algebra also admits an antisymmetric \(\sigma=1/3\) branch. Equal positive amplitudes on the reflection-symmetric real branch select (14), so the exponent is not asserted for arbitrary complex sources.

It explains the observed \(L^{-1/3}\) decay of the represented factor \(A(1)\): a density with exponent \(2/3\) has \(A(x)\) proportional to \((1-x)^{1/6}\), and the endpoint scale of a degree-\(L\) Chebyshev approximation is \(L^{-2}\). The near-boundary data are also consistent with \(g(b)-g_c\) proportional to \((b_c-b)^{4/3}\), but that additional exponent is only a numerical observation here.

## Complete-bath continuation from the real seed

The new path is fixed explicitly. Start with the scalar solution at \(g=50\), turn the complete bath (4) on from coupling \(0\) to \(1\) at that fixed source, and then follow

\[
 g(t)=50\exp\left[t\Log\frac{g_{\rm target}}{50}\right],
 \qquad 0\le t\le1.
\tag{15}
\]

The complex path avoids the real scalar endpoint collision. Representative complete-bath points are:

| \(t\) | \(g(t)\) | Endpoint \(b\) |
|---:|---:|---:|
| 0.125 | \(35.78127+1.87658i\) | \(0.240215-0.014719i\) |
| 0.458333 | \(14.46349+2.81351i\) | \(0.375706-0.070932i\) |
| 0.625 | \(9.12647+2.44729i\) | \(0.467364-0.135330i\) |
| 0.791667 | \(5.72873+1.97410i\) | \(0.568652-0.258448i\) |
| 0.958333 | \(3.57634+1.51930i\) | \(0.724094-0.544362i\) |
| 1 | \(3.17614+1.41527i\) | \(0.873229-0.616007i\) |

At the target, sizes \(32,48,64\) give the same endpoint at displayed precision:

\[
 b_{\rm target}
 =0.873228721514361-0.616006999639442i.
\tag{16}
\]

The independent straight-segment force residual falls from \(4.4\times10^{-11}\) at size 32 to \(1.1\times10^{-14}\) at size 48. The linear system condition number is \(2.38\), and

\[
 \frac{dg}{db}=-2.410570345-0.967739953i.
\tag{17}
\]

These diagnostics show no resolved endpoint fold at this point; they do not bound the infinite-dimensional inverse operator.

## Positive-mass contour and source boundary

Cumulative-mass inversion maps the represented density to a curve carrying a positive real mass parameter. At the target, its density factor stays above \(1.6083\) in modulus on the sampled curve, and its real coordinate is monotone.

Refining the pair-distance minimization gives

\[
 \begin{aligned}
 \min|\theta-\eta-\alpha|&\approx0.7060364788,\\
 \min|\theta-\eta-b_v|&\approx0.1585152153.
 \end{aligned}
\tag{18}
\]

These are numerical minimizations on the represented curve, not interval certificates. The first closest pair includes an endpoint; the second is an interior pair of masses approximately \(0.1858454,0.8141546\). A sampled homotopy from the straight segment to this mass contour retains comparable clearances.

The force is also integrated directly on the curved positive-mass contour. A semicircle cumulative-mass coordinate removes endpoint fractional powers, and the local Cauchy singularity is subtracted before quadrature. At quadrature orders \(128,256,512\), its relative residual is approximately \(1.3\times10^{-11},1.3\times10^{-11},1.9\times10^{-11}\). This check is distinct from testing the collocation equation on additional straight-segment nodes.

The ordinary all-mode Gaussian source-action boundary is crossed earlier on (15):

\[
 \begin{aligned}
 t_{\rm G}&=0.900765219934587,\\
 g(t_{\rm G})&=4.211068524145659+1.670178916228976i,\\
 b(t_{\rm G})&=0.642864627359866-i\beta/2.
 \end{aligned}
\tag{19}
\]

This is the criterion \(2|\Im b|=\beta\) proved in the [source-domain note](finite-beta-full-source-gaussian-domain.md). The product kernel remains regular there. Thus crossing (19) prevents replacing the retained tail by an ordinary convergent all-mode Gaussian shift; it does not obstruct the finite-head, product-retained continuation performed here.

## Original regulator collar

The finite-regulator calculation uses \(Q_{\delta_N}\), \(v_{\delta_N}\), and every coefficient in (3), with \(\delta_N=\beta/N^2\). At the fixed source (1), the continued equilibrium endpoints are:

| Regulator rank \(N\) | Endpoint |
|---:|---:|
| 10 | \(0.870307089-0.610782568i\) |
| 20 | \(0.872480048-0.614701112i\) |
| 50 | \(0.873108111-0.615798084i\) |
| 100 | \(0.873198540-0.615954772i\) |
| limiting collar | \(0.873228722-0.616007000i\) |

Their size-32 straight-segment force residuals are below \(4.5\times10^{-11}\). These are continuum equilibrium calculations at the original \(N\)-dependent regulator values, not finite-\(N\) evaluations of the matrix integral.

## Outer stationary residual and vector-zero approach

At the resolved target,

\[
 R(g_{\rm target})
 =0.009238392047275-0.385740227205211i.
\tag{20}
\]

Hence the approximation \(g=c_1-1/4\) is not self-consistent with the complete bath. The response estimate is

\[
 \frac{d\mu_1}{dg}
 =0.0153064236-0.1032296800i,\qquad
 \frac{dR}{dg}=0.8014606018+0.3320162487i.
\tag{21}
\]

To connect this branch toward outer stationarity without repeating an unqualified Newton solve at the known wall, keep the physical bath fixed and solve

\[
 g(b)-c_1\mu_1(b)
 =(1-s)R(g_{\rm target}),\qquad s\ge0.
\tag{22}
\]

This is a continuation of conditional solutions; \(s<1\) is not an outer stationary point. A predeclared safety threshold stops when the sampled distance to any product divisor falls below \(0.03\), or a force/contour solve is unresolved.

| \(s\) | \(g(b)\) | Endpoint \(b\) | Nearest vector-zero distance |
|---:|---:|---:|---:|
| 0.2 | \(3.209417+1.496217i\) | \(0.848291-0.641607i\) | 0.12722 |
| 0.4 | \(3.245162+1.572394i\) | \(0.819446-0.668751i\) | 0.09523 |
| 0.6 | \(3.283466+1.642201i\) | \(0.784743-0.698605i\) | 0.06278 |
| 0.8 | \(3.324563+1.702420i\) | \(0.739089-0.734319i\) | 0.03033 |
| 0.85 | \(3.335341+1.715137i\) | \(0.724270-0.745234i\) | 0.02249 |

At the stopped checkpoint the scalar-pole distance is about \(0.8811\), the sampled density-factor minimum is \(1.0032\), the linear condition number is \(3.78\), and \(dg/db=-0.80513-0.16914i\). The residual is still

\[
 R=0.0013857588-0.0578610341i.
\tag{23}
\]

Its straight-segment force equation is resolved to \(9.0\times10^{-10}\) at basis size 64. The first direct curved-contour force test is more difficult: quadrature \(128,256,512\) gives relative residuals \(6.2\times10^{-3},4.4\times10^{-5},1.0\times10^{-5}\). Increasing this quadrature to 2048 leaves the last error unchanged. Increasing the density basis from 64 to 96 and 128 reduces the curved residual to \(1.3\times10^{-6}\) and \(7.5\times10^{-7}\), respectively. Thus the remaining error is not removed by mass quadrature alone; the density representation and its complex continuation are limiting this check. The stopped near-wall point does not inherit the target's fully resolved curved-contour status. These targeted resolutions are recorded in the geometry data; no value at \(s=1\) is asserted.

The unambiguous real action on the positive-mass contour at the target is approximately \(4.187427\), and subtracting \(\Re(g^2/c_1)\) gives approximately \(1.245708\). Along (22), the diagnostic outer real action decreases toward \(1.21698\) at the stopped point, close to \(3\beta/2\). This trend is not used to infer the limiting action or a signed contribution. The action quadrature and near-wall contour qualifications are saved separately.

## Remaining connection

The new result is a numerically resolved conditional continuation from the large-real scalar branch, with the full bath activated and the original collar retained. It reaches a moderate complex source beyond the ordinary Gaussian source-action domain. The next obstruction encountered while reducing the physical stationary residual is the vector-zero geometry, rather than the scalar endpoint pole that terminates the real scalar branch.

A proof still requires uniform inverse estimates and signed finite-rank control along the continued contour, including the endpoint connectors and exterior configurations. Reaching \(R=0\) at the vector-zero boundary also requires a boundary-value treatment there. None of these conclusions follows from a small collocation residual or from a positive real action alone.

Reproduce the new calculations with

~~~sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/n4-sym-index-dressed-entropy/work/finite-beta-one-cut-continuation-33.py scalar
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/n4-sym-index-dressed-entropy/work/finite-beta-one-cut-continuation-33.py continue
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/n4-sym-index-dressed-entropy/work/finite-beta-one-cut-geometry-33.py
~~~
