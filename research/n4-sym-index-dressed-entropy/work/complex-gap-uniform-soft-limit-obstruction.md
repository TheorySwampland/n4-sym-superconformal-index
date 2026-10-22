# Obstruction to a uniform regular soft-gap limit

Date: 2026-10-22. The exclusion of every finite straight-gap winding has a consequence for approximation by the original saddle equations: a mass-normalized soft profile cannot have uniformly bounded analytic coefficients, a gap parameter in a compact subset of \(\operatorname{Re}a>0\), and a residual tending to zero for the full reduced kernel. This statement does not invert the Fredholm operator, so a possible resonance cannot supply an exception within the same bounded regular class.

The theorem is a compactness consequence of [the all-straight-winding exclusion](complex-gap-all-straight-winding-exclusion.md), with the exact mass, intercept, and kernel retained. Its application to finite fugacity is conditional on the stated matched expansion producing the corresponding reduced residual.

## Exact reduced defect

The full inverse kernel is

$$
G(s)=-\frac1{2\pi^2s^2}+g(s),
\qquad
G(s)=\frac{s^2-8}{64}\operatorname{csch}^2\frac{\pi s}{2}
-\frac{s}{16\pi}\coth\frac{\pi s}{2}.
\tag{1}
$$

Use the even expansion

$$
W(ax)=\sqrt{1-x^2}\sum_{n\in2\mathbb Z_{\ge0}}c_nU_n(x),
\qquad -1\le x\le1.
\tag{2}
$$

The [exact finite-gap equations](complex-gap-fredholm.md) are

$$
\frac{n+1}{2\pi a}c_n
+a\sum_{j\in2\mathbb Z_{\ge0}}\mathsf M_{nj}(a)c_j
=-B\delta_{n0},
\tag{3}
$$

where

$$
\mathsf M_{nj}(a)=\frac2\pi
\int_{-1}^1\int_{-1}^1
\sqrt{1-x^2}\sqrt{1-y^2}\,
U_n(x)g(a(x-y))U_j(y)\,dx\,dy.
\tag{4}
$$

The physical matching mass is \(M=-16/\pi\). Its defect and the soft-endpoint defect are respectively

$$
\mathfrak m(a,c)=\frac{\pi a}{2}c_0-M,
\qquad
\mathfrak s(c)=\sum_{n\in2\mathbb Z_{\ge0}}(n+1)c_n.
\tag{5}
$$

The same endpoint defect applies at both endpoints by evenness. Define the high-mode force residual

$$
\mathfrak e_n(a,c)=\frac{n+1}{2\pi a}c_n
+a\sum_{j\in2\mathbb Z_{\ge0}}\mathsf M_{nj}(a)c_j,
\qquad n=2,4,6,\ldots.
\tag{6}
$$

There is no imposed zero-intercept condition. Once \((a,c)\) is specified, the unique intercept compatible with the zeroth equation is

$$
B=-\frac{c_0}{2\pi a}
-a\sum_j\mathsf M_{0j}(a)c_j.
\tag{7}
$$

Thus omitting \(B\) from (6) removes an auxiliary unknown exactly, rather than imposing an additional physical normalization.

## Uniform residual gap

Fix a compact set \(K\Subset\{\operatorname{Re}a>0\}\), a number \(\rho>1\), and \(C<\infty\). On even coefficient sequences use

$$
\|c\|_\rho=\sum_{n\in2\mathbb Z_{\ge0}}\rho^n|c_n|.
\tag{8}
$$

**Proposition.** There exists \(\delta=\delta(K,\rho,C)>0\) such that

$$
\boxed{
|\mathfrak m(a,c)|+|\mathfrak s(c)|
+\|\mathfrak e(a,c)\|_{\ell^2}
\ge\delta
\quad\text{whenever }a\in K,\ \|c\|_\rho\le C.}
\tag{9}
$$

No effective numerical value of \(\delta\) is asserted.

To prove the proposition, suppose the left side tends to zero along \((a_k,c^{(k)})\). After passing to a subsequence, \(a_k\to a_*\in K\). For any \(1<\rho'<\rho\), the bounded ball in (8) is compact in the \(\rho'\)-weighted norm: truncate the sequences at a fixed degree, use finite-dimensional compactness, and bound the remaining \(\rho'\)-weighted tail by \(C(\rho'/\rho)^N\). Hence \(c^{(k)}\to c^*\) in that weaker norm. Fatou's inequality retains \(\|c^*\|_\rho\le C\).

The matrix in (4) is uniformly analytic near the real integration square for \(a\in K\). Indeed a nonzero matter pole would require \(a(x-y)=2i\ell\), \(\ell\ne0\), which is impossible for real \(x,y\) and \(\operatorname{Re}a>0\). Compactness gives a common positive separation from those poles and therefore a common complex neighborhood of the square. Its Chebyshev coefficients decay geometrically, uniformly on \(K\). The diagonal term in (6), the smoothing matrix term, and the two functionals in (5) are consequently continuous under the above convergence.

The limit satisfies

$$
\mathfrak m(a_*,c^*)=0,\qquad
\mathfrak s(c^*)=0,\qquad
\mathfrak e(a_*,c^*)=0.
\tag{10}
$$

The analytic function \(\psi(x)=\sum_n c_n^*U_n(x)\) has \(\psi(1)=\psi(-1)=0\). It therefore factors as \((1-x^2)F(x)\), with \(F\) analytic in a neighborhood of the interval. Equation (2) gives a regular soft potential

$$
W(a_*x)=(1-x^2)^{3/2}F(x).
$$

Its mass is the fixed nonzero \(M\). With the finite intercept (7), all equations (3) hold. The convergent Chebyshev representation and the exact finite-part identity then recover the full reduced integral equation. This is the regular normalized soft solution excluded by the all-straight-winding theorem, a contradiction. This proves (9).

The proof makes no claim that the high-mode Fredholm matrix is invertible. If it is singular at a proposed limiting parameter, (10) would still be an actual finite regular solution of the original equations and would still be excluded. An unbounded pole of the normalized solution instead violates the boundedness assumption (8).

## Conditional implication for the original layer

In [the untruncated boundary-layer reduction](complex-layer-symbol.md), the closing endpoint is scaled as

$$
\rho(\pi+\beta s)=\beta v_\pi(s)+o(\beta),
\qquad a=\frac{\pi-\theta_0}{\beta},
\tag{11}
$$

with an occupied central patch and an even endpoint profile. The exact elimination of the central profile gives the full scalar symbol

$$
\widehat K(k)=\frac{8\pi\sinh^3k}{k\cosh3k}.
\tag{12}
$$

Matching the outer slope fixes the mass in (5); the outer constant correction leaves precisely the intercept (7). Suppose a sequence of actual finite-fugacity saddle equations has this reduction with residual tending to zero in the norm of (9), and its proposed soft layer has \(a\in K\) and the uniform bound (8). Then (9) contradicts that reduction. Such a sequence cannot exist with all these properties simultaneously.

Consequently a regular soft saddle approximation cannot be repaired merely by increasing a Fourier cutoff while preserving a bounded analytic layer at a finite right-half-plane gap. At least one of the controlled assumptions must fail: the scaled gap leaves every such compact set, the analytic profile norm diverges, the soft endpoint class changes, or the actual pole/contour or occupied-center continuation invalidates the stated scalar reduction. This is a disjunction forced by the theorem; it is not an existence claim for any alternative.

The statement also distinguishes a failed regular limit from a vanishing mass. The mass is fixed by the outer slope and cannot be sent to zero to bypass (9). Allowing an arbitrary intercept likewise cannot help, because (7) already includes that freedom.

## Force required to retain a hard edge

The simplest endpoint relaxation keeps one symmetric gap and allows its potential to have a nonzero leading square-root coefficient

$$
W(s)=A_{\rm e}(a)\sqrt{a-s}+O((a-s)^{3/2}).
\tag{13}
$$

It produces an inverse-square-root occupied density, rather than a regular soft edge. The [hard-edge accessory calculation](complex-gap-hard-edge-accessory.md) gives the additional algebraic condition and the generic genus-one connection for this class. It does not itself supply an endpoint constraint in the original contour problem.

There is an exact necessary endpoint force. Consider the dual quadratic functional

$$
\mathcal J_a[W,B]
=\frac12\operatorname{FP}\int_{\Gamma_a}\int_{\Gamma_a}
W(s)G(s-t)W(t)\,ds\,dt
+B\left(\int_{\Gamma_a}W-M\right).
\tag{14}
$$

Its variation at fixed gap is precisely the reduced equation and its mass constraint. Along a differentiable regular fixed-mass branch,

$$
\mathcal J_{\rm on}(a)=-\frac M2B(a).
$$

The exact [shape derivative](complex-gap-fredholm.md#shape-derivative-with-the-intercept-retained), which retains both symmetric endpoints, is

$$
M B'(a)=\frac{A_{\rm e}(a)^2}{4}.
$$

Consequently

$$
\boxed{
\mathcal J_{\rm on}'(a)=-\frac{A_{\rm e}(a)^2}{8}
=-\frac{M^2}{\pi^2a^3}\mathcal S(a)^2.}
\tag{15}
$$

Here \(\mathcal S=\sum_n(n+1)c_n/c_0\), and
\(A_{\rm e}=2\sqrt2M\mathcal S/(\pi a^{3/2})\). Thus a nonzero hard-edge amplitude is not a free stationary endpoint of this same reduced functional, even for complex \(a\). An independently supplied analytic endpoint term \(\Phi(a)\) would have to satisfy the exact balance

$$
\boxed{\Phi'(a)=\frac{A_{\rm e}(a)^2}{8}
=\frac{256}{\pi^4a^3}\mathcal S(a)^2}
\tag{16}
$$

at the physical mass \(M=-16/\pi\), or an actual contour constraint must remove that endpoint variation. No such term is introduced by the scalar reduction itself. A pole attachment, a residue contribution, or an imposed boundary would have to provide it explicitly. Equation (16) is the minimal force condition for the computed hard-edge candidate; it is not a proposed modification of the original index.

## Exact-index obligation that remains

This obstruction is a statement about a particular matched saddle limit. The original problem concerns the absolute norm of coefficients after the exact signed gauge integral has been evaluated. The current fixed-radius pressure strategy, for example, expands

$$
\mathcal I_N(t,u,vw,v)=\sum_{r\ge0}v^rH_{N,r}(t,u,w)
$$

and still requires control of the complete signed thermal coefficients. One sufficient input is

$$
\|H_{N,r}\|_{Q,U,W}
\le A_{\theta,N}C_\theta^r
\binom{N^2+r-1}{r},
\qquad
\limsup_{N\to\infty}N^{-2}\log A_{\theta,N}\le0,
\tag{17}
$$

with a sufficiently controlled source constant \(C_\theta\) at the actual admissible radii. The [positive-pressure criterion](corner-positive-pressure-criterion.md) states exactly how such an estimate would produce a fixed interior coefficient-window consequence.

Neither the absence of the regular soft layer nor the residual bound (9) controls the norm in (13). The latter contains the full source, all contributing contour sectors, and their internal signed combinations before the coefficient absolute values. There is no operation in the reduced gap equation that supplies that complete signed estimate. The new theorem removes a uniform regular saddle construction from consideration while leaving this precise original-index obligation intact.
