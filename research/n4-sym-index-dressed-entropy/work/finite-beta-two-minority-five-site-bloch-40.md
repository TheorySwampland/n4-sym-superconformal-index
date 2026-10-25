# Five-site Bloch stability from an exact two-branch norm

Date: 2026-10-25. Batch 40, starting from pushed baseline `60401a4`. Both regular two-minority five-site branches have no nonzero-frequency Bloch zero when \(\operatorname{Re}(\lambda^2)\le1\), wherever the branch is defined. Both branches are regular on the open domain \(\operatorname{Re}(\lambda^2)<1\). The adjacent-color branch also stays regular at \(\lambda=\pm1\), and its scaled frozen inverse is bounded on a neighborhood of the entire closed unit coupling disk.

The proof uses the complete \(5\times5\) coefficient pencil, the exact quadratic accessory relation, and an integer Hurwitz certificate for the product over both accessory branches. No cell, optical direction, or acoustic factor is discarded. This extends the [two-minority Schur–Heun reduction](finite-beta-two-minority-heun-schur-reduction-39.md) to a genuine non-antipodal fraction. It does not establish arbitrary two-minority sizes or the first missing midpoint-grid fractions, whose reduced color counts are both odd. The original-index entropy problem remains open. The deduction awaits separate independent review.

The [entry](../ENTRY.md) was reread in full. The Markdown style skill is used. The exact [coefficient-pencil program](finite-beta-two-minority-five-site-pencil-40.py) and its [saved output](finite-beta-two-minority-five-site-pencil-40.json) retain the determinant derivation. The [Hurwitz program](finite-beta-two-minority-five-site-hurwitz-40.py) and [integer coefficient certificate](finite-beta-two-minority-five-site-hurwitz-40.json) retain every coefficient of the eight decisive minors. These are symbolic finite-algebra computations, not a frequency, coupling, or rank scan.

## Stationary branch

Set \(n=2\), \(k=3\), \(l=5\), and normalize

\[
A(z)=z^2+az+1,
\qquad
u=\lambda^2,
\qquad y=a^2.
\]

The stationary accessory equation is

\[
F(y,u)=\mathcal A(u)y^2+\mathcal B(u)y+\mathcal C(u)=0,
\tag{1}
\]

where

\[
\begin{aligned}
\mathcal A(u)&=9u^2-340u+576=(u-36)(9u-16),\\
\mathcal B(u)&=-72u^2+1540u-1728,\\
\mathcal C(u)&=144(u-1)(u-4).
\end{aligned}
\]

The discriminant is \(80g(u)\), with

\[
g(u)=16109u^2-36000u+20736.
\tag{2}
\]

Its roots are \((18000\pm3168i)/16109\), both with real part greater than one. The coefficient \(\mathcal A\) vanishes only at \(u=16/9,36\), and a root \(y=0\) occurs only at \(u=1,4\). Consequently the two branches

\[
y_\pm(u)=\frac{-\mathcal B(u)\pm4\sqrt5\sqrt{g(u)}}{2\mathcal A(u)}
\tag{3}
\]

and their square roots continue holomorphically on \(\operatorname{Re}u<1\), with the square root chosen positive at \(u=0\). At zero coupling,

\[
y_\pm(0)=\frac{3\pm\sqrt5}{2}.
\]

The plus branch places the two minority roots adjacently in the uniform five-site cell; the minus branch places them nonadjacently. Changing \(a\) to \(-a\) is a common root rotation and does not give a third relative cell branch.

The monic cubic \(B=z^3+b_2z^2+b_1z+b_0\) is

\[
\begin{aligned}
b_2={}&\frac{a(3\lambda+4)}{2(\lambda-2)},\\
b_1={}&\frac{(3\lambda^2+22\lambda+24)a^2
+12\lambda^2-12\lambda-24}
{4(\lambda-2)(2\lambda-3)},\\
b_0={}&-\frac{a\left[
(3\lambda^3+4\lambda^2-108\lambda-144)a^2
-36\lambda^3-148\lambda^2+156\lambda+288
\right]}
{24(\lambda-2)(\lambda-1)(2\lambda-3)}.
\end{aligned}
\tag{4}
\]

These formulas follow by solving three coefficient equations in the exact cell equation; the fourth is (1). Their possible poles are outside \(\operatorname{Re}(\lambda^2)<1\). A zero constant term of \(B\) would require \(\lambda=-1,-3/2,-2\), by the lowest-degree coefficient equation, and these values are also outside that open domain. Nonzero multiple roots of \(AB\) are excluded by the original cell equation, since the leading term of \(z(AB)''\) at such a root cannot cancel the lower derivative terms. Thus both branches are regular throughout

\[
\mathcal H=\{\lambda\in\mathbb C:\operatorname{Re}(\lambda^2)<1\}.
\tag{5}
\]

This domain is simply connected, so labeled roots and their logarithms can be chosen holomorphically there.

## Complete Bloch determinant

Put \(s=\theta(1-\theta)\), \(0\le\theta\le1\). Use every coefficient direction

\[
\alpha\in\operatorname{span}\{1,z\},
\qquad
\beta\in\operatorname{span}\{1,z,z^2\}.
\]

Form \(H_\theta,K\) using the [general coefficient formula](finite-beta-quasipolynomial-bloch-pencil-38.md). Exact determinant calculation, followed by reduction modulo (1), gives

\[
\boxed{
\frac{\det H_\theta}{\det K}=-sP_\pm(s,u),
\qquad
\det J_\lambda(\theta)
=-\left(\frac{4\pi^2}{25}\right)^5sP_\pm(s,u).
}
\tag{6}
\]

The two functions have a compact form. Define

\[
V(s,u)=864s^2+16su+6912s-1889u^2+6260u+5184,
\tag{7}
\]

and the polynomial \(T\) by

\[
\begin{aligned}
T(s,u)={}&41472s^4+(1658880-1244160u)s^3\\
&+(8989920u^2-28615680u+21067776)s^2\\
&+(-14175920u^3+96053760u^2-174182400u+95551488)s\\
&+3463435u^4-44790700u^3+180046080u^2
-255052800u+119439360.
\end{aligned}
\tag{8}
\]

Then

\[
\boxed{
P_\pm(s,u)
=\frac{T(s,u)\pm5\sqrt5\,uV(s,u)\sqrt{g(u)}}{41472}.
}
\tag{9}
\]

The signs match (3). Equivalently, \(P\) is a polynomial linear in \(y\); its full expression is retained in the coefficient certificate. Equation (9) is an exact expression on the accessory cover, not a fit to selected frequencies.

The polynomial norm retaining both branches is

\[
\boxed{
R(s,u)=20736P_+(s,u)P_-(s,u)
=\frac{T(s,u)^2-125u^2V(s,u)^2g(u)}{82944}.
}
\tag{10}
\]

It has integer coefficients and degree eight in \(u\). If \(N=82944P\) is the expression linear in \(y\), elimination gives the equivalent identity

\[
\operatorname{Res}_y(F,N)
=331776(u-36)(9u-16)R(s,u).
\tag{11}
\]

The displayed accessory-leading factors are explicit; they are not spectral branches that have been silently removed. They are nonzero throughout the coupling domain in (5).

## Exact half-plane certificate

Write

\[
f_s(h)=R(s,1-h)=a_0(s)h^8+a_1(s)h^7+\cdots+a_8(s).
\]

The leading coefficient is \(a_0=57992400>0\). Form the Hurwitz matrix

\[
\mathsf H_{ij}=a_{2j-i+1},
\qquad 0\le i,j<8,
\]

where coefficients outside \(0,\ldots,8\) are zero. Let \(\Delta_j\) be its leading principal determinant of order \(j\). The exact certificate gives:

| Order \(j\) | Degree in \(s\) | Lowest nonzero power of \(s\) | Coefficient sign after that power |
| --- | --- | --- | --- |
| 1 | 1 | 0 | All positive |
| 2 | 3 | 0 | All positive |
| 3 | 6 | 0 | All positive |
| 4 | 10 | 0 | All positive |
| 5 | 15 | 0 | All positive |
| 6 | 21 | 0 | All positive |
| 7 | 28 | 0 | All positive |
| 8 | 36 | 1 | All positive |

Every statement in the last column is an integer coefficient assertion; all coefficients and positive contents are saved in the [certificate](finite-beta-two-minority-five-site-hurwitz-40.json). The final identity is \(\Delta_8=a_8\Delta_7\). Thus all eight minors are strictly positive whenever \(s>0\).

The [Hurwitz criterion](https://gdz.sub.uni-goettingen.de/download/pdf/PPN235181684_0046/LOG_0026.pdf) now implies that every root of \(f_s\) has negative real part. Equivalently,

\[
\boxed{
R(s,u)=0,\ s>0
\quad\Longrightarrow\quad
\operatorname{Re}u>1.
}
\tag{12}
\]

By (10), a zero of either complete branch determinant is a zero of \(R\). Consequently both branches have no nonzero-frequency Bloch zero when \(\operatorname{Re}(\lambda^2)\le1\), wherever the selected branch is regular. In particular, both are stable throughout the open unit coupling disk. This assertion concerns zero exclusion; it does not assert that every Bloch eigenvalue has negative real part at complex coupling.

## Acoustic endpoint and the adjacent branch

The endpoint norm factors exactly:

\[
R(0,u)=100(u-36)(u-4)^2(u-1)(4u-9)(9u-16)g(u).
\tag{13}
\]

It is nonzero on \(\operatorname{Re}u<1\), so both stationary branches have only their translation kernel there. The general conjugacy theorem then retains the universal acoustic slope

\[
\mu_{\rm ac}(J_\lambda(\theta))
=-\frac{4\pi^2}{5}\theta+O(\theta^2).
\tag{14}
\]

At \(u=1\), the two accessory values are

\[
y_-(1)=0,\qquad y_+(1)=\frac{52}{49}.
\]

The minus branch degenerates at the boundary. The plus branch has a removable singularity in (4) at \(\lambda=1\). With \(a^2=52/49\), its limiting cubic is

\[
B(z)=z^3-\frac{7a}{2}z^2+7z-\frac{42}{a}.
\tag{15}
\]

It has nonzero constant term. At \(\lambda=-1\), the reciprocal cubic is regular as well, with constant term \(-a/42\). The nonzero-multiple-root argument then proves full regularity at both points. All other points of the closed unit disk were already regular by (3)–(5).

The two endpoint specializations of the full determinant polynomial are

\[
\begin{aligned}
P_-(s,1)&=s(s+2)^2(s+6),\\
P_+(s,1)&=
\frac{20736s^4+207360s^3+861408s^2+2749264s+3105375}{20736}.
\end{aligned}
\tag{16}
\]

The second expression is strictly positive even at \(s=0\). Therefore the adjacent branch is regular and has the required simple acoustic mode at every point of the closed unit coupling disk, with no other Bloch zero.

Compactness, (12)–(16), and the finite-dimensional changes of basis in the coefficient conjugacy give an open neighborhood \(\mathcal U\supset\{ |\lambda|\le1\}\) and a finite constant \(C\) such that

\[
\boxed{
\sup_{\lambda\in\mathcal U,\ 0<\theta<1}
\theta(1-\theta)\|J_\lambda(\theta)^{-1}\|\le C,
}
\tag{17}
\]

after choosing \(\mathcal U\) with compact closure in a regular continuation neighborhood. This is a frozen five-site estimate. Repeated copies retain all primitive Bloch blocks; no varying-cell or nonlinear inverse follows from (17) alone.

As a path criterion, any family of compact coupling paths whose distance from the closed unit disk tends uniformly to zero eventually lies in \(\mathcal U\). The adjacent five-site branch can then be used with no cell-parameter detour. This statement is useful when that fraction is actually present; it does not insert the fraction into a different physical occupation grid.

## Sharper four-site slit domain

The grouped four-site unit-disk theorem was already proved in [batch 38](finite-beta-grouped-cell-all-coupling-bloch-38.md). The following refinement uses its existing determinant, rather than reproving that theorem.

For that adjacent-color branch, let \(Q(s,u)\) denote the acoustic-factor-removed coefficient determinant. With \(h=9/8-u\), its exact cubic becomes

\[
Q(s,u)=s^2(s+2)
+16(s+1)(s+2)h
+\frac{128}{9}(3s+4)h^2
+\frac{2048}{81}h^3.
\tag{18}
\]

Its discriminant in \(u\) is

\[
\frac{4194304}{729}s^2(s+2)
(6s^3+48s^2+81s+34)>0
\qquad(s>0).
\tag{19}
\]

Thus all three roots in \(u\) are real and distinct. Every coefficient in (18) is positive for \(s>0\), so none has \(h\ge0\). All three roots therefore satisfy \(u>9/8\). At \(s=0\), the roots are \(9/8,9/4,9/4\). This proves the stronger slit-domain exclusion

\[
Q(s,u)\ne0
\quad\text{for}\quad
u\notin[9/8,\infty),\qquad s\ge0.
\tag{20}
\]

For every such \(u\), the leading coefficient also gives the quantitative bound

\[
|Q(s,u)|\ge\frac{2048}{81}
\operatorname{dist}(u,[9/8,\infty))^3.
\tag{21}
\]

This all-real-root location and explicit slit clearance are the new four-site gains. They strengthen the earlier half-plane \(\operatorname{Re}u\le1\) argument.

## Scope for the current assembly

The exact midpoint construction currently uses color ratios \((2p+1)/(2M)\). After reducing the common divisor, its primitive numerator and complementary count are both odd. The genuine five-site fraction \(2/5\) is therefore not one of the missing midpoint fractions; the first unresolved primitive minority count there is three. The five-site theorem establishes the norm-resultant/Hurwitz mechanism at a new asymmetric fraction and gives a complete path domain for that fraction, but it does not close the full fixed-stage frozen hypothesis.

The useful next question is whether the positive Hurwitz structure of the complete branch norm can be derived uniformly from the minority-size Schur complement, or extended to the required odd minority counts. Generic avoidance of the real-frequency spectral set would not substitute for the quantitative clearance needed by the global inverse and Newton step.
