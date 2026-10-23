# Complete coherent one-cut equation

Date: 2026-10-23. This exploration reduces the complete complex coherent equilibrium to a linear Fredholm equation at fixed endpoints and a scalar complex endpoint condition. Exact subtraction of the vector poles exposes a failure of the tested straight-chord continuation: small collocation residuals near the first vector divisor were misleading. No physical saddle, pressure, or absence of a saddle is proved. A curved-circle version of the same reduction is derived below but has not been evaluated.

The entry and batch-34 checkpoint were read in full. The target is

\[
p=e^{-3.9/51-5\pi i/102},\quad u_0=.64e^{-i\pi/16},\quad t=.8e^{-i\pi/32},
\quad\alpha_m=|1-p^m|^{-1}.
\]

## Complete force

Use angular coordinates \(z=e^{i\theta}\). The external potential and its force are

\[
V(\theta)=2\sum_{m\ge1}\frac{\alpha_mt^m}{m}\cos(m\theta),
\qquad S(\theta)=\sum_{m\ge1}\alpha_mt^m\sin(m\theta).
\]

For a normalized equilibrium measure on a complex arc, the exact force equation is

\[
\boxed{2\operatorname{PV}\int\frac{d\mu(\phi)}{\theta-\phi}
=2S(\theta)-\int R(\theta-\phi)d\mu(\phi),}
\tag{1}
\]

where

\[
R(\delta)=\cot(\delta/2)-2/\delta
+2\sum_{\ell\ge1}
\frac{p^\ell\sin\delta}
{(1-p^\ell e^{i\delta})(1-p^\ell e^{-i\delta})}.
\tag{2}
\]

Equation (2) retains the complete Whittaker pair product. In particular it remains usable when the ordinary Adams expansion fails because the imaginary diameter of the arc exceeds \(-\log|p|\). Its poles, apart from the usual angular periods, are

\[
\delta=\pm\ell\left(\frac{5\pi}{102}-i\frac{3.9}{51}\right)+2\pi k,
\qquad \ell\ge1.
\]

Each such vector pole has residue one. The source series converges normally when \(|t|e^{|\Im\theta|}<1\). Both normal convergence and clearance of all pair divisors are necessary before using (1) on a transported arc.

For a pair diameter \(|\Im\delta|\le H\), the omitted product-force tail after \(L\) factors is bounded by

\[
\frac{2\cosh(H)|p|^{L+1}}
{(1-|p|)(1-|p|^{L+1}e^H)^2}.
\tag{3}
\]

For \(|\Im\theta|\le h\) and \(r=|t|e^h<1\), the source-force tail after mode \(M\) is at most \(r^{M+1}/[(1-r)(1-|p|^{M+1})]\).

## Fredholm and endpoint reduction

First restrict to inversion-symmetric one-cut candidates, with angular endpoints \(\pm a\). On a reference chord write

\[
d\mu(ax)=\frac2\pi\sqrt{1-x^2}
\sum_{j\ge0}h_jU_j(x)\,dx,
\qquad h_0=1,\quad h_j=0\text{ for odd }j.
\]

The exact Cauchy identity is

\[
2\operatorname{PV}\int\frac{d\mu(ay)}{a(x-y)}
=\frac4a\sum_{j\ge0}h_jT_{j+1}(x).
\]

Let \(\mathcal C_n\) denote the usual Chebyshev first-kind coefficient for \(n\ge1\). Define

\[
s_n(a)=\mathcal C_n[2S(ax)],\qquad
K_{nj}(a)=\mathcal C_n^x\int_{-1}^1
\frac2\pi\sqrt{1-y^2}U_j(y)R(a(x-y))\,dy.
\]

Then (1) is exactly

\[
\boxed{h_l+\frac a4\sum_jK_{l+1,j}(a)h_j
=\frac a4s_{l+1}(a).}
\tag{4}
\]

At fixed \(a\), all equations with \(l\ge2\) are linear in the unknown even coefficients. The \(l=0\) equation, with \(h_0=1\), is one complex endpoint equation. Thus no nonlinear density iteration is intrinsically required.

For a nonsymmetric one-cut candidate, replace \(ax\) by \(c+ax\) and retain every coefficient. The same higher-mode linear system is accompanied by the mass equation and the vanishing constant Chebyshev coefficient of the effective force. These give two complex equations for \(c,a\). The numerical work here tests only the symmetric class.

This also supplies a constructive analytic route. On an ellipse of radius \(R_0>1\), suppose a pole-cleared kernel is bounded by \(M\). In the coefficient norm \(\sum_j|h_j|s^j\), \(1<s<R_0\), its high-mode operator is bounded by

\[
\frac{|a|M}{2R_0}\frac{s/R_0}{1-s/R_0}.
\]

This follows from the Chebyshev coefficient bound and \(\int(2/\pi)\sqrt{1-y^2}|U_j(y)|dy\le1\). A bound below one yields a convergent Fredholm inverse; otherwise a finite-head inverse and explicit analytic tails can precondition the same equation. A separate scalar interval-Newton bound is still required for the endpoint. No such contraction certificate is claimed at the target.

## Exact vector-pole subtraction

Put \(d_\ell=\ell(5\pi/102-i3.9/51)\). Each product-force summand equals

\[
\frac12\cot\frac{\delta-d_\ell}{2}
+\frac12\cot\frac{\delta+d_\ell}{2}.
\]

Subtracting \(1/(\delta-d_\ell)+1/(\delta+d_\ell)\) leaves two regular cotangent remainders. The subtracted integrals are evaluated exactly by

\[
\int\frac{d\mu(ay)}{a(x-y)-d_\ell}
=\frac2a\sum_j h_j
\left(z-\sqrt{z^2-1}\right)^{j+1},\quad z=x-d_\ell/a,
\tag{5}
\]

with the branch of modulus below one off the reference cut. Crossing a translated cut changes this branch and requires an actual contour/residue analysis; blindly resetting it is not a continuation theorem.

The Gaussian seed follows by subtracting the linear part of (2). With

\[
B=\sum_m m\alpha_mt^m,\quad
D=\sum_{\ell\ge1}\frac{p^\ell}{(1-p^\ell)^2},\quad
R'(0)=-1/6+2D,
\]

its quadratic coefficient and endpoint are

\[
g=B-D+1/12,\qquad a_0^2=2/g.
\]

Numerically \(g\simeq56.804622+27.744477i\) and \(a_0\simeq.173296815-.040059346i\).

## Diagnostic and failure

The [script](whittaker-coherent-one-cut-35.py) used one BLAS thread, 24 even modes, 96 projection nodes, 192 independent integration nodes, 256 source modes, and 500 nome-product factors. The initial continuation multiplies the nonquadratic source and cubic pair remainder by a parameter from zero to one, keeping the quadratic seed fixed.

The [unsubtracted run](whittaker-coherent-one-cut-35.json) reached an apparent target root \(a\simeq.21799455-.10764452i\), but its independent force residual was of order one. It is not a saddle. Its computed action is consequently excluded from pressure comparisons.

The [pole-subtracted run](whittaker-coherent-one-cut-pole-cleared-35.json) behaved as follows:

| Continuation parameter | Endpoint | Independent relative force residual | Nearest chord/divisor distance |
| --- | --- | --- | --- |
| 0.4 | \(.19347282-.06574997i\) | \(1.01\times10^{-5}\) | \(0.02285\) |
| 0.5 | \(.20044423-.07624831i\) | \(7.36\times10^{-5}\) | \(0.01672\) |
| 0.6 | \(.20864134-.08960583i\) | \(6.59\times10^{-4}\) | \(0.00949\) |
| 0.7 | \(.21819789-.10684486i\) | \(0.01738\) | \(0.000953\) |
| 0.8 | \(.23226002-.11532519i\) | \(0.09236\) | \(3.94\times10^{-6}\) |

The endpoint solver fails at the last row. A bounded [eight-seed target search](whittaker-coherent-one-cut-target-search-35.json) also stalls near the same vector-divisor direction; none of its roots passes the force test. The runs used at most approximately 160 MB, with the target search taking 11.5 seconds. These numerical failures locate a problem in the tested chord chart and continuation. They do not prove that a curved one-cut equilibrium or a different contributing saddle is absent.

## Curved-circle chart

The [global Möbius geometry](whittaker-complex-mobius-circle-35.md) provides inversion-invariant circles \(C_h\), centered at \(ih\) with radius \(\sqrt{1+h^2}\). Put

\[
b=\frac{h}{\sqrt{1+h^2}+1},\quad s=ib,\quad c=\frac{1-s}{1+s},
\quad T(x)=2\arctan\left(c\tan\frac{ax}{2}\right),
\]

where \(a,h\) are real. This parameterizes a symmetric arc of \(C_h\). Set \(W(x)=1+s^2+2s\cos(ax)\). The exact Haar identity is

\[
T'(x)\cot\frac{T(x)-T(y)}2
=a\cot\frac{a(x-y)}2-\frac{W'(x)}{W(x)}.
\tag{6}
\]

Consequently the pulled-back equation has the standard Cauchy singularity, analytic kernel

\[
a\left[\cot\frac{a(x-y)}2-\frac2{a(x-y)}\right]
+T'(x)\sum_{\ell\ge1}
\frac{2p^\ell\sin(T(x)-T(y))}
{(1-p^\ell e^{i(T(x)-T(y))})(1-p^\ell e^{-i(T(x)-T(y))})},
\]

and source \(2T'(x)S(T(x))+W'(x)/W(x)\). Fixed \((a,h)\) again gives a linear Fredholm problem; its complex mass equation supplies two real endpoint conditions. Global strict \(p\)-contractivity of \(C_h\) guarantees vector-divisor separation on every arc of that circle. This chart has not been numerically implemented in this batch.

An equivalent contour-native formulation uses

\[
\omega(z)=\int\frac{z+w}{z-w}\,d\mu(w),\quad
\omega(\infty)=1,\quad\omega(0)=-1.
\]

On the actual support,

\[
\boxed{\omega_+(z)+\omega_-(z)
+\sum_{\ell\ge1}[\omega(p^\ell z)+\omega(p^{-\ell}z)]
=-2zV'(z).}
\tag{7}
\]

The shifted terms are paired before summation. Their constants at zero and infinity cancel, and the remaining series converges normally when the shifted contours stay separated. Equation (7) retains all translated cuts and is suitable for the contour classes obscured by a flat-chord chart.

## What remains for a pressure theorem

A valid endpoint root and small numerical residual would still be insufficient. The [quadratic Gaussian continuation theorem](finite-beta-quadratic-gaussian-continuation-34.md) requires an exact holomorphic equilibrium transport, a uniform real coercivity estimate, and the stated regularity of the complete pulled-back interaction. The original full-circle exterior contribution and participation of the transported cycle must also be controlled. A fixed nonzero force error cannot be discarded as rank tends to infinity. No output here supplies those conditions at the physical target.

The completed advance is an exact Fredholm/endpoint and shifted-resolvent formulation for the full coherent kernel, together with a resolved numerical warning against the apparent straight-cut root. The curved admissible chart and the exact contour-native equation are the next constructive targets.
