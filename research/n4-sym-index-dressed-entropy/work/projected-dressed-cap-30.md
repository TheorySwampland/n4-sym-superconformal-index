# Projected dressed entropy cap

Date: 2026-10-23. This exploration supplies a two-variable exact-index diagnostic with a rigorously determined gravitational target. The projection has a strict distinction between the full dressed maximum and every ordinary core beyond the scalar onset. The geometric proof is independent of index asymptotics. A projected index coefficient remains a signed sum, so equality of its rate to this cap is an additional question, not a consequence of the original coefficient-window conjecture.

## Balanced projection

Set

\[
x_1=z^2,\qquad x_2=x_3=t,\qquad y=zt,
\qquad p=q=zt.
\]

The exact SU(N) specialization is

\[
J_N(z,t)=\mathcal I_N(z^2,t,t,zt)
=\sum_{L,K\ge0}d_N(L,K)z^Lt^K,
\]

\[
f(z,t)=1-\frac{(1-z^2)(1-t)^2}{(1-zt)^2}.
\tag{1}
\]

Its Adams operation is ordinary substitution \(f(z^m,t^m)\). The exact signed projected coefficient is

\[
d_N(L,K)=\sum_{\substack{2a_1+a_4=L\\a_2+a_3+a_4=K}}c_N(a).
\tag{2}
\]

The support cone from [coefficient.md](coefficient.md) makes this a finite sum. Put \(v=a_4\). Then

\[
|v|\le\min(L,K),\qquad v\equiv L\pmod2,\qquad
 a_1=(L-v)/2,
\]

and \(a_2+a_3=K-v\), with each of \(a_2,a_3\) at least \(\max(0,-v)\). There are \(O((1+K)(1+\min(L,K)))\) terms. In particular, the fiber has only polynomially many terms at \(L,K=O(N^2)\), and

\[
|d_N(L,K)|\le\sum_{a\text{ in fiber}}|c_N(a)|.
\tag{3}
\]

This is a lower diagnostic for the absolute full-coefficient sum. Projection can introduce further cancellation and does not yield an upper bound on that sum.

In physical charges the two projected coordinates are

\[
\ell(b)=2q_1+j_1+j_2,\qquad
k(b)=q_2+q_3+j_1+j_2.
\tag{4}
\]

Their values on the five nonnegative dressing generators are \((2,0),(0,1),(0,1),(1,1),(1,1)\). Therefore the projection of the dressing cone is exactly \(\mathbb R_{\ge0}^2\). The projected dressed optimization is precisely the maximum core entropy subject to

\[
\ell(b)\le\ell,\qquad k(b)\le k.
\tag{5}
\]

The phase slice in (1) retains equal spins and equal second/third electric potentials. It contains the fugacity phases of the symmetric scalar-onset core. This makes it preferable to a projection imposing a fixed unrelated electric/angular phase difference.

## Relaxed transverse cap

Fix \(B>0\). Let \(s>1\) be the unique solution of

\[
B=\frac{s^3-s}{2},\qquad
q_* =\frac{s^2-1}{4},\qquad a_* =\frac{s^3}{2}.
\]

Define

\[
S(B)=2\pi\sqrt{q_*(3q_*+1-s)}.
\tag{6}
\]

The following stronger relaxed optimization has the exact value

\[
\boxed{\sup_{b\in\overline B:\,q_2+q_3+j_1+j_2\le2B}
 s_{\mathrm{BH}}(b)=S(B).}
\tag{7}
\]

Its unique positive-entropy maximizing core is

\[
b_*=(q_*+s/2,q_*,q_*,q_*(2s-1),q_*(2s-1)).
\tag{8}
\]

Uniqueness includes the indicated equality of the second and third electric charges and the two spins. Thus the permutations preserving the constraint do not give distinct cores.

### Spin reduction

Write \(j_1=j+e,j_2=j-e\), and set

\[
Q=q_1+q_2+q_3,\quad H=Q+\tfrac12,
\quad C=q_1q_2+q_1q_3+q_2q_3,\quad T=q_1q_2q_3.
\]

The sheet is

\[
F=T+\tfrac12(j^2-e^2)-H(C-j)=0.
\]

At fixed electric charges replace the spins by equal spins

\[
j'=-H+\sqrt{(H+j)^2-e^2}.
\tag{9}
\]

The regularity proof in [geometry.md](geometry.md), under “Spin reduction,” establishes \(j'>0\), all pairwise inequalities, and \(j'\le j\). Consequently this replacement remains feasible for (7) and increases entropy; the increase is strict unless \(e=0\). Thus every maximizer has equal spins.

For completeness, the only possibly delicate regularity case is one negative electric charge \(-x\). Write the others \(x+c,x+d\), with \(c,d\ge0\). Positive area and original feasibility imply \(cd>x^2+x\). The equal-spin sheet polynomial evaluated at spin \(x\) is \((x-cd)(2c+2d+4x+1)/2<0\); because that polynomial is increasing for nonnegative spin, its positive root obeys \(j'>x\). Hence the cross-pair inequalities survive the replacement.

### Attainment and saturation

Write

\[
q_1=x,\qquad q_2=q+d,\qquad q_3=q-d.
\]

Positive entropy implies \(q>0,j>0\). The constraint is \(q+j\le B\), so both variables are bounded. Cross-pair positivity gives \(|d|\le q+j\le B\), and \(x\ge-j\ge-B\).

Only \(x\to+\infty\) can escape. The sheet identity

\[
A=\frac{x(q^2-d^2)+j^2/2}{x+2q+1/2}
\tag{10}
\]

bounds \(A\) uniformly along such a sequence. On the other hand,

\[
A=2xq+q^2-d^2-j
\]

then forces \(q=O(x^{-1})\). Equation (10) gives \(A\le q^2+O(x^{-1})\to0\). Thus every positive-entropy superlevel set is compact. Small equal-charge cores provide positive feasible entropy, so a positive maximum is attained.

Every pairwise inequality is strict at a positive-entropy sheet point, as proved directly in [geometry.md](geometry.md), under “Continuity.” Also the positive-root equal-spin sheet is smooth because \(F_j=j+H>0\) with the electric charges held fixed.

If the transverse constraint were slack at a maximum, it would be an unconstrained stationary point of \(A\) as a function of the three electric charges. Its derivatives are

\[
\frac{\partial A}{\partial q_i}
=\frac{j(q_k+q_l)+q_kq_l-A}{j+H}.
\]

Subtracting any two stationary equations gives \((q_k-q_i)(j+q_l)=0\). Strict pairwise positivity therefore forces all three electric charges equal. On that positive branch

\[
\frac{dA}{dq}=\frac32(\sqrt{1+4q}-1)^2>0,
\]

which excludes stationarity. Therefore \(q+j=B\).

### Electric symmetry

Use \(j=B-q\) from now on. Then

\[
A=q^2-d^2+2xq-j,
\quad
F=x(q^2-d^2)+\tfrac12j^2-(x+2q+\tfrac12)A.
\tag{11}
\]

The sheet is smooth in \(x\), since

\[
F_x=-(2A+2q^2+2d^2+q+j)<0.
\tag{12}
\]

Suppose a maximum had \(d\ne0\). Stationarity in \(x,d\) gives

\[
A_dF_x-A_xF_d=0,
\quad A_x=2q,\quad A_d=-2d,
\quad F_d=2d(2q+\tfrac12).
\]

Hence \(F_x=-2q(2q+1/2)\). Comparing with the expanded form \(F_x=j-4xq-4q^2-q\) yields

\[
j=4xq.
\tag{13}
\]

In particular \(x>0\). Substituting (13) into \(F=0\) gives

\[
d^2=q^2-4qx^2-2qx,\qquad A=4qx^2.
\tag{14}
\]

The remaining \(q\)-stationarity equation is

\[
(2q+\tfrac12)A_q+F_q=0.
\]

Before substitution, its left-hand side is

\[
B+2d^2-2q^2-4qx-q-2x^2-x.
\]

Using \(B=q+j=q(4x+1)\) and (14), it becomes

\[
-x(4q+1)(2x+1),
\]

which is strictly negative. This contradiction proves \(d=0\) at every maximum.

The problem has therefore reduced to the symmetric relaxed problem already solved algebraically in [geometry.md](geometry.md). Its stationary equations give

\[
B^2=4q^2(4q+1),\qquad x=q+\frac{\sqrt{4q+1}}2.
\tag{15}
\]

The first equation has exactly one positive solution. Equations (15), \(j=B-q\), and the parametrization above give (8), prove uniqueness, and establish (7). No symmetry assumption was imposed on the original relaxed optimization.

## Exact projected plateau and ordinary gap

For the balanced projection define the gravitational fiber maximum by taking the supremum of the original dressed entropy over all \(\alpha\in C\) with \(2\alpha_1+\alpha_4=\ell\) and \(\alpha_2+\alpha_3+\alpha_4=k\). Equations (5)–(8) imply

\[
\boxed{\sup_{\alpha\text{ in fiber}}\widehat s_{\mathrm{dress}}(\alpha)
=S(B)\quad\text{if }k=2B,\ \ell\ge2a_*.}
\tag{16}
\]

The upper bound \(S(B)\) holds for every \(\ell\ge0\). For equality, the core (8) has \((\ell,k)=(2a_*,2B)\), and adding the first scalar supplies all excess \(\ell\). Equivalently, the fiber contains \((\ell/2,B,B,0)\).

There is a strict distinction from the ordinary-core projection whenever \(\ell>2a_*\):

\[
\boxed{\sup_{b\in\overline B:\,\ell(b)=\ell,\ k(b)=2B}
 s_{\mathrm{BH}}(b)<S(B).}
\tag{17}
\]

Indeed the constraint set is compact. One way to see this is to project it to the compact support-cone fiber described after (2), then use the uniform core bound in [geometry.md](geometry.md). A maximum with value \(S(B)\) would have to be the unique relaxed maximizing core (8), but that core has \(\ell=2a_*\). This is impossible for the indicated strict inequality. If the ordinary-core set is empty, (17) is understood with supremum \(-\infty\).

The ordinary maximum has a stronger exact description whenever \(a=\ell/2>B\). Put \(c=a-B>0\), use mean spin \(j\), and write

\[
q=(q_2+q_3)/2=B-j,\qquad x=q_1=a-j=c+q,
\qquad \delta=(q_2-q_3)^2/4,\qquad e=(j_1-j_2)/2.
\]

Pairwise positivity implies \(0\le q\le B\). Define

\[
A_0(q)=2cq+3q^2+q-B,
\]

\[
F_0(q)=(c+q)q^2+\frac{(B-q)^2}{2}
-(c+3q+\tfrac12)A_0(q).
\]

The full area and sheet equation, with both asymmetries retained, are

\[
A=A_0(q)-\delta,\qquad
e^2=2F_0(q)+(4q+1)\delta.
\]

Thus \(\delta\ge\max(0,-F_0(q)/(2q+1/2))\), which proves

\[
A\le\min\{A_0(q),G(q)\},
\]

\[
G(q)=A_0(q)+\frac{F_0(q)}{2q+1/2}
=\frac{B^2/2+cB-(c+2c^2)q-(1/2+4c)q^2-2q^3}{2q+1/2}.
\tag{18}
\]

Here \(A_0\) strictly increases. The numerator of \(G\) strictly decreases and its denominator increases, so \(G\) strictly decreases wherever it is positive. The unique zero \(q_A\in(0,B)\) of \(A_0\) obeys \(G(q_A)>0\), because \(F_0(q_A)=(c+q_A)q_A^2+(B-q_A)^2/2>0\). Also \(G(B)<0\). Consequently there is exactly one positive intersection \(q_0\in(q_A,B)\) of \(A_0\) and \(G\), equivalently the unique positive-area root of the cubic \(F_0(q_0)=0\). The maximum of their pointwise minimum occurs there. Taking \(\delta=e=0\) realizes that bound with all five physical charges positive. Therefore the complete ordinary projected maximum, including unequal spins and electric charges, is

\[
\boxed{S_{\mathrm{ordinary}}(a,B)=2\pi\sqrt{A_0(q_0)}
\quad(a>B).}
\tag{19}
\]

For the concrete intensive target \(a=0.7,B=0.075\), the balanced ray is

\[
\ell=1.4,\qquad k=0.15.
\]

Solving the cubic in (6) gives the numerical values

\[
s\simeq1.06792301369,\qquad a_*\simeq0.608961506845,
\qquad S(B)\simeq0.227765030424.
\]

Thus this ray lies strictly inside the projected scalar-dressed plateau. The equal-spin/equal-transverse ordinary core has

\[
j\simeq0.0424946517849,\quad
q_1\simeq0.657505348215,\quad q_2=q_3\simeq0.0325053482151,
\]

and entropy approximately \(0.227137494012378746\). Equation (19) proves this is the global ordinary projected maximum. Thus the dressed/ordinary gap at this fixed ray is approximately \(0.000627536411855291\). The decimal values are high-precision numerical evaluations of the displayed exact algebraic formulas; the strict gap itself follows without numerical certification from uniqueness and (17).

## Twisted comparison

A second useful diagnostic is

\[
\widetilde J_N(z,t)=\mathcal I_N(z,t,t,-t),
\qquad
\widetilde d_N(L,K)=
\sum_{\substack{a_1=L\\a_2+a_3+a_4=K}}(-1)^{a_4}c_N(a).
\tag{20}
\]

Here \(\max(-L,-K)\le a_4\le K\), so the fiber is again finite. The relaxed cost is the same \(k(b)\), and its projected dressed maximum is \(S(B)\) for \(K/N^2\to2B\) and \(L/N^2\to a\ge a_*\). The analogous ordinary-core strict gap follows from the same unique relaxed maximizer and compact fiber argument.

The Adams operation must retain the original sign:

\[
f_m=1-\frac{(1-z^m)(1-t^m)^2}
{(1-(-1)^m t^m)(1-(-1)^m z^m t^m)}.
\tag{21}
\]

Using a minus sign at every \(m\) would compute a different series.

Untwisted substitution \(y=t\) instead gives

\[
f=\frac{z+t-2zt}{1-zt},
\]

which is the facet single-letter function \(f_0(z,t;zt)\). The facet rank-uniform norm theorem in [coefficient.md](coefficient.md) therefore gives zero \(N^2\)-scale growth for those untwisted projected coefficients at bounded intensive labels. This is a concrete warning that a projection may erase the very entropy being tested.

## One-degree covariant benchmark

For \(q\) a formal scalar variable, set

\[
H_N(q)=\int_{SU(N)}\operatorname{PE}[q\chi_{\mathrm{adj}}],dU
=\prod_{j=2}^N(1-q^j)^{-1}.
\]

There is the exact identity

\[
\int_{SU(N)}\operatorname{PE}[q\chi_{\mathrm{adj}}]
\chi_{\mathrm{adj}},dU
=H_N(q)(q+q^2+\cdots+q^{N-1}).
\tag{22}
\]

A short derivation avoids an external invariant-theory assumption. For U(N), the scalar Cauchy expansion is \(\sum_{\ell(\lambda)\le N}q^{|\lambda|}s_\lambda(U)s_\lambda(U^{-1})\). Multiplying by \(p_1(U)p_1(U^{-1})\), Pieri and orthogonality count the addable rows of \(\lambda\). Write its gaps as \(m_j=\lambda_j-\lambda_{j+1}\). Row one is always addable; row \(j+1\) is addable exactly when \(m_j\ge1\). The partition weight is \(q^{\sum j m_j}\), so the weighted count equals

\[
\frac{1+q+\cdots+q^{N-1}}{\prod_{j=1}^N(1-q^j)}.
\]

Removing the trace-singlet scalar factor and replacing \(p_1p_{-1}\) by \(\chi_{\mathrm{adj}}=p_1p_{-1}-1\) proves (22).

In the balanced specialization, \(f=z^2+2(1-z)(1-z^2)t+O(t^2)\). Therefore

\[
\boxed{[t]J_N(z,t)=
\frac{2(1-z)(1-z^2)(z^2+z^4+\cdots+z^{2N-2})}
{\prod_{j=2}^N(1-z^{2j})}.}
\tag{23}
\]

In the twisted specialization, \(f=z+(1-z)(3+z)t+O(t^2)\), and

\[
\boxed{[t]\widetilde J_N(z,t)=
\frac{(1-z)(3+z)(z+z^2+\cdots+z^{N-1})}
{\prod_{j=2}^N(1-z^j)}.}
\tag{24}
\]

These identities test all scalar degrees simultaneously, including the SU(N) trace removal and the finite-rank cutoff. They are more informative than checking a few stable low-degree coefficients.

## Asymptotic interpretation

Any sequence of nonzero projected coefficients with labels converging to a fixed intensive pair selects a full coefficient at least as large up to a polynomial factor. Compactness gives an accumulation point of the corresponding full-charge fiber and therefore a lower bound on an upper local full-coefficient rate at that point. It does not give a lower local rate through every rank or identify a unique four-charge point.

With the established zero boundary-window rate from [macdonald-cycle.md](macdonald-cycle.md) and [normalized-pieri.md](normalized-pieri.md), a projected rate strictly above the positive cap (16) would force an interior counterexample to the requested universal equality. This implication explicitly uses that boundary result; exact facet bounds alone would not exclude intensive accumulation at the boundary from nearby interior points.

A projected rate strictly between the ordinary cap (17) and the dressed cap would already exclude an explanation using only ordinary cores, while remaining compatible with the specified full dressed comparison. A rate below the dressed cap does not refute that comparison, because the signed projection can cancel exponentially. Finite-rank data establish none of these limiting inequalities by themselves.
