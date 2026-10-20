# Inverse cloud above root count

Date: 2026-10-20. The rectangular Cauchy identity also gives a logarithmic bound when the number \(n\) of inverse auxiliaries exceeds the number \(k\) of exposed original roots. Its nonzero terms contain \(2k-n\) first divided differences and \(2(n-k)\) single evaluations. The resulting graph has paths with evaluated endpoints and cycles; only cycles of length at least two consume logarithms. At saturation \(n=2k\), the entire current is one coupled source evaluation. That stronger identity can use a holomorphic \(L^1\) signed-source norm directly, without promoting it to a pointwise original-root bound.

The local determinant identity is [multi-inverse Cauchy period](double-scalar-multi-inverse-cauchy-period.md); the complementary range \(n\le k\) is [coupled inverse cycle bound](double-scalar-coupled-inverse-cycle-bound.md). The actual positive-boundary guard is supplied by [nested cloud period](double-scalar-nested-cloud-period.md). The full outgoing complement, including its mixed square and angular faces, is a separate relative-current operation described below. The deduction awaits independent review.

## Density and source domain

Let \(I\) be a real interval of length \(\ell\), with midpoint \(c\). Use the exact local density

$$
\omega_{k,n}(q;x)=
\frac{\Delta(x)^2\Delta(q)^2H(q;x)}
{\displaystyle\prod_{b=1}^n\prod_{i=1}^k
[(q_b-x_i)^2-a^2]}\,d^nq,
\qquad x\in I^k.
\tag{1}
$$

All original-root and inverse-inverse quadratic zeros appear exactly once. The regular part of the full inverse-inverse interaction and the unchanged physical source remain in \(H\). For the first bound assume

$$
a=i\varepsilon,\qquad
0<\varepsilon<\rho/4,
\qquad
k<n\le2k,
\tag{2}
$$

and that \(H\) is symmetric in \(q\), holomorphic on a common neighborhood \(\Omega^n\), and bounded there by \(M\), uniformly in \(x\in I^k\). The domain contains the closed \(2\rho\)-neighborhood of \(I\).

Choose a Cauchy contour \(\mathcal C\subset\Omega\) enclosing all nodes and their joining segments, with distance at least \(c_0\rho\) from them and length at most \(C(\ell+\rho)\). Define

$$
R=\max_{\zeta\in\mathcal C}|\zeta-c|
\le C(\ell+\rho).
\tag{3}
$$

The clipping \(\nu\) is the actual common angular BV function, with

$$
N_\nu=\|\nu\|_\infty,\qquad V_\nu=\operatorname{TV}(\nu).
\tag{4}
$$

Both scalar heights have the same radial membership. The normalized clipped functional is the full pole-tuple residue of (1), weighted by \(\prod_b\nu(\operatorname{Re}q_b)\), with its original \(1/n!\). Denote it by \(\mathcal S_{k,n}[H]\).

## Single evaluation and graph count

Put

$$
d=n-k,\qquad e=2k-n=k-d.
\tag{5}
$$

For each scalar sign use the \(n\times n\) Cauchy–Vandermonde matrix with its first \(k\) columns

$$
\frac1{q_b-x_i\mp a}
\tag{6}
$$

and its remaining \(d\) columns \(1,(q_b-c),\ldots,(q_b-c)^{d-1}\). The product of the two determinants is precisely the rational factor in (1).

Expand both determinants and relabel the inverse rows so that the first determinant's permutation is fixed. Symmetry of the full source and the common clipping cancels the \(n!\) equivalent row permutations against \(1/n!\). A row assigned a polynomial in both determinants has no pole and gives zero. Hence every surviving row has either two Cauchy denominators or one.

There are exactly \(e=2k-n\) double-denominator rows and \(2d=2(n-k)\) single-denominator rows. A double row gives the first divided difference of the same coupled source in that coordinate. A single row gives its evaluation at \(x_i+a\) or \(x_i-a\), with the actual clipping factor.

The \(d\) polynomial rows of the first determinant must be assigned distinct Cauchy columns of the second determinant. The number of possible remaining permutations is therefore

$$
\frac{k!}{(k-d)!}\,k!
=\frac{(k!)^2}{e!}.
\tag{7}
$$

Each product of polynomial factors has total degree

$$
2\sum_{r=0}^{d-1}r=d(d-1).
\tag{8}
$$

Absorb that actual product into \(H\) for the corresponding term. Its supremum on \(\mathcal C^n\) is at most \(MR^{d(d-1)}\); it remains holomorphic. The original polynomial row coefficients are never treated as additional inverse poles.

As in the \(n\le k\) case, a double row gives a directed edge from its positive-color root to its negative-color root. Each root has exactly one slot of each color. A slot not used by an edge carries a single evaluation. Thus there are \(d\) path components, including isolated roots with two evaluations, and any remaining components are cycles. Each path has one single evaluation at each endpoint. This is the complete denominator count; no fresh \(\Delta(x)^2\) is assigned to a second inverse variable.

## Bound

Set

$$
\begin{aligned}
\mathcal E&=C\left(1+\frac{\ell}{\rho}\right)N_\nu,\\
\mathcal B&=C\left(1+\frac{\ell}{\rho}\right)
\left(V_\nu+N_\nu\frac{\ell}{\rho}\right),\\
\mathcal L_\varepsilon&=
2+\log\left(1+\frac{\ell^2}{\varepsilon^2}\right).
\end{aligned}
\tag{9}
$$

Then, with a numerical constant incorporated into \(\mathcal E,\mathcal B\),

$$
\boxed{
\frac1{k!}\int_{I^k}
|\mathcal S_{k,n}[H](x;i\varepsilon)|\,d^kx
\le
\frac{k!}{e!}\,
M R^{d(d-1)}\ell^d\,
\mathcal E^{2d}\mathcal B^e\,
\mathcal L_\varepsilon^{\lfloor e/2\rfloor}.
}
\tag{10}
$$

The \(1/k!\) is included only if it is the inherited original-root normalization. Without it, multiply the displayed bound by \(k!\).

Here is the full source argument. Apply multivariable Cauchy to each polynomial-weighted coupled source on \(\mathcal C^n\), retaining its actual value \(H(\zeta;x)\) until that identity is used. Each inverse coordinate then has \(h_b(q)=(\zeta_b-q)^{-1}\). A single evaluation is bounded by

$$
\eta=\frac{CN_\nu}{\rho}.
\tag{11}
$$

The double-row first divided difference has the same symmetric majorant \(A_\varepsilon\) as in the coupled cycle bound, with

$$
\|A_\varepsilon\|_{\mathrm{op}}\le\gamma,\qquad
\|A_\varepsilon\|_{\mathrm{HS}}^2
\le\gamma^2\mathcal L_\varepsilon,
\qquad
\gamma=C\left(\frac{N_\nu\ell}{\rho^2}
+\frac{V_\nu}{\rho}\right).
\tag{12}
$$

A path of \(j\) edges, including its two evaluated endpoints, is bounded after integration by

$$
\eta^2\langle1,A_\varepsilon^j1\rangle
\le\eta^2\ell\gamma^j.
\tag{13}
$$

This also holds for \(j=0\), when one original root has two single evaluations. A cycle of \(j\ge2\) edges is bounded by \(\gamma^j\mathcal L_\varepsilon\); a self-cycle uses \(\gamma\) with no logarithm. Consequently one permutation term has integrated bound

$$
MR^{d(d-1)}
[C(\ell+\rho)]^n
\ell^d\eta^{2d}\gamma^e
\mathcal L_\varepsilon^{\lfloor e/2\rfloor}.
\tag{14}
$$

Since \(2d+e=n\), the Cauchy-contour lengths combine with \(\eta,\gamma\) into \(\mathcal E^{2d}\mathcal B^e\). Multiplication by (7), followed by the existing \(1/k!\), proves (10).

At \(n=k\), the same argument has \(d=0,e=k\) and matches the square case of the earlier coupled theorem. At \(n=2k\), no double row remains, so there is no logarithm. For \(n>2k\), some inverse row has no denominator and the current is zero.

## Exact saturated current

The saturated case is stronger than (10). Let

$$
\mathcal Z(x;a)=
\{x_1+a,x_1-a,\ldots,x_k+a,x_k-a\}.
\tag{15}
$$

At generic distinct nodes, a \(2k\)-fold normalized residue can only select every node once. If \(D(q)=\prod_{\zeta\in\mathcal Z}(q-\zeta)\), then

$$
\prod_{\zeta\in\mathcal Z}D'(\zeta)
=(-1)^{(2k)(2k-1)/2}\Delta(\mathcal Z)^2
=(-1)^k\Delta(\mathcal Z)^2.
\tag{16}
$$

The inverse Vandermonde cancels this complete denominator exactly. Thus

$$
\boxed{
\mathcal S_{k,2k}[H](x;a)
=(-1)^k\Delta(x)^2
H(\mathcal Z(x;a);x)
\prod_{i=1}^k
\nu(\operatorname{Re}(x_i+a))
\nu(\operatorname{Re}(x_i-a)).
}
\tag{17}
$$

This identity holds for a general complex \(a\) as long as all nodes lie inside the chosen common domain, with the inherited boundary prescription at cut contacts. In the normal case \(a=i\varepsilon\), its clipping factor is simply \(\prod_i\nu(x_i)^2\). There is no color derivative or product of boundary derivatives. All angular cut faces remain in these evaluated clipping functions.

In particular, for one exposed original root and two inverse auxiliaries,

$$
\boxed{
\mathcal S_{1,2}[H](x;a)
=-\nu(\operatorname{Re}(x+a))
\nu(\operatorname{Re}(x-a))
H(x+a,x-a;x).
}
\tag{18}
$$

The apparent repeated-root derivatives of separately expanded one-inverse operations are absent from the actual normalized two-inverse current.

## Direct holomorphic \(L^1\) source transfer

For (17), a pointwise original-root source bound is unnecessary. Instead assume the source is holomorphic in the inverse variables with values in \(L^1(I^k,dx)\), and that

$$
\sup_{\zeta\in\mathcal C^{2k}}
\int_{I^k}|H(\zeta;x)|\,d^kx
\le M_1.
\tag{19}
$$

Apply its \(2k\)-variable Cauchy representation before setting each inverse coordinate equal to its actual node. Every denominator is at least \(c_0\rho\), even though the evaluated node depends on \(x\). Since \(|\Delta(x)|^2\le\ell^{k(k-1)}\), Tonelli's inequality gives

$$
\boxed{
\int_{I^k}|\mathcal S_{k,2k}[H]|\,d^kx
\le
\ell^{k(k-1)}
\left[
C\left(1+\frac{\ell}{\rho}\right)N_\nu
\right]^{2k}
M_1.
}
\tag{20}
$$

This does not assert that an \(L^1\) function has a pointwise bound. The holomorphic Cauchy kernel transfers the actual diagonal evaluation to the supplied \(L^1\) source norm. Any inherited root factorial multiplies both sides unchanged.

For \(k=1,n=2\), (20) uses only the two-variable holomorphic \(L^1\) norm of the physical source. It is uniform in the color splitting, including a complex approach to confluence, subject to the common domain and radial-cut conditions. The original real-Fourier factor stays outside Cauchy differentiation and has modulus one.

## Guarded positive period and the physical fork

Let \(D_-\) contain the inverse-root chart and let \(D_+\) be the positive domain from the nested construction. Its actual inclusion is

$$
\overline{D_-}/t,\qquad
\overline{D_-}/u,\qquad
tu\,\overline{D_-}
\Subset D_+.
\tag{21}
$$

For positive variables \(z\in\Gamma_+=\partial D_+\), the inverse outgoing nodes \(q=tz,uz\) are therefore outside \(D_-\). Same-phase inverse-inverse poles are also outside the negative domain. Thus a positive period on \(\Gamma_+^m\) preserves the holomorphic inverse tube used in (1), provided every other unremoved pole has been exposed in that form. The polynomial columns in (6) are entire in the common logarithmic coordinate and do not alter this guard. The third inclusion in (21) also guards the mixed product wall of the signed external representation.

At the full-\(Q\) level, the \(k=1,n=2\) saturation is the inverse fork

$$
q_1=v/t,\qquad q_2=v/u,
\qquad
P_f=R_tR_uQ(t/u).
\tag{22}
$$

Its coefficient is regular at generic color confluence:

$$
P_f=
-\frac{(t-1)^2(u-1)^2(tu^2-1)(t^2u-1)}
{(t-u^2)(t^2-u)(tu-1)^2}.
\tag{23}
$$

For \(m\) positive variables on \(\Gamma_+\), its exact regular block retains

$$
\frac{P_f}{m!}
\int_{\Gamma_+^m}
K_m(Z)
\prod_{b=1}^m
Q(z_b/v)Q(tz_b/v)Q(uz_b/v)\,
F_N(v,v/t,v/u,Z;\mathcal X)\,d\mu(Z),
\tag{24}
$$

together with every interaction with remaining original roots and the inherited inverse clipping. The latter are part of the actual density; (24) does not declare them holomorphic if their poles have not been cleared or exposed.

The [boundary row source](double-scalar-boundary-row-source.md) supplies an exact source interface relevant here. Taking its original path \(B=A\), the identity \(T\mathsf X^A=\mathsf Y^A+\mathsf E^A\) leaves a pole-cleared signed core and actual raw boundary-root currents on the original real interval. Their two raw diagonal zeros remain present, and their polynomial quotients have holomorphic external coefficients. When the remaining inverse poles in such a term are exactly the displayed \(k\)-root cloud, (10) applies to its pointwise holomorphic source input, and the saturated term can instead use the stronger \(L^1\) input (19) through (20).

This source interface retains the original Gaussian expectation, physical rank normalization, collective insertion, real trace and raw Fourier character. It does not authorize absorbing an additional uncleared root pole into \(H\). The precise identification of the physical term and its deterministic signed-core allowance must be made before applying (10) or (20).

## Complete outgoing complement

After (22), a positive variable sees

$$
S(z)=Q(z)Q(tz)Q(uz),\qquad z=x/v,
\tag{25}
$$

whose positive outgoing pool is

$$
\left\{\frac v{t^2},\frac v{tu},\frac v{u^2}\right\}.
\tag{26}
$$

The middle node is the genuine mixed square. The exact positive root-current identity subtracts the entire pool from \(\Gamma_+\); it cannot be reduced to two independent axis nodes. With positive angular clipping, the corresponding relative contour identity must also include every cut-face current. For two positive variables it includes both single-face terms and the face-intersection term, with their mutual \(Q\) factor unchanged.

If this fork is the only original-root cluster in the local form, its positive-root pool is empty. The complete regular-minus-outgoing-minus-cut-face current is then zero for \(m>0\). This is a current identity for the same full source, not a separate absolute estimate of the three outgoing activities.

If another original root \(w\) remains uncleared, its positive nodes \(tw,uw\) survive. They are actual residues of the complete density after the subtraction and must be retained, with \(w\) still an original marked coordinate. Thus the isolated-fork cancellation does not prove that a physical large-rank polar block vanishes. The exact one- and two-positive residual operations and their angular faces are recorded in [fork weighted positive current](double-scalar-fork-weighted-positive-current.md).

The concrete progress here is the missing \(n>k\) inverse-cloud estimate, the saturated source-preserving evaluation, and its direct connection to a guarded positive period and a holomorphic signed-source norm. The complete unguarded outgoing operator remains governed by its actual residual roots, return divisors and cut-face incidence.
