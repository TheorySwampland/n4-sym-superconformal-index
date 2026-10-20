# Homogeneous source regularity on the period seam

Date: 2026-10-20. This note removes the special-target qualification from the source construction needed at a mixed zero/pole Bethe boundary. The saturated homogeneous numerator is holomorphic on every physical closed period-cell lift. Every partial seam numerator is also holomorphic, by using all vertices of the same seam. These statements are independent of the twist.

The subsequent [global Koszul trace construction](finite-beta-global-koszul-trace.md) uses these local statements to identify the canonical proper residue trace with the original physical index. The scope statements below record the local contribution of this note.

At a zero or pole of any multiplier, one of the physical homogeneous Bethe equations is a unit. The regular Dolbeault–Koszul source is therefore explicitly exact there, even if other multipliers are identically one. This does not assert that the unhomogenized fraction \(\Psi_{\mathbf1}\) has no pole at every such special mixed stratum. It supplies the regular complex and its primitive instead. The global construction of the physical class and its trace is treated separately; no global incidence theorem is assumed here. The deductions await independent review.

## Resolved homogeneous equation

Let \(d=N-1\), and resolve the meromorphic physical Bethe map on the compact elliptic quotient:

$$
\pi:Y\longrightarrow E^d,
\qquad
A=(A_1,\ldots,A_d):Y\longrightarrow(\mathbb P^1)^d.
\tag{1}
$$

Use a smooth resolution and pull it back to a chosen physical period-cell lift when writing the actual gamma source

$$
\Omega=\pi^*\left(\mathcal W\bigwedge_{i=1}^d d\log z_i\right).
\tag{2}
$$

For each coordinate map, put \(M_i=A_i^*\mathcal O_{\mathbb P^1}(1)\), and use its two pulled-back homogeneous sections

$$
A_i=\frac{B_i}{C_i},
\qquad
(B_i,C_i)\text{ have no common zero}.
\tag{3}
$$

These are the base-point-free pairs on the resolved space, not the unreduced theta products before resolution. The twisted and physical homogeneous equations are

$$
F_i(\kappa_i)=C_i-\kappa_iB_i,
\qquad
F_i=F_i(1)=C_i-B_i.
\tag{4}
$$

In local frames the full fraction is

$$
\Psi_{\boldsymbol\kappa}
=\frac{H}{\prod_iF_i(\kappa_i)},
\qquad
H=\Omega\prod_i C_i.
\tag{5}
$$

Thus \(H\) is locally a section of \(K_Y\otimes\bigotimes_iM_i\), with the source transition inherited from its physical lift.

## Holomorphic full numerator

For every physical lift whose center lies in

$$
|p|\le|z_i|\le1,
\tag{6}
$$

the numerator \(H\) is holomorphic.

Here is the direct valuative deduction. Let \(\nu\) be a prime-divisor order and write

$$
q_i=\nu(A_i),\qquad q_i^-=\max(-q_i,0).
$$

Since the pair in (3) has no common zero,

$$
\nu(C_i)=q_i^-.
\tag{7}
$$

If every \(q_i=0\), [finite-target source regularity](finite-beta-finite-target-regularity.md) gives \(\nu(\Omega)\ge0\). Otherwise, the closed-cell estimate proved in [the infinite-target note](finite-beta-infinite-target-regularity.md) is exactly

$$
\nu(\Omega)+\sum_iq_i^-\ge0.
\tag{8}
$$

Its proof used the full physical gamma orders, the maximum spanning-tree differential gain, and the monotone period lift within the closed radial cell. Equation (8) is a numerator inequality; the generic twist in the earlier presentation was only used to identify it with the order of a particular fraction. Combining (7)--(8) gives

$$
\boxed{\nu(H)\ge0.}
\tag{9}
$$

This applies to every polar candidate of a local physical lift, including exceptional divisors. A meromorphic section on a smooth space with no polar divisor is holomorphic. In particular, (9) remains true at \(\boldsymbol\kappa=\mathbf1\) and requires no condition on which valuation-zero multipliers specialize to one.

The claim is about holomorphic germs at the closed cell. The period shifts entering the valuation argument are determined by the actual representatives at the center. At an endpoint, particles of equal integer level may use opposite boundary representatives; the nonnegative correction remains termwise nonnegative. Its only possible equality case has distinct step-two levels, where the endpoint strictness is unchanged.

## All-vertex seam lemma

Fix a subset \(S\subseteq[d]\). On its outer seam, the coordinates in \(S\) have modulus one, and the complementary coordinates lie in the closed annulus. For every \(\boldsymbol m\in\{0,1\}^S\), the period vertex

$$
z_i\longmapsto p^{m_i}z_i
\tag{10}
$$

still lies in the physical closed cell. Work with one common local frame for each \(M_i\) on the resolved elliptic quotient. Period invariance of the Bethe map and the exact source transport imply

$$
H_{\boldsymbol m}
=\left(\prod_{i\in S}A_i^{m_i}\right)H_{\boldsymbol0}.
\tag{11}
$$

Every one of these \(2^{|S|}\) numerators is holomorphic by (9).

For a fixed divisorial valuation, choose \(m_i=1\) precisely when \(q_i<0\), for \(i\in S\). Equation (11) then gives

$$
0\le\nu(H_{\boldsymbol m})
=\nu(H_{\boldsymbol0})-\sum_{i\in S}q_i^-.
\tag{12}
$$

Using (7), this proves divisibility by the product of the seam denominator sections:

$$
\boxed{
H_{\boldsymbol0}/\prod_{i\in S}C_i
=\Omega_{\boldsymbol0}\prod_{j\notin S}C_j
\quad\text{is holomorphic at the seam.}
}
\tag{13}
$$

The expression on the right is a section of \(K_Y\otimes\bigotimes_{j\notin S}M_j\), exactly the bundle of the \(S\)-component of the homogeneous Koszul complex. The argument uses actual period vertices, not an arbitrary independent displacement of the coordinate cuts.

Equation (13) controls the potentially dangerous partial numerator at a physical mixed stratum. It does not divide by \(1-A_j\), so it is unaffected when a remaining finite multiplier is identically one on that stratum.

## Relation to the seam fraction

Let \(T_i^*\) denote pullback by the \(i\)-th period shift. At the physical denominator \(f_i=1-A_i\), exact algebra gives

$$
\left[\prod_{i\in S}(1-T_i^*)\right]\Psi_{\mathbf1}
=\frac{\Omega_{\boldsymbol0}}{\prod_{j\notin S}f_j}
=
\frac{\Omega_{\boldsymbol0}\prod_{j\notin S}C_j}
{\prod_{j\notin S}F_j}.
\tag{14}
$$

The numerator in the last expression is holomorphic by (13). Thus a seam coefficient with missing denominators has a regular homogeneous interpretation even when the unhomogenized expression has a special-target mixed pole. A convention using \(T_i^*-1\) adds the overall sign \((-1)^{|S|}\).

For \(S=[d]\), the homogeneous coefficient is simply \(\Omega_{\boldsymbol0}\) on the original gauge torus. For \(S=\varnothing\), it is the full numerator \(H\). The same lemma covers every intermediate seam, so no intermediate face needs to be discarded merely because its coefficient is more singular when written using the ratios \(A_i\).

## Explicit primitive at a mixed boundary

Write \(V=\bigoplus_iM_i\), and let \(K(F)\) be the Koszul complex with differential \(\delta\), locally normalized by

$$
\delta e_i=F_i,
\tag{15}
$$

where \(e_i\) is the local generator of \(M_i^{-1}\). The source complex is

$$
K_Y\otimes\det(V)\otimes K(F),
\tag{16}
$$

with its Dolbeault resolution and total differential \(D=\bar\partial+\delta\), using the usual total-degree signs.

If \(A_i=\infty\), then \(C_i=0\), \(B_i\ne0\), and \(F_i=-B_i\) is a unit in a local frame. If \(A_i=0\), then \(B_i=0\), \(C_i\ne0\), and \(F_i=C_i\) is a unit. On either neighborhood, define exterior multiplication by

$$
h_i=\frac{e_i}{F_i}.
\tag{17}
$$

This expression is invariant under a change of local frame for \(M_i\). Since \(F_i^{-1}\) is holomorphic there,

$$
\boxed{D h_i+h_iD=1.}
\tag{18}
$$

Consequently, for every regular \(D\)-closed source cochain \(\alpha\),

$$
\boxed{\alpha=D(h_i\alpha)}
\tag{19}
$$

on that neighborhood. The formula does not use, estimate, or divide by any \(F_j\) with \(j\ne i\). In particular, it remains valid if several other \(A_j\) are identically one and the corresponding \(F_j\) vanish on the whole mixed stratum.

There is also a single smooth primitive on any open set disjoint from the simultaneous zero locus \(Z(F)\). Choose Hermitian metrics on the \(M_i\), and let \(h\in V^*\) be the normalized metric dual of \(F\), so that \(\delta h=1\). Put \(\mu=\bar\partial h\). Then \(Dh=1+\mu\), \(D\mu=0\), and \(\mu^{d+1}=0\). Exterior multiplication by

$$
P=h\sum_{r=0}^{d}(-\mu)^r
\tag{20}
$$

therefore satisfies

$$
DP+PD=1.
\tag{21}
$$

For a \(D\)-closed regular cochain, \(P\alpha\) is an explicit smooth primitive. This avoids making a separate choice of unit equation on overlapping mixed-boundary charts.

## Scope

The simultaneous homogeneous zero set satisfies

$$
Z(F)=\{A_1=\cdots=A_d=1\},
\tag{22}
$$

and is disjoint from every zero/pole target stratum. Equations (9) and (13) ensure that the physical full and partial seam source coefficients are regular before applying the contraction. Equations (18)--(21) then make the mixed boundary locally and smoothly acyclic, including the special physical twist.

The conclusion is a statement about regular source cochains and their exactness. It does not replace an individual meromorphic residue by zero without its companion Koszul terms. To identify the physical index with a proper derived residue trace, one still needs to assemble the seam cochains into the global physical class, verify its identification near \(Z(F)\), and apply the trace with the induced orientation and normalization. Those global steps are not proved or assumed in this note.
