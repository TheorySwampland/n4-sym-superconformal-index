# A complete center sum and its complex cell contour

Date: 2026-10-22. The complete bare center integral can be combined into one finite trace comb before any lower estimate is attempted. On an open real FI cell, that comb has an explicit entire continuation \(P_K\). Its failure to be periodic is an explicit boundary current with a zero of order at least \(K^2+K-1\).

This gives the exact complete-center contour formula

$$
\boxed{
\mathcal Z_K
=e^{-i\pi/4}\int_{-1/2}^{1/2}P_K(a+ih)\,da
-i\int_0^h J_K(-it)\,dt .
}
\tag{1}
$$

For the height \(h=K/(40\pi)\), the final term has modulus at most
\(\exp[-(\log20+1/4)K^2+O(K\log K)]\). Thus all integer FI cells, including the former intermediate region, belong to the single first integral in (1); there is no separately omitted middle-cell contribution.

A signed lower bound for that first integral is not proved here. The result supplies a controlled complex contour for the whole bare functional, rather than a lower bound restricted to a growing real subinterval. The deductions await independent review.

The same construction also closes the contour at infinity on a decaying ray: for \(K\ge2\), the whole functional is the absolutely convergent integral
\(\mathcal Z_K=\int_0^{\infty e^{i\pi/4}}J_K(v)\,dv\), proved in (21). This identity retains the complete binary boundary factor.
Population-uniform bounds at both ends reduce it further to the finite ray segment in (26), with a negative quadratic error.

## Complete center and trace slice

Let

$$
Q_K(u)=K\sum_{j=1}^K u_j^2-\left(\sum_{j=1}^K u_j\right)^2,
\qquad
V_K(u)=\prod_{j<k}(2\sin\pi(u_j-u_k))^2,
$$

$$
F_K(u)=e^{i\pi Q_K(u)}V_K(u),
\qquad
\mathcal Z_K=\frac1{K!}\int_{[-1,1]^K}F_K(u)\,du.
\tag{2}
$$

The trace variable is \(S=\sum_j u_j\). Define its center-retaining density by

$$
B_K(S)=\frac1{K!}
\int_{[-1,1]^K}
\delta\!\left(S-\sum_j u_j\right)F_K(u)\,du .
\tag{3}
$$

This normalization uses the delta function in the ambient Lebesgue integral; it introduces no unspecified trace-section factor. In particular, \(\mathcal Z_K=\int_{-K}^K B_K(S)\,dS\).

Retain the finite moments

$$
M_K(\xi)_{jk}
=\int_{-1}^1e^{i\pi Ku^2+2\pi i(j-k+\xi)u}\,du,
\qquad
E_K(\xi)=e^{i\pi\xi^2}\det M_K(\xi).
\tag{4}
$$

The established [complete-center identity](finite-beta-full-strip-fresnel-endpoint.md) is
\(\mathcal Z_K=e^{-i\pi/4}\int_{\mathbb R}E_K(\xi)\,d\xi\), with absolute convergence for \(K\ge2\).

There is an exact collapse of all its integer cells:

$$
\boxed{
\sum_{n\in\mathbb Z}E_K(n+\alpha)
=e^{i\pi/4}
\sum_{\ell\in\mathbb Z}
B_K\!\left(\ell-\alpha-\frac12\right),
\qquad \alpha\in\mathbb R .
}
\tag{5}
$$

The sum on the right has at most \(2K+1\) terms, since \(B_K\) is supported on \([-K,K]\). Away from the cell endpoints it has exactly the possible labels \(-K+1\le\ell\le K\), with terms that may individually vanish.

To prove (5), set \(b_K(S)=e^{i\pi S^2}B_K(S)\). Andréief's identity gives

$$
\det M_K(\xi)=\int_{-K}^K b_K(S)e^{2\pi i\xi S}\,dS.
$$

Since \(e^{i\pi n^2}=(-1)^n\), Poisson summation evaluates the integer sum at
\(S=\ell-\alpha-1/2\). The phase at every surviving slice is the same:

$$
e^{i\pi\alpha^2+2\pi i\alpha S+i\pi S^2}
=e^{i\pi(\ell-1/2)^2}
=e^{i\pi/4}.
$$

The finite-moment endpoint decay makes the real-axis series absolutely convergent; equivalently, Poisson summation can first be applied with an Abel factor and then passed to the continuous compactly supported slice density. No trace-zero restriction is used.

## Explicit entire continuation of one cell

Let

$$
\Delta_{K-1}
=\{y_j\ge0:\ \sum_{j=1}^K y_j=1\}.
$$

The measure \(dy\) below means \(dy_1\cdots dy_{K-1}\), with
\(y_K=1-\sum_{j<K}y_j\).
For \(\eta\in\{0,1\}^K\), \(r=|\eta|\), define the entire function

$$
W_\eta(v)
=\frac{v^{K-1}}{K!}
\int_{\Delta_{K-1}}F_K(vy+2\eta)\,dy .
\tag{6}
$$

Translation by \(\mathbf1\) preserves \(F_K\). Inclusion–exclusion for the cube \([0,2]^K\), followed by radial scaling of each positive-orthant slice, therefore gives, for real \(S\) off the vertices,

$$
B_K(S)=
\sum_{\eta:\ S+K-2|\eta|>0}
(-1)^{|\eta|}
W_\eta(S+K-2|\eta|).
\tag{7}
$$

This expression vanishes for \(S>K\), as required by the original cube. Consequently its sum with all \(\eta\) included is identically zero as an entire function of \(S\): it vanishes on the real open interval \(S>K\). This identity also supplies the correct analytic patch at the upper support endpoint.

For \(-1/2<\alpha<1/2\), insert (7) into (5). The active summands are independent of \(\alpha\), so the following finite expression defines an entire function:

$$
\boxed{
P_K(\alpha)
=e^{i\pi/4}
\sum_{\ell=-K+1}^{K}
\ \sum_{\eta:\ 2|\eta|\le\ell+K-1}
(-1)^{|\eta|}
W_\eta\!\left(\ell+K-2|\eta|-\alpha-\frac12\right).
}
\tag{8}
$$

On the real open cell, \(P_K(\alpha)\) equals the full sum on the left of (5).
Permutation symmetry combines all \(\eta\) of a given cardinality \(r\) into one term multiplied by \(\binom Kr\). Thus (8) requires at most \(2K(K+1)\) fixed-simplex integrals, rather than \(2^K\) independently evaluated integrals.

More explicitly, if \(\eta\) has its first \(r\) coordinates equal to one, the integrand in (6) is

$$
\boxed{
F_K(vy+2\eta)
=
e^{i\pi v^2Q_K(y)
4\pi iv(K\sum_{j=1}^r y_j-r)}
V_K(vy).
}
\tag{9}
$$

The omitted constant phase would be
\(e^{4\pi i r(K-r)}=1\). Equations (8)–(9) specify the complex integrand in (1) at every height, without an infinite FI sum.

The entire function \(P_K\) is generally not periodic. In particular, one must not evaluate it at complex \(\alpha\) by naively summing \(E_K(n+\alpha)\): that two-sided series need not converge off the real axis. Its continuation here is the finite formula (8).

## Exact period defect

At the trace vertex \(S_r=-K+2r\), increasing \(S\) turns on the summands with \(|\eta|=r\). Their analytic jump is
\((-1)^rW_\eta(S-S_r)\).
When \(\alpha\) crosses a cell endpoint, all these vertices are visited by the trace comb. The endpoint terms at \(S=\pm K\) use the same rule, with the entire zero identity following (7).

It follows that, for every complex \(z\),

$$
\boxed{
P_K\!\left(\frac12+z\right)
-P_K\!\left(-\frac12+z\right)
=e^{i\pi/4}J_K(-z),
}
\tag{10}
$$

where

$$
\boxed{
\begin{aligned}
J_K(v)
={}&\sum_{\eta\in\{0,1\}^K}
(-1)^{|\eta|}W_\eta(v)\\
={}&\frac{v^{K-1}}{K!}
\int_{\Delta_{K-1}}
e^{i\pi v^2Q_K(y)}V_K(vy)
\prod_{j=1}^K
\left[1-e^{4\pi iv(Ky_j-1)}\right]dy .
\end{aligned}
}
\tag{11}
$$

For the second equality, retain the common factor in (9) and sum each binary coordinate of \(\eta\). The sum factorizes exactly; no single endpoint population is discarded.

The vector factor has a zero of order \(K(K-1)\) at \(v=0\). The binary product supplies another \(K\) zeros, and the slice measure supplies \(K-1\). Therefore

$$
J_K(v)=O(v^{K^2+K-1}).
\tag{12}
$$

The assertion is a lower bound on the order of vanishing; a nonzero coefficient at precisely that order is not required. For \(K=1\), the binary factor is identically zero.

## A population-uniform bound on the defect

Put

$$
G_K=\prod_{j=0}^{K-1}(j!)^2,
\qquad
C_K=\frac{4^K(2\pi)^{K^2}G_K}{\Gamma(K^2)},
\qquad d_K=K^2+K.
$$

Then the entire defect obeys

$$
\boxed{
|J_K(v)|
\le C_K |v|^{d_K-1}
\exp\!\left[
10\pi K|\operatorname{Im}v|
+\pi K|\operatorname{Im}(v^2)|
\right].
}
\tag{13}
$$

To see this, write \(b_j=Ky_j-1\). On the simplex,

$$
\sum_j|b_j|\le2K,
\qquad
\prod_j|b_j|
\le\prod_j(Ky_j+1)\le2^K.
$$

The integral formula for \(1-e^w\) therefore bounds the binary product by
\((8\pi|v|)^K e^{8\pi K|\operatorname{Im}v|}\).
Likewise,

$$
|V_K(vy)|
\le
(2\pi|v|)^{K(K-1)}
\Delta(y)^2
e^{2\pi K|\operatorname{Im}v|},
$$

because \(\sum_{j<k}|y_j-y_k|\le K-1\).
Finally \(0\le Q_K(y)\le K-1\), which bounds the Gaussian factor in (11).

The remaining simplex integral is explicit:

$$
\int_{\Delta_{K-1}}\Delta(y)^2\,dy
=\frac{K!G_K}{\Gamma(K^2)}.
$$

Indeed, the Laguerre integral
\(\int_{\mathbb R_+^K}e^{-\sum x_j}\Delta(x)^2dx=K!G_K\)
separates under \(x=ty\) into this simplex integral times
\(\int_0^\infty e^{-t}t^{K^2-1}dt\).
Combining these bounds proves (13).

## Controlled translation of the complete cell

Integrate the entire function \(P_K\) around the rectangle with vertices
\(-1/2,1/2,1/2+ih,-1/2+ih\).
The vertical-side difference is exactly (10), and the bottom side is the complete center sum by (5). This proves (1), including the orientation of its last term.

For any real \(h\), (13) yields the explicit bound

$$
\boxed{
\left|\int_0^hJ_K(-it)\,dt\right|
\le
\frac{C_K}{d_K}|h|^{d_K}
e^{10\pi K|h|}.
}
\tag{14}
$$

Here the Gaussian term in (13) is one because \((-it)^2\) is real.
Using
\(\log G_K=K^2\log K-\tfrac32K^2+O(K\log K)\)
and Stirling's formula gives the following consequences.

For fixed nonzero \(h\),

$$
\log\left[
\frac{C_K}{d_K}|h|^{d_K}e^{10\pi K|h|}
\right]
=-K^2\log K+O_h(K^2).
\tag{15}
$$

For \(|h|=K^a\), \(0<a<1\), the leading term is
\(-(1-a)K^2\log K+O(K^2)\).
For the linear height \(|h|=cK\), \(c>0\), the quadratic coefficient is instead

$$
\log(2\pi c)-\frac12+10\pi c.
\tag{16}
$$

In particular, at \(c=1/(40\pi)\),

$$
\boxed{
\left|\int_0^{K/(40\pi)}J_K(-it)\,dt\right|
\le
\exp\!\left[
-\left(\log20+\frac14\right)K^2+O(K\log K)
\right].
}
\tag{17}
$$

The same bound holds for the negative height. These estimates control the actual side current of the whole finite cell, not an assumed periodic cancellation of its vertical edges.

## Completion on a decaying ray

The finite expression (8) permits a further exact closing of the entire cell. Let

$$
I_K(z)=\int_{-1/2}^{1/2}P_K(a+z)\,da .
$$

Differentiation under this finite integral, followed by (10), gives

$$
I_K'(z)=e^{i\pi/4}J_K(-z),
\qquad
\mathcal Z_K
=e^{-i\pi/4}I_K(z)
+\int_0^{-z}J_K(v)\,dv .
\tag{18}
$$

The last integral may follow any finite path, since \(J_K\) is entire.

Fix \(K\), and let \(v\to\infty\) with its argument in a compact subinterval of \((0,\pi/2)\). Every shifted simplex integral in (6) has the same completed limit:

$$
\boxed{
W_\eta(v)\longrightarrow
W_\infty
=e^{-i\pi/4}\det U_K(0)
=e^{i\pi(K^2-1)/12}.
}
\tag{19}
$$

Here the finite-dimensional completion is used only to evaluate the limiting entire functions \(W_\eta\); no finite trace slice is replaced by this value.

For a direct proof, put
\(y=K^{-1}\mathbf1+r/v\), so \(\sum_jr_j=0\).
The domain is a centered simplex expanding on the ray of \(v\); the real translation \(2\eta\) only shifts its traceless contour by a fixed vector. Expand the vector factor into its finite Weyl sum. Each term is a Gaussian on this \((K-1)\)-dimensional contour, with negative quadratic real part when \(0<\arg v<\pi/2\). Its full-contour integral is unchanged by the fixed translation. Gaussian domination gives the limit, uniformly for bounded additive shifts of \(v\).

The normalization can be obtained by Fourier inversion of the completed moment determinant:
\(\det U_K(\xi)=\det U_K(0)e^{-i\pi\xi^2}\).
The trace density of the completed Gaussian is consequently
\(e^{-i\pi/4}\det U_K(0)e^{i\pi S^2}\); removing the center factor gives precisely (19).

For fixed \(K\), the error in (19) decays as
\(O_K(e^{-c_K|v|^2})\) on a closed angular subinterval, after increasing the lower threshold for \(|v|\). This follows term by term from the finite Weyl expansion: the boundary of the centered simplex has distance proportional to \(|v|\) from the origin, while all linear Gaussian shifts are fixed at fixed \(K\). No rank-uniform estimate on \(c_K\) or its prefactor is asserted.

In (8), the number of allowed \(\ell\)'s for a fixed binary cardinality \(r\) is \(2(K-r)\). Thus, for \(K\ge2\), the coefficient multiplying the common limit is

$$
\sum_{r=0}^{K-1}
2(K-r)(-1)^r\binom Kr
=2K(1-1)^{K-1}=0.
\tag{20}
$$

Take \(z=-Re^{i\pi/4}\) in (18). By (19)–(20),
\(I_K(z)\to0\). Also \(J_K(v)=\sum_\eta(-1)^{|\eta|}W_\eta(v)\) has its common limit canceled by \((1-1)^K\), so its decay on this ray is Gaussian at fixed \(K\). Therefore

$$
\boxed{
\mathcal Z_K
=\int_0^{\infty e^{i\pi/4}}J_K(v)\,dv,
\qquad K\ge2,
}
\tag{21}
$$

and the ray integral is absolutely convergent. The case \(K=1\) is separate: \(J_1=0\), while the uncanceled limiting cell gives \(\mathcal Z_1=2\).

## Uniform bound at both ends of the ray

The completion argument also admits a population-uniform, deliberately loose Gaussian tail bound. For \(t\ge6K\),

$$
\boxed{
|J_K(te^{i\pi/4})|
\le
2^K K!\,K^{1-K/2}
\exp\!\left[2\pi K^2-\frac{\pi t^2}{4K}\right].
}
\tag{22}
$$

To prove this, expand \(V_K\) into its \((K!)^2\) Weyl terms. Their frequency vectors are \(n=\sigma\rho-\tau\rho\), where \(\rho=(0,\ldots,K-1)\); thus
\(\sum_jn_j=0\) and \(|n_j|\le K-1\).
For a fixed \(\eta\), put

$$
\eta^\circ=\eta-\frac{|\eta|}{K}\mathbf1,
\qquad b=2\eta^\circ+\frac nK.
$$

Then \(\sum_jb_j=0\), \(\|b\|\le2\sqrt K\), and \(|b_j|\le3\).
Writing \(y=K^{-1}\mathbf1+z\), the completed square of each Weyl term differs only by a unit phase from
\(e^{i\pi K\|te^{i\pi/4}z+b\|^2}\).
Its modulus is

$$
e^{\pi K\|b\|^2/2}
e^{-\pi K\|tz+b/\sqrt2\|^2}
\le e^{2\pi K^2}
e^{-\pi K\|tz+b/\sqrt2\|^2}.
$$

The difference \(W_\infty-W_\eta(te^{i\pi/4})\) is exactly the integral over the complement of the centered simplex, term by term. There, some \(z_j<-1/K\). After the real change of variable \(w=tz+b/\sqrt2\), this implies
\(w_j<-t/(2K)\) when \(t\ge6K\).
The normalized Gaussian \(e^{-\pi K\|w\|^2}\) on \(\sum_jw_j=0\) assigns this union of \(K\) half-spaces mass at most
\(K e^{-\pi t^2/(4K)}\).

The simplex measure in (6) is \(1/\sqrt K\) times the Euclidean measure on its trace hyperplane. The full Gaussian mass on that hyperplane is \(K^{-(K-1)/2}\). Together with \(1/K!\) and the number of Weyl terms, these factors give

$$
|W_\infty-W_\eta(te^{i\pi/4})|
\le K!\,K^{1-K/2}
e^{2\pi K^2-\pi t^2/(4K)}.
$$

Summing the \(2^K\) terms in \(J_K\), whose completed constants cancel, proves (22).

For any \(T\ge6K\), Gaussian integration now yields

$$
\boxed{
\left|\int_{Te^{i\pi/4}}^{\infty e^{i\pi/4}}J_K(v)\,dv\right|
\le
2^K K!\,K^{1-K/2}
\frac{2K}{\pi T}
e^{2\pi K^2-\pi T^2/(4K)}.
}
\tag{23}
$$

In particular, \(T=6K^{3/2}\) gives

$$
\left|\int_{6K^{3/2}e^{i\pi/4}}^{\infty e^{i\pi/4}}J_K(v)\,dv\right|
\le e^{-7\pi K^2+O(K\log K)}.
\tag{24}
$$

At the near end of this ray, the Gaussian factor in (11) has modulus
\(e^{-\pi t^2Q_K(y)}\le1\). Thus (13) can omit its term involving \(|\operatorname{Im}(v^2)|\) on this ray. For any \(R>0\),

$$
\left|\int_0^{Re^{i\pi/4}}J_K(v)\,dv\right|
\le\frac{C_K}{d_K}R^{d_K}
e^{(10\pi/\sqrt2)KR}.
$$

Choosing \(R=K/(40\pi)\) gives

$$
\left|\int_0^{Ke^{i\pi/4}/(40\pi)}J_K(v)\,dv\right|
\le
\exp[-\kappa K^2+O(K\log K)],
\qquad
\kappa=\log20+\frac12-\frac1{4\sqrt2}>0.
\tag{25}
$$

Consequently the complete bare functional obeys the finite-contour reduction

$$
\boxed{
\mathcal Z_K
=
\int_{Ke^{i\pi/4}/(40\pi)}^{6K^{3/2}e^{i\pi/4}}
J_K(v)\,dv
+O\!\left(e^{-\kappa K^2+O(K\log K)}\right).
}
\tag{26}
$$

The inner integral in \(J_K\) remains the explicit fixed-simplex integral (11). Both discarded ray ends are now controlled uniformly in population.

## What the complex contour still requires

Equations (1), (8), and (17) place the entire bare problem on a finite horizontal complex cell with a quadratically small, explicitly controlled remainder. A subquadratic signed lower bound for that horizontal integral would immediately give the same lower bound for \(\mathcal Z_K\).

Alternatively, (21) places the same complete problem on one decaying boundary-defect ray. The near-origin high-order zero and the fixed-\(K\) Gaussian decay at infinity do not control the phase of its intervening contribution. Equation (21) is not a positivity statement.
The population-uniform version (26) localizes this remaining signed problem to one finite ray segment.

Individual terms of (9) are not positive on a vertical translate. For \(v=s-ih\), their Gaussian modulus contains \(e^{2\pi hsQ_K(y)}\), and their linear term contains
\(e^{4\pi h(K\sum_{j\le r}y_j-r)}\). Thus moving the contour does not by itself justify a single-term dominance or an accretive integrand. The finite signed sum in (8) must still be analyzed.

The result is proved for the bare source (2). Inserting the complete physical \(h/v\) source changes the shifted-simplex terms and the binary period defect. The established nonuniform source dependence prevents transferring (17), or any future bare lower bound, to that physical source without a separate argument.
