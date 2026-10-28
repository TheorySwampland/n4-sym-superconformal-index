# Continuation in analytic filter strength

Date: 2026-10-28. Eleventh analytic batch. Status: exact finite-rank strength continuation, a coefficient-level coherent complement current, and necessary failures of the large-strength saddle continuation are established. The explicit leading branch reaches a zero-rate original coefficient array at strength zero. Its complete remainder current carries exactly the original local and fixed-strength Gaussian rates. That current is not estimated. No unfiltered-index amplitude or entropy counterexample is claimed; the new derivations await independent review.

The unit entry and [tenth continuation](../output/tenth-continuation.md) were read. The filter definition and proved amplitude in [gauge-completed-period.md](gauge-completed-period.md) and [complex-gauge-neighborhood.md](complex-gauge-neighborhood.md) are used without reviewing their unchanged proofs. The Markdown style skill is applied. No scan, child assignment, report edit, or commit was performed.

## Result and exact scope

Fix the positive analytic density, filter decay radius \(\mathfrak q\), and a sufficiently large strength \(\Lambda_0\) from the completed filtered gauge theorem. Put \(n=N^2\). Write the normalized gauge distance as

\[
\mathcal D_N(U,\psi)=
\sum_{m\ge1}\frac{\mathfrak q^m}{m}
\left|\frac{\operatorname{Tr}U^m}{N}-z_me^{im\psi}\right|^2
\tag{1}
\]

on the original unitary cycle, and retain its holomorphic pair-product continuation off that cycle. The strength family is exactly

\[
\Phi_{N,\Lambda}(U)
=\int e^{-n\Lambda\mathcal D_N(U,\psi)}
\frac{d\psi}{2\pi},
\qquad
\mathcal I_{N,\Lambda}(X)
=\int_{SU(N)}\Phi_{N,\Lambda}(U)e^{\mathcal S_N(X,U)}\,dU.
\tag{2}
\]

Thus \(\mathcal I_{N,0}=I_N\), and the original complement at strength \(\Lambda_0\) is \(I_N-\mathcal I_{N,\Lambda_0}\).

The following facts concern this exact family.

* For every finite rank, \(\mathcal I_{N,\Lambda}\) and every original four-charge coefficient are entire functions of \(\Lambda\), of controlled exponential type.
* The explicit large-strength branch \(G_\Lambda e^{n\mathcal P_\Lambda}\) is holomorphic along the whole positive-strength path on a fixed small-transverse physical torus. No algebraic denominator need vanish there.
* Nevertheless, its original charge saddle cannot continue to zero inside that domain. If all four transverse physical magnitudes are at most \(3/10\), then
  \[
  |D_u\mathcal P_\Lambda|,\ |D_v\mathcal P_\Lambda|,\ |D_p\mathcal P_\Lambda|
  <11\Lambda.
  \]
  Therefore the target \((1,B,B,0)\) cannot be followed at any \(\Lambda\le B/11\), even if the scalar radius approaches its unit boundary.
* The endpoint of the explicit branch is
  \[
  G_0(X)=e^{-\sum_{m\ge1}f_m(X)/m}\prod_{m\ge1}(1-f_m(X))^{-1}.
  \]
  Its original four-charge coefficient array has zero local and complete fixed-strength Gaussian rate.
* Subtracting the explicit branch from the exact strength family gives a cancellation-preserving strength current whose endpoint has **exactly the original coefficient rates**. The leading filtered amplitude and its coherent derivative contribution telescope to \(G_0\); retaining only that branch cannot carry a positive original entropy.
* The original Fourier-Gaussian representation crosses infinitely many auxiliary mode walls as \(\Lambda\downarrow0\). Its large-strength Gaussian cycle and annulus estimate cannot be kept unchanged. Separately, the formal branch has off-axis essential singularities that finite-rank entire continuation must cancel with its full remainder.

The last statements do not prove that a Stokes transition occurs at a particular positive real strength, or that the original entropy is nonzero. They specify the actual current that must be continued and the conditions that a continuation proof must supply.

## Finite-rank entire family

On the unitary cycle,

\[
0\le\mathcal D_N\le
\mathcal D_*:=
\sum_{m\ge1}\frac{\mathfrak q^m(1+|z_m|)^2}{m}
\le-4\log(1-\mathfrak q)<\infty.
\tag{3}
\]

The gauge and center integrations are compact, and the physical source is uniformly analytic on every fixed strict fugacity torus. Consequently (2) is entire in \(\Lambda\), and

\[
|\mathcal I_{N,\Lambda}(X)|
\le
e^{n\mathcal D_*(-\operatorname{Re}\Lambda)_+}
\int_{SU(N)}|e^{\mathcal S_N(X,U)}|\,dU.
\tag{4}
\]

The same estimate, with the original Cauchy weight and phase integral, bounds each entire coefficient \(c_N^{\Phi_\Lambda}(a)\). Differentiation inserts the exact neutral gauge observable:

\[
(-\partial_\Lambda)^k\mathcal I_{N,\Lambda}
=n^k\int dU\,\frac{d\psi}{2\pi}\,
\mathcal D_N^k e^{-n\Lambda\mathcal D_N}
e^{\mathcal S_N}.
\tag{5}
\]

Every physical source mode and the \(-1\) SU subtraction remain in (4)–(5). The [strength-band current](filter-complement-current.md) develops exact finite bands and their signed coefficient assembly. Entire dependence at finite rank does not itself control a large-rank logarithmic limit uniformly in strength.

## Explicit branch on a zero-free strength sector

Use the actual physical letter with \(q=xuv/p\), and put

\[
H_m(X)=1-f_m(X)
=\frac{(1-x^m)(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)},
\qquad a_m=\Lambda\mathfrak q^m.
\tag{6}
\]

The proved large-strength formula uses

\[
\mathcal P_\Lambda(X)
=-\sum_{m\ge1}
\frac{a_mz_m^2H_m(X)}{m(a_m+H_m(X))},
\]
\[
G_\Lambda(X)=
e^{-\sum_{m\ge1}f_m(X)/m}
\prod_{m\ge1}(a_m+H_m(X))^{-1}.
\tag{7}
\]

These are explicit functions, whether or not their asymptotic relation to the full integral has been proved at a given strength.

Suppose

\[
|u|,|v|,|p|,|q|\le T<\sin(\pi/8),
\qquad |x|<1.
\tag{8}
\]

The elementary disk-angle bound \(|\arg(1-z)|\le\arcsin|z|\), together with \(|\arg(1-x^m)|<\pi/2\), gives

\[
|\arg H_m|
\le\frac\pi2+4\arcsin(T^m)
\le\pi-\delta_T,
\qquad
\delta_T=\frac\pi2-4\arcsin T>0.
\tag{9}
\]

Let \(c_T=\sin(\delta_T/2)>0\). For every real \(\Lambda\ge0\),

\[
|a_m+H_m|\ge c_T(a_m+|H_m|).
\tag{10}
\]

Hence no positive-strength denominator in (7) vanishes. A smaller open sector about the positive \(\Lambda\)-axis is also zero-free, by the same angle estimate. On a fixed strict external compact set, a uniform disk about \(\Lambda=0\) can be added to that sector.

The physical letter decays geometrically in \(m\), \(a_m\) does likewise on compact strength sets, and \(z_m\) decays analytically. Thus the sums and product in (7) converge normally there. In particular,

\[
\mathcal P_0=0,\qquad
G_0=e^{-\sum f_m/m}\prod_m(1-f_m)^{-1}.
\tag{11}
\]

This holomorphic statement does not continue the relative error estimate of the gauge-amplitude theorem.

## The charged branch must leave the proved region

Differentiating (7), with the physical balancing relation imposed first, gives the exact identity

\[
\boxed{
D_j\mathcal P_\Lambda
=\sum_{m\ge1}
\frac{a_m^2z_m^2\,D_jf_m}
{m(a_m+1-f_m)^2}.}
\tag{12}
\]

On every fixed strict physical compact set, \(H_m\) is bounded away from zero, uniformly in \(m\), and every logarithmic derivative has a geometric majorant. Therefore

\[
D_j\mathcal P_\Lambda=O(\Lambda^2)
\quad(\Lambda\to0)
\tag{13}
\]

uniformly on that compact set. More explicitly,

\[
\mathcal P_\Lambda
=-\Lambda\sum_{m\ge1}\frac{\mathfrak q^mz_m^2}{m}
+\Lambda^2\sum_{m\ge1}
\frac{\mathfrak q^{2m}z_m^2}{m(1-f_m)}
+O(\Lambda^3).
\tag{14}
\]

Its first term is independent of every physical charge variable. Thus a saddle with fixed nonzero charge vector cannot reach zero strength while remaining in a strict compact chamber.

There is a stronger bound in the actual small-transverse domain (8), which allows the scalar radius to approach one. For \(j=u,v,p\),

\[
|D_j\log H_m|
\le \frac{2mT^m}{1-T^m}.
\tag{15}
\]

For example, \(D_u\log H_m=-mu^m/(1-u^m)+mq^m/(1-q^m)\); the angular derivative has the analogous difference of the \(p\) and \(q\) terms. Since

\[
\frac{a_m^2|H_m|}{(a_m+|H_m|)^2}\le\frac{a_m}{4},
\]

equations (10), (12), and (15) yield

\[
\boxed{
|D_j\mathcal P_\Lambda|
\le
\frac{\Lambda}{2c_T^2}
\sum_{m\ge1}
\frac{\mathfrak q^mz_m^2T^m}{1-T^m}
\le
\frac{\Lambda T}{2c_T^2(1-T)^2},
\quad j=u,v,p.}
\tag{16}
\]

All modes are summed. The estimate is uniform in the scalar phase and in every scalar approach \(|x|\uparrow1\).

At \(T=3/10\),

\[
c_T^2=\frac{(41-3\sqrt{91})^2}{5000}>\frac3{100},
\qquad
\frac{T}{2c_T^2(1-T)^2}<\frac{500}{49}<11.
\]

Thus

\[
\boxed{
|D_u\mathcal P_\Lambda|,\,
|D_v\mathcal P_\Lambda|,\,
|D_p\mathcal P_\Lambda|<11\Lambda.}
\tag{17}
\]

The target \(D_u\mathcal P_\Lambda=D_v\mathcal P_\Lambda=B>0\) is impossible for \(\Lambda\le B/11\) in this region. The existing large-strength saddle lies inside it. Scalar-radius motion alone therefore cannot continue that coefficient saddle to the unfiltered endpoint.

A continuation can still leave this transverse region. More generally, (13) says that as strength tends to zero, a fixed-charge branch must leave every strict compact chamber, meet a critical divisor, or cease to be the relevant nondegenerate global saddle. Which event controls the original coefficient period is not established here.

## Full complex density and auxiliary cycle conditions

The candidate gauge moments of the explicit branch are

\[
d_m(\Lambda,X)=\frac{a_mz_m}{a_m+1-f_m(X)}.
\tag{18}
\]

Where their analytic norm is finite, define the complex density and its primitive by

\[
\varrho_{\Lambda,X}(\zeta)
=1+\sum_{m\ge1}d_m(\zeta^m+\zeta^{-m}),
\]
\[
\mathcal H_{\Lambda,X}(\zeta)
=\log\zeta+
\sum_{m\ge1}\frac{d_m}{m}
(\zeta^m-\zeta^{-m}).
\tag{19}
\]

The real part of \(\varrho\) on the unit circle is the real linear-source reference density. Its positivity was part of the strong-filter proof. It is not, by itself, a global complex-current continuation theorem.

A sufficient condition for the saved central Toeplitz argument is the existence of two nested winding-one contours in the common analytic annulus, with \(\max_{\mathcal C_-}|\zeta|<1<\min_{\mathcal C_+}|\zeta|\), on which

\[
\sup_{\mathcal C_-}\operatorname{Re}\mathcal H_{\Lambda,X}<-\epsilon,
\qquad
\inf_{\mathcal C_+}\operatorname{Re}\mathcal H_{\Lambda,X}>\epsilon.
\tag{20}
\]

These are the contour separations that make the exact Hankel tails exponentially small. In the large-strength regime they follow from the positive real density and a small complex perturbation. Away from that regime, the complete complex level geometry and its possible critical points must be followed; checking only the displayed denominator or a finite set of moments does not supply (20).

Even (20) controls only the central determinant. The complete auxiliary Gaussian current and its exterior still have to be transported and estimated. The saved proof used

\[
b_m=\Lambda\mathfrak q^m-f_m,\qquad
\operatorname{Re}b_m>0,
\tag{21}
\]

on its original Fourier-Gaussian contour. That contour cannot remain unchanged down to zero strength on the full external torus.

Indeed, at its all-positive external point, the scalar radius is larger than the transverse radii, and

\[
f_m=r_x^m+O(T^m)>0
\]

for all sufficiently large \(m\), with \(T<r_x<\mathfrak q\). Therefore the real positive strengths

\[
\Lambda_m^{\rm aux}=\frac{f_m}{\mathfrak q^m}
\sim\left(\frac{r_x}{\mathfrak q}\right)^m
\downarrow0
\tag{22}
\]

are zeros of \(b_m\). There are infinitely many such auxiliary walls accumulating at the endpoint. For any fixed positive strength only finitely many modes require a changed head contour, but that head grows without bound as strength decreases to zero. At this positive external point its largest affected mode is \(\log(1/\Lambda)/\log(\mathfrak q/r_x)+O(1)\).

These are not poles of the finite-rank index, and \(1+b_m\) does not vanish there. They are failures of the particular real Fourier-Gaussian representation and its comparison measure. A new auxiliary cycle may pass them because the integrand is entire in those field variables, but its changed ends and macroscopic return current must be controlled. No such current is discarded here.

Conversely, on a fixed strict external compact set, \(d_m\to0\) in an analytic norm as \(\Lambda\to0\), so the candidate central density approaches the uniform density. This observation does not remove (22) or control the transported Gaussian complement. It is precisely a case where a benign local density does not establish the full signed period.

## Off-axis singularities require a completed return

At fixed generic \(X\), the explicit functions (7) have critical strengths

\[
\Lambda_m^*(X)=\frac{f_m(X)-1}{\mathfrak q^m}.
\tag{23}
\]

The sector estimate keeps these away from the positive axis in (8). At the first occupied mode, \(z_1^2=w>0\), and a generic point near the completed witness has an isolated simple denominator zero at \(\Lambda_1^*\). There

\[
\mathcal P_\Lambda
=
\frac{z_1^2(f_1-1)^2/\mathfrak q}
{\Lambda-\Lambda_1^*}
+\mathcal P_{\rm reg}(\Lambda),
\tag{24}
\]

and \(G_\Lambda\) has a simple pole with nonzero remaining factor. Thus \(G_\Lambda e^{n\mathcal P_\Lambda}\) has an essential singularity for every finite rank, whereas (2) is entire.

If

\[
\mathcal R_{N,\Lambda}(X)
:=\mathcal I_{N,\Lambda}(X)
-G_\Lambda(X)e^{n\mathcal P_\Lambda(X)},
\tag{25}
\]

then its complete principal part at such a point is exactly the negative of the explicit branch's principal part. Any strength contour that is taken around this divisor must retain that compensating current. This is an exact finite-rank statement, not an estimate of the return's quadratic rate.

The high-mode critical strengths satisfy
\(\Lambda_m^*\sim-\mathfrak q^{-m}\). On occupied Poisson modes the corresponding essential singularities persist. In the variable \(1/\Lambda\), they accumulate at zero. The strong-filter expansion is therefore not a convergent Taylor germ at \(1/\Lambda=0\). No analyticity at infinite strength is used.

## The explicit zero-strength endpoint has zero original coefficient rate

Factorization of (6) gives the exact endpoint

\[
G_0(X)=
\exp\left[-\sum_{m\ge1}\frac{f_m(X)}m\right]
\prod_{m\ge1}
\frac{(1-p^m)(1-q^m)}
{(1-x^m)(1-u^m)(1-v^m)}.
\tag{26}
\]

Write \(G_0=\sum_{a\in\mathbb Z^4}g(a)X^a\) in the original physical grading. The coefficients \(g(a)\) do not depend on \(N\).

Assign grade two to \(x,u,v\) and grade three to \(p,q\). This is exactly

\[
j(a)=2(a_1+a_2+a_3)+3a_4.
\]

The complete physical letter can be written

\[
f=\frac{x+u+v-xu-xv-uv-p-q+2xuv}
{(1-p)(1-q)}.
\tag{27}
\]

Its absolute graded majorant is therefore bounded by

\[
A(s)=
\frac{3s^2+2s^3+3s^4+2s^6}{(1-s^3)^2}
\le\frac{10s^2}{(1-s)^2}.
\tag{28}
\]

The exponential factor in (26) has absolute majorant
\(\exp(\sum_{m\ge1}A(s^m)/m)\). The remaining product has majorant

\[
\prod_{m\ge1}
\frac{(1+s^{3m})^2}{(1-s^{2m})^3}.
\]

For \(s=e^{-\delta}\), this yields the explicit complete bound

\[
\boxed{
\log\sum_a|g(a)|e^{-\delta j(a)}
\le
\frac{10\zeta(3)}{\delta^2}
+\frac{13\zeta(2)}{6\delta}.}
\tag{29}
\]

For the first term, use
\(e^{-2m\delta}/(1-e^{-m\delta})^2\le(m\delta)^{-2}\).
For the product, expand its logarithm and use
\((e^{dk\delta}-1)^{-1}\le(dk\delta)^{-1}\), for \(d=2,3\).
Thus every physical letter and derivative descendant is retained.

If \(A_j=\sum_{j(a)=j}|g(a)|\), choosing \(\delta=(j+1)^{-1/3}\) gives

\[
\log(1+A_j)\le C(j+1)^{2/3}.
\tag{30}
\]

A fixed original intensive charge window contains grades \(j=O(N^2)\). Its complete \(g\)-coefficient sum is consequently \(\exp(O(N^{4/3}))\), and has zero quadratic logarithmic rate.

The same holds for the entire fixed-strength four-charge Gaussian norm. Since the grading vector has Euclidean norm \(\sqrt{21}\),

\[
|a-N^2\alpha|_2
\ge\frac{|j(a)-N^2j(\alpha)|}{\sqrt{21}},
\]

and the squared coefficient sum is bounded by

\[
\sum_{j\ge0}
\exp\left[
2C(j+1)^{2/3}
-\frac{2\kappa}{21N^2}
(j-N^2j(\alpha))^2
\right]
\le\exp(o(N^2)).
\tag{31}
\]

This is a bound for the original four-charge coefficients and their full charge tail, not an identification of the local target with a one-grade coefficient.

## A coefficient-level coherent continuation current

Choose a fixed strict Cauchy torus in (8), for example the large-strength retuned torus with transverse magnitudes below \(3/10\). Equations (7) and (9) make the explicit branch holomorphic on a neighborhood of the entire positive strength interval \([0,\Lambda_0]\) and that whole external torus.

Define

\[
\mathcal H_{N,\Lambda}
=G_\Lambda e^{n\mathcal P_\Lambda},
\qquad
\mathcal R_{N,\Lambda}
=\mathcal I_{N,\Lambda}-\mathcal H_{N,\Lambda}.
\tag{32}
\]

The exact fundamental theorem of calculus gives

\[
\boxed{
I_N^{\,1-\Phi_{\Lambda_0}}
=
G_0-\mathcal H_{N,\Lambda_0}
-\int_0^{\Lambda_0}
\partial_s\mathcal R_{N,s}\,ds,}
\tag{33}
\]

and hence

\[
\boxed{
I_N=
G_0+
\left[
\mathcal R_{N,\Lambda_0}
-\int_0^{\Lambda_0}
\partial_s\mathcal R_{N,s}\,ds
\right].}
\tag{34}
\]

The bracket is exactly \(\mathcal R_{N,0}=I_N-G_0\). No asymptotic is used in (33)–(34). The physical source, filter average, scalar pole boundary, SU subtraction, and all four external integrations remain in the definitions.

The strength path and Cauchy torus are compact and holomorphic, so (33)–(34) hold coefficientwise in the **original** lattice. If \(h_{N,\Lambda}(a)\) and \(r_{N,\Lambda}(a)\) denote their Cauchy coefficients, then

\[
c_N^{\,1-\Phi_{\Lambda_0}}(a)
=
g(a)-h_{N,\Lambda_0}(a)
-\int_0^{\Lambda_0}\partial_s r_{N,s}(a)\,ds.
\tag{35}
\]

Thus the complete explicit filtered main branch has a coherent negative counterpart inside the exact complement. The unknown return integral can still contribute at the same or a larger rate; (35) does not declare that the actual complement is asymptotic to \(-h_{N,\Lambda_0}\).

Define the complete remainder-strength coefficient current

\[
c_N^{\rm ret}(a)=
r_{N,\Lambda_0}(a)
-\int_0^{\Lambda_0}\partial_s r_{N,s}(a)\,ds
=c_N(a)-g(a).
\tag{36}
\]

Equations (30)–(31) and the triangle inequality imply

\[
\boxed{
s_\pm^{\rm ret}(\alpha)=s_\pm(\alpha)}
\tag{37}
\]

for the original local windows. The same equality holds for every fixed-strength four-charge Gaussian rate, using the weighted \(\ell^2\) triangle inequality and (31). For example, the difference between the two window sums is bounded by the subquadratic \(g\)-sum, and
\(1+A\le(1+B)(1+G)\), in both directions, makes their normalized logarithms differ by \(o(1)\).

This is an additive transfer to a complete actual current. No claim is made that multiplication by an unspecified zero-rate generating function preserves local entropy.

## Remaining continuation problem

The large-strength theorem evaluates \(\mathcal H_{N,\Lambda}\) and proves a small relative return on its stated strong domain. Equations (17), (22), and (24) show why that information cannot simply be propagated to the unfiltered coefficient endpoint:

* The charge-carrying saddle cannot stay on the same small-transverse family down to zero.
* The complete Fourier-Gaussian cycle needs a growing sequence of mode changes; the benign limiting candidate density does not control their return current.
* The explicit branch has genuine off-axis singularities that finite-rank entire continuation cancels with the return.
* At zero strength the explicit branch itself has only zero-rate original coefficients. The complete remainder current (36), not a continued local action, carries the original entropy test.

The preserved endpoint is therefore (36)–(37). A solution by strength continuation must bound or evaluate that signed current, including its auxiliary cycle changes and the external coefficient period. Neither a fixed-charge saddle value nor the absence of a positive-axis algebraic pole does so. The exact original complement remains retained throughout.
