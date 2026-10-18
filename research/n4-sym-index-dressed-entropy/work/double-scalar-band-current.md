# Double scalar band current

Date: 2026-10-18. A family of separated depth domains with strict forward nesting gives an ordinary product-contour representative of the attached current from [double-scalar-attached-current.md](double-scalar-attached-current.md). The proof integrates in increasing depth and therefore excludes reverse attachments even when their final positions lie in a positive-depth band. The construction retains all $r=N-D$ root variables and uses only $D$ auxiliary variables.

The conditional contour lemma and the three-phase geometry are established below. The source must be holomorphic on the stated domains. A signed estimate for the narrow-band core or its trace remains open. This new argument awaits independent review.

## Notation

Use the kernel and normalization of [double-scalar-common-circle.md](double-scalar-common-circle.md):

$$
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\qquad
c=\frac{1-tu}{(1-t)(1-u)}.
\tag{1}
$$

For fixed roots $V=(v_1,\ldots,v_r)$ and auxiliaries $X=(x_1,\ldots,x_D)$, write

$$
\mathscr Q_r(V)=\prod_{i<j}Q(v_i/v_j),
\qquad
\mathscr K_{D\mid r}(X;V)
=\prod_{a<b}Q(x_a/x_b)\prod_{a,j}Q(x_a/v_j).
\tag{2}
$$

A box $(i,j)$ has content $t^i u^j$ and depth $i+j$. Let $C_\lambda=A_\lambda/c^{|\lambda|}$ be the activity in the common-circle note. Its local recursion is

$$
C_{\lambda\cup\{a\}}
=C_\lambda\operatorname*{Res}_{z=\chi_a}
\left[\prod_{\chi\in\lambda}Q(z/\chi)\right]\frac{dz}{z},
\qquad C_{(1)}=1,
\tag{3}
$$

where a residue at $(1-\chi_a/z)^{-1}$ has positive orientation. The recursion and its arm-leg evaluation are proved in [double-scalar-grouping.md](double-scalar-grouping.md).

## Band lemma

Fix $r\ge1$ and $D\ge1$. Suppose there are bounded domains

$$
B_0,B_1,\ldots,B_{D+1}\subset\mathbb C^*
\tag{4}
$$

with piecewise smooth boundaries, pairwise disjoint closures, and closures bounded away from zero. A domain may have finitely many components or holes; its boundary carries the usual positive orientation, including the negative orientation of a hole. Assume

$$
v_j\in B_0,
\qquad
q\overline B_d\Subset B_{d+1}
\quad(q=t,u;\ 0\le d\le D).
\tag{5}
$$

Here $\Subset$ means compact containment. The extra domain $B_{D+1}$ is a guard domain and is not integrated. It excludes forward poles beyond the largest allowed depth from all integration domains.

Let $F(V\cup X)$ be symmetric and holomorphic on a neighborhood of

$$
\{V\}\times
\left(\bigcup_{d=1}^{D}\overline B_d\right)^D.
\tag{6}
$$

For root-dependent or scalar-dependent continuation, require joint holomorphy on a corresponding open neighborhood, with the strict gaps in (5) retained. Set

$$
\Gamma=\sum_{d=1}^{D}\partial B_d.
\tag{7}
$$

Then the ordinary product contour $\Gamma^D$ represents the attached current on this source class. Explicitly,

$$
\boxed{
\mathcal G_{r+D,r}(V;t,u;F)
=c^r\mathscr Q_r(V)\,
\frac{c^D}{D!}
\int_{\Gamma^D}\mathscr K_{D\mid r}(X;V)F(V\cup X)
\prod_{a=1}^{D}\frac{dx_a}{2\pi i x_a}.
}
\tag{8}
$$

The identity is first proved for generic scalar parameters and roots, so distinct scalar contents do not coincide and different roots do not have scalar-monomial ratios. It then extends through collisions wherever the source and the contour integral remain jointly holomorphic. The $D=0$ convention is the empty auxiliary integral $F(V)$.

The hypotheses also exclude reverse root poles without a separate assumption. If $v_j/q$ belonged to some $\overline B_d$, $1\le d\le D$, then $v_j$ would belong to $q\overline B_d\subset B_{d+1}$, contradicting $v_j\in B_0$ and disjointness.

## Increasing-depth proof

Expand $\Gamma^D$ into its finitely many band assignments $d_a\in\{1,\ldots,D\}$. For each assignment, integrate in weakly increasing $d_a$, breaking ties by a fixed auxiliary-label order. The original product integrand has no pole on these product boundaries, so changing the order of its ordinary contour integrations is legitimate.

Consider a variable $z$ on $\partial B_d$ and a still free variable $y$ on $\partial B_e$, where $e\ge d$. Their possible pair poles are $z=qy$ and $z=y/q$, for $q=t,u$.

The first pole lies in $q\partial B_e\subset B_{e+1}$ and therefore lies outside $\overline B_d$. For the second pole to lie in $\overline B_d$, one would need $y\in q\overline B_d\Subset B_{d+1}$. If $e\ne d+1$, the domains are disjoint. If $e=d+1$, the free variable lies on the boundary of $B_{d+1}$ and is outside the strictly contained set $q\overline B_d$. Thus no still free variable contributes a pole inside the current domain.

Previously captured variables have smaller or equal depth. A reverse pole from a frozen content $y\in B_e$, $e\le d$, cannot lie in $B_d$: otherwise $y\in qB_d\subset B_{d+1}$, contrary to disjointness. A forward pole $z=qy$ can lie in $B_d$ only when $e=d-1$. The same statement applies to the frozen roots at depth zero. Consequently the only possible residues are forward additions to the already captured alphabets.

Inductively, each alphabet is a Young diagram rooted at its fixed $v_j$. At a proposed unoccupied box $(i,j)$ of current depth, no box of larger depth has been frozen. The net forward pole order is therefore

$$
\mathbf1_\lambda(i-1,j)
+\mathbf1_\lambda(i,j-1)
-\mathbf1_\lambda(i-1,j-1),
\tag{9}
$$

with the indicator set to zero outside the nonnegative lattice. For a Young diagram this is one exactly at an addable corner and is nonpositive otherwise. On an axis, the one existing predecessor gives the usual simple addable pole. In the interior, a missing predecessor is canceled by the southwest numerator zero.

At a repeated occupied content, $Q(1)$ contributes a double zero. Since larger-depth boxes have not yet been frozen, there are no reverse-neighbor poles to undo this cancellation; the possible incoming forward poles do not produce a duplicate capture. Thus only one label can occupy each box. This use of increasing depth is essential: the fully grown rational product of an arbitrary diagram can have reverse poles at occupied contents.

All contributing residues are consequently the simple local corner residues (3). Other roots and their captured clusters have analytic cross factors at a generic corner, so their factors are merely evaluated there. Any band assignment that cannot attach every variable gives zero, since the remaining contour integral has no enclosed pole. There is no residual free scale or unanchored component.

## Multiplicity

Fix an ordered Young list $\boldsymbol\lambda=(\lambda_1,\ldots,\lambda_r)$ with total deficit $D$, and assign the $D$ auxiliary labels bijectively to its nonroot boxes. Every assigned box belongs to exactly one band, determined by its depth. The fixed increasing-depth integration order then gives exactly one residue branch. All parents have smaller depth and have already been captured; boxes of equal depth can be processed in the fixed label order.

Conversely, a nonzero branch determines precisely such a Young list and label assignment. There are exactly $D!$ assignments, with no factor counting arbitrary Young growth orders. By (3), each assignment has internal weight $\prod_j C_{\lambda_j}$, and all cross factors remain the original box-pair factors. Hence

$$
\int_{\Gamma^D}\mathscr K_{D\mid r}F\,d\mu(X)
=D!\sum_{\substack{\lambda_j\ne\varnothing\\
\sum_j(|\lambda_j|-1)=D}}
\left(\prod_j C_{\lambda_j}\right)
\frac{\mathcal K_{\boldsymbol\lambda}(V)}{\mathscr Q_r(V)}
F(V_{\boldsymbol\lambda}(V)).
\tag{10}
$$

Multiplication by $c^{r+D}/D!$ gives (8). It also identifies this contour integral with the canonical attached current, whose evaluation is the same finite Young-list sum.

The first degenerate square illustrates why no tableau factor appears. Its logarithmic local form is

$$
K\,\frac{c_0\,da\,db\,dc_0}
{ab(c_0-a)(c_0-b)},
\qquad |a|,|b|<|c_0|.
\tag{11}
$$

Integrating the two depth-one variables first leaves $K\,dc_0/c_0$, so a labeled square contributes $K$ once.

## Reverse attachment

Point inclusion alone does not decide which residues a product contour contains. At deficit three, the row $\{1,t,t^2\}$ has a nonzero reverse candidate at $t^2/u$, which has positive total depth one:

$$
\operatorname*{Res}_{z=t^2/u}
c\,Q(z)Q(z/t)Q(z/t^2)\frac{dz}{z}
=\frac{(t^2-u)(tu^2-1)(t^2+t+1)}
{(t-u)(t+u)(t^3-u)}.
\tag{12}
$$

It does not survive $\Gamma^3$. A depth-one variable is integrated before the free depth-two variable, whose reverse pole lies outside the smaller domain by (5). Equivalently, near the proposed tuple $(t,t^2,t^2/u)$, the local poles have form $a(b-a)(b-c_0)$, with $a,c_0$ in the smaller depth-one domains and $b$ in the larger depth-two domain. Integrating $b$ first sums both parent-channel residues and gives a divided difference holomorphic in $c_0$; its remaining contour integral is zero. The strict nesting implements this cancellation.

Thus excluding depth zero and negative depth is insufficient by itself. The nesting and nonintersection conditions in (5) are the operative hypotheses.

## Three-phase geometry

Use the physical diagonal parameters from [double-scalar-geometry.md, equation (23)](double-scalar-geometry.md):

$$
\beta=\frac{\pi(3-v)}{\sqrt v(v+1)},
\qquad d=\frac{v-1}{2v},
\qquad
\tau=\frac{(3-v)(-1+i\sqrt v)}{2v(v+1)},
\qquad 1<v<3.
\tag{13}
$$

In the Gaussian coordinate $x=i\xi/\tau$, the multiplicative variable is $z=e^{2\pi\tau x}$. Its period and the equal-scalar translation are

$$
P=\frac{i}{\tau},\qquad S=\frac{id}{\tau}.
\tag{14}
$$

Direct substitution gives the exact identities

$$
T:=3S-P=-\sqrt v+i,
\qquad
\operatorname{Re}P
=\frac{2v^{3/2}}{3-v}
=\frac{2\pi v}{\beta(v+1)}.
\tag{15}
$$

Work on the cylinder $\mathbb C/P\mathbb Z$. The depth centers are

$$
c_n=nS-\left\lfloor\frac n3\right\rfloor P.
\tag{16}
$$

Writing $n=3k+a$, $a\in\{0,1,2\}$, gives $c_n=aS+kT$. Thus equal phase classes are separated horizontally by $\sqrt v$ per three depth steps. Different phase charts have leading horizontal separation $\operatorname{Re}P/3$, of order $\beta^{-1}$. The correction $T$ must be retained; replacing the three-step translation by zero would erase the depth separation.

Suppose the root clump satisfies $|\operatorname{Re}x|<\epsilon$ and $|\operatorname{Im}x|\le1$. Allow small scalar splittings

$$
S_t=S+\delta_t,\qquad S_u=S+\delta_u,
\qquad
\delta_R=\max_q|\operatorname{Re}\delta_q|,
\quad
\delta_I=\max_q|\operatorname{Im}\delta_q|.
\tag{17}
$$

Choose $m>0$ and set, for $0\le n\le D+1$,

$$
w_n=\epsilon+n(\delta_R+m),
\qquad
R_n=1+n(\delta_I+m),
$$

$$
\widetilde B_n
=c_n+\{x:|\operatorname{Re}x|<w_n,
\ |\operatorname{Im}x|<R_n\}.
\tag{18}
$$

Increase $R_0$ slightly above one if roots may occur at the stated vertical endpoints, and use that increased value in every $R_n$. On the cylinder, translation by either $S_q$ sends $\overline{\widetilde B_n}$ strictly inside $\widetilde B_{n+1}$, with margin at least $m$ in each coordinate. At a phase-chart transition the needed subtraction of $P$ is exactly the one in (16).

The following conservative inequalities ensure disjointness of all depths $0,\ldots,D+1$, including their periodic representatives:

$$
w_{\max}:=w_{D+1}<\frac{\sqrt v}{4},
\qquad
\frac{\operatorname{Re}P}{3}
>(D+2)\sqrt v+2w_{\max}.
\tag{19}
$$

For equal phase classes, the first inequality leaves a positive horizontal gap between centers separated by $\sqrt v$. For different classes, the smallest phase separation modulo $P$ is $\operatorname{Re}P/3$; the finite depth corrections are bounded by $(D+2)\sqrt v$, and the second inequality leaves room for both widths. These same bounds prevent a rectangle from meeting its nontrivial period translates. The rectangle height does not enter this horizontal separation argument.

Their images

$$
B_n=\{e^{2\pi\tau x}:x\in\widetilde B_n\}
\tag{20}
$$

therefore satisfy the geometric hypotheses (4)–(5). The source-holomorphy hypothesis (6) remains a separate requirement.

For each fixed $D$, sufficiently small positive $\beta$ makes the second inequality in (19) available. After fixing such a positive $\beta$, choose $\epsilon$, $m$, and the scalar splitting bounds so that the first inequality has an open margin. All contour separations then persist on an open parameter neighborhood. A bounded displacement of $S_q=i\Delta_q/\tau$ corresponds to an $O(\beta)$ displacement of the original scalar potential $\Delta_q$, since $|\tau|=O(\beta)$ on this path. Its constant must be small enough for the chosen margins. No fixed neighborhood independent of $D$ or extending to $\beta=0$ is asserted.

## Analytic scope

With the strict margins retained, the auxiliary boundary integral is jointly holomorphic through $t=u$ and through collisions of roots inside the clump, provided the source is jointly holomorphic there. The original kernel on the boundary has no scalar pair pole, and the contours can be held fixed on a smaller parameter neighborhood. Thus the generic-root residue identity extends across those collisions without estimating individual Young terms or dividing by their mixed scalar gaps.

Source holomorphy is needed on the filled band domains and throughout any proposed deformation to them. A Gaussian height $R$ produces gauge logarithmic radial spread $O(\beta R)$ under $z=e^{2\pi\tau x}$. The convergence annulus of the physical plethystic exponential can itself have width only $O(\beta)$. Consequently taking $\beta$ smaller does not by itself make an arbitrary fixed tall cap admissible: an $R$-compatible holomorphic continuation is an additional hypothesis. No such continuation is proved here.

There is also a separate compact-mean limitation. A joint translation removes a linear mean-coordinate or Fayet–Iliopoulos term only after the full cycle has been completed so that the common translation is legitimate. For a finite root cube with real integration parameters $s_i\in[-L,L]$, writing $s_i=m+y_i$ and $\sum_i y_i=0$ gives

$$
-L-\min_i y_i\le m\le L-\max_i y_i.
\tag{21}
$$

The mean interval depends on the relative coordinates. Shifting that interval produces endpoint currents; they cannot be discarded by completing the square in the integrand. The band lemma does not complete this mean cycle or estimate those endpoint currents.

This gives a concrete representative with $D$ auxiliary variables, all $r=N-D$ roots retained, and no separation cost proportional to the number of roots. It establishes an algebraic and contour reduction only. The narrow-band signed core estimate, its corresponding trace estimate, and any control needed to sum over unbounded deficit remain open. In particular, no total-variation bound or rank-uniform signed pressure conclusion is supplied here.
