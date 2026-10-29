# Ordered native return and its correlated Laguerre norm

Date: 2026-10-28. Fifteenth analytic batch, starting at e8f2f40. Status: the attempted signed-rate improvement has not been achieved. A complete one-rank Laguerre reflection can be resummed before taking a norm, producing an exact correlated two-gauge Hille–Hardy kernel. The ensuing positive kernel comparison, even after optimizing every complex reflection parameter, returns the original unstable real activity. Its complete gauge-modulus envelope still has an above-target diffuse lower rate. **The exact correlated norm and the signed rate of \(U_N\) remain unevaluated.** New derivations await independent review.

The full [entry](../ENTRY.md) and [fifteenth coordination](fifteenth-coordination.md) were reread. The [fourteenth maximizing-root result](../work/renormalized-root-pressure.md), its scalar-first covariance, and its fixed-rank failure of absolute contact summation are inputs. They are not repeated as progress. The one-rank wall formula from [native-contact-operator.md](../work/native-contact-operator.md) is used algebraically, with a different reflection scale appropriate to the fifth-root source. No slow-regulator fixed-degree limit is imported. No child was delegated, old record edited, parameter scan performed, shared report modified, or commit made. The Markdown style skill remains in use.

## The unchanged current

Keep
\[
\zeta=e^{2\pi i/5},\qquad
\beta=\frac{\pi}{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad u=v=\zeta^2p,
\]
\[
x=\zeta e^{-\delta},\qquad q=e^{-\delta}p=xuv/p,
\qquad
\frac{\tau}{N^2}\le\delta\le\frac{2\tau}{N^2}.
\tag{1}
\]
All source modes remain
\[
f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,\qquad
1-h_m=\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\]
Write
\[
G=\sum_mg_m/m,\qquad
D_N=(x;x)_N/(1-x),\qquad
B_h=\prod_m(1-h_m)^{-1},\qquad A=e^{-G}B_h.
\]
The target is the same complete current
\[
U_N=I_N-A/D_N.
\tag{2}
\]
Its full source and original special-unitary factor are retained. Its coefficient-pressure preservation and normal-contour transfer are already established inputs, rather than estimates of its value.

For \(U\in U(N)\), put \(P_m=\operatorname{Tr}U^m\) and \(Q_m=|P_m|^2/m\). Reflect only the first source mode and leave the entire higher bath inside each rank wall. The normalized scalar pairing is
\[
d\mu_{N,x}(U)
=(x;x)_N e^{\sum_mx^mQ_m(U)}dU.
\tag{3}
\]
It is complex. No positive Hall–Littlewood metric is assigned to it.

## A convergent ordered one-rank reflection

Let \(g=g_1\). Choose a nonzero complex parameter \(b\) with
\(\operatorname{Re}b<1/2\), and set
\[
c=g/b,\qquad z=\frac{b}{b-1}.
\tag{4}
\]
Then \(|z|<1\). The ordinary Laguerre generating identity gives
\[
e^{gQ_1}
=\frac1{1-b}\sum_{k\ge0}z^kL_k(cQ_1).
\tag{5}
\]
Define the actual one-rank wall with the full higher source already present:
\[
\mathcal D_{N,k}(b)
=\int e^{\sum_{m\ge2}g_mQ_m(U)}
L_k(cQ_1(U))\,d\mu_{N,x}(U).
\tag{6}
\]
At every fixed \(N,\delta\), the whole series in (5) is uniformly summable on the compact gauge torus. A Laguerre generating-circle bound with radius \(|z|^{1/2}\) gives geometric summability times \(e^{C_bN^2}\). The higher physical series remains normally convergent. Hence
\[
e^GD_NI_N
=\frac1{1-b}\sum_{k\ge0}z^k\mathcal D_{N,k}(b).
\tag{7}
\]
The rank is fixed before this operation. There is no Gaussian-before-canonical or infinite-contact interchange in (7).

Let
\[
B_{\ge2}=\prod_{m\ge2}(1-h_m)^{-1},
\qquad
d=1-\frac{c}{1-x}=1-\frac{h_1}{b}.
\tag{8}
\]
If \(|zd|<1\), the scalar reference is completed by the exact geometric sum
\[
\frac1{1-b}\sum_{k\ge0}z^k B_{\ge2}d^k=B_h.
\]
Thus
\[
\boxed{
U_N=\frac{e^{-G}}{D_N(1-b)}
\sum_{k\ge0}z^k
\{\mathcal D_{N,k}(b)-B_{\ge2}d^k\}.
}
\tag{9}
\]
There is a simple legal choice on the entire maximizing interval:
\[
b=h_1/2,\qquad c=2(1-x),\qquad d=-1.
\tag{10}
\]
The inherited bound \(\operatorname{Re}h_1<3/4\) makes \(|z|<1\) uniformly for small inward \(\delta\), and \(|zd|=|z|<1\). The reference value is \(-1\) in this convention; the quarter-root reflection's \(3/4\) value would be incorrect here.

Equation (9) keeps all Laguerre degrees. It does not use a fixed-degree large-rank approximation. In particular, \(x^N\) still approaches \(\zeta^{N\bmod5}\) on (1), so the oscillatory finite-rank wall remains.

## Exact correlated degree norm

Choose
\[
|z|^2<\rho<\min\{1,|d|^{-2}\}.
\tag{11}
\]
The interval is nonempty whenever the reference sum in (9) is legal. Define
\[
\mathfrak N_N(\rho,b)
=\sum_{k\ge0}\rho^k
\left|\mathcal D_{N,k}(b)-B_{\ge2}d^k\right|^2.
\tag{12}
\]
The ordered series satisfies
\[
\boxed{
|U_N|^2
\le
\left|\frac{e^{-G}}{D_N(1-b)}\right|^2
\frac{\mathfrak N_N(\rho,b)}
{1-|z|^2/\rho}.
}
\tag{13}
\]
All factors outside the norm have zero added-one quadratic pressure for a fixed legal parameter choice on (1). Approaching the lower endpoint of (11) polynomially in \(N\) adds only logarithmic cost.

The reference vector has the explicit norm
\[
\sum_{k\ge0}\rho^k|B_{\ge2}d^k|^2
=\frac{|B_{\ge2}|^2}{1-\rho|d|^2}.
\tag{14}
\]
Consequently replacing (12) by
\[
\mathfrak N_N^0(\rho,b)
=\sum_{k\ge0}\rho^k|\mathcal D_{N,k}(b)|^2
\]
changes its square-root norm by at most the square root of (14). This comparison is made after the full degree sum. It neither drops a rank wall nor independently averages two physical indices.

The [Hille–Hardy identity, DLMF 18.18.27](https://dlmf.nist.gov/18.18.E27), analytically continued in its two polynomial arguments, is
\[
\sum_{k\ge0}\rho^kL_k(s)L_k(t)
=\frac1{1-\rho}
\exp\left[-\frac{\rho(s+t)}{1-\rho}\right]
I_0\left(\frac{2\sqrt{\rho st}}{1-\rho}\right).
\tag{15}
\]
Here \(I_0\) is the modified Bessel function. Applying (15) only after the original gauge rank has been fixed gives the exact complete correlated kernel
\[
\boxed{
\begin{aligned}
\mathfrak N_N^0
={}&|(x;x)_N|^2
\int_{U(N)^2}
\exp\left[
x|P_1|^2+\overline x\,|R_1|^2
+\sum_{m\ge2}\frac{f_m|P_m|^2+\overline f_m|R_m|^2}{m}
\right]\\
&\quad\times
\frac{\exp\left[-\rho(c|P_1|^2+\overline c\,|R_1|^2)/(1-\rho)\right]}
{1-\rho}\,
I_0\left(\frac{2\sqrt\rho\,|c|\,|P_1|\,|R_1|}{1-\rho}\right)
\,dU\,dV,
\end{aligned}
}
\tag{16}
\]
where \(R_m=\operatorname{Tr}V^m\). The Bessel argument is nonnegative real. The higher physical bath is complete. The integral is real and nonnegative because it equals the degree norm, but its gauge integrand is generally complex. Its remaining phase is part of the correlated problem.

Thus (16) is a possible exact target for a future signed estimate. A bound on a fourth-power signed trace or on independently averaged rank copies cannot replace it.

## Optimization of the positive kernel envelope

Consider the specific next step of taking the modulus of the integrand in (16). Its first-mode exponent and Bessel factor are
\[
\exp\left[
\left(\operatorname{Re}x-\frac{\rho\operatorname{Re}c}{1-\rho}\right)
(|P_1|^2+|R_1|^2)\right]
I_0\left(\frac{2\sqrt\rho\,|c|\,|P_1|\,|R_1|}{1-\rho}\right).
\tag{17}
\]
The common-color quadratic activity of this complete Bessel envelope is
\[
\lambda_+(\rho,b)
=\operatorname{Re}x+
\frac{\sqrt\rho\,|c|-\rho\operatorname{Re}c}{1-\rho}.
\tag{18}
\]
The Bessel estimate \(I_0(t)\le e^t\) gives this coefficient as an upper comparison. It is also the actual leading exponent when both trace magnitudes are macroscopic and equal: restricting its defining angular integral to an interval of width \(O((1+t)^{-1/2})\) gives
\(I_0(t)\ge c_0e^t/\sqrt{1+t}\). Thus the coefficient in (18) is not an artifact of an exponentially inaccurate Bessel bound.

For fixed \(c\), the additional term in (18) is increasing in \(v=\sqrt\rho\), because
\[
\frac{d}{dv}
\frac{v|c|-v^2\operatorname{Re}c}{1-v^2}
=\frac{|c|(1+v^2)-2v\operatorname{Re}c}{(1-v^2)^2}
\ge0.
\]
The infimum allowed by (11) is therefore approached at \(\rho=|z|^2\). Substituting (4) gives
\[
\inf_{\rho>|z|^2}\{\lambda_+-\operatorname{Re}x\}
=\frac{|g|\,|1-b|-\operatorname{Re}(g\overline b)}
{1-2\operatorname{Re}b}.
\tag{19}
\]
Relaxing the additional scalar-reference restriction only enlarges the parameter class. Over the entire half-plane \(\operatorname{Re}b<1/2\), this expression has the exact infimum
\[
\boxed{
\inf_{\operatorname{Re}b<1/2}
\frac{|g|\,|1-b|-\operatorname{Re}(g\overline b)}
{1-2\operatorname{Re}b}
=[\operatorname{Re}g]_+.
}
\tag{20}
\]
For a direct derivation, write \(g=A+iB\), \(b=u+iv\), \(u<1/2\). At fixed \(u\), minimizing
\[
|g|\sqrt{(1-u)^2+v^2}-Au-Bv
\]
over \(v\) gives \(|A|(1-u)-Au\). If \(A>0\), division by \(1-2u\) gives exactly \(A\). If \(A<0\), the remaining value tends to zero as \(u\to-\infty\). The case \(A=0\) follows by the corresponding limiting minimization. Every numerator is nonnegative, so these are the full infima.

At the maximizing first mode \(\operatorname{Re}g_1>0\). Hence every legal reflection and geometric degree weight obey
\[
\boxed{\lambda_+(\rho,b)\ge\operatorname{Re}(x+g_1)
=\operatorname{Re}f_1.}
\tag{21}
\]
The whole reflection half-plane was optimized, not merely the convenient choice (10). Any further restriction needed to sum the scalar reference can only increase this floor. Keeping the exact degree correlations through the Bessel kernel therefore does not lower the original unstable real activity once the gauge modulus is taken.

## Complete positive-envelope barrier

Let \(\mathfrak M_N(\rho,b)\) be the integral of the modulus of the full gauge integrand in (16), including its displayed normalization. For fixed legal reflection data varying continuously on the small inward ray, use the inherited smooth diffuse trial density
\[
h_\eta=(1-\eta)\frac25(1+\cos\theta)^3+\eta,
\qquad 0<\eta<1
\]
independently for each of the two gauge copies. Its only nonzero nonconstant Fourier coefficients are
\[
\mu_1=(1-\eta)\frac34,\qquad
\mu_2=(1-\eta)\frac3{10},\qquad
\mu_3=(1-\eta)\frac1{20}.
\]
The logarithmic Haar energy and every higher physical source mode are evaluated as in the existing full-source Jensen theorem. There is no mode cutoff: the higher off-diagonal expectations vanish because these trial Fourier coefficients vanish, while the complete diagonal sums remain \(o(N^2)\) on (1).

For the new Bessel factor, the elementary lower bound following (18) gives its logarithmic expectation at least
\[
\frac{2\sqrt\rho\,|c|}{1-\rho}N^2|\mu_1|^2
-O(\log N).
\]
Here independence of the two trial copies and
\(\mathbb E|P_1|\ge|\mathbb EP_1|=N|\mu_1|\) suffice. The trial entropy and scalar normalizations cost only \(O(N\log N)\). Jensen's inequality therefore proves
\[
\liminf_{N\to\infty}\frac1{N^2}\log\mathfrak M_N
\ge
2(1-\eta)^2
\left[
\frac9{16}(\lambda_+^{(0)}-1)
+\frac9{200}\operatorname{Re}(f_2^{(0)}-1)
+\frac1{1200}\operatorname{Re}(f_3^{(0)}-1)
\right].
\tag{22}
\]
The superscript denotes the root limit of the fixed data. The same conclusion applies with \(b\) fixed and \(\rho\) approaching its strict lower endpoint \(|z|^2<1\) polynomially in \(N\): the kernel coefficients stay bounded and the extra prefactor is subquadratic. No assertion about arbitrarily diverging reflection parameters is needed. Equation (21), followed by \(\eta\downarrow0\), yields
\[
\boxed{
\liminf_{N\to\infty}\frac1{2N^2}
\log\mathfrak M_N(\rho,b)
\ge E_2>P_0+\frac{209}{1000},
\qquad P_0=\frac{3\beta}{2}.
}
\tag{23}
\]
The unchanged witness \(E_2\) is imported at its recorded status; no certificate is rerun. This is the scale paid by the square root in the degree Cauchy–Schwarz estimate (13).

Equation (23) is a barrier for this **positive gauge envelope of the exactly resummed correlated norm**. It is not a lower bound for \(\mathfrak N_N^0\), whose gauge phase in (16) can still cancel, or for \(U_N\). The entire point of keeping (16) is that a future estimate may act before this new modulus step.

## Scope of the failure

The old contact-order \(L^1\) divergence does not obstruct the finite-rank reflection (9): its full weighted Laguerre series is convergent. The present calculation tries a genuinely different order, summing every degree correlation by (15) before estimating it. The attempted positive completion nevertheless fails at the explicitly identified operation of replacing (16) by its gauge-modulus integral.

The original signed maximizing-root rate is unchanged from the inherited cap below \(7/4\). No value at \(3\beta/2\), coefficient lower bound, new equality density, or counterexample follows. The remaining exact target is the phase-correlated two-wall norm (16), or the ordered one-wall sum (9) itself. Neither its complete higher bath nor its oscillatory finite-rank wall can be replaced by an auxiliary determinant reference.
