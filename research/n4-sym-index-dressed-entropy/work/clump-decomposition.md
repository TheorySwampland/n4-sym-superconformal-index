# Global clump decomposition with a conditional-mean margin

Date: 2026-10-17. This note gives an exact decomposition of the original eigenvalue torus into a central compact sector, sparse conditional compact cores, and a region with a macroscopic absolute-action gap. A finite-grid cover is supplemented by a condition on the mean of each proposed core. That condition is external-only after resolving the SU trace, and ensures that every declared external particle is separated from the **conditional core mean**. It therefore removes the endpoint ambiguity of a cover based only on occupancy.

The combinatorial identity is proved in [clump-cover.md](clump-cover.md). The present note adds the mean condition, the trace measure, the exact zero-outlier normalization, and an exact switch between two fixed core widths. Its central-sector estimate uses the compact-clump theorem of [clump-contour.md](clump-contour.md), uniformly over asymmetric intervals with a fixed interior margin. The sparse conditional integrals still require their applicable local analytic estimates. This note alone does not prove a lower bound for the global index.

## Parameter and event

Choose fixed constants, independently of rank,

\[
0<\delta_1\le\frac{\delta_2}{16},\qquad
0<\delta_2<\frac1{24},\qquad
b=\frac{\delta_2}{4}.
\tag{1}
\]

Choose a uniform grid of mesh \(\eta=1/M\le\delta_1\), with \(2\delta_2=k\eta\) for an integer \(k\). One can first choose the integers and then the widths. The arcs

\[
I_j=[t_j-\delta_2,t_j+\delta_2),\qquad
t_{j+1}-t_j=\eta,
\tag{2}
\]

have length \(2\delta_2<1/3\), and all their endpoints lie on one translated grid. Let

\[
B_j=[t_j-b,t_j+b)
\tag{3}
\]

be the mean band. All arcs and bands are circular; a common short lift is used whenever they intersect.

For a configuration \(u=(u_1,\ldots,u_N)\in\mathbb T^N\), let \(C_j=\{i:u_i\in I_j\}\), \(r_j=N-|C_j|\), and let \(c_j\) be the arithmetic mean of the lifts of the particles in \(I_j\). Define the good-arc event

\[
G_j^{(s)}=\{r_j\le s,\quad c_j\in B_j\},
\qquad
U_s=\bigcup_jG_j^{(s)},\qquad U_{-1}=\varnothing.
\tag{4}
\]

The lift of \(c_j\) is the one associated with \(I_j\); membership in \(B_j\) is unambiguous. The mean condition does not depend on the threshold \(s\), so \(U_s\) is increasing.

Fix a final sparse allowance \(\kappa N\), with

\[
\kappa<\min\left(\frac1{16},\frac{\delta_1}{16\delta_2}\right),
\qquad s_* =\left\lfloor\frac{\kappa N}{4}\right\rfloor.
\tag{5}
\]

The conservative factor four reserves half of the sparse allowance for the width refinement below. In particular \(s_*/N\le1/64\).

The exact global decomposition is the disjoint measurable identity

\[
\boxed{
1=\mathbf1_{U_0}
+\sum_{s=1}^{s_*}\mathbf1_{U_s\setminus U_{s-1}}
+\mathbf1_{\mathbb T^N\setminus U_{s_*}}.
}
\tag{6}
\]

The purpose of the following construction is to express every sparse shell in (6) by unrestricted conditional core integrals, without retaining an occupancy or mean indicator on the core variables.

## Coverage of a macroscopic clump

Suppose a circular ball of radius \(\delta_1\), centered at \(a\), contains at least \(N-s\) particles. Choose the grid center \(t_j\) nearest \(a\). The selected particles lie within distance \(\delta_1+\eta/2\) of \(t_j\), hence in \(I_j\). At most \(s\) additional particles enter that arc. Consequently

\[
|c_j-t_j|
\le\delta_1+\frac\eta2+\frac{s}{N-s}\delta_2.
\tag{7}
\]

For \(s/N\le1/64\), (1) gives a strict upper bound smaller than \(b=\delta_2/4\). Therefore

\[
\boxed{
\{\text{some radius-}\delta_1\text{ ball contains }N-s\text{ particles}\}
\subset U_s.
}
\tag{8}
\]

It follows that the last set in (6) is contained in the no-large-ball region of [clump-gap.md](clump-gap.md), with a fixed positive exceptional fraction asymptotic to \(\kappa/4\). The absolute-action estimate there applies directly to this actual subset of the original contour. No signed-domain enlargement is used for a sparse contribution.

## Minimal cover and the external-only condition

The active good arcs remain pairwise intersecting: their occupancy sets each contain more than half of the particles. Arcs of length less than \(1/3\) then have a common short lift, and their active grid indices lie in a block of span at most \(k-1\).

The vertices-minus-consecutive-edges identity of [clump-cover.md, equation (3)](clump-cover.md) therefore applies with \(E_j^{(s)}\) replaced by \(G_j^{(s)}\):

\[
\begin{aligned}
\mathbf1_{U_s}
={}&\sum_j\mathbf1_{G_j^{(s)}}\\
&-\sum_j\sum_{d=1}^{k-1}
\mathbf1_{G_j^{(s)}}\mathbf1_{G_{j+d}^{(s)}}
\prod_{r=1}^{d-1}(1-\mathbf1_{G_{j+r}^{(s)}}).
\end{aligned}
\tag{9}
\]

For a single term take \(J=I_j\). For a pair term take

\[
J=I_j\cap I_{j+d}.
\tag{10}
\]

Declare **all** particles outside \(J\) external. Let their number be \(h\), let \(m=N-h\), and let their lifted coordinates be \(y_1,\ldots,y_h\). The core variables range over the entire power \(J^m\). The endpoint occupancies imply

\[
h\le2s.
\tag{11}
\]

Every intermediate arc in (9) contains \(J\). Once the external coordinates and the core mean \(c\) are fixed, put

\[
a_r=\#\{e:y_e\in I_{j+r}\},\qquad
T_r=\sum_{e:y_e\in I_{j+r}}y_e.
\tag{12}
\]

The occupancy and mean of that arc are exactly

\[
|C_{j+r}|=m+a_r,
\qquad
c_{j+r}=\frac{mc+T_r}{m+a_r}.
\tag{13}
\]

Thus each active or inactive factor in (9) depends only on the external variables and \(c\). It imposes no further condition on the individual core coordinates.

For SU, \(c\) is fixed by the trace and the external variables, as shown below. For U, it can be retained as an explicit outer integration variable. Within fixed external grid cells, the memberships in (12) are fixed and all mean-band conditions are affine inequalities. Inactive flags are Boolean combinations of such external inequalities; they need not be expanded into a new core indicator.

Subtracting (9) at thresholds \(s\) and \(s-1\) gives an exact representation of the shell \(U_s\setminus U_{s-1}\) with

\[
\boxed{s\le h\le2s.}
\tag{14}
\]

Indeed when \(h<s\), every occupancy test of an arc containing \(J\) is true at both thresholds. The remaining mean flags are threshold-independent, so the two terms cancel. This argument also covers possible gaps among the active good arcs.

## Uniform separation from the conditional mean

The new mean flag is what makes the external particles physically separated. Let \(c\) be the mean of the particles in the common interval \(J\). For either active endpoint arc, its additional particles also lie in an interval of length \(2\delta_2\) containing \(c\). Since there are at most \(2s\) of them,

\[
|c_j-c|
\le\frac{4\delta_2s}{N-2s}.
\tag{15}
\]

Combining this with \(c_j\in B_j\) gives

\[
|c-t_j|\le b+\frac{4\delta_2s}{N-2s}.
\tag{16}
\]

Both endpoint arcs therefore contain the interval centered at \(c\) of halfwidth

\[
d_*:=\delta_2-b-\frac{4\delta_2s}{N-2s}
\ge\frac{\delta_2}{2},
\qquad s/N\le1/64.
\tag{17}
\]

Their intersection does as well. In particular

\[
\boxed{
[c-\delta_2/2,c+\delta_2/2]\subset J,
\qquad d(y_e,c)\ge\delta_2/2\quad(e\text{ external}).
}
\tag{18}
\]

The second statement is circular distance. It follows because every external particle lies outside the common interval, whose two endpoints are at least \(\delta_2/2\) from \(c\). This conclusion would be false for an occupancy-only cover.

In the common lift, \(J\subset[c-2\delta_2,c+2\delta_2]\). Thus the conditional trace-free core is an asymmetric cube with a fixed interior margin:

\[
\sum_{i=1}^m q_i=0,\qquad q_i\in J-c,
\qquad [-\delta_2/2,\delta_2/2]\subset J-c
\subset[-2\delta_2,2\delta_2].
\tag{19}
\]

This is the domain to which a conditional compact-core estimate must be applied. No enlargement of (19) is used to bound its signed integral.

## Trace and Weyl normalization

Let \(\Phi_N(u)\) denote the full symmetric torus density, including the Vandermonde, but excluding \(1/N!\). For the index under consideration it depends only on eigenvalue differences. In independent SU coordinates,

\[
I_{SU(N)}=\frac1{N!}\int_{\mathbb T^N}
\delta_{\mathbb T}\!\left(\sum_i u_i\right)\Phi_N(u)\,d^Nu.
\tag{20}
\]

Choose compatible lifts of a common core interval and external endpoint cells. Write \(T=\sum_e y_e\). Resolving the trace gives

\[
\sum_{i=1}^m v_i=\ell-T,\qquad
c=\frac{\ell-T}{m},\qquad \ell\in\mathbb Z.
\tag{21}
\]

At fixed \(y,\ell\), the core domain is exactly

\[
\{v\in J^m:\sum_i v_i=\ell-T\}.
\tag{22}
\]

The conditional measure conversion is

\[
\int_{J^m}\delta\!\left(\sum_i v_i-(\ell-T)\right)f(v)\,d^mv
=\frac1{\sqrt m}\int_{H_m\cap(J-c)^m}f(c+q)\,dH_{m-1}(q).
\tag{23}
\]

Choosing the external labels cancels the Weyl combinatorics exactly:

\[
\frac1{N!}\binom Nh=\frac1{h!m!}.
\tag{24}
\]

After grouping external grid-cell multiplicities \(\nu_a\), the coefficient is \(\pm1/(m!\prod_a\nu_a!)\). There are at most \(Mk\) interval types. Hence, relative to the natural core factor \(1/m!\), the absolute coefficient mass at fixed \(h\) is at most

\[
\boxed{C_{\rm grid}\,\frac{M^h}{h!}.}
\tag{25}
\]

The shell subtraction changes only the fixed prefactor. Mean-band restrictions reduce external domains and do not add label factors. There are only \(O(N)\) trace branches for a fixed short interval and bounded external lifts; this is a polynomial geometric factor, not an \(e^{cN^2}\) multiplicity.

If desired, choose each external representative nearest to \(c\), giving \(|y_e-c|\le1/2\). The finite choices of lifts and their inequalities are external-only and add at most a fixed factor per external particle. For an analytic chart in which one keeps these representatives through a subsequent small recentering, the bound becomes \(1/2+\delta_1/4<5/9\), which still stays within the larger heavy-cell range used in [chamber-action.md](chamber-action.md).

For U, integrate the core mean explicitly. The elementary Jacobian is

\[
d^mv=\sqrt m\,dc\,dH_{m-1}(q),\qquad v_i=c+q_i.
\tag{26}
\]

Equations (13), (18), and the full affine cube remain valid at each \(c\). Normalized U and SU integrals of a difference-invariant density agree, but individual fixed-grid sectors need not agree. Formulas (20)–(26) keep their decompositions separate rather than identifying individual sectors through center invariance.

## Exact central-sector coefficient

The zero shell \(U_0\) has no external particles. In SU a short lift has mean

\[
c_q=\frac qN\pmod1,\qquad q=0,\ldots,N-1.
\tag{27}
\]

The short clump lift is unique up to a common integer. These are the \(N\) distinct center-related sectors; they must all be retained.

At fixed \(c_q\), the mean flags in (9) are just \(c_q\in B_j\). If two nonadjacent endpoint bands contain \(c_q\), every intermediate band contains it. Since every intermediate arc contains the common core interval, all such intermediate good-arc events are active. Therefore the terms with \(d>1\) vanish in the zero-external sector. Its exact integral is

\[
\begin{aligned}
I_{U_0}^{SU}
=\sum_{q=0}^{N-1}\Bigg[&
\sum_j\mathbf1_{B_j}(c_q)\,\mathcal C_N(I_j-c_q)\\
&-\sum_j\mathbf1_{B_j\cap B_{j+1}}(c_q)\,
\mathcal C_N((I_j\cap I_{j+1})-c_q)
\Bigg],
\end{aligned}
\tag{28}
\]

where

\[
\mathcal C_N(L)=\frac1{\sqrt N\,N!}
\int_{H_N\cap L^N}\Phi_N(q)\,dH_{N-1}(q).
\tag{29}
\]

Every interval in (28) contains \([-(\delta_2-b),\delta_2-b]\) and lies in \([-(\delta_2+b),\delta_2+b]\). Thus all these domains have a rank-independent interior margin.

The compact-completion proof in [clump-contour.md](clump-contour.md) is uniform for this family of asymmetric cubes. Its projection argument requires only bounded endpoints, a fixed box around zero, and a sparse stopping fraction small compared with the ratio of those two widths. The same Gaussian Schur increment then gives a loss \(cN(\delta_2-b)^2/\beta^2\) at the first release. Accordingly, writing \(I_{N,\mathrm{an}}^{(1)}\) for the single-center analytic sector with the physical SU measure,

\[
\mathcal C_N(L)
=I_{N,\mathrm{an}}^{(1)}
+O\!\left(|I_{N,\mathrm{an}}^{(1)}|
e^{-cN\delta_2^2/\beta^2}\right)
\tag{30}
\]

uniformly over the intervals in (28), at fixed sufficiently small \(\beta\). This use of the compact-completion theorem estimates each **actual full asymmetric cube**; it is not an inequality obtained by enlarging a signed domain.

For each \(c\), the bands containing \(c\) form a nonempty proper consecutive block, because \(2b\ge\eta\) and \(2b<1/3\). Hence their vertex-edge count is exactly

\[
\sum_j\mathbf1_{B_j}(c)
-\sum_j\mathbf1_{B_j\cap B_{j+1}}(c)=1.
\tag{31}
\]

Combining (28)–(31) gives

\[
\boxed{
I_{U_0}^{SU}
=N I_{N,\mathrm{an}}^{(1)}
\left[1+O\!\left(C_{\rm grid}
e^{-cN\delta_2^2/\beta^2}\right)\right].
}
\tag{32}
\]

All center copies have the same phase because the original density is invariant under common translation. The factor \(N\) is explicit. Comparing the single analytic sector with the original central cube of any fixed admissible smaller width gives the analogous statement with that actual single compact integral and the corresponding minimum exponential rate.

For U, (26) yields the same total central coefficient: the common-mean integral has length one and contributes \(\sqrt N\) times the induced trace integral, whereas one SU center carries its \(1/\sqrt N\) conversion. This is consistent with the factor \(N\) in (32).

## Exact narrow-width refinement

The initial cover leaves at most \(2s_*\le\kappa N/2\) external particles. Consider one conditional term, with core interval \(I=J\), core rank \(m\), and mean \(c\) fixed by (21). The margin (18) permits the narrower interval

\[
K_c=[c-\delta_1,c+\delta_1]\subset I.
\tag{33}
\]

At these fixed external parameters, the product-domain identity is exact:

\[
I^m=\bigsqcup_{A\subset\{1,\ldots,m\}}
K_c^{\{1,\ldots,m\}\setminus A}
\times(I\setminus K_c)^A.
\tag{34}
\]

After symmetry, a term with \(a=|A|\) newly external annular particles has normalization

\[
\frac1{h!a!(m-a)!}.
\tag{35}
\]

The annulus is the union of at most two intervals. Its particles are not absorbed into a wider core and are not omitted from the external count.

If \(h+a\le\kappa N\), let \(c'\) be the mean of the new narrow core. From the original core trace,

\[
c'-c=-\frac1{m-a}\sum_{e\in A}(y_e-c).
\tag{36}
\]

Since \(|y_e-c|\le2\delta_2\) on the old interval,

\[
|c'-c|\le\frac{2\kappa\delta_2}{1-\kappa}
\le\frac{\delta_1}{4},
\tag{37}
\]

after the fixed choice in (5). Thus

\[
\boxed{
[c'-3\delta_1/4,c'+3\delta_1/4]\subset K_c,
\qquad d(y_e,c')\ge\delta_1/2
\quad\text{for every new or old external particle}.
}
\tag{38}
\]

The narrow core is again a full asymmetric cube with a fixed mean margin. Old external separations remain at least \(\delta_2/2-\delta_1/4\); new annular particles supply the weaker bound in (38).

A width-choice rule may depend on any already fixed external variables and the trace branch. One may apply (34) on just that external parameter set, keeping the wider core on its complement. Such a rule introduces no indicator on the remaining core. If a local near/far-wall condition is sensitive to the mean, its buffer must include the explicit recentering allowance (37). Geometry does not by itself assert that a proposed family of local near/far estimates covers every mixed external configuration.

The label factors in (35) retain the required complexity. Interleaving old and annular labels multiplies the corresponding \(1/(h+a)!\) coefficient by at most \(2^{h+a}\); the two annular components add at most \(2^a\). Together with (25), this is bounded by a fixed constant to the total external count, times its factorial denominator. There is no \(e^{cN^2}\) combinatorial factor.

## Dense annular remainder

If the refinement reaches \(h+a>\kappa N\), then \(a\ge\kappa N/2\), since the original external count was at most \(\kappa N/2\). These are actual original core particles with \(|u_i-c|\ge\delta_1\). The old core lies in an interval of length \(2\delta_2<1/3\), so its circular pair distances equal its lifted absolute differences. Its mean is \(c\). Therefore

\[
\begin{aligned}
\sum_{i,j\in\mathrm{old\ core}}d(u_i-u_j)^2
&=2m\sum_{i\in\mathrm{old\ core}}(u_i-c)^2\\
&\ge2ma\delta_1^2
\ge c\kappa\delta_1^2N^2.
\end{aligned}
\tag{39}
\]

The pointwise estimate of [clump-gap.md, equation (5)](clump-gap.md) consequently gives this dense annular remainder a macroscopic action loss \(c\kappa\delta_1^2N^2/\beta^2\), up to the existing \(O(N^2/\beta)\) error. Choose \(\beta\) sufficiently small after \(\delta_1,\delta_2,\kappa\). Its overlap multiplicity is actually only \(O(Mk s_*)\): at a fixed labeled configuration, each cover term has a unique external set, and (34) has a unique annular set. Shell subtraction adds a factor at most two. Thus even the absolute sum of these dense remainders carries only a polynomial rank factor. The weaker bound \(e^{C_{\rm grid}N}\) would already be sufficient.

This remainder is controlled on its actual support. It need not satisfy a no-large-ball condition; the within-core variance identity (39) is the appropriate replacement.

## Output for the analytic step

The construction yields the following exact and quantitatively controlled input:

* The central compact sector has the full \(N\)-center coefficient (32), with its boundary errors compared to the same analytic sector.
* Every sparse shell has full conditional core cubes, explicit external domains, and \(s\le h\le2s\) external particles. Mean-band and occupancy flags are external-only after the trace is resolved.
* Every sparse wide-core term has separation \(\delta_2/2\) from its conditional mean. The optional narrow refinement retains separation \(\delta_1/2\) and records all annular particles.
* Both the uncovered region and a stopped dense annular region have an absolute macroscopic action gap. The latter uses (39), rather than an unsupported enlargement to the no-clump region.
* The complexity after Weyl normalization is a fixed constant to the number of external particles, with factorial denominators, apart from the explicit polynomial trace and center factors.

The remaining task is analytic: bound each allowed sparse conditional cube with its actual finite-\(\tau\) integrand and the appropriate external mass chamber. The decomposition does not replace such an integral by a bound for a different whole core, and does not supply the missing mixed-chamber estimate or a global-index lower bound by itself.
