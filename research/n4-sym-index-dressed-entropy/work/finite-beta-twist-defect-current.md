# Twist defect current and a compact full-root limit

Date: 2026-10-20. The direct compact Bethe expression has an exact distributional defect in twist space. Every mixed defect is a pushforward of the original physical weight on a specified incidence graph. The weighted face expressions cancel these defects exactly when all faces are retained. This identifies the source of the difference between the bare compact representative and a holomorphically transported period.

A separate local result controls ordinary full-root corrections near the original gauge torus. After principalizing the actual Bethe ideal, a generic linear twist gives a normal form in which every numerator-weighted full-root residue vanishes with a strictly positive power. The result allows a nonisolated untwisted fiber but assumes that the source is holomorphic near the limiting root group. It does not establish a global transported-cycle decomposition, partial-residue-current bounds, or a useful rank-uniform exponent. The deductions below await independent review.

## Physical compact form

Use the complete physical source of [the current-closure note](finite-beta-bethe-current-closure.md):

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad
t=e^{2\pi i/5-\delta},\qquad
v=pe^{4\pi i/5+\delta/2},\qquad
\delta=\frac{\beta}{N^2}.
$$

Let

$$
W(x)=
\frac{\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)
\Gamma_e(vx;p,p)^2\Gamma_e(v/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)},
$$

$$
\mathcal R(x)=
-x\frac{\theta(tx;p)\theta(vx;p)^2}
{\theta(t/x;p)\theta(v/x;p)^2},\qquad
A_i(\mathbf z)=\prod_{j\ne i}\mathcal R(z_i/z_j).
\tag{1}
$$

Put \(d=N-1\), \(z_N=1\), \(\mathcal A=\mathbb T^d\), and

$$
\mathcal W=\prod_{i<j}W(z_i/z_j),\qquad
d\mu=\prod_{i=1}^d\frac{dz_i}{2\pi i z_i},\qquad
a_i=A_i^{-1},\qquad f_i=a_i-1.
\tag{2}
$$

At fixed \(N\), \(\mathcal W\) is holomorphic and the \(a_i\) are holomorphic units on some complex neighborhood \(U\) of \(\mathcal A\). This is the actual positive-regulator collar used in [the compact-average note](finite-beta-compact-twist-average.md). It contains no physical gamma pole.

The elementary factors are

$$
H_i(\boldsymbol\kappa,\mathbf z)
=\frac{f_i}{a_i-\kappa_i},\qquad
q_i=\kappa_iH_i,\qquad
r_i=\frac{a_i(1-\kappa_i)}{a_i-\kappa_i},
\qquad q_i+r_i=1.
\tag{3}
$$

Define the direct compact distributions

$$
J^{\mathcal A}(\boldsymbol\kappa)
=\int_{\mathcal A}\mathcal W\prod_{i=1}^dH_i\,d\mu,
$$

$$
K_S^{\mathcal A}(\boldsymbol\kappa)
=\int_{\mathcal A}\mathcal W
\prod_{i\in S}q_i\prod_{j\notin S}r_j\,d\mu,
\qquad S\subseteq[d].
\tag{4}
$$

The second expression includes the full coefficient of the face \(S\) in the exact twist-and-cap identity. Near \(\boldsymbol\kappa=0\), these expressions are the original holomorphic period germs. Away from that germ, the superscript specifies evaluation on the fixed torus.

## Global parameter distribution

Both expressions in (4) belong to \(L^1_{\mathrm{loc}}(\mathbb C^d_\kappa)\). This statement does not require regularity of the map \(\mathbf z\mapsto\mathbf a(\mathbf z)\).

Indeed, for a compact set of parameters, all numerators in (3) are bounded uniformly on \(\mathcal A\), and

$$
\sup_{a\in\mathbf a(\mathcal A)}
\int_{|\kappa|\le R}\frac{d^2\kappa}{|a-\kappa|}
<\infty.
\tag{5}
$$

Independence of the parameter coordinates bounds the absolute integral of their product. Tonelli then permits integration over the compact gauge torus. Thus (4) defines a canonical locally integrable parameter distribution even when the fixed torus meets auxiliary divisors. The narrower statement needed for averages on parameter circles requires the logarithmic integrability argument in the compact-average note; it does not follow from ambient \(L^1\) alone.

Use the scalar distribution normalization

$$
\partial_{\bar\kappa}\frac1{\kappa-a}
=\pi\delta^{(2)}(\kappa-a),
\tag{6}
$$

where \(d^2\kappa=d(\Re\kappa)\,d(\Im\kappa)\). Write
\(\delta_i=\delta^{(2)}(\kappa_i-a_i(\mathbf z))\). Then

$$
\boxed{
\partial_{\bar\kappa_i}H_i=-\pi f_i\delta_i,\qquad
\partial_{\bar\kappa_i}q_i=-\pi a_if_i\delta_i,\qquad
\partial_{\bar\kappa_i}r_i=+\pi a_if_i\delta_i.
}
\tag{7}
$$

The factors \(a_i\) in the last two equations are obtained by restricting the numerators to \(\kappa_i=a_i\). No inverse gauge Jacobian occurs in (7).

For \(T\subseteq[d]\), let
\(\partial_{\bar\kappa_T}=\prod_{i\in T}\partial_{\bar\kappa_i}\). Independent parameter variables make all products on the right below well-defined distributions. Differentiating under the compact integral gives

$$
\boxed{
\partial_{\bar\kappa_T}J^{\mathcal A}
=(-\pi)^{|T|}
\int_{\mathcal A}\mathcal W
\prod_{i\in T}f_i\delta_i
\prod_{j\notin T}H_j\,d\mu,
}
\tag{8}
$$

and

$$
\boxed{
\begin{aligned}
\partial_{\bar\kappa_T}K_S^{\mathcal A}
={}&(-\pi)^{|T|}(-1)^{|T\setminus S|}
\int_{\mathcal A}\mathcal W
\prod_{i\in T}a_if_i\delta_i\\
&\hspace{1em}\times
\prod_{i\in S\setminus T}q_i
\prod_{j\notin S\cup T}r_j\,d\mu .
\end{aligned}
}
\tag{9}
$$

For example, the full mixed defect is the explicit pushforward measure

$$
\boxed{
\partial_{\bar\kappa_1}\cdots\partial_{\bar\kappa_d}J^{\mathcal A}
=(-\pi)^d\,
\mathbf a_*\!\left(\mathcal W\prod_{i=1}^df_i\,d\mu\right).
}
\tag{10}
$$

Likewise,

$$
\partial_{\bar\kappa_1}\cdots\partial_{\bar\kappa_d}K_S^{\mathcal A}
=(-\pi)^d(-1)^{d-|S|}
\mathbf a_*\!\left(\mathcal W\prod_{i=1}^da_if_i\,d\mu\right).
\tag{11}
$$

The pushforward retains the complete complex weight, including all physical flavors and every pair interaction. It remains defined at gauge collisions, at critical points of the Bethe map, and at nonisolated inverse fibers. Replacing it by a density divided by a real coarea Jacobian is unnecessary and could introduce a false regularity requirement.

## Exact cancellation with the face

The identity \(q_i+r_i=1\) implies, first almost everywhere and then as parameter distributions,

$$
\boxed{
\sum_{S\subseteq[d]}K_S^{\mathcal A}
=\int_{\mathcal A}\mathcal W\,d\mu.
}
\tag{12}
$$

Every nonempty mixed derivative of the left side is therefore zero. Formula (9) exhibits the cancellation explicitly: in any differentiated direction, choosing \(q_i\) or \(r_i\) gives the two opposite graph-source signs in (7).

Thus the defects of the individual faces do not disappear merely because their coefficients are small. They cancel in the complete face identity. The compact circle average gives an additional, independent statement about the sizes of the weighted proper-face averages; it is not a replacement for this distributional cancellation.

There is a direct local size bound for the full defect source. For the target polydisk

$$
\mathbb D_s^d=\{\boldsymbol\kappa:|\kappa_i-1|<s\ \text{for every }i\},
$$

the total variation of the measure in (10) satisfies

$$
\left\|
\partial_{\bar\kappa_1}\cdots\partial_{\bar\kappa_d}J^{\mathcal A}
\right\|_{\mathbb D_s^d}
\le
\pi^d s^d
\int_{\cap_i\{|f_i|<s\}}|\mathcal W|\,d\mu.
\tag{13}
$$

For (11), replace \(s^d\) by \([s(1+s)]^d\). The source is small on this polydisk, but recovering a period involves singular Cauchy kernels. A small total variation of the source alone does not bound an arbitrary holomorphic completion.

## Meaning of a transported difference

Suppose a common contour transport has been specified on a connected, simply connected parameter domain \(V\) containing a small-twist base neighborhood, and it produces holomorphic branches
\(J^{\mathrm{tr}}\) and \(K_S^{\mathrm{tr}}\). This is an assumption about the assigned cycle, not a consequence of (4). Set

$$
D=J^{\mathcal A}-J^{\mathrm{tr}},\qquad
D_S=K_S^{\mathcal A}-K_S^{\mathrm{tr}}.
\tag{14}
$$

Their nonempty mixed antiholomorphic derivatives are exactly (8) and (9). They vanish on the base neighborhood, where the fixed cycle is an ordinary nonsingular representative. On this specified domain and branch, these two properties determine each difference uniquely: two such differences differ by a holomorphic function vanishing on an open set.

This is an exact distributional characterization of the transported correction. It preserves its original physical source and its initial condition. It does not select the domain, the continuation path, or a branch around a singular parameter value.

For one parameter at a time, the corresponding Cauchy–Green relation is explicit. Hold the other parameters fixed where the slice is defined, let \(G\) denote one of the differences in (14), and let \(D_0\) be a planar parameter domain on which its boundary trace is specified. Then, in the usual distributional sense,

$$
G(\kappa_i)=
\frac1{2\pi i}\int_{\partial D_0}
\frac{G(\zeta)}{\zeta-\kappa_i}\,d\zeta
-\frac1\pi\int_{D_0}
\frac{\partial_{\bar\zeta}G(\zeta)}
{\zeta-\kappa_i}\,d^2\zeta.
\tag{15}
$$

For the unweighted full current, substituting (8) turns the second term into

$$
\int_{\{\,\mathbf z\in\mathcal A:\ a_i(\mathbf z)\in D_0\,\}}
\mathcal W\,
\frac{f_i(\mathbf z)}{a_i(\mathbf z)-\kappa_i}
\prod_{j\ne i}H_j\,d\mu.
\tag{16}
$$

Boundary points use a compatible trace or limiting prescription. Formula (16) is the exact gauge-source contribution from this parameter region. The boundary term in (15) carries the continuation data. Suppressing that boundary term without knowing it would simply assume the missing contour incidence.

## Generic full-root lemma

The following local statement controls one part of a possible transported correction. It applies to the actual \(f_i=a_i-1\) in the holomorphic collar \(U\), and allows the central common zero set to have positive dimension.

Let \(K\Subset U\) be compact. Assume that the holomorphic map
\(\mathbf f=(f_1,\ldots,f_d)\) is generically finite near the relevant components. The actual map has this property: its nonzero Jacobian at the basic grid establishes global dominance, and an analytic Jacobian cannot vanish identically on an open collar. Consider the generic linear target

$$
\kappa_i=1+\epsilon\eta_i,\qquad
f_i=\epsilon\eta_i,\qquad \eta_i\ne0.
\tag{17}
$$

The direction is chosen outside the exceptional set described below. For every ordinary full-root group that remains in \(K\) and approaches \(\mathbf f^{-1}(0)\) as \(\epsilon\to0\), the residues of the compact full form

$$
\Phi_\epsilon=
\Omega\,\frac{\prod_{i=1}^df_i}
{\prod_{i=1}^d(f_i-\epsilon\eta_i)},
\qquad
\Omega=\mathcal W\prod_{i=1}^d\frac{dz_i}{z_i},
\tag{18}
$$

have a bound

$$
\boxed{
\sum_{\text{roots in the specified compact group}}
\left|\operatorname{Res}\Phi_\epsilon\right|
\le C_{K,\eta,N}|\epsilon|^{\alpha_{K,\eta,N}},
\qquad \alpha_{K,\eta,N}>0.
}
\tag{19}
$$

Here the Grothendieck residue uses normalized local contour integration; the omitted global period factor \((2\pi i)^{-d}\) follows that convention. The group is the collection of all local branches in the selected compact neighborhoods. The estimate also holds for any subset with bounded integer incidences.

The proof uses principalization in characteristic zero, available in the analytic category; see [Bierstone–Milman's resolution construction](https://arxiv.org/abs/alg-geom/9508005). The residue estimate after that standard geometric input is explicit.

Principalize the ideal

$$
\mathfrak i=(f_1,\ldots,f_d)
$$

on a neighborhood of \(K\), obtaining a proper modification
\(\pi:Y\to U\) with \(\mathfrak i\mathcal O_Y=\mathcal O_Y(-E)\), where \(E\) is an effective divisor with simple normal crossings. Dividing the pulled-back generators by their common local monomial defines a holomorphic projective map

$$
\rho:Y\longrightarrow\mathbb P^{d-1}.
\tag{20}
$$

Only finitely many divisor components matter over a compact neighborhood of \(K\). Choose \([\boldsymbol\eta]\) so that it avoids:

* the images of components of \(E\) that do not dominate \(\mathbb P^{d-1}\);
* the images of intersections of two components of \(E\);
* the critical values of \(\rho\) restricted to each dominating component.

These exclusions leave a generic set of directions. The intersections in the second item have dimension at most \(d-2\). A dominating component of \(E\) has dimension \(d-1\), so its generic fiber under \(\rho\) is finite and regular. Properness over the compact root group makes the relevant limiting fiber finite.

At every limiting point selected by such a direction there is only one component of \(E\), and local coordinates can be chosen so that

$$
f_1\circ\pi=x^a,\qquad
f_j\circ\pi=x^a y_j\quad(2\le j\le d),
\qquad a\ge1.
\tag{21}
$$

To obtain (21), first use \(y_j=f_j/f_1\), whose restrictions give local coordinates on \(E\) because \(\rho|_E\) is regular there. The remaining unit in \(f_1\) is absorbed into a transverse coordinate by a local \(a\)-th root.

Because the original source is holomorphic in \(U\), its pullback has the form

$$
\pi^*\Omega=
x^b h(x,\mathbf y)\,
dx\wedge dy_2\wedge\cdots\wedge dy_d,
\qquad b\ge0,
\tag{22}
$$

with \(h\) holomorphic and bounded in the chart. The nonnegative exponent includes the Jacobian of the modification and any zero of the physical source. A zero of \(h\) only improves the following estimate.

The root equations are

$$
x^a=\epsilon\eta_1,\qquad
y_j=\frac{\eta_j}{\eta_1}.
\tag{23}
$$

Their Jacobian in \((x,\mathbf y)\) is exactly

$$
\det\frac{\partial(f_1,\ldots,f_d)}
{\partial(x,y_2,\ldots,y_d)}
=a x^{ad-1}.
\tag{24}
$$

At a root, the numerator in (18) is

$$
\prod_i f_i=x^{ad}\prod_{j=2}^d y_j.
$$

Therefore the individual local residue is

$$
\boxed{
\operatorname{Res}\Phi_\epsilon
=\frac1a\,x^{b+1}
h\!\left(x,\frac{\eta_2}{\eta_1},\ldots,\frac{\eta_d}{\eta_1}\right)
\prod_{j=2}^d\frac{\eta_j}{\eta_1}.
}
\tag{25}
$$

Its modulus is \(O(|\epsilon|^{(b+1)/a})\), a strictly positive power. There are finitely many charts and \(a\) local roots in each chart, proving (19).

This calculation is valid even when the untwisted fiber is continuous: its excess dimension is resolved by the exceptional divisor and the projective direction map. It does not rely on a uniformly nonzero ordinary Bethe Jacobian at the limiting point.

## Weighted face residue and scope

At a full twisted root \(a_i=\kappa_i=1+\epsilon\eta_i\), the numerator of the weighted face integrand in (4) satisfies the exact relation

$$
\prod_{i\in S}\kappa_i f_i
\prod_{j\notin S}a_j(1-\kappa_j)
=
(-1)^{d-|S|}
\left(\prod_{i=1}^d\kappa_i\right)
\left(\prod_{i=1}^df_i\right).
\tag{26}
$$

Thus its ordinary full-root residue is
\((-1)^{d-|S|}\prod_i\kappa_i\) times (25), and obeys the same positive-power estimate. This is a statement about full common intersections of all \(d\) auxiliary divisors. It is not a bound on a proper-face integral or on a residue taken in fewer than \(d\) variables.

For comparison, removing the cancelling numerator \(\prod_i f_i\) from (18) changes the local scale to

$$
O\!\left(|\epsilon|^{(b+1)/a-d}\right).
\tag{27}
$$

Consequently an individual bare Bethe-type residue can diverge even while its compact numerator-weighted correction vanishes. The period-annulus basic residue is not the numerator-weighted object in (18), so (19) does not annihilate that contribution.

The holomorphic-source assumption is essential. A root group approaching a physical gamma pole outside the collar can acquire a negative source order in (22); positivity of \((b+1)/a\) then no longer follows. Likewise, an exceptional twist direction can meet several exceptional components or a critical projective fiber and need not have the normal form (21). The physical singular base-point example in the current-closure note must not be assigned this lemma merely because it belongs to the same global meromorphic source.

The exponents \(a,b\), the number of relevant charts, and the source constants in this argument depend on rank and on the compact group. No useful uniform lower bound for \(\alpha_{K,\eta,N}\) has been obtained. In particular, (19) does not validate the exponentially small rank-dependent twist scale from [the quantitative compact-average note](finite-beta-quantitative-twist-average.md) for an independently transported current.

The two results supply different parts of the needed comparison. Equations (8)–(11) identify the exact physical defect source of the compact prescription, with every face retained. Equation (25) controls ordinary full-root corrections that collapse inside a holomorphic collar along a generic direction. A global comparison still has to assign the transported boundary data in (15), include lower-dimensional residue chains, and handle any component that leaves that collar.
