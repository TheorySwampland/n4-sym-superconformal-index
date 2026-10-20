# A coupled cycle containing a wide scalar arc

Date: 2026-10-20. A shared cutoff constructs an explicit closed configuration-space contour, homologous to the original gauge torus, that contains the full product of any sufficiently regular increasing radial arc of the width specified below. The arc may be wider than one fifth-sector and need not satisfy fifth-periodicity. The homotopy crosses no scalar pole. Its complex Jacobian is nonzero, with a rank-independent lower bound and an upper bound whose logarithm is $O(N)$.

This removes the common-contour inclusion obstruction for the stated arc class. It does not show that the included arc dominates the signed integral. In particular, the cutoff couples the bulk motion to an outlying coordinate, so the earlier product-contour tail estimate does not automatically apply. The full physical regular source is preserved under the sufficient Fourier margin below, or the stronger meromorphic criterion of [finite-beta-coupled-regular-source.md](finite-beta-coupled-regular-source.md). The new derivation has not received independent review.

## Arc and shared cutoff

Set

$$
\alpha=\frac{2\pi}{5},\qquad
\zeta=e^{i\alpha},\qquad q=\zeta e^{-\delta},\qquad
\delta>0,
\tag{1}
$$

and choose fixed angular intervals

$$
J=[-B,B]\subset I=(-A,A),
\qquad 0<B<A<\pi-\frac\alpha2.
\tag{2}
$$

Let $h$ be a smooth odd nondecreasing real function on a neighborhood of $[-A,A]$. The desired holonomy arc is

$$
\gamma_h=\{e^{h(x)+ix}:x\in J\}.
\tag{3}
$$

The associated complex eigenangle is $x-ih(x)$. Extend $h$ smoothly and periodically to the circle; its values outside $I$ will not affect the construction. Choose a smooth even cutoff $\psi:\mathbb T\to[0,1]$, equal to one on $J$, zero outside $I$, and nonincreasing as a function of $|x|$ on $[0,A]$.

For $\boldsymbol\theta\in\mathbb T^N$ define the single shared multiplier

$$
\chi(\boldsymbol\theta)=\prod_{j=1}^N\psi(\theta_j),
\qquad
z_i(t,\boldsymbol\theta)
=\exp\!\left[t\chi(\boldsymbol\theta)h(\theta_i)+i\theta_i\right],
\qquad 0\le t\le1.
\tag{4}
$$

Let $\mathcal C_{N,t}$ be the image of this map. Its angular projection is the identity, so it is an embedded closed real $N$-torus for every $t$. The construction is permutation-equivariant. At $t=0$ it is the original torus; on $J^N$, the final cycle is exactly $\gamma_h^N$, with its ordinary product orientation and unit multiplicity.

Smoothness at a zero of $\psi$ is not an issue. A smooth nonnegative function has zero first derivative wherever it vanishes. Consequently $\chi=0$ implies $\nabla\chi=0$, and (4) is smoothly the original torus there. A compactly supported smooth cutoff provides all higher-order compatibility as well.

## Pole-free homotopy

The scalar poles are $z_i=qz_j$, for ordered pairs $i\ne j$. If $\chi=0$, all moduli equal one, whereas $|q|<1$, so no pole occurs.

If $\chi>0$, every angle lies in $I$. The pole equation would require

$$
\theta_i-\theta_j=\alpha\pmod{2\pi},
\qquad
t\chi\,[h(\theta_i)-h(\theta_j)]=-\delta.
\tag{5}
$$

The width restriction $2A<2\pi-\alpha$ excludes the representative $\alpha-2\pi$ and all other nonzero translates. Thus the first equation in (5) requires $\theta_i-\theta_j=\alpha>0$. Monotonicity of $h$ makes the left side of the second equation nonnegative. It cannot equal $-\delta$.

Therefore

$$
\boxed{\mathcal C_{N,t}\text{ avoids every scalar-pole divisor for all }0\le t\le1.}
\tag{6}
$$

The conclusion holds at every rank and every positive regulator. No limiting common Jordan contour is used. The deformation is genuinely coupled: once a coordinate lies outside $I$, every coordinate returns to unit modulus.

There is also a uniform Cauchy-entry bound. Put

$$
\eta=\min\left\{\alpha,\,2\pi-\alpha-2A,\,\frac\pi2\right\}>0,
\qquad r=e^{-\delta}.
\tag{7}
$$

Then, on the complete homotopy,

$$
\boxed{
\left|\frac1{1-qz_j/z_i}\right|
\le\max\left\{\frac1{1-r},\frac1{\sin\eta}\right\}.}
\tag{8}
$$

To prove it when $\chi>0$, let $d=\theta_i-\theta_j$. If $d\ge0$, monotonicity gives $|qz_j/z_i|\le r$, so the denominator is at least $1-r$. If $d<0$, the argument of $qz_j/z_i$ is $\alpha-d\in(\alpha,\alpha+2A)$, separated from $2\pi\mathbb Z$ by at least $\eta$. Minimizing $|1-se^{iv}|$ over $s\ge0$ gives the lower bound $\sin\eta$. The case $\chi=0$ has the standard circle bound. In particular, at $\delta_N=\beta/N^2$ the Cauchy loss remains $O(N^2)$ per entry, with constants independent of rank.

## Jacobian

Write

$$
w_i=\theta_i-it\chi h(\theta_i),\qquad z_i=e^{iw_i},
\qquad
\mathcal J_{N,t}=\det\frac{\partial\boldsymbol w}{\partial\boldsymbol\theta}.
\tag{9}
$$

For $\chi>0$, put $a_i=t\chi h'(\theta_i)\ge0$. The matrix determinant lemma gives

$$
\mathcal J_{N,t}
=\prod_{i=1}^N(1-ia_i)
\left[1-it\sum_{i=1}^N
\frac{h(\theta_i)\partial_i\chi}{1-ia_i}\right].
\tag{10}
$$

Oddness and monotonicity give $h(x)x\ge0$, while the cutoff decreases with $|x|$. Hence $h(\theta_i)\partial_i\chi\le0$. Define

$$
b_i=-t h(\theta_i)\partial_i\chi\ge0,
\qquad
S=\sum_i\frac{b_i}{1+a_i^2},\qquad
T=\sum_i\frac{a_i b_i}{1+a_i^2}.
\tag{11}
$$

The bracket in (10) is exactly $1-T+iS$. If

$$
L=\sup_Ih',\qquad H=\sup_I|h|,\qquad M=\sup|\psi'|,
\tag{12}
$$

then $0\le T\le LS$. Minimizing $(1-T)^2+S^2$ over this region gives $|1-T+iS|\ge(1+L^2)^{-1/2}$. Also $|\partial_i\chi|\le M$, and each factor $|1-ia_i|$ lies between $1$ and $\sqrt{1+L^2}$. Thus

$$
\boxed{
\frac1{\sqrt{1+L^2}}
\le |\mathcal J_{N,t}|
\le(1+L^2)^{N/2}(1+NHM).}
\tag{13}
$$

At $\chi=0$ the Jacobian equals one, so (13) holds everywhere. In particular the cycle is totally real and the holomorphic volume form never vanishes on it. For fixed $h$ and $\psi$, its Jacobian contributes at most $O(N)$ to a logarithmic modulus estimate, rather than an uncontrolled $N^2$ cost.

On $J^N$, $\chi=1$ and $\nabla\chi=0$, so (10) reduces to $\prod_i[1-ih'(\theta_i)]$. The retained part is precisely the ordinary product-arc integral, including its correct differential; no Jacobian approximation is being made.

## Exact integral identity

For a symmetric source $\mathcal S(\boldsymbol z)$ holomorphic on a neighborhood of the homotopy, define

$$
\Omega_N=
(1-q)^{-N}
\prod_{i<j}
\frac{(1-z_i/z_j)(1-z_j/z_i)}
{(1-qz_i/z_j)(1-qz_j/z_i)}
\,e^{\mathcal S(\boldsymbol z)}
\prod_{i=1}^N\frac{dz_i}{2\pi i z_i}.
\tag{14}
$$

For example, the scalar conditional source is $\mathcal S=Nc\sum_i(z_i+z_i^{-1})$, with any complex $c$. The holomorphic $N$-form is closed away from its poles. The compact homotopy (4), together with (6), therefore gives the exact identity

$$
\boxed{
\frac1{N!}\int_{\mathbb T^N}\Omega_N
=\frac1{N!}\int_{\mathcal C_{N,1}}\Omega_N.}
\tag{15}
$$

Vandermonde collisions are zeros, not poles, and do not invalidate the homotopy. Permutation equivariance preserves the usual factorial normalization. Splitting the parameter torus into $J^N$ and its complement yields

$$
\frac1{N!}\int_{\mathbb T^N}\Omega_N
=\frac1{N!}\int_{\gamma_h^N}\Omega_N
+\frac1{N!}\int_{\mathbb T^N\setminus J^N}
(\boldsymbol z(1,\cdot))^*\Omega_N.
\tag{16}
$$

This is a cycle construction with an explicit remainder. It neither discards a residue nor replaces the original cycle by an unverified local descending patch.

## Complete regular source

The sufficient condition for preserving the physical regular source can be stated without a Fourier truncation. Use

$$
\beta=\frac\pi{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad
v_\delta=p\zeta^2e^{\delta/2},
\qquad
g_m(\delta)=(1-q^m)
\left[1-\frac{(1-v_\delta^m)^2}{(1-p^m)^2}\right].
\tag{17}
$$

For $0<\delta<2\beta$, the elementary numerator expansion gives

$$
|g_m(\delta)|
\le\frac{12}{(1-e^{-\beta})^2}
e^{-(\beta-\delta/2)m}.
\tag{18}
$$

On the homotopy, every logarithmic modulus belongs to $[-H,H]$. Thus, with $P_m=\sum_i z_i^m$,

$$
|P_mP_{-m}|\le N^2e^{2Hm}.
\tag{19}
$$

If

$$
\boxed{2H<\beta-\frac\delta2,}
\tag{20}
$$

then the complete source

$$
\sum_{m\ge1}\frac{g_m(\delta)}mP_mP_{-m}
\tag{21}
$$

converges normally on a neighborhood of the entire homotopy. The same is true if selected modes are omitted or replaced by arbitrary fixed linear sources. Consequently (15)--(16) apply to the full physical symmetric source under (20), retaining every mode and its original coupling. For a fixed profile with $2H<\beta$, the condition holds along $\delta_N=\beta/N^2$ for all sufficiently large $N$.

This is a sufficient analytic margin, not a necessary description of every possible physical contour. The exact meromorphic product in [finite-beta-coupled-regular-source.md](finite-beta-coupled-regular-source.md) enlarges the permitted geometry to angular width $W<7\pi/5$ and height span $S<2\beta-\delta/2$, retaining the full physical source and its original couplings. Failure of (20) therefore does not by itself obstruct the physical deformation. No direct deformation of a determinant-one submanifold is asserted; (15) is the $U(N)$ gauge-cycle identity.

## Relation to the retained branch

The sampled critical curves in [finite-beta-scalar-critical-curve.md](finite-beta-scalar-critical-curve.md) have increasing real eigenangle and decreasing imaginary eigenangle, so their radial height $h=-\operatorname{Im}\theta$ is observed to be odd and increasing. Their angular widths are far below $2\pi-\alpha$. If that continuous geometry is established for a given retained field, a slightly extended profile and cutoff as above contain the entire critical product arc, even when its width exceeds $\alpha$.

This implication is conditional on the stated geometry of the critical arc; the sampled curves are not promoted here to certified solutions throughout $0.6<y<6.6$. The cycle theorem itself is unconditional for every smooth profile satisfying (2)--(3). For example, $h(x)=\kappa x$ on $I$, with any $\kappa>0$ and $\alpha<2B<2A<2\pi-\alpha$, already gives an explicit wide tilted arc excluded from the regular common-contour class but included by (4).

The distinction from the common-contour theorem is structural. Points on the critical arc cannot be chosen independently together with arbitrary exterior points on this cycle: an exterior angle modifies the radial positions of the other coordinates through $\chi$. Thus the common-domain inclusion $q\Omega\subset\Omega$ used in [finite-beta-common-contour-limit.md](finite-beta-common-contour-limit.md) does not apply.

## Remaining estimate

Equation (16) resolves inclusion and homology for this arc class. It does not bound the signed remainder. When a single coordinate leaves $I$, the shared multiplier vanishes and all bulk coordinates return to the real gauge circle. Their action can therefore change by $O(N^2)$ even though only one coordinate is outside the target arc. The earlier determinant comparison for independent product-contour outliers cannot be imported without controlling this collective change.

The uniform Cauchy bound (8), nonzero Jacobian bound (13), and exact source criterion (20) isolate the remaining task: estimate the coupled transition region and its signed interaction with the retained critical patch. No scalar pressure, physical index lower bound, or cancellation rate is claimed by the cycle construction alone.
