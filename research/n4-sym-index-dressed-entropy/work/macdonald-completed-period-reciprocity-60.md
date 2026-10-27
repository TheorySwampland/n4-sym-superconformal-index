# Completed period reciprocity and boundary term

Date: 2026-10-26. Batch 60, from `7cf92a3`. The full completed Hall--Littlewood period has an exact all-rank simultaneous-inversion equation with a finite proper-face boundary functional. It does not equal the reciprocal fresh torus period alone: a nonzero boundary remains already at rank two with the vacuum insertion. The rank-two boundary can be evaluated explicitly for every finite symmetric Laurent insertion and is regular at the antipodal wall, giving an exact principal-part reciprocity there. The all-rank formula preserves the inherited rational period and keeps every signed numerator coefficient.

The entry was reread in full. The result is an analytic residue calculation, with no numerical computation, old rerun, independent review, report edit, or commit.

## Completed functional and pointwise inversion

For an alphabet $U=(U_1,\ldots,U_N)$, put

$$
D_a(U)=\prod_{i,j=1}^N(1-aU_i/U_j),
\qquad
\Delta_N(U)=\prod_{i\ne j}(1-U_i/U_j).
$$

The one-boson measure and complete Hall--Littlewood input sum are

$$
W_{N,x}=\frac{\Delta_N}{D_x},
\qquad
L_N(x,y)=\frac{D_{y/x}}{D_y}.
\tag{1}
$$

They use the normalization of [the completed row carrier](macdonald-completed-row-cofactor-57.md#completed-kernel), including all diagonal factors. For an arbitrary finite symmetric Laurent polynomial $F$, define

$$
\mathcal I_N[F](x,y)
=\frac1{N!}\operatorname{CT}_{\mathrm{in}}
F(U)\frac{\Delta_N(U)D_{y/x}(U)}{D_x(U)D_y(U)}.
\tag{2}
$$

The defining constant term uses unit circles and $0<|x|,|y|<1$. Equation (2) is the full input-size and input-length sum, not a single row or marked minor. Its inherited value elsewhere is the rational continuation of this defining period.

Because $\prod_{i,j}U_i/U_j=1$ and the ordered-pair set is invariant under ratio inversion,

$$
D_{a^{-1}}(U)=(-a)^{-N^2}D_a(U).
\tag{3}
$$

Consequently the complete rational kernel $K_N=\Delta_ND_{y/x}/(D_xD_y)$ obeys

$$
\boxed{\quad
K_N(U;x^{-1},y^{-1})=(-1)^N x^{2N^2}K_N(U;x,y).
\quad}
\tag{4}
$$

At the actual physical relation $y=x/p$, the input factor itself has the exact form

$$
\boxed{\quad
L_N(x,x/p)=x^{-N^2}\frac{D_p}{D_{p/x}}.
\quad}
\tag{5}
$$

Neither (4) nor (5) specifies a continued integration cycle. Inverting a denominator parameter swaps its inward and outward pole families. Those families must still be tracked in the period.

Throughout the functional equations below, the same insertion $F$ is retained on both sides. If its coefficients depend on physical parameters, they are not silently replaced by their reciprocals. For example, $\mathcal I_N[F_{x,p}](1/x,p/x)$ means the original insertion $F_{x,p}$ integrated against the reciprocal kernel.

## Rank-two pole calculation

Take $N=2$ and first project the insertion to central charge zero:

$$
f(t)=\operatorname{CT}_v F(tv,v).
\tag{6}
$$

It is a finite Laurent polynomial and, by the symmetry of $F$, satisfies $f(t)=f(t^{-1})$. Put

$$
z=\frac yx,
\qquad
C(x,y)=\frac{(1-z)^2}{(1-x)^2(1-y)^2},
$$

$$
R(t;x,y)
=-\frac{(t-1)^2(1-zt)(t-z)}
{(1-xt)(t-x)(1-yt)(t-y)}.
\tag{7}
$$

The exact period is

$$
\mathcal I_2[F](x,y)
=\frac{C(x,y)}2\operatorname{CT}_{\mathrm{in}}f(t)R(t;x,y).
\tag{8}
$$

Initially $|x|,|y|<1$. The included poles of the one-form

$$
\omega(t)=f(t)R(t;x,y)\frac{dt}{t}
$$

are $0,x,y$; the poles $x^{-1},y^{-1}$ are excluded. Denote their residues by $A_0,A_x,A_y,A_{1/x},A_{1/y}$. Generic parameters are used during the calculation, and the resulting rational identities extend meromorphically across removable coincidences.

Both $f$ and $R$ are invariant under $t\mapsto t^{-1}$. The one-form changes sign, giving

$$
A_{1/x}=-A_x,\qquad A_{1/y}=-A_y.
\tag{9}
$$

Thus the inherited period is $C(A_0+A_x+A_y)/2$. The defining pole families for the simultaneously inverted period are instead $0,x^{-1},y^{-1}$. Applying the pointwise factor in (4) gives

$$
\mathcal I_2[F](x^{-1},y^{-1})
=\frac{x^8C(x,y)}2(A_0-A_x-A_y).
$$

This proves the exact functional equation

$$
\boxed{\quad
\mathcal I_2[F](x,y)+x^{-8}\mathcal I_2[F](x^{-1},y^{-1})
=\mathcal B_2[F](x,y),
\quad}
\tag{10}
$$

with the finite boundary operator

$$
\boxed{\quad
\mathcal B_2[F](x,y)
=C(x,y)\operatorname{Res}_{t=0}
f(t)R(t;x,y)\frac{dt}{t}.
\quad}
\tag{11}
$$

The plus sign on the left of (10) comes from the swapped cycle, even though the pointwise rank-two factor in (4) has positive sign. Equation (11) is precisely the boundary residue omitted by a pointwise inversion argument.

If $f(t)=\sum_{k=-K}^K f_kt^k$ and $R(t)=\sum_{j\ge0}R_jt^j$ near zero, then

$$
\mathcal B_2[F]=C(x,y)\sum_{j=0}^K f_{-j}R_j.
\tag{12}
$$

Hence (10) is an explicit finite functional equation for every permitted insertion; it does not leave an unevaluated infinite input-size sum.

## Vacuum boundary and physical specialization

For $F=1$, the origin residue is $R(0)=x^{-2}$. Thus

$$
\boxed{\quad
\mathcal I_2[1](x,y)+x^{-8}\mathcal I_2[1](x^{-1},y^{-1})
=\frac{(1-y/x)^2}{x^2(1-x)^2(1-y)^2}.
\quad}
\tag{13}
$$

In particular this boundary is not caused by a source truncation or an incomplete Hall--Littlewood sector. It is already present after the complete input sum and with the vacuum insertion.

At $y=x/p$, equation (10) becomes

$$
\mathcal I_2[F](x,x/p)
=-x^{-8}\mathcal I_2[F](1/x,p/x)+\mathcal B_2[F](x,x/p).
\tag{14}
$$

The second period is a fresh small-parameter period in the chamber $|1/x|<1$, $|p/x|<1$, followed by its own rational continuation. For $F=1$ the boundary is explicitly

$$
\boxed{\quad
\mathcal B_2[1](x,x/p)
=\frac{(1-p)^2}{x^2(1-x)^2(p-x)^2}.
\quad}
\tag{15}
$$

Therefore a signed equality of the two full periods without a boundary term is false.

## Fresh small-nome period with the original first parameter

The pointwise identity (5) suggests another fresh period,

$$
\mathcal J_N[F](x,p)
=\frac1{N!}\operatorname{CT}_{\mathrm{fresh}}
F(U)\frac{\Delta_N(U)D_p(U)}{D_x(U)D_{p/x}(U)},
\tag{16}
$$

defined for $|x|<1$ and $|p/x|<1$. At rank two this fresh contour includes $0,x,1/y$, whereas the inherited period in (8) includes $0,x,y$. Thus

$$
\mathcal I_2[F](x,x/p)-x^{-4}\mathcal J_2[F](x,p)
=C(x,x/p)A_y.
$$

The residue is elementary:

$$
\operatorname{Res}_{t=y}R(t;x,y)\frac{dt}{t}
=\frac{(1-y)(1-x)(x-y^2)}{x^2(1+y)(1-xy)(y-x)}.
$$

Consequently the exact one-sided continuation defect is

$$
\boxed{\quad
\mathcal I_2[F](x,x/p)
=x^{-4}\mathcal J_2[F](x,p)
+\frac{(1-p)(p^2-x)}{x^2(1-x)(p^2-x^2)(p-x^2)}\,f(x/p).
\quad}
\tag{17}
$$

The last term is a value of the original insertion on the crossed pole family. This is an inherited-contour correction, not an extra freely chosen residue prescription. Formula (17) keeps the original first parameter, while (14) inverts it as well; the two fresh periods are different.

## Antipodal principal part

Assume that the coefficients of $F$ are holomorphic at $x=-1$, with a finite Laurent dependence on $p$ at each requested source coefficient. Put $h=1-x^2$ on the branch $x=-\sqrt{1-h}$.

Every fixed Taylor coefficient $R_j$ in (12) has denominators only from powers of the nonzero parameters $x,y$. The remaining scalar $C$ contributes only $(1-x)^{-2}(1-y)^{-2}$. After $y=x/p$, these are regular at $x=-1$ for sufficiently small nonzero $p$, and have a common meromorphic small-$p$ germ. Thus $\mathcal B_2[F](x,x/p)$ is holomorphic in $h$ at zero. The explicit defect in (17) is likewise regular there. For example,

$$
\mathcal B_2[1](-1,-1/p)=\frac{(1-p)^2}{4(1+p)^2}.
\tag{18}
$$

Writing $\operatorname{PP}_h$ for the negative-power part of the inherited normal Laurent expansion, the two exact consequences are

$$
\boxed{\quad
\operatorname{PP}_h\!\left[
\mathcal I_2[F](x,x/p)+x^{-8}\mathcal I_2[F](1/x,p/x)
\right]=0,
\quad}
\tag{19}
$$

$$
\boxed{\quad
\operatorname{PP}_h\mathcal I_2[F](x,x/p)
=\operatorname{PP}_h\!\left[x^{-4}\mathcal J_2[F](x,p)\right].
\quad}
\tag{20}
$$

Under simultaneous inversion the fresh normal coordinate is $1-x^{-2}=-h/(1-h)$; this change must be retained when comparing individual Laurent coefficients in (19). Regular physical scalar factors do not spoil (19)--(20). The statement is coefficientwise applicable to a finite source coefficient or finite polynomial filter satisfying the displayed regularity condition; it does not replace the insertion by its reciprocally transformed physical family.

## All-rank boundary functional

There is an exact all-rank version of (10). The boundary can be isolated by a finite affine-flow identity, without choosing a new contour after physical specialization.

First replace $F$ by its central-charge-zero component $F_0$; this does not change (2). With $t=y/x$, expand only the finite Laurent numerator:

$$
\Delta_N(U)F_0(U)D_t(U)
=\sum_\beta c_\beta(t)U^{-\beta},
\qquad \sum_i\beta_i=0.
\tag{21}
$$

Keep the two denominator colors on separate copies of the complete directed graph on $N$ vertices, including loops. Let $A$ be its incidence matrix, with tail-minus-head convention, and define

$$
H_\beta(x,y)
=\sum_{\substack{z\in\mathbb Z_{\ge0}^{2N^2}\\Az=\beta}}
x^{|z_x|}y^{|z_y|}.
$$

Then, in the defining chamber and hence as the inherited rational continuation,

$$
\mathcal I_N[F](x,y)=\frac1{N!}\sum_\beta c_\beta(y/x)H_\beta(x,y).
\tag{22}
$$

Write $\epsilon=(-1)^N$ and $\Omega=(xy)^{N^2}$. The full circulation cone has dimension $2N^2-N+1$. Its positive integral points are exactly the all-ones edge vector plus its nonnegative integral points, because every vertex has balanced in-degree and out-degree in each color. The homogeneous cone reciprocity used in [the affine-flow formula](macdonald-flow-face-reciprocity-52.md#one-common-inversion-identity) therefore gives

$$
\boxed{\quad
H_0(x^{-1},y^{-1})=-\epsilon\,\Omega\,H_0(x,y).
\quad}
\tag{23}
$$

For each $\beta$, choose a direct routing $u_\beta$ from its positive divergences to its negative divergences, using only $x$-colored edges. It can be chosen with

$$
Au_\beta=\beta,\qquad
k_\beta:=|u_\beta|=\frac12\|\beta\|_1.
$$

Let $u_\beta^{\rm rev}$ reverse those directed edges, and set $v_\beta=u_\beta+u_\beta^{\rm rev}$. It is a circulation of total $x$-degree $2k_\beta$. Define the exact strip series

$$
\begin{aligned}
R_\beta(x,y)
&=H_\beta(x,y)-x^{k_\beta}H_0(x,y),\\
J_\beta(x,y)
&=(1-x^{2k_\beta})H_0(x,y).
\end{aligned}
\tag{24}
$$

The first series counts exactly the affine flows $Az=\beta$ for which at least one coordinate satisfies $z_e<(u_\beta)_e$. The second counts circulations for which at least one coordinate satisfies $z_e<(v_\beta)_e$. Thus these differences are finite unions of bounded-coordinate strips; they are not differences that must be estimated separately.

Using (23) inside (24) yields

$$
H_\beta(x,y)+\epsilon\Omega^{-1}H_\beta(x^{-1},y^{-1})
=R_\beta(x,y)+\epsilon\Omega^{-1}R_\beta(x^{-1},y^{-1})
-x^{-k_\beta}J_\beta(x,y).
\tag{25}
$$

On the finite numerator, (3) gives $c_\beta(t^{-1})=\epsilon t^{-N^2}c_\beta(t)$, with $F$ held fixed. Combining this identity with (22) and (25) proves

$$
\boxed{\quad
\mathcal I_N[F](x,y)+x^{-2N^2}\mathcal I_N[F](x^{-1},y^{-1})
=\mathcal B_N[F](x,y),
\quad}
\tag{26}
$$

where

$$
\boxed{\quad
\mathcal B_N[F]
=\frac1{N!}\sum_\beta c_\beta(y/x)
\left[
R_\beta(x,y)+\epsilon\Omega^{-1}R_\beta(x^{-1},y^{-1})
-x^{-k_\beta}J_\beta(x,y)
\right].
\quad}
\tag{27}
$$

The zero divergence contributes nothing to (27). Different direct-routing choices give different strip decompositions of the same boundary functional. The complete signed numerator in (21) is still present; no absolute coefficient bound is taken.

## Explicit proper-face strip

For a nonnegative integral edge vector $a$, order its nonzero coordinates and put

$$
T_{\gamma,a}(w)
=\sum_{\substack{Az=\gamma,\ z\ge0\\z\not\ge a}}w^z.
$$

Assign each flow to its first deficient coordinate $e$, and set its value there to $j<a_e$. Subtract $a_f$ from each earlier coordinate. This gives the disjoint finite identity

$$
\boxed{\quad
T_{\gamma,a}(w)
=\sum_{e\in\operatorname{supp}a}\sum_{j=0}^{a_e-1}
w_e^j\prod_{f<e}w_f^{a_f}
H^{G\setminus e}_{\gamma-jA_e-\sum_{f<e}a_fA_f}(w).
\quad}
\tag{28}
$$

The superscript means that the edge $e$ has been deleted. This is an exact first-deficient-coordinate partition, not inclusion--exclusion. Its recession cone is the proper face where the deleted edge has zero flow. Here the face is proper because the full graph has a positive circulation using every edge.

In (27), $R_\beta=T_{\beta,u_\beta}$ has $k_\beta$ strip terms and $J_\beta=T_{0,v_\beta}$ has $2k_\beta$ terms. Thus each numerator monomial uses at most $4k_\beta$ deleted-edge affine periods across the three displayed terms. This is a per-monomial exact decomposition; it is not a bound on the total size or norm of the signed numerator expansion.

If desired, apply the existing affine-flow reciprocity to each deleted-edge graph. This yields translated homogeneous proper-face cones with one common edge inversion. After $y=x/p$, a reciprocal simple-cycle factor has denominator

$$
1-x^{-\ell}p^b,
\qquad 1\le\ell\le N,\qquad 0\le b\le\ell.
\tag{29}
$$

Colored cycles with $b>0$ are regular at $p=0$. Even zero-color cycles with $b=0$ can still meet $x=-1$. Deleting an edge does not in general remove a vertex or eliminate those cycles. Therefore proper-face support alone does not prove that the all-rank boundary is regular at the antipodal wall; the rank-two residue evaluation supplies additional cancellation in that case.

## Scope

Equations (26)--(28) give an exact reciprocal functional equation at every rank with arbitrary finite insertion, including a finite signed boundary decomposition that preserves the inherited period. Equations (10)--(17) evaluate the distinction explicitly at rank two: full input completion does not remove the inherited-cycle defect. Equations (19)--(20) also identify an exact cancellation after projection to the rank-two antipodal principal part.

At higher rank the boundary strata can retain all $N$ vertices and nontrivial circulation periods. The rank-two regularity argument does not prove that their signed sum is regular or negligible. A fresh small-$p$ period therefore cannot be substituted for the full inherited period at arbitrary rank without retaining or controlling those boundary contributions. No unsigned marked-core estimate, full-polar bound, or entropy conclusion is inferred here.
