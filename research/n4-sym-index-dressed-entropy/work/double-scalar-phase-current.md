# Phase projection of the attached current

Date: 2026-10-18. The complete canonical current admits an exact decomposition by auxiliary phase occupation. Every nonzero component has at least $\lceil D/3\rceil$ auxiliary slots in the two noncentral cubic-phase charts. A polynomial interpolation construction represents each component on broad phase-product boundaries while preserving the complete source and mixed-hook cancellation. Its new grouped kernel has no established uniform norm. Separately, direct angular subdivision of the ordinary product chain removes its all-central bulk only modulo angular side faces; those faces have generally nonzero periods. These statements distinguish exact support localization from the remaining analytic estimate. The new deductions await independent review.

## Phase domain and canonical component

Let $r=N-D\ge1$, and use the canonical current $a_D^{(r)}$ and product chain $L_D$ of [double-scalar-auxiliary-stop.md](double-scalar-auxiliary-stop.md). Fix three disjoint logarithmic phase boxes $U_0,U_1,U_2$ centered at angles $0,2\pi/3,4\pi/3$, with boundaries $\Gamma_a$. All roots lie strictly inside $U_0$.

Write $\alpha=\max_{s=t,u}|\arg s-2\pi/3|$ and $\delta=\max_s|\log|s||$. Require strict angular and radial margins such that every candidate content

$$
v_i t^a u^b,\qquad a,b\ge0,\quad a+b\le D,
\tag{1}
$$

lies inside $U_{a+b\bmod3}$, separated from its boundary. Sufficient conditions are root angular width plus $D\alpha$ below the phase half-width, and root radial width plus $D\delta$ below the radial half-width. The filled boxes must lie inside the source domain. These conditions are not uniform in unbounded $D$ at fixed nonzero phase deviation; an axis diagram already detects that limitation.

For a positive Young list of total deficit $D$, let $\nu_a$ count its nonroot boxes in phase $a$. Group the canonical labeled residue tori by $\nu=(\nu_0,\nu_1,\nu_2)$. At generic parameters this gives a local cycle $\Gamma^{\rm att}_\nu$ in the union of labeled products having that profile, and

$$
a_D[F]=\sum_{|\nu|=D}a_{D,\nu}[F],\qquad
a_{D,\nu}[F]=\frac1{D!}\int_{\Gamma^{\rm att}_\nu}K_{D\mid r}F\,d\mu.
\tag{2}
$$

This is a decomposition of the selected canonical residue current before broadening. It does not select arbitrary forward-and-reverse residue histories.

Every nonroot box of depth divisible by three has a predecessor of phase two. Choose its left predecessor when available and its lower predecessor otherwise. A phase-two box has at most two such children. Hence

$$
\nu_0\le2\nu_2,\qquad
\boxed{\nu_1+\nu_2\ge\lceil D/3\rceil.}
\tag{3}
$$

All other components in (2) vanish identically. In particular, the canonical all-central component vanishes for $D\ge1$.

The number of ordered Young lists is at most

$$
\sum_{d_1+\cdots+d_r=D}\prod_i p(d_i+1)
\le2^D\binom{r+D-1}{D},
\tag{4}
$$

using $p(d+1)\le2^d$. Each list has $D!$ actual auxiliary labelings. Thus (4) bounds the normalized integer coefficient mass of the small canonical residue-cycle presentation. It does not bound its periods near colliding poles.

## Auxiliary-source extension

The outward-current identity and its holomorphy induction require symmetry only among auxiliary variables. The original roots may be treated as external parameters. Indeed, for a source $H(V;X)$ symmetric in $X$, the lower-current source after retaining outer spectators $Y$ is

$$
H(V;X,Y)\prod_{x\in X,y\in Y}Q(x/y)
\prod_{v\in V,y\in Y}Q(v/y).
\tag{5}
$$

It remains symmetric in the captured auxiliaries. The same spectator separation proves its holomorphy on the shorter sweep. The base case is $H(V;\varnothing)$. Chronological residue support and orientations are unchanged. Therefore the full product-chain identity and joint holomorphy hold for such sources, including holomorphic dependence on the root parameters.

This extension allows a global polynomial phase projector. It avoids inserting a Cauchy source with poles inside the annulus swept by $L_D$.

## Polynomial phase projector

Include all nodes in (1), with their multiplicities, in

$$
P(z)=\prod_{i=1}^r\prod_{a+b\le D}(z-v_i t^a u^b)
=P_0(z)P_1(z)P_2(z),
\tag{6}
$$

where the factors are grouped by phase. Different $P_a$ are coprime throughout the parameter neighborhood, even if nodes inside one phase collide. There is a unique polynomial $E_a$ of degree less than $\deg P$ satisfying

$$
E_a\equiv1\pmod{P_a},\qquad E_a\equiv0\pmod{P_b}\quad(b\ne a).
\tag{7}
$$

For an empty phase group set $E_a=0$. Explicitly,

$$
E_a(y)=\frac1{2\pi i}\oint_{\Gamma_a}
\frac{P(y)-P(z)}{(y-z)P(z)}\,dz.
\tag{8}
$$

The quotient in the numerator is polynomial in $y$. Formula (8) proves holomorphic parameter dependence through every within-phase confluence; only cross-phase separation is required.

The symmetric polynomial

$$
\Pi_\nu(Y)=[s_0^{\nu_0}s_1^{\nu_1}s_2^{\nu_2}]
\prod_{\ell=1}^D\bigl(s_0E_0(y_\ell)+s_1E_1(y_\ell)+s_2E_2(y_\ell)\bigr)
\tag{9}
$$

equals one on candidate alphabets of profile $\nu$ and zero on the others. Consequently

$$
\boxed{
a_{D,\nu}[F]=a_D[\Pi_\nu F]
=\frac1{D!}\int_{L_D}K_{D\mid r}\,\Pi_\nu F\,d\mu.
}
\tag{10}
$$

The last expression uses the complete signed chain. Its polynomial insertion is holomorphic on the full source annulus. Thus the mixed-hook and local center-collision cancellations established for the full current also hold within each profile, under their original domain hypotheses. Coincident candidate nodes cannot belong to different phase boxes. No separate divergent shape weights need to be estimated.

## Exact broad Cauchy representation

For a boundary point $x$ define the polynomial

$$
R_x(y)=\frac{1-P(y)/P(x)}{1-y/x}.
\tag{11}
$$

Its apparent pole at $y=x$ is removable, and at every candidate node $y$ it equals $(1-y/x)^{-1}$. Choose a fixed phase-slot assignment $a_1,\ldots,a_D$ with multiplicities $\nu_a$, and put

$$
H_{\nu,X}(Y)=\frac1{\prod_a\nu_a!}
\sum_{\pi\in S_D}\prod_{j=1}^D
E_{a_j}(y_{\pi(j)})R_{x_j}(y_{\pi(j)}),
$$

$$
\mathcal R_\nu(X;V)=a_D^{(r)}[H_{\nu,X}](V).
\tag{12}
$$

This is a symmetric polynomial test source in $Y$, with coefficients holomorphic while the boundary points avoid all candidate nodes. The auxiliary-source extension therefore applies directly. For every source $F$ holomorphic on the filled phase products,

$$
\boxed{
a_D[F](V)=
\sum_{\substack{|\nu|=D\\\nu_1+\nu_2\ge\lceil D/3\rceil}}
\oint_{\Gamma_{a_1}\times\cdots\times\Gamma_{a_D}}
\mathcal R_\nu(X;V)F(V\cup X)\,d\mu(X).
}
\tag{13}
$$

To verify the normalization, evaluate (12) on one canonical alphabet. The phase factors kill incompatible permutations. A matching alphabet has exactly $\prod_a\nu_a!$ compatible assignments. Each assignment gives its original source evaluation by the ordinary Cauchy formula. The denominator in (12) cancels exactly this multiplicity; there is no additional $D!$.

Equation (13) is an exact phase-supported representation with a new grouped kernel. It preserves the complete physical source. Formula (10), or equivalently the polynomial source in (12), carries the mixed-hook grouping through confluence. It does not assert that $\mathcal R_\nu$ equals the original pair kernel on those broad boundaries.

The interpolation degree is $\deg P=r(D+1)(D+2)/2$. The existing auxiliary norm bound for the original pair kernel does not control the norm of (12). In particular, replacing the polynomial $R_x$ by its meromorphic Cauchy factor inside the $L_D$ integral is invalid: its poles can lie inside that annular sweep. A useful uniform norm for the new grouped kernel, or a controlled local-tube deformation producing the same projection, remains missing.

## What direct angular subdivision cancels

There is a weaker exact localization directly at the product-chain level. Let $A_j$ be the part of $C_j$ in a central angular sector $U_0$, let $A=A_-$, and let $W_j$ be the oriented radial side chain closing the sector between $A$ and $A_j$. Suppose the central swept sector contains no scalar pole, including free-pair poles; a sufficient phase condition is $t^{\pm1}U_0,u^{\pm1}U_0$ disjoint from $U_0$. Cauchy's theorem gives, in periods,

$$
A_j=A-W_j.
\tag{14}
$$

The augmentation of $L_D$ obtained by identifying every circle is zero for $D\ge1$, directly from its recursion. Substituting (14) into its all-central angular part therefore leaves only products with at least one angular side factor. This is zero relative homology modulo those faces, not a zero ordinary period. Already

$$
L_1^{\rm central}=-W_1,
$$

$$
L_2^{\rm central}
=2A(W_2-W_1)+2W_1W_2-W_2^2
\tag{15}
$$

in symmetric periods. The side periods are generally nonzero, and terms with only one side coordinate remain.

Keeping the noncentral angular cells unchanged and replacing only the all-central cell gives an exact whole-chain expansion supported where at least one auxiliary is outside the open central sector or on its angular sides. Its normalized integer coefficient mass is at most $2\cdot6^D$: the initial mass is at most $2^DD!$, and each torus yields at most $(2^D-1)+3^D$ arc/side products. This supplies no separated-slot count proportional to $D$. The stronger count (3) belongs to the canonical phase projection (10)-(13), whose analytic kernel estimate is still required.

## Closed central capacity

There is a stronger support statement for an actual product of closed phase boundaries. Let $U\Subset\mathbb C^*$ have piecewise smooth positively oriented boundary, and suppose

$$
q\overline U\cap\overline U=\varnothing,
\qquad qq'\overline U\cap\overline U=\varnothing,
\qquad q,q'\in\{t,u\}.
\tag{16}
$$

A sufficiently narrow central cubic-phase box satisfies these conditions. Put all roots in $U$, fix $k$ other auxiliary values $Y=(y_1,\ldots,y_k)$, and assume the boundary below avoids every scalar pole. For any source $H(X;Y,V)$ holomorphic near $\overline U^\ell$, no symmetry required, consider

$$
\oint_{(\partial U)^\ell}
\prod_{a<a'}Q(x_a/x_{a'})
\prod_{a,j}Q(x_a/v_j)
\prod_{a,b}Q(x_a/y_b)
H(X;Y,V)\,d\mu(X).
\tag{17}
$$

This period is zero whenever $\ell>2k$.

Indeed, the first separation in (16) removes every central–central and central–root pole from the filled product. The remaining one-variable pole locations belong to

$$
P(Y)=U\cap\bigcup_{b=1}^k
\{t y_b,u y_b,y_b/t,y_b/u\}.
\tag{18}
$$

For one fixed $y_b$, a positive candidate $q y_b$ and an inverse candidate $y_b/q'$ cannot both lie in $U$, since their ratio is $qq'$ and violates the second separation in (16). Thus each $y_b$ supplies at most two locations, and $|P(Y)|\le2k$. At generic parameters these locations are distinct simple poles. Iterated residue integration of (17) sums maps from the $\ell$ central labels to $P(Y)$. A repeated location gives a zero: the central pair kernel is holomorphic there and contains the double zero $Q(1)=0$, while each fixed-location pole is simple in its own variable. Only injective maps can survive. There are none for $\ell>2k$.

The boundary period is holomorphic through collisions of the interior pole locations as long as the boundary remains pole-free. Analytic continuation therefore extends the vanishing through those confluences, retaining any source derivatives that arise in individual residues. There is no contribution at zero because $\overline U\subset\mathbb C^*$.

Consequently, an exact product-phase representation with $\ell$ central and $k$ noncentral physical auxiliary coordinates automatically has

$$
k\ge\lceil(\ell+k)/3\rceil
\tag{19}
$$

in every nonzero closed-product term. This argument does not use Young support. It applies only to closed central boundaries with a holomorphic source and the separation (16); it does not turn the open angular sectors and side faces in (14)-(15) into such a representation.

## Scalar-root limitation

A uniformly pole-free fixed original-kernel phase cycle cannot represent the current through every genuine scalar-root divisor. Already at $D=2,r=1$, the three-box row has

$$
\lim_{t\to\omega}(1-t^3)A_{(3)}(t,u)=1
$$

for a nontrivial cube root $\omega$ and generic $u$. A fixed compact cycle avoiding all kernel poles would give a holomorphic period there, contradicting this nonzero residue. Local canonical tubes or a weighted grouped kernel can retain the pole; parameter-Cauchy contours may avoid it, but their clearance and norm must be established.

Thus exact phase support is available before absolute estimates, and naive central angular bulk cancels only with its faces. The unresolved step is a quantitative, source-compatible realization of that phase-supported current over the required joint scalar and root parameter boundary. None of the coefficient counts above proves the desired forced-action estimate.
