# Pressure of the same Bernstein-filtered modulus

Date: 2026-10-28. Tenth analytic batch. Status: the existing filter's complete quadratic modulus pressure is identified exactly, including every phase, gauge measure, and leakage term. Two explicit real-action drifts show that the constructive debit in [the filtered gauge theorem](filtered-gauge-debit.md) cannot make its displayed coefficient certificate smaller than the central witness action. The actual signed filtered coefficient rate remains unevaluated. No new filter is substituted into that comparison, and no original-index entropy conclusion is claimed. The new derivations await independent review.

The unit entry, [ninth continuation](../output/ninth-continuation.md), and the filter theorem were read. The unchanged contour proof was not rerun. The Markdown style skill was applied. There was no numerical scan.

## Result for the existing comparison

Keep the fixed \(M\), fugacity radii \(R\), density \(\rho_M\), integer \(K\), threshold \(d_0\), and constants \(k_0,\Gamma,\gamma,s_M,d_M\) of the existing filter theorem. In particular,

\[
0<d_0<\frac18,\qquad
k_0=\frac{4(C_0-b_*+3)}{d_0^2},
\qquad
d_M=\min\{\gamma s_M/4,2\Gamma\}.
\tag{1}
\]

Here \(C_0=\sum_{m\ge1}F_m/m\), \(b_*=\min_{X\in\mathcal T_R}E_{\rho_M}(X)\), and \(F_m\) denotes the individual mode envelope, rather than the aggregate moment sums also used in the saved theorem. Write \(z_m^0\) for the moments of \(\rho_M\), and \(w=w_M=(z_1^0)^2\).

For an arbitrary probability measure \(\rho\) on the gauge circle, write \(z_m=\int e^{im\theta}\,d\rho\), and define the same invariant polynomial

\[
D_K(\rho)=\frac1{4(K+1)}
\left[
(|z_1|^2-w)^2+
\sum_{m=2}^{K}
|z_m\overline{z_1}^{\,m}-z_m^0w^{m/2}|^2
\right].
\tag{2}
\]

It takes values in \([0,1]\). Set

\[
q(D)=\frac14+\frac D2,\qquad
q_c=\frac14+\frac{d_0}{2},
\]
\[
J(D)=
\begin{cases}
0,&0\le D\le d_0,\\[2pt]
q_c\log\frac{q_c}{q(D)}
+(1-q_c)\log\frac{1-q_c}{1-q(D)},&D>d_0.
\end{cases}
\tag{3}
\]

This is the one-sided Bernoulli relative-entropy cost of the **existing** Bernstein cutoff.

Retain the full gauge energy

\[
E_X(\rho)=
\sum_{m\ge1}\frac{\operatorname{Re}f_m(X)}m|z_m|^2
-\sum_{m\ge1}\frac{|z_m|^2}{m}.
\tag{4}
\]

The first series converges uniformly at the fixed strict radii. The second is nonnegative before subtraction and may be infinite, giving \(E_X(\rho)=-\infty\). Let

\[
E_*=\max_{X\in\mathcal T_R}E_X(\rho_M).
\]

Then the full modulus in the same comparison has an ordinary quadratic rate through all integer ranks:

\[
\boxed{
P_M^\Phi:=
\lim_{N\to\infty}\frac1{N^2}\log\mathfrak M_N^\Phi
=
\max_{\substack{X\in\mathcal T_R\\
\rho\in\operatorname{Prob}(\mathbb T)}}
\left\{E_X(\rho)-k_0J(D_K(\rho))\right\}.}
\tag{5}
\]

This is an exact pressure formula, not a witness value or a pressure with leakage removed.

For the sufficiently large fixed \(M\) of the completed scalar-period construction, the following explicit bounds hold:

\[
\boxed{
E_*+\frac{d_0}{4800(K+1)}
<P_M^\Phi\le E_*+\Gamma.}
\tag{6}
\]

The right side uses the saved finite-moment neighborhood bound. The left side is a new real-action drift entirely inside the filter's exponentially unpenalized core.

The displayed constructive debit is much smaller:

\[
\boxed{
d_M\le
\frac{\gamma^2d_0^2}
{1\,152\,000\,V^2(K+1)^2}
<
\frac1{3840}\frac{d_0}{4800(K+1)}.}
\tag{7}
\]

Consequently the coefficient upper number supplied by that theorem,

\[
U_M^\Phi(\alpha)=
-\alpha\cdot\log R+P_M^\Phi-d_M,
\qquad \alpha=(1,B,B,0),
\tag{8}
\]

satisfies

\[
\boxed{
U_M^\Phi(\alpha)>
\mathfrak A_{B,M}+
\frac{d_0}{5000(K+1)}
>\widehat s_{\rm dress}(\alpha),}
\tag{9}
\]

where \(\mathfrak A_{B,M}=-\alpha\cdot\log R+E_*\) is the completed witness action. This proves that evaluating the same modulus more accurately cannot turn the **stated** debit into a below-gravity certificate. It does not prove a lower bound for the signed filtered coefficient, and does not exclude a larger cancellation debit obtained by a different argument.

There is also a finite-moment obstruction to sharpening the current filter merely by decreasing \(d_0\). At fixed \(K,M\), with \(k_0\) still chosen by (1),

\[
\boxed{
\lim_{d_0\downarrow0}P_M^\Phi(d_0)
=
P_{M,K}^{0}:=
\max_{X,\ D_K(\rho)=0}E_X(\rho)
>E_* .}
\tag{10}
\]

The strictly positive difference in (10) is supplied by an explicit change of one uncontrolled high moment below.

## Exact Bernstein large-deviation cost

Let \(n=N^2\), \(\ell_N=\lceil k_0n\rceil\), and \(j_N=\lfloor\ell_Nq_c\rfloor\). On the unitary gauge torus the existing filter is exactly

\[
\Phi_N(U)=
\Pr\{\operatorname{Bin}(\ell_N,q(D_K(U)))\le j_N\}.
\]

For every \(q\in[1/4,3/4]\), the binomial Chernoff bound and a single largest type term give

\[
\frac1{\ell_N+1}
e^{-\ell_N I_{j_N/\ell_N}(q)}
\le\Phi_N(q)
\le e^{-\ell_N I_{j_N/\ell_N}(q)},
\tag{11}
\]

where \(I_p(q)=0\) for \(q\le p\), and \(I_p(q)=\mathrm{KL}(p\|q)\) for \(q>p\). In the first case the binomial mode lies inside the summed range, giving the lower bound \(1/(\ell_N+1)\). In the second case the \(j_N\)-th term and the elementary type estimate for its binomial coefficient give (11).

The rounding of \(j_N/\ell_N\) changes this exponent by only \(O(1)\), uniformly on the indicated compact \(q\)-interval. Hence

\[
\boxed{
\log\Phi_N(U)
=-k_0nJ(D_K(U))+O(\log(n+1))}
\tag{12}
\]

uniformly for **every** unitary gauge matrix. The rate is zero throughout \(D_K\le d_0\), rather than quadratic around \(D_K=0\). For \(D>d_0\),

\[
J(D)\ge\frac12(D-d_0)^2,
\tag{13}
\]

by the elementary Bernoulli Pinsker inequality. Near the cutoff,

\[
J(D)=
\frac{(D-d_0)^2}{8q_c(1-q_c)}
+O((D-d_0)^3).
\tag{14}
\]

Thus the large degree of the filter does not impose any exponential penalty on fixed gauge deformations that stay inside its core.

## Complete phase-and-gauge pressure

The source has the exact empirical-measure form

\[
\frac1n\operatorname{Re}\mathcal S_N(X,U)
=
\sum_{m\ge1}\frac{\operatorname{Re}f_m(X)}m|z_m(U)|^2
-\frac1n\operatorname{Re}\sum_{m\ge1}\frac{f_m(X)}m.
\tag{15}
\]

The last term is uniformly \(O(n^{-1})\). This keeps the full \(SU(N)\) subtraction.

For the upper pressure, smooth the Haar logarithm with a fixed \(0<a<1\). The same elementary pair inequality used in the saved filter construction bounds the normalized logarithm by

\[
E_{X,a}(\rho)=
-\frac12\log a+
\sum_{m\ge1}
\frac{\operatorname{Re}f_m(X)-a^m}{m}|z_m|^2,
\tag{16}
\]

up to \(O_a(N\log N)\) before division by \(n\). The remaining source and (12) are continuous functions of the empirical measure. Compactness of the external torus and the probability-measure space gives

\[
\limsup_N n^{-1}\log\mathfrak M_N^\Phi
\le \sup_{X,\rho}\{E_{X,a}(\rho)-k_0J(D_K(\rho))\}.
\]

As \(a\uparrow1\), the continuous functions on the right decrease pointwise to the objective in (5). Compactness and a convergent sequence of maximizers therefore give the desired upper bound by the right side of (5), including measures of infinite negative Haar energy.

For the lower bound, first take a smooth strictly positive density of finite logarithmic energy. Its well-spaced quantile configurations and boxes of width \(N^{-5}\) have Haar rate

\[
-\sum_{m\ge1}\frac{|z_m|^2}{m}.
\]

The box volume and Weyl normalization cost only \(O(N\log N)\). Uniform source convergence, continuity of \(D_K\), and (12) supply the remaining terms in (5). A polynomially small external phase box has only logarithmic volume cost.

Every probability measure of finite logarithmic energy can be approximated by Poisson smoothing and a small mixture with uniform measure. Its source term and \(D_K\) converge by weak continuity, while its Haar energy converges by the positive Fourier series. Taking these approximations after the rank limit gives the lower bound for every finite value of the objective. This proves (5) through all integer ranks. The common-center lift is valid because both the original source and \(D_K\) are common-scaling invariant; there is no additional abelian theory.

The maximum in (5) is attained. The objective is upper semicontinuous and bounded above on a compact space, and its value at the witness is finite.

## Leakage cannot conceal a larger pressure elsewhere

For every gauge measure and external phase,

\[
E_X(\rho)\le C_0.
\tag{17}
\]

If \(D_K\ge2d_0\), (1) and (13) therefore give

\[
E_X(\rho)-k_0J(D_K)
\le C_0-\frac{k_0d_0^2}{2}
=2b_*-C_0-6
\le E_*-6.
\tag{18}
\]

This controls the original filter's entire leakage region in the exact pressure, not only in the deformed contour estimate.

More sharply, every maximizing measure in (5) satisfies

\[
D_K\le
d_0+
\sqrt{\frac{2(C_0-E_*)}{k_0}}
=
d_0\left[
1+\sqrt{\frac{C_0-E_*}{2(C_0-b_*+3)}}
\right]
<
\left(1+\frac1{\sqrt2}\right)d_0.
\tag{19}
\]

Indeed the pressure is at least \(E_*\), so its maximizing penalty cannot exceed \(C_0-E_*\). In particular its maximizers lie in the saved finite-moment neighborhood \(D_K<2d_0\).

The saved neighborhood construction gives

\[
E_X(\rho)\le E_X(\rho_M)+\Gamma
\qquad(D_K\le2d_0).
\tag{20}
\]

Together with (18), this proves the upper bound in (6). Moreover the saved external gap \(E_X(\rho_M)\le E_*-8\Gamma\) outside \(\mathcal K\) makes that whole external complement at most \(E_*-7\Gamma\), while the leakage is already bounded by (18). Thus every pressure maximizer is also in \(\mathcal K\). The failure identified below occurs in the same region where the nonzero gauge force is controlled.

## A free real-action drift inside the same filter

Let \(X_s=X_M^+\), \(r=\sqrt w\), and

\[
A_1=\operatorname{Re}f_1(X_s)-1.
\]

For sufficiently large fixed \(M\),

\[
A_1\ge64/169>1/3,
\tag{21}
\]

because the global base has \(A_1=128/169\). The density lower bound \(a_*\) in the saved theorem obeys

\[
a_*>\frac1{100}.
\tag{22}
\]

For example, \(\sqrt5>20/9\) makes the first factor in its definition exceed \(1/10\), while \(\sqrt{2/3}<9/11\) makes its second factor exceed \(1/10\). Also \(w\ge w_0/2>1/50\), so \(r>1/8\), at either target.

For \(0\le\varepsilon\le a_*/4\), define the actual positive density

\[
d\rho_\varepsilon
=d\rho_M+2\varepsilon\cos\theta\,\frac{d\theta}{2\pi}.
\tag{23}
\]

It is normalized, is at least \(a_*/2\), and changes **only** the first positive Fourier moment:

\[
z_1(\rho_\varepsilon)=r+\varepsilon,
\qquad z_m(\rho_\varepsilon)=z_m^0\quad(m\ge2).
\]

Consequently its full real action changes exactly by

\[
E_{X_s}(\rho_\varepsilon)-E_*
=A_1(2r\varepsilon+\varepsilon^2)>0.
\tag{24}
\]

There is no omitted high mode in this identity.

Its existing filter distance is exactly

\[
D_K(\rho_\varepsilon)=\frac1{4(K+1)}
\left[
(2r\varepsilon+\varepsilon^2)^2
+\sum_{m=2}^{K}(z_m^0)^2
\bigl((r+\varepsilon)^m-r^m\bigr)^2
\right].
\tag{25}
\]

For the chosen range \(r+\varepsilon<1/2\). Thus

\[
D_K(\rho_\varepsilon)
\le\frac{\varepsilon^2}{4(K+1)}
\left[1+\sum_{m=2}^{\infty}m^2 4^{1-m}\right]
=\frac{20}{27(K+1)}\varepsilon^2
<\frac{3}{4(K+1)}\varepsilon^2.
\tag{26}
\]

Choose the explicit displacement

\[
\varepsilon=\frac{a_*d_0}{4(K+1)}.
\tag{27}
\]

It obeys \(D_K<d_0/2\), so \(J(D_K)=0\), and even the saved stronger estimate makes the filter exponentially close to one on its quantile boxes. Equations (21)–(24) give

\[
E_{X_s}(\rho_\varepsilon)-E_*
>
\frac{d_0}{4800(K+1)}.
\tag{28}
\]

Substitution in the exact pressure formula proves the lower bound in (6). This is a feasible smooth positive density, not an independent assignment of Fourier moments.

The order mismatch is larger than the conservative rational bound (28) suggests. At fixed \(M,K\),

\[
D_K(\rho_\varepsilon)
=c_K\varepsilon^2+O(\varepsilon^3),
\qquad
c_K=
\frac{4w+\sum_{m=2}^{K}m^2(z_m^0)^2w^{m-1}}
{4(K+1)}>0.
\tag{29}
\]

The solution of \(D_K(\rho_\varepsilon)=d_0\) has
\(\varepsilon=\sqrt{d_0/c_K}+O(d_0)\). It still incurs zero exponential filter cost. Hence the same family of filters satisfies

\[
P_M^\Phi(d_0)-E_*
\ge
2A_1\sqrt{\frac{w}{c_K}}\sqrt{d_0}+O(d_0).
\tag{30}
\]

This is a lower bound on the pressure drift, not an assertion that its full asymptotic is exhausted by this one-dimensional curve.

## Comparison with the displayed signed debit

The saved constants obey

\[
C\ge C_B(k_0+1),\qquad
C_B=6000V^2(K+1)^2,\qquad
s_M\le\frac{\gamma}{4C}.
\]

Since \(b_*\le C_0\), equation (1) gives \(k_0\ge12/d_0^2\). Therefore

\[
d_M\le\frac{\gamma s_M}{4}
\le\frac{\gamma^2}{16C}
\le
\frac{\gamma^2d_0^2}
{1\,152\,000V^2(K+1)^2}.
\tag{31}
\]

The saved margins have \(\gamma\le1\) and
\(V\ge2|\operatorname{Im}f_1(X_s)|\ge240/169>1\).
Using \(d_0<1/8\) and \(K+1\ge2\) gives (7).

The actual filtered coefficient theorem remains valid:

\[
\limsup_N N^{-2}\log|c_N^\Phi(a_N)|
\le -\alpha\cdot\log R+P_M^\Phi-d_M
\quad(a_N/N^2\to\alpha).
\tag{32}
\]

What fails is the hoped-for evaluation of its right side below gravity. Equations (28)–(31) put that right side strictly above (9). One must not replace \(P_M^\Phi\) by \(E_*\) before subtracting \(d_M\).

This calculation compares precisely the original \(\Phi_N\), \(\mathfrak M_N^\Phi\), and the constructive \(d_M\) in the saved theorem. It does not disprove the possibility of a stronger signed estimate for this same filtered current.

## Uncontrolled high moments survive a sharper threshold

Fix \(M,K\), and let only \(d_0\downarrow0\), recomputing \(k_0\) by (1). The pressure maximizers obey \(D_K=O(d_0)\) by (19). Compactness and upper semicontinuity of (4) then give

\[
\limsup_{d_0\downarrow0}P_M^\Phi(d_0)
\le\max_{X,D_K(\rho)=0}E_X(\rho).
\]

The reverse inequality holds for every \(d_0>0\), since \(J(0)=0\). This proves the equality in (10).

The inequality there is strict for this particular Poisson-modulated witness. Choose an occupied mode \(m=kM>K\) so large that

\[
F_m\le\frac12,\qquad
z_m^0=\eta_M^k\le\frac{a_*}{2}.
\tag{33}
\]

Such a mode exists because both envelopes decay at the fixed \(M\). Define

\[
d\rho^\sharp
=d\rho_M-z_m^0\cos(m\theta)\frac{d\theta}{2\pi}.
\tag{34}
\]

This density is at least \(a_*/2\). It leaves every moment through \(K\) unchanged and replaces only \(z_m^0\) by \(z_m^0/2\). Hence

\[
D_K(\rho^\sharp)=0,
\]
\[
E_{X_s}(\rho^\sharp)-E_*
=-\frac{3}{4m}
(\operatorname{Re}f_m(X_s)-1)(z_m^0)^2
\ge\frac{3\eta_M^{2k}}{8kM}>0.
\tag{35}
\]

Thus a fixed finite-moment filter has a positive residual modulus floor even at an arbitrarily sharp threshold. No scalar or regular source tail was discarded in (35): one genuine Fourier moment of a positive density was changed, and the complete corresponding physical mode was used.

## Controlled upper certificates for the pressure

The exact pressure (5) also admits finite, leakage-complete upper certificates. For \(L\ge K\), let

\[
\tau_L^+=\sum_{m>L}\frac{(F_m-1)_+}{m},
\]

and optimize

\[
U_L=\tau_L^+
+\max_{\substack{X\in\mathcal T_R\\
T_L(z)\succeq0,\ z_0=1}}
\left[
\sum_{m=1}^{L}
\frac{\operatorname{Re}f_m(X)-1}{m}|z_m|^2
-k_0J(D_K(z))
\right].
\tag{36}
\]

The Toeplitz condition is exactly the finite trigonometric moment cone. Every full tail contribution is at most \(\tau_L^+\). Adding one mode changes the upper objective by a nonpositive quantity after subtracting its envelope tail term. Compactness therefore gives

\[
\boxed{U_L\downarrow P_M^\Phi.}
\tag{37}
\]

For sufficiently large \(L\), \(F_m<1\) for every \(m>L\), so \(\tau_L^+=0\). No such finite optimization is needed for the obstruction (9).

A direct scalar envelope is also available. Put

\[
D_{\rm loc}=\frac{w^2}{64(K+1)},\qquad
r_{\rm loc}=\frac{\sqrt{3w}}2,
\]
\[
L_K=4\sqrt{K+1}
\left[
\frac{1+F_1}{\sqrt w}
+\sum_{m=2}^{K}
\frac{1+F_m}{m}\,
r_{\rm loc}^{-m}
\left(1+\frac{m}{\sqrt w}\right)
\right],
\]
\[
\tau_K=
\sum_{m>K}\frac{(F_m-1)_+}{m}
+\sum_{m>K}\frac{(1+F_m)|z_m^0|^2}{m}.
\tag{38}
\]

For \(D_K(\rho)\le D_{\rm loc}\), rotate the measure so \(z_1\) is real and positive. Equation (2) gives \(|z_1|^2\ge3w/4\), and its individual invariant errors are at most \(2\sqrt{(K+1)D_K}\). Solving those relations for the first \(K\) moments, and retaining the tail by its signed upper envelope, gives

\[
E_X(\rho)
\le E_X(\rho_M)+L_K\sqrt{D_K(\rho)}+\tau_K.
\tag{39}
\]

Together with (17), this is a complete one-variable upper bound:

\[
P_M^\Phi\le
\max\left\{
E_*+\tau_K+
\sup_{0\le D\le D_{\rm loc}}
[L_K\sqrt D-k_0J(D)],
\quad C_0-k_0J(D_{\rm loc})
\right\}.
\tag{40}
\]

The second term uses monotonicity of \(J\). If (19) already lies inside \(D_{\rm loc}\), it can be omitted. Using (13) and concavity of the square root, the supremum in the first term is at most

\[
L_K\sqrt{d_0}+\frac{L_K^2}{8k_0d_0}.
\tag{41}
\]

These bounds retain every phase, all probability measures, and leakage. Their constants can be large because the saved invariant polynomial weights higher moments by powers of \(w^{1/2}\); no favorable value of those constants is assumed.

## A filter direction that removes the proved order mismatch

The preceding result suggests a specific change for a later signed estimate. It is **not** substituted into the existing current or into (5)–(9).

Keep the same polynomial \(q(D)=1/4+D/2\), but choose a Bernstein cutoff below its value at the witness, for example \(q_-=1/8\). For a new fixed strength \(k>0\), put \(\widetilde\ell_N=\lceil kN^2\rceil\). If \(B_{\ell,q_-}(q)\) denotes that binomial lower-tail polynomial, define

\[
\widetilde\Phi_N(U)=
\frac{B_{\widetilde\ell_N,q_-}(q(D_K(U)))}
{B_{\widetilde\ell_N,q_-}(1/4)}.
\tag{42}
\]

This remains a common-scaling-invariant holomorphic trace polynomial times a positive constant. On the unitary torus it lies in \([0,1]\) and equals one at \(D_K=0\), because the binomial lower tail decreases with its success probability.

Its exact rate is

\[
N^{-2}\log\widetilde\Phi_N
\longrightarrow
-k\widetilde J(D_K),
\]
\[
\widetilde J(D)=
\mathrm{KL}\!\left(\frac18\middle\|\frac14+\frac D2\right)
-\mathrm{KL}\!\left(\frac18\middle\|\frac14\right).
\tag{43}
\]

Unlike (3),

\[
\widetilde J'(0)=\frac13,\qquad
\widetilde J''(D)>0,\qquad
\widetilde J(D)\ge\frac D3.
\tag{44}
\]

It therefore has a quadratic cost in the small moment displacement, rather than a fixed exponential plateau. The same termwise nonnegative-coefficient argument used for the saved graph estimate gives

\[
|\widetilde\Phi_N(\theta+i sv)|
\le e^{C_B\widetilde\ell_Ns^2}\widetilde\Phi_N(\theta);
\tag{45}
\]

the constant normalization in (42) cancels. Thus this modification preserves the useful second-order holomorphic graph cost.

For example, (39) and (44) give a complete modulus upper bound of the form

\[
P_M^{\widetilde\Phi}
\le
\max\left\{
E_*+\tau_K+\frac{3L_K^2}{4k},
\quad C_0-\frac{kD_{\rm loc}}3
\right\}.
\tag{46}
\]

The controllable local drift is now of order \(k^{-1}\), the same order as an optimized quadratic graph debit, rather than the mismatch \(\sqrt{d_0}\) versus \(d_0^2\) in the current filter. The finite-moment tail \(\tau_K\), or an equivalent full moment control, must still be included. Equation (46) does not prove that the signed debit wins its constants or crosses gravity.

The concrete continuation is consequently to evaluate a signed gauge action with a nonflat moment penalty and enough moment control, or to strengthen the current signed debit beyond the displayed global constants. Merely inserting the old central action in place of the same filter's true modulus pressure is ruled out by (6)–(10). The complementary original coefficient and the actual signed filtered rate both remain part of the unresolved problem.
