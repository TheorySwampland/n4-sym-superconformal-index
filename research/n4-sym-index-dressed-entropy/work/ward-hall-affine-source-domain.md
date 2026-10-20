# Affine Hall source comparison and its domain

An exact affine change of the complete mode source transports a complex Hall parameter to any auxiliary positive Hall parameter. It preserves the full Ward operator and every grand prefactor. Its positive-source domain nevertheless has an unavoidable loss: uniformly on \(|u|\le U<V<1\), a source disk of mass \(s\) is transported inside the positive comparison domain exactly when

$$
s^2+\frac{U^2}{V}<1.
\tag{1}
$$

Even as \(V\uparrow1\), this does not reach \(s\uparrow1\) at fixed \(U>0\). A bounded entire Schur-source example also shows that deforming the extraction contour cannot remove the degree-exponential loss using positive-real-part control alone. These are limitations of the comparison method, not obstructions to cancellation in the actual complete Ward trace. The deductions below await review.

## Complete source identity

Set \(q=0\) and write the complete source of [the general positive-parameter character estimate](ward-positive-parameter-character.md) as

$$
\mathcal F_u(A)
=\operatorname{Tr}(\Psi_A\mathsf R_\xi(0,u))
=Z_A(\xi;u)_\infty\sum_{N\ge0}\xi^N I_N(u,A),
\qquad
Z_A=\prod_{m\ge1}(1-A_m)^{-1},
\tag{2}
$$

where the complete Haar activity is

$$
a_m(u,A)=1-\frac{1-u^m}{1-A_m}.
\tag{3}
$$

For a real auxiliary parameter \(0\le V<1\), define

$$
\boxed{
B_m=\frac{V^m-u^m}{1-u^m}
+\frac{1-V^m}{1-u^m}A_m.
}
\tag{4}
$$

Equivalently, for plethystic alphabets,

$$
B=\frac{V-u}{1-u}+\frac{1-V}{1-u}A.
$$

Then \(a_m(V,B)=a_m(u,A)\) identically and

$$
\frac{Z_A}{Z_B}
=\prod_{m\ge1}\frac{1-V^m}{1-u^m}
=\frac{(V;V)_\infty}{(u;u)_\infty}.
$$

Consequently the full normalized source satisfies

$$
\boxed{
\mathcal F_u(A)
=\frac{(V;V)_\infty}{(u;u)_\infty}
\frac{(\xi;u)_\infty}{(\xi;V)_\infty}
\mathcal F_V(B).
}
\tag{5}
$$

This equality first holds wherever the displayed source and rank series converge absolutely, including the strict comparison domain below with \(|\xi|<1\). It then holds under analytic continuation wherever both sides are defined. The common \(1-\xi\) factors in the grand quotient cancel. All scalar products and their reciprocals are holomorphic and nonzero for \(|\xi|<1\), \(|u|<1\), and fixed \(0\le V<1\). Neither the grand quotient nor the scalar vacuum quotient may be omitted when estimating the transformation. Formula (5) is an exact interface to the positive-parameter theorem; it does not itself bound the induced transformation of Schur coefficients.

Put

$$
B_0=\frac{V-u}{1-u},\qquad C=\frac{1-V}{1-u},\qquad B=B_0+CA.
$$

The zero-source identity \(\mathcal F_u(0)=1\) evaluates the complete shifted normalization exactly:

$$
\mathcal F_V(B_0)
=\frac{(u;u)_\infty}{(V;V)_\infty}
\frac{(\xi;V)_\infty}{(\xi;u)_\infty}.
$$

Thus the same interface is the normalized complete shifted-source identity

$$
\boxed{
\mathcal F_u(A)=\frac{\mathcal F_V(B_0+CA)}{\mathcal F_V(B_0)}.
}
\tag{5a}
$$

Its denominator is explicit and invertible on the strict domain. The unresolved estimate is in the shifted numerator, not in an isolated eigenprojector.

## Schur transfer kernel

Write \(X_\lambda(V)=X_\lambda(\xi;0,V)\), and let \(*\) denote the internal Schur product, so that \(s_\eta*s_\mu=\sum_\nu g_{\eta\mu\nu}s_\nu\). The addition formula and internal Cauchy identity give

$$
s_\lambda[B_0+CA]
=\sum_{d\geq0}\sum_{\substack{\eta\vdash d\\\eta\subseteq\lambda}}
s_{\lambda/\eta}[B_0]
\sum_{\mu\vdash d}(s_\eta*s_\mu)[C]s_\mu[A].
\tag{5b}
$$

Consequently the character coefficients obey the exact transformation

$$
\boxed{
X_\mu(u)
=\frac1{\mathcal F_V(B_0)}
\sum_{\eta\vdash d}(s_\eta*s_\mu)[C]
\sum_{n\geq d}
\sum_{\substack{\lambda\vdash n\\\lambda\supseteq\eta}}
X_\lambda(V)s_{\lambda/\eta}[B_0],
\qquad \mu\vdash d.
}
\tag{5c}
$$

Here the inner bath sum is grouped by its total degree \(n\); no absolute summation over separate \(\lambda\) is asserted. One rigorous interpretation on \(|u|\le U<V<1\) is to insert \(z^n\), form the Taylor series at \(z=0\), and evaluate the resulting analytic function at \(z=1\). Indeed

$$
\left|\frac{V^m-u^m}{1-u^m}\right|<1
$$

for every mode: the difference of the squared denominator and numerator is \((1-V^m)(1+V^m-2\operatorname{Re}u^m)>0\). These bath modes decay geometrically. Hence the complete positive-parameter source is analytic for \(z\) in a disk of radius greater than one and for a small finite-alphabet perturbation of the bath. Extracting the fixed homogeneous source degree preserves that analyticity and proves convergence of the bath series with the stated grouping. The formula may otherwise be read by analytic continuation from this domain.

The internal factor is a Schur polynomial on the explicit virtual geometric alphabet \(C\), while the skew factor retains the complete bath shift \(B_0\). At the level of formal letters,

$$
C=(1+u+u^2+\cdots)-(V+Vu+Vu^2+\cdots),
$$

$$
B_0=(V+Vu+Vu^2+\cdots)-(u+u^2+u^3+\cdots).
$$

Thus (5c) separates a finite degree-\(d\) internal character contraction from an infinite, signed, complete bath sum. Absolute estimates for these factors separately need not preserve their cancellation. The positive all-character theorem supplies bounds for \(X_\lambda(V)\), but does not by itself bound this signed transformation on the required near-row character scale.

## One-mode disk

For one mode put \(M=1-u^m\), \(t=1-V^m>0\), so that \(B=1-t/M+(t/M)A\). On the disk \(|A|\le a\),

$$
\sup |B|=\frac{|M-t|+ta}{|M|}.
$$

Thus the exact strict condition for \(|B|<1\) is

$$
a<r_t(M):=\frac{|M|-|M-t|}{t}.
\tag{6}
$$

The supporting-line inequality for the Euclidean norm gives

$$
|M-t|\ge |M|-t\frac{\operatorname{Re}M}{|M|},
\qquad
\boxed{r_t(M)\le\frac{\operatorname{Re}M}{|M|}.}
\tag{7}
$$

The inequality is strict for \(\operatorname{Im}M\ne0\) and \(t>0\), while equality is approached as \(t\downarrow0\). This conclusion allows any positive auxiliary stiffness \(t\), not only a Hall stiffness \(1-V^m\).

The right side of (7) is exactly the direct modulus threshold. Indeed inversion sends \(|A|\le a<1\) to a disk and gives

$$
\min_{|A|\le a}\operatorname{Re}\frac{M}{1-A}
=\frac{\operatorname{Re}M-a|M|}{1-a^2}.
\tag{8}
$$

Therefore no exact positive-stiffness affine comparison can enlarge the direct damping disk. At a finite auxiliary radius it generally shrinks that disk.

## Uniform parameter disk

Suppose \(0<U\le V<1\). The sharp first-mode threshold is

$$
\boxed{
\min_{|u|\le U}
\frac{|1-u|-|V-u|}{1-V}
=\sqrt{1-\frac{U^2}{V}}.
}
\tag{9}
$$

For a derivation, first fix \(|u|=r\le U\) and put \(x=\operatorname{Re}u\). The two distances are

$$
R_1=\sqrt{1+r^2-2x},\qquad
R_V=\sqrt{V^2+r^2-2Vx}.
$$

An interior stationary point of \(R_1-R_V\) satisfies \(R_V=VR_1\), hence

$$
x=\frac{r^2(1+V)}{2V},\qquad
R_1=\sqrt{1-r^2/V}.
$$

This point lies in \([-r,r]\) because \(r\le V<1\). It is the minimum: the endpoint ratios are one and this is the only interior stationary point. The resulting value \(\sqrt{1-r^2/V}\) decreases with \(r\), proving (9). At \(r=U\), either sign of the corresponding imaginary part attains the minimum.

Applying (9) to \(u^m,V^m\), which have radii \(U^m,V^m\), gives the mode threshold

$$
a_m<\sqrt{1-(U^2/V)^m}.
\tag{10}
$$

For a supersymmetric source

$$
A_m=p_m(X)+(-1)^{m-1}p_m(Y),
\qquad
s=\sum_i|x_i|+\sum_j|y_j|<1,
$$

we have \(|A_m|\le s^m\). Condition (1) implies (10) for every mode, since

$$
s^{2m}+(U^2/V)^m\le(s^2+U^2/V)^m<1.
$$

It is also necessary for a uniform strict bound over all source phases and \(|u|\le U\): at the first mode, any value \(A_1=se^{i\theta}\) is achieved by aligning all alphabet phases. Thus the first-mode disk maximizer in (6) lies on every such full source torus. The transformed modes still decay geometrically, so all positive-source products converge inside (1).

For comparison, the optimal direct modulus disk from [the complex thermal-domain estimate](ward-complex-thermal-domain.md), specialized to \(q=0\), is

$$
s^2+U^2<1.
\tag{11}
$$

The limit \(V\uparrow1\) approaches (11) and never removes it. Hence the usual Frobenius source choice \(s=e^{-c/\sqrt d}\), which preserves partition-scale degree growth, is unavailable at any fixed \(U>0\) under this comparison.

## Contour limitation

The loss is not merely an artifact of circular contours if the only available input is uniform boundedness on the positive-real-part domain. Fix \(|u|<1\) with \(\operatorname{Im}u\ne0\), and put

$$
c=1-u,
\qquad
r_* =\frac{\operatorname{Re}c}{|c|}<1,
\qquad
z_* =\frac{\operatorname{Re}c}{\overline c},
\qquad |z_*|=r_*.
$$

The necessary first-mode condition is exactly

$$
\operatorname{Re}\frac{c}{1-A_1}>0
\quad\Longleftrightarrow\quad
\operatorname{Re}(A_1/z_*)<1.
\tag{12}
$$

For every integer \(d\ge1\), the entire formal symmetric-function source

$$
F_d(A)=\exp\bigl[d(A_1/z_*-1)\bigr]
\tag{13}
$$

has modulus at most one throughout this half-plane, and therefore throughout the smaller domain where all mode stiffnesses have positive real part. Since

$$
A_1^d=p_1[A]^d=\sum_{\mu\vdash d}\dim\mu\,s_\mu[A],
$$

its homogeneous degree-\(d\) Schur coefficient obeys

$$
\boxed{
\frac{|[s_\mu]F_d|}{\dim\mu}
=\frac{e^{-d}d^d}{d!\,r_*^d}
\sim\frac{r_*^{-d}}{\sqrt{2\pi d}},
\qquad \mu\vdash d.
}
\tag{14}
$$

Thus a subexponential degree bound cannot follow from this boundedness input alone, even for rows or fixed tails. The counterexample is entire and applies to arbitrary valid coefficient-extraction cycles, including coupled or degree-dependent cycles. It makes no assertion that the actual Haar source equals or dominates (13). A successful contour argument for that source must use additional structure or cancellation beyond the positive-real-part bound.

## Remaining interface

Equation (5) retains exactly the cancellations that a positive comparison estimate may later lose. It can be used for a signed analysis of the induced Schur-coefficient transformation, but applying only the existing positive all-character theorem does not supply the needed parameter-uniform tail estimate. The sharp domain loss (1) and the bounded-source example (14) identify why an auxiliary positive radius or contour deformation alone cannot finish that step.
