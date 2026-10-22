# Global transverse entropy with two scalar dressings

Date: 2026-10-23. The two-zero-decay canonical solution in [double-scalar-geometry.md](double-scalar-geometry.md) determines a global microcanonical phase, including every positive transverse charge pair. The canonical charge map on that face is a bijection onto the positive quadrant. This removes the earlier restriction of the phase description to neighborhoods of equal angular radii. It also gives the first two corrections to the joint-facet entropy, improving the leading bound in [corner-threshold.md](corner-threshold.md).

These are results for the fixed algebraic comparison in the input. No exact-index asymptotic is inferred. The new deductions await independent review.

## Statement

Fix transverse charges

\[
X=\alpha_3+\alpha_4>0,\qquad Y=\alpha_3>0.
\tag{1}
\]

Let \(P(a,b)\) be the exact geometric pressure on the two-zero-scalar face, with canonical cost \(a(q_3+j_1)+b(q_3+j_2)\). Thus \(P=0\) for \(ab\ge\pi^2\), and for \(ab<\pi^2\) its unique maximizing core is the positive core of double-scalar-geometry.md. Define

\[
\mathcal S(X,Y)=\min_{a,b>0}\{P(a,b)+aX+bY\}.
\tag{2}
\]

The minimum exists, is unique, and belongs to \(ab<\pi^2\). Its unique canonical core has

\[
q_3+j_1=X,\qquad q_3+j_2=Y.
\tag{3}
\]

In particular, (2) is the actual relaxed microcanonical maximum over all cores with \(q_3+j_1\le X\) and \(q_3+j_2\le Y\). It is not merely a concave upper bound.

Write this core as

\[
q_1=q_2=t/2,\quad q_3=z,\quad j_1=X-z,\quad j_2=Y-z,
\qquad D=2t+1.
\tag{4}
\]

It satisfies \(t>0\), \(0<2z<t\), and every physical charge is positive. Define

\[
\begin{split}
A&=\frac{XY}{2t+1}-z^2>0,\\
C(X,Y)&=Y+\frac t2-z.
\end{split}
\tag{5}
\]

Then the full comparison entropy is exactly

\[
\boxed{
\widehat s_{\rm dress}(U_1,U_2,Y,X-Y)
=\mathcal S(X,Y)=2\pi\sqrt A,
\qquad U_1,U_2\ge C(X,Y).
}
\tag{6}
\]

The maximizing core is unique. If both inequalities are strict, both scalar dressings are necessary at the maximum. The set

\[
\{(U_1,U_2,Y,X-Y):X,Y>0,\ U_1,U_2>C(X,Y)\}
\tag{7}
\]

is an open four-dimensional phase. The functions \(\mathcal S\) and \(C\) are real analytic throughout the positive quadrant. The transverse entropy \(\mathcal S\) has strictly positive gradient equal to the unique minimizing \((a,b)\), and its Hessian is negative definite everywhere.

## Dual attainment

First, \(P(a,b)\ge0\). Hence every bounded sublevel of the objective in (2) has bounded \(a\) and \(b\). Neither parameter can tend to zero in such a sublevel.

For an explicit proof, set \(q_1=q_2=t/2\), \(q_3=0\), \(j_2=1\), and

\[
j_1=x(t)=\frac{(2t+1)(t^2/2-1)}{2t+3},\qquad t>\sqrt2.
\tag{8}
\]

The sheet identity

\[
(2t+1)(A+q_3^2)=(q_3+j_1)(q_3+j_2)
\tag{9}
\]

gives \(A=x(t)/(2t+1)>0\). Direct substitution into \(A=t^2/4-(x+1)/2\) gives the same value, so these are regular positive-entropy cores. Their entropy tends to infinity as \(t\to\infty\). For \(b\le M\),

\[
P(a,b)\ge 2\pi\sqrt{\frac{x(t)}{2t+1}}-a x(t)-M.
\tag{10}
\]

For any prescribed lower bound, first fix a sufficiently large \(t\), and then take \(a\) sufficiently small. Thus \(P(a,b)\to\infty\) as \(a\downarrow0\), uniformly for bounded \(b\). Exchange the spins for the corresponding statement at \(b\downarrow0\).

On \(ab<\pi^2\), the existing canonical formula is analytic. At \(ab=\pi^2\), it approaches zero, as the calculation below shows. Together with its zero value outside, \(P\) is continuous on the positive quadrant. Compactness of the sublevels therefore proves attainment in (2).

## The minimizer lies inside the positive-pressure region

On \(ab\ge\pi^2\), arithmetic–geometric mean gives

\[
P(a,b)+aX+bY=aX+bY\ge2\pi\sqrt{XY},
\tag{11}
\]

with equality only at

\[
a_0=\pi\sqrt{Y/X},\qquad b_0=\pi\sqrt{X/Y}.
\tag{12}
\]

There are points with strictly smaller objective. To retain the exact sheet, scale both radii to \((ca_0,cb_0)\), \(c<1\). The canonical equations from double-scalar-geometry.md are

\[
R=\frac{tu^2}{(2t+1)(t-u)},\qquad
c^2=\frac{t+1}{(2t+1)(3t-u+1)},
\quad R=\frac{(a_0+b_0)^2}{a_0b_0}.
\tag{13}
\]

Their unique solution tends to \(t=u=0\) as \(c\uparrow1\). The first identity gives

\[
t-u=\frac{t^3}{R}+O_R(t^4),
\qquad 1-c^2=3t+O_R(t^2).
\tag{14}
\]

Using the exact expressions for \(A\) and \(P\),

\[
\begin{split}
A&=\frac{t(t-u)(3t-u+1)}{4(t+1)}
=\frac{t^4}{4R}[1+O_R(t)],\\
P(ca_0,cb_0)
&=\pi\sqrt A\frac{2t-u}{3t-u+1}
=\frac{\pi}{2\sqrt R}t^3[1+O_R(t)].
\end{split}
\tag{15}
\]

Consequently

\[
P(ca_0,cb_0)+ca_0X+cb_0Y
=2c\pi\sqrt{XY}+O_{X,Y}((1-c)^3)
<2\pi\sqrt{XY}
\tag{16}
\]

for \(c<1\) sufficiently close to one. Every minimizer of (2) must therefore satisfy \(ab<\pi^2\).

## Global charge map and uniqueness

The existing canonical uniqueness theorem and its analytic core formula imply

\[
\partial_aP=-(q_3+j_1),\qquad
\partial_bP=-(q_3+j_2).
\tag{17}
\]

At the interior minimizer of (2), these derivatives give (3). Its core therefore attains the upper bound

\[
S(b_{\rm core})\le P(a,b)+aX+bY
\tag{18}
\]

for the relaxed constrained problem. Equality forces both transverse constraints to saturate, because \(a,b>0\), and forces the unique canonical maximizing core. This proves that the relaxed maximum is unique.

The dual minimizer is unique as well. If two minimizing pairs existed, their canonical cores would have the same maximal entropy and the same \(X,Y\). Each core would then maximize the canonical problem at both pairs; canonical uniqueness makes the cores identical. At a fixed core, the canonical stationarity formula determines the pair uniquely. Explicitly, with \(k=\pi/\sqrt A\) and \(L=t+1+2z\),

\[
\boxed{
a=\frac{k}{L}\left(\frac{t+1}{D}Y-z\right),\qquad
b=\frac{k}{L}\left(\frac{t+1}{D}X-z\right).
}
\tag{19}
\]

Thus the canonical map \((a,b)\mapsto(-P_a,-P_b)\) is a bijection from \(a,b>0,\ ab<\pi^2\) to \(X,Y>0\). This assertion does not assume a global nonsingular Hessian.

For \((X,Y)\) in a compact subset of the positive quadrant, the sublevel argument for (2) is uniform. Uniqueness and compactness imply continuity of its minimizer. The analytic canonical core formula then gives continuity of \(t,z,A,C\). The two envelope inequalities in (2), together with the continuous unique minimizer, give

\[
\nabla_{X,Y}\mathcal S=(a,b)>0.
\tag{20}
\]

In particular \(\mathcal S\) is increasing separately in its transverse variables and is concave by (2). This local phase can be concave even though the full comparison entropy is not concave on its entire domain.

Finally, the projected core in (4) is \((C,C,Y,X-Y)\). Adding \((U_1-C)e_1+(U_2-C)e_2\) proves the lower bound in (6), while the relaxed upper bound proves equality. If a core reaches that entropy, equality in (18) fixes the core and both transverse charges. A nonnegative physical dressing then has \(r_3+r_{j_1}=r_3+r_{j_2}=0\), hence \(r_3=r_{j_1}=r_{j_2}=0\). Its only possible components are the two stated electric dressings. This proves their necessity when both excesses are positive.

## Algebraic reconstruction at fixed transverse charge

For explicit evaluation, the canonical stationarity equations can be eliminated before the entropy is taken. With \(S=X+Y\) and \(Q=XY\), the actual maximizing \((t,z)\) satisfies

\[
\boxed{
\begin{split}
Q&=\frac{(2t+1)^2z(t+2z)}{2(t+1)},\\
S&=\frac{t^2}{2}+\frac{z(3t+2-2tz)}{t+1}.
\end{split}
}
\tag{21}
\]

To derive this, the sheet and \(q_1=q_2\) give

\[
A=\frac{t^2}{4}+(t+1)z-\frac S2,
\qquad Q=(2t+1)(A+z^2).
\tag{22}
\]

The canonical electric stationarity equation is

\[
A=\frac{tz(2t+1+2z)}{2(t+1)}.
\tag{23}
\]

Substitution gives (21). A practical reconstruction can solve the unique convex dual minimization (2), or solve (21) and select the regular solution with \(0<2z<t\), \(j_1,j_2>0\), and positive \((a,b)\) from (19). A root of the polynomial equations alone is not a sheet certificate. For such a solution, direct substitution also gives \(ab/\pi^2=(t+1)/[(2t+1)(2t+1+2z)]<1\). It is therefore the unique positive canonical stationary core from the existing canonical classification, and hence the desired maximizer.

There is no hidden inverse-map degeneracy, including at equal transverse charges. Put

\[
E=t(t-2z)^2-8z(2t+1).
\]

The right sides of (21) obey the exact identities

\[
\begin{split}
S^2-4Q&=\frac{t(t+2z+1)^2}{4(t+1)^2}E,\\
\det\frac{\partial(S,Q)}{\partial(t,z)}
&=\frac{(2t+1)(t+2z+1)}{2(t+1)^2}
\left[2E+t^2+12t^2z+26tz-4z^2+14z\right].
\end{split}
\tag{23a}
\]

At the physical solution, \(S^2-4Q=(X-Y)^2\ge0\), so \(E\ge0\). Since \(0<2z<t\), the square bracket is strictly positive: in particular \(26tz-4z^2>24tz\). The analytic implicit function theorem therefore makes \(t,z\), and hence \(\mathcal S,C,a,b\), analytic in \((X,Y)\) everywhere. The use of \((S,Q)=(X+Y,XY)\) causes no problem on \(X=Y\): only the inverse from \((S,Q)\) to \((t,z)\) is being differentiated.

Finally, differentiate \(\nabla P(a(X,Y),b(X,Y))=-(X,Y)\). Because \(\nabla\mathcal S=(a,b)\),

\[
D^2P\,D^2\mathcal S=-I.
\tag{23b}
\]

The canonical pressure is convex as a supremum of affine functions. Its analytic Hessian is therefore positive semidefinite, and (23b) makes it invertible. Thus \(D^2P\) is positive definite and \(D^2\mathcal S\) is negative definite throughout the corresponding domains. The global transverse phase has no loss of local canonical invertibility at an unequal angular ratio.

The formula respects angular exchange: \(\mathcal S(X,Y)=\mathcal S(Y,X)\), while

\[
C(Y,X)=C(X,Y)+X-Y.
\tag{24}
\]

This is exactly the shift in the first three index coordinates under interchange of the two angular charges.

An explicit unequal-spin benchmark is \(t=2\), \(z=1/20\). Put \(R_*=\sqrt{27869}\). Equations (21) give

\[
X=\frac{213+R_*}{200},\quad Y=\frac{213-R_*}{200},\quad
A=\frac{17}{200},\quad C=\frac{403-R_*}{200}.
\tag{24a}
\]

The supporting canonical product from (19) is exactly \(ab=2\pi^2/17\), with both factors positive. Thus, for example,

\[
\boxed{
\widehat s_{\rm dress}\left(2,2,\frac{213-\sqrt{27869}}{200},\frac{\sqrt{27869}}{100}\right)
=\frac{\pi\sqrt{34}}{10}.
}
\tag{24b}
\]

Its core is \((1,1,1/20,(203+R_*)/200,(203-R_*)/200)\). Both first electric excesses are strictly positive. Direct symbolic substitution gives zero sheet residual and the stated radicand; no numerical optimization is used to certify this value.

## Sharp corner expansion

Fix \(x,y>0\) and put \(X=\lambda x\), \(Y=\lambda y\), \(\lambda\downarrow0\). Write \(s=x+y\), \(p=xy\). The maximizing parameters obey

\[
\begin{split}
t&=\sqrt{2s}\,\lambda^{1/2}-\frac{2p}{s}\lambda
+O_{x,y}(\lambda^{3/2}),\\
z&=\frac{2p}{\sqrt{2s}}\lambda^{3/2}
+O_{x,y}(\lambda^2).
\end{split}
\tag{25}
\]

Here the leading \(t,z\to0\) follows either from (13) at the minimizing radii or from the unique small solution of (21). For a direct justification of the expansion, set \(\lambda=e^2\), \(t=eT\), \(z=e^3Z\). Divide the two equations (21) by \(e^4\) and \(e^2\), respectively. At \(e=0\) they reduce to \(p=TZ/2\) and \(s=T^2/2\), with nonzero Jacobian at the positive solution. The analytic implicit function theorem applies. Substitution to the next order gives (25). The reconstructed canonical weights (19) are positive, so this local algebraic solution is the global maximum already established.

Using \(A=\lambda^2p/(1+2t)-z^2\), one obtains

\[
\boxed{
\mathcal S(\lambda x,\lambda y)
=2\pi\lambda\sqrt p\left[
1-\sqrt{2s}\,\lambda^{1/2}
+\left(3s+\frac ps\right)\lambda
+O_{x,y}(\lambda^{3/2})\right].
}
\tag{26}
\]

The subtraction of \(z^2\) contributes at relative order \(\lambda\); it cannot be dropped when computing that coefficient. The threshold for the electric dressing is

\[
C(\lambda x,\lambda y)
=\sqrt{\frac s2}\lambda^{1/2}
+\left(y-\frac ps\right)\lambda
+O_{x,y}(\lambda^{3/2}).
\tag{27}
\]

The errors are uniform for \((x,y)\) in compact subsets of the positive quadrant. Hence for any fixed \(U_1,U_2>0\), the threshold is eventually satisfied. For \(k>-1\), put \(x=1+k\), \(y=1\), \(\lambda=\epsilon\) to obtain the actual fixed-charge expansion

\[
\boxed{
\begin{split}
\widehat s_{\rm dress}(U_1,U_2,\epsilon,k\epsilon)
=2\pi\epsilon\sqrt{1+k}\bigg[
1-\sqrt{2(k+2)}\,\epsilon^{1/2}\\
\hspace{26mm}
+\left(3(k+2)+\frac{k+1}{k+2}\right)\epsilon
+O_{U_1,U_2,k}(\epsilon^{3/2})\bigg].
\end{split}
}
\tag{28}
\]

For equal spins this becomes

\[
\widehat s_{\rm dress}(U_1,U_2,\epsilon,0)
=2\pi\epsilon-4\pi\epsilon^{3/2}+13\pi\epsilon^2
+O(\epsilon^{5/2}).
\tag{29}
\]

The earlier one-sided coefficient \(4\pi\) in the facet error bound is therefore sharp. As an exact substitution check, the diagonal parametrization in double-scalar-geometry.md has \(\epsilon=r^2(r-1)^2/[2(r+1)]\); expanding its exact entropy at \(r=1\) gives precisely (29).

## Research consequence

The two-scalar geometric phase now has a global transverse parametrization, an exact unique optimizing core, and explicit thresholds for entering the plateau. Its critical canonical pressure vanishes cubically by (14)–(15), whereas the transverse entropy has the square-root correction in (26). These formulas sharpen fixed-charge targets for the physical character estimate and the coupled scalar continuation. They do not establish either index rate, the complete Abel tail, or the universal coefficient-window equality.
