# Moving logarithmic twist and moment functional calculus

An exact logarithmic twist trajectory admits a constructive continuation theorem that preserves the current coefficient as a signed moment functional. Its logarithm is implemented by a Mellin integral over real contractions of the moment variable. The resulting family is holomorphic on

\[
\mathcal D=\{u:\operatorname{Re}u>0,\ |u|<1\},
\tag{1}
\]

which contains the full permitted translated bounce tube. No arbitrary interpolation in complex spin is assumed.

The theorem is stable under an exact remainder that is a finite-variation moment multiplier. Inverse-spin and inverse-logarithm corrections have such representations term by term, and the actual one-loop harmonic-number trajectory has a convergent remainder representation of the required kind. The exact finite-coupling thermal coefficients and the full QSC remainder have not been shown to satisfy these norms. Bounded-twist double-trace and multi-trace families remain separate sectors.

## Exact model and coefficient norm

Fix an even spin cutoff \(J\), constants \(\tau_*>4\), \(a>0\), and \(\eta>0\). Set

\[
J_k=J+2k,
\qquad L_k=1+\frac{k}{\eta},
\qquad \tau_k=\tau_*+a\log L_k,
\qquad \Delta_k=J_k+\tau_k.
\tag{2}
\]

Suppose the exact traced thermal coefficient is

\[
T_k=\langle\nu,x^k\rangle,
\tag{3}
\]

where \(\nu\) is a continuous functional on \(C^r([0,1])\), for one fixed finite \(r\), with

\[
\|\nu\|_{-r}
=\sup_{\|f\|_{C^r}\leq1}|\langle\nu,f\rangle|<\infty.
\tag{4}
\]

A finite signed measure is the case \(r=0\). Finite-order endpoint derivatives are also allowed. This is an exact norm hypothesis, not a consequence of pointwise bounds on the moments.

Use the exact current weight \(W_{\Delta,J}\) from [causal integration](causal-integration.md), and define the initial family germ

\[
R(u)=\frac13\sum_{k=0}^\infty
T_kW_{\Delta_k,J_k}u^{\Delta_k-3}.
\tag{5}
\]

The factor \(1/3\) is the current trace reduction. Powers of \(u\) use the logarithm on the right half-plane. The theorem below concerns the complete gamma-function weight, not just its leading large-spin asymptotic.

## Mellin contraction operator

Define the rational test kernel

\[
\mathscr K_J(s,x)
=\frac{(J+1)-(J-1)sx}{(1-sx)^2}.
\tag{6}
\]

Its series at the origin is \(\sum_{k\geq0}(J+2k+1)x^ks^k\). For \(\operatorname{Re}h>0\), put

\[
\mathscr T_h\nu(s)
=\frac1{\Gamma(h)}\int_0^\infty
dr\,r^{h-1}e^{-r}
\left\langle\nu,\mathscr K_J(se^{-r/\eta},x)\right\rangle.
\tag{7}
\]

In the original disk this is exactly

\[
\mathscr T_h\nu(s)
=\sum_{k=0}^\infty
(J+2k+1)T_kL_k^{-h}s^k,
\tag{8}
\]

because

\[
L_k^{-h}
=\frac1{\Gamma(h)}\int_0^\infty
r^{h-1}e^{-r}e^{-kr/\eta}\,dr.
\tag{9}
\]

Thus \(L^{-h}\) acts by the real dilation \(x\mapsto xe^{-r/\eta}\) on the original functional. In Euler-operator notation it is \((1+s\partial_s/\eta)^{-h}\). It does not replace the thermal coefficient by a freely chosen complex-spin interpolation.

For \(u\) in a compact \(K\Subset\mathcal D\), \(0\leq t\leq1\), and \(s=-4u^2t^2\), the denominators in (6) remain bounded away from zero for every dilation and every \(x\in[0,1]\). All derivatives in \(x\) through order \(r\) are bounded by a compact-dependent constant.

If \(\operatorname{Re}h\geq h_0>0\) and \(|\operatorname{Im}h|\leq B\), then

\[
|\mathscr T_h\nu(-4u^2t^2)|
\leq C_{K,J,r}\|\nu\|_{-r}
\frac{\Gamma(\operatorname{Re}h)}{|\Gamma(h)|}
\leq C_{K,J,r,h_0,B}\|\nu\|_{-r}.
\tag{10}
\]

The gamma ratio is bounded by continuity on bounded real intervals and its uniform Stirling limit as the real part tends to infinity with bounded imaginary part.

## Exact continuation formula

For \(t,q\in(0,1)\), define

\[
c_\pm(u,t,q)
=\log\left(2u q\sqrt{t(1-t)}\right)\pm\frac{i\pi}{2},
\qquad
h_\pm=-ac_\pm,
\qquad
\theta_* =\pi(\tau_*/2-3).
\tag{11}
\]

Since \(2\sqrt{t(1-t)}\leq1\), every \(u\in\mathcal D\) has \(\operatorname{Re}h_\pm>0\). On a compact \(K\Subset\mathcal D\),

\[
\operatorname{Re}h_\pm\geq a\log(1/\max_K|u|)>0,
\qquad
|\operatorname{Im}h_\pm|
\leq a\left(\max_K|\arg u|+\frac\pi2\right).
\tag{12}
\]

The exact continuation of (5) is

\[
\boxed{
\begin{aligned}
R(u)
={}&\frac{\pi2^{J+\tau_*-1}}3
(-1)^{J/2}u^{J+\tau_*-3}
\int_0^1dt\,
t^{J+\tau_*/2-2}(1-t)^{\tau_*/2-2}\\
&\times\int_0^1dq\,q^{\tau_*-5}
\frac{
e^{i\theta_*}\mathscr T_{h_+}\nu(-4u^2t^2)
-e^{-i\theta_*}\mathscr T_{h_-}\nu(-4u^2t^2)
}{2i}.
\end{aligned}}
\tag{13}
\]

To derive it, use the beta-integral form of the exact gamma ratio in \(W\), followed by

\[
\frac1{\tau_k-4}
=\int_0^1q^{\tau_*-5}L_k^{a\log q}\,dq.
\]

The remaining twist factors combine as

\[
L_k^{a\log(2u q\sqrt{t(1-t)})}
\sin\left(\theta_*+\frac{\pi a}{2}\log L_k\right)
=\frac{e^{i\theta_*}L_k^{-h_+}
-e^{-i\theta_*}L_k^{-h_-}}{2i}.
\]

The even-spin phase is already contained in \((-1)^{J/2}(-4u^2t^2)^k\). Thus (8) reproduces every term of (5).

For \(|u|<1/2\), the geometric spin series and all displayed integrals may be interchanged absolutely. For general \(u\in\mathcal D\), (10)–(12) give an integrable compact majorant: the \(q\)-integral requires \(\tau_*>4\), and both beta endpoints are then integrable. The integrand is holomorphic in \(u\), so dominated integration proves that (13) is holomorphic on \(\mathcal D\) and agrees with the initial germ.

In particular,

\[
\sup_{u\in K}|R(u)|\leq C_{K,J,\tau_*,a,\eta,r}\|\nu\|_{-r}.
\tag{14}
\]

The domain is independent of the positive logarithmic slope \(a\). The constant need not be uniform in coupling. The translated allowed bounce tube has \(|u|<1/\sqrt2+1/8<1\) and positive real part, so every width permitted in the problem fits this one-family domain.

The case \(a=0\) is the fixed-twist limit, with \(\mathscr T_0\) interpreted as the identity on the rational kernel. It is already covered by the fixed-twist construction.

## An exact remainder class

Now let

\[
\tau_k=\tau_*+a\log L_k+d_k,
\qquad
d_k=\int_0^1y^k\,d\chi(y),
\qquad
D=\|\chi\|_{\mathrm{TV}}<\tau_*-4,
\tag{15}
\]

with \(\chi\) a real signed measure. In particular \(\tau_k>4\).

Multiplication of moment sequences corresponds to multiplicative convolution: \(xy\) is the new moment variable. Define

\[
e_{\boxtimes}^{c\chi}
=\delta_1+\sum_{n=1}^\infty\frac{c^n}{n!}\chi^{\boxtimes n},
\qquad
\nu_c=\nu\boxtimes e_{\boxtimes}^{c\chi}.
\tag{16}
\]

These are exact norm-convergent operations, with

\[
\langle\nu_c,x^k\rangle=T_ke^{cd_k},
\qquad
\|\nu_c\|_{-r}\leq e^{|c|D}\|\nu\|_{-r}.
\tag{17}
\]

The last inequality follows because \(f(xy)\) has \(C^r\) norm no greater than that of \(f\), for \(0\leq y\leq1\).

Replace \(\nu\) in the two terms of (13) by \(\nu_{c_+}\) and \(\nu_{c_-}\), respectively. The result reproduces the exact corrected trajectory (15). On a compact subset of \(\mathcal D\),

\[
e^{D|c_\pm|}
\leq C_{K,D}\,q^{-D}[t(1-t)]^{-D/2}.
\tag{18}
\]

Thus the endpoint estimates are those of (13) with \(\tau_*\) replaced by \(\tau_*-D\). Condition (15) proves holomorphy on the same domain (1).

This is a sufficient norm for an exact trajectory remainder, including terms beyond its inverse-spin expansion. A small numerical bound on \(d_k\), or an asymptotic expansion for it, does not establish (15).

The class is stable under a higher cutoff. After shifting \(k\mapsto K+k\),

\[
\eta\mapsto\eta+K,
\quad
\tau_*\mapsto\tau_*+a\log(1+K/\eta),
\quad
d\chi(y)\mapsto y^K d\chi(y).
\tag{19}
\]

An atom at \(y=1\) can first be absorbed into the constant twist. The remaining variation tends to zero as \(K\to\infty\). The coefficient functional becomes \(\langle\nu,x^Kf(x)\rangle\), still of finite order. Therefore any exact finite-variation remainder of this form can be made to meet the strict endpoint condition after a finite cutoff.

## A discrete certificate for the remainder norm

There is an exact criterion stated entirely in integer-spin data. Let \(\Delta d_k=d_{k+1}-d_k\), and define

\[
\mathfrak D(d)=\sup_{n\geq0}
\sum_{k=0}^n\binom nk
\left|\Delta^{n-k}d_k\right|.
\tag{20}
\]

Then \(d_k\) is the moment sequence of a finite signed measure on \([0,1]\) if and only if \(\mathfrak D(d)<\infty\), and its variation is exactly \(\mathfrak D(d)\).

For necessity, the signed quantities \(\binom nk(-1)^{n-k}\Delta^{n-k}d_k\) are the integrals of the nonnegative Bernstein basis functions \(\binom nk y^k(1-y)^{n-k}\). Their sum of absolute values is at most the measure variation. Conversely, use these quantities as weights of point masses at \(k/n\). If (20) is finite, a weak-* convergent subsequence exists. Its moments converge to \(d_k\), because the Bernstein approximation of a fixed polynomial converges coefficientwise to that polynomial. Uniqueness follows from polynomial density. Lower semicontinuity of variation gives the reverse norm inequality.

Consequently (20), applied after subtracting the exact leading logarithm and constant, is a concrete sufficient certificate that QSC or other spectral data could target. Finite samples provide only partial information; a bound for all orders of finite differences is required.

## Standard correction functions lie in the class

For \(s>0\),

\[
L_k^{-s}=\int_0^1y^k\,
\frac{\eta^s}{\Gamma(s)}(-\log y)^{s-1}y^{\eta-1}\,dy.
\tag{21}
\]

This is a positive probability measure. Differentiating it finitely many times in \(s\) gives finite signed measures for \((\log L_k)^mL_k^{-s}\). Thus any finite inverse-spin/logarithm correction has an exact representation of the required type, without replacing it by an asymptotic tail.

Inverse logarithms are included too. For \(b>0\) and \(n>0\),

\[
(b+\log L_k)^{-n}
=\frac1{\Gamma(n)}\int_0^\infty
v^{n-1}e^{-bv}L_k^{-v}\,dv.
\tag{22}
\]

This is a positive mixture of the measures in (21), with total mass \(b^{-n}\). A convergent sum of such correction functions belongs to the class whenever the sum of their measure variations is finite. A merely formal inverse-spin or inverse-logarithm series does not.

## Actual one-loop spectral benchmark

For the planar twist-two \(sl(2)\) trajectory,

\[
\gamma(S)=8g^2H(S)+O(g^4),
\qquad g=\frac{\sqrt\lambda}{4\pi}.
\tag{23}
\]

The harmonic-number formula is recorded, for example, in [Homrich–Simmons-Duffin–Vieira, Appendix D](https://arxiv.org/html/2211.13754). Treating its one-loop coefficient as an exact spectral model, it has the convergent identity

\[
H(S)=\log(S+1)+\gamma_E+
\int_0^\infty e^{-St}\zeta(t)\,dt,
\]

\[
\zeta(t)=e^{-t}\left[\frac1t-\frac1{1-e^{-t}}\right].
\tag{24}
\]

Subtracting the standard integral representations of the digamma function and logarithm proves (24). For \(t>0\), \(-e^{-t}<\zeta(t)<0\), and setting \(S=0\) gives \(\int|\zeta(t)|dt=\gamma_E\).

Put \(\alpha=8g^2\), \(S=J+2k\), and choose

\[
a=\alpha,
\qquad \eta=\frac{J+1}{2},
\qquad
\tau_*=2+\alpha[\log(J+1)+\gamma_E].
\]

The remainder in (24), pushed forward under \(y=e^{-2t}\), is a negative measure whose variation is

\[
D_J=\alpha[\log(J+1)+\gamma_E-H(J)]
\leq\frac{\alpha}{J+1}.
\tag{25}
\]

Since \(\tau_*-D_J=2+\alpha H(J)\), a finite even cutoff makes the endpoint condition hold for every \(\alpha>0\). The one-loop trajectory therefore satisfies the exact remainder hypothesis, although its usual Bernoulli inverse-spin expansion is asymptotic.

This is a nontrivial benchmark from actual SYM spectral data. It is not the exact finite-\(\lambda\) spectrum, and it does not supply the thermal current coefficient functional (3). The charged \(sl(2)\) representative also must not be assigned a nonzero thermal one-point function in the R-symmetry-preserving plasma; identifying current-channel multiplet components and their coefficients remains necessary.

## What the finite-coupling literature supplies

For the leading large-spin single-trace trajectory, the coefficient \(a_\lambda\) is the scaling function determined by the BES equation; conventions often call half of it the cusp anomalous dimension. At strong coupling,

\[
a_\lambda=\frac{\sqrt\lambda}{\pi}
-\frac{3\log2}{\pi}+\cdots.
\]

See [Beisert–Eden–Staudacher](https://arxiv.org/abs/hep-th/0610251) and [Beccaria–Forini–Tirziu–Tseytlin, equations (1.3)–(1.5)](https://arxiv.org/html/0809.5234). The latter studies inverse-spin corrections in the ordered semiclassical regime and reciprocity relations; it does not establish a convergent exact finite-coupling remainder of type (15).

For generic fixed classical length \(L\), minimal single-trace \(sl(2)\) trajectories can also have inverse powers of \(\log S\). [Fioravanti–Grinza–Rossi, equation (1.2)](https://arxiv.org/html/0911.2425v2) gives this expansion with a remainder smaller than all inverse logarithmic powers and discusses the asymptotic Bethe-ansatz and wrapping qualifications. Its inverse-log coefficients vanish for lengths two and three, but not generally. Equation (22) is therefore relevant; an inverse-spin-only assumption would exclude known spectral structure.

There is a convergent Newton-interpolation approach to spin continuation, but its half-plane analyticity and growth conditions remain hypotheses. [Homrich–Simmons-Duffin–Vieira, equation (30) and Section 5](https://arxiv.org/html/2409.02160) develops that approach and analyzes perturbative higher-length light-ray trajectories. It is not an all-coupling proof of (15) or (20). The QSC computations of [Gromov–Levkovich-Maslyuk–Sizov](https://arxiv.org/abs/1504.06640) and the higher-twist continuation study [arXiv:2307.15107](https://arxiv.org/abs/2307.15107) provide spectral and sheet information, rather than the needed exact thermal moment norm and remainder estimate.

This bounded primary-source search found no exact finite-large-coupling estimate that completes those hypotheses. The statement is about the inspected inputs, not an exhaustive literature theorem.

## Bounded-twist sector and remaining task

The logarithmic single-trace spectrum must not be substituted for every large-spin family. Double-trace operators built from fixed constituents have bounded limiting twists, such as \(\Delta_A+\Delta_B+2n\) for scalar constituents. At strict planar order, dimensions add at fixed constituent number; binding and mixing enter subleading orders in \(1/N\). The corresponding lightcone-bootstrap structure is discussed in [Alday–Bissi–Łukowski](https://arxiv.org/html/1502.07707v2). Such families belong to the fixed-twist or small-remainder case, not to a universal positive cusp slope. Higher classical length of a single trace is also different from trace number.

The new result is a sufficient continuation norm adapted to logarithmically moving trajectories: a coefficient functional of finite fixed order, together with an exact finite-variation multiplier for the trajectory remainder. It is closed under increasing the spin cutoff, includes inverse-log corrections, and has an actual one-loop SYM spectral benchmark. The domain is common even when its bounds and cutoff depend strongly on coupling.

For the actual current, the unresolved steps are to prove these two norms for the relevant exact residues and trajectories, and then control the sum over all single-trace, double-trace, and multi-trace sectors. Neither the cusp function nor vacuum integrability alone supplies the thermal coefficients or the complete-family bound. The proposition remains undecided.
