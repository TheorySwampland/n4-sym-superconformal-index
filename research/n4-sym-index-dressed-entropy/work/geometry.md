# Dressing geometry

This note gives analytic results for the gravitational functional in the [specified question](../input/81-n4-sym-index-dressed-entropy.md). They do not assume any index asymptotic or any existence theorem for dressed geometries. The derivations are complete at the algebraic level and remain subject to independent review.

## Feasibility reduction

Write the index charge as \(\alpha=(u_1,u_2,u_3,v)\). A representative of its index line is

\[
c=(u_1-z,u_2-z,u_3-z,v+z,z).
\]

For a fixed core \(b=(q_1,q_2,q_3,j_1,j_2)\), a nonnegative dressing exists exactly when

\[
\max(j_2,j_1-v)\le z\le\min_i(u_i-q_i).
\]

Equivalently, the core must satisfy the six inequalities

\[
q_i+j_2\le u_i,
\qquad
q_i+j_1\le u_i+v
\quad(i=1,2,3).
\tag{1}
\]

Thus the five dressing variables and the index-line parameter can all be eliminated from the optimization.

The projected nonnegative cone is

\[
C=\pi(\mathbb R_{\ge0}^5)
=\{u_i\ge0,\ u_i+v\ge0\ (i=1,2,3)\}.
\tag{2}
\]

The pairwise core inequalities imply \(\pi(B)\subset C\), hence \(\pi(B+\mathbb R_{\ge0}^5)\subset C\). Conversely, every point in \(\operatorname{int}C\) admits a sufficiently small equal-charge core. In fact, for \(q>0\), put

\[
q_1=q_2=q_3=q,
\qquad
j_1=j_2=j(q)
=\frac{(1+4q)^{3/2}-1-6q}{2}.
\tag{3}
\]

This is a regular core, \(j(q)=3q^2-2q^3+O(q^4)\), and \(q+j(q)\to0\). It satisfies (1) for all sufficiently small \(q\). Consequently,

\[
\boxed{\mathscr D=\{u_i>0,\ u_i+v>0\ (i=1,2,3)\}.}
\tag{4}
\]

In particular, the domain is a full convex cone, although the entropy on it need not be concave.

## Compactness and attainment

For \(\alpha\in C\), let \(M=\max_i(u_i,u_i+v)\). Every feasible core obeys

\[
0\le q_i+j_a\le M
\quad(i=1,2,3;\ a=1,2),
\]

in addition to all pairwise inequalities. These imply the uniform component bound

\[
-M\le b_k\le M\quad(k=1,\ldots,5).
\tag{5}
\]

Indeed, \(j_a\le M\) follows by adding \(q_1+j_a\le M\) and \(q_2+j_a\le M\), then using \(q_1+q_2\ge0\). Also \(q_i\le M\) follows by adding its two cross bounds and using \(j_1+j_2\ge0\). The lower bounds follow from any pairwise inequality and the upper bound on its other component.

The feasible subset of \(\overline B\) is therefore compact. It is nonempty in \(\mathscr D\), so the supremum in the question is attained there. It is positive there by the small core construction. The same bound is uniform on compact index-charge sets, and proves upper semicontinuity of the entropy by taking convergent subsequences of maximizing cores. The next argument proves the complementary lower semicontinuity.

## Continuity

Every positive-entropy point of \(\overline B\) lies in \(B\), since the pairwise inequalities give \(Q=q_1+q_2+q_3\ge0\), and hence \(H=Q+1/2\ge1/2\); the polynomial equation and \(A>0\) then imply \(P=HA>0\). In fact every pairwise inequality at such a point is strict:

* If \(q_i+q_k=0\), then \(K=q_1q_2+q_1q_3+q_2q_3=-q_i^2\) and \(A=K-(j_1+j_2)/2\le0\).
* If \(j_1+j_2=0\), all three electric charges are nonnegative. With \(K=A>0\), their product \(T\) satisfies \(T<HK\), whereas \(P=T+j_1j_2/2\le T\), contradicting \(P=HA\).
* If, after permutation, \(q_1+j_1=0\), write \(q_1=-x,j_1=x,q_2=y,q_3=z,j_2=w\). Pairwise inequalities give \(y,z,w\ge|x|\). The sheet polynomial factors as
    \[
    P-HA=-\frac{2y+2z+1}{4}
    \bigl(-w+2x^2-2xy-2xz-x+2yz\bigr).
    \]
    Thus \(w=2x^2-2xy-2xz-x+2yz\), which gives \(A=-x^2\le0\).

Now fix any positive core \(b\), and define

\[
b(t,u)=t b+u(1,1,1,-1,-1),
\qquad F=P-HA.
\]

At fixed \(t\), differentiation in \(u\) gives

\[
H_u=3,\qquad A_u=2H,\qquad P_u=A,
\qquad
\boxed{F_u=-2(A+H^2)<0.}
\tag{6}
\]

At \((t,u)=(1,0)\), the implicit function theorem therefore gives a smooth \(u(t)\), with \(u(1)=0\), for which \(b_t=b(t,u(t))\) remains on the sheet. All strict inequalities remain satisfied for \(t\) sufficiently close to one. Moreover,

\[
\pi(b_t)=t\pi(b),
\qquad
q_i(t)+j_k(t)=t(q_i+j_k).
\tag{7}
\]

If \(b\) maximizes entropy at \(\alpha\in\mathscr D\), choosing \(t<1\) sufficiently close to one therefore gives a core of arbitrarily close entropy with strict slack in every inequality (1). This same core remains feasible at all nearby index charges. For any sequence \(\alpha_n\to\alpha\),

\[
\liminf_n\widehat s_{\mathrm{dress}}(\alpha_n)
\ge s_{\mathrm{BH}}(b_t).
\]

Letting \(t\uparrow1\) proves lower semicontinuity. Combining it with the compactness argument proves

\[
\boxed{\widehat s_{\mathrm{dress}}\text{ is continuous throughout }\mathscr D.}
\tag{8}
\]

In particular, an interior phase interface cannot refute the index statement merely because the local window selects a discontinuous upper envelope of this gravitational entropy. The continuum local supremum of the comparison entropy tends to its pointwise value.

## Exact one-charge plateau

For every \(s>1\), define

\[
q=\frac{s^2-1}{4},
\qquad
B=2qs=\frac{s(s^2-1)}2,
\qquad
a_*=\frac{s^3}{2}.
\tag{9}
\]

Then the full dressing optimization has the exact value

\[
\boxed{
\widehat s_{\mathrm{dress}}(a,B,B,0)
=2\pi\sqrt{q(3q+1-s)}
\quad\text{for every }a\ge a_*.
}
\tag{10}

The maximizing core is

\[
(q_1,q_2,q_3,j_1,j_2)
=\bigl(q+s/2,q,q,q(2s-1),q(2s-1)\bigr).
\tag{11}
\]

Its index charge is \((a_*,B,B,0)\); adding \(a-a_*\) units of the first electric charge realizes the entire plateau. The radicand is positive because

\[
3q+1-s=\frac{(3s-1)(s-1)}4>0.
\]

The proof below optimizes over the larger problem in which the first index-charge bound is absent. It therefore establishes a global upper bound, not merely stationarity within a symmetric ansatz.

### Spin reduction

Set

\[
Q=q_1+q_2+q_3,
\quad K=q_1q_2+q_1q_3+q_2q_3,
\quad H=Q+\tfrac12,
\quad T=q_1q_2q_3.
\]

Write the spins as \(j_1=j+e\), \(j_2=j-e\). Pairwise positivity gives \(Q\ge0\), \(j\ge0\), and positive entropy gives \(K>j\). The sheet equation is

\[
F=T+\tfrac12(j^2-e^2)-H(K-j)=0.
\tag{12}
\]

Holding all electric charges fixed, replace the two spins by

\[
j'= -H+\sqrt{(H+j)^2-e^2}.
\tag{13}
\]

This satisfies the sheet equation with equal spins and has \(j'\le j\), so it increases entropy and loosens all bounds involving the maximum spin.

It remains to check regularity, including cases with a negative electric charge. Since \(K>0\), one always has \(T<HK\): this is immediate if an electric charge is negative, and follows from \(QK>T\) if all are nonnegative. Thus the equal-spin quadratic has a unique positive root \(j'>0\). If the negative charge is \(-x\), write the other two as \(x+c,x+d\), with \(c,d\ge0\). Original feasibility and \(A>0\) imply \(cd>x^2+x\). The equal-spin polynomial evaluated at spin \(x\) is

\[
F_{e=0}(x)=\frac{(x-cd)(2c+2d+4x+1)}2<0.
\]

Since this polynomial is strictly increasing for nonnegative spin, \(j'>x\). Every cross pair therefore remains positive. This proves that a global maximum with \(v=0\) can be chosen with equal spins.

### Reduction of the relaxed maximum

Drop the \(q_1+j\le a\) bound, and retain

\[
q_2+j\le B,\qquad q_3+j\le B.
\tag{14}
\]

The spin reduction proves that equal spins suffice even for this relaxed problem. On its positive-entropy part, all pairwise inequalities are strict. For example, \(q_i+q_k=0\) would give \(K=-q_i^2\) and \(A\le0\). If \(q_i+j=0\), then \(T+\tfrac12j^2\le0\) follows from \(A>0\), contradicting \(P=HA>0\). The case \(j=0\) contradicts \(T<HK\).

There is a positive maximum. To see attainment despite the missing first bound, (14) and pairwise positivity imply \(0\le j\le B\) and \(-B\le q_2,q_3\le B\), while \(q_1\) is bounded below. If \(q_1\to+\infty\), the identity

\[
A=\frac{q_1q_2q_3+j^2/2}{q_1+q_2+q_3+1/2}
\]

first bounds \(A\). The other identity \(A=q_1(q_2+q_3)+q_2q_3-j\) then gives \(q_2+q_3=O(q_1^{-1})\). Since \(q_2q_3\le(q_2+q_3)^2/4\), the preceding fraction gives \(A\to0\). Every positive entropy superlevel set is therefore compact, and sufficiently small equal-charge cores show that the maximum is positive.

At least one bound in (14) is saturated. Otherwise the maximum would be a stationary point with all three electric charges free. With \(j\) determined by \(F=0\),

\[
\frac{\partial A}{\partial q_i}
=\frac{j(q_k+q_l)+q_kq_l-A}{j+H}.
\tag{15}
\]

Subtracting two stationary equations forces the corresponding charges equal, because every \(q_i+j>0\). Thus all three charges would equal \(q>0\). On this equal-charge branch (3), however,

\[
\frac{d}{dq}(3q^2-j(q))
=\frac32\bigl(\sqrt{1+4q}-1\bigr)^2>0,
\]

which excludes a stationary maximum.

Suppose exactly one bound, say \(q_2+j=B\), is saturated. Write \(q_1=x,q_2=y,q_3=z\) and \(j=B-y\). For fixed \(y,z,j\), one has

\[
F_x=-\bigl(2A+2r^2+2d^2+r+j\bigr)<0,
\quad r=(y+z)/2>0,
\quad d=(y-z)/2.
\]

Thus the constrained sheet is smooth and ordinary stationary-point elimination applies. Stationarity in the free variables gives

\[
A_xF_z-A_zF_x=(x-z)(A+y^2)=0,
\]

so \(x=z=q\). The remaining stationary equation and the sheet equation imply

\[
j=\frac{q(q+y)[2(q-y)+1]}{2q+1},
\qquad
q(q-y)^2=y(4q+1).
\tag{16}
\]

Here \(q>0\), and the second equation forces \(y>0\). If \(q<y\), it gives \(y-q>1\), while the first equation would make \(j<0\). Equality \(q=y\) is also impossible. Hence \(q>y\), contradicting the strict slackness \(q_3+j<B=q_2+j\). Both bounds in (14) must therefore be saturated, and \(q_2=q_3=q\).

### Final stationary equation

Put \(q_1=x\), \(q_2=q_3=q\), and \(j=B-q\). The entropy square and sheet polynomial become

\[
A=q^2+2xq-j,
\qquad
F=xq^2+\frac{j^2}{2}-(x+2q+\tfrac12)A.
\]

The maximum has \(q>0\) and \(j>0\), and \(F_x<0\). Let \(G=A_xF_q-A_qF_x\), with the derivatives already incorporating \(j=B-q\). Direct elimination of \(F=G=0\) gives

\[
B^2=4q^2(4q+1),
\qquad
x=q+\frac{\sqrt{4q+1}}2.
\tag{17}
\]

For completeness, the resultant in \(x\) is

\[
\operatorname{Res}_x(F,G)
=-4B^2q^2[-B^2+16q^3+4q^2],
\]

and \(G+2F=B^2+2Bq-8q^3-8q^2x-4q^2\). The unique positive solution of (17) is exactly (9) and (11). Since a positive maximum exists and every maximum has this form, the relaxed global maximum is its entropy. For \(a\ge a_*\), the displayed core also obeys the omitted first bound, proving (10).

## Consequence and limitation

The choice \(s=2\) gives a simple exact benchmark:

\[
\widehat s_{\mathrm{dress}}(a,3,3,0)=\frac{\pi\sqrt{15}}2
\quad(a\ge4),
\qquad
b_*=(7/4,3/4,3/4,9/4,9/4).
\tag{18}
\]

These plateaux extend into open regions of the full four-dimensional domain. Here is a compactness proof that avoids claiming an explicit formula away from the displayed symmetric family.

Fix \((u_2,u_3,v)\) with all four numbers \(u_2,u_3,u_2+v,u_3+v\) positive, and consider the relaxed optimization omitting both first-charge bounds. Its other four cross bounds imply a uniform bound on \(q_2,q_3,j_1,j_2\), using the same argument as (5), and bound \(q_1\) below. If \(q_1\to+\infty\), the preceding attainment argument still applies with \(j^2/2\) replaced by \(j_1j_2/2\): \(A\) is bounded, \(q_2+q_3=O(q_1^{-1})\), and then \(A\to0\). These estimates are uniform when \((u_2,u_3,v)\) ranges in a compact set. A sufficiently small equal core supplies a uniform positive lower bound on the optimum in a neighborhood of each interior parameter point. Thus relaxed maximizers exist and their first charges are locally uniformly bounded. For \(u_1\) sufficiently large, both omitted inequalities are strictly slack at every maximizer. In this open region the full entropy is exactly independent of \(u_1\).

More specifically, every point \((a,B,B,0)\) with \(a>a_*\) has such an open neighborhood. At the symmetric parameter point the relaxed maximizer (11) is unique: nonsymmetric spins strictly decrease entropy, and the stationary analysis leaves a unique electric-charge solution. For nearby parameters, symmetric cores with \(q+j\) slightly below all four nearby bounds give a lower bound tending to the symmetric optimum. Combined with the uniform compactness just proved, this forces every nearby relaxed maximizer to converge to (11). The strict margin \(a-a_*>0\) therefore keeps the first-charge bounds slack throughout a sufficiently small neighborhood.

Equation (10) consequently supplies exact benchmarks inside a genuine open dressed phase. Any coefficient theorem for the question must reproduce this flat direction after signing, taking absolute values coefficient by coefficient, and forming the prescribed local window. An interior canonical weight whose first electric-charge cost is strictly positive cannot expose a point of this plateau: moving slightly downward along the plateau preserves entropy and lowers that cost.

This note does not give the full entropy formula away from the symmetric family, and does not establish any index-coefficient lower bound. It supplies an explicit full-optimization target that a proposed index asymptotic can be tested against.
