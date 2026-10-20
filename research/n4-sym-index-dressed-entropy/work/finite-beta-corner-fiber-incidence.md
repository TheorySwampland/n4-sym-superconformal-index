# Corner current and complete Bethe fiber incidence

Date: 2026-10-20. The full physical polyannulus corner current cannot be deformed to a positive complete Bethe fiber using only the region where every multiplier is finite and nonzero. An exact logarithmic test form detects the obstruction: its integral on the corner current is zero, while its integral on every positively oriented ordinary Bethe residue torus is one.

This is a statement about the actual physical Bethe map and ordinary homology. It does not prove that the physical index fails to equal a complete residue sum. Such an equality can still follow after additional currents are included and shown to have zero physical pairing. Rank two exhibits exactly that distinction: the missing homological charge is carried by the multiplier poles, at which the physical Bethe integrand is regular. The higher-rank question is therefore an explicit relative-cycle problem at the nonfinite target boundary, beyond the local finite-target regularity theorem. The deductions below await independent review.

## Physical map and corner current

Use the full kernel and quotient coordinates of [the current-closure note](finite-beta-bethe-current-closure.md), with \(d=N-1\), \(z_N=1\), and

$$
A_i(\mathbf z)=\prod_{j\ne i}\mathcal R(z_i/z_j),
\qquad
T_jA_i=A_i,
\qquad
T_j:z_j\longmapsto pz_j.
\tag{1}
$$

The original gauge torus is \(\mathcal A=\mathbb T^d\). For \(T\subseteq[d]\), set \(T_T=\prod_{j\in T}T_j\). The full corner current is

$$
\mathcal C=
\sum_{T\subseteq[d]}(-1)^{|T|}(T_T)_*\mathcal A.
\tag{2}
$$

The same argument works with a sufficiently small displacement of the individual gauge circles when a cut must avoid a distinguished point. The signs and logarithmic orientations are the ones in the exact current identity; no residue prescription is substituted for them.

Let \(\pi:Y\to E^d\) be a smooth resolution of the meromorphic Bethe map, and write

$$
f=(\widetilde A_1,\ldots,\widetilde A_d):
Y\longrightarrow(\mathbb P^1)^d.
\tag{3}
$$

Near the translated corner tori the multipliers are finite and nonzero, and the resolution can be chosen to be an isomorphism there. Since all corner tori project to the same gauge torus on \(E^d\), their images under \(f\), with the parametrizations used in (2), are identical.

Fix nonzero twist parameters \(\kappa_i\), and put

$$
y_i=\kappa_i^{-1},\qquad
D_i=f^{-1}\{A_i=y_i\},
$$
$$
Y^\times=f^{-1}((\mathbb C^*)^d),
\qquad
Z_\kappa=Y^\times\setminus\bigcup_iD_i.
\tag{4}
$$

Take the twist so that the corner cycles avoid the \(D_i\). For example, this holds for sufficiently small \(|\kappa_i|\), because the values of all \(A_i\) on the finitely many compact corners are bounded. The following calculation also applies along any continuation for which the same cycles remain admissible.

## Exact zero corner charge

On \(Z_\kappa\), the form

$$
\eta_\kappa=
\frac1{(2\pi i)^d}
\bigwedge_{i=1}^d
\frac{d(1-\kappa_i\widetilde A_i)}
{1-\kappa_i\widetilde A_i}
\tag{5}
$$

is a globally defined closed differential form. It is the pullback of the logarithmic generator around the target coordinate divisors \(A_i=y_i\). It depends only on the actual Bethe map, not on a choice of period representative for the physical source.

Equation (1) implies \(T_T^*\eta_\kappa=\eta_\kappa\) on every corner representative. Therefore

$$
\boxed{
\int_{\mathcal C}\eta_\kappa
=\left(\sum_{T\subseteq[d]}(-1)^{|T|}\right)
\int_{\mathcal A}\eta_\kappa
=0.
}
\tag{6}
$$

The vanishing is exact, at every rank \(N\ge2\). It is not an estimate on the physical integral.

Equivalently, the pushforward corner chain satisfies

$$
f_*\mathcal C=0
\tag{7}
$$

when all corners are represented on the elliptic quotient and mapped to the target complement. Equation (6) remains a useful test on a cut or lifted space, where the different corner representatives are kept distinct.

## Charge of an ordinary fiber

Let \(y=(\kappa_1^{-1},\ldots,\kappa_d^{-1})\) be a regular finite nonzero value, and let \(x\in f^{-1}(y)\) be an ordinary root. Choose the local residue torus

$$
\gamma_x=
\{\,|1-\kappa_i\widetilde A_i|=\epsilon_i,\quad 1\le i\le d\,\}
\tag{8}
$$

in a small neighborhood of \(x\), with positive orientation

$$
d\arg(1-\kappa_1\widetilde A_1)
\wedge\cdots\wedge
d\arg(1-\kappa_d\widetilde A_d)>0.
$$

The functions \(1-\kappa_i\widetilde A_i\) are local coordinates. Hence

$$
\boxed{\int_{\gamma_x}\eta_\kappa=1.}
\tag{9}
$$

In particular, if a homology relation inside \(Z_\kappa\) were

$$
[\mathcal C]=\sum_{x\in f^{-1}(y)}n_x[\gamma_x],
\qquad n_x\in\mathbb Z,
\tag{10}
$$

then (6) and (9) would force

$$
\boxed{\sum_x n_x=0.}
\tag{11}
$$

The actual Bethe map is dominant because the basic grid has a nonzero Jacobian. Its resolved generic fiber therefore has a positive finite degree \(D_N\). Generic fibers avoid exceptional components whose images are proper subvarieties. Applying (11) to a complete fiber with a common coefficient \(n\) gives

$$
nD_N=0,
\qquad\text{and therefore}\qquad n=0.
\tag{12}
$$

Thus the corner current cannot equal a nonzero uniform complete-fiber residue current in the finite-target complement. In particular, assigning coefficient \(+1\) to every ordinary root does not follow from the cubical annulus construction alone.

For \(N=3\), \(d=2\), the obstruction is already

$$
\int_{\mathcal C_{\{1,2\}}}
\frac{d\log(1-\kappa_1A_1)\wedge
d\log(1-\kappa_2A_2)}{(2\pi i)^2}
=0,
\tag{13}
$$

whereas each positive ordinary two-variable residue torus gives one. The nonzero basic Jacobian ensures \(D_3>0\); an exact computation of \(D_3\) is unnecessary for this contradiction. Continuous fibers at the physical target are also unnecessary: the obstruction holds at a generic twist where all ordinary roots are isolated.

## Relative boundary required by localization

The logarithmic test (5) extends across \(A_i=0\), but has a pole at \(A_i=\infty\). Thus the obstruction persists on the larger region where all multipliers are finite:

$$
Z_\kappa^{\mathrm{fin}}
=f^{-1}(\mathbb C^d)\setminus\bigcup_iD_i.
\tag{14}
$$

Passing through a zero multiplier alone cannot remove the charge in (11). A localization to a positive full fiber must either include additional cycles with compensating charge or use a relative chain that reaches a pole of at least one multiplier.

For a proposed complete fiber current

$$
\Gamma_y=\sum_{x\in f^{-1}(y)}\gamma_x,
$$

the difference \(\mathcal C-\Gamma_y\) has logarithmic charge \(-D_N\), so it is nonzero in \(H_d(Z_\kappa^{\mathrm{fin}})\). If a global deformation makes that difference null after the nonfinite target region is restored, its bounding class must be nontrivial in the relative group appearing in

$$
H_{d+1}\!\left(
Y\setminus\bigcup_iD_i,\,
Z_\kappa^{\mathrm{fin}}
\right)
\longrightarrow
H_d(Z_\kappa^{\mathrm{fin}})
\longrightarrow
H_d\!\left(Y\setminus\bigcup_iD_i\right).
\tag{15}
$$

Equation (15) is a necessary structure for such a deformation, not a construction of it. Tubes or residue chains at the multiplier-pole strata carry the missing charge. Their physical pairing must be evaluated or proved zero before they can be discarded.

This distinction is particularly relevant to [finite-target regularity](finite-beta-finite-target-regularity.md). That theorem proves holomorphy of local representatives of the resolved physical source over \((\mathbb C^*)^d\). It says nothing about the additional region that a deformation in (15) must traverse. Consequently it cannot, by itself, turn the corner current into a complete proper trace with uniform positive incidence.

## Rank-two calibration

The rank-two map is \(R:E\to\mathbb P^1\) of degree three, with exact divisor

$$
(R)=2[a]+[a^{-2}]-2[a^{-1}]-[a^2].
\tag{16}
$$

Choose a one-period annulus with a cut that avoids the points in question, and take a generic nonzero target \(y=\kappa^{-1}\). The one-form

$$
\eta_\kappa=\frac1{2\pi i}d\log(1-\kappa R)
\tag{17}
$$

has residue \(+1\) at each of the three simple inverse points \(R=y\). At a pole of \(R\) of order \(m\), it has residue \(-m\). Therefore the two multiplier-pole points have total charge

$$
-2-1=-3,
\tag{18}
$$

which cancels the three positive inverse-point charges. The annular boundary has zero total charge, exactly as in (6).

This compensation uses actual physical points. Representatives of the multiplier poles in the physical one-period annulus are

$$
z=v=p/a,\qquad z=t=a^2.
\tag{19}
$$

At \(v\), both \(W\) and \(R\) have poles of order two. At \(t\), both have simple poles. For \(\kappa\ne0\), the physical Bethe one-form

$$
\Psi_\kappa=
\frac{W(z)}{1-\kappa R(z)}\frac{dz}{2\pi iz}
\tag{20}
$$

is consequently holomorphic at both points. It is also regular at the multiplier-zero points. In the annulus with all these points deleted, the ordinary boundary relation contains both the inverse-point loops and the multiplier-pole loops. Pairing that relation with (20) makes the latter loops vanish, and only then produces the full positive inverse-point sum.

Thus rank two simultaneously satisfies both statements:

* The complete positive fiber does not represent the annular corner class inside the finite-target complement.
* The physical annular integral equals the complete positive fiber sum, because the necessary extra loops have zero physical integral.

The exact physical normalization and compact-cycle coefficients are given in [the rank-two twisted trace](finite-beta-rank-two-twisted-trace.md) and [the inverse-sheet incidence note](finite-beta-rank-two-sheet-incidence.md). The present calculation isolates the topological reason that those equal coefficients cannot be inferred solely from finite-target regularity.

## Monodromy implication and remaining step

For a connected generically finite resolved map, the regular inverse covering has transitive monodromy. Hence an integer coefficient vector that is invariant under the whole inverse monodromy is constant on the generic fiber. Equation (12) shows that a nonzero such vector cannot arise from a finite-target-only homology relation of the form (10).

This does not assert that the physical contour has access to every loop in the regular target complement. The corner may cease to be admissible along some loops, and transporting it then creates precisely the extra relative cycles that must be tracked. Nor does the logarithmic test control the pairing with a quasiperiodic physical source. It is an obstruction to one proposed cycle identification, not to every analytic formula for that pairing.

The geometric incidence issue is also explicit in [Cabo-Bizet–Li, Section 2.2.2](https://arxiv.org/html/2411.12018): the contour determines relations between local residue prescriptions, and extracting those relations geometrically is left as a separate problem. The calculation above gives an actual all-rank constraint on such relations, together with the rank-two mechanism that resolves it.

For rank three and beyond, the next task is to construct the relative boundary contribution at the multiplier-pole strata and determine its physical pairing, including intersections with cleared base loci. A proof that this contribution vanishes would support a uniform full-fiber formula; a nonzero contribution would identify the precise additional current. Neither conclusion follows from the present charge calculation alone.
