# Coupled soft boundary and resonance obstruction

Date: 2026-10-28. Thirteenth analytic batch. Status: new exact nonlinear subgroup reduction, an actual Bethe symmetry constraint, and an explicit complete-residue countermodel, awaiting independent review. The exploration entry, twelfth continuation, compact local reduction, and completed-cycle record were read. No numerical scan or unchanged-proof review was used.

The physical hard-mode estimate and frozen-row packet theorem are inputs. This note does not improve their constants. It identifies why a nonzero reduced cubic cannot by itself give the boundary gap needed to transport an entire soft cluster, and gives a bounded-source gradient example in which the complete cluster has quadratic pressure despite such a cubic. The example is not a physical Bethe configuration and does not disprove the desired physical bound.

## Exact invariant subgroup slice

Let $H\subset E_\tau$ be a standard subgroup, and let $C\subset\widehat H$ be a subgroup of characters. Put

\[
K=C^\perp=\{h\in H:\chi(h)=1\text{ for all }\chi\in C\},
\qquad D=|C|=|H/K|.
\tag{1}
\]

Consider displacements constant on the cosets $I\in H/K$:

\[
u_{h_I+k}=h_I+k+x_I,
\qquad k\in K,\qquad\sum_Ix_I=0.
\tag{2}
\]

Write $L_K=L_0+K=\omega_K(\mathbb Z+\tau_K\mathbb Z)$ and $\beta_K=\alpha/\omega_K$. The exact theta norm gives

\[
\prod_{k\in K}R_\alpha(t+k;\tau)
=R_{\beta_K}(t/\omega_K;\tau_K).
\tag{3}
\]

The physical prime condition excludes the flavor collisions needed to evaluate the constant in (3). Both sides have the same divisor, and at $t=0$ both equal $-1$: reciprocal pairs cancel, every regular nonzero two-torsion multiplier is one, and the zero self-factor is $R(0)=-1$.

For a row belonging to the coset $I$, its within-coset product over $K\setminus\{0\}$ is one. Every other coset gives (3). Therefore the full nonlinear row, with all cross interactions included, is exactly

\[
\boxed{
A_{h_I+k}(x)=
\prod_{J\ne I}
R_{\beta_K}\!\left(
\frac{h_I-h_J+x_I-x_J}{\omega_K};\tau_K\right).}
\tag{4}
\]

This is the actual rank-$D$ Bethe map on the intermediate elliptic curve. It is not merely a Hessian identity and has no small multiplicative prefactor. The original full gamma source does not become the rank-$D$ gamma source, so (4) is an equation reduction rather than an equality of index residues.

The logarithmic Bethe map is equivariant under translation of the labels by $H$. Its $K$-fixed subspace is the span of the characters in $C$. If the actual soft set is contained in $C$, uniqueness in the inherited hard implicit-function theorem forces the eliminated hard solution to be $K$-fixed as well. Hard characters outside $C$ therefore vanish identically on the reduced graph. Only hard characters in $C$ need be eliminated from (4).

The small cardinality of the soft set does not bound $D$. A faithful character and its inverse already generate a cyclic group of order $N$. Such character orders occur on compact standard geometry: take

\[
N=M^2+1,\qquad H=H_{1,N,M}.
\tag{5}
\]

This subgroup is cyclic of order $N$. Its quotient parameter $\tau_0=(\tau+M)/N$ obeys

\[
\begin{pmatrix}-1&0\\M&-1\end{pmatrix}\tau_0
=-\frac{\tau+M}{M\tau-1}\longrightarrow-\frac1{\tau_\infty}.
\tag{6}
\]

Thus its reduced shapes remain in a fixed compact region. Equation (5) proves the geometric possibility of order-$N$ characters; it does not assert that its faithful pair is physically soft.

## Gradient symmetry after hard elimination

The reciprocal pair identity makes the Jacobian of the local logarithmic Bethe map symmetric. On the pole-free simply connected chart, this map therefore has a holomorphic potential $W$ on the zero-sum space. Equivalently, integrate the local pair logarithms after subtracting their standard values. Averaging $W$ over the label-translation group $H$ preserves its gradient and makes its invariance exact.

The soft set is closed under character inversion. In Fourier coordinates, the holomorphic bilinear pairing matches $\chi$ with $\chi^{-1}$, so the hard and soft blocks are orthogonal for that pairing. The exact eliminated potential

\[
W_{\rm eff}(s)=W(s+h(s))
\tag{7}
\]

has gradient equal to the retained soft equations, because the hard derivative of $W$ vanishes along $h(s)$. It remains $H$-invariant.

Suppose that the retained space is a single inverse pair $\chi,\chi^{-1}$ of order $d>4$, with coordinates $a,b$. The cyclic action is

\[
(a,b)\longmapsto(\zeta a,\zeta^{-1}b),\qquad\zeta^d=1.
\]

Every potential monomial $a^p b^q$ must satisfy $p-q\equiv0\pmod d$. At total degree below $d$, this forces $p=q$. Consequently

\[
\boxed{
W_{\rm eff}(a,b)=\Psi(ab)+O((|a|+|b|)^d),}
\tag{8}
\]

and, in the character ordering in which $G_\chi=\partial_bW_{\rm eff}$,

\[
\boxed{
(G_\chi,G_{\chi^{-1}})
=(a\Psi'(ab),b\Psi'(ab))
+O((|a|+|b|)^{d-1}).}
\tag{9}
\]

The reduced cubic from the inherited calculation is contained in $\Psi'$. Even if it is bounded away from zero, the two cubic components share a scalar factor. Along $b=0$, the first nonlinear transverse restoring term can only occur in degree $d-1$. A cubic boundary estimate on the entire boundary of a bidisc therefore does not follow from that coefficient.

More generally, on the pure axis of a character $\chi$, equivariance allows a degree-$j$ contribution only in the output character $\chi^j$. If the retained soft set is $S$, the first nonlinear allowed degree is

\[
q(S,\chi)=\min\{j\ge2:\chi^j\in S\}.
\tag{10}
\]

For $S=\{\chi,\chi^{-1}\}$ this is $d-1$. Thus $|S|$ alone does not bound the first potentially restoring degree.

## Quantitative boundary implication

Assume the retained map is holomorphic on the soft ball of radius $R$, with supremum at most $M_R$. Cauchy's estimate and (9) give, for $0<r<R$,

\[
\|G_s(re_\chi)\|
\le |\lambda_\chi|r+
\frac{C M_R(r/R)^{d-1}}{1-r/R}.
\tag{11}
\]

A target ball that is to remain separated from the image of the entire source boundary must have radius at most the minimum boundary value, hence at most the right side of (11). The corresponding estimate with $d-1$ replaced by (10) holds for a general retained set.

This is a necessary confinement restriction, not a lower bound for a useful cycle. It rules out inferring a target radius of cubic size from a nonzero cubic jet when the character order is large. It does not by itself violate the available pressure budget: $d\le N$, $k=\operatorname{polylog}N$, and $\log(1/r)=\operatorname{polylog}N$ give

\[
k\,d\log(1/r)=N\operatorname{polylog}N=o(N^2).
\tag{12}
\]

The missing quantitative issue is the coefficient of the first genuine symmetry-breaking term. The following complete example shows that this coefficient can matter even when the cubic and the source are uniformly controlled.

## Complete coupled countermodel

For an integer $d\ge5$ consider the invariant potential

\[
W_{\lambda,\epsilon}(a,b)
=\lambda ab+\frac12a^2b^2+
\frac\epsilon d(a^d+b^d),
\]
\[
g_1=\partial_bW=a(\lambda+ab)+\epsilon b^{d-1},
\qquad
g_2=\partial_aW=b(\lambda+ab)+\epsilon a^{d-1}.
\tag{13}
\]

This is a two-dimensional gradient map with the exact cyclic character symmetry above. Its cubic coefficient equals one for every $\lambda,\epsilon$. The parameter $\epsilon$ is not a common analytic prefactor of the map. All polynomial coefficients are bounded when $|\lambda|,|\epsilon|\le1$.

### Collision value

First take $\lambda=0$ and $\epsilon\ne0$. Every nonzero common root satisfies

\[
b=\zeta a,\qquad\zeta^d=1,\qquad
a^{d-4}=-\zeta^2/\epsilon.
\tag{14}
\]

There are exactly $d(d-4)$ such simple roots. Their Jacobian and the numerator value satisfy

\[
J=-d(d-4)(ab)^2,
\qquad
\frac{a^d}{J}=\frac1{d(d-4)\epsilon}.
\tag{15}
\]

The highest homogeneous parts of $g_1,g_2$ are $\epsilon b^{d-1}$ and $\epsilon a^{d-1}$, so there is no common zero at infinity. The Euler–Jacobi vanishing theorem applies to numerators of degree less than $2d-4$; see [Soprunov, Theorem 2.3](https://doi.org/10.1016/j.jpaa.2006.06.012). Its extension to the isolated multiple root follows by continuity of complete local residue cycles under a small generic perturbation. Since $d<2d-4$, the complete global residue of $a^d$ is zero. Subtracting (15) gives the exact local value

\[
\boxed{
\operatorname{Res}_{(0,0)}
\frac{a^d\,da\wedge db}{g_1g_2}=-\epsilon^{-1}.}
\tag{16}
\]

For $|\epsilon|<1$, every root in (14) lies outside the unit bidisc. The origin is therefore the complete local zero cluster inside that bidisc, with multiplicity

\[
(d-1)^2-d(d-4)=2d+1.
\tag{17}
\]

The result is not caused by omitting a nearby branch or root.

For $d\ge9$, the same example has an entire nonvanishing bounded source. On each $(d-4)$-root set in (14), the sum of $a^{-4}$ is zero, so the complete nonzero-root residue of the constant numerator is zero. Euler–Jacobi therefore gives $\operatorname{Res}_0(1)=0$.

In the local algebra at the origin, the equations imply

\[
a^d=b^d=-\frac{(ab)^2}{\epsilon},\qquad
(ab)^4\bigl((ab)^{d-4}-\epsilon^{-2}\bigr)=0.
\]

The second factor is a unit at the origin. Hence $(ab)^4=0$ and $a^{2d}=0$ in that algebra, giving $e^{a^d}\equiv1+a^d$. Thus

\[
\boxed{
H=e^{a^d},\quad e^{-1}\le|H|\le e
\ \text{on the unit bidisc},\qquad
\operatorname{Res}_0\frac{H\,da\wedge db}{g_1g_2}
=-\epsilon^{-1}.}
\tag{18}
\]

This source is a unit even at the central collision.

### Complete simple-root packet

The obstruction also persists with every root simple. Assume

\[
0<|\lambda|\le10^{-2},\qquad
0<|\epsilon|\le10^{-2}.
\tag{19}
\]

Besides the simple origin, every root has $b=\zeta a$ and solves

\[
P_\zeta(a)=\lambda+\zeta a^2+
\epsilon\zeta^{-1}a^{d-2}=0.
\tag{20}
\]

Rouché's theorem on $|a|=2\sqrt{|\lambda|}$ gives exactly two roots for each $\zeta$ inside that circle. The same theorem on $|a|=1/2$ and $|a|=1$ shows that these are the only inner roots. Hence the half bidisc contains the complete packet of $2d+1$ roots, and all other $d(d-4)$ roots lie outside the unit bidisc.

Every root is simple. A critical nonzero root would have, with $w=ab$,

\[
w=-\frac{d-2}{d-4}\lambda,
\qquad
|\epsilon|\left(\frac{d-2}{d-4}|\lambda|\right)^{(d-2)/2}
=\frac{2|\lambda|}{d-4}.
\]

This is impossible under (19): after division by the right side, the left is at most
$|\epsilon|e^3(d-4)|\lambda|^{(d-4)/2}/2<1$.

At every nonzero root,

\[
J=d(\lambda+w)\bigl((4-d)w-(d-2)\lambda\bigr),
\]
\[
\frac{a^d}{J}
=\frac1{d(d-4)\epsilon}
\left(1+\frac{(d-2)\lambda}{(d-4)w}\right)^{-1}.
\tag{21}
\]

For the outer roots $|w|>1$, the second factor differs from one by at most $4|\lambda|$. Summing all $d(d-4)$ outer roots and using global vanishing proves that the complete inner packet has

\[
\mathfrak R_{\rm in}[a^d]
=-\epsilon^{-1}(1+\delta),\qquad
|\delta|\le4|\lambda|.
\tag{22}
\]

The outer-root sum for the constant numerator has absolute value at most two, because (21)'s Jacobian gives
$|J|\ge(1-10^{-2})(1-3\cdot10^{-2})d(d-4)|w|^2$.
The complete inner residue of one therefore also has modulus at most two. For the source

\[
H=1+a^d,\qquad
1-2^{-d}\le|H|\le1+2^{-d}
\quad\text{on the half bidisc},
\]

the complete signed packet satisfies the explicit two-sided bound

\[
\boxed{
\frac9{10|\epsilon|}
\le\left|\mathfrak R_{\rm in}[1+a^d]\right|
\le\frac{11}{10|\epsilon|}.}
\tag{23}
\]

All $2d+1$ inner roots, including the simple central root, are included. No selected-root approximation or omitted transport cap enters (23).

Taking $d=N\ge9$ and $\lambda=\epsilon=e^{-N^2}$ gives

\[
\lim_{N\to\infty}N^{-2}
\log\left|\mathfrak R_{\rm in}[1+a^N]\right|=1.
\tag{24}
\]

The soft dimension is two; the cubic coefficient is one; the numerator is a uniformly bounded unit; the coefficient norm is bounded; the polynomial degree is $N-1$; and the complete inner root count is $2N+1$. These properties do not imply a subquadratic complete-residue bound.

### Inversion-symmetric version

For even $d\ge10$, the same potential also preserves the inversion

\[
S(a,b)=(-b,-a),\qquad
W_{\lambda,\epsilon}\circ S=W_{\lambda,\epsilon},
\qquad g\circ S=S\circ g.
\tag{24a}
\]

Together with the cyclic character action, this is the dihedral symmetry inherited by an inverse character pair under the actual Bethe inversion. Choose the invariant source

\[
H_{\rm sym}=1+\frac{a^d+b^d}{2}.
\tag{24b}
\]

It is a uniformly bounded unit on the half bidisc. Moreover
$a g_2-b g_1=\epsilon(a^d-b^d)$, so $a^d=b^d$ in every local residue algebra. The complete packet with (24b) therefore has exactly the same residue as the packet with $1+a^d$, including at a collision. At $\lambda=0$, the entire invariant unit

\[
\exp\!\left(\frac{a^d+b^d}{2}\right)
\tag{24c}
\]

likewise has residue $-1/\epsilon$ and modulus between $e^{-1}$ and $e$ on the unit bidisc. Thus the positive pressure in (24) persists through even ranks with both the potential and source preserving this inversion symmetry.

This strengthening isolates the relevant distinction. For $\epsilon\ne0$, $g_1$ and $g_2$ have no common nonunit analytic factor near their complete isolated cluster; such a factor would force a positive-dimensional common zero set. A physical reduced map with an exact common factor may therefore admit a complete cancellation that is absent here. Inversion symmetry alone does not supply that factor or its residue consequence.

## Relation to the hard reduction

The countermodel can be placed at the scale of the inherited hard patch. Rescale $(a,b)=(s_1/r_N,s_2/r_N)$ and replace $g$ by $\kappa_N g(s/r_N)$, where $|\log r_N|+|\log\kappa_N|=\operatorname{polylog}N$. Its complete soft residue is multiplied by $r_N^2/\kappa_N^2$, which has zero quadratic pressure. Taking $\kappa_N=r_N^3$ keeps the cubic coefficient in the $s$ coordinates equal to one. The source remains a bounded unit on the scaled half bidisc.

Append $N-3$ nondegenerate hard Fourier directions, with eigenvalue one and an invariant quadratic potential. Their hard inverse determinant cost is zero and their complete residue is one. A Fourier transformation back to the original label coordinates makes the hard linear part contribute $1-3/N$ to every diagonal row derivative. Thus uniformly nonzero coordinate-row jets can coexist with the soft obstruction (23). This construction does not claim a representation by the physical elliptic pair multiplier.

For the model's proper boundary, the axis point $(a,b)=(r,0)$ has image

\[
g(r,0)=(\lambda r,\epsilon r^{d-1}).
\tag{25}
\]

Therefore a target ball guaranteed to avoid the entire source boundary must have radius at most $|\lambda|r+|\epsilon|r^{d-1}$. With the parameters in (24), even a fixed $r<1$ forces an $e^{-N^2}$ target scale. Independent target averaging then has at least a quadratic logarithmic regularization cost. The obstruction comes from the uncontrolled symmetry-breaking coefficient, rather than from the high degree alone.

## Physical boundary

Equations (4), (8)–(11), and the subgroup-order example (5) are statements about the actual standard Bethe structure. Equations (13)–(25) are an explicit countermodel to a proposed generic sufficiency principle. They show that a fixed reduced cubic, a bounded unit source, hard inverse control, few soft modes, and polynomial root degree cannot replace a lower bound for the actual soft analytic factor or a completed boundary estimate.

No physical soft sequence with the behavior (24) has been constructed. The exact elliptic pair structure may enforce an additional nonzero resonant coefficient or a cancellation absent from the model. Proving such an identity, or controlling the actual target-transport caps, remains necessary for the coupled residue route. No full standard pressure, original-cycle incidence, or four-charge coefficient conclusion follows from this obstruction.
