# Quantitative shaped-cycle outcome and complete Green certificate

Date: 2026-10-27. Batch 59, clean baseline `d809b33`. The exploration entry was read in full. This batch develops a reusable finite certificate for the complete signed-cycle upper bound and tests its quantitative scale at one actual physical phase. The new contour trials do not approach the gravitational comparison interval, and the saved shaped candidate fails the complete-force stationarity test. No numerical upper bound for the continuum index, contributing saddle, or pressure contradiction is claimed.

The established [strict-modulus implication](strict-modulus-canonical-equivalence-57.md) remains the comparison: the original universal coefficient-window assertion would force the common canonical pressure at \((1,1,1,1/17)\) into \((0.30682646,0.306827)\). No gravitational optimization was repeated.

## Exact source and scope

All analytic constructions retain the original four independent phases:

\[
p=e^{-1/17+i\alpha},\quad x_j=e^{-1+i\beta_j},\quad
q=x_1x_2x_3/p,\qquad
f_m=1-\frac{\prod_j(1-x_j^m)}{(1-p^m)(1-q^m)}.
\tag{1}
\]

The numerical discovery uses only the single fixed point

\[
\alpha=\frac{3209109977740863}{10^{16}},\qquad
\beta_j=-\frac{16732632256093569}{10^{16}}\quad(j=1,2,3).
\tag{2}
\]

This is a legitimate balanced physical source. Its equal chiral phases are a choice of one point, not an assumption on the full index or its phase supremum. At this point \(f_1\simeq3.87376239826402-3.26950791191559i\). Every calculation uses the complete pair product, or its exact Green representation with an explicit fast-source tail.

The complete unordered-pair factor and normalization are

\[
W(z)=-z^{-1}\theta(z;p)\theta(z;q)
\prod_j\Gamma_e(x_jz;p,q)\Gamma_e(x_j/z;p,q),
\]
\[
\mathcal I_N=\frac{\mathcal C^{N-1}}{N!}
\int\prod_{i<j}W(e^{i(\theta_i-\theta_j)})
\prod_j\frac{d\theta_j}{2\pi},
\qquad \mathcal C=\exp\sum_{m\ge1}\frac{f_m}{m}.
\tag{3}
\]

The product is holomorphic for pair ratios \(e^{-1}<|z|<e\). Vector zeros remain present. They are not poles of the integrand, although they are poles of its logarithmic force.

## Reusable complete-source upper certificate

The complementary [Green-dual theorem](one-nome-fixed-trace-green-dual-59.md) supplies the analytic certificate. After writing the original first moment as \(r e^{i\psi}\), it permits a general smooth shape

\[
\zeta_j=\theta_j+i\left[
H(r,\theta_j-\psi)-\frac1N\sum_lH(r,\theta_l-\psi)\right],
\qquad \operatorname{osc}_t H(r,t)<1.
\tag{4}
\]

A smooth cutoff makes the deformation zero near \(r=0\). The map is periodic, center equivariant, and preserves \(\sum_j\theta_j\), hence the SU determinant. Its real parts remain the original angles. The exact homotopy stays in the matter-pole annulus. The derivative is a diagonal matrix plus a matrix of rank at most three, giving an explicit \(O(N)\) logarithmic Jacobian cost. Vanishing of a holomorphic Jacobian at isolated points would not invalidate this embedded real cycle. All fixed holomorphic coarea insertions remain valid, including the full factor \(N^2-P_2P_{-2}\).

At fixed \(r\), the remaining measure satisfies
\(\int\cos t\,d\rho=r\) and \(\int\sin t\,d\rho=0\). For the first-harmonic drive, \(H(t)=-ar\sin t\); the more general shape retains the same two constraints.

For \(s=e^{-\ell_s+i\alpha_s}\), the exact torus Green expansion has positive coefficients

\[
G_s(x+iy)=\sum_{(m,n)\ne(0,0)}
\frac{e^{i(mx+k_{mn}y)}}{\ell_s(m^2+k_{mn}^2)},
\qquad k_{mn}=\frac{2\pi n-m\alpha_s}{\ell_s}.
\tag{5}
\]

In particular the probability-measure energy of the vector sector includes

\[
\frac{\ell_p+\ell_q}{24}
+\kappa\operatorname{Var}_\rho(H)
-\frac12\sum_{s=p,q}\sum_{(m,n)\ne0}
\frac{\left|\int e^{i[mt+k_{mn}H(t)]}d\rho(t)\right|^2}
{\ell_s(m^2+k_{mn}^2)},
\quad \kappa=\frac12\left(\frac1{\ell_p}+\frac1{\ell_q}\right).
\tag{6}
\]

The **positive variance correction in (6) must be retained**. For a zero-mass signed variation, its quadratic contribution is instead \(-\kappa(\int H\,d\nu)^2\); this explains the conditional negative definiteness statement without dropping the variance for probability measures.

Heat regularization at time \(u>0\) costs at most \(\kappa u\) in the rate. Finite truncation of the remaining negative Green squares costs no additional rate tail. The finite-rank diagonal is bounded explicitly and contributes only \(O(N)\). The chiral remainder has a geometric all-mode tail throughout the full matter-pole annulus. The theorem provides two routes:

* A finite conditional-negative-definiteness test, followed by a tangent-potential dual requiring a one-variable supremum.
* A finite PSD/Jensen dual that remains valid without a concavity assertion, including the variance, exact moment constraints, source tail, diagonal, scalar normalization, and Jacobian.

These are upper-certificate interfaces for the actual full cycle. A sampled negative matrix or a floating optimizer status does not establish their continuum or interval hypotheses.

## Efficient split used for shaped discovery

The full \(q\)-torus lattice can be avoided numerically. Put

\[
g_m=f_m+\frac{p^m}{1-p^m},\qquad |g_m|<130e^{-m}.
\]

The exact \(p\)-vector factor satisfies, for \(z=e^{i(x+iy)}\),

\[
\log|W_p(z)|
=\log|2\sin((x+iy)/2)|-G_p(x+iy)
+\frac{y^2}{2\ell_p}+\frac{\ell_p}{12}.
\tag{7}
\]

Thus the full probability energy is

\[
\begin{aligned}
\mathscr E_H(\rho)={}&
\frac12\iint\log|2\sin((\gamma(t)-\gamma(s))/2)|\,d\rho(t)d\rho(s)\\
&-\frac12\iint G_p(\gamma(t)-\gamma(s))\,d\rho(t)d\rho(s)
+\frac{\operatorname{Var}_\rho(H)}{2\ell_p}+\frac{\ell_p}{24}\\
&+\operatorname{Re}\sum_{m\ge1}\frac{g_m}{m}A_m(\rho)B_m(\rho),
\qquad \gamma(t)=t+iH(t).
\end{aligned}
\tag{8}
\]

The first line is half the planar Haar logarithmic energy. On zero-mass variations it is conditionally negative definite: its single-point radial terms cancel, leaving the planar logarithmic Dirichlet form. The \(p\)-Green squares retain all close vector zeros. The fast source in the last line contains the complete \(q\) and chiral contributions. Heat regularization of only this thin \(p\)-torus costs \(u/(2\ell_p)\), which is \(0.00085\) at \(u=10^{-4}\).

The shaped discovery uses cell averages of the retained Green features, so their matrix remains a negative Gram matrix. It keeps the planar collision self-energy analytically and averages its smooth contour correction and the fast source by Gauss quadrature. This removes the observed midpoint logarithm artifact near vector zeros. Those cell averages and quadratures were not interval certified; they remain a discovery implementation of the exact identity (8).

## Bounded discovery result

The runs were sequential, with BLAS and OMP restricted to one CPU thread. No phase scan, pure-first-mode rank test, or old certificate was repeated.

| New calculation | Observed result | Scope |
|---|---:|---|
| First-harmonic drive, 64 cells | Undeformed sampled peak about \(2.04\); a drive of size \(0.15\) leaves a high-first-moment branch near \(1.83\) | Discovery at (2), not a continuum upper bound |
| Two-torus heat Green, five shape modes, \(r=0.94\) | Optimized finite value about \(2.069\) | Heat approximation too loose to infer a physical scale |
| Direct midpoint product, nine shape modes | Nominal value \(1.79645\), but large force and shape residuals | Rejected as a stationary result; sampled concavity changes near zeros |
| Cell-averaged split (8), nine shape modes, \(r=0.94\) | Finite heat/grid value \(1.823513922\); maximum shape gradient \(0.002724\) | Stable discovery seed for this regularized problem only |

The last run used 48 cells, eight Gauss nodes per cell, \(u=10^{-4}\), Green frequencies with \(\lambda\le200000\), and 256 fast source modes. The final constrained matrix had maximum eigenvalue about \(-0.864\), so no artificial concavity correction was used. Its active cells lie in \([-\pi/4,\pi/4]\). All coefficients, weights, phases, constraints, and optimizer records are retained in the [hybrid data](one-nome-shaped-hybrid-discovery-59.json).

The final odd shape \(H(t)=\sum_{k=1}^9a_k\sin kt\) has coefficients

\[
\begin{aligned}
(a_1,\ldots,a_9)\simeq(&0.1523914601,\ 0.01564388048,\ 0.01044117890,
-0.000008266018,\\
&-0.007687012528,\ -0.006538820991,\ 0.002085709607,
\ 0.007890281035,\ -0.004270552944).
\end{aligned}
\tag{9}
\]

The exact decimal coefficients stored in the data obey the simple strict matter-tube bound

\[
\operatorname{osc}H\le2\sum_k|a_k|
=\frac{25869645321335562769}{62500000000000000000}<1.
\tag{10}
\]

This establishes admissibility of that graph within a smoothly patched joint deformation; it does not establish a saddle or a continuum energy bound.

## Complete-force diagnostic and stopping point

The [final diagnostic](one-nome-shaped-contact-diagnostic-59.json) evaluates the complete physical logarithmic force against the saved cell density, using all vector factors through 512 and the fast source through 256, with explicit omitted-mode bounds. Its two even Gauss rules cancel the diagonal principal singularity. The findings are

\[
\begin{gathered}
\text{imaginary-force RMS}\simeq4.10936,\qquad
\text{maximum imaginary force}\simeq6.99071,\\
\text{maximum change between 64 and 128 nodes per cell}\simeq0.00591916.
\end{gathered}
\tag{11}
\]

The outward source-tail bounds in this calculation are below \(4.155\times10^{-12}\) for the vector force and \(2.254\times10^{-63}\) for the fast force. These bound omitted modes, not the force quadrature error. The remaining residual is therefore not explained by truncating the source, and the complete force is plainly not stationary at the saved candidate. The small gradient of the heat/grid objective is not a substitute for this test.

A finite sign-change search found no \(p\)-contact on this final curve. It is not an exhaustive root-count or clearance certificate, so no global exclusion of vector contacts is asserted. The earlier midpoint branch was unstable near vector zeros; that observation is also not a proof that the final hybrid curve crosses one. The full curve, density, force arrays, quadrature changes, and this limited contact-search scope were sent to the one-cut branch for a possible future corrected-source continuation.

The first-harmonic family and the tested shaped family therefore have not produced an upper value near \(0.3068\), and the shaped seed cannot be used for an overshoot lower bound. The reusable result is the complete Green/shaped-cycle certificate interface, together with a quantified diagnosis of what the current numerical candidate does and does not satisfy. The original universal assertion remains unresolved.

## Artifact and verification

* [First-drive code](one-nome-first-drive-discovery-59.py) and [data](one-nome-first-drive-discovery-59.json) retain the original bounded first-harmonic trial.
* [Shaped-drive code](one-nome-shaped-drive-discovery-59.py) retains the complete two-torus, direct-product, and split implementations. Their outputs are [two-torus data](one-nome-shaped-drive-discovery-59.json), [midpoint-product data](one-nome-shaped-product-discovery-59.json), and [cell-averaged split data](one-nome-shaped-hybrid-discovery-59.json).
* [Diagnostic code](one-nome-shaped-contact-diagnostic-59.py) and [diagnostic data](one-nome-shaped-contact-diagnostic-59.json) retain the complete-force calculation and explicit source-tail enclosures. No contact existence assertion was triggered, since the finite search found no sign-changing bracket.
* [The analytic certificate](one-nome-fixed-trace-green-dual-59.md) gives the exact full-phase identities and finite-rank corrections independently of these numerical trials.

The four optimization/discovery runs took approximately \(1.34\), \(0.10\), \(8.89\), and \(0.62\) seconds; the final force/contact diagnostic took \(1.32\) seconds. All jobs have completed. New-file mechanical checks cover syntax, JSON parsing, local links, and equation delimiters. No report or earlier-batch file was edited, and no commit was made by this branch.
