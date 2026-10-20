# Closed square current

Date: 2026-10-20. For two external roots $1,w$ and one or two scalar core variables, actual closed circles give the complete bulk/single/double capture decomposition near $w=tu$. The two-core continued current has a nonzero small closed period at that product divisor. Its coefficient is precisely the canonical four-box square activity, with the complete source evaluated on $(1,t,u,tu)$. The outgoing external divisors $w=t^{-1},u^{-1}$ carry separate fused-root contour currents. These conclusions identify exact local currents; they do not assert cancellation or noncancellation after every sector and trace constraint has been included. The new deduction awaits independent review.

The rational kernel and canonical attachment convention are those of [double-scalar-attached-current.md](double-scalar-attached-current.md). This is a closed-circle realization of the local mechanism in [double-scalar-mixed-square-capture.md](double-scalar-mixed-square-capture.md), retaining the ordinary outgoing walls identified in [double-scalar-mixed-external-wall.md](double-scalar-mixed-external-wall.md).

## Kernel and physical circle

Set

$$
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\qquad d\mu(z)=\frac{dz}{2\pi iz},
\qquad R_s=\mathop{\rm Res}_{z=s}Q(z)\frac{dz}{z}.
\tag{1}
$$

All circles below are positively oriented. First take generic distinct scalars with

$$
|t|=|u|=r>1.
\tag{2}
$$

This restriction supplies particularly transparent actual circular contours. The resulting local meromorphic identities continue to nearby generic unequal scalar moduli while the strict contour separations persist. No color-confluence estimate is asserted here.

Let $F$ be a symmetric holomorphic source of $n+2$ physical slots, for $n=1,2$. Require holomorphy on a neighborhood of the full product annulus containing every circle, radial sweep, external parameter neighborhood, and captured configuration used below. In particular, holomorphy only on the initial boundary torus is insufficient. No source factor is dropped or replaced by its value at an unrelated rank.

For $|w|=1$, define

$$
J_n(w)=\frac{Q(w)}{n!}
\oint_{C_1^n}
\prod_{i<j}Q(x_i/x_j)
\prod_{i=1}^nQ(x_i)Q(x_i/w)
F(1,w,x_1,\ldots,x_n)\,d\mu^n.
\tag{3}
$$

Here $C_a=\{|x|=a\}$. The inverse poles $t^{-1},u^{-1},w/t,w/u$ lie inside $C_1$, while $t,u,tw,uw$ lie outside. The pair kernels have no pole on equal-radius core products.

Continue $w$ from $w_0=tu/r^2$ radially toward $tu$. At every intermediate point $1\le |w|<r^2$, the choice

$$
\rho(w)=\sqrt{|w|}
\tag{4}
$$

keeps all four inverse poles inside $C_{\rho(w)}$ and all four forward poles outside. Indeed,

$$
\max(r^{-1},|w|/r)<\rho(w)<\min(r,r|w|).
\tag{5}
$$

The family of circles is a genuine continuous cycle transport from (3). In a small complex neighborhood of any intermediate $w$, one freezes an admissible radius to obtain holomorphic parameter dependence. At $w=tu$, the two opposite-side pinch pairs are $(t,w/u)$ and $(u,w/t)$. The circle itself cannot pass between these coinciding pairs at the limiting point; the meromorphic continuation is given by the exact capture formula below.

## Complete capture formula

Take $w$ sufficiently close to $tu$ on its physical interior side. Choose fixed radii satisfying

$$
1<\rho<r<R<r\rho<r^2,
\qquad |w|/r<\rho.
\tag{6}
$$

Write

$$
L_w(x)=Q(x)Q(x/w),\qquad a_s(w)=R_sQ(s/w),\quad s=t,u.
\tag{7}
$$

In a one-variable outward deformation from $C_\rho$ to $C_R$, only the fixed-root poles $x=t,u$ are crossed. Therefore the orientation is

$$
\oint_{C_\rho}=\oint_{C_R}
-\mathop{\rm Res}_{x=t}-\mathop{\rm Res}_{x=u},
\tag{8}
$$

where residues in (8) include the measure $dx/x$ and the integrals include $1/(2\pi i)$.

For $n=1$, this gives exactly

$$
\boxed{
J_1(w)=Q(w)\left[
\oint_{C_R}L_w(x)F(1,w,x)\,d\mu(x)
-\sum_{s=t,u}a_s(w)F(1,w,s)
\right].}
\tag{9}
$$

For $n=2$, the full formula is

$$
\boxed{\begin{aligned}
J_2(w)=Q(w)\Bigg[&
\frac12\oint_{C_R^2}Q(x/y)L_w(x)L_w(y)
F(1,w,x,y)\,d\mu(x)d\mu(y)\\
&-\sum_{s=t,u}a_s(w)
\oint_{C_R}Q(s/x)L_w(x)F(1,w,s,x)\,d\mu(x)\\
&+a_t(w)a_u(w)Q(t/u)F(1,w,t,u)
\Bigg].
\end{aligned}}
\tag{10}
$$

To justify (10) without treating the interacting product cycle as a formal binomial, move one core coordinate first. With its partner on $C_\rho$, its forward pair poles have radius $r\rho>R$ and its inverse pair poles have radius $\rho/r<\rho$. After the first coordinate reaches $C_R$, the partner's inverse pair poles have radius $R/r<\rho$, while its forward pair poles have radius $rR>R$. Hence neither step crosses a free-pair divisor. In a captured term $x=s$, the remaining mutual poles have radii $1$ and $r^2$, both outside the swept annulus. Thus the remaining coordinate crosses only $t,u$ again.

A repeated capture at the same root contributes zero because $Q(s/x)$ has a double zero at $x=s$. The two orders of the distinct captures give $2a_ta_uQ(t/u)$; the Weyl factor $1/2!$ in (3) cancels that two. The same factor cancels the two choices of the single captured slot. This proves every coefficient and sign in (10).

All bulk and single-capture integrals over $C_R$ are holomorphic in $w$ on a small disk about $tu$. Consequently (9)–(10) define a single-valued meromorphic continuation there from the actual physical circles.

## Closed product period

Use the logarithmic local variable $h=\log(w/(tu))$, so $dw/w=dh$. Since $Q(z)=Q(z^{-1})$,

$$
Q(t/w)=\frac{R_u}{h}+O(1),\qquad
Q(u/w)=\frac{R_t}{h}+O(1),\qquad
Q(w)=Z_{tu}h+O(h^2),
\tag{11}
$$

where

$$
Z_{tu}=\frac{(tu-1)^3(tu+1)}{(t-1)(u-1)(tu^2-1)(t^2u-1)}.
\tag{12}
$$

The bulk terms vanish at $w=tu$. Each single-capture term is finite there because its simple pole is canceled by the simple zero of $Q(w)$. In particular,

$$
\mathop{\rm Res}_{w=tu}J_1(w)\frac{dw}{w}=0.
\tag{13}
$$

For two core coordinates only the double capture contributes to the residue:

$$
\boxed{
\mathop{\rm Res}_{w=tu}J_2(w)\frac{dw}{w}
=C_{\square}\,F(1,tu,t,u),\qquad
C_{\square}=Z_{tu}R_t^2R_u^2Q(t/u).
}
\tag{14}
$$

Equivalently, if $\gamma_{tu}$ is a sufficiently small positively oriented closed circle about $tu$ in the continued external parameter plane,

$$
\oint_{\gamma_{tu}}J_2(w)\,d\mu(w)
=C_{\square}F(1,tu,t,u).
\tag{15}
$$

This period also has an explicit closed product-chain representative. After fixing $\gamma_{tu}$, take sufficiently small positively oriented core circles $\gamma_t,\gamma_u$ about $t,u$. Their radii are smaller than the minimum distance to the moving poles $w/u,w/t$ for $w\in\gamma_{tu}$, and all other scalar divisors retain clearance. Pair the full three-variable kernel of (3) with

$$
\frac12\,\gamma_{tu}\times
(C_R-\gamma_t-\gamma_u)\times(C_R-\gamma_t-\gamma_u).
$$

Every summand is a closed pole-free product torus. Integrating the small core circles gives precisely (10); repeated-root terms vanish. Thus (15) is a period of an actual signed closed chain, with the inherited exterior-circle orientation, rather than a formal assignment of a pole to an uncontinued moment.

The exact coefficient is

$$
\boxed{
C_{\square}=
\frac{(t-1)^3(u-1)^3(tu+1)(tu^2-1)(t^2u-1)}{(t+1)(u+1)(t-u)^2(t-u^2)(t^2-u)(tu-1)}.
}
\tag{16}
$$

For reference,

$$
R_t=-\frac{(t-1)(u-1)(t^2u-1)}{(t+1)(t-u)(tu-1)},\qquad
R_u=\frac{(t-1)(u-1)(tu^2-1)}{(u+1)(t-u)(tu-1)}.
\tag{17}
$$

Under (2), the generic distinct-color coefficient is nonzero. Thus $F\equiv1$ already gives a nonzero closed external period. For any other holomorphic symmetric source, (14) retains its exact evaluation. If the complete physical regular source $F=e^{R_N}B_N$ has the stated holomorphy, precisely that source is used in (14); a zero of its evaluation may of course annihilate the residue.

The canonical square normalization can be checked directly. First capture the two first-layer children $t,u$ of the root $1$. Their Weyl-normalized fork activity is $R_tR_uQ(t/u)$. The remaining corner satisfies

$$
\mathop{\rm Res}_{w=tu}
Q(w)Q(w/t)Q(w/u)\frac{dw}{w}
=Z_{tu}R_tR_u.
\tag{18}
$$

Multiplying these two factors gives exactly $C_{\square}$. There is no additional growth-order factor or factor $2$. If each of the four physical slots carries the usual scalar diagonal factor $c=(1-tu)/((1-t)(1-u))$, the full scalar square weight is $c^4C_{\square}$; the attachment relative to the root weight carries $c^3C_{\square}$.

Formula (16) is deliberately a distinct-color local residue. The divisors $w=t^2,tu,u^2$ merge when $t=u$, and the isolated coefficient has a double color pole. A uniform confluence statement requires their complete grouping, as in the three-light-factor coefficient of mixed-square-capture. The present computation does not take an absolute value before that grouping.

## Outgoing external period

The outgoing divisors have a different actual circle representative. Fix

$$
r^{-1}<\rho_0<1.
\tag{19}
$$

Transport $w$ radially from $|w|=1$ to a neighborhood of $w=s^{-1}$, with $s=t$ or $u$. One can first shrink all core circles to $C_{\rho_0}$ and then retain them throughout the final neighborhood: the poles $t^{-1},u^{-1},w/t,w/u$ remain inside, and $t,u,tw,uw$ remain outside. Equal-radius core-pair poles remain separated throughout. Shrinking the core circles at the start crosses no pole.

Only the external factor $Q(w)$ is singular at the outgoing wall. Since its logarithmic residue is $-R_s$, the exact result is

$$
\boxed{\begin{aligned}
\mathop{\rm Res}_{w=s^{-1}}J_n(w)\frac{dw}{w}
=-\frac{R_s}{n!}
\oint_{C_{\rho_0}^n}
\prod_{i<j}Q(x_i/x_j)
\prod_{i=1}^nQ(x_i)Q(sx_i)\\
\times F(1,s^{-1},x_1,\ldots,x_n)\,d\mu^n,
\qquad n=1,2.
\end{aligned}}
\tag{20}
$$

For example the $t$-fused one-core kernel is exactly

$$
Q(x)Q(tx)=
\frac{(x-1)(x-tu)(tx-1)(t^2ux-1)}{(x-t)(tx-u)(t^2x-1)(ux-1)}.
\tag{21}
$$

No mixed outgoing factor was removed before deriving (20). The displayed source has all original physical slots, including the two fused external roots.

The product circle $\gamma_{tu}$ can be chosen disjoint from $t^{-1},u^{-1},t^2,u^2$ at generic parameters. Its nonzero period (15) therefore cannot be removed by a local cancellation with terms holomorphic on its enclosed disk. This establishes the necessity of the square current in that local continuation. It does not identify the outgoing current (20) with a current on the same fiber after an unspecified homotopy. A larger external cycle may collect further capture and endpoint terms; its exact relation and bounds remain additional work.

For one core coordinate and the constant source, [double-scalar-closed-five-wall.md](double-scalar-closed-five-wall.md) constructs one global meromorphic continuation and evaluates a closed external circle enclosing all five displayed walls. That larger five-wall period is also nonzero. It rules out a universal annihilation identity for just those scalar currents, while retaining the limitation concerning further physical-sector contributions.

There is no affine-trace or FI projection in (3). The computation concerns closed multiplicative scalar contours and preserves an arbitrary permitted source. It neither complexifies a physical trace section nor supplies the missing interchange of the product residue with the global trace reconstruction.
