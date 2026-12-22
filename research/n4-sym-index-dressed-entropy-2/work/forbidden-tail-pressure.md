# Pressure of the completed forbidden tail

Date: 2026-10-28. Status: a macroscopic first-mode lower-bound mechanism is excluded by an exact physical cancellation; a positive dressed-phase anchor is inherited from the previously proved high-density region. No new benchmark lower bound or equality region is obtained. The root entry and current report were reread in full. No numerical calculation or independent review was performed.

## Outcome

The forbidden ordinary-Schur tail has an actual positive lower rate in the inherited high-density scalar-dressed region. On the symmetric family, for every fixed sufficiently large \(s\) and every \(a>0\), its two local rates equal

\[
S_0(s)=\frac\pi2(s-1)\sqrt{(s+1)(3s-1)}>0
\]

at

\[
\alpha_{s,a}=
\left(\frac{s^3}{2}+a,\frac{s^3-s}{2},\frac{s^3-s}{2},0\right).
\tag{1}
\]

This conclusion uses the old unit's complete scalar-dressed coefficient theorem and the already proved negligible-error transfer to the forbidden tail. It is not a new proof of the old theorem and does not move its temperature threshold to \((5,3,3,0)\).

The direct character-block attempt encounters a sharper obstruction than a small sign example. A single complete SU-restored identity-cycle term of macroscopic degree \(d\sim AN^2\), \(A>e\), has an original physical coefficient of rate at least \(A\log3\). The completed forbidden tail at that same charge has only subquadratic growth. The remaining terms therefore cancel this term to relative accuracy

\[
\exp[-A(\log3)N^2+o(N^2)].
\tag{2}
\]

This is proved on an exact two-scalar specialization of the original array. It survives removal of the stable gas and of subquadratic ordinary symmetric degree. Consequently positive gauge weights, a subexponential number of character blocks, and an explicitly positive macroscopic source block do not by themselves yield the desired norm lower bound.

## Exact tail and the attempted lower bound

Use the notation and fully assembled identity of [character-singlet-lower.md](character-singlet-lower.md):

\[
\mathcal I_N=\mathcal S-\mathcal T_N,
\qquad
\mathcal T_N=E(X)
\sum_{d\ge N+1}\sum_{\nu\vdash d}\tau_N(\nu)f_\nu(X),
\tag{3}
\]

\[
E=\operatorname{PE}[-f],
\qquad
\tau_N(\nu)=\frac1{z_\nu}
\sum_{\substack{\lambda\vdash d\\\ell(\lambda)>N}}
\chi^\lambda(\nu)^2\in[0,1].
\tag{4}
\]

The tested mechanism was to identify a large, noncanceled first-mode block \(\tau_N(1^d)Ef_1^d\), then use positivity or a sufficiently small complementary norm to transfer its rate to the complete tail. The following calculation retains the actual physical source and disproves a uniform version of that step.

## A macroscopic first-mode block

Fix \(A>e\), put \(n=N^2\), and choose

\[
k_N=\left\lfloor\frac{An}{3}\right\rfloor,
\qquad d_N=3k_N,
\qquad a_N=(2k_N,2k_N,0,0).
\tag{5}
\]

The identity-cycle gauge weight is

\[
1-\tau_N(1^{d_N})
=\frac1{d_N!}\int_{U(N)}|\operatorname{Tr}U|^{2d_N}\,dU
\le\frac{N^{2d_N}}{d_N!}.
\tag{6}
\]

Stirling's formula gives

\[
\frac{N^{2d_N}}{d_N!}
\le\exp[-A\log(A/e)n+o(n)].
\tag{7}
\]

Thus the actual forbidden weight tends to one exponentially through all integer ranks. This is not an estimate of a hypothetical positive model.

Let \(\sigma\) be the exact coefficient specialization that first extracts \(x_3^0\) and then \(p^0\). The original support makes this multiplicative: after the first extraction, the remaining powers of \(p\) are nonnegative. Write \(x=x_1\), \(u=x_2\). Then

\[
\sigma f=x+u-xu,
\qquad
\sigma E=\frac{(1-x)(1-u)}{1-xu}.
\tag{8}
\]

For the full source block

\[
\mathcal B_N(X)=\tau_N(1^{d_N})E(X)f_1(X)^{d_N},
\]

the sign twist gives

\[
\sigma\mathcal B_N(-x,-u)
=(-1)^{d_N}\tau_N(1^{d_N})
\frac{(1+x)(1+u)}{1-xu}(x+u+xu)^{d_N}.
\tag{9}
\]

Every coefficient on the right after the displayed global sign is nonnegative. At \(x^{2k_N}u^{2k_N}\), retain the constant term of the rational prefactor and choose \(k_N\) copies of each of \(x,u,xu\) in the last factor. Therefore

\[
\boxed{
|[X^{a_N}]\mathcal B_N|
\ge\tau_N(1^{d_N})\frac{(3k_N)!}{(k_N!)^3}
=\exp[A(\log3)n+o(n)].}
\tag{10}
\]

The coefficient has definite sign \((-1)^{k_N}\). It includes the full SU factor, the exact forbidden-diagram weight, and a source degree proportional to \(N^2\).

## The completed physical tail is subquadratic there

The exact two-scalar unitary integral is

\[
\sigma\mathcal Z_N(x,u)
=\sum_{\ell=0}^{N}
\frac{u^\ell}{(u;u)_\ell(x;x)_{N-\ell}}.
\tag{11}
\]

This is an imported exact identity, recorded with its source in the pinned cache's [two-scalar pole note](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/work/two-scalar-pole-persistence.md). The SU index multiplies (11) by the rational prefactor in (8). The stable unitary gas on the same coefficient specialization is

\[
\sigma\mathcal Z_\infty=
\frac1{(x;x)_\infty(u;u)_\infty}.
\tag{12}
\]

Let \(p(j)\) be the ordinary partition number. Each denominator in (11) has nonnegative coefficients bounded by unrestricted partition numbers. The rational prefactor in (8), through \(x\)-degree \(a\) and \(u\)-degree \(b\), has coefficient \(\ell^1\) norm at most \(4(\min\{a,b\}+1)\). Equations (3), (11), and (12) consequently give

\[
\boxed{
|[x^au^b]\sigma\mathcal T_N|
\le4(N+2)(\min\{a,b\}+1)p(a)p(b).}
\tag{13}
\]

The elementary partition estimate \(p(j)\le e^{\pi\sqrt{2j/3}}\) proves, at the actual charge in (5),

\[
|[X^{a_N}]\mathcal T_N|\le e^{O_A(N)}.
\tag{14}
\]

Let \(\mathcal R_N=\mathcal T_N-\mathcal B_N\). Since (10) is eventually nonzero, (10) and (14) yield the explicit cancellation statement

\[
\boxed{
\frac{[X^{a_N}]\mathcal R_N}
{[X^{a_N}]\mathcal B_N}
=-1+O\!\left(e^{-A(\log3)N^2+o(N^2)}\right).}
\tag{15}
\]

The same conclusion remains valid after removing every symmetric degree \(d\le D_N=o(N^2)\): that removed complete array has coefficient norm \(e^{o(N^2)}\) by the preceding character note, while the selected block has degree \(d_N\sim AN^2\) and remains present. A fixed physical prefix \(j\le HN^2\) with \(H>8A/3\) also retains the charge and the selected term. Thus the established entropy-preserving reductions do not remove this obstruction.

## Consequence for a source Gram bound

On any chosen original charge window or Gaussian weight, let \(v_{N,\nu}\) be the coefficient vector of the complete source block \(Ef_\nu\), including the physical coefficient projection. The actual tail vector is

\[
v_N=\sum_\nu\tau_N(\nu)v_{N,\nu},
\qquad
\|v_N\|_2^2
=\sum_{\nu,\mu}\tau_N(\nu)\tau_N(\mu)
\langle v_{N,\nu},v_{N,\mu}\rangle.
\tag{16}
\]

For a Gaussian confined to the exact two-scalar face and centered at
\(\beta_A=(2A/3,2A/3)\), (13) bounds the completed norm by \(e^{o(N^2)}\) at every fixed positive Gaussian strength. This follows either directly from the partition estimate and Gaussian tail, or by using arbitrarily small positive scalar weights before completing the square. The selected coefficient in (10) gives a diagonal source contribution of size at least \(e^{2A(\log3)N^2+o(N^2)}\). Therefore

\[
\frac{\left\|\sum_\nu\tau_N(\nu)v_{N,\nu}\right\|_2^2}
{\sum_\nu\tau_N(\nu)^2\|v_{N,\nu}\|_2^2}
\le e^{-2A(\log3)N^2+o(N^2)}.
\tag{17}
\]

The same assertion can be made on the finite physical prefix just described. It uses the actual positive forbidden-weight vector, rather than an arbitrarily chosen signed combination. A universal lower Gram bound with subquadratic logarithmic loss is therefore unavailable on this physical source family.

The face has zero third electric charge and is outside the interior dressed domain. Equations (15)–(17) do not exclude a bound adapted specifically to a dressed open region. They show why its proof would need a property of that region beyond positivity of \(\tau_N\), macroscopic degree, or the number of character blocks.

## An inherited positive dressed anchor

The read-only old unit's [scalar-dressed-region.md](../../n4-sym-index-dressed-entropy/work/scalar-dressed-region.md), at the pinned commit `fa83ee2`, proves the complete original coefficient-window equality on an open four-dimensional region containing (1) for every fixed sufficiently large \(s\) and \(a>0\). Its entropy is \(S_0(s)\) as stated above. This theorem is adopted at its recorded evidence status; its contour and residue proof has not been re-reviewed here.

The stable-gas and low-degree estimates in [character-singlet-lower.md](character-singlet-lower.md) are additive complete-array bounds. Applying them to that established region gives the actual, fully assembled tail result

\[
\boxed{
s_-^{\mathcal T}(\alpha_{s,a})
=s_+^{\mathcal T}(\alpha_{s,a})=S_0(s)>0.}
\tag{18}
\]

Every integer rank and the original window order are retained. More concretely, any coefficient sequence in shrinking windows supplied by the inherited lower theorem has magnitude \(e^{N^2S_0-o(N^2)}\); the stable gas and a subquadratic symmetric-degree tail cannot cancel it, since both errors are \(e^{o(N^2)}\).

For the full four-charge Gaussian norm of the completed forbidden tail, this yields at every fixed \(\kappa>0\)

\[
\boxed{
\liminf_N\frac1{2N^2}
\log\left(1+\|\mathcal T_N\|_{N,\kappa,\alpha_{s,a}}^2\right)
\ge S_0(s).}
\tag{19}
\]

The same lower bound holds after the previously proved low-degree removal and a sufficiently large quadratic physical prefix. Taking the strong-localization limit recovers equality with \(S_0\). At finite strength the pressure may be larger because the Gaussian admits neighboring charges; (19) is a lower bound, not a finite-strength equality.

This supplies a nonzero anchor for the exact character assembly in a genuinely dressed phase. It does not establish noncancellation by character positivity, enlarge the inherited region, or give a lower rate at the finite benchmark.

## The missing benchmark estimate

At \(\alpha_*=(5,3,3,0)\), no positive lower rate for the completed vector in (16) has been proved. A sufficient next estimate, in the existing notation, is

\[
\lim_{\kappa\to\infty}\liminf_{N\to\infty}
\frac1{N^2}\log\left(1+
\left\|\sum_{\nu}\tau_N(\nu)v_{N,\nu}
\right\|_2\right)
\ge\frac{\pi\sqrt{15}}2,
\tag{20}
\]

where the source vectors include the full SU factor, the original four-charge Gaussian centered at \(\alpha_*\), a sufficiently large physical prefix, and the retained macroscopic symmetric degrees. Matching upper control would still be needed for equality.

If one first estimates the diagonal source sum, then one must additionally control the complete off-diagonal Gram contribution with exponential relative precision. Equation (17) demonstrates the size of the possible loss for the actual source blocks and actual forbidden weights. No bound of that required form has been obtained in the dressed benchmark neighborhood. The first-mode positivity attempt therefore stops at a concrete cancellation obstruction; the inherited dressed anchor remains the strongest completed lower statement recorded here.
