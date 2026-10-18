# Double scalar deficit-two cycle

Date: 2026-10-18. The canonical attached current at deficit two has an exact contour enlargement identity near a cubic scalar phase. Its broad auxiliary products are separated from scalar poles at a scale proportional to temperature. The correction contains a marked inverse-root current and pure inverse three-box chains. Mixed-color inverse chains vanish by the wheel zero. Reanchoring an inverse chain marks one formerly retained root; crossing an outgoing axis pole instead merges two rooted clusters and increases the deficit. These operations must be distinguished.

This note uses the frozen definitions of [double-scalar-attached-current.md](double-scalar-attached-current.md) and the normalization of [double-scalar-common-circle.md](double-scalar-common-circle.md). It is a local exact identity on a compact root chart, not a deformation of the complete closed central cycle or a uniform bound on every correction. The new derivation awaits independent review.

## Notation and contour

Write

$$
Q(z)=W_{t,u}(z)W_{t,u}(z^{-1}),
\qquad
c=\frac{1-tu}{(1-t)(1-u)},
\qquad
R_s=\operatorname*{Res}_{z=s}Q(z)\frac{dz}{z},
\quad s\in\{t,u\}.
\tag{1}
$$

In particular the residue at $z=s^{-1}$ is $-R_s$. Fix $r$ retained roots $V=(v_1,\ldots,v_r)$ and a symmetric holomorphic source $F$ on all configurations below. Set

$$
L(x,y;V)=Q(x/y)\prod_{j=1}^rQ(x/v_j)Q(y/v_j)
F(V\cup\{x,y\}),
\qquad d\mu(z)=\frac{dz}{2\pi iz}.
\tag{2}
$$

Use logarithmic charts $z=e^{\rho+i\theta}$ and take the cubic phase $\phi=2\pi/3$. Suppose

$$
|\arg v_j|<L_0,\quad |\log|v_j||<\epsilon_v,
\qquad
|\arg s-\phi|<\epsilon_\phi,\quad
|\log|s||<\epsilon_s\quad(s=t,u).
\tag{3}
$$

Let $\Gamma_a$ be the positively oriented boundary of the rectangle

$$
|\theta-a\phi|<L_a,\qquad |\rho|<h_a,
\quad a=1,2,
\tag{4}
$$

where the second chart is understood modulo $2\pi$. Sufficient strict inequalities are

$$
L_0+2\epsilon_\phi<L_1,
\quad L_1+\epsilon_\phi<L_2,
\quad L_2+\epsilon_\phi<\frac{\pi}{6},
$$

$$
\epsilon_v+2\epsilon_s<h_1,
\qquad h_1+\epsilon_s<h_2.
\tag{5}
$$

The rectangles and a neighborhood must remain in the source annulus. One may choose $h_a=\rho_a\beta$ with fixed $0<\rho_1<\rho_2$ and take the scalar radial regularization much smaller than $\beta$. The roots on the physical compact segment have $\epsilon_v=0$; a subsequent root deformation must preserve the stated margin if it is to use these same rectangles.

The first rectangle contains every forward root pole $s v_j$ and every inverse depth-two point $v_j/(sq)$, $s,q\in\{t,u\}$. The second contains the inverse root poles $v_j/s$ and the entire closed sets $t\overline{\Gamma_1^{\rm int}}$, $u\overline{\Gamma_1^{\rm int}}$. For $y\in\Gamma_2$, the auxiliary poles $x=y/t,y/u$ are outside $\Gamma_1$ by this strict nesting; the poles $x=ty,uy$ lie near phase zero and are also outside. Thus integrating $x$ first in the broad product $\Gamma_1\times\Gamma_2$ captures only the forward root poles $x=t v_i,u v_i$.

All equalities first use generic parameters and roots, avoiding coincident pole values. They then extend meromorphically with the displayed grouping.

## Exact enlargement identity

Define the broad products

$$
B_{11}=\oint_{\Gamma_1}\oint_{\Gamma_1}L(x,y;V)\,d\mu(x)d\mu(y),
\qquad
B_{12}=\oint_{\Gamma_1}\oint_{\Gamma_2}L(x,y;V)\,d\mu(x)d\mu(y).
\tag{6}
$$

The order of the ordinary integrals is immaterial on these pole-free product contours. For the residue expansion of $B_{12}$, use $x$ first.

Let $T_{\rm axis}$ denote the positive three-box axis term

$$
T_{\rm axis}
=\sum_{i=1}^r\sum_{s=t,u}
C_{3,s}
\prod_{k\ne i}Q(sv_i/v_k)Q(s^2v_i/v_k)
F(V\cup\{sv_i,s^2v_i\}),
$$

$$
C_{3,s}=R_s^2Q(s^2).
\tag{7}
$$

Here $C_{3,t}=C_{(3)}$ and $C_{3,u}=C_{(1,1,1)}$ in the cluster convention. Define an inverse-root current by taking the indicated residue before the remaining broad integral:

$$
J_-=
\sum_{j=1}^r\sum_{s=t,u}
\oint_{\Gamma_1}
\operatorname*{Res}_{y=v_j/s}
L(x,y;V)\frac{dy}{y}\,d\mu(x).
\tag{8}
$$

Its explicit integrand is

$$
\begin{aligned}
J_-=-\sum_{j,s}R_s\oint_{\Gamma_1}
&Q(sx/v_j)\prod_kQ(x/v_k)
\prod_{k\ne j}Q(v_j/(s v_k))\\
&\times F(V\cup\{x,v_j/s\})\,d\mu(x).
\end{aligned}
\tag{9}
$$

Finally set

$$
E_{--}
=\sum_{j=1}^r\sum_{s=t,u}
C_{3,s}
\prod_{k\ne j}Q(v_j/(s v_k))Q(v_j/(s^2v_k))
F(V\cup\{v_j/s,v_j/s^2\}).
\tag{10}
$$

Then the normalized attached current is exactly

$$
\boxed{
\mathscr A_{2\mid r}[F](V)
=c^2\left(\frac12 B_{11}+B_{12}-J_-+E_{--}\right).
}
\tag{11}
$$

This formula includes all correction residues from the two contour enlargements. In particular, a broad first contour cannot be substituted directly into a child-residue integral without the term $E_{--}$.

To prove (11), classify the positive Young configurations with two nonroot boxes. The product $B_{11}/2$ gives a three-box fork at one root or two independent two-box attachments at distinct roots. The two auxiliary label assignments cancel the factor $2!=2$. A repeated attachment to the identical content vanishes by the diagonal zero of $Q$. Both auxiliary variables lie near phase $\phi$, so their mutual scalar poles are outside these contours.

The remaining positive configurations are the axis three-box row and column, each occurring once in (7). Therefore the canonical current from double-scalar-attached-current.md gives

$$
\mathscr A_{2\mid r}/c^2=\frac12B_{11}+T_{\rm axis}.
\tag{12}
$$

Now expand $B_{12}$ by taking the forward-root residues of $x$ first. The remaining $y$ poles in $\Gamma_2$ are its forward children $tx,ux$ and its inverse-root poles $v_j/t,v_j/u$. A mixed-color child has the factor $Q(tu)=0$, so only the same-color axis child survives. If $S_{+,-}$ denotes the ordered contribution taking a forward-root $x$ residue and then an inverse-root $y$ residue, this proves

$$
B_{12}=T_{\rm axis}+S_{+,-}.
\tag{13}
$$

In (8), instead take the inverse-root $y$ residue first. The broad $x$ contour then contains the forward-root poles, giving $S_{+,-}$, and the inverse descendants $x=v_j/(sq)$. For $s\ne q$, the factor $Q((tu)^{-1})=0$ kills the latter residue. For $s=q$, two negative inverse residues give the positive coefficient $R_s^2Q(s^2)=C_{3,s}$. Thus

$$
J_-=S_{+,-}+E_{--}.
\tag{14}
$$

Equations (12)–(14) prove (11). They also explain the contour issue explicitly: after a child residue, the outer integrand acquires inverse-root collision poles near the same phase as the forward-root poles. Their pure-axis residues survive, rather than canceling under auxiliary-label exchange.

## Root exchange and normalization

The full fixed-deficit contribution is

$$
\frac{c^r}{r!}\oint
\mathscr Q_r(V)\mathscr A_{2\mid r}[F](V)\,d\mu(V),
\qquad
\mathscr Q_r(V)=\prod_{i<j}Q(v_i/v_j).
\tag{15}
$$

For a term of $J_-$, put $z=v_j/s$. The free logarithmic measure is unchanged, $dv_j/v_j=dz/z$, and the alphabet becomes
$V_{\ne j}\cup\{z,sz,x\}$. Multiplication by $\mathscr Q_r$ combines the factors involving $z,sz$ with every other root into their exact two-box cross-kernel. This exchanges the retained root $v_j$ for a root $z$ near the inverse phase. It leaves $r-1$ roots in the original compact core and one marked root outside it. The remaining $x$ integral stays on the broad first rectangle. No absolute norm of a rank-$r$ signed core has been introduced.

For a term of $E_{--}$, put $z=v_j/s^2$. Its alphabet is
$V_{\ne j}\cup\{z,sz,s^2z\}$, with the same full cross-kernel as a positive three-box axis cluster based at the marked root $z$. The physical activity is exactly $A_{3,s}=c^3C_{3,s}$, since $c^{r+2}C_{3,s}=c^{r-1}A_{3,s}$. Again only one retained root leaves the original compact core.

On a permutation-invariant root chart, summing the marked label $j$ converts $r/r!$ to $1/(r-1)!$. There is no additional factor of two from the auxiliary labels: it was already accounted for in (12). These changes of variables are exact identities with the translated root cycles. Moving a translated root cycle somewhere else is an additional contour operation and must retain its crossing residues.

## Outgoing merger

The axis outgoing collision is genuine. In the positive row sector, take roots $v_i,v_j$ with

$$
v_j=t^3v_i.
\tag{16}
$$

The row at $i$ contains $v_i,tv_i,t^2v_i$ and the singleton at $j$ supplies its next positive corner. The local corner recursion gives

$$
\operatorname*{Res}_{v_j=t^3v_i}
\left[A_{(3)}A_{(1)}K_{(3),(1)}(v_i/v_j)\right]
\frac{dv_j}{v_j}=A_{(4)}.
\tag{17}
$$

The source and every interaction with the other roots are evaluated on the four-box row alphabet and are retained. This residue changes the center count from $r$ to $r-1$, hence changes $D=2$ to $D=3$. It is not a reanchoring of a free root. At generic parameters no other deficit-two assignment has this same outgoing pole, so it cannot cancel for arbitrary $F$. The $u^3$ collision is identical after exchanging colors.

Mixed candidates $t^2u$ and $tu^2$ at this order vanish: adding a root above the endpoint of a three-box row is not an addable Young corner, and the corner product cancels the corresponding raw pair pole. The other size-three diagram is a fork, whose positive addable contents have total degree two and therefore do not meet a root near phase zero at the cubic phase. Two two-box clusters have no degree-three outgoing divisor. Thus, after the mixed near-diagonal cancellations below, the first cubic outgoing mergers at deficit two are precisely the two axis collisions in (16).

For a stopped expansion with one marked ordered pair of root labels, $r(r-1)/r!=1/(r-2)!$, agreeing with a distinguished merged cluster and $r-2$ remaining ordinary roots. The orientation and occurrence of these marked residues are supplied by the actual translated-root homotopy; this factorial identity alone does not prescribe that homotopy.

## Mixed center cancellation

For an explicit check retaining arbitrary sources, write $a=R_t$, $b=R_u$, $w=v_j/v_i$, and normalize $v_i=1$ in the local kernel calculation. The activities are

$$
A_h=c^2a,\qquad A_v=c^2b,\qquad
A_f=c^3abQ(t/u).
\tag{18}
$$

At $w=t/u$, the physical logarithmic residues cancel in the following pairs:

| Shape at $i,j$ | Residue |
| --- | --- |
| Fork, singleton | $-c^4ab^2Q(t/u)^2Q(t/u^2)$ |
| Vertical pair, vertical pair | $+c^4ab^2Q(t/u)^2Q(t/u^2)$ |
| Singleton, fork | $+c^4a^2bQ(t/u)^2Q(t^2/u)$ |
| Horizontal pair, horizontal pair | $-c^4a^2bQ(t/u)^2Q(t^2/u)$ |

The first cancelling pair has collision alphabet $\{1,t,u,t/u\}$; the second has $\{1,t/u,t,t^2/u\}$. The symmetric source and all external interactions therefore agree within each pair. These are simple generic poles, so their entire principal parts vanish. The $u/t$ cancellation follows by exchange. These cancellations require the complete deficit-two group and can mix the set of exceptional root labels.

## Genuine scalar-root residue

The inverse axis correction cannot be discarded. Already for one retained root, the ordered residues at $x=t$, $y=t^{-1}$ have coefficient $-C_{3,t}$, while the positive chain at $x=t$, $y=t^2$ has coefficient $C_{3,t}$. Auxiliary-label exchange preserves the sign of each residue. At $t^3=1$, the two alphabets coincide, but the attached prescription selects the positive one and hence retains its scalar-root pole.

For a nontrivial cube root $\omega$, the hook formula gives

$$
\lim_{t\to\omega}(1-t^3)A_{(3)}(t,u)=1.
\tag{19}
$$

Moreover a complete scalar orbit decouples from the scalar pair kernel:

$$
\left.\prod_{a=0}^2Q(t^az)\right|_{t^3=1}=1.
\tag{20}
$$

This follows by telescoping the three factors of $W$ and then their inverse arguments. Thus the scalar-root residue of a three-box axis cluster has one scalar-gap factor, with no rank-dependent scalar cross-kernel left at that residue. The complete source still sees the three orbit points and must be retained.

One can make the scalar-gap statement quantitative for $r=1$. Put $f(z)=F(v,zv,z^2v)$ and $g=F(v,tv,uv)$. Direct rational algebra gives

$$
H:=A_{(3)}+A_{(1,1,1)}+A_{(2,1)}
=\frac1{1-t^3}+\frac1{1-u^3}-1,
$$

$$
\sum_{|\lambda|=3}A_\lambda F_\lambda
=Hf(u)
+(t-u)A_{(3)}\frac{f(t)-f(u)}{t-u}
+A_{(2,1)}\bigl(g-f(u)\bigr).
\tag{21}
$$

Near $(\omega,\omega)$, both $A_{(2,1)}$ and $(1-t^3)(t-u)A_{(3)}$ are holomorphic and bounded. A Cauchy estimate on a fixed source neighborhood therefore yields

$$
|\mathscr A_{2\mid1}[F]|
\le C\|F\|_{\rm hol}
\left(1+|1-t^3|^{-1}+|1-u^3|^{-1}\right).
\tag{22}
$$

Here $\mathscr A_{2\mid1}=c^{-1}\sum A_\lambda F_\lambda$ and $c$ is nonzero and bounded near $(\omega,\omega)$. There is no mixed divisor $|t-u|^{-1}$ in this bound. It is a local scalar-root estimate; it does not bound the marked-root current in (9) on a general rank-$r$ core.

The broad products in (11) have scalar denominators separated by the margins (5), so their auxiliary costs are controlled on the temperature scale. The remaining task is to deform and estimate the translated marked-root cycles, retaining every outgoing merger (17). The exact algebra does not authorize replacing these cycles by a product of forward rectangles or dropping their scalar-root correction.
