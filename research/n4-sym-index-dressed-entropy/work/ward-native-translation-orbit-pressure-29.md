# Translation orbit and its completed heat pressure

Date: 2026-10-23. All common Fourier translations in the fermionic representation can be summed exactly before the geometric heat deformation is estimated. This yields an ordinary Schur-shape expansion of the complete native packet. The contiguous occupation orbit has a simple product coefficient tending to one. On an explicit point of the fixed physical corner torus, its fully completed heat contraction has positive quadratic rank pressure of order $\theta$, although the complete native vacuum has zero pressure. Thus summing both heat signs and every common translation does not justify taking absolute values of the remaining occupation-shape sum. This obstruction concerns the balanced reference with its original thermal variable; a different balanced reference can improve this particular witness. No counterexample to the entropy proposition follows. The derivation awaits separate review.

## Exact orbit grouping

Use the full signed determinant formula from [the fermionic source](ward-native-fermi-coherent-source-27.md). Put

$$
v=uw,\qquad h=qv=quw,\qquad
P=(h;h)_\infty,\qquad
d_m=\frac{u^m(1-q^m)(1-w^m)}{1-h^m}.
\tag{1}
$$

All three physical parameters are strict. The reference Fourier kernel has eigenvalues $q^n/(1-ah^n)$, and the completed heat insertion on an occupation set $\mathcal O\subset\mathbb Z$, $|\mathcal O|=N$, is

$$
J_{\mathcal O,r}(\mathbf d)
=\frac1{N!}\int_{\mathbb T^N}
|p_1(Z)|^{2r}
\exp\left(\sum_{m\ge1}\frac{d_m}{m}|p_m(Z)|^2\right)
\left|\det[z_i^n]_{i,n\in\mathcal O}\right|^2
\prod_i\frac{dz_i}{2\pi iz_i}.
\tag{2}
$$

Here the absolute squares denote the actual torus relation $p_{-m}=\overline{p_m}$ and the Slater determinant. The coefficients $d_m$ themselves may be complex; (2) is a signed analytic heat contraction, not its modulus. It includes both inverse heat factors of the physical deformation.

For every integer $k$, multiplication of the Slater determinant by $\prod_i z_i^k$ gives

$$
J_{\mathcal O+k,r}(\mathbf d)=J_{\mathcal O,r}(\mathbf d).
\tag{3}
$$

Choose the unique representative of a translation orbit

$$
0=n_0<n_1<\cdots<n_{N-1}.
$$

Equivalently, define a determinant-reduced partition $\lambda$ by

$$
\lambda_{N-j}=n_j-j\quad(0\le j<N),
\qquad \lambda_N=0,
\qquad |\lambda|=\sum_jn_j-\frac{N(N-1)}2.
\tag{4}
$$

The Slater alternant is the Vandermonde times $s_\lambda$, so the common orbit insertion becomes

$$
J_{\lambda,r}(\mathbf d)
=\int_{U(N)}|p_1(Z)|^{2r}|s_\lambda(Z)|^2
\exp\left(\sum_{m\ge1}\frac{d_m}{m}|p_m(Z)|^2\right)dU.
\tag{5}
$$

The auxiliary crossing $a\to1$ pins Fourier level zero. An orbit has exactly $N$ translates containing zero, namely the shifts $-n_i$. Their regular eigenvalue products are

$$
\prod_{j\ne i}\frac{q^{n_j-n_i}}{1-h^{n_j-n_i}}.
$$

Summing these $N$ terms, while retaining the normalization $P^{-1}$ of the native packet, yields the exact orbit coefficient

$$
\boxed{
\mathsf W_{N,\lambda}(q,v)
=\frac{Pq^{|\lambda|}}{\theta(q^N;h)}
\sum_{i=0}^{N-1}
\frac{q^{-Nn_i}}
{\displaystyle\prod_{j\ne i}(1-h^{n_j-n_i})}.
}
\tag{6}
$$

Consequently the full physical scalar packet is

$$
\boxed{
\mathcal S_{N,r}(q,quw,u)
=\sum_{\lambda_N=0}
\mathsf W_{N,\lambda}(q,uw)
J_{\lambda,r}(\mathbf d).
}
\tag{7}
$$

This is a complete shape sum. Each shape contains all common Fourier translations, not just one pinned occupation. At generic parameters the grouping is justified by the absolute fixed-rank convergence of the exterior trace and the bounded torus heat insertion. The formula then continues across its removable presentation divisors.

For clarity, the apparent zeros of $\theta(q^N;h)$ in the strict annulus $|h|<|q|<1$ occur at $q^N=h^k$ with $1\le k\le N-1$. Write $x_i=h^{n_i}$. At that locus the finite sum in (6) equals

$$
\sum_i\frac{x_i^{N-1-k}}{\prod_{j\ne i}(x_i-x_j)}=0,
\tag{8}
$$

by polynomial interpolation. Thus the numerator carries the necessary zero before any norm is taken. Equation (6) is understood by removable continuation there; its denominator is not a separate cost.

## Complete contiguous orbit

For the empty shape, $n_i=i$. The finite orbit sum is elementary:

$$
\begin{aligned}
\sum_{i=0}^{N-1}
\frac{q^{-Ni}}{\prod_{j\ne i}(1-h^{j-i})}
&=\frac1{(h;h)_{N-1}}
\sum_{i=0}^{N-1}(-1)^ih^{i(i-1)/2}
{N-1\brack i}_h(hq^{-N})^i\\
&=\frac{(h/q^N;h)_{N-1}}{(h;h)_{N-1}}.
\end{aligned}
\tag{9}
$$

The finite $q$-binomial identity in (9) performs the signed sum of the translated occupied levels. Combining it with $\theta(q^N;h)=(q^N;h)_\infty(h/q^N;h)_\infty$ cancels the whole exposed theta quotient and gives

$$
\boxed{
\mathsf W_{N,\varnothing}(q,v)
=\frac{(h^N;h)_\infty}
{(q^N;h)_\infty(v^N;h)_\infty}.
}
\tag{10}
$$

For every fixed strict $(q,v)$, this coefficient tends to one exponentially in rank. For example its analytic logarithm, chosen to vanish at infinite rank, is

$$
\log\mathsf W_{N,\varnothing}
=\sum_{m\ge1}
\frac{q^{Nm}+v^{Nm}-h^{Nm}}{m(1-h^m)}.
\tag{11}
$$

The complete orbit contribution is therefore

$$
\mathsf W_{N,\varnothing}(q,uw)
\int_{U(N)}|p_1(Z)|^{2r}
\exp\left(\sum_{m\ge1}\frac{d_m}{m}|p_m(Z)|^2\right)dU.
\tag{12}
$$

No common-translation cancellation remains to be recovered inside (12).

## A fixed physical corner point

Use the radii of [the positive-pressure criterion](corner-positive-pressure-criterion.md). Fix $c>0$, $\kappa>1$, and a sufficiently large finite $\theta$, and put

$$
\beta=\frac c\theta,\qquad
\eta=\theta^{-\kappa}<\beta,\qquad
Q=U=e^{-\eta/2},\qquad
W=e^{\eta-\beta},\qquad H=QUW=e^{-\beta}.
\tag{13}
$$

All these numbers are fixed before the rank limit. Choose the actual point of that coefficient torus

$$
q=-Q,\qquad u=U,\qquad w=-W,
\qquad v=-UW,\qquad h=H>0.
\tag{14}
$$

The full residual activities in (1) are now real and positive:

$$
d_m=
\begin{cases}
\displaystyle\frac{U^m(1+Q^m)(1+W^m)}{1-H^m},&m\text{ odd},\\[2mm]
\displaystyle\frac{U^m(1-Q^m)(1-W^m)}{1-H^m},&m\text{ even}.
\end{cases}
\tag{15}
$$

In particular

$$
d_1=\frac{U(1+Q)(1+W)}{1-H}
=\frac4\beta+O(1)
\qquad(\theta\to\infty).
\tag{16}
$$

The $O(1)$ assertion uses $\eta=o(\beta)$; all numerator corrections divided by $\beta$ stay bounded. Equation (10) is positive real at (14), at both even and odd ranks, and tends to one.

## Completed heat lower bound

Take $r=0$ in (12). Its Haar integral is positive. For $0<\varepsilon<1/2$, use the product trial density whose one-angle density is

$$
\frac{1+2\varepsilon\cos\varphi}{2\pi}.
$$

Its only nonzero positive Fourier moment is $\mu_1=\varepsilon$. Jensen's inequality in the Weyl integral gives

$$
\begin{aligned}
\log J_{\varnothing,0}(\mathbf d)
\ge{}&N(N-1)(d_1-1)\varepsilon^2
 +N\sum_{m\ge1}\frac{d_m}{m}\\
&-N\operatorname{Ent}(\mu\mid\text{flat})-\log N!.
\end{aligned}
\tag{17}
$$

Indeed, the averaged logarithmic Vandermonde contributes $-N(N-1)\varepsilon^2$, while the double-trace activity contributes $N\sum_m d_m/m+N(N-1)d_1\varepsilon^2$. The logarithmic collision singularity is integrable against this smooth positive trial density. All activity sums converge at the fixed strict parameters.

Using $\varepsilon=1/4$, equations (10) and (17) prove

$$
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\left|
\mathsf W_{N,\varnothing}(q,v)
J_{\varnothing,0}(\mathbf d)\right|
\ge\frac{d_1-1}{16}>0
}
\tag{18}
$$

for every sufficiently large fixed $\theta$. In the corner limit, the lower bound is

$$
\frac{d_1-1}{16}
=\frac{\theta}{4c}+O(1).
\tag{19}
$$

This is an actual contribution with the entire signed heat product already applied. It is stronger than a positive-pressure bound on an uncontracted heat majorant.

In particular, the complete orbit total variation

$$
\mathcal V_N^{\rm orb}
=\sum_{\lambda_N=0}
\left|\mathsf W_{N,\lambda}(q,v)J_{\lambda,0}(\mathbf d)\right|
$$

has the same lower bound (18). A common subquadratic rank prefactor cannot bound this total variation, even for the unmarked packet. Since the witness is a point of the full prescribed parameter torus, a joint coefficient majorant that estimates these orbit terms independently cannot avoid the obstruction by phase restriction.

## Cancellation in the actual vacuum

At the same point (14), the complete original activity is real and strictly below one in every mode:

$$
f_m=1-\frac{(1-(-Q)^m)(1-U^m)}{1-H^m}<1.
\tag{20}
$$

Set $\gamma_m=\max(f_m,0)$. Both $f_m$ and $\gamma_m$ decay exponentially in $m$, and $\gamma_m<1$. The exact native vacuum therefore obeys the rank-independent bound

$$
0<\mathcal S_{N,0}(q,h,u)
\le\frac1{(H;H)_\infty}
\prod_{m\ge1}(1-\gamma_m)^{-1}<\infty.
\tag{21}
$$

This follows from the Haar moment inequality after expanding the nonnegative activities $\gamma_m$. Jensen's inequality with Haar measure also gives the positive rank-independent lower bound

$$
\mathcal S_{N,0}(q,h,u)
\ge\frac1{(H;H)_\infty}
\exp\left(-\sum_{m\ge1}|f_m|\right)>0,
\tag{22}
$$

because $\int|p_m|^2dU=\min(N,m)\le m$. Hence its actual quadratic logarithmic rate is zero.

Equations (18) and (21)–(22) display a concrete cancellation requirement in the exact representation (7): the positive contiguous-orbit contribution has exponentially larger size than the full answer. Contributions from other determinant-reduced Schur shapes must cancel it to quadratic exponential accuracy. This is not an inference from an upper estimate, an omitted translation, or an unsigned replacement of the heat kernel.

More precisely, let $A_N=\mathsf W_{N,\varnothing}J_{\varnothing,0}>0$ and let $R_N$ be the complete signed sum of all nonempty shapes in (7). With $p=(d_1-1)/16>0$, the explicit Jensen bound and (21) imply

$$
\boxed{
\frac{R_N}{A_N}
=-1+O\!\left(e^{-pN^2+O(N\log N)}\right).
}
\tag{22a}
$$

Thus the nonempty-shape complement is negative for every sufficiently large rank and has the same positive quadratic lower rate as $A_N$. It is an essential signed tail of this exact representation, not a perturbatively small correction to the contiguous orbit.

## Reference dependence and scope

The obstruction applies to the balanced reference $(q,v)=(q,uw)$ used in (1), which keeps the original thermal variable. It is not a theorem that every choice of a free reference has the same cost. At the particular witness (14), exchanging $q$ and $u$ uses the positive balanced pair $(u,qw)=(U,QW)$ and residual

$$
\widetilde d_m
=\frac{q^m(1-u^m)(1-w^m)}{1-h^m}.
\tag{23}
$$

Its odd modes are negative. Its even modes satisfy

$$
0\le\widetilde d_m
\le Q^m(1-U^m),\qquad m\text{ even},
$$

since $(1-W^m)/(1-H^m)\le1$. For $Q=U$ this gives

$$
\sum_{m\ge1}\frac{(\widetilde d_m)_+}{m}
\le\frac12\log(1+Q^2)<\frac12\log2.
\tag{24}
$$

Thus the second reference removes the order-$\theta$ loss of this witness. Its remaining positive heat estimate is still not the required vanishing corner pressure, and (24) is only at this specified phase point, not a bound on the entire independent coefficient torus. A phase-adapted reference or a complete signed shape contraction remains a possible route.

The new exact objects are the translation-orbit coefficient (6), its pole cancellation (8), and the contiguous product (10). The new fixed-radius limitation is (18): completing each heat insertion and each common translation still leaves a large shape sum whose signs matter at leading rank order. Neither this limitation nor the zero-pressure native vacuum estimate proves a full mixed-source bound or decides the entropy equality.
