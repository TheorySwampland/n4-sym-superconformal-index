# Signed norm of an inward component

Date: 2026-10-22. A complete single-root component of the inward capture current has an internal signed norm with logarithmic cost \(O(s\log((s+1)/\delta))\), where \(s\) is its physical size and \(\delta\) is the common exterior scalar radial logarithm. The source remains a joint holomorphic insertion evaluated on the actual physical slots. The proof uses an occupied-box description, an exact missing-corner coefficient identity, and a short parameter Cauchy contour. It applies to the complete color and local-layer period, not an individual attachment activity.

This is a conditional component norm. The interaction between different components must satisfy its joint source hypothesis before the norm can be used. The full intercomponent \(Q\) product does not automatically satisfy that hypothesis. No global captured-layer estimate is asserted. The deduction awaits independent review.

The actual layer current and its factorials are [inward provider completion](double-scalar-inward-provider-completion.md). The inverse Young coefficient is the inward version of [grouped regularity](double-scalar-grouped-regularity.md); the ordinary anchored signed-functional framework is [primitive inversion](double-scalar-primitive-inversion.md).

## Occupied support

Fix one original root \(v\), and initially take generic colors and generic original-root lattices. Let

\[
E\subseteq\{t,u\},\qquad J\subseteq E,
\qquad e=|E|,\quad j=|J|.
\tag{1}
\]

The positive slots are \(sv\), \(s\in E\), and the selected central returns are \((s/o(s))v\), \(s\in J\), with \(o(t)=u\), \(o(u)=t\). Subsequently let \(a_d\) slots be captured on negative radial layer \(d\), and put

\[
s_{\rm phys}=1+e+j+\sum_{d\ge1}a_d.
\tag{2}
\]

Below, write \(s=s_{\rm phys}\). The initial root is one of these physical slots.

Use lattice coordinates \(t^a u^b v\). If \(S\) is the occupied set before a negative capture and \(p=(a,b)\), \(a+b<0\), is an unoccupied candidate, its exact local pole order is

\[
\boxed{
\operatorname{ord}_{p}^{\rm pole}
=\mathbf1_S(p+e_t)+\mathbf1_S(p+e_u)
-\mathbf1_S(p+e_t+e_u).
}
\tag{3}
\]

The first two terms are its inverse-provider poles. The last is the wheel zero of the older diagonal box. There are no occupied lower-layer boxes at this stage. All factors of the physical kernel are used in (3).

The occupied set has the following completion to an inverse Young diagram, whose steps multiply a content by \(t^{-1}\) or \(u^{-1}\):

| Positive occupancy | Top content | Completion |
| --- | --- | --- |
| \(E=\varnothing\) | \(v\) | No added box |
| \(E=\{\sigma\}\) | \(\sigma v\) | No added box |
| \(E=\{t,u\}\) | \(g=tuv\) | Add the single virtual box \(g\) |

For one positive child the initial inverse diagram contains its top box and \(v\), together with the other first child if its central return is selected. For two positive children the completed initial diagram contains the \(2\times2\) square \(\{g,tv,uv,v\}\), together with either or both of its two permitted central addable boxes.

For a negative candidate, the virtual box contributes zero to (3): its possible pole or wheel locations have original radial levels one or zero. Therefore (3) agrees exactly with the ordinary Young-diagram corner rule on every subsequent negative layer. A nonzero new pole is an addable outer box and is simple. Adding any subset of the corners on one diagonal preserves the diagram property. This proves the description by induction through all complete capture layers.

The first negative degree is consequently \(2-e+2j\), agreeing with the complete degree \(2r-m+2j\) after summing over original roots. The shared square retains its two poles minus one wheel zero. All later generic captures are also simple, and the same-layer double coincidence zero kills a repeated node. Hence every generic component acts by source evaluation, without source derivatives.

There is also a stronger layer capacity than the raw doubling bound. If a component has \(a_{d-1}>0\) boxes on the preceding diagonal, then

\[
a_d\le a_{d-1}+1.
\tag{4}
\]

Indeed, an interior addable box uses two adjacent boxes of the preceding diagonal. If that diagonal has \(c\ge1\) occupied intervals, there are \(a_{d-1}-c\) adjacent pairs. At most two further addable boxes lie on the two axes. Thus their number is at most \(a_{d-1}+1\). An empty preceding negative layer supplies no new provider. Summing (4) over active components gives \(a_d\le a_{d-1}+q_{d-1}\), where \(q_{d-1}\) counts those components.

Fixed initial occupancy still restricts the Young sum. For example, \(E=\{t\}\), \(J=\varnothing\) omits the central box \((t/u)v\); all subsequent captures are then confined to the single inverse \(t\)-row. Recognizing Young support alone therefore does not identify a fixed local period with the ordinary complete primitive functional.

## Exact component coefficient

Put \(a=t^{-1}\), \(b=u^{-1}\), and let \(C_\lambda(a,b)\) be the raw anchored inverse Young coefficient, including the normalized residue assignments but excluding the Cartan factor. Explicitly, with \(n=|\lambda|\), \(\chi_{ij}=a^i b^j\), and \(c(a,b)=(1-ab)/[(1-a)(1-b)]\),

\[
C_\lambda(a,b)=
\frac{(1-ab)\prod_{x\ne(0,0)}(1-\chi_x^{-1})(1-ab\chi_x)}
{c(a,b)^n\prod_{x\in\lambda}
(1-a^{\operatorname{arm}(x)+1}b^{-\operatorname{leg}(x)})
(1-a^{-\operatorname{arm}(x)}b^{\operatorname{leg}(x)+1})}.
\tag{5}
\]

For \(e=0\), the physical component coefficient is \(C_\lambda\). For \(e=1\), it is \(-C_\lambda\), with the top content \(\sigma v\) and the required marked box \(v\). The minus sign changes the first inverse residue \(-R_\sigma\), taken from the top content, into the actual positive residue \(R_\sigma\) taken from the original root. Every subsequent residue and every source value agrees.

For \(e=2\), define

\[
P_f=R_tR_uQ(t/u),\qquad
\kappa(t,u)=
\frac{(t+1)(u+1)(t-u)^2}
{(t-1)(u-1)(tu-1)(tu+1)}.
\tag{6}
\]

Let \(\lambda\) be the completed inverse Young diagram with top \(g=tuv\), and let \(W\) be all actual central and negative slots beyond \(\{v,tv,uv\}\). Its physical coefficient is exactly

\[
\boxed{
\kappa(t,u)\,C_\lambda(t^{-1},u^{-1})
\prod_{w\in W}Q(w/g)^{-1}.
}
\tag{7}
\]

Here \(|\lambda|=s+1\), but the source is evaluated on its original \(s\) physical slots, omitting \(g\).

To prove (7), the completed square has coefficient \(C_{(2,2)}\), while the physical positive fork has coefficient \(P_f\). Their ratio is \(\kappa\). Equivalently, the shared-node residue in the completed square is

\[
\operatorname*{Res}_{z=(tu)^{-1}}
Q(z)Q(tz)Q(uz)\,\frac{dz}{z}
=\kappa(t,u)^{-1}.
\tag{8}
\]

Every later simple residue in the completed diagram has precisely the additional factor \(Q(w/g)\). Removing these factors gives (7). This argument retains the complete physical kernel before each residue. The virtual box is only a coefficient-comparison device; it is never a new integration slot, source value, or original Fourier mark.

Equations (5)–(7) express every generic component coefficient as a monomial times a ratio of \(O(s)\) scalar factors

\[
1-\sigma t^A u^B,
\qquad |A|+|B|\le Cs,\qquad
\sigma\in\{1,-1\}.
\tag{9}
\]

The monomial exponents have total size \(O(s^2)\). Formula (5) has two tangent factors per box and linearly many numerator and Cartan factors. Formula (7) adds four numerator and four denominator factors per later physical box, and a fixed-degree prefactor. Thus the number of factors is linear even in the fork sector.

The physical assignment factorials introduce no further coefficient: the normalization \(1/(e!j!\prod_d a_d!)\) cancels the orders of distinct choices within their respective layers. At fixed local counts, the number of allowed completed shapes and initial color choices is at most \(4p(s+1)\), where \(p\) is the partition function. The original external coefficient, such as \((-1)^j\) from the base-current identity, remains external and unchanged.

## Complete-period norm

Let \(\mathcal L_{e,j,\boldsymbol a}\) denote the complete single-root period with these local counts. It sums all \(E\) of size \(e\), all \(J\subseteq E\) of size \(j\), and all choices in the subsequent complete layer pools. A fixed single-color activity is not this operator.

Assume

\[
|t_0|=|u_0|=e^\delta,\qquad
0<\delta<1,\qquad
(s+3)\delta<c a,\qquad 0<a\le1,
\tag{10}
\]

with sufficiently small fixed \(c\). The source \(F\), possibly Banach-valued, is jointly holomorphic in the scalar parameters and actual member variables on the neighborhoods used by the complete local contour period below. It is also holomorphic on fixed physical member tubes of width \(a\) about all its actual content configurations on that parameter disk. Let \(M_a(F)\) bound the source on those tubes. The width is independent of \(s\) and \(\delta\); no virtual member is included.

Then

\[
\boxed{
\left\|\mathcal L_{e,j,\boldsymbol a}[F](t_0,u_0)\right\|
\le
\exp\!\left[Cs\left(1+\log\frac{s+1}{\delta}\right)\right]
M_a(F).
}
\tag{11}
\]

The source hypothesis includes holomorphy in the parameters, not only bounded values on the real contour. It permits the exact regular physical source and an already established joint analytic source operation; it does not manufacture such an operation.

Choose

\[
t(z)=t_0e^z,\qquad
u(z)=u_0e^{\sqrt2 z},\qquad
R=\frac{c_1\delta}{(s+1)^2}.
\tag{12}
\]

The complete local layer period is holomorphic for \(|z|\le2R\). For a direct contour realization, take successive narrow layer widths separated by \(c_2\delta/(s+1)\), with the positive primitive thinner than the first central width. All adjacent product boundaries are then clear; the small parameter change in (12) preserves the clearances and keeps both scalar moduli outside one. This is the complete contour period, with adjacent angular pieces and their faces reassembled. Its holomorphy does not assert that individual Young or color summands are regular.

Each physical content moves by at most \(CsR\) on this disk, inside the stated fixed member tube. In (9), at most \(C(s+1)^2\) distinct exponent and sign patterns can occur over all allowed diagrams. The elementary quadratic-irrational inequality gives

\[
|A+\sqrt2 B|\ge\frac{c_3}{s+1}
\qquad ((A,B)\ne(0,0)).
\tag{13}
\]

Each factor in (9) has at most one zero in \(|z|\le4R\). Choose a radius \(\rho\in[R,2R]\) separated from every such zero modulus by at least

\[
\frac{c_4R}{(s+1)^2}
\asymp\frac{\delta}{(s+1)^4}.
\tag{14}
\]

This is possible because there are only \(O(s^2)\) excluded moduli. The exponential-factor estimate and (13) give, on \(|z|=\rho\),

\[
|1-\sigma t(z)^A u(z)^B|
\ge\frac{c_5\delta}{(s+1)^5}
\tag{15}
\]

for every denominator factor. Factors without a nearby zero satisfy the same weaker bound. Numerator factors are bounded by a numerical constant under (10), while the monomial contribution is at most \(e^{Cs^2\delta}\le e^{Cs}\). The linear factor count therefore bounds each coefficient by the exponential in (11). The shape count \(4p(s+1)\le e^{C\sqrt{s+1}}\) is absorbed in the same allowance.

On the selected circle the generic residue formula evaluates the unchanged source at its physical alphabets. Hence its norm is bounded by (11) there. Apply Cauchy's formula to the complete holomorphic period to obtain (11) at zero. This handles color and provider confluence without estimating singular summands there, and without requiring a separate source-derivative seminorm. The Banach-valued statement follows by pairing with norm-one continuous linear functionals.

## Joint-source condition

A generic captured component is attached to one original root lattice. A negative first capture can activate a previously unmarked root, but each newly active root consumes an auxiliary label. If the total auxiliary deficit is \(D\), there are at most \(D\) active original roots, and the sum of the physical sizes of their captured components is at most \(2D\).

Consequently, if a jointly holomorphic insertion with the required norm has already been supplied for these component operations, their internal norm costs satisfy

\[
\sum_i Cs_i\left(1+\log\frac{s_i+1}{\delta}\right)
\le CD\left(1+\log\frac{D+1}{\delta}\right).
\tag{16}
\]

At \(\delta\asymp N^{-2}\) and \(D\le\kappa N\), this is \(O(D\log N)\), with no quadratic regulator logarithm. The already cleared remaining common circle is a separate signed block in the inward-completion identity.

The analytic qualification in (16) is substantive. The full product of \(Q\) factors between different captured components can have intercenter poles inside a fixed member tube. Placing that product in \(F\) does not make it holomorphic, and (11) cannot be applied separately to such meromorphic insertions. A joint contour or signed-source argument must first supply the admissible insertion. The result here settles the internal coefficient and confluence cost of complete local components under that hypothesis, while retaining every physical source slot and the original Fourier marks.
