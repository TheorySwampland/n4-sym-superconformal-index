# Global neutral geometry and a complete density-boundary certificate

Date: 2026-10-28. Fourteenth analytic batch, baseline \(\texttt{937bbcf}\). Status: only the first two modes can be unstable on the full near-unit torus of the retained neutral exterior. The joint neutral-degree and full-support saddle equations have no nonzero charged interior solution, including simultaneous mode collisions. Two new same-gauge moment inequalities quantify the entire density boundary: a forced third moment and a logarithmically divergent full stable-tail penalty. They supply complete upper certificates for the actual exterior, but do not evaluate its signed rate. The full exterior remains essential. New derivations await independent review.

The unit entry, fourteenth coordination record, and [actual unstable-band theorem](../work/unstable-neutral-pressure.md) were read in full. The first/second-mode real-source optimization belongs to the independent contour route; the new moment certificates below have been supplied to that route. No numerical scan, report edit, commit, or unchanged-proof review was performed. A temporary symbolic calculation investigated a radial extension of the last algebraic identity; no unproved extension is used.

## Actual current and full two-mode head

The band multiplier is

\[
\chi_N(U)=e^{-Q_N(U)}
\sum_{K_N^\star<k\le\lceil\Theta N^2\rceil}\frac{Q_N(U)^k}{k!},
\qquad
Q_N=\sum_{m\ge1}\frac{a_m}{m}|p_m|^2,
\]
\[
a_m=\Lambda\mathfrak q^m,\qquad
0\le\chi_N\le1.
\tag{1}
\]

The exact source remains

\[
S_N(X,U)=\sum_{m\ge1}\frac{f_m(X)}m
\bigl(p_mp_{-m}-1\bigr),\qquad
f=1-\frac{(1-x)(1-u)(1-v)}{(1-p)(1-q)},
\qquad q=xuv/p.
\tag{2}
\]

The retained coefficient current is the complete Cauchy integral of
\(\int_{SU(N)}\chi_N e^{S_N}dU\) outside the already evaluated patch, on

\[
R_0=(r,t,t,\rho t),\qquad
\rho=\frac{199}{200},\quad r=\rho^2,\quad t=\frac14.
\tag{3}
\]

All four independent external phases remain. In particular \(|p|=|q|=\rho t\).

There is a useful global strengthening of the finite unstable head. Put
\[
A_m=1-f_m
=\frac{(1-x^m)(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)}.
\]
For every mode \(m\ge3\),

\[
\boxed{\operatorname{Re}A_m>\frac9{4000}>\frac1{500}.}
\tag{4}
\]

This is uniform on the entire torus (3), including all relative phases. Indeed

\[
|\arg A_m|
\le\arcsin(r^m)+4\arcsin(t^m).
\]

For \(m\ge3\), \(r^m\le(199/200)^6<49/50\) and \(t^m\le1/64\). If
\(\alpha=\arcsin(r^m)\), \(\beta=4\arcsin(t^m)\), then

\[
\cos(\alpha+\beta)
>\frac{19}{100}\frac{99}{100}
-\frac{49}{50}\frac1{16}>\frac18.
\]

Here \(\sin(4\arcsin(1/64))\le1/16\) and
\(\cos(4\arcsin(1/64))>99/100\) follow from the elementary multiple-angle formulas. Also

\[
|A_m|
\ge(1-r^3)\left(\frac{63}{65}\right)^2
>\frac9{500}.
\]

This proves (4). Thus only \(m=1,2\) can have \(\operatorname{Re}f_m>1\), but every higher source mode stays in the integrand. No mode truncation is made.

## No nonzero joint interior saddle in the full-support bulk

Let \(z_m,z_{-m}\) denote independent complex moment coordinates in a full-support saddle chart, and write

\[
q_a(z)=\sum_{m\ge1}\frac{a_m}{m}z_mz_{-m}.
\]

At neutral degree \(k/N^2\to\kappa>0\), the formal continuum action of the actual insertion is

\[
\mathscr S_\kappa(X,z)
=\sum_{m\ge1}\frac{f_m(X)-1}{m}z_mz_{-m}
-q_a+\kappa\log(q_a/\kappa)+\kappa.
\tag{5}
\]

For each occupied moment, its interior stationarity condition is

\[
f_m-1=a_m\left(1-\frac{\kappa}{q_a}\right).
\tag{6}
\]

This includes arbitrary simultaneous mode collisions. An interior saddle in the neutral degree, before either degree endpoint is reached, additionally satisfies

\[
\partial_\kappa\mathscr S_\kappa=\log(q_a/\kappa)=0.
\tag{7}
\]

Equations (6)–(7) force \(f_m=1\) for every occupied mode. But in the strict physical chamber

\[
1-f_m
=\frac{(1-x^m)(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)}
\ne0
\tag{8}
\]

in every mode. Consequently there is no nonzero joint interior saddle of this full-support type. The uniform density has no nonzero charge gradient and does not match either target.

This is a global algebraic exclusion, not a steepest-descent theorem. It does not discard the neutral degree endpoints, the positivity boundary of the moment body, a gapped-density saddle, or a nonunitary gauge-contour boundary. Those remaining contributions are exactly why (5) cannot be substituted for the actual signed exterior.

## A forced third moment at the two-mode boundary

Let \(\mu\) be any probability measure on the unit circle, with moments \(s_m\). Rotate it so that
\[
s_1=\sqrt y\ge0,\qquad t_2=|s_2|.
\]
The first Toeplitz constraint gives
\[
0\le y\le\frac{1+t_2}{2}.
\]
Write
\[
\delta=\frac{1+t_2}{2}-y\ge0.
\tag{9}
\]

Use the monic quadratic
\[
P(z)=z^2-2\sqrt y\,z+1.
\]
Direct integration gives

\[
\int|P|^2d\mu
=2(1+\operatorname{Re}s_2-2y).
\]

Cauchy–Schwarz applied to \(\int zP(z)d\mu\) yields

\[
|s_3-2\sqrt y\,s_2+\sqrt y|
\le\sqrt{2(1+\operatorname{Re}s_2-2y)}.
\tag{10}
\]

For fixed \(t_2\), the resulting lower bound decreases as \(\operatorname{Re}s_2\) increases. Therefore

\[
\boxed{
|s_3|
\ge
\left[
\sqrt y\,|1-2t_2|-2\sqrt{\delta}
\right]_+.}
\tag{11}
\]

Every circle measure satisfies (11), including singular measures. It is not a restriction to a selected gauge profile.

Let
\[
e_m(X)=\operatorname{Re}f_m(X)-1.
\]
If \(e_3\le-c_3<0\) and all \(e_m\le0\) for \(m\ge4\), the full real Haar/source energy obeys

\[
\boxed{
\mathcal E_X(\mu)
:=\sum_{m\ge1}\frac{e_m(X)}m|s_m|^2
\le e_1y+\frac{e_2}{2}t_2^2
-\frac{c_3}{3}
\left[\sqrt y\,|1-2t_2|-2\sqrt\delta\right]_+^2.}
\tag{12}
\]

Thus dropping the stable third mode loses an actual same-gauge penalty near the extremal first/second-moment boundary.

For the useful sign pattern \(e_1=E>0\), \(e_2=-b<0\), minimize the combined loss in \(\delta\). Since
\[
\sqrt{(1+t_2)/2-\delta}
\ge\sqrt{(1+t_2)/2}-\sqrt\delta,
\]
one obtains the explicit complete certificate

\[
\boxed{
\mathcal E_X(\mu)
\le\max_{0\le t_2\le1}
\left\{
\frac E2(1+t_2)-\frac b2t_2^2
-\frac{E c_3(1+t_2)(1-2t_2)^2}
{6(E+3c_3)}
\right\}.}
\tag{13}
\]

For comparison, the first-two-mode certificate alone is
\(E/2+E^2/(8b)\) when \(t_0=E/(2b)\le1\).
If \(E<b\), the new whole-source upper bound is smaller by at least

\[
\boxed{
\left(\frac12-t_0\right)^2
\min\left\{\frac b8,\,
\frac{E c_3}{6(E+3c_3)}\right\}>0.}
\tag{14}
\]

To prove (14), split the \(t_2\)-interval at
\(|t_2-t_0|=(1/2-t_0)/2\). Outside it, the first-two-mode quadratic has the displayed loss. Inside it, \(|1-2t_2|\ge1/2-t_0\), so the last term in (13) supplies the other loss. This does not introduce a gauge mask.

## The whole stable tail has a logarithmic boundary penalty

The third moment can vanish at a particular boundary shape. The complete stable tail still cannot vanish there.

Let
\[
I(\mu)=\sum_{m\ge1}\frac{|s_m|^2}{m}
\]
be the nonnegative logarithmic energy, allowing \(+\infty\). For finite energy, the \(3\times3\) moment determinant is

\[
D_3
=\det
\begin{pmatrix}
1&\sqrt y&s_2\\
\sqrt y&1&\sqrt y\\
\overline{s_2}&\sqrt y&1
\end{pmatrix}
=1-2y-t_2^2+2y\operatorname{Re}s_2.
\tag{15}
\]

Since \(\operatorname{Re}s_2\le t_2\),

\[
D_3\le2(1-t_2)\delta.
\tag{16}
\]

The Gram determinant identity, with three independent points \(Z_j\) of law \(\mu\), gives

\[
D_3=\frac1{6}\,
\mathbb E\prod_{1\le i<j\le3}|Z_i-Z_j|^2.
\]

Jensen's inequality and the logarithmic-energy identity yield

\[
D_3\ge\frac16e^{-6I(\mu)}.
\]

Combining this with (16) proves

\[
\boxed{
I(\mu)\ge
\frac16\log\frac1{12(1-t_2)\delta}.}
\tag{17}
\]

The bound is useful when its right side is positive. It diverges at the complete two-mode extremal boundary, including \(t_2=1/2\), where the third-moment certificate alone can vanish. If \(D_3=0\), the measure is supported on at most two points and \(I(\mu)=+\infty\), consistent with (17).

By (4), one may use \(\gamma=1/500\) uniformly on the whole torus (3). The full source energy then has the complete upper bound

\[
\boxed{
\mathcal E_X(\mu)
\le e_1y+\frac{e_2}{2}t_2^2
-\gamma\left[
\frac16\log\frac1{12(1-t_2)\delta}
-y-\frac{t_2^2}{2}
\right]_+.}
\tag{18}
\]

This retains the penalty of every stable mode \(m\ge3\). It does not replace that tail by a single negative activity. If a stronger pointwise lower bound on \(1-\operatorname{Re}f_m\) is available, it can replace \(\gamma\).

For example, the source-independent choice
\(\delta\le e^{-10}/12\) makes the bracket in (18) at least \(1/6\), since
\(y+t_2^2/2\le3/2\). Thus the first-two-mode boundary cannot carry its truncated maximum at zero extra cost. This coarse constant is an illustrative consequence; no optimization of it is used as an entropy claim.

## Application to the complete signed exterior

The continuum logarithmic energy must not be evaluated directly on a finite empirical measure: that energy is infinite because of its atoms. The actual finite-rank upper estimate is obtained first from finite-head moment exponential bounds under Haar measure, then a finite cover of the compact moment body, and finally the increasing-head limit. The complete physical source is a uniform limit on the unitary cycle, so this procedure yields the usual full Haar/source upper rate

\[
\limsup_{N\to\infty}N^{-2}
\log\left|\int_{SU(N)}\chi_N(U)e^{S_N(X,U)}dU\right|
\le\sup_\mu\mathcal E_X(\mu).
\tag{19}
\]

The argument is uniform on the compact torus (3). The exact SU subtraction is a rank-independent factor; common-rotation invariance converts the normalized SU and U eigenvalue integrals exactly. The bound \(0\le\chi_N\le1\) is used only after taking the modulus of this actual current.

Equations (12) and (18) therefore give complete upper certificates for the retained band on every phase, including its assigned exterior. For example, with
\[
\mathcal U_\gamma(e_1,e_2)
=\sup_{\substack{0\le t_2<1\\0\le y<(1+t_2)/2}}
\left\{
e_1y+\frac{e_2}{2}t_2^2
-\gamma\left[
\frac16\log\frac1{12(1-t_2)((1+t_2)/2-y)}
-y-\frac{t_2^2}{2}
\right]_+
\right\},
\]
the complete exterior coefficient current satisfies

\[
s_+\bigl(b^{\Omega^c,0};\alpha_B\bigr)
\le -\alpha_B\cdot\log R_0
+\sup_{\theta\notin\Omega}
\mathcal U_\gamma\bigl(e_1(R_0e^{i\theta}),
e_2(R_0e^{i\theta})\bigr).
\tag{20}
\]

This is a bound for the entire retained signed Cauchy current, with every source mode and phase in its assigned complement. The original all-rank limit precedes the shrinking charge window. The remaining finite phase optimization in (20) has not been assigned a new numerical value here. The independent contour route owns the stronger evaluated global first/second-mode source envelope; the certificates (13) and (18) have been supplied to it as optional same-gauge improvements.

## A limiting collision identity

There is an additional exact algebraic constraint at unit scalar radius. It is not substituted for the strict physical contour (3).

Set
\[
x=a^2,\quad |a|=1,\qquad
u=s e^{i\delta_u},\quad v=s e^{-i\delta_u},
\]
\[
p=as e^{i\delta_p},\quad q=as e^{-i\delta_p},
\qquad |s|=t<1.
\]
Thus physical balance remains exact. Put \(h=\cos\delta_u\),
\(k=\cos\delta_p\), and
\[
T=a+a^{-1},\quad A=a-a^{-1},\quad
V=s+s^{-1},\quad U=as+(as)^{-1}.
\]
Then
\[
F_1=f_1-1=\frac{A(V-2h)}{U-2k},
\qquad
\frac{F_2}{F_1}
=\frac{T(V+2h)}{U+2k}.
\tag{21}
\]

If \(F_2=cF_1\) with a real \(c>0\) and \(F_1\ne0\), the second equation gives
\(T(V+2h)=c(U+2k)\). Writing \(a=e^{i\alpha}\), direct separation of its real and imaginary parts yields

\[
\boxed{
\operatorname{Re}F_1
=-\frac{4(t^{-2}-t^2)\sin^2\alpha}{|U-2k|^2}
\le0.}
\tag{22}
\]

Thus a growing simultaneous first/second Gaussian-mode collision is absent on this unit-scalar limiting torus. The desired neutral collision has \(c=a_2/a_1=\mathfrak q>0\), so it falls within (22).
If \(F_1=0\), then \(a^2=1\), and (22) is immediate with both sides zero.

An extension of this sign identity to the fixed inward radius \(r=(199/200)^2\) has not been proved. No inward collision, boundary current, or signed coefficient is removed on the basis of (22). In particular, the exact strict-chamber exterior still contains every potentially relevant mode collision and gapped-density contribution.

The structural conclusions are the full two-mode instability head (4), the joint interior-saddle exclusion (6)–(8), and the complete density-boundary upper certificates (12)–(20). The actual signed boundary/exterior rate and the universal entropy equality remain unresolved.
