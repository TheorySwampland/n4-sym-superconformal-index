# A forced coarse inverse in the logarithmic flux domain

Date: 2026-10-25. The exact-contour weak-kernel argument also gives an explicit inverse of the forced, straightened coarse operator. For piecewise Hölder forcing, the solution has bounded physical relative strain, but its derivative generally has a logarithmic modulus at a seam. Thus ordinary global \(C^{1,\alpha}\) is the wrong displacement space for a nonlinear argument.

The inverse is constructed from the same small complete-source resolvent and the same finite seam matrix as in [coarse flux injectivity](finite-beta-coarse-flux-boundary-injectivity-39.md). This is a quantitative range theorem on the real circle, with a physical-contour consequence for forcings that admit controlled piecewise analytic continuation. It does not yet give a rank-uniform discrete strain inverse for arbitrary particle residuals or prove closure of a nonlinear iteration. The new deductions await separate independent review.

## Operator and forcing space

Keep \(M\ge8\), the original regulator, and all source modes. Use the notation

\[
\mathcal T_0=-4\pi^2|D|,
\qquad \mathcal E=\mathcal E_d,
\qquad e_M=\|\mathcal E\|_{2\to2}<3/8,
\qquad \kappa_M=e_M/(4\pi^2)<1/100.
\tag{1}
\]

The exact straightened density is

\[
\rho(x)=1+b(x)-\frac{i}{\pi M}\mathfrak a(x)
\log|2\sin\pi Mx|,
\tag{2}
\]

with \(\mathfrak a(z_j)=a_*\), \(z_j=j/M\), and the bounds from the preceding note. In particular \(\rho\) has no zero on the real circle. For example, \(\rho_{\rm bare}=1-i\log|2\sin\pi Mx|/(\pi M)\) has modulus at least one, and the correction in (2), relative to this bare density, is bounded by a fixed multiple of \(K_M\). Its modulus is therefore bounded below uniformly for the stated stages.

Fix \(0<\alpha<1\). Let \(Y_{M,\alpha}\) consist of functions that extend to \(C^\alpha\) separately on each closed interval \([z_j,z_{j+1}]\), with potentially different one-sided values at a seam. Its norm is the maximum of those finitely many Hölder norms. Impose the physical mass compatibility

\[
\int_0^1\rho(x)f(x)\,dx=0.
\tag{3}
\]

The pairing is bilinear. The straightened density is complex and does not define a positive mass measure on this real contour.

For a mean-zero flux \(q\), let \(\mathcal T_{\rm reg}q\) be the ordinary part of \((\mathcal T_0+\mathcal E)q\) after its explicitly identified seam deltas are removed. The physical coarse operator on the trace-zero section is

\[
\mathcal L(q/\rho)=\mathcal T_{\rm reg}q,
\qquad \int_0^1q\,dx=0.
\tag{4}
\]

Its domain requires the finite-part matching

\[
q-U_j\rho\longrightarrow0
\quad\text{at }z_j,
\tag{5}
\]

where \(U_j\) is the corresponding limiting displacement. The [weak Green theorem](finite-beta-coarse-weak-green-injectivity-39.md) showed why (5), rather than continuity alone, is the relevant weak-kernel domain.

## Explicit forced resolvent

Write \(P_0\) for projection to zero Lebesgue mean and define

\[
\mathcal R=(I+\mathcal T_0^{-1}P_0\mathcal E)^{-1},
\qquad
q_0[U]=-
\frac{i a_*}{\pi M}\sum_j U_jL_j,
\qquad
L_j(x)=\log|2\sin\pi(x-z_j)|.
\tag{6}
\]

The inverse \(\mathcal R\) is the convergent \(L^2\) Neumann resolvent. Define the particular flux

\[
q_f=\mathcal R\mathcal T_0^{-1}P_0f.
\tag{7}
\]

It has zero mean and a continuous representative. Indeed,

\[
q_f=\mathcal T_0^{-1}P_0(f-\mathcal E q_f),
\qquad
\|q_f\|_2\le
\frac{\|f\|_2}{4\pi^2(1-\kappa_M)},
\qquad
\|q_f\|_\infty\le
\frac{\|f\|_2}{4\pi\sqrt3(1-\kappa_M)}.
\tag{8}
\]

Let

\[
A_M=a_*(I+iB_M)+e_*I-\mathcal R_M
\tag{9}
\]

be the complete-source seam matrix of the flux note, whose inverse has Euclidean norm below \(1.02\). Set

\[
\boxed{
U=A_M^{-1}\bigl(q_f(z_j)\bigr)_{j=0}^{M-1},
\qquad
q=\mathcal R q_0[U]+q_f,
\qquad
u=q/\rho.
}
\tag{10}
\]

The sign in (10) follows by writing the finite-part mismatch as
\(-A_MU+(q_f(z_j))_j\). Hence (5) holds exactly. Projecting the ordinary flux equation shows that

\[
\mathcal T_{\rm reg}q=f+c
\tag{11}
\]

for some scalar constant \(c\). The explicit seam deltas have the prescribed logarithmic coefficients, so no further supported distribution is present.

To determine \(c\), apply the regularized Green identity to \(q\) and \(\rho\). Their finite-part mismatches vanish, \(\int q=0\), and translation gives \(\mathcal T_{\rm reg}\rho=2\pi i\). Consequently

\[
\int\rho\,\mathcal T_{\rm reg}q
=\int q\,\mathcal T_{\rm reg}\rho=0.
\]

Since \(\int\rho=1\), (3) and (11) give \(c=0\). Thus (10) solves the full forced equation, including its previously separate mean compatibility. Uniqueness follows from the weak injectivity theorem, or directly from the same seam matrix and Neumann resolvent.

## Quantitative flux bound

The constants that were important for the homogeneous problem also control this particular solution:

\[
\|U\|_2\le
\frac{1.02\sqrt M}{4\pi\sqrt3(1-\kappa_M)}\|f\|_2,
\qquad
\|q_0[U]\|_2\le\frac{|a_*|}{2\sqrt{3M}}\|U\|_2.
\tag{12}
\]

The sampling factor \(\sqrt M\) again cancels the factor \(M^{-1/2}\) in the logarithmic flux. Therefore

\[
\boxed{
\|q\|_2
\le
\frac1{1-\kappa_M}
\left[
\frac{1.02|a_*|}{24\pi(1-\kappa_M)}
+\frac1{4\pi^2}
\right]\|f\|_2
<0.05\,\|f\|_2.
}
\tag{13}
\]

This is a uniform straightened-flux bound for every \(M\ge8\) and the original regulator family. It is not automatically a bound in the positive mass norm of the curved physical contour; arbitrary \(L^2\) forcing cannot be analytically deformed and a contour norm is not preserved by that operation.

## Logarithmic flux derivative and strain

Put \(r=q-q_0[U]\). Equations (6)–(10) imply

\[
r=\mathcal T_0^{-1}P_0(f-\mathcal E q),
\qquad
r'=\frac1{2\pi}\mathsf H(f-\mathcal E q).
\tag{14}
\]

The source maps \(L^2\) into piecewise analytic functions, with a finite \(Y_{M,\alpha}\) operator norm. Its only jumps come from the affine sawtooth \(d\). Thus, for \(h=f-\mathcal E q\),

\[
\|h\|_{Y_{M,\alpha}}
\le C_{M,\alpha}\|f\|_{Y_{M,\alpha}}.
\tag{15}
\]

Let \([h]_j=h(z_j+)-h(z_j-)\), and let
\(B_j(x)=\{x-z_j\}-1/2\). Then
\(h+\sum_j[h]_jB_j\) is a globally \(C^\alpha\) function. Since \(\mathsf HB_j=-L_j/\pi\), (14) gives

\[
\boxed{
r'(x)=\sum_j\kappa_j^{\rm jet}L_j(x)+v(x),
\qquad
\kappa_j^{\rm jet}=\frac{[h]_j}{2\pi^2},
\qquad v\in C^\alpha(\mathbb R/\mathbb Z),
}
\tag{16}
\]

with

\[
\|U\|_2+\|r\|_\infty
+\max_j|\kappa_j^{\rm jet}|+\|v\|_{C^\alpha}
\le C_{M,\alpha}\|f\|_{Y_{M,\alpha}}.
\tag{17}
\]

The standard real-circle Hölder estimate for \(\mathsf H\) can be checked directly here: subtract the value at the evaluation point in its odd kernel, bound the near part by the Hölder increment, and split the difference of two evaluations at their separation. No endpoint extension of an arbitrary density is invoked.

Near a seam, (16) gives

\[
r(x)-r(z_j)=O_{M,\alpha}
\bigl(\|f\|_{Y_{M,\alpha}}|x-z_j|
[1+|\log|x-z_j||]\bigr),
\tag{18}
\]

The logarithmic coefficient of \(q\) itself matches that of \(U_j\rho\), and (5) cancels their constant finite part. Analyticity of \(\mathfrak a,b\) and (16) consequently imply

\[
p_j:=q-U_j\rho
=O_{M,\alpha}(\|f\|_Y|x-z_j|(1+|\log|x-z_j||)),
\qquad
p_j'=O_{M,\alpha}(\|f\|_Y(1+|\log|x-z_j||)).
\tag{19}
\]

Meanwhile \(|\rho|\asymp_M1+|\log|x-z_j||\) and
\(|\rho'|\le C_M/|x-z_j|+C_M|\log|x-z_j||\).
Differentiating \(u-U_j=p_j/\rho\) now gives

\[
\boxed{
\|u\|_\infty+\|u'\|_{L^\infty(\cup_j(z_j,z_{j+1}))}
\le C_{M,\alpha}\|f\|_{Y_{M,\alpha}}.
}
\tag{20}
\]

The common limiting values at each seam make \(u\) globally Lipschitz on the real circle. In particular its relative pair strain, with every periodic image included, is bounded by the right side of (20).

Ordinary global \(C^{1,\alpha}\) does not follow. Already in the bare case with a smooth forcing, a nonzero regular flux derivative produces
\(u-U_j=D_j(x-z_j)/\rho(x)+\cdots\), whose derivative has a \(1/\log|x-z_j|\) term. A fixed positive Hölder exponent does not bound that modulus. The flux data in (16)–(17), rather than a Hölder norm of \(u'\), retain the actual endpoint structure.

## Physical contour and nonlinear scope

If \(f\) is piecewise holomorphic on a fixed family of domains containing both the original arcs and their straightened intervals, with controlled one-sided endpoint values and analytic norms, the same Cauchy construction can be reversed. The primitive of \(f-\mathcal E q\) and the Cauchy representation continue the solution through those domains; source integrals and the finite-part cancellation transfer exactly as in [Cauchy localization](finite-beta-weak-cauchy-localization-39.md). On a fixed, slightly smaller set of domains, the analogues of (16)–(20) hold with a finite constant depending on these continuation domains and the analytic forcing norm.

The exact coarse contour has a chord-arc bound. Integrating the bounded complex derivative along its shorter arcs therefore gives a physical relative-strain bound

\[
\sup_{z\ne w,\,n\in\mathbb Z}
\frac{|u(z)-u(w)|}{|z-w-n|}
\le C_{M,\alpha,\Omega}\|f\|_{\rm analytic,\Omega}.
\tag{21}
\]

This analytic-continuation hypothesis is substantive. Equation (13) alone does not yield (21) for an arbitrary mass-\(L^2\) force. Likewise (20) does not establish closure under the nonlinear particle remainder. In fact the [canonical logarithmic-force calculation](finite-beta-logarithmic-force-modulus-40.md) shows that even a smooth bare forcing can produce a quadratic response with a \(1/\log^2\) endpoint modulus, outside every positive Hölder class. The subsequent [mixed Dini space](finite-beta-seam-dini-forcing-space-40.md) and [continuum quadratic estimate](finite-beta-continuum-logarithmic-quadratic-40.md) close the straightened continuum problem in an enlarged graph space. A global discrete Newton theorem must still combine the [bulk two-scale inverse](finite-beta-bulk-schauder-strain-40.md) with a uniform actual-array counterpart of that mixed-norm inverse and nonlinear estimate. The new contribution here is the explicit forced coarse resolvent (10), its uniform straightened-flux bound (13), and its fixed-stage strain control (20) in a domain that records the endpoint logarithms.
