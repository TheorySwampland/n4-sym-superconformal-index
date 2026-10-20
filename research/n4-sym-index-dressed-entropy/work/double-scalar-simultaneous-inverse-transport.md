# Simultaneous inverse transport

Date: 2026-10-20. A complete block of initially free negative-phase auxiliaries has an exact common-pool transport: captures do not create new poles for the remaining negative variables. Its weights depend on physical nodes and initial contours, rather than attachment histories. On the original equal-modulus root plateau, the return mismatch is zero for an initial outer circle and is supported by the initial inner circle. This does not turn the outgoing family into independent axes. A positive fork already produces a nonzero square, correcting the pure-axis reduction stated without that incidence guard in equation (10) of [first free inverse block](double-scalar-first-free-inverse-block.md). The unexpanded transport, plateau completeness, and face identities in that note are unaffected. The deduction awaits independent review.

The multi-inverse outgoing pool is [outgoing cloud subset](double-scalar-outgoing-cloud-subset.md). Its square coefficient and mirror are in [two-inverse outgoing pool](double-scalar-two-inverse-outgoing-pool.md). The result here supplies the free-block transport and its actual radial incidence; it does not repeat those outgoing expansions.

## Free block and unchanged pool

Keep a positive primitive factor

$$
\frac{(-1)^m\rho^m}{m!(D-m)!}\,
P_{D-m}(A^-_1,\ldots,A^-_{D-m})
\tag{1}
$$

unevaluated. Work in an actual residual monomial containing \(n\) still-free inverse auxiliary labels \(q_1,\ldots,q_n\). The original roots are fixed on their original unit-modulus paths. Let the positive primitive coordinates be \(X=(x_1,\ldots,x_m)\).

A complete negative block means that the contours and prescribed sweeps of these \(q\) labels lie in one negative-phase patch. Choose its angular width so that

$$
Q(q_a/q_b)
\quad\text{has no scalar pole throughout the product of these sweeps}.
\tag{2}
$$

Near the negative cubic phase this follows from angular separation: every such ratio is near phase zero. The double diagonal zero of \(Q(q_a/q_b)\) is retained.

The negative external pole pool is

$$
\mathcal P(V,X)
=\{w_j/t,w_j/u\}_j
\ \cup\ \{t x_a,u x_a\}_a,
\tag{3}
$$

with every other physical provider included if its scalar image lies in this patch. The \(w_j\) displayed here are original-root providers. Extra auxiliary providers do not count as new original marks. No omitted provider may be included in a holomorphic source without a clearance assumption.

After any \(q_a\) is captured at a point of (3), it remains in the same negative patch. Its interaction with every still-free negative \(q_b\) is therefore holomorphic by (2). The list (3) does not grow. This is the key distinction between negative-block transport and the later positive outgoing problem.

## Exact labeled expansion

Let \(C_j\) be the initial chain of \(q_j\), \(C'_j\) its prescribed terminal chain, and \(n_j(p)\) the signed winding difference of that actual sweep at \(p\). For a constant-height closed sector it is \(1_{R_j}-1_{R'_j}\). For the global periodic height prescription it is the sheared-strip function of equations (19a)–(19b) in the first-free note.

At generic nodes, let \(\operatorname{Res}_{q_j=p}\) include the actual logarithmic residue sign. Applied to the complete physical density \(\Omega\), the transport is

$$
\boxed{
\begin{aligned}
\int_{\prod_{j=1}^n C_j}\Omega
={}&
\sum_{S\subseteq\{1,\ldots,n\}}
\ \sum_{\substack{f:S\hookrightarrow\mathcal P}}
\left(\prod_{j\in S}n_j(f(j))\right)\\
&\qquad{}\times
\int_{\prod_{j\notin S}C'_j}
\operatorname*{Res}_{q_j=f(j),\,j\in S}\Omega .
\end{aligned}
}
\tag{4}
$$

The empty assignment gives the terminal period. Formula (4) follows by applying the one-coordinate residue identity to each free negative variable. The negative operations commute under (2). A repeated node has two simple external poles and the double \(q_a=q_b\) zero, so its iterated residue vanishes. This removes noninjective maps; it does not remove two distinct colors at the same original anchor.

Every coefficient and normalization in (1) remains outside (4). There is no new factorial chosen for a residual monomial. If a separately normalized symmetric block has identical chains, its familiar \(1/[r!(n-r)!]\) form follows by collecting the \(r\) captured labels, but that collection is not needed for the labeled identity.

At coincident pool nodes, the right side means the complete grouped current obtained from the finite contours. Individual subset residues need not remain bounded. In particular, this statement does not permit termwise exchange of the later positive-root residues with a shared-node limit.

The original phase is

$$
\Phi_\lambda
=\exp\!\left(2\pi i\lambda
\sum_{\text{original labels}}z_j\right).
\tag{5}
$$

No operation in (4) moves an original coordinate or replaces an original mark by an auxiliary. The full source and every exceptional pair factor remain in \(\Omega\).

## Face incidence

For an assignment \(f\), its clipping weight is

$$
N_f=\prod_{j\in S}n_j(f(j)).
\tag{6}
$$

Thus its complete codimension-one stopping contribution is explicitly

$$
dN_f
=\sum_{j\in S}
d[n_j(f(j))]
\prod_{\substack{a\in S\\a\ne j}}n_a(f(a)).
\tag{7}
$$

Each factor uses the actual initial, terminal, angular, and transition sides of the corresponding physical-label sweep. The side formulas are (12) and (19b) of the first-free note. Higher intersections use their oriented products. For example, the two orders of a codimension-two boundary have opposite wedge signs, so they cancel in \(d^2N_f\); they are not separately assigned new capture coefficients.

Adjacent sector descriptions use the same physical-label height map. Their common-side winding derivatives cancel before the positive primitive is expanded. Equation (7) preserves that cancellation with the other clipping factors present. Original-root boundaries remain external boundaries of the same physical integral. A subdivision of them has opposite internal-face orientations for the entire block (4), while their actual outer faces remain.

There are at most \(n\le D\) free-coordinate transport events. An inverse-root capture introduces at most one original anchor per captured label; a forward capture at \(c x_a\) uses an existing positive coordinate. Face differentiation introduces no new physical label. The number of new original marks is therefore at most \(n\), and the physical alphabet remains \(O(D)\) beyond the retained core. This is a support and incidence count, not a norm bound for the grouped residues.

## Saturated radial weight

Take the original equal-modulus wall

$$
|t|=|u|=e^\delta,\qquad |v_i|=|w_j|=1.
\tag{8}
$$

Before evaluating the positive primitive, its root nodes have \(|x_a|=e^\delta\). The two negative pole levels after such a capture are therefore

$$
|w_j/b|=e^{-\delta},
\qquad
|c\,s\,v_i|=e^{2\delta}.
\tag{9}
$$

The actual central/complement cuts avoid this entire negative light cloud. On its constant-height plateau, a circle factor of initial radius \(R\) and cleared terminal radius \(R'\) has the two constant weights

$$
c_R^-=
\mathbf1_{e^{-\delta}<R}
-\mathbf1_{e^{-\delta}<R'},
\qquad
c_R^+=
\mathbf1_{e^{2\delta}<R}
-\mathbf1_{e^{2\delta}<R'}.
\tag{10}
$$

The angular membership is one for the whole cloud. Formula (10) is the radial part of the actual winding function; it neither moves a root endpoint nor introduces a cut through a light phase. Assume \(R'\) lies strictly on one side of both levels in (9).

For every initial outer circle with \(R>e^{2\delta}\),

$$
c_R^-=c_R^+.
\tag{11}
$$

It therefore gives a complete, equally weighted negative pole pool. Its shared-node limits must be taken in that complete period, including both root and positive-auxiliary providers.

For the prescribed initial inner circle \(b_0=e^{-\delta/2}\),

$$
\boxed{c_{b_0}^- - c_{b_0}^+=1.}
\tag{12}
$$

This is independent of whether the cleared terminal circle is inside both levels or outside both. The sign of that circle factor in the original annular polynomial remains outside (12). For example, \(C_R-C_{b_0}\) carries the negative of this mismatch. Distinct initial radial levels are not replaced by a common coefficient.

These observations apply to the inverse-phase summand of the full global transport. Other phase pole families and transition pieces remain in the full current. A whole complementary sector contains more than the negative plateau and has not been identified with a negative-only product.

## Exact return mismatch

One positive capture \(x=sv\) already displays the significance of (12). Write \(z=v/w\). The inverse \(q=w/s\) and forward \(q=s^2v\) residues give, respectively,

$$
-R_s^2\,Q(z)Q(sz)^2Q(s^2z)\,
F(v,sv,w/s,w;\mathcal X)
\tag{13}
$$

and

$$
C_{3,s}\,Q(z)Q(sz)Q(s^2z)\,
F(v,sv,s^2v,w;\mathcal X),
\qquad
C_{3,s}=R_s^2Q(s^2).
\tag{14}
$$

Their logarithmic \(z\)-residues at \(z=s^{-3}\) are opposite:

$$
+A_{4,s}F(v,sv,s^2v,s^3v;\mathcal X),
\qquad
-A_{4,s}F(v,sv,s^2v,s^3v;\mathcal X),
\tag{15}
$$

where

$$
A_{4,s}=R_s^3Q(s^2)^2Q(s^3).
\tag{16}
$$

The original marks in both expressions are \(v\) and \(w\); at the residue \(w=s^3v\). Their physical sources and marked Fourier factors agree. Hence, on a plateau where the two weights in (10) are constant, the selected residue amplitudes have combined return coefficient

$$
\boxed{
A_{4,s}(c_R^- - c_R^+)\,
F(v,sv,s^2v,s^3v;\mathcal X).
}
\tag{17}
$$

This is an actual source-preserving cancellation for a saturated outer circle and an actual nonzero mismatch for the initial inner circle. If a sweep boundary lies between the nodes, their amplitudes must retain that boundary current. Equality of the two source values at the meromorphic collision does not remove the physical winding difference on the original root domain.

## Shared-parent feedback and correction

The simple wrong-color wheel argument is insufficient after more than one positive capture. Take the positive fork

$$
x_1=tv,\qquad x_2=uv.
\tag{18}
$$

Its normalized primitive coefficient is \(R_tR_uQ(t/u)\); the \(1/2!\) has already combined its two orders. The negative variable sees

$$
Q(q/v)Q(q/(tv))Q(q/(uv)).
\tag{19}
$$

At \(q=tu\,v\), two scalar poles coincide and the original-root wheel supplies only one zero. The remaining simple residue is nonzero. The complete square coefficient is

$$
\boxed{
\mathcal A_\square^+
=
\frac{
(t-1)^3(u-1)^3(tu+1)(tu^2-1)(t^2u-1)}
{(t+1)(t-u)^2(t-u^2)(t^2-u)(u+1)(tu-1)}.
}
\tag{20}
$$

Its source is exactly \(F(v,tv,uv,tu\,v;\mathcal X)\), with only \(v\) marked as an original root. The actual free-\(q\) clipping is \(n_q(z_v+\ell_t+\ell_u)\), which is the forward weight in (10) on the equal-modulus plateau.

This coefficient follows either by the mirrored calculation in the outgoing-pool note or directly from

$$
\mathcal A_\square^+
=R_t^2R_u^2Q(t/u)\,
(tu)\,Q'(tu).
\tag{21}
$$

The two moving poles \(q=u x_1\) and \(q=t x_2\) must be grouped before the fork limit. Their sum is a first divided difference whose derivative differentiates the single wheel zero. Bounding or specializing the two residues separately would erase (20).

Accordingly, equation (10) of the first-free note is valid for the pure-axis piece only when these additional shared-parent incidences are excluded, for instance in the isolated one-positive-variable situation. It is not the full mixed term of an arbitrary \(\rho^m\). Its preceding unexpanded equation (6) remains the exact identity and supplies the square when evaluated with its full incidence.

The many-negative expansion (4) retains this feedback because it leaves the positive primitive unevaluated. It does not assert that positive outgoing pools remain fixed after inverse captures: an inverse fork has the corresponding nonzero outgoing square. The complete outgoing subset construction, rather than independent axis factors, is required next.

## Remaining scope

The free negative block has common physical winding weights, no growth of its own negative pole pool, exact shared-face cancellation, and the outer/inner separation (11)–(17). These facts permit grouping before attachment assignments and remove artificial assignment-dependent clipping at this stage.

They do not supply a norm for the residual inner-circle polar family, eliminate its squares and further shared-parent incidences, or represent a previously merged stopped component by a new free coordinate. Original-root roof and endpoint-curtain deformations can make the winding weights depend on the root position again. Processing the free block first postpones that issue but does not prove that the resulting full outgoing family avoids it. All such source, Fourier, and boundary data remain in the actual current.
