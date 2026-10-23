# Augmented hook arm reduction

Date: 2026-10-23. Batch 36. The complete degree-two derivative vector for \((a,2,1)\) has an exact symbolic description with arm length \(a\) left arbitrary. After a positive factorial factor is removed, the vector is an exponential-polynomial sequence in the arm length, with three exponential modes and cubic polynomial coefficients. This gives a bounded generating-function or matching target for the whole family. It does not prove a uniform positive cone.

## Normalization

Let
\[
V_{a,2,1}
=\partial_{p_1}^{a+1}\mathsf H_{(a,2,1)}
=A_{a,2,1}s_{(2)}+B_{a,2,1}s_{(1,1)},
\qquad a\geq3.
\]
The same notation \(V\) will denote its two-component coefficient vector. Put
\[
t=h^a,\qquad L=1-h,\qquad c=1+h,\qquad
\Gamma_a=\frac{[a-1]_h!}{c},\qquad F_a=[a-2]_h!.
\]
The [symbolic script](ward_native_augmented_hook_symbolic_36.py) derives the normalized vector
\[
\widehat V_a=\frac{V_{a,2,1}}{F_a}
\tag{1}
\]
using the hook recurrences only. Its [exact rational output](ward_native_augmented_hook_symbolic_36.txt) treats \(a,h,t\) as independent symbols until \(t=h^a\) is substituted.

The output has the form
\[
\boxed{
\widehat V_a(h,u)
=\frac{\displaystyle\sum_{j=0}^2h^{ja}
\sum_{k=0}^3a^k\,\mathbf N_{jk}(h,u)}
{6h(1-h)^5(1+h)},
}
\tag{2}
\]
with explicit two-component polynomials \(\mathbf N_{jk}\). Both entries have degree at most four in \(u\). A change of overall numerator sign converts the script's denominator \((h-1)^5\) to the convention in (2). The difference of the two entries satisfies the stronger denominator bound
\[
\widehat B_a-h\widehat A_a
=\frac{\displaystyle\sum_{j=0}^2h^{ja}
\sum_{k=0}^2a^k\,M_{jk}(h,u)}
{2h(1-h)^3}.
\tag{3}
\]
The large numerators are kept in the machine-readable output rather than copied here; the following recurrence specification defines the same vector compactly.

## Exact recurrence specification

Let \(\alpha_a,\beta_a\) denote the cubic polynomials of the two-leg hook:
\[
V_{(a,1,1)}=\Gamma_a(\alpha_a,\beta_a),\qquad
\beta_a=h\alpha_a+cw_a,
\]
\[
w_a=a+(a-h[a]_h)u+([a]_h-at)u^2-at u^3.
\tag{4}
\]
Their explicit coefficients and rational formulas are in [the two-leg initial note](ward-native-second-thermal-two-leg-initial-34.md) and [the terminal note](ward-native-second-thermal-two-leg-tail-34.md). In the formulas below, \(\alpha_{a+1},\beta_{a+1}\) use \(a+1\) and \(ht\) in place of \(a,t\).

Define the three integer polynomials in \(a\)
\[
x=\binom{a+1}{3},\qquad y=\binom{a+1}{2},\qquad z=a+1,
\]
and the two product coefficients
\[
\begin{aligned}
G_A&=(1+u+u^2)\bigl((1+u)x+c(1+u)y+cuz\bigr),\\
G_B&=(1+u+u^2)\bigl(h(1+u)x+c(1+u)y+cz\bigr).
\end{aligned}
\tag{5}
\]
Vertical Pieri for the three-leg hook gives
\[
\frac{V_{(a,1,1,1)}}{\Gamma_a}
=\frac{(1-tu^3)(G_A,G_B)
-(1-u^3)(\alpha_{a+1},\beta_{a+1})}{L}.
\tag{6}
\]
This follows directly from
\[
(1-h^au^3)\mathsf H_{(a)}\mathsf H_{(1^3)}
=(1-u^3)\mathsf H_{(a+1,1,1)}
+(1-h^a)\mathsf H_{(a,1,1,1)}.
\]
The factorials in the product derivative cancel to leave (5).

For the one-box rule from \((a,1,1)\), write
\[
\begin{aligned}
e_+&=\frac{(1-u)(1-tu^3/h)}
{(1-tu^3)(1-tu/h)},\\
e_\star&=\frac{(1-u^2)(1-t/h)}
{(1-tu/h)(1-hu^2)},\\
e_-&=\frac{L(1-tu^2)}
{(1-hu^2)(1-tu^3)}.
\end{aligned}
\tag{7}
\]
Then the augmented-hook bridge gives
\[
\begin{aligned}
\frac{e_\star V_{a,2,1}}{\Gamma_a}
={}&(\alpha_a+\beta_a)(1,1)+(a+1)(\alpha_a,\beta_a)\\
&-e_+[a]_h(\alpha_{a+1},\beta_{a+1})
-e_-\frac{V_{(a,1,1,1)}}{\Gamma_a}.
\end{aligned}
\tag{8}
\]
Finally,
\[
\frac{\Gamma_a}{F_a}=\frac{[a-1]_h}{c}
=\frac{1-t/h}{Lc}
\]
converts (8) to (1). Equations (4)--(8) are the compact exact specification used by the script. Rational cancellation gives precisely the denominator and degree bounds in (2)--(3). No arm lengths are sampled.

## Arm recurrence

Let \(E\) shift the arm index, \(E f_a=f_{a+1}\), while \(h,u\) stay fixed. Equation (2) immediately implies
\[
\boxed{
(E-1)^4(E-h)^4(E-h^2)^4\,\widehat V_a=0.
}
\tag{9}
\]
Indeed, \((E-h^j)^4\) annihilates any sequence \(a^k h^{ja}\) with \(0\leq k\leq3\). Thus the arm generating function
\[
\widehat{\mathcal V}(z)=\sum_{a\geq3}\widehat V_a z^{a-3}
\]
is rational, with its arm denominator dividing
\[
\boxed{(1-z)^4(1-hz)^4(1-h^2z)^4.}
\tag{10}
\]
The fixed \(h\)-denominator in (2) is separate. Equations (9)--(10) apply to the normalized sequence, not to the original vector with its changing factorial factor.

For \(a\geq4\), the alternative factor
\[
G_a=\frac{F_a}{1+h}=\prod_{j=3}^{a-2}[j]_h
\]
is a positive polynomial. Multiplying (2) by \(1+h\) gives \(V_{a,2,1}/G_a\) with denominator only \(6h(1-h)^5\). Once \(t=h^a\) is substituted, this normalized vector is polynomial: the original vector is polynomial, and \(G_a\) is coprime to \(h(1-h)\), so all apparent poles in that expression cancel. This observation does not establish coefficientwise positivity after division by \(G_a\).

## Exact arm-generating function

The alternative normalization can be summed exactly without evaluating any individual arm lengths. Define
\[
\mathcal A(z)=\sum_{a\ge4}\frac{A_{a,2,1}}{G_a}z^{a-4},
\qquad
\mathcal B(z)=\sum_{a\ge4}\frac{B_{a,2,1}}{G_a}z^{a-4}.
\]
The exact symbolic summation gives
\[
\boxed{
\mathcal A(z)=\frac{N_A(h,u,z)}{(1-z)^4(1-hz)^4(1-h^2z)^4},
\qquad
\mathcal B(z)=\frac{N_B(h,u,z)}{(1-z)^4(1-hz)^4(1-h^2z)^4}.
}
\tag{11}
\]
The apparent fixed \(h\)-denominator has canceled completely. The two full numerators are stored in [the exact arm artifact](ward_native_augmented_hook_arm_36.json), generated by [the summation script](ward_native_augmented_hook_arm_36.py). Each has degrees \((17,4,11)\) in \((h,u,z)\), respectively, and 668 nonzero monomials, of which 334 have negative coefficients. Thus (11) is not already a positive numerator certificate.

For the derivation, expand the uniform numerator as a finite sum of terms \(a^kt^j\) with coefficients rational in \(h,u\). Its support has \(0\le k\le3\), \(0\le j\le2\). Each term is summed using the exact identity
\[
\sum_{a\ge4}a^k h^{ja}z^{a-4}
=h^{4j}\left.\left(x\frac{d}{dx}+4\right)^k\frac1{1-x}\right|_{x=h^jz}.
\tag{12}
\]
Collecting these rational functions and canceling common factors proves (11). The script performs this symbolic identity, not a truncated expansion or a sample of arm values. Its successful execution produced the full artifact; no additional arm or coefficient scan was run.

## Remaining positive-cone requirement

The exact \((3,2,1)\) matching is already complete in [the staircase note](ward-native-staircase-endpoint-cone-36.md). The family-level question is to express \(\widehat{\mathcal V}(z)\), or its alternative normalization, as
\[
\mathcal C(z)(1,1)+\mathcal R(z)(1,h)+\mathcal S(z)(u,1)
\]
with coefficientwise nonnegative arm and geometric expansions. Such an identity would give positive endpoint cones uniformly after restoring the positive factorial factor. The positive geometric arm denominators in (10)--(11) alone do not supply that identity, because the exact numerators still carry signed cancellations.

Equivalently, one can seek uniform weighted Hall inequalities for the complete polynomial multiplicities derived from (8). The isolated successful matching does not prove these inequalities for arbitrary \(a\), and (8) still contains subtractions. The present result is an exact bounded algebraic reduction and a uniform arm recurrence, not an unbounded-arm positivity theorem.
