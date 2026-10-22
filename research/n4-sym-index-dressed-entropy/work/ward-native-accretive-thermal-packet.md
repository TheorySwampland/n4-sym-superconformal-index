# Complete native thermal packet in an accretive chamber

Date: 2026-10-23. The full native thermal bath contracts exactly to a Haar integral. On the closed three-radius chamber $\arcsin Q+\arcsin H+\arcsin U\le\pi/2$, the actual paired $p_1$ packet has joint Taylor coefficient norm at most $A_NN^{2r}$ for every source degree $r$, with $A_N$ independent of rank in the strict chamber and $A_N=O_{Q,H,U}((N+1)^8)$ on its boundary. Every bath partition and endpoint is retained. The chamber is sharp for a subquadratic estimate of the isolated absolute Haar bath; this sharpness does not exclude a signed-packet bound outside it. In particular, the chamber excludes the native corner needed by the current entropy argument. The derivation awaits separate review.

## Actual packet and normalization

Fix $N\ge1$ and $r\ge0$. Use ordinary Macdonald parameters $(h,u)$, and keep the independent thermal fugacity $q$. Let $M_N$ denote multiplication by $p_1$ in the finite $P$ basis, and let $A_N^{\mathrm{op}}$ denote its finite bilinear adjoint. The superscript distinguishes this operator from the common bound prefactor below. Thus

$$
\begin{aligned}
b_\nu&=\frac{c_\nu}{c'_\nu},&
g_{N,\nu}&=\frac{D_{N,\nu}}{b_\nu},&
A_N^{\mathrm{op}}&=G_N^{-1}M_N^{\mathsf T}G_N,\\
D_{N,\nu}
&=\prod_{i=1}^N
\frac{(u^{N-i+1};h)_{\nu_i}}
{(hu^{N-i};h)_{\nu_i}},&
W_N&=\frac1{(u;u)_N(u^Nh;h)_\infty}.&&
\end{aligned}
\tag{1}
$$

Here $G_N=\operatorname{diag}(g_{N,\nu})$ and $\ell(\nu)\le N$. The transpose and the finite pairing do not conjugate the parameters. The packet is

$$
\boxed{
\mathcal S_{N,r}(q,h,u)
=W_N\sum_{\ell(\nu)\le N}
q^{|\nu|}D_{N,\nu}
\bigl((A_N^{\mathrm{op}})^rM_N^r\bigr)_{\nu\nu}.
}
\tag{2}
$$

This is exactly [the determinant-layer packet, equation (3)](corner-native-layer-source-packet.md#actual-weighted-packet), equivalently [the creation-shuffle packet, equation (8)](ward-native-creation-shuffle.md#actual-thermal-packet). The thermal density $D_N$ remains present. In particular, the theorem below concerns the actual full $p_1$ packet targeted by a bound of the form

$$
\|\mathcal S_{N,r}\|_{Q,H,U}
\le A_N(Q,H,U)\bigl(N^2K(Q,H,U)^2\bigr)^r,
\qquad \log A_N=o(N^2).
\tag{3}
$$

For a holomorphic Taylor series $F$, the norm here is

$$
\|F\|_{Q,H,U}
=\sum_{a,b,c\ge0}|[q^ah^bu^c]F|Q^aH^bU^c.
\tag{4}
$$

All three radii in this note satisfy $0<Q,H,U<1$ and are fixed before the rank limit.

## Complete Cauchy contraction

Write

$$
\beta_m=\frac{1-u^m}{1-h^m},\qquad
a_m=\frac{(1-q^m)(1-u^m)}{1-h^m},\qquad
f_m=1-a_m,
\qquad \mathcal Z(h)=\frac1{(h;h)_\infty}.
\tag{5}
$$

Let $\mathcal T_N$ denote the normalized finite Macdonald pairing, with vacuum norm one. Bilinear adjunction gives

$$
\bigl((A_N^{\mathrm{op}})^rM_N^r\bigr)_{\nu\nu}
=\frac{\mathcal T_N\!\left(
p_1(Z)^rP_\nu(Z)\,p_1(Z^{-1})^rP_\nu(Z^{-1})\right)}{g_{N,\nu}}.
\tag{6}
$$

The identity $D_{N,\nu}/g_{N,\nu}=b_\nu$ therefore turns the complete thermal sum into the ordinary Cauchy kernel:

$$
\sum_{\ell(\nu)\le N}q^{|\nu|}b_\nu P_\nu(Z)P_\nu(Z^{-1})
=\exp\!\left(\sum_{m\ge1}\frac{q^m\beta_m}{m}
p_m(Z)p_m(Z^{-1})\right).
\tag{7}
$$

No bound on individual bath polynomials is used. The normalized finite pairing has the Haar representation

$$
\mathcal T_N(F)
=\frac{\mathbb E_{U(N)}\!\left[
F\exp\!\left(\sum_{m\ge1}\frac{1-\beta_m}{m}|p_m(U)|^2\right)
\right]}{(h;h)_\infty W_N},
\tag{8}
$$

by [the finite Macdonald mass formula](ward-hall-thermal-source.md#width-projection-and-normalization). Combining (2), (6), (7), and (8) proves

$$
\boxed{
\mathcal S_{N,r}
=\mathcal Z(h)\,\mathbb E_{U(N)}\!\left[
|p_1(U)|^{2r}
\exp\!\left(\sum_{m\ge1}\frac{f_m}{m}|p_m(U)|^2\right)
\right].
}
\tag{9}
$$

The modulus notation on $p_m$ in (8)–(9) uses the unitary integration variable only; the coefficient $f_m$ remains complex. Since

$$
f_m=\frac{q^m+u^m-q^mu^m-h^m}{1-h^m},
\tag{10}
$$

the exponent converges uniformly on $U(N)$ and on compact subsets of the strict parameter polydisk. Equation (9) thus defines a holomorphic function throughout that polydisk. It also justifies continuation of the contracted expression through any singular intermediate basis presentation.

There is no omitted factorial in (9). For the deformation obtained by multiplying its integrand by $e^{z|p_1|^2}$, the $r$th derivative at zero is $\mathcal S_{N,r}$, while its coefficient of $z^r$ is $\mathcal S_{N,r}/r!$. For the coherent deformation $e^{s p_1+t p_{-1}}$, the coefficient of $s^rt^r$ is $\mathcal S_{N,r}/(r!)^2$. The thermal weight remains exactly $q^{|\nu|}$.

## Haar-to-Hall estimate

For every partition $\lambda$, Schur orthogonality and character orthogonality give

$$
\mathbb E_{U(N)}|p_\lambda(U)|^2
=\sum_{\ell(\mu)\le N}|\chi^\mu(\lambda)|^2
\le z_\lambda.
\tag{11}
$$

Consequently, if $0\le d_m<1$ and $\sum_m d_m<\infty$, expansion of the positive exponential yields

$$
\mathbb E_{U(N)}
\exp\!\left(\sum_{m\ge1}\frac{d_m}{m}|p_m(U)|^2\right)
\le\prod_{m\ge1}(1-d_m)^{-1}.
\tag{12}
$$

Finite-mode truncation and monotone convergence justify this expansion. The same calculation with $|p_1|^{2r}$ inserted gives the upper bound $r!(1-d_1)^{-r}\prod_m(1-d_m)^{-1}$. The separate pointwise bound $|p_1|^{2r}\le N^{2r}$ is the one used for the all-degree estimate below. This is the scalar version of the Gaussian domination in [the existing node accretivity argument](ward-node-accretive-source.md#haar-to-hall-domination).

## Strict chamber

For $R=(Q,H,U)$, define

$$
\begin{aligned}
\sigma_m(R)&=\arcsin Q^m+\arcsin U^m+\arcsin H^m,\\
\delta_m(R)&=
\frac{(1-Q^m)(1-U^m)}{1+H^m}\cos\sigma_m(R).
\end{aligned}
\tag{13}
$$

Suppose $\sigma_1(R)<\pi/2$. The disk $|z|\le v<1$ satisfies $|\arg(1-z)|\le\arcsin v$. Hence, uniformly on $|q|\le Q$, $|h|\le H$, $|u|\le U$,

$$
|\arg a_m|\le\sigma_m(R)<\pi/2,
\qquad
\Re a_m\ge\delta_m(R)>0.
\tag{14}
$$

The lower bound uses $|a_m|\ge(1-Q^m)(1-U^m)/(1+H^m)$. Also $\delta_m(R)\le1$ and $1-\delta_m(R)=O_R(Q^m+H^m+U^m)$. Thus

$$
\mathcal C(R)=\frac1{(H;H)_\infty}
\prod_{m\ge1}\delta_m(R)^{-1}<\infty.
\tag{15}
$$

In (9), replace $\Re f_m$ by $1-\delta_m(R)\ge0$ and apply (12). This proves, simultaneously for every $N\ge1$ and $r\ge0$,

$$
\boxed{
|\mathcal S_{N,r}(q,h,u)|\le\mathcal C(R)N^{2r}.
}
\tag{16}
$$

The inserted version of (12) also gives $\mathcal C(R)r!\delta_1(R)^{-r}$, but no factorial estimate is needed for (16).

For target radii $R$ in the strict chamber, choose fixed larger radii $R^+=(Q^+,H^+,U^+)>R$ still in that chamber. Applying Cauchy to all three Taylor variables in (16) gives

$$
\boxed{
\|\mathcal S_{N,r}\|_{Q,H,U}
\le
\frac{\mathcal C(R^+)}
{(1-Q/Q^+)(1-H/H^+)(1-U/U^+)}\,N^{2r}.
}
\tag{17}
$$

The prefactor is independent of both rank and source degree. In the normalization (3), the source constant is $K(Q,H,U)=1$ throughout this restricted chamber.

## Closed boundary

Suppose now that $\sigma_1(R)=\pi/2$. Since all radii are strictly between zero and one, $\sigma_2(R)<\pi/2$. Choose $0<s<1$ such that

$$
R_s=(Q_s,H_s,U_s)=(1+s)(Q,H,U)
$$

still has every radius below one and satisfies $\sigma_2(R_s)<\pi/2$. For $N\ge1$, use the outer Cauchy radii

$$
R_N^+=(1+\varepsilon_N)R,
\qquad \varepsilon_N=\frac{s}{(N+1)^2}.
\tag{18}
$$

On the original polydisk, $\Re a_1\ge0$. Compare a point in the enlarged polydisk with the point obtained by dividing all its coordinates by $1+\varepsilon_N$. The line segment stays within $R_s$. Bounds on the three first derivatives of $a_1=(1-q)(1-u)/(1-h)$ give

$$
\Re a_1\ge-C\varepsilon_N,
\qquad
C=
\frac{Q(1+U_s)+U(1+Q_s)}{1-H_s}
+\frac{H(1+Q_s)(1+U_s)}{(1-H_s)^2}.
\tag{19}
$$

For every $m\ge2$, (14) applies with the fixed radii $R_s$, so $\Re a_m\ge\delta_m(R_s)>0$. Write $X=|p_1(U)|^2\le N^2$. The exceptional first mode obeys

$$
e^{\Re f_1X}
\le e^{(C+1)\varepsilon_NN^2}e^{(1-\varepsilon_N)X}
\le e^{(C+1)s}e^{(1-\varepsilon_N)X}.
\tag{20}
$$

Define the finite constant

$$
\mathcal C_2(R_s)=\frac1{(H_s;H_s)_\infty}
\prod_{m\ge2}\delta_m(R_s)^{-1}.
\tag{21}
$$

Equations (9), (12), and (20) give, on the outer polydisk $R_N^+$,

$$
|\mathcal S_{N,r}|
\le N^{2r}\mathcal C_2(R_s)e^{(C+1)s}\varepsilon_N^{-1}.
\tag{22}
$$

The factor $\varepsilon_N^{-1}$ comes from the first-mode Gaussian integral. The product of the three Taylor-norm Cauchy denominators is exactly

$$
\prod_{R_j\in\{Q,H,U\}}
\left(1-\frac{R_j}{(1+\varepsilon_N)R_j}\right)^{-1}
=\frac{(1+\varepsilon_N)^3}{\varepsilon_N^3}.
\tag{23}
$$

Combining (18), (22), and (23) proves

$$
\boxed{
\|\mathcal S_{N,r}\|_{Q,H,U}
\le C_R(N+1)^8N^{2r},
\qquad
C_R=\frac{(1+s)^3e^{(C+1)s}}{s^4}\mathcal C_2(R_s).
}
\tag{24}
$$

The constant is independent of $N$ and $r$. Its common prefactor has logarithm $O_R(\log(N+1))$, so (24) has the required subquadratic rank dependence in (3), again with source constant one. No restriction on the bath degree, its determinant-reduced degree, or the source degree was imposed.

## Sharp scope of the absolute bath

At fixed strict complex parameters, define

$$
T_N(q,h,u)
=\mathbb E_{U(N)}
\exp\!\left(\sum_{m\ge1}\frac{\Re f_m}{m}|p_m(U)|^2\right).
\tag{25}
$$

This is the total variation of the bath in (9), without the scalar $\mathcal Z(h)$. The exact criterion for subquadratic logarithm is

$$
\boxed{
\lim_{N\to\infty}\frac1{N^2}\log T_N=0
\quad\Longleftrightarrow\quad
\Re a_m\ge0\quad\text{for every }m\ge1.
}
\tag{26}
$$

For sufficiency, let $J=\{m:\Re a_m=0\}$. It is finite because $a_m\to1$. Set $d_m=\max(0,\Re f_m)$. For $m\notin J$, one has $d_m<1$ and $\prod_{m\notin J}(1-d_m)^{-1}<\infty$. For $m\in J$, replace $d_m=1$ by $1-N^{-2}$ and use $|p_m|^2\le N^2$. Formula (12) gives

$$
T_N\le
e^{\sum_{m\in J}1/m}
N^{2|J|}\prod_{m\notin J}(1-d_m)^{-1}.
\tag{27}
$$

For the matching subquadratic lower bound, Jensen and (11) imply

$$
\log T_N
\ge\sum_{m\ge1}\frac{\Re f_m}{m}
\mathbb E|p_m|^2
\ge-\sum_{m\ge1}|f_m|> -\infty.
\tag{28}
$$

If instead $\Re a_k<0$ for some $k$, choose $0<b<1/2$ and the smooth positive probability density

$$
d\mu(\theta)=\frac{1+2b\cos(k\theta)}{2\pi}\,d\theta.
\tag{29}
$$

Its only nonzero positive Fourier coefficient is $\mu_k=b$. The quantile-box argument in [the absolute bath pressure note](ward-node-absolute-bath-pressure.md#bath-and-total-variation) applies unchanged to the summable coefficients (10). The Vandermonde contributes $-\sum_m|\mu_m|^2/m$, and the bath contributes $\sum_m\Re f_m|\mu_m|^2/m$. Therefore

$$
\liminf_{N\to\infty}\frac1{N^2}\log T_N
\ge-\frac{b^2}{k}\Re a_k>0.
\tag{30}
$$

For completeness, the argument integrates the Weyl formula over intervals of width $N^{-3}$ about the $N$ quantiles of $\mu$. The volume and factorial normalizations cost $O(N\log N)$. The normalized Vandermonde logarithm converges to the logarithmic energy of $\mu$, with an $O(N\log N)$ diagonal error, while the uniformly convergent bath potential converges to its Fourier energy. These facts give (30) directly and prove necessity in (26).

On a whole parameter polydisk, the exact condition that every $\Re a_m$ be nonnegative is

$$
\boxed{\arcsin Q+\arcsin U+\arcsin H\le\pi/2.}
\tag{31}
$$

An equivalent algebraic form is

$$
\boxed{Q^2+U^2+H^2+2QUH\le1.}
\tag{31a}
$$

Indeed, (31) is equivalent to $H+QU\le\sqrt{(1-Q^2)(1-U^2)}$; squaring gives (31a). Conversely, (31a) implies $Q^2+U^2<1$ because $H>0$, so the nonnegative square-root inequality recovers (31) without a branch ambiguity.

Sufficiency was proved by the argument bound in (14). For necessity, at the tangent points

$$
\begin{aligned}
q&=Q^2-iQ\sqrt{1-Q^2},\\
u&=U^2-iU\sqrt{1-U^2},\\
h&=H^2+iH\sqrt{1-H^2},
\end{aligned}
\tag{32}
$$

one has

$$
a_1=
\frac{\sqrt{1-Q^2}\sqrt{1-U^2}}{\sqrt{1-H^2}}
\exp\!\left(i[\arcsin Q+\arcsin U+\arcsin H]\right).
\tag{33}
$$

If the sum of arcsines exceeds $\pi/2$, it is still strictly below $3\pi/2$, so $\Re a_1<0$. Formula (30) then supplies positive quadratic rank pressure at a point on the polydisk. Thus (31) is sharp for the isolated absolute-bath method, including the boundary polynomial estimate. It is not asserted to be a necessary condition for a signed-packet coefficient bound.

## Relation to the native corner

The result is a three-parameter extension of the node-domain argument in [the existing accretive source note](ward-node-accretive-source.md). At $h=0$ and equal tangential radii $Q=U$, the strict condition reduces to $Q<1/\sqrt2$, matching that note's Gaussian domain. The present result concerns the thermally contracted scalar $p_1$ packet and its full three-variable Taylor norm; it does not establish the full mixed Schur source matrix.

Under the physical monomial substitution $h=quw$ used in [the cofactor normalization](corner-cofactor-procesi-trace.md), take $H=QUW$. Substitution cannot increase the coefficient majorant at these radii. Equation (31a) becomes

$$
Q^2+U^2+Q^2U^2(W^2+2W)\le1.
\tag{33a}
$$

For symmetric radii $Q=U=\varrho$ and $0<W\le1$, the sufficient closed condition $\varrho\le1/\sqrt3$ follows from $2\varrho^2+3\varrho^4\le1$. Thus the theorem supplies a nonempty physical chamber, while the following corner remains excluded.

For fixed $Q,U>0$ with $\arcsin Q+\arcsin U<\pi/2$, condition (31) requires

$$
H\le\cos(\arcsin Q+\arcsin U)
=\sqrt{1-Q^2}\sqrt{1-U^2}-QU<1.
\tag{34}
$$

If $\arcsin Q+\arcsin U\ge\pi/2$, no positive $H$ satisfies (31). Thus increasing $H$ to one at any fixed positive $Q,U$ eventually leaves the chamber. More strongly, the prescribed native corner

$$
H=e^{-c/\theta},\qquad
U=e^{-\theta^{-\kappa}/2},\qquad c>0,\quad\kappa>1,
\tag{35}
$$

has $\arcsin H+\arcsin U\to\pi$, and hence violates (31) for all sufficiently large $\theta$, regardless of the nonnegative thermal radius contribution. The source constant one in (17) and (24) therefore cannot be inserted into the corner entropy criterion.

The positive result is the complete bath estimate (17)–(24) throughout its stated chamber. Beyond that chamber, (30)–(33) show why isolating the absolute Haar bath loses a quadratic rank factor. They give no lower bound for the signed packet, no obstruction to cancellation through the source and bath together, and no resolution of the universal entropy proposition.
