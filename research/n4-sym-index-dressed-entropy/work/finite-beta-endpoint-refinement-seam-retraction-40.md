# Endpoint refinement after fixing the bulk path

Date: 2026-10-25. Endpoint matching tolerances can be reduced after a fixed-stage bulk cell path and its inverse have been selected. The compactness proof of that inverse is uniform over admissible endpoint refinements with the same compact-interior data. This removes a circular dependence on endpoint-window choices.

There is a separate persistent error that endpoint refinement cannot reduce. A fixed geometric contour detour leaves its conditional averaged force, while a fixed microscopic parameter detour leaves the explicit optical mismatch \(-2\pi i\Delta c/a\). Thus sending the complete fixed-stage residual to zero while preserving the same bulk path requires that path to match the exact coupling on the exact coarse contour.

The second part gives a nonlinear exact-seam retraction for arbitrary small exterior displacements admitting a physical \(C^{1,\alpha}\) acoustic extension plus a weighted optical extension. Its constants are uniform in rank at a fixed exact seam radius. The [paired canonical-jet estimate](finite-beta-paired-logarithmic-seam-jet-40.md) extends this sufficient theorem to its specified \(z/\rho(z)\) endpoint jets. Neither result asserts closure of the nonlinear forcing in the full regular-flux norm.

The new deductions await separate independent review. The complete source and the original regulator are retained throughout.

## What is held fixed

Fix a stage \(M\), a coarse contour, and the selected cell branches on its compact interior. Let \(A\) denote the radius used for the approximate acoustic endpoint correction and \(R\) the radius of the block subsequently solved exactly. These are independent choices.

At a fixed acoustic radius, [maximum-force matching](finite-beta-all-rank-max-force-matching-36.md) has the form
\[
f_N=b_N+e_N(A),
\qquad
\|e_N(A)\|_\infty
\le \epsilon_{M,N}(A)
+C_M\frac{\log^2(2+A)}A,
\qquad
\epsilon_{M,N}(A)\longrightarrow0.
\tag{1}
\]

The persistent term \(b_N\) is sampled from the selected bulk data. For the [cell-parameter detour on the exact contour](finite-beta-cell-parameter-detour-39.md),
\[
b_{p,s}(t)
=-\frac{2\pi i\Delta_p(t)}{a(t)}c_{p,s},
\qquad \operatorname{supp}\Delta_p\Subset(0,1).
\tag{2}
\]
For the geometrically detoured matching construction, it is the corresponding conditional averaged force. When the exact contour and exact matching coupling are used, \(b_N=0\).

Equation (1) is an endpoint refinement statement at a fixed bulk path. Given any target \(\eta>0\), first choose a finite \(A\) so that the displayed cutoff term is at most \(\eta/2\), and then increase the rank so that \(\epsilon_{M,N}(A)\le\eta/2\). No change to the selected compact-interior cell family is involved.

## Exact seam correction does not prevent refinement

For the parameter-detour construction, (2) vanishes in fixed endpoint neighborhoods. Thus on a fixed exact seam block \(I(R)\),
\[
\|f_{N,I(R)}\|_\infty\le\eta
\tag{3}
\]
after the preceding choices. The partial Newton solve and [nonlinear transfer estimate](finite-beta-phase-seam-transfer-37.md) give
\[
f_{N,I(R)}^{\rm part}=0,
\qquad
\|f_{N,E}^{\rm part}-f_{N,E}\|_1
\le2\|f_{N,I(R)}\|_1
\le2|I(R)|\eta
\tag{4}
\]
at sufficiently large rank. Hence the extra error after exact elimination is at most
\[
(1+2|I(R)|)\eta
\tag{5}
\]
in maximum norm. A desired final endpoint tolerance is obtained by choosing the initial \(\eta\) smaller by this fixed finite factor.

The same construction permits a growing exact radius. Choose successive finite radii \(R_k\to\infty\), target errors \(\eta_k\downarrow0\), and acoustic radii \(A_k\) making the right side of (5) at most \(\eta_k\). Choose rank thresholds only after these finite data are fixed, enforcing both the convergence in (1) and
\[
A_k,R_k\le(\log N)^{1/4}.
\tag{6}
\]
Using each finite choice until the next threshold gives every sufficiently large integer rank. It preserves the existing endpoint relative-strain and divisor estimates.

This diagonal construction supplies convergence to zero of the endpoint error. It does not supply an arbitrarily prescribed rate in \(N\); the fixed-radius convergence in (1) remains qualitative.

## Persistent bulk error

For the cell-parameter detour, put
\[
b_*=\max_{p,s,t}|b_{p,s}(t)|.
\tag{7}
\]
The maximum is over its fixed compact support. Compact-interior matching and the density of cell centers give
\[
\liminf_{N\to\infty}\|f_N\|_\infty\ge b_*.
\tag{8}
\]

Endpoint joining changes no compact-interior cell at sufficiently large rank. Its remote force contribution tends to zero. The exact seam correction also has vanishing effect there: it has \(O_M(R)\) supported coordinates of displacement \(O_M(R\eta/[N\log^2N])\), and the normalized interaction with a fixed separated compact patch is smooth. Thus (8) remains true after partial exactness.

Combining (1)–(5) with endpoint tolerances tending to zero yields
\[
\boxed{
\lim_{N\to\infty}\|f_N^{\rm part}\|_\infty=b_*
}
\tag{9}
\]
for the parameter-detour construction. In particular, the endpoint radius cannot eliminate a nonzero \(\Delta_p\)-mismatch. The analogous fixed-contour averaged-force error is likewise not removed by a seam-only refinement.

If the bulk path uses the exact matching coupling and exact coarse contour, then \(b_*=0\). Only in this case does the present fixed-path refinement give arbitrarily small complete residuals at the fixed stage. An inverse selected for a nonzero detour cannot be treated as an inverse selected for every smaller detour.

## Uniformity of the selected inverse under endpoint refinement

Assume the frozen Bloch and scalar coarse hypotheses used in [fixed-stage compactness](finite-beta-variable-cell-compactness-39.md). Consider any class of endpoint-refined arrays with:

* the same limiting compact-interior contour, cell paths, and color data;
* identical compact-interior placement at sufficiently large rank, apart from the existing uniform vanishing assembly error;
* uniform fixed-stage vector guards and a common endpoint sector;
* endpoint changes supported in a mass collar tending uniformly to zero;
* a uniform bound on the complete maximum force.

The actual constructions satisfy these requirements when their allowed slow windows satisfy (6), the endpoint tolerances are bounded, and their fixed-radius errors have passed the selected rank thresholds. The optical join is unchanged; the acoustic and exact seam corrections have vanishing relative strain. All geometric constants in these statements can be fixed before the final endpoint tolerance is chosen.

Then there are \(B_M<\infty\) and a rank threshold, uniform over this admissible class, such that
\[
\boxed{
\left\|\left.J_N\right|_{\mathbf1^\perp}^{-1}\right\|_2\le B_M.
}
\tag{10}
\]

The proof is the same compactness contradiction with the window choice allowed to vary along the contradiction sequence. Compact bulk localization uses the same frozen margin. [Seam nonconcentration](finite-beta-seam-nonconcentration-39.md) has uniform constants from the common guard and sector. The bounded-force Fourier tests have the same coarse weak limit, because all refinements disappear on compact bulk sets and their shrinking collars have vanishing mass against a bounded-force near-kernel. Coarse injectivity then excludes a normalized near-kernel. None of these steps selects an acoustic cutoff after seeing the candidate vector.

Thus \(B_M\) may be chosen for the refinement class before making the endpoint error smaller than a subsequent fixed-stage target. This does not give uniformity under a change of bulk cell path, nor a stage-uniform bound on \(B_M\). It also does not upgrade the maximum-force estimate (1) to a Hölder or flux-jet residual estimate.

## A sufficient norm for an arbitrary exterior move

Let the base array already satisfy \(f_I=0\), with exact radius \(R\). Put \(\ell=\log N\), and assume \(1\le R\le\ell^{1/4}\). The radius may be fixed at this stage, as in the all-rank construction with \(R=R_M\).

Suppose an exterior displacement is the restriction of a full vector
\[
v=A+\xi.
\tag{11}
\]
The acoustic part is a periodic physical displacement with shared seam values. For nearest-image differences \(d_{ij}\) in local patches, suppose there are complex derivatives \(D_i\) such that
\[
\begin{gathered}
\|A\|_\infty+\|D\|_\infty\le K,\\
|A_i-A_j-D_i d_{ij}|
\le K|d_{ij}|^{1+\alpha},
\qquad0<\alpha<1,
\end{gathered}
\tag{12}
\]
with the corresponding bounded physical Lipschitz estimate globally. These are physical \(C^{1,\alpha}\) Whitney estimates on the actual complex folded contour, not estimates in the degenerating mass coordinate.

For the optical part, assume
\[
|\xi_i|\le\frac{B}{NL_i^2}
\quad\text{near each seam},
\qquad
|\xi_i|\le\frac BN
\quad\text{in the compact bulk},
\tag{13}
\]
where \(L_i=1+\log[(N/M)/(1+j_i)]\) is the established local endpoint logarithm. Common translations may be removed after the construction; (13) refers to the indicated representative.

The optical local guard gives
\[
\|\xi\|_{\rm strain}\le C_MB,
\qquad
\sup_i\frac1N\sum_{j,n}
\frac{|\xi_i-\xi_j|}{|r_i-r_j-n|^2}\le C_MB.
\tag{14}
\]
The notation \(\|\cdot\|_{\rm strain}\) is the supremum of the pair displacement divided by every vector-image gap. The proof is the same cancellation of the two logarithmic factors used for the [cell derivative corrector](finite-beta-optical-corrector-strain-38.md), together with the compact-interior cell guard.

The acoustic part has a rank-uniform Jacobian bound:
\[
\boxed{\|JA\|_\infty\le C_{M,\alpha}K.}
\tag{15}
\]
For its singular part, subtract \(D_i d_{ij}\). The leading reciprocal sum is the base cotangent force times a bounded coefficient. That force is bounded because the complete force is bounded and its Gaussian and full smooth parts are bounded. The remaining local nearest-image sum is bounded by
\[
\frac{C K}N\sum_{\substack{j\\\text{local nearest image}}}|d_{ij}|^{\alpha-1}.
\]
The global guard bounds this uniformly in rank: after writing the mass-index separation as \(m\), its singular part is bounded by
\[
C_MK\,N^{-\alpha}
\sum_{m=1}^{N/2}
\frac{[1+\log(2N/m)]^{1-\alpha}}{m^{1-\alpha}}
\le C_{M,\alpha}K.
\tag{16}
\]
Nonnearest images and separated pairs are treated by the analytic cotangent remainder and its convergent derivative expansions; the displayed fractional-power estimate is not summed over all integer images. The complete source is bounded directly. Equations (14)–(16) imply
\[
\boxed{
\|v\|_{\rm strain}\le C_{M,\alpha}(K+B),
\qquad
\|(Jv)_I\|_\infty\le C_{M,\alpha}(K+B).
}
\tag{17}
\]

## Linear and nonlinear seam continuation

Normalize \(K+B\le1\), and write
\[
H=-J_{II}^{-1}J_{IE},
\qquad
T=J_{EI}J_{II}^{-1},
\qquad
\mathcal S=J_{EE}-J_{EI}J_{II}^{-1}J_{IE}.
\tag{18}
\]
The linear seam continuation \(v^\sharp=(Hv_E,v_E)\) satisfies
\[
v_I^\sharp-v_I=-J_{II}^{-1}(Jv)_I.
\]
Consequently
\[
\boxed{
\|v^\sharp-v\|_\infty
\le C_{M,\alpha}\frac{R}{N\ell^2},
\qquad
\|v^\sharp-v\|_{\rm strain}
\le C_{M,\alpha}\frac R\ell.
}
\tag{19}
\]

For a sufficiently small \(\epsilon_{M,\alpha}>0\), independent of rank, every \(|\epsilon|\le\epsilon_{M,\alpha}\) admits an exact nonlinear seam continuation of the exterior move \(\epsilon v_E\):
\[
x(\epsilon)=\epsilon v+k(\epsilon),
\qquad \operatorname{supp}k(\epsilon)\subset I,
\qquad f_I(r+x(\epsilon))=0,
\tag{20}
\]
with
\[
\boxed{
\|k(\epsilon)\|_\infty
\le C_{M,\alpha}\frac{R|\epsilon|}{N\ell^2},
\qquad
\|x(\epsilon)\|_{\rm strain}
\le C_{M,\alpha}|\epsilon|
+C_{M,\alpha}\frac{R|\epsilon|}{\ell}.
}
\tag{21}
\]

To justify the inverse used here, the acoustic map changes the tangent at seam \(j\) by \(1+\epsilon D(z_j)\). It can therefore give different limiting phases at different seams. Rotate each seam row block by its own new unit phase. Inside that block, (12) makes the additional angular variation vanish on the microscopic collar; the optical part has vanishing endpoint strain. Interactions between different seams have bounded row cost. The same exterior-annulus diagonal-dominance proof hence gives the principal inverse \(C_{M,\alpha}R/(N\ell^2)\). A single unrotated tangent phase is not assumed after the acoustic move.

The raw seam force is \(O_{M,\alpha}(|\epsilon|)\) by (17) and the quadratic estimate below. The principal-block Newton map has contraction factor
\[
C_{M,\alpha}\frac{R^2|\epsilon|}{\ell}=o_M(1),
\]
and proves (20)–(21). Source-tube preservation follows by also bounding \(\|A\|_\infty\) in (12). Final common trace centering has no effect on force, strain, or pair clearance.

## Rank-uniform reduced quadratic estimate

For the acoustic part alone, the cotangent remainder requires a signed cancellation. In the rational singular term write
\[
\delta_{ij}=\frac{\epsilon(A_i-A_j)}{d_{ij}},
\qquad
\frac1{d_{ij}+\epsilon(A_i-A_j)}
-\frac1{d_{ij}}
+\frac{\epsilon(A_i-A_j)}{d_{ij}^2}
=\frac1{d_{ij}}\frac{\delta_{ij}^2}{1+\delta_{ij}}.
\tag{22}
\]
Subtract the coefficient \((\epsilon D_i)^2/(1+\epsilon D_i)\) in the last factor. Its reciprocal sum is again controlled by the bounded base cotangent force. By (12), the remainder is bounded by \(C|\epsilon|^2K^2|d_{ij}|^{\alpha-1}\), summable uniformly by (16). Thus
\[
\|f(r+\epsilon A)-f(r)-\epsilon JA\|_\infty
\le C_{M,\alpha}|\epsilon|^2K^2.
\tag{23}
\]
Taking absolute values before this subtraction would introduce a false logarithmic rank loss.

The cross term with \(\xi\) is bounded by the second estimate in (14); its pure quadratic term has the usual summable inverse-cube bound. The supported correction \(k\) has the optical envelope (13) with coefficient \(O(R|\epsilon|)\). Its squared inverse-cube contribution is at most \(C R^2|\epsilon|^2/\ell\), while its cross term with \(A\) is at most \(C R|\epsilon|^2\). Therefore, writing
\[
Q(x)=f(r+x)-f(r)-Jx,
\]
one obtains
\[
\|Q(x(\epsilon))\|_\infty
\le C_{M,\alpha}
\left(1+R+\frac{R^2}{\ell}\right)|\epsilon|^2.
\tag{24}
\]
All smooth-source remainders are bounded by their complete second derivative and the displacement norm. The Gaussian has no quadratic remainder.

The exact block equations give
\[
f_E(r+x(\epsilon))-f_E(r)
=\epsilon\mathcal Sv_E+Q_E(x)-TQ_I(x).
\tag{25}
\]
Using \(\|T\|_{1\to1}\le2\), \(|I|=O_M(R)\), and \(R\le\ell^{1/4}\), this proves
\[
\boxed{
\|f_E(r+x(\epsilon))-f_E(r)
-\epsilon\mathcal Sv_E\|_\infty
\le C_{M,\alpha}(1+R)^2|\epsilon|^2.
}
\tag{26}
\]

For a fixed exact radius \(R=R_M\), (21) and (26) are genuinely uniform in rank. If the exact radius grows at the fixed stage, the displayed \(R\)-dependence is retained. No bounded maximum-norm transfer independent of the seam radius has been inserted.

## What is still needed for Newton closure

The conclusion does not turn the Euclidean inverse (10) into a strain inverse. Even the uniform real half-Laplacian maps a bounded step forcing to a displacement whose derivative has a logarithmic singularity. Thus an \(L^\infty\)-forcing bound alone does not give a rank-uniform relative-strain bound.

There is also a specific endpoint-domain limitation. The [forced coarse flux inverse](finite-beta-coarse-forced-flux-inverse-40.md) records its regular derivative as a sum of seam logarithms and a Hölder remainder. Even its special case with a nonzero ordinary regular derivative can produce
\[
q-u_j\rho=D_j(z-z_j)+\cdots,
\qquad
u-u_j\sim\frac{D_j(z-z_j)}{\rho(z)}.
\tag{27}
\]
Since \(\rho\) grows logarithmically, the derivative of this displacement can behave like \(1/\log|z-z_j|\). It need not satisfy the physical \(C^{1,\alpha}\) hypothesis (12). The [paired canonical-jet addendum](finite-beta-paired-logarithmic-seam-jet-40.md) proves the required maximum-norm endpoint cancellation for a shared two-sided \(z/\rho(z)\) jet plus a controlled physical \(C^{1,\alpha}\) remainder. A general regular-flux iteration still requires a compatible bound for the nonlinear output in its forcing norm; neither a bounded-strain claim nor the present maximum-norm remainder proves that closure.

Finally, decreasing the endpoint maximum-force error does not by itself decrease that error in a Hölder or regular-flux norm. To obtain exact critical arrays, a complete Newton argument must control the actual residual and the inverse output in compatible norms, eliminate any persistent bulk mismatch in (9), and keep the resulting norm ball inside the guarded physical domain. These are the remaining conditions; endpoint tolerance and the fixed-path inverse constant can already be ordered without circularity as proved above.
