# Sparse original mark and actual endpoint

Date: 2026-10-22. The exact original trace can be eliminated before estimating a mixed physical core, including when there is only one marked coordinate. The unmarked mean has quadratic coefficient \(r+q\), rather than \(M\). This supplies an active scalar allowance but does not by itself establish the required signed core estimate on the actual finite arc. In particular, one original mark has a nonintegrable absolute Fourier tail whenever its true endpoint currents are nonzero. This note records the exact reductions, a concrete obstruction to the existing incomplete-Gaussian symbol bound, and the remaining signed estimate. It does not claim a whole-line formula controls a finite arc.

The earlier [mixed marked physical core](double-scalar-mixed-mark-physical-core.md) assumes a macroscopic marked population in its Fourier-tail argument. The [quadratic endpoint tail](double-scalar-quadratic-endpoint-tail.md) explains the vector zeros used below. The [compact light core](squashed-geronimus.md) supplies the signed finite-section estimate away from the endpoint saddle band. No previous note is modified here.

## Actual trace elimination

Let
\[
n=r+h,\qquad q=M-n,\qquad k=M-h=r+q,
\qquad \zeta=e^{-i\theta},\quad 0<\theta<\pi/2.
\tag{1}
\]
The original marked coordinates are \(x_i=\zeta u_i\), with \(u_i\in I=[-R,R]\) and \(\sum_i u_i=0\). The \(h\) central auxiliary coordinates are unmarked. Their actual current, denoted \(\Gamma_B^h\), includes its prescribed roofs, connectors and other surviving faces. The normalization remains \(1/(r!h!)\).

Retain the full physical Gaussian
\[
\exp\left[-\pi iM\sum_{a=1}^{n}w_a^2
+\pi i\left(\sum_{a=1}^{n}w_a\right)^2
+2\pi C\sum_{a=1}^{n}w_a\right].
\tag{2}
\]
The two vector determinants, every light factor, the common source fields, and the original all-\(N\) collective filter stay inside the density. A conditional evaluation does not replace that source by a rank-\(h\) source.

Write \(H_r(u_1,\ldots,u_r)\) for the complete \(1/h!\)-normalized unmarked current, including the marked Gaussian, marked vector factors and full source. Whenever the actual joint contour guards make this current analytic near \(I^r\), the original trace current is exactly
\[
\mathcal J_{r,h}
=\frac{1}{r!}\int_{I^r\cap\{\sum u_i=0\}}
H_r(u)\,d\mathcal H^{r-1}(u),
\tag{3}
\]
up to the inherited unit-modulus transported orientation. For \(r\ge2\), this is the ordinary integral over
\[
\mathcal P_r
=\left\{(u_1,\ldots,u_{r-1})\in I^{r-1}:
-\sum_{i<r}u_i\in I\right\},
\qquad
d\mathcal H^{r-1}=\sqrt r\,d^{r-1}u.
\tag{4}
\]
Every face \(u_i=\pm R\) and \(\sum_{i<r}u_i=\pm R\) remains. No original marked coordinate has been moved to a complex curtain in obtaining (3)–(4).

For one mark there is no integral to estimate in that coordinate:
\[
\boxed{\mathcal J_{1,h}=H_1(0).}
\tag{5}
\]
Thus the remaining actual integral contains
\[
\frac1{h!}\int_{\Gamma_B^h}
e^{-\pi iM\sum_jz_j^2+\pi i(\sum_jz_j)^2+2\pi C\sum_jz_j}
\Delta_b(z)\Delta_{1/b}(z)
\prod_{j=1}^{h}
2\sinh(\pi b z_j)\,2\sinh(\pi z_j/b)
\,\mathcal F_N(0,z;\mathrm{external})\,d^hz.
\tag{6}
\]
Here \(\mathcal F_N\) denotes the inherited remaining factors, with their original physical arguments. The displayed extra vector numerator comes from the single original root at zero; it is not a new light pole or an extra FI mark.

## Exact finite-interval mean

For this paragraph only, suppose the unmarked current is the straight physical interval \((\zeta I)^h\). The same calculation applies to a cleared bulk that has actually been restored to this interval; it does not restore uncleared boundary rows or complex endpoint curtains by assertion.

Set \(y_j=\mu+v_j\), with \(\mu=h^{-1}\sum_jy_j\) and \(\sum_jv_j=0\). The exact domain and Jacobian are
\[
\begin{aligned}
-R&\le\mu\le R,\\
\mathcal D_\mu
&=\left\{v\in\mathbb R^h:
\sum_jv_j=0,\ -R-\mu\le v_j\le R-\mu\right\},\\
d^hy&=\sqrt h\,d\mu\,d\mathcal H^{h-1}(v).
\end{aligned}
\tag{7}
\]
On the original marked trace, the quadratic exponent is exactly
\[
\boxed{
-\pi i\zeta^2
\left[M\sum_{i=1}^r u_i^2
+M\sum_{j=1}^{h}v_j^2
+h(r+q)\mu^2\right].
}
\tag{8}
\]
The linear physical scalar becomes \(2\pi C\zeta h\mu\). The unmarked vector determinants depend only on \(v_i-v_j\). The marked–unmarked vector factors and the complete source are evaluated at the actual coordinates \(\zeta u_i\) and \(\zeta(v_j+\mu)\).

Equations (7)–(8) express the actual integral as a finite mean integral of signed fixed-trace relative integrals on \(\mathcal D_\mu\). The mean modulus supplied by the Gaussian is
\[
e^{-\pi\sin(2\theta)h(r+q)\mu^2}.
\tag{9}
\]
For \(q\ge1\), this is stabilizing even at \(r=1\). For \(r+q=0\) it is flat, and for \(r+q<0\) it grows, but only over the actual finite range \(|\mu|\le R\).

The endpoint restriction is substantive. The centered relative interval is \([-R-\mu,R-\mu]\); one of its widths tends to zero as \(\mu\) approaches an endpoint. The old compact theorem, which requires both endpoint distances to exceed its fixed local radius and Fourier cutoff, cannot be applied uniformly to all these intervals. Extending the mean integral to a whole line changes the current precisely in the regime still needing control.

## Active scalar allowance

On the fixed period neighborhood, the marked–unmarked vector factors obey
\[
\prod_{i,j}
\left|2\sinh[\pi b\zeta(u_i-v_j-\mu)]
\,2\sinh[\pi\zeta(u_i-v_j-\mu)/b]\right|
\le
e^{C rh+C h\sum_i|u_i|+Cr\sum_j|v_j|+Chr|\mu|}.
\tag{10}
\]
This isolates the mean dependence; it is not permission to take absolute values of the large relative signed core.

If \(k=r+q>0\), completing the mean square gives
\[
\sup_{\mu\in\mathbb R}
\{-c h k\mu^2+C h r|\mu|\}
\le C h\frac{r^2}{r+q}.
\tag{11}
\]
For \(q\ge0\), or more generally \(r\ge2|q|\) when \(q<0\), this costs at most \(CNr\). The regime not covered by this comparison has \(q<0\) and \(r<2|q|\). It therefore has only \(O(f)\) original marks when \(|q|=O(f)\). The direct finite-range bound is then
\[
\sup_{|\mu|\le R}
\{-c h(r+q)\mu^2+C h r|\mu|\}
\le CN|q|(1+R^2).
\tag{12}
\]
Thus the unmarked mean itself does not force an \(Nh\) action allowance. The physical deterministic linear scalar is retained separately; for \(|C|=O(f/\beta)\), its finite-range cost is \(CNfR/\beta\).

For bounded \(r=O(f)\), a valid conditional signed estimate with extra cost \(CNr+CrX\) would fit the active deterministic and source budget. For larger \(r\), that temporary cost can be useful in a Fourier tail only if the marked roofs and true endpoints supply the corresponding decay. Equations (11)–(12) establish the scalar comparison, not the required conditional signed estimate.

## Original Fourier endpoint

The actual product Fourier transform in one original marked coordinate is
\[
U_1(\ell)=\int_{-R}^{R}e^{-\pi i\ell u}H_1(u)\,du.
\tag{13}
\]
The full unmarked current in \(H_1\) is independent of \(\ell\). Assuming the analytic joint guards above, integration by parts twice gives
\[
\boxed{
U_1(\ell)
=\frac{H_1(-R)e^{\pi i\ell R}
-H_1(R)e^{-\pi i\ell R}}{\pi i\ell}
+O(|\ell|^{-2}).
}
\tag{14}
\]
If the two true endpoint currents are not both zero, the absolute value of the numerator has a strictly positive period average. Hence
\[
\int_{|\ell|\ge L}|U_1(\ell)|\,d\ell=\infty.
\tag{15}
\]
The conclusion concerns the original real FI integral, including every unmarked variable and its source. The unmarked Vandermonde zeros remain inside \(H_1\) and do not create extra powers of \(\ell^{-1}\). If a particular completed physical family cancels these endpoint currents, that cancellation must be proved for the full family; it cannot be inferred from a large unmarked population.

Fourier reconstruction can still use its original symmetric or regularized limit. Formula (5) evaluates this trace without imposing an inapplicable absolute-integrability requirement.

For general \(r\), a term with \(a\) marked variables on one endpoint curtain and \(r-a\) on the other has the vector-Laplace degree
\[
a^2+(r-a)^2,
\qquad
\min_a\{a^2+(r-a)^2\}
=\left\lceil\frac{r^2}{2}\right\rceil.
\tag{16}
\]
Only the marked variables supply this original-FI endpoint degree. Keeping \(h\gg r\) unmarked variables inside the amplitude does not change (16). In particular, the earlier argument absorbing an \(e^{CM^2}\) prefactor at a fixed rank-scaled cutoff cannot be repeated with bounded \(r\).

## Incomplete Gaussian symbol

The missing endpoint estimate is visible before adding light poles or source fields. Take \(b=1\), \(\zeta=e^{-i\pi/4}\), \(h=M-k\), and centered indices \(\rho_j=(h+1-2j)/2\). The exact Hubbard identity for the trace square may use the physical ray \(\xi=\zeta s\). At a fixed real \(s\), an unmarked one-body moment on the actual interval is
\[
\mathsf M_{ij}(s)
=\zeta\int_{-R}^{R}
e^{-\pi Mu^2+2\pi s u+2\pi\zeta a_{ij}u}\,du,
\qquad a_{ij}=\rho_i+\rho_j.
\tag{17}
\]
Completing this one Gaussian gives
\[
\begin{aligned}
\mathsf M_{ij}(s)
&=\frac{\zeta}{\sqrt M}
e^{\pi(s+\zeta a_{ij})^2/M}\,
\mathsf A_{ij}(s),\\
\mathsf A_{ij}(s)
&=\frac12\left[
\operatorname{erfc}\!\left(\sqrt{\frac\pi M}
(s-MR+\zeta a_{ij})\right)
-\operatorname{erfc}\!\left(\sqrt{\frac\pi M}
(s+MR+\zeta a_{ij})\right)
\right].
\end{aligned}
\tag{18}
\]
Both actual endpoints remain. After stripping the common Gaussian and centered row and column factors, the moment matrix is the usual finite Fourier matrix multiplied entrywise by \(\mathsf A_{ij}(s)\).

This symbol is not bounded uniformly in rank in the endpoint saddle band. For example, take
\[
\frac{s}{M}=R-\frac14,
\qquad
\frac{a_{ij}}M\longrightarrow\frac12,
\qquad R\ge2.
\tag{19}
\]
The first complementary-error-function argument is
\(z_M=\sqrt{\pi M}(-1/4+\zeta/2+o(1))\), and
\[
\operatorname{Re}z_M^2
=-\pi M\left(\frac{\sqrt2}{8}-\frac1{16}+o(1)\right).
\tag{20}
\]
On this fixed ray the elementary complementary-error-function asymptotic is
\(\operatorname{erfc}z=e^{-z^2}(\sqrt\pi z)^{-1}(1+O(z^{-2}))\). It gives
\[
|\mathsf A_{ij}(s)|
=\exp[cM+o(M)],
\qquad c=\pi\left(\frac{\sqrt2}{8}-\frac1{16}\right)>0.
\tag{21}
\]
The other endpoint term in (18) is exponentially smaller for the stated \(R\). Such centered indices exist when \(h=M-O(1)\).

The Hubbard Gaussian combined with the full-moment prefactor is exactly \(e^{-\pi k s^2/M}\). At (19), its logarithmic suppression is only \(-\pi kM(R-1/4)^2\). For bounded \(k\), the existing entrywise symbol estimate followed by a rank-\(h\) exterior bound would therefore introduce an \(O(M^2)\) loss that this mean weight cannot absorb. This is a concrete obstruction to that proof route. It is not a lower bound on the determinant: correlations between the entries may strongly suppress the actual signed determinant.

## Remaining signed estimate

The required new input is an estimate for the actual rank-one unmarked current in (6), or its bounded-\(r\) counterpart, uniformly through the endpoint saddle band, with the following features retained together:

* The finite arc and every surviving connector or boundary row use their actual contour prescription.
* The relative core remains signed. A generic \(e^{CM^2}\) absolute bound is insufficient when only \(O(1)\) original marks supply tail decay.
* The mean coefficient is \(r+q\), with (12) used for the small nonpositive-coefficient regime.
* The common all-\(N\) source and filter are evaluated at the original physical slots. The allowable field cost is quadratic in the common field norm plus \(O(f+r)X\), rather than \(hX\).
* Any temporary \(CNr\) loss is either active because \(r=O(f)\), or is absorbed by an established marked roof/endpoint estimate before the final bound.

Neither the whole-line Gaussian contraction nor a uniform claim about the old compact symbol supplies this input. The exact trace elimination, mean identities and endpoint obstruction above remain valid independently of whether that signed finite-arc estimate can be proved.
