# Joint Gaussian variation obstruction

Date: 2026-10-25. Batch 37. The exploration entry and authoritative question were read in full. Every exact Gaussian representation evaluated pointwise on the original gauge torus has a positive quadratic joint absolute norm at the physical target of [the complete Gaussian contour](one-nome-gaussian-contour-35.md). This statement allows general complex Gaussian cycles; it is not restricted to its paired rotations. The lower rate is greater than $0.47144437$. An optimal admissible paired rotation already attains the smallest possible first-mode positive coefficient, namely $\operatorname{Re}f_1$. Consequently enlarging that class of Gaussian cycles cannot remove this particular positive-envelope obstruction. The signed expectation of an intact determinant remains a different and viable target.

## Pointwise contraction

Let $f=(f_k)_{k\ge1}$ have $\sum_k|f_k|/k<\infty$, and set

\[
F_N(U)=\sum_{k\ge1}\frac{f_k}{k}|\operatorname{Tr}U^k|^2,
\qquad
C(f)=\prod_{k\ge1}(1-f_k).
\tag{1}
\]

For the physical sequences below the product converges and is nonzero. Suppose a measurable Gaussian-cycle representation, with all its complex densities included in $A_N$, obeys the pointwise identity

\[
\int_{\Gamma_N} A_N(U,\zeta)\,|d\zeta|
=C(f)e^{F_N(U)}.
\tag{2}
\]

The cycle and its parameterization need not be a paired circular Gaussian, and may depend on rank. A measurable family of cycles depending on $U$ also obeys the following estimate if (2) remains valid. Define its joint variation by

\[
\mathcal V_N
=\int_{U(N)}\int_{\Gamma_N}|A_N(U,\zeta)|\,|d\zeta|\,dU.
\tag{3}
\]

Infinite variation is allowed. The triangle inequality and Tonelli's theorem give the exact lower bound

\[
\boxed{\mathcal V_N\ge
|C(f)|\int_{U(N)}
\exp\left[\sum_{k\ge1}\frac{\operatorname{Re}f_k}{k}
|\operatorname{Tr}U^k|^2\right]dU.}
\tag{4}
\]

Thus this obstruction is already present in the modulus of the contracted gauge integrand. It does not depend on Gaussian coordinates, diagonal covariance, linearity of the cycle, or a particular inequality used to bound that cycle. The same bound holds on $SU(N)$: the integrand in (4) is invariant under common scalar multiplication, and normalized $U(N)$ Haar integration equals normalized $SU(N)$ integration for such an integrand. Rank-independent Cartan or stable-index factors do not change its quadratic rate.

## All-rank lower rate

For every mode $\ell\ge1$,

\[
\boxed{\liminf_{N\to\infty}\frac1{N^2}\log\mathcal V_N
\ge \frac{(\operatorname{Re}f_\ell-1)_+}{4\ell}.}
\tag{5}
\]

Here the limit runs through every integer rank. A direct Haar-volume proof suffices. For $0<a<1/2$, use the strictly positive smooth probability density

\[
\rho_{a,\ell}(\theta)=\frac{1+2a\cos(\ell\theta)}{2\pi}.
\tag{6}
\]

Its nonzero positive Fourier moments consist only of $\widehat\rho_\ell=a$. Choose its $N$ midpoint quantiles and integrate the eigenangles in disjoint boxes of width $N^{-3}$ around them. Since the density is bounded above and below, consecutive quantiles are separated by constants times $N^{-1}$. The Weyl factor, the box volumes, and $1/N!$ contribute

\[
\frac1{N^2}\log(\text{Haar mass of the boxes})
\longrightarrow
\iint\log|e^{i\theta}-e^{i\phi}|\rho_{a,\ell}(\theta)
\rho_{a,\ell}(\phi)\,d\theta\,d\phi
=-\frac{a^2}{\ell}.
\tag{7}
\]

For completeness, truncate the logarithmic kernel a fixed distance from its diagonal to obtain an ordinary quantile Riemann sum. Uniform quantile separation bounds the omitted near-diagonal sum by a constant times $\eta|\log\eta|+N^{-1}\log N$, which vanishes after $N\to\infty$ and then $\eta\downarrow0$. Moving inside the $N^{-3}$ boxes changes the unnormalized logarithmic Vandermonde by $O(\log N)$; their logarithmic volume and the factorial are $O(N\log N)$. Finally, the Fourier expansion of the logarithmic kernel gives the last equality in (7).

The normalized exponent in (4) converges uniformly on those boxes to $a^2\operatorname{Re}f_\ell/\ell$. The summability in (1) controls the full tail uniformly, since every normalized trace has modulus at most one. Thus (4) has lower rate $a^2(\operatorname{Re}f_\ell-1)/\ell$. Let $a\uparrow1/2$ when that coefficient is positive. The uniform density supplies rate zero otherwise. This proves (5) without a rank subsequence or a finite-mode replacement of the physical exponent.

More generally the same argument gives the lower variational functional

\[
\sum_{k\ge1}\frac{\operatorname{Re}f_k-1}{k}|\widehat\rho_k|^2
\tag{8}
\]

for any smooth strictly positive density. A single cosine is enough for the present conclusion.

## Exact physical target

Use the full sequence from [batch 35](one-nome-gaussian-contour-35.md):

\[
p=e^{-\theta/17-5\pi i/102},\quad q=p^{50},\quad
x=ie^{-\theta},\quad\theta=13/10,
\]

\[
h_k=\frac{3x^k-3x^{2k}-q^k(1-p^k)}{1-q^k},
\qquad f_k(s)=\frac{s^kh_k-p^k}{1-p^k},\quad0\le s\le1.
\tag{9}
\]

These sequences decay geometrically, uniformly on the activity segment. At its physical endpoint, the new interval calculation gives

\[
f_1(1)=2.88577749193645\ldots+6.48567409951163\ldots i,
\]

\[
\boxed{\liminf_{N\to\infty}N^{-2}\log\mathcal V_N
\ge\frac{\operatorname{Re}f_1(1)-1}{4}>0.47144437.}
\tag{10}
\]

Since $\operatorname{Re}f_1(s)$ is affine, the first-mode obstruction begins at the explicit activity

\[
s_c=
\frac{1-\operatorname{Re}[-p/(1-p)]}
{\operatorname{Re}[h_1/(1-p)]},
\qquad
0.62123856<s_c<0.62123857.
\tag{11}
\]

Equation (5) has a strictly positive first-mode right-hand side for every fixed $s>s_c$. No conclusion about other modes, confinement, or the signed index is made for $s\le s_c$.

The rational point of [the full-sector contour obstruction](global-dual-modulus-obstruction-36.md) has $p=9/10-i/4$, $x=(2/7)(99i/100)$ and $q=x^3/p$. Its complete first letter obeys $\operatorname{Re}f_1=2.89944693353273\ldots$, so (5) gives a joint-variation lower rate greater than $0.47486173$ there as well. This conclusion is conditional only on having a pointwise exact representation (2); no new Gaussian cycle at that second point is asserted.

## Optimal paired first-mode envelope

The paired one-mode representation uses

\[
\gamma=\frac f{1-f},\quad t=\kappa\gamma,\quad
\operatorname{Re}\kappa>0,\quad
\operatorname{Re}[\kappa(1+\gamma)]>0.
\tag{12}
\]

Taking its absolute value before the Gaussian integral gives the positive coefficient

\[
\beta(\kappa)=
\frac{|t|+\operatorname{Re}t}
{2\operatorname{Re}[\kappa(1+\gamma)]}.
\tag{13}
\]

Write $f=a+ib$ and, after a positive real scaling, $\kappa(1+\gamma)=1+iv$. Then

\[
\beta(\kappa)=\frac{|f|\sqrt{1+v^2}+a-bv}{2}
\ge\max(a,0).
\tag{14}
\]

The bound follows either from Cauchy–Schwarz or by minimizing the displayed function of $v$. For $a>0$, equality holds at $v=b/a$ whenever the cycle remains admissible. If

\[
D=\operatorname{Re}[f(1-f)]=a-a^2+b^2>0,
\tag{15}
\]

the admissible normalized choice

\[
\boxed{\kappa_*=\frac{f(1-f)}D,
\quad \operatorname{Re}\kappa_*=1,
\quad \operatorname{Re}[\kappa_*(1+\gamma)]=\frac aD>0,
\quad\beta(\kappa_*)=a}
\tag{16}
\]

attains it. At (9), $D>36.62203$ and

\[
\kappa_*=1-0.84503089952002\ldots i,
\qquad \operatorname{Re}[\kappa_*(1+\gamma)]>0.07879894.
\tag{17}
\]

This optimizes only the physical first-mode direct envelope. It does not assert that this new fixed rotation has the same activity-path or infinite-mode properties as the already certified batch-35 contour. Those properties are unnecessary for (10). The universal bound (4) shows that no larger class of Gaussian cycles can lower the joint variation below the original contracted modulus.

## Scope

The obstruction concerns $\int dU\int|A_N|$. It is not a lower bound on

\[
\int\left|\int A_N(U,\zeta)\,dU\right|\,|d\zeta|,
\tag{18}
\]

which retains the signed gauge integral before taking a modulus. In particular it does not bound the absolute expectation of the intact Hardy-complement determinant from below. The complete representation established in batch 35 remains valid, and direct signed determinant control, gauge-contour deformation, or a coupled gauge/Gaussian stationary analysis can still exploit cancellations lost in (3). Nor does (10) provide any lower bound for the signed index or its coefficient-window entropy.

The new result closes the proposed escape through general Gaussian cycles **while retaining a joint absolute bound on the original gauge torus**. It extends the earlier paired-rotation calculation and quantifies the all-rank loss. It directs the continued trace calculation toward integration order and signed contraction, rather than another positive Gaussian envelope.

## Author calculation

The [interval program](global-gaussian-variation-obstruction-37.py) certifies (10), (11), (15), (17), the optimal coefficient, and the rational-point rate. Its [output](global-gaussian-variation-obstruction-37.json) is generated by

```sh
uv run --with mpmath python research/n4-sym-index-dressed-entropy/work/global-gaussian-variation-obstruction-37.py
```

The analytic theorem above supplies the all-mode and all-rank statements; the program is not a finite-rank entropy extrapolation. New derivations await separate independent review.
