# The full-source cost of one cap eigenvalue

Date: 2026-10-20. The descending cap of the explicit physical representative has a strictly positive full-source interaction cost against the triangular core at every point except its endpoints. The cost is an explicit piecewise quadratic function. It vanishes quadratically at the endpoints, consistently with the nonzero cap subcurrent in [finite-beta-unsuppressed-cap.md](finite-beta-unsuppressed-cap.md).

This gives an actual finite-rank one-outlier estimate on cap points where the coupled physical representative agrees with its product radial graph. The loss is of order \(K\), not \(K^2\), for a core of size \(K\). It does not control a positive fraction of cap variables, their mutual interaction, capture currents, or signed integration over the endpoint layer.

## Parameter and potential

Set

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\pi}{5},\qquad
L=-\beta-i\gamma,\qquad
p=e^L,\qquad
\nu=\frac{\sqrt{15}}4.
\tag{1}
$$

The zero-regulator flavor parameters are \(t_0=e^{2i\gamma}\) and \(v_0=pe^{4i\gamma}\), with \(t_0v_0^2=p^2\). Use the full pair factor

$$
W_0(x)=
\frac{\Gamma_e(t_0x;p,p)\Gamma_e(t_0/x;p,p)
\Gamma_e(v_0x;p,p)^2\Gamma_e(v_0/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)}.
\tag{2}
$$

Let

$$
k(u)=\log|W_0(p^u)|,\qquad
V(u)=\int_{-1}^{1}(1-|s|)\,k(u-s)\,ds.
\tag{3}
$$

At a divisor crossing, the logarithmic singularity in (3) is integrated in the ordinary locally integrable sense. No principal-value prescription is needed for the potential itself.

The integer-period identity of the full kernel is

$$
W_0(px)W_0(p^{-1}x)=W_0(x)^2.
\tag{4}
$$

Therefore, as distributions,

$$
\partial_x^2 V(x+iy)
=k(x+1+iy)-2k(x+iy)+k(x-1+iy)=0.
\tag{5}
$$

Thus \(V(x+iy)=a(y)x+b(y)\). Since \(W_0(x)=W_0(x^{-1})\), the function \(V(x)\) on the real axis is even and affine, hence constant. Write

$$
V(x)=B,\qquad x\in\mathbb R.
\tag{6}
$$

The raw grid-weight result in [finite-beta-basic-bethe-sector.md](finite-beta-basic-bethe-sector.md), together with the triangular lift assignment in [finite-beta-coherent-lift-patch.md](finite-beta-coherent-lift-patch.md), identifies \(B=3\beta\). Indeed, the logarithmic singularity is uniformly integrable along those grids, their pair action tends to \(3\beta/2\), and the triangular potential is constant. The difference calculation below does not require this normalization.

## Winding in the central strip

Define

$$
R(x)=
-x\frac{\theta(t_0x;p)\theta(v_0x;p)^2}
{\theta(t_0/x;p)\theta(v_0/x;p)^2}.
\tag{7}
$$

Then \(R(px)=R(x)\), \(R(x^{-1})=R(x)^{-1}\), and

$$
V(u+1)-V(u)
=\int_0^1\log|R(p^{r+iy})|\,dr
=a(y).
\tag{8}
$$

The first equality uses the fact that the triangular weight folds to the uniform measure modulo one.

The winding of \(r\mapsto R(p^r)\), \(0\le r\le1\), is exactly one. This can be checked without numerical phase tracking. Continue the theta logarithms along each segment, and write \(\Delta_\pm(a)\) for the increment of \(\log\theta(ap^{\pm r};p)\). The product for theta gives

$$
\begin{array}{c|cc}
a&\Delta_+(a)&\Delta_-(a)\\ \hline
t_0&3\pi i/5&\beta-2\pi i/5\\
v_0&\beta+2\pi i/5&-\pi i/5 .
\end{array}
\tag{9}
$$

For example, these increments follow by telescoping the products into the continued logarithms of \((1-a^{-1})/(1-a)\) and \((1-a/p)/(1-p/a)\), respectively. None of the four paths meets a theta zero. Consequently,

$$
L+\Delta_+(t_0)-\Delta_-(t_0)
+2\Delta_+(v_0)-2\Delta_-(v_0)=2\pi i.
\tag{10}
$$

There is no zero or pole of \(R(p^u)\) in \(|\operatorname{Im}u|<\nu\). Differentiating the mean in (8) therefore gives

$$
a'(y)=-2\pi,\qquad a(0)=0.
\tag{11}
$$

The vector factor is exactly \(-x^{-1}\theta(x;p)^2\). Its double-zero row on \(y=0\) contributes \(4\pi\delta(y)\) to the Laplacian of \(V\). Evenness under \(u\mapsto-u\), continuity, and (11) now determine the potential in the central strip:

$$
\boxed{
V(x+iy)=B-2\pi xy+2\pi|y|,
\qquad |y|<\nu.}
\tag{12}
$$

This is a logarithmic-modulus potential. Equation (12) does not say that the corresponding complex phase is constant.

## Divisor row

The logarithmic periods and flavor positions are

$$
\omega=\frac{2\pi i}{L}=-\frac{15}{4}-5i\nu,\qquad
a_t=-\frac{\log t_0}{L}=\frac34+i\nu,\qquad
a_v=-\frac{\log v_0}{L}=\frac12+2i\nu.
\tag{13}
$$

The signed divisor multiplicity of \(\Gamma_e(p^{u-a};p,p)\) at \(u=a+n\), \(n\in\mathbb Z\), is \(n-1\): negative multiplicity denotes a pole. The triangular convolution interpolates this affine sequence exactly:

$$
\sum_{n\in\mathbb Z}(n-1)(1-|x-\operatorname{Re}a-n|)_+
=x-\operatorname{Re}a-1.
\tag{14}
$$

The reflected gamma factor gives the reflected affine function. Thus, between the rows \(y=0\) and \(y=-5\nu\), the four chiral rows have the following coefficients in \(\Delta V=2\pi d_j(x)\delta(y+j\nu)\):

$$
\begin{array}{c|c|c}
j&\text{source}&d_j(x)\\ \hline
1&\Gamma_e(t_0p^{-u};p,p)&-x-\tfrac74\\
2&\Gamma_e(v_0p^{-u};p,p)^2&-2x-3\\
3&\Gamma_e(v_0p^{u};p,p)^2\text{ at }a_v+\omega&2x+\tfrac92\\
4&\Gamma_e(t_0p^{u};p,p)\text{ at }a_t+\omega&x+2 .
\end{array}
\tag{15}
$$

There are no other rows in this open band. Continuity across a row and the derivative jump prescribed by its Laplacian give

$$
\boxed{
V(x+iy)-B
=-2\pi y(x+1)
+2\pi\sum_{\substack{1\le j\le4\\y<-j\nu}}
d_j(x)(-j\nu-y),
\qquad -5\nu\le y\le0.}
\tag{16}
$$

This formula includes all zeros and poles of the full gamma kernel in the relevant band. It does not truncate the regular source.

## Explicit cap cost

Use the descending cap from the physical radial profile:

$$
z(\theta)=e^{h_D(\theta)+i\theta},\qquad
h_D(\theta)=\beta-\frac{\beta}{\pi-\gamma}(\theta-\gamma),
\qquad
\gamma\le\theta\le2\pi-\gamma.
\tag{17}
$$

Its logarithmic coordinate is

$$
u(\theta)=\frac{h_D(\theta)+i\theta}{L}
=-1-\frac7{20}\lambda-i\nu\lambda,\qquad
\lambda=\frac{5(\theta-\gamma)}{8\gamma}\in[0,5].
\tag{18}
$$

Substitution into (16) yields

$$
\boxed{
V(u(\theta))-B=-\mathfrak c(\lambda),\qquad
\mathfrak c(\lambda)=\frac{\pi\sqrt{15}}2\,f(\lambda),}
\tag{19}
$$

where

$$
f(\lambda)=
\begin{cases}
\dfrac7{20}\lambda^2,&0\le\lambda\le1,\\[4pt]
\dfrac{11}{10}\lambda-\dfrac34,&1\le\lambda\le2,\\[4pt]
-\dfrac7{10}\lambda^2+\dfrac72\lambda-\dfrac{11}4,&2\le\lambda\le3,\\[4pt]
\dfrac{19}4-\dfrac{11}{10}\lambda,&3\le\lambda\le4,\\[4pt]
\dfrac7{20}(5-\lambda)^2,&4\le\lambda\le5.
\end{cases}
\tag{20}
$$

The function is continuous, satisfies \(f(5-\lambda)=f(\lambda)\), and is strictly positive on \((0,5)\). Its endpoint cost is exactly quadratic, while its maximum is \(f(5/2)=13/8\).

Thus the zero cost at the corner does not extend to a flat macroscopic cap arc. The endpoint layer and the interior cap have different one-particle scales.

## Actual finite-rank outlier

Let \(K+1\le N\), \(K\to\infty\), and use the physical regulator \(\delta_N=\beta/N^2\). Take the explicit triangular core

$$
s_j=\frac{j+\tfrac12}{K},\qquad
\epsilon_j=
\left\lfloor\frac{(j+1)^2}{2K}\right\rfloor
-
\left\lfloor\frac{j^2}{2K}\right\rfloor,\qquad
r_j=s_j-\epsilon_j,\qquad
w_j=p^{r_j}.
\tag{21}
$$

Define its full one-outlier source by

$$
F_{K,N}(z)=\prod_{j=0}^{K-1}W_{\delta_N}(z/w_j).
\tag{22}
$$

Choose a cap angle from the lattice

$$
\theta_{K,m}=\frac{\gamma m}{K},
\qquad K\le m\le9K,
\tag{23}
$$

and set \(z_{K,m}=z(\theta_{K,m})\), with \(\lambda_{K,m}\) as in (18). Every core angle is a half-step off this lattice. The four selected contact phases of the coupled representative are integer multiples of \(\gamma\), so the outlier-to-core phase distance from every selected contact is at least \(\gamma/(2K)\). With its chosen \(C_N\asymp N^4\), all edges involving this outlier have cost greater than the full radial span \(2\beta\). The core heights already satisfy their mutual edge constraints. Hence the shortest-path correction is absent at these configurations: they are actual points of the coupled physical representative, with the outlier on its cap.

The same phase separation excludes every nearby zero or pole of (22), with distance bounded below by \(c/K\). The cumulative distribution discrepancy of the core (21) from the triangular measure is \(O(K^{-1})\). Factor the finitely many nearby gamma zeros and poles into logarithms of distance, truncate each logarithmic singularity at scale \(c/K\), and integrate by parts against that discrepancy. The integral of the truncated derivative is \(O(\log K)\). The remaining product has a uniformly bounded smooth logarithm on the compact ratio range. This proves

$$
\log|F_{K,N}(z_{K,m})|
=K V(u(\theta_{K,m}))+O(\log K),
\qquad
\log|F_{K,N}(1)|=KB+O(\log K).
\tag{24}
$$

The errors are uniform in \(m\). Moving the regulator from zero changes the integrated logarithmic potential by \(O(\delta_N|\log\delta_N|)\); its contribution after multiplication by \(K\le N\) is absorbed by the displayed remainder.

Consequently,

$$
\boxed{
\log\left|
\frac{F_{K,N}(z_{K,m})}{F_{K,N}(1)}
\right|
=-K\,\mathfrak c(\lambda_{K,m})+O(\log K).}
\tag{25}
$$

For a fixed interior cap point, this is an \(\exp[-cK+O(\log K)]\) loss in the actual full source. Any prescribed interior cap point can be approximated by (23) within \(O(K^{-1})\).

There is also an exact endpoint check, including phase:

$$
\boxed{
F_{K,N}(p^{-1})=F_{K,N}(1)=F_{K,N}(p).}
\tag{26}
$$

Indeed, its transport multiplier is
\(\prod_jR_{\delta_N}(p^{-s_j})=1\), by pairing \(s_j\) with \(1-s_j\); when a middle point is present, \(R_{\delta_N}(p^{1/2})=1\). The chosen integer lifts do not change that multiplier.

## Scope of the loss

Equation (25) is a one-outlier interaction theorem for the actual full-source core and cap geometry; \(K=N-1\) gives an actual rank-\(N\) configuration. An \(O(K)\) loss does not reduce a \(K^2\)-scale pressure when the number of outliers is fixed. Near an endpoint, the continuum cost has size \(K\lambda^2\); the estimate indicates a \(K^{-1/2}\) endpoint scale, but its \(O(\log K)\) error does not itself resolve that layer.

For several cap variables, their interactions with the core add the losses in (25), but their mutual pair factors must also be retained. Near chiral contacts those factors are not uniformly bounded in the moving regulator, and the physical coupled correction and capture grouping can be essential. Thus the one-outlier formula does not prove suppression for a positive fraction of cap variables.

Nor does this cost establish absolute dominance of the triangular density within the strip. The known indefinite folded variation permits changes of the strip occupation that increase its real action. A signed grouping is therefore needed inside the strip as well as across its cap.

Finally, neither the modulus estimate (25) nor the endpoint equality (26) determines the signed cap integral. The explicit unsuppressed corner subcurrent and the strict interior one-outlier cost are compatible. A signed resummation of the endpoint and capture currents is still required to compare the complete cap with the retained core sector.
