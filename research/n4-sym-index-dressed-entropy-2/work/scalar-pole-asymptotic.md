# Complete scalar-pole amplitude on a physical phase band

Date: 2026-10-28. Thirteenth analytic batch, after commit `5ef911a`. Status: an evaluated complete signed scalar-pole family, an exponentially small whole outer current on a fixed four-dimensional phase band, and a subgravity original coefficient/Gaussian contribution of that entire band. The scalar-packet rate on the complementary phases remains unresolved. The unit entry and twelfth continuation were reread. No numerical scan, independent review, new source cutoff, shared-report edit, or commit was performed. One exact rational calculation checked the fixed margins.

## Result

The complete scalar determinant-pole packet now has a nonzero evaluated signed amplitude on a physical conjugate-flavor family. A separate whole-cycle estimate controls a fixed open physical phase band, including points with \(\operatorname{Re}f_1>1\). Both results retain every repeated scalar pole, gauge configuration, derivative mode, and the original SU factor.

Keep

\[
n=N^2,\qquad b=\frac{544}{3375},\qquad
\alpha_\star=(1,b,b,0),\qquad
S_\star=\frac{8\pi\sqrt2}{75},
\qquad r_N=e^{-1/\log(N+e)}.
\tag{1}
\]

On the actual physical torus

\[
|x|=r_N,\qquad |u|=|v|=|p|=t=\frac14,
\qquad q=xuv/p,
\tag{2}
\]

define the fixed phase band

\[
\boxed{
\mathcal P=
\left\{\operatorname{dist}(\arg x,2\pi\mathbb Z)\le\frac1{2000},
\quad
\operatorname{dist}(\arg u+\arg v,2\pi\mathbb Z)\le\frac1{2000}
\right\}.}
\tag{3}
\]

The relative flavor phase and the entire \(p\) phase are unrestricted. This is a fixed positive-volume region in the original four-dimensional phase torus.

Write the established complete current identity as

\[
I_N=S_N^{\rm sc}+O_N.
\tag{4}
\]

The new outer estimate on the entire band is

\[
\boxed{
\sup_{X\in\mathcal P}|O_N(X)|
\le C(\sqrt2\,r_N)^{-n}.}
\tag{5}
\]

It controls the full auxiliary circle and complete gauge integral, before taking a physical coefficient. The original unit-arc Haar bound then proves

\[
\boxed{
\limsup_N\frac1n\log
\sup_{X\in\mathcal P}|S_N^{\rm sc}(X)|
\le\frac1{750}.}
\tag{6}
\]

Let \(s_N^{\mathcal P}\) be the actual four-charge Cauchy contribution of the complete scalar packet over (3), on the single torus (2). Its complete original norm satisfies

\[
\boxed{
\limsup_N\frac1n\log
(1+\|s_N^{\mathcal P}\|_{\kappa,\alpha_\star})
<S_\star-\frac1{40},
\qquad\kappa\ge4096.}
\tag{7}
\]

The same local-window upper gap holds through all integer ranks. The remaining scalar packet on \(\mathbb T^4\setminus\mathcal P\) therefore preserves the original equality test above that error ceiling. Its signed rate is not evaluated.

There is also an actual nonzero raw amplitude. The [reflected-source companion](scalar-pole-resolvent.md) proves, uniformly for \(0<t\le1/4\) and every \(\vartheta\), on

\[
x=r_N>0,\qquad u=t e^{i\vartheta},\qquad
v=t e^{-i\vartheta},\qquad p=t,\qquad q=r_Nt,
\]

that

\[
\boxed{
\frac{S_N^{\rm sc}}{I_N}
=1+O((2r_N)^{-n}),\qquad
1\le I_N\le[(r_N;r_N)_\infty(t;t)_\infty]^{-1}.}
\tag{8}
\]

Thus the entire scalar packet is eventually nonzero there and has exact signed raw pressure zero. Equation (8) is a physical family, not a four-charge localized lower bound. Equation (7) is the separate original coefficient estimate.

## Complete reflected source

Use the original full modes

\[
f_m=x^m+g_m,
\qquad
g_m=(1-x^m)h_m,
\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\]
\[
A=p+q-pq,\qquad L=(1-p)(1-q)f,
\qquad E=\operatorname{PE}[-f]=(1-x)e^{-\sum_mg_m/m}.
\tag{9}
\]

The scalar-pole construction of [singlet-boundary-asymptotic.md](singlet-boundary-asymptotic.md) freezes the derivative-bearing source \(Af\), while its auxiliary \(\lambda\) marks only the finite alphabet \(L\). Let \(W=U\otimes U^{-1}\), and let \(R_N(\lambda;U,X)=\operatorname{PE}[\lambda L\,W]\) denote its exact finite determinant ratio. The outer current can be taken on any auxiliary circle separating the scalar poles from the transverse ones:

\[
O_N(X)
=\frac{E}{2\pi i}\oint_{|\lambda|=\rho}
\frac{d\lambda}{\lambda-1}
\int_{U(N)}\operatorname{PE}[Af\,W]
R_N(\lambda;U,X)\,dU.
\tag{10}
\]

For \(r_N\) sufficiently close to one, \(\rho=\sqrt2\) is legal on the whole torus (2). It gives exactly the same outer current as the previously used radius two: the annulus between those circles contains no kernel or determinant pole.

Invert only the scalar determinant in its actual convergent chamber. Since the adjoint eigenvalue multiset is reciprocal and has determinant one,

\[
\operatorname{PE}[Af\,W]R_N(\lambda;U,X)
=(-\lambda x)^{-n}
\exp\left[\sum_{m\ge1}\frac{F_m^{\rm out}(\lambda;X)}m
|\operatorname{Tr}U^m|^2\right],
\]
\[
\boxed{
F_m^{\rm out}
=(\lambda x)^{-m}+A_mf_m
+\lambda^m(L_m-x^m).}
\tag{11}
\]

All three terms are combined before the estimate. The source in (11) is the complete reflected gauge source, not an isolated scalar residue or an approximation of the derivative background.

## Boundary comparison for every transverse phase in the band

Write

\[
x=r e^{i\theta},\qquad
u=t e^{ia},\qquad v=t e^{ib},\qquad p=t e^{ic},
\qquad \eta=\arg(uv/t^2),
\]

choosing \(|\theta|,|\eta|\le1/2000\). Compare the physical source with the scalar-boundary tuple

\[
X^0=(1,u,\overline u,p),\qquad q^0=\overline p.
\tag{12}
\]

This tuple is used only to compare the mode coefficients. No index integral is evaluated at its scalar boundary. Its full letter is \(f_m^0=1\), and

\[
A_m^0=2s\cos(mc)-s^2\in[-2s-s^2,2s-s^2],
\qquad s=t^m.
\]

Consequently the boundary reflected source on \(|\lambda|=\rho=\sqrt2\) is

\[
F_m^0(\lambda)=\lambda^{-m}+(1-\lambda^m)A_m^0,
\]
\[
\sup_{|\lambda|=\rho}\operatorname{Re}F_m^0
=A_m^0+|\rho^{-m}-\rho^m A_m^0|.
\tag{13}
\]

For \(A_m^0\ge0\), the physical bound
\(A_m^0\rho^{2m}\le1\) shows that (13) is at most \(\rho^{-m}\). For the negative endpoint, it is at most

\[
\rho^{-m}+(\rho^m-1)(2t^m+t^{2m}).
\tag{14}
\]

At \(m=1\), this is bounded by
\((17\sqrt2-9)/16<19/20\).
For \(m\ge2\), it is at most

\[
\frac12+\frac{33}{16}(\sqrt2/4)^2
=\frac{97}{128}<\frac{19}{20}.
\]

Thus the entire reference family obeys

\[
\boxed{
\operatorname{Re}F_m^0(\lambda)<\frac{19}{20}
\quad\text{for every }m,\ |\lambda|=\sqrt2,\ a,c.}
\tag{15}
\]

The same physical phases are used throughout. No independent physical phase is selected for each mode.

## Uniform completion to the actual strict torus

Put

\[
\epsilon_x=(1-r)+|\theta|,
\qquad \epsilon=(1-r)+|\theta|+|\eta|.
\]

For the \(m\)-th mode, let \(a_m=x^m\), while \(u_m,v_m,p_m,q_m\) denote the corresponding physical powers. Then

\[
|a_m-1|\le m\epsilon_x,
\qquad
|q_m-(q^0)^m|\le ms\epsilon,
\]
\[
|A_m-A_m^0|\le\frac54ms\epsilon,
\qquad
|f_m-1|\le\frac{25}{9}m\epsilon_x.
\tag{16}
\]

The last bound uses the complete quotient, whose modulus is at most \(25/9\) at \(t=1/4\). There is a useful exact finite-letter cancellation:

\[
L_m-a_m
=-A_m+(a_m-1)(-u_m-v_m+u_mv_m).
\tag{17}
\]

Combining (11), (16), and (17) gives the full-mode perturbation estimate

\[
|F_m^{\rm out}-F_m^0|
\le m\epsilon\left[
(\rho r)^{-m}+\frac{15}{2}t^m
+\frac72(\rho t)^m\right].
\tag{18}
\]

For \(r\ge999/1000\), use
\((\rho r)^{-1}<4/5\), \(\rho t<3/8\),
\(m(4/5)^m\le4\), \(mt^m\le1/4\), and
\(m(\rho t)^m\le3/8\). Then

\[
|F_m^{\rm out}-F_m^0|
\le\frac{115}{16}\epsilon.
\]

On the whole band (3), \(\epsilon\le1/500\) for every sufficiently large rank. Equations (15) and (18) therefore prove

\[
\boxed{
\operatorname{Re}F_m^{\rm out}
\le\frac{19}{20}+\frac{23}{1600}
=\frac{1543}{1600}<\frac{39}{40},
\qquad m\ge1.}
\tag{19}
\]

There is also a common geometric envelope. The inverse scalar term is bounded by \((3/4)^m\); \(|A_mf_m|\le(9/4)t^m+48t^{2m}\); and
\(|L_m-x^m|\le6t^m+3t^{2m}\). Hence one may use

\[
\boxed{|F_m^{\rm out}|\le61(3/4)^m.}
\tag{20}
\]

The finite-rank Schur comparison now applies to
\(v_m=[\operatorname{Re}F_m^{\rm out}]_+\):

\[
\int_{U(N)}
\left|\exp\left[\sum_mF_m^{\rm out}|\operatorname{Tr}U^m|^2/m\right]\right|dU
\le\prod_m(1-v_m)^{-1}\le C_0.
\tag{21}
\]

Both the positive margin and the complete mode sum are uniform. The original \(E=(1-x)e^{-G}\) is bounded on (2), and the endpoint kernel in (10) has fixed cost \(\rho/(\rho-1)\). Equations (11) and (21) prove (5).

This is a signed-source improvement over estimating the frozen background and finite numerator factors separately. Their exact combination has a stable reflected real part on the entire auxiliary circle. Every gauge point and every auxiliary angle is included in the completed bound.

## Complete scalar-packet phase contribution

For the original index on the same physical unit arc, the exact mode factorization gives

\[
[\operatorname{Re}(f_m-1)]_+
\le |1-x^m|\,|h_m|,
\qquad |h_m|\le8t^m.
\]

If \(r=e^{-\delta}\), then
\(|1-x^m|\le m(\delta+|\theta|)\). Therefore

\[
\sum_{m\ge1}\frac{[\operatorname{Re}(f_m-1)]_+}{m}
\le\frac83(\delta+|\theta|).
\tag{22}
\]

The complete smoothed Haar estimate at the slow scalar radius has an \(o(n)\) error, uniformly in all four physical phases. On (3), it gives

\[
\log|I_N(X)|\le n/750+o(n).
\tag{23}
\]

This is the already available full-index unit-arc mechanism; the new comparison (5) makes it applicable to the complete scalar-pole packet on this assigned phase band. Equations (4), (5), and (23) prove (6).

Define the actual phase contribution by

\[
s_N^{\mathcal P}(a)
=r_N^{-a_1}t^{-H(a)}
\int_{\mathcal P}e^{-ia\cdot\theta}
S_N^{\rm sc}(X(\theta))\,
\frac{d^4\theta}{(2\pi)^4}.
\tag{24}
\]

It includes the entire scalar-pole and gauge integrations before physical coefficient extraction. Its Cauchy estimate holds for every original integer charge, so square completion in the full Gaussian norm gives

\[
\limsup_N\frac1n\log
(1+\|s_N^{\mathcal P}\|_{\kappa,\alpha_\star})
\le\frac1{750}+H(\alpha_\star)\log4
+\frac{3\log^24}{4\kappa}.
\tag{25}
\]

Use the saved strict allowance
\(S_\star-H(\alpha_\star)\log4>27/1000\)
and \(\log^24<2\). For \(\kappa\ge4096\),

\[
\frac{27}{1000}-\frac1{750}-\frac3{8192}
>\frac1{40}.
\tag{26}
\]

This proves (7), including every original charge tail. The local-window statement follows from the same Cauchy bound, with the all-rank limit before the shrinking window.

The global outer coefficient array from the preceding batch is still negligible and exactly absent from sufficiently small target windows. Thus the exact decomposition

\[
c_N=s_N^{\mathcal P}
+s_N^{\mathbb T^4\setminus\mathcal P}+o_N
\tag{27}
\]

transfers the original equality test to the single complementary scalar-packet phase current above the error ceiling \(S_\star-1/40\). No cancellation between a selected scalar pole and an omitted transverse pole is assumed in this transfer.

## An unstable physical point lies inside the controlled band

The band is not restricted to \(\operatorname{Re}f_m\le1\). At the scalar boundary, take

\[
x=e^{i\theta},\qquad
u=v=-\frac14e^{-i\theta},\qquad p=\frac14,
\qquad q=\frac14e^{-i\theta}.
\tag{28}
\]

Physical balance holds exactly. Direct rational simplification, with \(c=\cos\theta\), gives

\[
\boxed{
\operatorname{Re}(f_1-1)
=\frac{5(1-c)(8c-1)}{3(17-8c)}>0
\quad\text{when }1/8<c<1.}
\tag{29}
\]

Choose any fixed \(0<\theta<1/4000\). Then both phase constraints in (3) are strict. Moving to \(x=r_Ne^{i\theta}\), and changing the dependent fugacity to \(q=r_Ne^{-i\theta}/4\), preserves (29)'s strict sign for all sufficiently large ranks. Continuity gives an open unstable physical subset inside the assigned band. The estimate of its complete scalar packet comes from the full reflected-source combination, not from deleting an unstable mode.

## Nonzero complete family

The [companion proof](scalar-pole-resolvent.md) evaluates (8) on its whole physical family. There the exact physical modes obey \(0<f_m<1\). Jensen's inequality for the full normalized unitary integral gives \(I_N\ge1\), while the complete finite-rank Schur bound gives the upper product in (8), whose logarithm is \(O(\log N)\) at the slow scalar radius.

On the entire outer circle of radius two, the combined reflected source has \(\operatorname{Re}F_m^{\rm out}\le7/8\), with a summable all-mode envelope. It yields

\[
|O_N|\le2e^{336}(2r_N)^{-n}.
\]

Subtracting this entire outer current proves the relative amplitude (8), eventual nonvanishing, and

\[
\boxed{
\lim_N\frac1n\log|S_N^{\rm sc}|=0}
\tag{30}
\]

through every integer rank, uniformly over the conjugate-flavor circle. This is an actual signed rate of the full scalar packet. It is not assigned to its separate repeated residues, nor promoted to a four-charge lower bound.

## Exact interface with a neutral gauge weight

The phase-band proof permits any physical-independent gauge multiplier
\(\chi_N(U)\) with \(|\chi_N|\le1\) that is invariant under common gauge rotation. Such a multiplier preserves the normalized SU-to-U interface and commutes with the exact frozen-source scalar-pole identity. The full reflected comparison (21) and the original Haar bound (22) are unchanged after its insertion. Consequently (5)–(7) hold for the entire \(\chi_N\)-weighted scalar packet on the same band.

For the unmasked neutral-insertion band, its multiplier is nonnegative and at most one. The old global outer-support argument also survives that insertion, since the multiplier adds no physical charge. Thus its complete coefficient array has the same exact local scalar-packet representation, and the new phase band can be removed on the single torus (2) with the explicit error (7).

This is an alternative complete coefficient carrier for the neutral band. The external unstable-phase mask in [neutral-band-pressure.md](neutral-band-pressure.md) lives on a different torus. It is not intersected with (3), and no radius change of either restricted phase patch is made. Moving the whole unmasked coefficient array is legitimate; combining the two separate phase exclusions would require its own complete transport and overlap current.

## Completed scalar convolution

The separate [coefficient-completion route](scalar-pole-completion.md) retains the transverse extraction before resolving any scalar pole. For charge \((A,B,C,D)\), put
\(H=B+C+D\) and \(M=H+\min(B,C)\). The complete regular source polynomial is

\[
P_{N;B,C,D}(U;x)
=[u^Bv^Cp^D]
\exp\left[\sum_{m\ge1}\frac{g_m}{m}
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)\right],
\qquad \deg_xP_{N;B,C,D}\le M.
\tag{31}
\]

The sharp degree follows from two additive source inequalities, and the companion identifies its complete extremal representation. Writing
\((1-x)P=\sum_{j=0}^{M+1}Q_j(U)x^j\), the entire scalar-packet coefficient in the range \(H<n\) is

\[
\boxed{
s_N^{\rm sc}(A,B,C,D)
=\int_{U(N)}\sum_{j=0}^{M+1}
Q_j(U)h_{A-j}[U\otimes U^{-1}]\,dU.}
\tag{32}
\]

This is a finite signed sum after every transverse source mode has been completed. At the central target, all its scalar indices remain macroscopic:
\(A-j\ge(581/1125+o(1))n\).
The top polynomial layer is a nonzero negative invariant multiplicity on the equal-transverse-charge line, but its complete lower-degree complement has no evaluated rate. No separate positive estimate of those layers is used in (6) or (7).

Thus (32) is a supporting exact interface, not another pressure theorem. It locates the missing coefficient correlation inside the full scalar packet and records why its extremal representation alone cannot supply an original lower bound.

## Remaining signed rate

The full scalar-pole family in (8) has been evaluated with an exponentially small complete complement. The fixed four-dimensional band (3) has a new original scalar-packet coefficient/Gaussian gap, including explicit unstable physical points and bounded neutral gauge weights. The complementary scalar-packet phase integral remains exact and unestimated.

The complete endpoint ceiling below \(81/100\) has not improved, and no original small-target lower rate or entropy equality is established. The remaining problem is the signed scalar packet outside (3), with the full transverse and gauge correlations intact.
