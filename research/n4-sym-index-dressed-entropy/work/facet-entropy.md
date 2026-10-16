# Entropy near a domain facet

This note records an algebraic identity on the prescribed black-hole sheet and its consequence for approaching a boundary facet. The argument uses only the [specified comparison geometry](../input/81-n4-sym-index-dressed-entropy.md), not an index saddle or a coefficient asymptotic.

## Sheet identity

Use

\[
Q=q_1+q_2+q_3,\qquad
K=q_1q_2+q_1q_3+q_2q_3,\qquad
L=j_1+j_2,
\qquad A=K-L/2.
\]

The sheet equation is

\[
2q_1q_2q_3+j_1j_2=(1+2Q)A.
\tag{1}
\]

Fix any electric-charge index \(i\), and denote the other two by \(k,l\). Then

\[
\begin{aligned}
(q_i+j_1)(q_i+j_2)
&=q_i^2+q_iL+j_1j_2\\
&=q_i^2+2q_i(K-A)+(1+2Q)A-2q_iq_kq_l\\
&=\bigl(1+2q_k+2q_l\bigr)(A+q_i^2).
\end{aligned}
\tag{2}
\]

This polynomial identity also holds on the ordinary closure of the sheet.

## Global facet bound

The pairwise inequalities give \(q_k+q_l\ge0\). Dressing feasibility, in the form proved in [geometry.md](geometry.md), gives

\[
0\le q_i+j_2\le\alpha_i,
\qquad
0\le q_i+j_1\le\alpha_i+\alpha_4.
\]

Consequently every feasible core satisfies

\[
A+q_i^2
\le(q_i+j_1)(q_i+j_2)
\le\alpha_i(\alpha_i+\alpha_4).
\tag{3}
\]

Taking the maximum over cores proves the uniform bound

\[
\boxed{
\widehat s_{\mathrm{dress}}(\alpha)
\le2\pi\min_{i=1,2,3}
\sqrt{\alpha_i(\alpha_i+\alpha_4)}.
}
\tag{4}
\]

It holds throughout the interior domain, including every dressed phase and its interface. On bounded charge sets it gives an explicit vanishing bound as any facet \(\alpha_i=0\) or \(\alpha_i+\alpha_4=0\) is approached. When \(\alpha_4=0\), it strengthens to the linear bound \(2\pi\min_i\alpha_i\).

The origin lies in \(\overline B\), so every point of the closed projected cone has a feasible zero-entropy core. Equation (4) forces every feasible core to have zero entropy on its boundary. Together with the interior continuity theorem in the geometry note, it follows that the dressing entropy extends continuously to the entire closed cone by taking value zero on its boundary.

## Sharp equal-spin facet asymptotic

Fix \(a,b>0\) and consider \(\alpha=(a,b,\epsilon,0)\) as \(\epsilon\downarrow0\). Equation (4) gives

\[
\widehat s_{\mathrm{dress}}(a,b,\epsilon,0)\le2\pi\epsilon
\]

for sufficiently small \(\epsilon\). For a matching lower bound, choose the core

\[
q_1=q_2=q,\qquad q_3=0,
\qquad j_1=j_2=\epsilon,
\tag{5}
\]

where \(q>\sqrt\epsilon\) is the unique solution of

\[
(q^2-\epsilon)(1+4q)=\epsilon^2.
\tag{6}
\]

The left side increases strictly from zero to infinity for \(q\ge\sqrt\epsilon\), so this solution exists and is unique. Equation (6) is exactly the sheet equation for (5), and

\[
A=q^2-\epsilon=\frac{\epsilon^2}{1+4q}>0,
\qquad
P=\frac{\epsilon^2}{2}>0.
\]

Every pairwise inequality is strict. Moreover,

\[
0<q-\sqrt\epsilon
=\frac{\epsilon^2}{(1+4q)(q+\sqrt\epsilon)}
\le\frac12\epsilon^{3/2},
\]

so \(q=\sqrt\epsilon+O(\epsilon^{3/2})\). For sufficiently small \(\epsilon\), \(q+\epsilon<\min(a,b)\). The core is then feasible: its projected charge is \((q+\epsilon,q+\epsilon,\epsilon,0)\), and nonnegative electric dressing supplies the first two deficits.

Thus the full optimization obeys the explicit two-sided estimate

\[
\frac{2\pi\epsilon}{\sqrt{1+4q(\epsilon)}}
\le\widehat s_{\mathrm{dress}}(a,b,\epsilon,0)
\le2\pi\epsilon.
\tag{7}
\]

In particular,

\[
\boxed{
\widehat s_{\mathrm{dress}}(a,b,\epsilon,0)
=2\pi\epsilon\bigl(1+O(\sqrt\epsilon)\bigr).
}
\tag{8}
\]

The correction relative to \(2\pi\epsilon\) is nonpositive. More quantitatively, (7) gives

\[
0\le2\pi\epsilon-
\widehat s_{\mathrm{dress}}(a,b,\epsilon,0)
\le4\pi\epsilon^{3/2}+O(\epsilon^2).
\tag{9}
\]

This is a sharp leading gravitational benchmark for a joint facet-scaling test of the index. It does not evaluate the coefficient envelope as the facet is approached.

## Positive spin-difference facet

Fix \(a,b,d>0\) and let \(\alpha=(a,b,\epsilon,d)\), with \(\epsilon\downarrow0\). Define

\[
F(a,b,d)
=\max_{\substack{0\le x\le a,\ 0\le y\le b\\2xy\le d}}
\frac{2xy}{1+2x+2y}.
\tag{10}
\]

This maximum is positive and is attained. Then

\[
\boxed{
\widehat s_{\mathrm{dress}}(a,b,\epsilon,d)
=2\pi\sqrt{F(a,b,d)\,\epsilon}\,(1+o(1)).
}
\tag{11}
\]

Unlike the equal-spin limit (8), the leading entropy is proportional to \(\sqrt\epsilon\). The coefficient retains the other electric-charge budgets.

### Upper estimate

Take maximizing cores along any sequence \(\epsilon\downarrow0\). The compactness bound in the geometry note is uniform on this bounded set of index charges. Equation (3), applied to \(i=3\), implies

\[
0\le A\le\epsilon(\epsilon+d),
\qquad |q_3|\le\sqrt{\epsilon(\epsilon+d)}.
\]

Also \(0\le q_3+j_2\le\epsilon\), so \(q_3,j_2\to0\). Pass to a convergent subsequence, and write the remaining limits as

\[
q_1\to x,\qquad q_2\to y,\qquad j_1\to J.
\]

The pairwise and feasibility inequalities give \(0\le x\le a\), \(0\le y\le b\), and \(0\le J\le d\). Since \(A\to0\), its defining formula gives \(J=2xy\). The exact identity (2) yields

\[
\frac A\epsilon
=\frac{q_3+j_1}{1+2q_1+2q_2}
\frac{q_3+j_2}{\epsilon}
-\frac{q_3^2}{\epsilon}
\le\frac{q_3+j_1}{1+2q_1+2q_2}.
\]

Taking the upper limit bounds this by \(2xy/(1+2x+2y)\le F(a,b,d)\). Applying the argument to a subsequence realizing the overall upper limit proves the required upper estimate for (11).

### Matching core

Choose a maximizing pair \((x_*,y_*)\) in (10). It has \(x_*,y_*>0\). For sufficiently small \(\epsilon\), put

\[
x_\epsilon=\left(1-\frac\epsilon{\min(a,b)}\right)x_*,
\qquad
y_\epsilon=\left(1-\frac\epsilon{\min(a,b)}\right)y_*.
\]

Then \(x_\epsilon+\epsilon\le a\), \(y_\epsilon+\epsilon\le b\), and \(2x_\epsilon y_\epsilon\le d\). Set

\[
q_1=x_\epsilon,\qquad q_2=y_\epsilon,\qquad q_3=0,
\qquad j_2=\epsilon,
\]

and define

\[
H_\epsilon=1+2x_\epsilon+2y_\epsilon,
\qquad
j_1=\frac{H_\epsilon(2x_\epsilon y_\epsilon-\epsilon)}
{H_\epsilon+2\epsilon}.
\tag{12}
\]

For small \(\epsilon\), all displayed nonzero charges are positive and \(0<j_1<2x_\epsilon y_\epsilon\le d\). Thus every pairwise inequality is strict. The six dressing bounds hold: the two \(j_2\) bounds follow from the contraction, the corresponding \(j_1\) bounds follow from \(q_1\le a,q_2\le b,j_1\le d\), and the third-charge bounds follow from \(q_3=0,j_2=\epsilon,j_1\le d\).

Equation (12) is exactly the sheet equation, and gives

\[
A=\frac{\epsilon(2x_\epsilon y_\epsilon-\epsilon)}
{H_\epsilon+2\epsilon}>0,
\qquad
\frac A\epsilon\longrightarrow
\frac{2x_*y_*}{1+2x_*+2y_*}=F(a,b,d).
\tag{13}
\]

It therefore supplies the matching lower estimate and proves (11).

### Explicit coefficient

The function \(2xy/(1+2x+2y)\) is strictly increasing in either positive argument. If \(ab\le d/2\), its maximum is at \((a,b)\), giving

\[
F(a,b,d)=\frac{2ab}{1+2a+2b}.
\tag{14}
\]

If \(ab>d/2\), the maximum has \(xy=d/2\). Let \(r=\sqrt{d/2}\). Minimizing \(x+y\) on this hyperbola inside the box gives

\[
F(a,b,d)=
\begin{cases}
\displaystyle\frac d{1+4r},& a\ge r,\ b\ge r,\\[6pt]
\displaystyle\frac d{1+2a+d/a},& a<r,\\[6pt]
\displaystyle\frac d{1+2b+d/b},& b<r.
\end{cases}
\tag{15}
\]

The last two cases cannot occur simultaneously when \(ab>d/2\), and the formulas agree on their interfaces. They exhibit both balanced and budget-limited boundary cores. These are gravitational asymptotics at fixed \(a,b,d\); they do not exchange the problem's large-rank limit with \(\epsilon\downarrow0\), or assert a corresponding index coefficient rate.
