# Separated marginal connection in the SYM vacuum

The thermal-scale connection has a divergent unsmeared vacuum norm, but its commutator with a local observable does not need the short-time part of a spatially separated source. Microcausality permits removing that part exactly. The remaining smooth spacetime source has a finite vacuum norm fixed by the actual protected marginal two-point function.

This gives a rank-polynomial, ultraviolet-independent bound on the ordinary vacuum response to the connection at positive spatial separation, including a uniform-source exterior limit with no spectator-volume factor. It does not control a source touching the local boundary or an inverse-modular escort norm.

## Source and local response

Use the real logarithmic-coupling marginal primary $M_s$, $s=\log\lambda$, with the representative and contact convention fixed in [thermal-scale-marginal-dressing.md](thermal-scale-marginal-dressing.md). Its exact vacuum two-point normalization is

\[
\langle M_s(x)M_s(0)\rangle_0=\frac{C_M}{|x|^8},
\qquad C_M=\frac{12c_N}{\pi^4}.
\tag{1}
\]

Let $\mathcal A(B_R)$ be the algebra of the causal completion of the time-zero ball $B_R$. Choose a real $w\in C_c^\infty(\mathbb R^3)$ with

\[
\operatorname{dist}(\operatorname{supp}w,B_R)\geq d>0,
\qquad V_w(t)=\int d^3x\,w(x)M_s(t,x).
\tag{2}
\]

The formal connection component is

\[
A_\beta(w)=\int_{\mathbb R}k_\beta(t)V_w(t)\,dt,
\qquad
k_\beta(t)=-\frac{\operatorname{sgn}t}{e^{2\pi|t|/\beta}+1}.
\tag{3}
\]

As in the dressing note, (3) is initially regulated; its jump at zero produces a $1/E$ high-energy tail. The result below constructs its vacuum commutator functional on $\mathcal A(B_R)$ without asserting that (3) itself acts on the continuum vacuum.

Fix an even smooth function $\chi$ with $0\leq\chi\leq1$, $\chi(u)=0$ for $|u|\leq1/2$, and $\chi(u)=1$ for $|u|\geq1$. Put

\[
f_{\beta,d}(t)=k_\beta(t)\chi(t/d),\qquad
M(f,w)=\int dt\,f(t)V_w(t).
\tag{4}
\]

The kernel $f_{\beta,d}$ is real and smooth, with exponentially decaying derivatives. By relativistic locality, $[V_w(t),B]=0$ for $|t|<d$ and $B\in\mathcal A(B_R)$, in the field-form sense. Indeed, every point of the ball diamond has $|x_B|+|t_B|<R$, and (2) implies spacelike separation from $(t,x)$ when $|t|<d$.

Since $k_\beta-f_{\beta,d}$ is supported in that time interval,

\[
\boxed{[A_\beta(w),B]=[M(f_{\beta,d},w),B]}
\tag{5}
\]

as a local commutator distribution. One may first test this identity on a common local field domain; the bounded vacuum functional obtained below then gives its extension. No norm limit of a global connection operator is used.

## Protected spectral estimate

The positive-energy vacuum spectral density following from (1), with the convention that the Euclidean time transform is a Laplace transform in $E$, is

\[
\rho_M(E,p)=\frac{\pi^2C_M}{192}
(E^2-|p|^2)^2\mathbf1_{E\geq|p|}.
\tag{6}
\]

The coefficient can be fixed directly at $p=0$:

\[
\int d^3x\,\frac{C_M}{(a^2+|x|^2)^4}
=\frac{\pi^2C_M}{8a^5}
=\frac{\pi^2C_M}{192}\int_0^\infty E^4e^{-aE}\,dE.
\]

Lorentz covariance and the protected scaling dimension then give the invariant factor in (6). Equivalently, the spatial Fourier transform at general momentum is the Laplace transform of the displayed density. This calculation uses the separated primary Wightman function, not adjustable Euclidean contact terms.

For real smooth $f$ and $w$, with $\widehat f(E)=\int f(t)e^{iEt}dt$, positivity and spatial Parseval give

\[
\begin{aligned}
\|M(f,w)\Omega\|^2
&=\frac{\pi^2C_M}{192}
\int\frac{d^3p}{(2\pi)^3}|\widehat w(p)|^2
\int_{|p|}^\infty dE\,(E^2-|p|^2)^2|\widehat f(E)|^2\\
&\leq\frac{\pi^2C_M}{192}\|w\|_2^2
\int_0^\infty E^4|\widehat f(E)|^2dE\\
&=\frac{\pi^3C_M}{192}\|w\|_2^2\|f''\|_2^2.
\end{aligned}
\tag{7}
\]

The last equality uses reality of $f$ and the stated Fourier convention. In SYM this becomes the exact all-coupling upper estimate

\[
\boxed{\|M(f,w)\Omega\|^2
\leq\frac{c_N}{16\pi}\|w\|_2^2\|f''\|_2^2.}
\tag{8}
\]

It requires only the protected two-point normalization and no all-state energy inequality for $M_s$.

## Separation and rank dependence

Set

\[
a=2\pi/\beta,\qquad M_j=\|\chi^{(j)}\|_\infty\quad(j=1,2),
\qquad
A_{\beta,d}=a^2+\frac{2aM_1}{d}+\frac{M_2}{d^2}.
\tag{9}
\]

Away from zero, the logistic kernel satisfies

\[
|k_\beta^{(j)}(t)|\leq a^j e^{-a|t|},\qquad j=0,1,2.
\]

The cutoff in (4) removes its jump. The product rule and support $|t|\geq d/2$ therefore yield

\[
\boxed{\|f_{\beta,d}''\|_2^2
\leq\frac{A_{\beta,d}^2}{a}e^{-ad}.}
\tag{10}
\]

Define the ordinary vacuum commutator response by its bounded form

\[
\mathfrak b_{\beta,w}(B)
=i\langle\Omega,[M(f_{\beta,d},w),B]\Omega\rangle.
\]

It is a normal functional on the local algebra. Equation (5) identifies it with the separated connection response, independently of the chosen cutoff interpolation. The two vector-functionals give

\[
|\mathfrak b_{\beta,w}(B)|
\leq2\|B\|\,\|M(f_{\beta,d},w)\Omega\|.
\]

Consequently,

\[
\boxed{
\|\mathfrak b_{\beta,w}\|_{\mathcal A(B_R)_*}
\leq\sqrt{\frac{c_N}{4\pi a}}\,
\|w\|_2 A_{\beta,d}e^{-ad/2}.
}
\tag{11}
\]

For $d\geq\beta$, $A_{\beta,d}\leq C_\chi\beta^{-2}$, so the bound is at most $C_\chi'\sqrt{c_N}\,\beta^{-3/2}\|w\|_2e^{-\pi d/\beta}$. It holds at every coupling, hence also on $\lambda_N=\sqrt N$. The quantity bounded is an ordinary local vacuum tangent functional, not a thermal two-point amplitude.

## Uniform exterior source

Equation (11) also permits a spatially noncompact source whose distance from the ball is positive. For definiteness choose a smooth radial source that is zero for $|x|\leq R+d$, equal to one for $|x|\geq R+d+\beta$, and bounded by one, with $d\geq\beta$. Decompose it into a smooth annular partition $w_{\rm ext}=\sum_{j\geq0}w_j$, with bounded overlap and

\[
\operatorname{dist}(\operatorname{supp}w_j,B_R)\geq d+j\beta,
\qquad
\|w_j\|_2\leq C\sqrt\beta\,[R+d+(j+2)\beta].
\tag{12}
\]

Apply (11) separately to each annulus, with its own temporal cutoff. The resulting vacuum response functionals converge absolutely in the local predual norm, and

\[
\boxed{
\|\mathfrak b_{\beta,\mathrm{ext}}\|_{\mathcal A(B_R)_*}
\leq C_\chi\sqrt{c_N}
\left(1+\frac{R+d}{\beta}\right)e^{-\pi d/\beta}.
}
\tag{13}
\]

The geometric sums $\sum_j e^{-\pi j}$ and $\sum_j j e^{-\pi j}$ are finite. This defines the exterior connection response without a global marginal generator or an extensive vacuum-vector norm. Changing the finite annular partition does not change the local functional, by (5) and absolute convergence.

## Remaining boundary and escort term

The positive separation is essential. The estimate (11) deteriorates as $d\downarrow0$; it does not control the connection density on the exact causal boundary of the target ball. The sharp boundary shell in [thermal-scale-marginal-dressing.md](thermal-scale-marginal-dressing.md) includes arbitrarily small spatial separation, and cannot be replaced by (13) without accounting for that inner region.

Moreover, (11) is the norm of an ordinary vacuum functional. Applying an inverse local modular power can amplify it. Neither (8) nor (13) bounds the BKM norm of its restriction, the paired escort response, or the analogous thermal source variance uniformly in rank. In a thermal state the same locality replacement is available, but its norm estimate contains the actual thermal smeared marginal covariance instead of the protected vacuum two-point function.

The result closes the spatially separated vacuum connection contribution, with its complete infrared limit and explicit polynomial rank cost. The near-boundary, thermal, and escort-weighted terms remain the interacting transfer problem. The argument and its continuum form-domain use are new and remain subject to separate review.
