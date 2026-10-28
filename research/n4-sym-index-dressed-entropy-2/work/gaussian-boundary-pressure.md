# Gaussian boundary amplitude and macroscopic remainder

Date: 2026-10-28. Seventh analytic batch. Status: evaluated central signed amplitude and complete Gaussian-annulus reduction. The full signed pressure remains unevaluated. The entry and current report were reread in full. The new derivations await independent review.

The complete central Gaussian contribution now has an explicit nonzero amplitude, uniformly over all four physical phases. Its complement can carry all quadratic pressure. A separate exact estimate removes both the very large Gaussian fields and an arbitrarily small fixed fraction of the macroscopic field scale, reducing the pressure question to a bounded annulus of fields of order \(N\). No termwise source expansion or grand-rank Gaussian interchange is used.

The new estimates exploit a useful distinction in the negative-solution goal. A coefficient upper bound may use any scalar radius tending to one. It need not first prove equality with the pressure at the original \(e^{-\tau/N^2}\) regulator. This permits a much slower approach, such as \(e^{-1/\log N}\), while its scalar Cauchy cost still vanishes at quadratic charge.

## One-sided scalar regulation

Let \(\delta_N>0\) tend to zero, put \(r_N=e^{-\delta_N}\), and retain the original torus

\[
x=r_Ne^{i\theta_x},\qquad
|u|=|v|=|p|=t,\qquad q=xuv/p,\qquad
\beta=-\log t.
\tag{1}
\]

Let \(M_N^{(\delta)}(t)\) be the supremum of the completed \(SU(N)\) index on this full four-phase torus. Define

\[
P_-^{(\delta)}(t)
=\liminf_{N\to\infty}\frac1{N^2}\log(1+M_N^{(\delta)}(t)),
\qquad
P_+^{(\delta)}(t)
=\limsup_{N\to\infty}\frac1{N^2}\log(1+M_N^{(\delta)}(t)).
\tag{2}
\]

The exact coefficient Cauchy bound is

\[
|c_N(a)|
\le M_N^{(\delta)}(t)
\exp\left[\delta_Na_1+
\beta(a_2+a_3+a_4)\right].
\tag{3}
\]

A fixed local window contains only polynomially many lattice points. First taking the appropriate rank limit and then shrinking the window gives

\[
\boxed{
s_\pm(\alpha)
\le P_\pm^{(\delta)}(t)
+\beta(\alpha_2+\alpha_3+\alpha_4).
}
\tag{4}
\]

For the lower limit, one can equivalently choose a rank subsequence realizing the right side before applying (3). Thus an upper certificate on any infinite rank subsequence can contradict the specified universal equality; an all-rank upper certificate controls \(s_+\).

The scalar term in the normalized exponent is \(\delta_N\alpha_1+O(\delta_N\epsilon)\), which tends to zero. In the notation \(r_N=e^{-\tau_N/N^2}\), the sufficient condition is therefore \(\tau_N=o(N^2)\). It allows, for example,

\[
r_N=e^{-N^{-1/2}}
\quad\text{or}\quad
r_N=e^{-1/\log(N+e)}.
\tag{5}
\]

Both satisfy \(r_N^N\to0\). This is a one-sided coefficient theorem. It makes no assertion that the old and new full torus pressures agree.

For the explicit estimates below, take

\[
\delta_N=\frac1{\log(N+e)},\qquad 0<t\le\frac14.
\tag{6}
\]

The scalar normalizing factor \(D_N(x)=\prod_{j=2}^N(1-x^j)\) and its inverse then have logarithms \(O(\delta_N^{-1})=O(\log N)\), uniformly in phase. The complete sharp geometric allowances from [scalar-pressure-tolerance.md](scalar-pressure-tolerance.md) apply directly through (4).

## Canonical Gaussian completion

Write

\[
f_m=x^m+(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)},\qquad
G=\sum_{m\ge1}\frac{(1-x^m)h_m}{m}.
\tag{7}
\]

Use independent standard complex Gaussian variables \(Z_m\), and put

\[
a_m=\sqrt{mh_m}\,Z_m,\qquad
b_m=\sqrt{mh_m}\,\overline{Z_m}.
\tag{8}
\]

The same square root in the two fields gives the actual complex covariance \(mh_m\). All modes are retained. The [fixed-rank Gaussian completion](fermion-cluster-pressure.md) is absolutely convergent before any rank limit, and preserves the complete \(SU(N)\) factor.

On \(\ell^2(\mathbb Z_{\ge0})\), let \(S\) be the unilateral shift, \(L_xe_k=x^ke_k\), and

\[
A=\sum_m\frac{a_m}{m}S^m,\qquad
B=\sum_m\frac{b_m}{m}(S^*)^m,\qquad
A_x=\sum_m\frac{x^ma_m}{m}S^m.
\]

Then

\[
I_N=(1-x)e^{-G}x^{-N(N-1)/2}
\mathbb E\!\left[
[\kappa^N]\det(1+\kappa L_xe^Be^{A-A_x})
\right].
\tag{9}
\]

Canonical extraction precedes the Gaussian average. The scalar difference can be conjugated away without dividing by it. With

\[
C=e^{-B}e^{-A}e^Be^A,
\]

the determinant ratio has the exact form

\[
\frac{\Xi}{\Xi_0}
=\det C\,
\det\left[
1+(1+\kappa L_xe^B)^{-1}(C^{-1}-1)
\right],
\tag{10}
\]
\[
\Xi_0=\prod_{k\ge0}(1+\kappa x^k),\qquad
\det C=\exp\left(\sum_mh_m|Z_m|^2\right).
\tag{11}
\]

The seventh-batch estimate controls a full Gaussian region in (10), rather than expanding it in the physical source.

## Evaluated central amplitude

Use the weighted norm

\[
s=\frac12\log2,\qquad
W_s=\sum_{m\ge1}(e^{sm}+1)\sqrt{|h_m|}\,|Z_m|,
\qquad
L_N=\frac{N}{64\log^2(N+e)}.
\tag{12}
\]

Let \(I_N^{\rm cen}\) denote (9) restricted to the original Gaussian event \(W_s\le L_N\). The [complete fermion estimate](gaussian-fermion-bound.md) proves

\[
\boxed{
D_N(x)I_N^{\rm cen}
=e^{-G}\prod_{m\ge1}(1-h_m)^{-1}
+O\!\left(e^{-cN/\log(N+e)}\right),
}
\tag{13}
\]

uniformly over the entire four-phase torus, for each fixed \(0<t\le1/4\). The leading factor is bounded above and away from zero, uniformly in those phases.

The main estimates behind (13) have different roles.

* A weighted trace norm localizes \(C^{-1}-1\) at the Hardy boundary, retaining the infinite physical source.
* An exact triangular conjugation reduces \(L_xe^B\) to \(L_x\). At the canonical half-level circle \(|\kappa|=\exp[\delta_N(N-1/2)]\), the resolvent has a uniform gap from its diagonal poles.
* The low boundary contribution is exponentially suppressed by this large canonical activity; the high boundary contribution is suppressed by its weighted localization. On (12), both survive the field-dependent similarity cost.
* The canonical scalar Cauchy cost cancels to \(\exp[O(1/\delta_N)]\). It is not bounded by an uncancelled \(\exp[O(N^2\delta_N)]\) term.
* The Gaussian average of (11) is integrable with a uniform margin. Indeed
    \[
    \operatorname{Re}(1-h_m)
    \ge
    \left(\frac{1-t}{1+t}\right)^2
    (1-8t^2+8t^4)
    \ge\frac{153}{800}
    \quad(t\le1/4).
    \]

Thus (13) is an actual complete central signed amplitude. Its zero quadratic pressure alone also follows from a simpler sublinear-field bound; the nonzero leading value and uniform exponentially small error are the stronger conclusion.

Set \(I_N^{\rm tail}=I_N-I_N^{\rm cen}\), with the same original Gaussian cycle and source. The triangle inequality for the full phase supremum gives

\[
\left|
\log(1+\|I_N\|_\infty)
-\log(1+\|I_N^{\rm tail}\|_\infty)
\right|
\le\log(1+\|I_N^{\rm cen}\|_\infty)=o(N^2).
\tag{14}
\]

Both pressure limits therefore equal those of this exact complement. Equation (13) gives no upper estimate for that complement, and does not prevent it from canceling the central amplitude.

## Complete macroscopic Gaussian annulus

For a sharper outer-tail estimate, use the different, unweighted field norm

\[
W_0=\sum_{m\ge1}\sqrt{\frac{|h_m|}{m}}\,|Z_m|,
\qquad
\mathcal A=\sum_{m\ge1}\frac{|h_m|}{m}.
\tag{15}
\]

It is not identified with \(W_s\). On the full physical torus at \(t\le1/4\),

\[
\mathcal A\le\frac83,\qquad
\mu:=\mathbb E W_0<3,\qquad
\log\mathbb E e^{vW_0}
\le v\mu+\frac{\mathcal A v^2}{4}
\quad(v\ge0).
\tag{16}
\]

The [Gaussian annulus proof](gaussian-connected-resummation.md) obtains the last inequality directly from Rayleigh integration by parts, including the infinite summable mode limit.

The complete original fixed-field scalar integral satisfies

\[
|\mathcal F_N(Z)|\le B_N e^{3NW_0},
\qquad
\log B_N=o(N^2),
\tag{17}
\]

with the full singlet factor included. This bound uses scalar integration before any field estimate. It holds for (6), and also for the broader regulators specified in the companion.

Let \(I_N^{\rm ann,\epsilon}\) be the exact Gaussian contribution from

\[
\epsilon N<W_0<10N.
\tag{18}
\]

Equations (16)–(17) give the evaluated discarded-sector bounds

\[
\limsup_N\frac1{N^2}
\log\|I_N^{W_0\le\epsilon N}\|_\infty
\le3\epsilon,
\tag{19}
\]
\[
\boxed{
\limsup_N\frac1{N^2}
\log\|I_N^{W_0\ge10N}\|_\infty
\le-\frac{15}{2}.
}
\tag{20}
\]

For example, applying (16) with the Chernoff parameter \(9N/2\) gives
\(-45+(8/3)(15/2)^2/4=-15/2\) in (20). The bound retains every source mode, scalar phase, and transverse phase.

If \(P_N\) and \(P_N^{\rm ann,\epsilon}\) are the normalized added-one logarithms of the corresponding full phase suprema, then

\[
\boxed{
|P_N-P_N^{\rm ann,\epsilon}|
\le3\epsilon+o(1).
}
\tag{21}
\]

Both lower and upper pressure limits are recovered by sending \(\epsilon\downarrow0\) after the rank limit. More directly,

\[
P_+^{(\delta)}(t)
\le\max\left\{
\limsup_NP_N^{\rm ann,\epsilon},\,3\epsilon
\right\}.
\tag{22}
\]

At \(t=2/9\), one may fix \(\epsilon=1/2000\); the discarded inner rate is then \(0.0015<0.003056\). At \(t=1/4\), \(\epsilon=1/200\) gives \(0.015<0.027\). A signed annulus bound below the corresponding geometric allowance would therefore suffice for a coefficient counterexample through (4). Such an annulus bound has not been obtained.

## Remaining estimate

The [common Gaussian and phase remainder](gaussian-phase-remainder.md) now combines the actual annulus at \(\epsilon=1/200\) with three full-index phase exclusions on this same slow torus at \(t=1/4\). Its raw error cap is \(12/625\), giving coefficient gap greater than \(39/5000\) at \(\alpha_\star=(1,544/3375,544/3375,0)\), and entire Gaussian gap greater than \(621/320000\) for \(\kappa\ge256\). The overlap is evaluated through the full index minus the inner and outer Gaussian pieces; no Macdonald row cutoff is included.

The central contribution is evaluated; the extreme field tail is exponentially small. The unresolved quantity is the complete signed Gaussian integral at macroscopic field size, with its original covariance and canonical coefficient extraction.

The accretivity of \(1-h_m\) controls the stable determinant in (11). It does not alone control the nonnormal resolvent in (10). Likewise, the separate residual activities of the actual-nome Macdonald reference do not bound this Gaussian average. The sixth-batch obstruction to a rank-independent absolute connected majorant remains relevant, but does not exclude a rank-dependent subquadratic estimate or a nonperturbative signed resummation.

The new one-sided regulator freedom, the uniform nonzero central amplitude, and the evaluated annulus reduction provide a more precise target for that resummation. They do not establish full pressure below the gravitational allowance, a new equality region, or a counterexample to the original entropy statement.
