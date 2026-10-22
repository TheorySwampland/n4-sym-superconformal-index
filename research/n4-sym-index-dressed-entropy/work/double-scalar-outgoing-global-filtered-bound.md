# Global filtered bound for the complete outgoing packet

Date: 2026-10-22. The complete thirteen-packet outgoing family has a bounded four-circle representative. Its exact residue capacity keeps a fixed fraction of original roots, and every auxiliary slot in its local sector representative is far from those roots. Combining the signed sparse-core estimate with the actual dense variance therefore controls every permitted deficit of this family at one exterior scalar radius.

This closes a specified non-root residual branch of the original restoration. It does not identify that branch, or the previously controlled root-only correction, with the entire Abel restoration. The exact remaining operator is recorded below. The deduction awaits independent review.

The complete current construction is [outgoing four-level completion](double-scalar-outgoing-four-level-completion.md). The dense estimate is [macroscopic far bound](double-scalar-macroscopic-far-bound.md), and the marked-fraction extension is [marked-fraction physical core](double-scalar-marked-fraction-core.md). The scalar filters, transverse weights, and radius condition are those of [common-radius filtered assembly](double-scalar-common-radius-filtered-assembly.md).

## Exact outgoing family

Let \(r=N-D\) be the original-root count. In the positive-wall term, write \(p\ge1\) for its primitive degree and \(q=D-p\) for the residual degree. Its all-negative residual component is

$$
\mathcal J_{p,q}
=\left\langle
\frac{\Gamma_+^p\Gamma_-^q}{p!\,q!},\Omega_N
\right\rangle.
\tag{1}
$$

Here \(\Gamma_+\) surrounds the original forward nodes \(tv_i,uv_i\), while \(\Gamma_-\) surrounds the outgoing scalar images of those positive slots. These are the complete original sector boundaries, including their horizontal and angular sides. The thirteen packet assignments are the grouped residue expansion of (1), rather than thirteen separately estimated currents.

Set

$$
\begin{aligned}
A_+&=C_{\delta+\delta/32}-C_{\delta-\delta/32},\\
A_-&=C_{2\delta+\delta/4}-C_{2\delta-\delta/4}.
\end{aligned}
\tag{2}
$$

The exact joint contour identity is

$$
\boxed{
\mathcal J_{p,q}
=\left\langle
\frac{A_+^pA_-^q}{p!\,q!},\Omega_N
\right\rangle.
}
\tag{3}
$$

The deformation order and coupled source matter. The positive sector is narrowed first, and the negative sector is then narrowed with the larger radial half-width. The negative annulus contains the required \(tx,ux\) nodes and excludes original-root scalar images. When the positive sector is subsequently completed to its full annulus, the inverse images \(y/t,y/u\) lie outside its thinner band. Thus no additional seed is silently introduced.

The fixed-\(D\) outgoing sum is

$$
\boxed{
\mathcal O_{N,D}
=\sum_{\substack{p\ge1\\p+q=D}}(-1)^{p+1}\mathcal J_{p,q}
=\left\langle
\frac{A_-^D-(A_--A_+)^D}{D!},\Omega_N
\right\rangle.
}
\tag{4}
$$

For \(D>0\), the \(A_-^D\) period alone vanishes because it has no positive provider in its filled annulus. It remains useful to retain that term in the exact binomial identity.

All formulas preserve the original physical \(N\)-slot source, full pair kernel, root trace, original Fourier marks, coarea, and factorials. The physical root count remains \(r=N-D\).

## Capacity and actual support

The primitive has at most two occupied forward nodes per original root. The complete outgoing negative pool has at most three slots for every pair of positive slots. Therefore

$$
p\le2r,\qquad q\le\left\lfloor\frac{3p}{2}\right\rfloor,
\qquad D=p+q\le5r.
\tag{5}
$$

Repeated node assignments vanish by the actual double vector zero. The three-child pool includes the mixed square and both pure children; omitting its mixed member would give the wrong capacity.

Consequently every nonzero term obeys

$$
\boxed{r\ge N/6,\qquad D\le5N/6.}
\tag{6}
$$

These identities are first proved for generic separated parameters and then continued as complete grouped periods. They are not an assumption about a typical residue assignment.

On the physical dominant chemical boxes, (1) has an actual complete sector representative with all \(D\) auxiliary angles near \(+1/3\) or \(-1/3\) relative to the original compact root chart. For example, the positive and negative angular half-widths can be chosen as

$$
W_+=L_0+E+\tau_0,\qquad
W_-=L_0+2E+2\tau_0,
\tag{7}
$$

with fixed small geometric margins. The cross horizontal faces have radial guard \(\delta/4-\delta/32\); the remaining connector cases have the spare angular margin \(\tau_0\). The original-root and same-color guards are also \(c\delta\).

The far-support statement is used on these sector currents. It is not inferred by taking absolute values on the full circles in (3), which also contain central-angle points.

## Sparse and dense norm

Fix a small deficit threshold \(\kappa_0>0\). For \(D\le\kappa_0N\), keep the full mixed-orientation light source and expose only \(O(D)\) raw directions. The existing signed core has rank \(N-O(D)\). Every auxiliary slot has a fixed far action, and the exact raw kernel is estimated only on the complete guarded sector boundary.

At fixed \(\delta<c\beta\), this gives

$$
\log\frac{|\mathcal J_{p,q}|}{|\mathcal M_N|}
\le
-\frac{cND}{\beta^2}
+\frac{CND}{\beta}
+\frac{CD^2}{\beta^2}
+CD^2\log(C/\delta)
+CD\log(N/\beta).
\tag{8}
$$

All regular row coefficients are counted once. The negative-orientation monomials and the physical total-trace square remain in the source estimate. No product of independent row or triangle activities is substituted for the current.

Choose \(\kappa_0\) sufficiently small and then the temperature sufficiently small within the source margins. Equation (8) yields

$$
|\mathcal J_{p,q}|
\le|\mathcal M_N|e^{-c'ND/\beta^2},
\qquad D\le\kappa_0N.
\tag{9}
$$

For \(D\ge\kappa_0N\), use the actual angular separation between the \(r\) original roots and all \(D\) auxiliary slots. Its ordered pair variance satisfies

$$
\sum_{i,j}d_{\mathbb T}(\theta_i,\theta_j)^2
\ge c\,rD
\ge \frac c6 ND
\ge \frac{c\kappa_0}{6}N^2.
\tag{10}
$$

This step does not require a signed small-deficit core. The full regular source, physical collective filter, and complete scalar kernel can be bounded directly on the sector paths. The macroscopic far theorem gives a normalized error allowance

$$
\mathfrak L_\beta(\delta)
=C\beta+C\delta/\beta+C(1+\Lambda_{\rm cen})\delta
+C\beta^2\log(C/\delta).
\tag{11}
$$

If \(\mathfrak L_\beta(\delta)<c_0\kappa_0\), then

$$
|\mathcal J_{p,q}|
\le
\exp\!\left[(N^2-1)P_0
-c_1\kappa_0N^2/\beta^2+o(N^2)\right]
\tag{12}
$$

on the two dominant chemical boxes, uniformly for all permitted \(D\ge\kappa_0N\). The source perturbation in (11) uses the physical balance \(q=tuw/p\) when the original transverse variables are held fixed.

There is no unproved identification of \(f\) and \(D\) here: every auxiliary in (1) is far, so \(f=D\) exactly. Equation (6) is equally essential; a general large auxiliary population does not imply a macroscopic root population.

## Whole scalar torus and original filter

Every pairwise difference between the four radial levels in (2) avoids the scalar logs by \(c\delta\). Original-root factors have the same guard, and the full source span is \(9\delta/4\). Thus (3)--(4) define single-valued holomorphic periods on the narrow exterior scalar cone for every scalar phase.

The entire scalar torus can consequently be moved to one fixed \(\delta\), before any chemical angular decomposition. The original transverse extraction and the physical root Fourier operation remain unchanged. There is no joining face from a separate far-degree scalar transport.

Outside the two dominant chemical boxes, the regular-source chemical gap and the four-circle rational bound give the same type of complement estimate as (11), with changed fixed constants. Choose \(\delta\) so that its normalized allowance is smaller than the chemical gap as well.

Let

$$
A=A_1+A_2>0,\qquad
\mathcal E_N=(N^2-1)P_0+(a+b)n_3+a n_4.
\tag{13}
$$

Use the original scalar filters with midpoint charges \((\alpha_{0,i}+A_i)N^2+O(1)\). The exact reference slope is \(\alpha_{0,i}\), including the variation of the balanced nome and the transverse weight. On the sparse local part, (9) and the physical phase Hessian give the filter gain

$$
N^2[A\delta-B_{\beta,\omega}\delta^2].
\tag{14}
$$

On the dense local part and chemical complement, the exterior scalar filters have modulus at most one, so (12) and the complement gap pass directly through the extraction.

Choose a radius satisfying

$$
\delta<c\beta,\qquad
\delta<\frac{A}{2B_{\beta,\omega}},\qquad
\mathfrak L_\beta(\delta)
<c\min(\kappa_0,\gamma_{\rm chem}).
\tag{15}
$$

Then the complete filtered outgoing family obeys

$$
\boxed{
\left|
\sum_D \mathfrak F_N(\mathcal O_{N,D})
\right|
\le
\exp[\mathcal E_N-c_*N^2+o(N^2)],
\qquad c_*>0.
}
\tag{16}
$$

The sum includes every permitted deficit, since (6) makes the larger ones zero. The number of \((D,p,q)\) choices is polynomial in \(N\); exact binomial coefficient masses are at most exponential in \(N\) and do not change (16).

As in the preceding global assembly, \(B_{\beta,\omega}=O(\beta^{-4})\) on the compact high-density face family. A choice \(\delta=c\beta^5\min(1,A)\) satisfies (15) for sufficiently small temperature depending on the fixed positive dressing and geometric thresholds. At an already fixed temperature, the explicit logarithmic complement cost still restricts very small dressing. No stronger parameter range is asserted.

## Root-only extension with a macroscopic marked fraction

There is also a useful intermediate extension of the root-only result. Fix \(\eta>0\), assume \(r\ge\eta N\), and let the actual far population satisfy \(f\le\kappa_\eta N\). The common central population may then be as large as \(N-r-O(f)\).

In the physical mixed Gaussian, put \(n=r+h\), \(q=M-n=O(f)\), and choose \(\kappa_\eta\) so that \(|q|\le r/2\). The exact subset bound \(|R_I|\le rh/2\) gives

$$
\frac{|L_A^*|}{M}\le C,\qquad
\frac{|L_B^*|}{M}\le C,\qquad
|L_A^*-L_B^*|\le C_\eta f.
\tag{17}
$$

The residual Gaussian widths and coarea are bounded by constants depending on \(\eta\). The physical affine mean displacement stays inside the original source domain after choosing \(\kappa_\eta\ll\eta L_1\). Only the cleared analytic core is translated; the actual marked row paths and true endpoint currents remain.

The existing source proof therefore extends with constants depending on \(\eta\). Its high-Fourier roof count is at least \(c\eta N\), and its marked endpoint Vandermonde degree is at least \(c\eta^2N^2\); a fixed cutoff depending on \(\eta\) still absorbs its absolute tail allowance. This supplies the sparse-\(f\) local bound without requiring the total central population to be sparse.

For \(f\ge\kappa_\eta N\), the actual root/far separation gives variance at least \(c\,rf\ge c\eta\kappa_\eta N^2\). The dense theorem then applies. The same global scalar transport and filtered assembly consequently extend the root-only result to

$$
\boxed{D\le(1-\eta)N}
\tag{18}
$$

for each fixed \(\eta>0\), with temperature and radius thresholds allowed to depend on \(\eta\). This does not permit sending \(\eta\) to zero with \(N\).

## Minimal remaining restoration

The original forward-wall current has the form

$$
\mathcal A_D
=
\sum_{p=1}^D
\frac{(-1)^{p+1}}{p!\,(D-p)!}
\rho^pP_{D-p}(A^-).
\tag{19}
$$

The outgoing family replaces only its all-negative residual component:

$$
\boxed{
\mathcal V_D
=
\sum_{p=1}^D
\frac{(-1)^{p+1}}{p!\,(D-p)!}
\rho^p
\left[P_{D-p}(A^-)-\Gamma_-^{D-p}\right].
}
\tag{20}
$$

For a nonzero remaining term, \(D-p\ge1\), and at least one residual coordinate lies outside the completed all-negative component. The four-circle construction does not close this residual Abel operator.

The root-only correction \(\mathcal R_D\) is also not equal to \(\mathcal V_D\). When it is inserted into the base Abel resummation, it occurs in a current convolution with spectator factors \(P_{D-k}(C)\). Those spectators retain their original source couplings and pole prescriptions. A bound for \(\mathcal R_k\) alone cannot be multiplied into them without a norm on that joint current.

Even within the root-only family, the range \(r/N\to0\) remains distinct. Its primitive capacity is at most \(2r\), so its exact bounded representative has a common-circle auxiliary population of rank at least \(N-3r\) and only \(O(r)\) other slots. Its large clump may migrate away from the original marked roots. The true root/far variance is then \(rf\), and an analytic central filter can remain near one on such a migrated clump. Neither \(Nf\) action nor a fictitious trace on those unmarked auxiliaries is available.

Thus (16) closes the full permitted deficit range of the complete outgoing thirteen-packet branch, while (18) extends the root-only range to every fixed positive marked fraction. The minimal unresolved structures are the residual Abel/spectator current (20), the genuinely vanishing marked fraction of the root-only family, and the remaining full polar signal calculation. No complete-index coefficient theorem follows by dropping any of them.
