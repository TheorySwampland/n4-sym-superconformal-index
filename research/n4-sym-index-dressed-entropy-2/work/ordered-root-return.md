# Ordered root return and the correlated comparison

Date: 2026-10-28. Fifteenth analytic batch, starting at `e8f2f40`. **The actual signed-rate target was not achieved.** The maximizing fifth-root current \(U_N\) still has no evaluated rate, and its inherited complete cap below \(7/4\) is unchanged. This batch sums every reflected-degree correlation into an exact two-gauge Bessel kernel before estimating it. The attempted positive completion still returns the original unstable real activity, even after optimization over the entire complex reflection half-plane. The remaining gauge-phase cancellation in that complete correlated kernel is not estimated. New derivations await independent review.

The full [entry](../ENTRY.md) and [fifteenth coordination](../tmp/fifteenth-coordination.md) were reread. Exactly one child was reactivated; the other completed child remained idle. The [fourteenth root-current result](renormalized-root-pressure.md), its scalar-first precision, and its failure of absolute contact summation are inputs. No fixed-rank contact-order divergence is interpreted as physical \(N^2\) growth. The new proof is in [ordered-native-return.md](../tmp/ordered-native-return.md). No old proof, certificate, or parameter scan is repeated; no prior parent, main report, or repository instruction is edited, and no commit is made. The Markdown style skill remains in use.

## Unchanged physical current

Use the original four independent fugacities and full source

\[
q=xuv/p,\qquad f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
1-h_m=\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{1}
\]

At the maximizing interval,

\[
\zeta=e^{2\pi i/5},\qquad
\beta=\frac\pi{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad u=v=\zeta^2p,
\]
\[
x=\zeta e^{-\delta},\qquad q=e^{-\delta}p,
\qquad \tau/N^2\le\delta\le2\tau/N^2,
\quad \tau>0\text{ fixed}.
\tag{2}
\]

Write

\[
D_N=(x;x)_N/(1-x),\qquad
G=\sum_mg_m/m,\qquad
B_h=\prod_m(1-h_m)^{-1},\qquad A=e^{-G}B_h.
\]

The target remains the complete signed current

\[
\boxed{U_N=I_N-A/D_N.}
\tag{3}
\]

Its exact preservation of all original local and complete Gaussian coefficient pressures is inherited. The same is true of its fixed inward interval/full normal maximum transfer. Neither identity determines its value. Every source mode, the original SU subtraction, the oscillatory finite-rank wall, and the full scalar-normal information remain in (3).

## Complete one-rank reflection

The new attempt keeps the higher physical bath inside the actual rank wall and reflects only the first regular mode. Put \(P_m=\operatorname{Tr}U^m\), \(Q_m=|P_m|^2/m\), and

\[
d\mu_{N,x}=(x;x)_N e^{\sum_mx^mQ_m}dU.
\tag{4}
\]

This normalized scalar pairing is complex. For \(g=g_1\), choose \(b\ne0\) with \(\operatorname{Re}b<1/2\), and define

\[
c=g/b,\qquad z=\frac{b}{b-1},\qquad |z|<1.
\tag{5}
\]

The ordinary Laguerre generating function gives the exact complete wall

\[
\mathcal D_{N,k}(b)
=\int e^{\sum_{m\ge2}g_mQ_m}
L_k(cQ_1)\,d\mu_{N,x}.
\tag{6}
\]

Let \(B_{\ge2}=\prod_{m\ge2}(1-h_m)^{-1}\) and \(d=1-h_1/b\). When \(|zd|<1\), the entire scalar-matched series is

\[
\boxed{
U_N=\frac{e^{-G}}{D_N(1-b)}
\sum_{k\ge0}z^k
\{\mathcal D_{N,k}(b)-B_{\ge2}d^k\}.
}
\tag{7}
\]

Every degree is included. Unlike the failed absolute contact-order expansion, this reflected weighted series is convergent at each fixed original rank and inward regulator. The Laguerre generating-circle estimate is uniform on the compact gauge torus, while the complete higher source is normally convergent. Thus (7) is a lawful resummation of the original current, with rank fixed before the degree sum.

A legal choice throughout (2) is

\[
b=h_1/2,\qquad c=2(1-x),\qquad d=-1.
\tag{8}
\]

The established \(\operatorname{Re}h_1<3/4\) gives \(|z|<1\). The reference value in this convention is \(-1\), not the \(3/4\) appearing in the separate quarter-root scale-four reflection. No slow-regulator fixed-degree limit is used: on (2), \(x^N\) retains its rank-dependent fifth-root phase.

## All degree correlations before the norm estimate

Choose

\[
|z|^2<\rho<\min\{1,|d|^{-2}\},
\]

and define the complete correlated norm

\[
\mathfrak N_N(\rho,b)
=\sum_{k\ge0}\rho^k
\left|\mathcal D_{N,k}(b)-B_{\ge2}d^k\right|^2.
\tag{9}
\]

Cauchy–Schwarz on the already convergent series proves

\[
\boxed{
|U_N|^2\le
\left|\frac{e^{-G}}{D_N(1-b)}\right|^2
\frac{\mathfrak N_N(\rho,b)}{1-|z|^2/\rho}.
}
\tag{10}
\]

For fixed legal data on (2), every factor outside the norm has zero quadratic pressure. The scalar reference vector in (9) has the exact bounded norm

\[
\sum_k\rho^k|B_{\ge2}d^k|^2
=\frac{|B_{\ge2}|^2}{1-\rho|d|^2}.
\tag{11}
\]

It therefore suffices to control the same norm without this explicit vector subtraction, denoted by \(\mathfrak N_N^0\). This comparison is made after the whole degree sum, not term by term in a divergent contact expansion.

The [Hille–Hardy identity](https://dlmf.nist.gov/18.18.E27) sums all degree correlations exactly. For \(R_m=\operatorname{Tr}V^m\), the resulting complete kernel is

\[
\boxed{
\begin{aligned}
\mathfrak N_N^0
={}&|(x;x)_N|^2
\int_{U(N)^2}
\exp\left[
x|P_1|^2+\overline x|R_1|^2
+\sum_{m\ge2}\frac{f_m|P_m|^2+\overline f_m|R_m|^2}{m}
\right]\\
&\quad\times\frac1{1-\rho}
\exp\left[-\frac{\rho(c|P_1|^2+\overline c|R_1|^2)}{1-\rho}\right]
I_0\left(\frac{2\sqrt\rho\,|c|\,|P_1|\,|R_1|}{1-\rho}\right)
\,dU\,dV.
\end{aligned}
}
\tag{12}
\]

The Bessel argument is nonnegative real. Every higher physical mode and both exact rank walls remain. The value of (12) is real and nonnegative because it equals a degree norm, but its gauge integrand is complex. Its phase is not removed by the degree resummation.

This is the point at which a new signed estimate would be needed. Neither a separately averaged fourth-power trace nor a product of independent rank determinants estimates (12).

## The optimized positive comparison still fails

The attempted next operation was to take the modulus of the complete gauge integrand in (12). Its common-color first-mode activity is

\[
\lambda_+(\rho,b)
=\operatorname{Re}x+
\frac{\sqrt\rho\,|c|-\rho\operatorname{Re}c}{1-\rho}.
\tag{13}
\]

This coefficient is attained at the leading quadratic scale when the two trace magnitudes are equal and macroscopic: \(I_0(t)\) is bounded above by \(e^t\) and below by a fixed multiple of \(e^t/\sqrt{1+t}\). Thus an exponentially loose Bessel estimate is not responsible for the failure.

The additional activity in (13) increases with \(\sqrt\rho\). At the lower admissible endpoint it becomes

\[
\frac{|g|\,|1-b|-\operatorname{Re}(g\overline b)}
{1-2\operatorname{Re}b}.
\tag{14}
\]

The companion evaluates the full complex optimization exactly:

\[
\boxed{
\inf_{\operatorname{Re}b<1/2}
\frac{|g|\,|1-b|-\operatorname{Re}(g\overline b)}
{1-2\operatorname{Re}b}
=[\operatorname{Re}g]_+.
}
\tag{15}
\]

For a direct calculation, write \(g=a+iv\), \(b=s+it\). At fixed \(s<1/2\), minimization over \(t\) gives \(|a|(1-s)-as\). Division by \(1-2s\) equals \(a\) when \(a>0\), while for \(a<0\) its infimum is zero. Relaxing the additional scalar-reference condition only enlarges this optimization domain; every admissible completed comparison still obeys its lower floor.

At the maximizing mode \(\operatorname{Re}g_1>0\), equations (13)–(15) imply

\[
\boxed{\lambda_+(\rho,b)\ge\operatorname{Re}(x+g_1)
=\operatorname{Re}f_1.}
\tag{16}
\]

Thus preserving all degree correlations before this modulus does not lower the original unstable real activity. Optimizing only a real reflection scale would miss part of the allowed class; (15) already includes every complex reflection with \(\operatorname{Re}b<1/2\).

## Above-target envelope, not a signed lower bound

Let \(\mathfrak M_N\) be the integral of the modulus of the complete kernel in (12). The unchanged smooth diffuse witness can be placed independently in the two gauge copies. Its complete higher-source off-diagonal expectations have finite Fourier support, while all diagonal and resonant terms stay in the subquadratic normalization. Applying Jensen's inequality after the Bessel lower estimate gives

\[
\boxed{
\liminf_{N\to\infty}\frac1{2N^2}
\log\mathfrak M_N
\ge E_2>P_*+\frac{209}{1000},
\qquad P_*=\frac{3\beta}{2}.
}
\tag{17}
\]

The factor two is exactly the square-root cost in (10). The old witness is imported at its recorded evidence status; its certificate is not rerun. The companion includes every physical mode, scalar factor, factorial, and trial-density entropy cost in this new doubled-gauge application.

Equation (17) is a barrier for the positive envelope \(\mathfrak M_N\). It is not a lower bound for the exact positive norm \(\mathfrak N_N^0\), whose gauge phase in (12) may cancel, and it is not a lower bound for \(U_N\). The contact-order divergence from the previous batch is neither needed nor reused in this physical-rank estimate.

The failed step is therefore precise: the ordered reflection and correlated Hille–Hardy sum are valid, but replacing their complete two-gauge integral by its modulus loses the cancellation needed for the target.

## Coordination and remaining operation

The one-rank reflection and its distinct fast-regulator wall were coordinated with the native wall route, using its [complete contact operator](native-contact-operator.md) as input. The exact higher-power signed canonical bounds remain different from a positive correlated norm; no fourth root or independently averaged rank product is used here.

The scalar extraction route retains the [complete polynomial numerator divided by \(D_N\)](scalar-complement-pressure.md), hence every scalar root and its polynomial contribution. A fifth-root normal upper estimate would control only its assigned principal part until the other components and their coherent extraction are included. No transverse mask was moved between these representations.

The Bethe route's pole-free compensated representative was also considered as a possible bridge to the small modular source at the benchmark. Removing auxiliary theta poles does not move the original Haar period to the required completed modular contour: its original physical, contact, base, and side transport current still remains. No solved standard determinant estimate was reopened, and no auxiliary compensator was used as a dominance statement.

The remaining exact signed targets are (7) and (12), before their gauge modulus. They retain the full physical bath and the oscillatory finite-rank wall. This batch supplies no value of their signed pressure, no improved benchmark or small-target ceiling, no coefficient lower rate, no equality region, and no counterexample. The inherited complete upper cap below \(7/4\) is unchanged.
