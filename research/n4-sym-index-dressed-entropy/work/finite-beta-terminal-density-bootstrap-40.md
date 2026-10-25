# Density bootstrap for the terminal mass transport

Date: 2026-10-25. Batch 40, starting from baseline `60401a4`. The exact endpoint-linear equilibrium has a useful analytic gain: its principal Chebyshev force extends to the larger force ellipse, so the density extends there as well. A small residual of the represented polynomial on that larger ellipse converts the batch-39 weighted coefficient correction into a uniform density error on the domain needed by a terminal CDF enclosure.

The new estimate uses \(L^2\) orthogonality on the original real integration interval to remove the factor \(2j+1\) from the compact-column majorant. The selected construction then corrects the reference polynomial once using the already computed residual coefficients. At the terminal endpoint it gives

\[
\boxed{\quad
\|A_*-A^{\rm new}\|_{E_{1.11}}
<0.000152021352.
\quad}
\tag{1}
\]

The [reconstruction script](finite-beta-terminal-density-bootstrap-40.py) and [certificate](finite-beta-terminal-density-bootstrap-40.json) include all 256 reconstructed coefficients, the residual transform, its analytic error, the omitted residual tail, and midpoint rounding. No new equilibrium inverse is needed. The calculation uses 128-bit complex ball arithmetic and one numeric thread. A diagnostic CDF image is not assumed to be rigorously enclosed by this density result.

The refinement below reuses the same endpoint inverse and sharpens the density error to \(2.247353491\times10^{-9}\) for a 384-coefficient reference.

## Exact input

Fix the exact terminal endpoint

\[
b=0.7444828430811031-0.7302720623697617i.
\tag{2}
\]

The [terminal point certificate](finite-beta-linear-endpoint-terminal-point-39.json) of the [endpoint-linear continuation](finite-beta-linear-endpoint-continuation-39.md) supplies an exact normalized even equilibrium \(A_*\) and an exact finite reference polynomial \(A^{\rm ref}\), with

\[
A_*(x)=2+\sum_{j\ge1}a_j^*U_{2j}(x),
\qquad
A^{\rm ref}(x)=2+\sum_{j=1}^{127}a_j^{\rm ref}U_{2j}(x).
\tag{3}
\]

Use \(z_0=-b^2g\), \(\rho=1.08\), and \(\delta a_j=a_j^*-a_j^{\rm ref}\), taking absent reference coefficients to be zero. The established joint correction is

\[
|\delta z_0|+\sum_{j\ge1}|\delta a_j|\rho^{2j}
\le\eta,
\qquad \eta<2.092944\times10^{-9}.
\tag{4}
\]

Both zeroth density coefficients are exactly 2, so \(\delta a_0=0\). The complete physical force is

\[
F_A(x)+K_A(x)+z_0S_b(x)=0,
\]

\[
F_A=\sum_{j\ge0}a_jT_{2j+1},
\qquad K_A=\sum_{j\ge0}a_jK_j,
\qquad S_b(x)=\frac{\sin(bx)}b.
\tag{5}
\]

The [endpoint-tube certificate](finite-beta-endpoint-tube-39.md) gives a common analytic domain on \(E_{1.13}\), hence on the selected \(E_r\), \(r=1.12\), with

\[
|b|<B=1.076642,\qquad |R|<M_R=599,
\qquad \|S_b\|_{E_r}<1.438.
\tag{6}
\]

Here \(R\) is the complete smooth force after separating the diagonal and six shifted Cauchy poles. Its bound covers all mixed arguments \(b(x-y)\), \(x\in E_r\), \(y\in[-1,1]\). The separated poles have residues \(-1,-1,2,2,2,2\), and their physical Cauchy variables \(Q_a(x)\) have modulus below one on this domain. No physical mode is omitted.

## Uniform compact-column improvement

Put \(d\sigma(y)=\sqrt{1-y^2}\,dy/\pi\). Second-kind Chebyshev orthogonality gives

\[
\int d\sigma=\frac12,
\qquad \int U_n(y)^2\,d\sigma(y)=\frac12.
\]

Consequently, by Cauchy--Schwarz,

\[
\boxed{\quad
\int_{-1}^1|U_n(y)|\,d\sigma(y)\le\frac12
\qquad(n\ge0).
\quad}
\tag{7}
\]

The exact compact column is

\[
K_j(b,x)=\frac12\sum_a r_aQ_a(x)^{2j+1}
+\frac b2\int_{-1}^1U_{2j}(y)R(b(x-y))\,d\sigma(y).
\tag{8}
\]

Since \(\sum_a|r_a|=10\), equations (6)--(8) prove the degree-independent bound

\[
\boxed{\quad
\|K_j\|_{E_r}\le 5+\frac{BM_R}4
\qquad(j\ge0).
\quad}
\tag{9}
\]

This estimate applies to values of the exact integral with real quadrature variable \(y\). It does not replace the separate \(E_{r_y}\) bound used to estimate a quadrature error; there \(U_n\) has a complex argument and (7) is unavailable.

For the unknown perturbation in (4), the exact source and density components share one \(\ell^1\) budget. Therefore

\[
\|\delta z_0S_b+K_{\delta A}\|_{E_r}
\le C_K\eta,
\]

\[
\boxed{\quad
C_K=\max\left\{1.438,
\frac{5+BM_R/4}{\rho^2}\right\}<142.513.
\quad}
\tag{10}
\]

The factor \(\rho^{-2}\) is valid because the density perturbation begins at \(j=1\). Replacing the maximum by a sum would double-count the same joint correction budget.

## Residual bootstrap

Define the actual force residual of the reference polynomial and reference source by

\[
\mathcal R^{\rm ref}(x)
=F_{A^{\rm ref}}(x)+K_{A^{\rm ref}}(x)
+z_0^{\rm ref}S_b(x).
\tag{11}
\]

Assume a new bound

\[
\|\mathcal R^{\rm ref}\|_{E_r}\le\varepsilon_R
\tag{12}
\]

has been certified with the complete force. Subtracting (11) from the exact equation gives, initially on the existing coefficient ellipse,

\[
\delta F:=\sum_{j\ge1}\delta a_jT_{2j+1}
=-\mathcal R^{\rm ref}-K_{\delta A}-\delta z_0S_b.
\tag{13}
\]

The right side is holomorphic on a neighborhood of \(E_r\), by the complete-force geometry and uniform compact-column convergence. It is thus an analytic continuation of \(\delta F\), with

\[
\|\delta F\|_{E_r}\le\varepsilon_R+C_K\eta=:M_F.
\tag{14}
\]

The Chebyshev coefficient formula then yields

\[
|\delta a_j|\le2M_Fr^{-2j-1},\qquad j\ge1.
\tag{15}
\]

This proves, rather than assumes, that the density perturbation extends holomorphically to every ellipse strictly inside \(E_r\). In particular, it does not require evaluating the original radius-1.08 coefficient estimate outside its convergence domain.

For \(1<s<r\), the exact ellipse maximum is

\[
\sup_{x\in E_s}|U_{2j}(x)|
=U_{2j}\!\left(\frac{s+s^{-1}}2\right)
=\frac{s^{2j+1}-s^{-2j-1}}{s-s^{-1}}.
\tag{16}
\]

Summing (15) against (16), with \(j=0\) absent, gives

\[
\boxed{\quad
\|\delta A\|_{E_s}\le C_{TU}(r,s)M_F,
\qquad
C_{TU}(r,s)=
\frac{2r(r^2+1)}{(r^2-s^2)(r^2-s^{-2})}-\frac2r.
\quad}
\tag{17}
\]

For example, the summation follows from the even generating function

\[
\sum_{j\ge0}U_{2j}(x)t^{2j}
=\frac{1+t^2}{(1+t^2)^2-4x^2t^2}.
\tag{18}
\]

At the selected \(r=1.12\), \(s=1.11\), direct rational arithmetic gives

\[
C_{TU}(1.12,1.11)=509.64702013024\ldots<509.648.
\tag{19}
\]

Combining (4), (10), (14), and (17)--(19) bounds the error of the old reference by \(509.648\varepsilon_R+0.000152014\). The selected residual computation evaluates the force on \(E_{1.12}\), with the larger fixed-endpoint guard ellipse \(E_{1.14}\) reserved for analytic sampling errors. The residual can have a noticeable norm on that larger ellipse even when the original weighted correction is tiny. The next construction uses its represented coefficients directly instead of charging their entire norm to the error.

The sharper radius remains an optional use of the same formula: if a residual bound is instead certified on \(E_{1.13}\), then \(C_{TU}(1.13,1.11)<245.097\), and its joint coefficient-correction contribution is less than \(7.311\times10^{-5}\). No such additional residual calculation is required for the selected radius-1.12 route.

The continuation argument itself is more general than the small-error estimate: the exact equation makes the principal force analytic on the larger force domain, so the exact density gains every intermediate ellipse. The residual in (12) is needed to make that gain quantitatively close to the represented polynomial.

## Force-reconstructed reference

Expand the complete old-reference residual and the unknown compact perturbation as

\[
\mathcal R^{\rm ref}(x)=\sum_{j\ge0}r_jT_{2j+1}(x),
\qquad
E(x):=K_{\delta A}(x)+\delta z_0S_b(x)
=\sum_{j\ge0}e_jT_{2j+1}(x).
\tag{19a}
\]

Equation (13) gives \(\delta a_j=-r_j-e_j\) for \(j\ge1\). At index zero, the exact normalization instead gives \(r_0+e_0=0\); there is no density correction at that index.

Let \(\widetilde r_j\) be exact saved approximations to the residual coefficients, for instance dyadic midpoints of their ball enclosures, and choose a finite reconstruction cutoff \(M\). Define

\[
\boxed{\quad
a_0^{\rm new}=2,\qquad
a_j^{\rm new}=a_j^{\rm ref}-\widetilde r_j\ (1\le j<M),
\qquad
a_j^{\rm new}=a_j^{\rm ref}\ (j\ge M).
\quad}
\tag{19b}
\]

The selected cutoff is \(M=256\), beyond the old polynomial's degree, so the last coefficients vanish. The source reference remains unchanged. This is a correction of the finite reference polynomial only; the old exact-solution bound (4) is retained as the input to (10).

For \(A_s=(s+s^{-1})/2\), put

\[
\varepsilon_{\rm rec}
=\sum_{j=1}^{M-1}|r_j-\widetilde r_j|U_{2j}(A_s)
+\sum_{j\ge M}|r_j|U_{2j}(A_s).
\tag{19c}
\]

The first sum includes midpoint rounding, sampling error, product and quadrature errors, and Fourier aliasing. The second includes both any measured residual coefficients beyond the reconstruction cutoff and the final analytic coefficient tail. Since \(\|E\|_{E_r}\le C_K\eta\), its coefficients obey the same bound as (15), with \(M_F=C_K\eta\). Therefore

\[
\boxed{\quad
\|A_*-A^{\rm new}\|_{E_s}
\le C_{TU}(r,s)C_K\eta+\varepsilon_{\rm rec}.
\quad}
\tag{19d}
\]

This is the bound used to prove (1). The entire represented residual is removed from the error budget, while normalization stays exact. In particular, no factor \(C_{TU}\varepsilon_R\) should be added again after its represented coefficients have already been included in (19b).

For a finite tail enclosure, suppose residual coefficients through index \(J-1\), \(J\ge M\), have been computed with errors \(\epsilon_j\), and an analytic guard supplies \(\|\mathcal R^{\rm ref}\|_{E_R}\le H_R\) for \(R>s\). Then a sufficient tail bound in (19c) is

\[
\sum_{j=M}^{J-1}(|\widetilde r_j|+\epsilon_j)U_{2j}(A_s)
+H_R C_{TU}^{\rm tail}(R,s,J),
\tag{19e}
\]

\[
C_{TU}^{\rm tail}(R,s,J)
=\frac{2}{R(s-s^{-1})}
\left[
\frac{s(s/R)^{2J}}{1-(s/R)^2}
-\frac{s^{-1}(sR)^{-2J}}{1-(sR)^{-2}}
\right].
\tag{19f}
\]

This is the exact positive sum of the Chebyshev coefficient majorants for \(j\ge J\). If coefficient data are stored with weight \(r^{2j}\), each measured term in (19c) or (19e) is obtained by multiplying that stored magnitude by \(U_{2j}(A_s)/r^{2j}\). Thus an already available residual transform can certify the reconstruction and its tail without repeating the endpoint inverse.

The completed calculation uses 2,048 ellipse samples, 896 retained residual coefficients, 160 smooth quadrature nodes, and the reconstruction cutoff \(M=256\). Its larger fixed-endpoint ellipse \(E_{1.14}\) has shifted-Cauchy half-plane margin greater than \(0.0019676405\). The complete residual sup norm on \(E_{1.12}\) is less than \(5.998938078\times10^{-5}\). Charging that whole residual to the old polynomial would yield only the density error \(0.03072543\), which is unnecessary once its coefficients are used in the reference.

The saved reconstruction budget is:

| Quantity | Certified upper bound |
| --- | ---: |
| Measured omitted residual-density tail | \(5.226620401\times10^{-9}\) |
| Midpoint rounding contribution | \(8.303556\times10^{-21}\) |
| Total \(\varepsilon_{\rm rec}\), including transform and analytic errors | \(8.085999647\times10^{-9}\) |
| Final density error on \(E_{1.11}\) | \(0.000152021351556\) |

The final line uses the ball-valued constants in (4), (10), and (17), before their coarser display rounding. It proves the simpler outward-rounded bound (1). The zeroth reconstructed coefficient remains exactly 2, so both mass and evenness are preserved.

## Refinement with the existing inverse

The script's `--refine` calculation produces a 384-coefficient polynomial \(A^{(384)}\) and saves its complete error budget in [the refined certificate](finite-beta-terminal-density-refined-40.json). Let \(\Delta A_{\rm ref}=A^{(384)}-A^{\rm ref}\), where \(A^{\rm ref}\) is the original terminal polynomial from (3), and set \(M_K=5+BM_R/4\). The measured coefficient change obeys

\[
\sum_{j\ge1}|\Delta a_j^{\rm ref}|
<2.691673068\times10^{-18}.
\tag{19g}
\]

The reconstructed polynomial's force residual is the old residual plus its principal density correction and \(K_{\Delta A_{\rm ref}}\). The principal correction cancels the represented residual coefficients at indices \(1\le j<384\). What remains is \(r_0T_1\), the principal residual tail, finite transform and rounding errors, and the compact correction. In the original weighted force norm, that last term is bounded by \(C_YM_K\sum_j|\Delta a_j^{\rm ref}|\), where \(C_Y\) is the analytic output-coefficient conversion. The complete resulting residual satisfies

\[
\|\mathcal R^{(384)}\|_Y<9.156174912\times10^{-15}.
\tag{19h}
\]

The already certified endpoint inverse has norm below \(3.376142195\). Applying that same inverse to (19h), without recalculating it or the endpoint path, gives the new joint source-and-density correction

\[
|z_0^*-z_0^{\rm ref}|+
\sum_{j\ge1}|a_j^*-a_j^{(384)}|\rho^{2j}
<\eta_{384}=3.091254847\times10^{-14}.
\tag{19i}
\]

To sharpen the analytic estimate, decompose the old compact perturbation in (19a) into the exact solution's difference from \(A^{(384)}\), plus \(K_{\Delta A_{\rm ref}}\). Equation (19d) then becomes

\[
\|A_*-A^{(384)}\|_{E_{1.11}}
\le C_{TU}(1.12,1.11)
\left[C_K\eta_{384}+M_K\sum_j|\Delta a_j^{\rm ref}|\right]
+\varepsilon_{\rm rec}^{(384)}
<\boxed{2.247353491\times10^{-9}},
\tag{19j}
\]

with \(\varepsilon_{\rm rec}^{(384)}<1.906401262\times10^{-12}\). The refined transform uses 4,096 samples and 1,792 retained coefficients, with the same smooth quadrature. The source reference and exact normalization remain unchanged. This provides a sharper density error budget for the subsequent Hessian witness; it does not itself certify a Hessian sign.

## CDF perturbation input

Let \(\varepsilon_A\) denote the density error from (19d), and use \(A^{\rm new}\) as the reference polynomial in the CDF computation. The terminal mass transport can now use the same regular endpoint normalization as the [batch-35 CDF construction](finite-beta-cdf-enclosure-35.md), with the new domain \(E_s\). Write

\[
F_A(t)=\int_0^t\sin^2u\,A(\cos u)\,du=t^3G_A(t),
\]

\[
f_A(q,\phi)=q^3G_A(q\phi)-G_{\rm sc}(\phi),
\quad
F_{\rm sc}(\phi)=\phi-\tfrac12\sin(2\phi)
=\phi^3G_{\rm sc}(\phi).
\tag{20}
\]

These functions include their removable values at the origin. If every Newton disk under consideration satisfies

\[
|\operatorname{Im}(q\phi)|\le H<\log s,
\tag{21}
\]

then \(\cos(uq\phi)\in E_s\) for all \(0\le u\le1\). The exact perturbation formula

\[
\delta G(t)=\int_0^1u^2\operatorname{sinc}^2(ut)
\delta A(\cos ut)\,du
\tag{22}
\]

therefore gives the endpoint-uniform bounds

\[
\boxed{\quad
|\delta f(q,\phi)|\le\frac{|q|^3\cosh^2H}{3}\,\varepsilon_A,
\qquad
|\delta f_q(q,\phi)|\le |q|^2\cosh^2H\,\varepsilon_A.
\quad}
\tag{23}
\]

No density derivative estimate is needed for these two perturbations. Given a fixed interval-Newton inverse \(\alpha\), multiply (23) by \(|\alpha|\) and add the results to the reference residual and contraction bounds. The positive-mass branch, its gluing, and its analytic endpoint descent can then be certified directly for the exact equilibrium.

For the angular transport \(\chi(\cos\phi)=b\cos(q\phi)\), the exact derivative is

\[
\chi'(x)=
\frac{2b\operatorname{sinc}\phi}
{q\operatorname{sinc}(q\phi)A(\cos(q\phi))}.
\tag{24}
\]

Thus interval root bounds and the density enclosure from (17) also control \(\chi'\). A strict positive lower bound for \(\operatorname{Re}\chi'\) on a filled convex transport ellipse would imply injectivity and a nonvanishing divided difference there. That derivative bound is an additional computation, not a consequence of density analyticity alone.

The force-domain condition used for (17) is a mixed condition with the old real density interval. The eventual positive-mass contour still requires complete product-divisor clearance for **all pairs** of transported points. A certificate only for the mixed domain does not replace that full pair-domain test.

## Off-cut continuation if a larger domain is needed

The selected bootstrap is sufficient whenever the CDF image fits in some \(E_s\) with \(s<1.12\). A separate path-domain formula remains available if that condition fails.

Let \(\Omega\subset\mathbb C\setminus[-1,1]\) attach to the existing analytic density domain, and define

\[
w=x+\sqrt{x^2-1},\qquad |w|>1,
\qquad S_A(v)=\sum_{j\ge0}a_jv^j.
\tag{25}
\]

Require that \(\Omega\) avoid all six shifted cuts \(a/b+[-1,1]\), with the physical branches \(Q_a\), and that the smooth mixed domain \(b(\Omega-[-1,1])\) avoid all remaining force poles. Then

\[
F_A(x)=-K_A(x)-z_0S_b(x)
\]

is well defined by the original real density integral, and the Chebyshev identity gives

\[
\boxed{\quad
A(x)=\frac{2[F_A(x)-w^{-1}S_A(w^{-2})]}{w-w^{-1}}.
\quad}
\tag{26}
\]

It agrees with the known density on the overlap and supplies its continuation on \(\Omega\).

For a compact path domain suppose

\[
|w|\ge W>1,\quad |w-w^{-1}|\ge D_w>0,
\quad |Q_a(x)|\le q_a<1,
\quad |R(b(x-y))|\le M_\Omega.
\tag{27}
\]

Construct \(A^{\rm cont}_{\rm ref}\) using (26), with the reference coefficients and source inserted into the **force-side** formula for \(F_A\). The same joint correction budget and (7) then give

\[
\boxed{\quad
\|A_*-A^{\rm cont}_{\rm ref}\|_\Omega
\le\frac{2\eta}{D_w}
\max\left\{
\|S_b\|_\Omega,
\frac{\tfrac12\sum_a|r_a|q_a^3+BM_\Omega/4+W^{-3}}{\rho^2}
\right\}.
\quad}
\tag{28}
\]

This reference continuation is not automatically the finite polynomial \(A^{\rm ref}\). Precisely,

\[
A^{\rm cont}_{\rm ref}(x)
=A^{\rm ref}(x)
-\frac{2\mathcal R^{\rm ref}(x)}{w-w^{-1}}.
\tag{29}
\]

Using the polynomial in place of the force-side continuation outside the old ellipse would omit this residual term. Near \(x=\pm1\), (28) loses its denominator margin and the finite-reference expression can have a spurious singular term. The inner coefficient ellipse or the bootstrap (17) treats those removable endpoint regions directly. A path-domain cover can glue that inner enclosure to (28) on their overlaps.

The residual and reconstructed-density bounds are now complete. The remaining terminal transport targets are the Newton-disk image condition (21), CDF contraction and gluing, and the transport derivative and full pair-divisor bounds. All source and density perturbations needed for those steps are explicit above; no conditional-to-physical cycle or outer-stationarity conclusion is included.

Reproduce the new residual and reference reconstruction with

~~~sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-terminal-density-bootstrap-40.py
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-terminal-density-bootstrap-40.py --refine
~~~
