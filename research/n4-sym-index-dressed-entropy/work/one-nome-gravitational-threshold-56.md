# Exact gravitational threshold for the modulus family

Date: 2026-10-27. Batch 56, baseline `cedfce7`. The exploration entry was reread in full. The gravitational entropy-to-cost ratio has an exact maximum for the nome split used by the completed one-nome example. Its sharp chemical-scale threshold is approximately \(1.05874991505784\), below the previously certified index point at scale \(1.3\). Thus that earlier modulus cannot provide a gravitational-pressure contradiction, even if its entire phase torus were controlled.

At scale one, an explicit fixed interior index charge instead has gravitational entropy exceeding its Cauchy cost by more than \(4/25\). The original conjecture would force this much quadratic pressure in the actual first-mode exceptional phase set. The complementary phase set already has a polynomial index bound. This gives a concrete connection to the original coefficient question, without asserting the missing estimate on the exceptional set. New derivations await separate independent review.

## Chemical scale and original cost

For \(c>0\), fix the original four inverse moduli

\[
\beta(c)=(c,c,c,c/17),\qquad
X_c=e^{-c},\quad P_c=e^{-c/17},\quad Q_c=e^{-50c/17}.
\tag{1}
\]

The physical four phases remain independent, with \(q=x_1x_2x_3/p\). For the original regular core \(b=(q_1,q_2,q_3,j_1,j_2)\), its index cost is

\[
\beta(c)\cdot\pi(b)
=c\left(q_1+q_2+q_3+\frac{j_1}{17}+\frac{50j_2}{17}\right).
\tag{2}
\]

All five coefficients of a nonnegative dressing are positive. The index-line invariance and the original negative-charge possibilities are retained.

Use the [original-sheet angle lemma](four-phase-gravitational-pressure-56.md), equations (7)–(10). With \(s=\sqrt{A(b)}>0\), set

\[
q_i=s\cot\theta_i,\qquad j_a=s\cot\psi_a,
\qquad
\theta_1+\theta_2+\theta_3+\psi_1+\psi_2=\pi,
\qquad \theta_i,\psi_a>0.
\tag{3}
\]

That branch follows from the exact complex product identity for the sheet and all ten original pairwise inequalities. In particular, no assumption that every individual charge is nonnegative is used in obtaining (3).

## Exact angular minimization

For \(u,v>0\) and a fixed spin-angle sum \(\Psi\in(0,\pi)\), one has

\[
\boxed{
\min_{0<\psi<\Psi}
\{u\cot\psi+v\cot(\Psi-\psi)\}
=(u+v)\cot\Psi+2\sqrt{uv}\,\csc\Psi.
}
\tag{4}
\]

Indeed, put \(z=\cot\psi-\cot\Psi>0\). The objective is
\((u+v)\cot\Psi+uz+v\csc^2\Psi/z\), whose last two terms have the indicated minimum. Equality requires \(z=\sqrt{v/u}\,\csc\Psi\). This proof also covers \(\Psi>\pi/2\).

For a fixed sum of the three electric angles, pair averaging gives \(\sum_i\cot\theta_i\ge3\cot t\), where \(3t=\sum_i\theta_i<\pi\). Applying (4) with \(u=1/17\), \(v=50/17\), and \(\Psi=\pi-3t\), yields

\[
\boxed{
\frac{\beta(c)\cdot\pi(b)}s
\ge c F(t),\qquad
F(t)=\frac{6\cos t+\chi}{\sin3t},\quad
\chi=\frac{2\sqrt{50}}{17},\quad0<t<\frac\pi3.
}
\tag{5}
\]

The identity \(3(\cot t-\cot3t)=6\cos t/\sin3t\) supplies the numerator. The second term in (4) is essential for the sharp result; discarding it gives the earlier sufficient bound independent of the nome split.

Set \(x=\cos t\in(1/2,1)\) and

\[
F_x=\frac{6x+\chi}{\sqrt{1-x^2}(4x^2-1)},\qquad
\mathcal P(x)=16x^4+4\chi x^3-8x^2-3\chi x-2.
\tag{6}
\]

Direct differentiation gives

\[
\frac{dF_x}{dx}
=\frac{3\mathcal P(x)}{(1-x^2)^{3/2}(4x^2-1)^2},
\qquad
\mathcal P'(x)=(4x^2-1)(16x+3\chi)>0.
\tag{7}
\]

Moreover \(\mathcal P(1/2)=-3-\chi<0\), while \(\mathcal P(1)=6+\chi>0\). Thus there is a unique root \(x_*\in(1/2,1)\), and it is the unique global minimum of \(F_x\). Define

\[
\boxed{
M_*=\frac{6x_*+\chi}{\sqrt{1-x_*^2}(4x_*^2-1)},
\qquad c_*:=\frac{2\pi}{M_*}.
}
\tag{8}
\]

The [outward scalar certificate](one-nome-gravitational-threshold-certificate-56.py), with [its saved output](one-nome-gravitational-threshold-certificate-56.json), brackets the unique root by exact dyadic rationals using 256-bit Arb arithmetic. It certifies

\[
1.05<c_*<1.07,\qquad
c_*=1.05874991505784109574892454294809111135216132877\ldots.
\tag{9}
\]

No index integral or old certificate is evaluated in this scalar calculation.

## Attainment on the actual sheet

The lower bound in (5) is attained by a regular core. Put \(t_* =\arccos x_*\), \(\Psi_* =\pi-3t_*\), and choose the unique positive spin angles summing to \(\Psi_*\) with

\[
\cot\psi_1=\cot\Psi_*+\sqrt{50}\,\csc\Psi_*,
\qquad
\cot\psi_2=\cot\Psi_*+\frac1{\sqrt{50}}\csc\Psi_*.
\tag{10}
\]

Set

\[
s_*:=\frac{\sin^3 t_*}{2\sin\psi_1\sin\psi_2}>0,
\qquad
b_*=(s_*\cot t_*,s_*\cot t_*,s_*\cot t_*,
      s_*\cot\psi_1,s_*\cot\psi_2).
\tag{11}
\]

The angle sum and this exact scale give

\[
\prod_{i=1}^3(q_i+is_*)
=-\frac12(j_1-is_*)(j_2-is_*).
\tag{12}
\]

Its imaginary part is \(A(b_*)=s_*^2\); its real part then gives the original cubic sheet equation. All pairwise sums are strictly positive, because the associated pair of positive angles has sum less than \(\pi\). The electric charges are positive, so \(q_1+q_2+q_3+1/2>0\), and the sheet identity gives \(P>0\). Thus \(b_*\in B\), with the original normalization of the sheet, rather than a homogeneous approximation to it. In fact \(\mathcal P(\sqrt3/2)=1\), so \(t_*>\pi/6\) and \(\Psi_*<\pi/2\); all five charges in this maximizing core are positive.

Consequently the exact entropy-to-cost ratio is

\[
\boxed{
\sup_{b\in B}
\frac{2\pi\sqrt{A(b)}}{\beta(1)\cdot\pi(b)}
=c_*.
}
\tag{13}
\]

Both directions of (13) are proved: (5)–(8) supply the global bound for unequal and possibly negative charges, and (10)–(12) attain it on the actual regular sheet.

## Sharp canonical sign threshold

For every original feasible dressed pair \((b,r)\), continuity to \(\overline B\) and positivity of all dressing costs imply

\[
\boxed{
\widehat s_{\rm dress}(\alpha)
\le\frac{c_*}{c}\,\beta(c)\cdot\alpha,
\qquad \alpha\in\mathscr D.
}
\tag{14}
\]

Define \(\mathcal P_{\rm grav}(c)=\sup_{\alpha\in\mathscr D}[\widehat s_{\rm dress}(\alpha)-\beta(c)\cdot\alpha]\). The small regular cores in the preceding pressure note approach the zero-charge boundary from inside \(\mathscr D\), with entropy-minus-cost tending to zero. Hence (14) proves the first line below. For the second, use \(b_*\) and add a sufficiently small strictly positive dressing to keep its positive entropy-minus-cost difference and put the projected charge in the interior. Therefore

\[
\boxed{
\mathcal P_{\rm grav}(c)=0\quad(c\ge c_*),
\qquad
\mathcal P_{\rm grav}(c)>0\quad(0<c<c_*).
}
\tag{15}
\]

This determines the exact sign threshold; it does not evaluate the positive supremum at every smaller scale. In particular, \(c=13/10\) is strictly in the zero-pressure region, whereas \(c=1\) is strictly in the positive-pressure region. The completed complex-index limit at scale \(13/10\) is therefore compatible with the proposed coefficient entropy. It does not provide the missing bound at scale one.

## A rational fixed interior charge

An explicit core avoids relying on the optimizing algebraic charge when formulating a coefficient test. Take

\[
b_0=\left(1,1,1,\frac{183}{37},\frac15\right).
\tag{16}
\]

Every charge is positive, and exact rational arithmetic gives

\[
A(b_0)=\frac{79}{185}>0,\qquad
P(b_0)=\frac{553}{370}
=\left(3+\frac12\right)\frac{79}{185}.
\tag{17}
\]

Thus \(b_0\) lies on the original regular sheet. Add \(r_0=(1/100,1/100,1/100,1/100,1/100)\) and define

\[
\boxed{
\alpha_0=\pi(b_0+r_0)
=\left(\frac{61}{50},\frac{61}{50},\frac{61}{50},\frac{878}{185}\right)
\in\mathscr D.
}
\tag{18}
\]

The interior assertion follows directly from the specified geometric domain: a small open ball around \(r_0\) remains in the strictly positive orthant, and the surjective linear map \(\pi:\mathbb R^5\to\mathbb R^4\) maps this ball to an open neighborhood of \(\alpha_0\) inside \(\pi(B+\mathbb R_{\ge0}^5)\).

At \(c=1\), this particular feasible core proves

\[
\boxed{
\begin{aligned}
\widehat s_{\rm dress}(\alpha_0)-\beta(1)\cdot\alpha_0
&\ge\eta_0,\\
\eta_0
&:=2\pi\sqrt{\frac{79}{185}}-\frac{2440}{629}-\frac3{50}\\
&=0.16671897522294103521040218415956\ldots
>\frac4{25}.
\end{aligned}
}
\tag{19}
\]

The same new certificate checks the sheet identity, dressing, quotient charge, and exact rational cost before enclosing this positive gap. These computations certify a gravitational lower comparison, not the corresponding index asymptotic.

## Exact remaining phase-norm target

Let \(Q_N(c)\) and \(M_N(c)\) denote the actual squared four-phase norm and supremum defined in the [window-to-norm implication](four-phase-gravitational-pressure-56.md). If the original entropy statement holds at the single fixed charge (18), its prescribed order of limits and the polynomial window cardinality imply

\[
\liminf_{N\to\infty}\frac1{N^2}\log Q_N(1)^{1/2}
\ge\eta_0,
\qquad
\liminf_{N\to\infty}\frac1{N^2}\log M_N(1)
\ge\eta_0.
\tag{20}
\]

No hypothesis that all canonical mass stays inside fixed charge windows is needed: one fixed window already supplies this lower bound through all integer ranks.

Write \(\vartheta\in\mathbb T^4\) for the original four phases at scale one, and let
\(\mathcal E_1=\{\vartheta:\operatorname{Re}f_1(\vartheta)>1\}\).
The [uniform higher-mode bath theorem](one-nome-phase-torus-stable-bath-56.md) and [exact first-mode phase geometry](physical-first-mode-phase-geometry-56.md) prove the actual complete-index estimate

\[
\sup_{\mathbb T^4\setminus\mathcal E_1}|\mathcal I_N|
\le C N^2.
\tag{21}
\]

The physical balancing relation, every source mode, and the special-unitary scalar are included. The complement in (21) is closed and includes \(\operatorname{Re}f_1=1\).

Subtracting its polynomial contribution from the nonnegative squared norm in (20) gives the sharper necessary condition

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\left(\int_{\mathcal E_1}|\mathcal I_N|^2
\frac{d^4\vartheta}{(2\pi)^4}\right)^{1/2}
\ge\eta_0>\frac4{25}.
}
\tag{22}
\]

In particular the same lower bound holds for the supremum on \(\mathcal E_1\). The supremum is a stronger upper-bound target than the integrated norm, so (22) leaves the averaged route available.

A complete upper rate strictly below \(\eta_0\) for the actual norm in (22) would refute the universal claim at the explicit interior point (18), without a charge-escape assumption. Such an upper bound is not proved here. Conversely, a positive grand-canonical lower rate alone would still not establish the local coefficient equality. The uniform unweighted first-trace density error from the bath theorem also cannot be inserted into the unstable Laplace integral without controlling its amplified weight. The remaining task is the signed, physically continued first-mode contribution on the explicit exceptional set, at a modulus where the original conjecture imposes a nonzero quantitative requirement.
