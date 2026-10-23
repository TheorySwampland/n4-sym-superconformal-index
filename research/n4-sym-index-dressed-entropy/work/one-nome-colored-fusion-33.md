# Colored three-string fusion with Bethe denominators

At a generic three-string, the complete set of \(50^3\) internal nome colors has an exact local reduction. For the normal Grothendieck residue with two chosen Bethe denominators, 61,250 color triples vanish identically. The remaining 63,750 triples fall into three cyclic order sectors and require only a first Taylor jet. This vanishing includes the analytic higher terms of the denominators; it is not a leading-action estimate.

The full three-denominator kernel has a complementary local property: after blowing up the two normal coordinates, its exceptional-divisor residue is a rational one-form in the normal direction, regular at infinity. Its total residue over the complete normal-direction sphere vanishes, color by color. The physical coherent-shift contour has not been identified with that complete cycle. Consequently these results do not prove that the physical three-string contribution vanishes, or determine the pressure of the clock block.

## Convention and domain

Keep

\[
L=50,\qquad \Delta=17\omega+\frac23,\qquad 3\Delta=(L+1)\omega+2,
\]

and the physical pair weight and reduced monodromy

\[
W(z)=\frac{\Gamma(z+\Delta)^3\Gamma(-z+\Delta)^3}{\Gamma(z)\Gamma(-z)},\qquad
\chi_i=(-1)^{N-1}\prod_{j\ne i}S(z_i-z_j),
\]

\[
\Gamma(z)=\Gamma_e(z;\omega,L\omega),\qquad
S(z)=-\left[\frac{\theta_0(z+1/3;\omega)}{\theta_0(z-1/3;\omega)}\right]^3.
\tag{1}
\]

All these are the exact physical conventions from [one-nome-jacobian-31.md](one-nome-jacobian-31.md). The underlying finite BA shift relation is \(\mathcal Z(z_i-L\omega)=\chi_i\mathcal Z(z)\), as in [Aharony et al., equations (2.8)–(2.9)](https://arxiv.org/html/2402.03977v2).

Use the local three-string coordinates

\[
(z_0,z_1,z_2)=(s,s+\Delta+a,s+2\Delta+a+b),\qquad t=a+b.
\tag{2}
\]

The other \(n=N-3\) particles are spectators \(w_j\). Unless explicitly stated otherwise, the spectators and the center are generic: there are no additional collision divisors, all regular factors below are analytic and nonzero, and the normal resultant (5) is nonzero. The residue is taken at fixed \(s,w\). It is a local operation, distinct from choosing the physical global residue cycle.

The SU constraint can be retained using the anchored color trace on \(\gcd(N,50)=1\); the exact all-rank charge-sector version is in [one-nome-coherent-clock-trace-32.md](one-nome-coherent-clock-trace-32.md). A proposed rank reduction must retain that charge-sector bookkeeping, since \(\gcd(N-3,50)\) need not equal \(\gcd(N,50)\).

## Normal denominator and center condition

Put

\[
e_r=(-1)^{N-1}\prod_{j=1}^{n}S(s+r\Delta-w_j),\qquad r=0,1,2.
\]

The order-three identity \(S(z)S(z+\Delta)S(z+2\Delta)=-1\) gives \(e_0e_1e_2=1\). With analytic units \(E_r(a,b)\) satisfying \(E_r(0,0)=e_r\), the string operators have the exact local forms

\[
\chi_0=-E_0\frac{t^3}{a^3},\qquad
\chi_1=E_1\frac{a^3}{b^3},\qquad
\chi_2=-E_2\frac{b^3}{t^3}.
\tag{3}
\]

For the first two denominators, write

\[
D_0=a^3+E_0(a,b)t^3,\qquad D_1=b^3-E_1(a,b)a^3,
\]

and denote their homogeneous cubic parts by

\[
d_0=a^3+u t^3,\qquad d_1=b^3-v a^3,\qquad u=e_0,\quad v=e_1.
\tag{4}
\]

They form an isolated normal complete intersection precisely when

\[
R(u,v)=(1+u+uv)^3-27u^2v\ne0.
\tag{5}
\]

For example, eliminating \(b/a\) from \(d_0=d_1=0\) gives (5). In terms of

\[
P(s)=\prod_{j=1}^{n}\theta_0(s-w_j;\omega),\qquad P_\pm=P(s\pm1/3),\quad P_0=P(s),
\]

the exact ratios give

\[
u=(P_+/P_-)^3,\qquad v=(P_0/P_+)^3,
\]

\[
R=\frac{(P_+^3+P_0^3+P_-^3)^3-27(P_+P_0P_-)^3}{P_-^9}.
\tag{6}
\]

The numerator factors into the nine linear theta combinations \(P_++\zeta^kP_0+\zeta^lP_-\), \(k,l\in\{0,1,2\}\), with \(\zeta=e^{2\pi i/3}\). Changing nome lifts only permutes the cube-root labels.

There is an exact lower-rank equation behind this calculation. Every spectator receives the factor \(-1\) from the fused three-string; this cancels the change of the reduced-BA sign under \(N\mapsto N-3\). Thus the spectator reduced equations become those at rank \(N-3\).

The [smooth-Hesse closure](one-nome-fusion-normal-closure-33.md), using [one-nome-hesse-classification-31.md](one-nome-hesse-classification-31.md), shows that on the admissible smooth-Hesse spectator branch, \(R\) has no new zeros away from the existing collision divisors \(P_0P_+P_-=0\). On the linear continuous branch, it vanishes identically. The isolated normal residue below therefore applies to the former branch, not to the unresolved continuous branch.

## Exact classification of every internal color

Let each string particle carry \(m_r\in\{0,\ldots,L-1\}\). The physical gaps are

\[
\Delta+a+(m_0-m_1)\omega,\quad
\Delta+b+(m_1-m_2)\omega,\quad
2\Delta+t+(m_0-m_2)\omega.
\tag{7}
\]

For an integer \(k\), the additive elliptic gamma has valuation

\[
\operatorname{ord}_{z=k\omega}\Gamma(z)
=\left\lfloor\frac{k-1}{L}\right\rfloor.
\tag{8}
\]

This follows by counting the pairs of nonnegative integers producing each pole or zero. Consequently

\[
\operatorname{ord}_{a=0}W(\Delta+k\omega+a)
=-3\left(1+\left\lfloor k/L\right\rfloor\right),
\]

\[
\operatorname{ord}_{t=0}W(2\Delta+k\omega+t)
=3\left(1+\left\lfloor k/L\right\rfloor\right).
\tag{9}
\]

In (7), every color difference lies between \(-(L-1)\) and \(L-1\). Define

\[
I_a=\mathbf1_{m_0\ge m_1},\qquad
I_b=\mathbf1_{m_1\ge m_2},\qquad
I_c=\mathbf1_{m_0\ge m_2}.
\]

After extracting an analytic unit, the colored internal triangle is exactly

\[
a^{-3I_a}b^{-3I_b}t^{3I_c}.
\tag{10}
\]

The Bethe operators are invariant under every integer nome shift, so the denominator functions \(D_0,D_1\) are common to all colors. Dividing by \((1-\chi_0)(1-\chi_1)\) gives

\[
\frac{F_m(s,a,b;w)\,P_m(a,b)}{D_0D_1},\qquad
P_m=a^{3(1-I_a)}b^{3(1-I_b)}t^{3I_c},
\tag{11}
\]

where \(F_m\) is analytic. The possibilities are:

| Color sector | Extracted physical triangle | \(P_m\) | Normal operation |
| --- | --- | --- | --- |
| \(m_0\ge m_1\ge m_2\) | \(t^3/(a^3b^3)\) | \(t^3\) | First jet |
| \(m_2>m_0\ge m_1\) | \(a^{-3}\) | \(b^3\) | First jet |
| \(m_1\ge m_2>m_0\) | \(b^{-3}\) | \(a^3\) | First jet |
| Every other ordering, including its ties | As in (10) | Homogeneous degree 6 | Exactly zero |

The three contributing counts are respectively

\[
\frac{L(L+1)(L+2)}6,\qquad
\frac{(L-1)L(L+1)}6,\qquad
\frac{(L-1)L(L+1)}6.
\]

Thus only \(L^2(L+1)/2\) of the \(L^3\) colors can contribute. For \(L=50\), the counts are \(22{,}100\), \(20{,}825\), and \(20{,}825\), totaling \(63{,}750\); the remaining \(61{,}250\) have zero normal residue.

To prove the vanishing with all analytic corrections included, scale \((a,b)=\lambda(A,B)\) on a normal residue contour for the isolated leading complete intersection. The two denominators contribute \(\lambda^6\), the differential contributes \(\lambda^2\), and a degree-6 numerator contributes \(\lambda^6\). The resulting residue tends to zero as \(\lambda^2\) times a bounded analytic function. The local residue is unchanged by shrinking the contour, hence is exactly zero. For degree 3, the leading homogeneous residue is zero by degree; the next coefficient is precisely the first Taylor jet. Higher jets do not contribute.

## Finite first-jet reduction

For \(P\in\{t^3,a^3,b^3\}\), define

\[
L_{P,a}(u,v)=\operatorname{Res}_0\frac{aP\,da\wedge db}{d_0d_1},\qquad
L_{P,b}(u,v)=\operatorname{Res}_0\frac{bP\,da\wedge db}{d_0d_1}.
\tag{12}
\]

Expand \(F_m=F_0+F_a a+F_b b+\cdots\), \(E_0=u+u_a a+u_b b+\cdots\), and \(E_1=v+v_a a+v_b b+\cdots\). The exact normal residue of (11) is

\[
F_aL_{P,a}+F_bL_{P,b}
+F_0\left(u_a\partial_uL_{P,a}+u_b\partial_uL_{P,b}
+v_a\partial_vL_{P,a}+v_b\partial_vL_{P,b}\right).
\tag{13}
\]

For the canonical sector, the companion [normal-closure calculation](one-nome-fusion-normal-closure-33.md) gives

\[
L_{t^3,a}=\frac{3(uv-2u+1)}{R},\qquad
L_{t^3,b}=-\frac{3(2uv-u-1)}{R}.
\tag{14}
\]

The other sectors satisfy \(L_{a^3,\bullet}=-uL_{t^3,\bullet}\) and \(L_{b^3,\bullet}=-uvL_{t^3,\bullet}\). Equations (11)–(14) are a finite local reduction of the complete colored normal trace, including the analytic denominator jets.

For fixed center \(s=z_0\), the denominator jets are especially explicit. Let

\[
\eta=3\left[\pi i-\partial_z\log\theta_0(1/3;\omega)\right],\qquad
V_1=\sum_j\partial_z\log S(s+\Delta-w_j).
\]

Then

\[
u_a=-2\eta u,\quad u_b=-\eta u,\qquad
v_a=(\eta+V_1)v,\quad v_b=-\eta v.
\tag{15}
\]

These coefficients, like the leading Bethe operators, are independent of all nome colors.

## Carry coefficient and surviving class

The contributing cyclic sectors can be unwrapped into a descending set of heights spanning less than \(L\).

* In the second sector, replace \(m_2\) by \(m_2-L\). This moves particle 2 by \(+L\omega\), so \(f_{\rm original}=\chi_2 f_{\rm unwrapped}\). Its leading numerator is therefore \(-e_2b^3\) relative to the unwrapped canonical unit.
* In the third sector, replace \(m_0\) by \(m_0+L\). This moves particle 0 by \(-L\omega\), so \(f_{\rm original}=\chi_0^{-1}f_{\rm unwrapped}\). Its leading numerator is \(-a^3/e_0\).

These are exact monodromy relations; their first jets must also be retained in (13). Modulo \((d_0,d_1)\),

\[
b^3=va^3,\qquad t^3=-a^3/u,\qquad e_2=(uv)^{-1},
\]

so both carried leading numerators reduce to \(+t^3\). Thus the surviving cyclic classes do not acquire an automatic alternating sign. The scalar leading classes agree; cancellation would have to come from the actual analytic coefficients, their jets, and the contour organization.

At zero normal order, each colored fused external interaction is a finite theta expression. Indeed,

\[
W(d)W(d+\Delta)W(d+2\Delta)
=\frac{J(d)J(d+2\Delta)}{J(d+\Delta)^2},\qquad
J(d)=-e^{-2\pi id}\theta_0(d;\omega)\theta_0(d;L\omega),
\tag{16}
\]

and an integer \(\omega\)-shift of any \(W\) introduces only a finite product of \(\theta_0(\cdot;L\omega)\) ratios. Therefore the zeroth fused value is the rank-\(N-3\) ordinary-particle kernel times a theta-composite interaction. The first normal jet can retain logarithmic gamma derivatives in relative directions; it does not follow from the theta value alone. This prevents claiming a closed recurrence within the original rank-\(N-3\) index without an additional cancellation theorem.

## Full three-denominator normal cycle

Retain all three string denominators and put \(a=\lambda x\), \(b=\lambda\). Their leading normal operators are

\[
q_0=-e_0\frac{(x+1)^3}{x^3},\qquad
q_1=e_1x^3,\qquad
q_2=-\frac{e_2}{(x+1)^3}.
\]

Define

\[
D(x)=\bigl[x^3+e_0(x+1)^3\bigr]
\bigl[1-e_1x^3\bigr]
\bigl[(x+1)^3+e_2\bigr].
\tag{17}
\]

After including \(da\wedge db=\lambda\,dx\wedge d\lambda\), every contributing color has a double pole in \(\lambda\). Its \(\lambda\)-residue is a rational one-form in \(x\), whose leading rational factor is respectively

\[
\frac{(x+1)^6}{D(x)},\qquad
\frac{(x+1)^3}{D(x)},\qquad
\frac{x^3(x+1)^3}{D(x)}.
\tag{18}
\]

Each multiplies a first-jet expression growing at most linearly in \(x\). The degree-6 sectors of (11) have no negative \(\lambda\)-power after the differential and give zero exceptional-divisor residue as well.

For clarity, in the canonical sector the first-jet multiplier is explicit. Put \(U_r=\sum_j\partial\log W(s+r\Delta-w_j)\), \(V_r=\sum_j\partial\log S(s+r\Delta-w_j)\), and \(c=\partial\log J(2\Delta)-2\partial\log J(\Delta)\). The relative jets of the three string operators are

\[
v_0=-\eta(2x+1),\quad
v_1=\eta(x-1)+xV_1,\quad
v_2=\eta(x+2)+(x+1)V_2.
\]

The multiplier is

\[
c(x+1)+xU_1+(x+1)U_2
+\sum_{r=0}^2\frac{q_rv_r}{1-q_r}
+\sum_{j\text{ free spectator}}
\frac{\chi'_j}{1-\chi'_j}
\left[-xV_{1j}-(x+1)V_{2j}\right],
\tag{19}
\]

where \(\chi'_j\) is the lower-rank reduced operator and \(V_{rj}=\partial\log S(s+r\Delta-w_j)\). The common prefactor is the rank-\(N-3\) kernel times the fused value (16) and the nonzero internal coefficient. Other contributing colors replace the physical numerator's first jet but have the same denominator jets.

For generic parameters, \(D(x)\) has degree nine. The first and third expressions in (18) are \(O(x^{-3})\), and the second is \(O(x^{-6})\). Thus each resulting one-form is \(O(x^{-2})\,dx\) or smaller and has no residue at infinity. The rational residue theorem proves

\[
\boxed{\sum_{\text{all finite normal-direction poles}}
\operatorname{Res}_x\operatorname{Res}_{\lambda=0}K_N=0.}
\tag{20}
\]

The identity holds color by color and hence for their complete finite sum. Exceptional parameter values where a direction moves to infinity require retaining that point of \(\mathbb P^1\); (20) is not permission to omit it.

## What remains open

The vanishing in (20) concerns the complete normal-direction cycle. A physical iterated or generalized BA contour may select only a subset of those directions, with orientations and nome-carry terms fixed by its global construction. No equality between that physical cycle and the complete cycle in (20) has been proved. The same distinction prevents promoting the exact two-denominator reduction (13) to a signed rank recurrence.

On the smooth-Hesse lower-rank branch, the new center resultant is controlled and no extra generic center pole appears. Existing spectator collisions, the first-jet insertions, all-rank SU charge sectors, and the continuous branch with \(R\equiv0\) remain. These are the concrete outstanding terms. The coherent clock-block pressure at \(\theta=1.3\) or at the confined control point is still undetermined.
