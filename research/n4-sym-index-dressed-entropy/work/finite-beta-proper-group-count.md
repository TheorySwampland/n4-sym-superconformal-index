# Subquadratic counting cost for complete Bethe groups

Date: 2026-10-20. The canonical graph of the actual balanced Bethe map has degree at most \(\exp[O(N\log N)]\). Its physical fiber therefore has at most that many reduced irreducible components, and at most that many connected components. Pulling back each connected component to a compact resolution gives a disjoint grouping of the complete physical trace with the same count bound.

This removes a possible quadratic combinatorial cost from a **uniform** estimate on all such groups. It does not bound a group's source, higher Koszul terms, local multiplicity, or period norm. Nor does it permit intersecting branches to be counted as independent proper summands. The deduction awaits independent review.

## Actual rational map

Put \(n=N-1\), let \(E=\mathbb C^*/p^{\mathbb Z}\), and use the origin \(O=1\). The actual parameters are

\[
p=e^{-\beta-i\pi/5},\qquad
\beta=\frac{\pi}{\sqrt{15}},\qquad
\delta_N=\frac{\beta}{N^2},\qquad
t=e^{2\pi i/5-\delta_N},\qquad
v=pe^{4\pi i/5+\delta_N/2}.
\tag{1}
\]

The balanced multiplier

\[
R(z)=
-z\frac{\theta(tz;p)}{\theta(t/z;p)}
\left[\frac{\theta(vz;p)}{\theta(v/z;p)}\right]^2
\tag{2}
\]

is a meromorphic function of degree three on \(E\). The pole divisor has total degree three, including multiplicity. The same argument below works if specialization lowers this degree.

With \(z_N=1\), the physical period multipliers are

\[
A_i(\mathbf z)=\prod_{\substack{1\le j\le N\\j\ne i}}
 R(z_i/z_j),\qquad 1\le i\le n.
\tag{3}
\]

Let

\[
A:E^n\dashrightarrow(\mathbb P^1)^n
\tag{4}
\]

be this rational map, and let \(\Gamma_N\) be the reduced closure of its graph in
\[
\mathcal X_n=E^n\times(\mathbb P^1)^n.
\tag{5}
\]

Thus \(\Gamma_N\) is irreducible of dimension \(n\), irrespective of whether the target map is dominant. It is the graph closure, not the full unsaturated zero locus obtained by clearing every displayed denominator.

The [global physical trace construction](finite-beta-global-koszul-trace.md) may be performed on a smooth compact resolution of this graph. Write
\[
\nu:X_N\longrightarrow\Gamma_N,\qquad
F=\operatorname{pr}_{\rm target}\circ\nu.
\tag{6}
\]

The finite physical fiber is \(F^{-1}(\mathbf1)\). Its complete source and derived structure remain those of the global trace theorem.

## A bounded-degree expression for one interaction

Choose a plane Weierstrass model

\[
E:\ y^2=x^3+ax+b,\qquad O=[0:1:0].
\tag{7}
\]

The coefficients of this curve are fixed by \(p\); their numerical size will not enter a degree count.

Let \(D\) be the pole divisor of \(R\), so \(\deg D\le3\). Riemann–Roch on the elliptic curve gives a nonzero meromorphic function
\[
h\in L(6O-D),
\tag{8}
\]
because \(6-\deg D\ge3>0\). Both \(h\) and \(Rh\) belong to \(L(6O)\). That space has basis
\[
1,\ x,\ y,\ x^2,\ xy,\ x^3.
\tag{9}
\]

Consequently
\[
R(P)=\frac{U(x(P),y(P))}{V(x(P),y(P))}
\tag{10}
\]
with \(U,V\) in the span (9). They have ordinary polynomial degree at most three. Their coefficients can depend on \(N,t,v\); the degree bound does not.

For generic finite points \(P_i,P_j\), put
\[
D_{ij}=x_i-x_j,\qquad
X_{ij}=(y_i+y_j)^2-(x_i+x_j)D_{ij}^2,
\tag{11}
\]
\[
Y_{ij}=-y_iD_{ij}^3
 +(y_i+y_j)(x_iD_{ij}^2-X_{ij}).
\tag{12}
\]

The addition law gives
\[
x(P_i-P_j)=\frac{X_{ij}}{D_{ij}^2},
\qquad
y(P_i-P_j)=\frac{Y_{ij}}{D_{ij}^3}.
\tag{13}
\]

Here \(\deg X_{ij}\le3\) and \(\deg Y_{ij}\le4\). Substitution of each basis element (9), followed by multiplication by \(D_{ij}^6\), gives polynomials of degree at most nine. Therefore
\[
R(P_i-P_j)=\frac{U_{ij}}{V_{ij}},
\qquad
\deg U_{ij},\deg V_{ij}\le9
\tag{14}
\]
on the generic addition chart.

Homogenize separately in the two plane coordinates to obtain forms of bidegree \((9,9)\) on \(E_i\times E_j\). A common homogeneous factor is allowed. When \(j=N\), use (10) directly, homogenized to degree nine on \(E_i\). These choices only introduce base loci in the chosen presentation; the graph in (5) is still defined by closure from the generic domain.

The exceptional addition charts and diagonal points are not discarded. They occur in that graph closure and will be counted by its projective degree. No enumeration of pairwise chart choices is needed.

## Degree of the graph

Write
\[
B_i=\prod_{j\ne i}U_{ij},\qquad
C_i=\prod_{j\ne i}V_{ij}.
\tag{15}
\]

Their multidegrees in the \(n\) plane factors are
\[
d_{i\ell}=
\begin{cases}
9n,&\ell=i,\\
9,&\ell\ne i.
\end{cases}
\tag{16}
\]

For a target coordinate \([s_i:t_i]\) representing \(A_i=t_i/s_i\), the incidence equation is
\[
t_iC_i-s_iB_i=0.
\tag{17}
\]

Let \(D_n=9n\). Multiply each equation (17) by a monomial in fixed homogeneous coordinates so that it has degree \(D_n\) in **each** of the \(2n\) projective factors in (5). This is possible because all entries in (16) and all target degrees are at most \(D_n\).

Under the Segre embedding of
\((\mathbb P^2)^n\times(\mathbb P^1)^n\),
each multiplied equation is the restriction of a homogeneous polynomial of ordinary degree \(D_n\). Surjectivity here is elementary: every monomial of equal degree in the separate factors is a product of \(D_n\) Segre coordinates.

On the dense open set where the multiplying coordinates, the chosen addition denominators, and all \(C_i\) are nonzero, these \(n\) equations define exactly the graph of \(A\). Their derivatives in the \(n\) target coordinates have full rank. Thus \(\Gamma_N\) is an irreducible component of their common zero set on \(\mathcal X_n\). Extraneous components supported on cleared denominators do not alter this assertion.

Let \(H\) be the Segre hyperplane class. Since the plane cubic has degree three,
\[
\deg\mathcal X_n
=\int_{\mathcal X_n}H^{2n}
=3^n(2n)!.
\tag{18}
\]

Successive hypersurface intersection gives
\[
\boxed{
\deg\Gamma_N
\le 3^n(2n)!(9n)^n
=:M_N.
}
\tag{19}
\]

For clarity, use total reduced degree, the sum of the degrees of irreducible components of every dimension, during this argument. If a component is contained in a degree-\(D_n\) hypersurface, retain its degree, which is at most \(D_n\) times its previous degree. Otherwise its intersection has total reduced degree at most \(D_n\) times that degree by the projective hypersurface formula. Induction through the \(n\) equations proves the bound even if the incidence intersection is not proper. This is the standard degree-counting Bézout inequality; a primary exposition of its use for component bounds is [Bürgisser–Scheiblechner, Section 2.1.3](https://www.sciencedirect.com/science/article/pii/S0747717109000133).

Stirling's estimate gives
\[
\log M_N=3n\log n+O(n)=O(N\log N)=o(N^2).
\tag{20}
\]

This estimate is uniform along the actual rank-dependent regulator. It requires no lower bound on polynomial coefficients or root separation.

## Complete finite fiber

Fix any target value \(\mathbf a\in(\mathbb P^1)^n\), in particular \(\mathbf a=\mathbf1\). In the Segre embedding, the subset
\[
E^n\times\{\mathbf a\}
\tag{21}
\]
is obtained by intersecting \(\mathcal X_n\) with a linear projective subspace: the target tensor is fixed, while the base tensor varies. Hence the reduced graph fiber
\[
Z_{\mathbf a}
=\Gamma_N\cap(E^n\times\{\mathbf a\})
\tag{22}
\]
is a linear section of \(\Gamma_N\).

Intersect successively with linear equations defining that subspace. The same retained-component argument now uses degree one, so total reduced degree cannot increase. Therefore
\[
\boxed{
\sum_{C\ \mathrm{irreducible\ in}\ Z_{\mathbf a}}\deg C
\le\deg\Gamma_N\le M_N.
}
\tag{23}
\]

Every nonempty projective irreducible component has degree at least one. Thus both its irreducible component count and its connected component count are bounded by \(M_N\), including positive-dimensional fibers and fibers over a base locus of the original presentation.

No claim about scheme length follows from this reduced degree statement. In particular, it is not a bound on an embedded component's length, the rank of a Koszul homology sheaf, or a source-weighted local residue.

## Resolution-independent proper grouping

Let
\[
Z_{\mathbf1}=C_1\sqcup\cdots\sqcup C_{g_N}
\tag{24}
\]
be its connected-component decomposition. These are disjoint compact sets, with
\[
g_N\le M_N.
\tag{25}
\]

Their inverse images
\[
G_\alpha=\nu^{-1}(C_\alpha)
\tag{26}
\]
give disjoint compact unions of components of \(F^{-1}(\mathbf1)\). Each \(G_\alpha\) is an allowed complete proper group for localization of the physical source class: use disjoint neighborhoods and the cutoff construction of the global trace theorem. Any normalization branches, exceptional divisors, intersecting labeled branches, or nonreduced terms lying over \(C_\alpha\) remain inside that same group.

This definition does not need a bound on the number of blowups or exceptional components of a chosen resolution. Refining a resolution does not create more groups in (26). Conversely, intersecting irreducible components in (22) are not split into separate proper traces.

The physical trace consequently has a decomposition
\[
\mathcal I_N=\sum_{\alpha=1}^{g_N}
\mathcal I_{N,\alpha},
\qquad
g_N\le e^{O(N\log N)},
\tag{27}
\]
where the common physical prefactor is included in each summand. A group in (27) can itself be complicated or contain several familiar packet branches.

## Uniform analytic gap is still required

Suppose a selected union of these groups obeyed the uniform bound
\[
\sup_\alpha|\mathcal I_{N,\alpha}|
\le
\exp\left[(S-\varepsilon)N^2+r_N\right],
\qquad
r_N=o(N^2),\quad \varepsilon>0.
\tag{28}
\]

Then
\[
\left|\sum_\alpha\mathcal I_{N,\alpha}\right|
\le
\exp\left[(S-\varepsilon)N^2+r_N+O(N\log N)\right].
\tag{29}
\]

Thus the number of complete groups cannot close a fixed quadratic action gap. The conclusion needs uniformity in (28). Bounds with group-dependent errors that grow with rank do not suffice.

The established [horizontal and vertical packet estimates](finite-beta-packet-compact-trace-bound.md) control only their specified complete groups. This counting theorem supplies no estimate for the other groups, does not prove they all have the same action, and does not bound source norms by algebraic degree. The remaining global Bethe problem is analytic control of those complete groups, with their actual physical source and higher trace structure retained.
