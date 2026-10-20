# Growing-deficit forward-wall subset current

Date: 2026-10-20. A common outward translation of the complete $P_D$ auxiliary current crosses at most two forward root-pole walls, for every deficit $D$. Each full wall jump has an exact subset expansion. Repeated capture of one pole node vanishes; a term with $k$ captured nodes marks at most $k\le D$ original roots and has at most $2D$ exceptional physical slots. This gives a global algebraic sparse representation of the closed-mean restoration current, including distinct simultaneous captures and the actual source. It does not provide a holomorphic signed-core source on the full fixed-width annulus or replace the marked-root trace sections by closed circles. The new deduction awaits independent review.

The polynomial identities are those of [double-scalar-annular-current.md](double-scalar-annular-current.md). The current being restored is [double-scalar-closed-mean-current.md](double-scalar-closed-mean-current.md), and the desired analytic interface is [double-scalar-annular-signed-block.md](double-scalar-annular-signed-block.md). The deficit-three specialization was recorded in [double-scalar-paired-endpoint-ward.md](double-scalar-paired-endpoint-ward.md); the argument below does not truncate the deficit.

## Growing-deficit radial path

Let $r=N-D$, let $V=(v_1,\ldots,v_r)$ lie on the unit circle, and write

$$
K_m(Z)=\prod_{a<b}Q(z_a/z_b),
\qquad
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)}.
\tag{1}
$$

The exterior scalar radial logs are

$$
\eta_{\min}=\min(\log|t|,\log|u|)>0,
\qquad
\eta_{\max}=\max(\log|t|,\log|u|).
\tag{2}
$$

Suppose the symmetric physical source $F(V,X)$ is holomorphic on a fixed product annulus of logarithmic half-width $\beta$. It may be the actual $e^{R_N}B_N$; no smaller-rank source is substituted. A concrete growing-deficit contour choice is

$$
\eta_{\max}\le\frac{\beta}{64(D+1)},\qquad
b=e^{-\eta_{\min}/2},\qquad
R_j=e^{2(j+1)\eta_{\max}}\quad(0\le j\le D),
\qquad H=3\eta_{\max}.
\tag{3}
$$

Then $|s|^{-1}<b<1$, $R_0>1$, and $R_j>\max(|t|,|u|)R_{j-1}$. Moreover $e^Hb>\max(|t|,|u|)$, and every radius used in the common translation lies strictly inside the source annulus, with a fixed spare fraction of its width. In particular, the required source width does not shrink with $D$. The exterior displacement may shrink with $D$, as already permitted by the polynomial regulator.

Let

$$
A_{j,h}=C_{e^hR_j}-C_{e^hb},\qquad 0\le h\le H,
\tag{4}
$$

where $C_R$ is the full positive circle. Keep the roots fixed and define

$$
\mathcal A_{D,h}[F](V)=
\frac1{D!}\int_{P_D(A_{1,h},\ldots,A_{D,h})}
K_D(X)\prod_{a,i}Q(x_a/v_i)
F(V,X)\,d\mu(X).
\tag{5}
$$

Every auxiliary ratio is fixed under the simultaneous radial motion. Hence no auxiliary-pair scalar divisor crosses any product component. The outer circles start above every root pole and move farther outward. The inverse root nodes $v_i/t,v_i/u$ start below the inner circle. Thus the only walls are

$$
h_s=\log(|s|/b),\qquad s=t,u,
\tag{6}
$$

with one wall if the two scalar moduli agree. Between these walls the complete period is constant by contour deformation. At $h=H$, every root pole is below the inner circle. Treating the root-source coupling as a holomorphic auxiliary source, the unanchored positive-deficit $P_D$ identity gives

$$
\mathcal A_{D,H}[F](V)=0.
\tag{7}
$$

Consequently

$$
\boxed{
\mathcal A_{D,0}[F](V)
=-\sum_{\text{forward walls }w}\Delta_w\mathcal A_D[F](V).
}
\tag{8}
$$

This is a pointwise identity in the original roots. Their compact common-mean chart can therefore be integrated afterward without moving its trace or any relative-root endpoint. For a gauge-ratio-invariant source, (8) represents the same complete compact functional as the grouped closed-mean residue identity. It uses auxiliary wall jumps to expand that functional; it does not assign an independent prescription to a collapsed mean-pole term.

## Complete finite wall jump

Fix one wall and let $S_w\subseteq\{t,u\}$ be its scalar colors. Initially assume generic distinct nodes

$$
\mathcal N_w=\{\alpha=(i,s):1\le i\le r,\ s\in S_w\},
\qquad p_\alpha=s v_i.
\tag{9}
$$

Let $\rho_\alpha$ be a small positive circle around $p_\alpha$, and put $\rho=\sum_{\alpha\in\mathcal N_w}\rho_\alpha$. Choose a sufficiently thin radial step about the wall that no additional wall or auxiliary-pair divisor enters the step. Outer circles on its two sides can be identified by pole-free deformation. In the resulting local contour algebra,

$$
A_j^+=A_j^--\rho.
\tag{10}
$$

The Abel–Goncharov translation formula gives, for every $D$,

$$
\boxed{
\frac{P_D(A^- -\rho)-P_D(A^-)}{D!}
=\sum_{k=1}^D
\frac{(-1)^k\rho^k}{k!(D-k)!}
P_{D-k}(A_1^-,\ldots,A_{D-k}^-).
}
\tag{11}
$$

This identity is applied before evaluating any residue. An infinitesimal first contraction is only its $k=1$ term; it is not the full simultaneous wall jump.

If two captured auxiliaries take the same node $p_\alpha$, their pair factor $Q(x/y)$ has a double zero at $x=y$, whereas their two root poles are simple. The repeated-node iterated residue therefore vanishes. Distinct-node residues commute at generic parameters. Thus $\rho^k/k!$ is a sum over ordinary subsets of $k$ distinct nodes, with no remaining ordering factorial.

For $J\subseteq\mathcal N_w$, $k=|J|\le D$, put $P_J=(p_\alpha)_{\alpha\in J}$ and

$$
R_s=\operatorname*{Res}_{z=s}Q(z)\frac{dz}{z}.
\tag{12}
$$

Define the full captured coefficient

$$
\begin{aligned}
\mathcal C_J[F](V)
={}&\frac{\prod_{(i,s)\in J}R_s}{(D-k)!}
\prod_{\alpha=(i,s)\in J}\prod_{j\ne i}Q(p_\alpha/v_j)
\prod_{\{\alpha,\gamma\}\subseteq J}Q(p_\alpha/p_\gamma)\\
&\times\int_{P_{D-k}(A_1^-,\ldots,A_{D-k}^-)}
K_{D-k}(Y)
\prod_{a=1}^{D-k}
\left[\prod_{i=1}^rQ(y_a/v_i)
\prod_{\alpha\in J}Q(y_a/p_\alpha)\right]\\
&\hspace{32mm}\times F(V,P_J,Y)\,d\mu(Y).
\end{aligned}
\tag{13}
$$

The unordered pair product is unambiguous because $Q(z)=Q(z^{-1})$. The remaining circles in (13) have the pre-crossing prescription of this wall. With the empty-current convention at $k=D$, the exact jump is

$$
\boxed{
\Delta_w\mathcal A_D[F](V)
=\sum_{k=1}^D(-1)^k
\sum_{\substack{J\subseteq\mathcal N_w\\|J|=k}}
\mathcal C_J[F](V).
}
\tag{14}
$$

Both colors may occur at one original root. Repetition of the identical node is what vanishes; two distinct nodes $tv_i$ and $uv_i$ need not vanish. The number of captured physical slots is $k$, even if two of them share an anchor. All descendant attachments are still contained in the remaining complete $P_{D-k}$ current. They do not create additional radial walls in (8).

One must not replace the thin-wall $A^-$ in (13) by the initial inner contour merely by taking a single wide annulus containing both forward walls. The formal contour difference for a wide inner shift is valid, but its separate powers can meet auxiliary-pair divisors when replaced by root loops. For example, after capturing $p=tv_i$, the remaining source contains the inverse auxiliary node $y=p/u=(t/u)v_i$, which may lie between the original inner circle and the pre-wall inner circle. The fact that a simultaneous motion of every inner circle avoids pair divisors does not justify independent collapse of the mixed old/new products in the polynomial expansion. The local wall prescription in (13) retains those extra contributions automatically. For an equal-modulus scalar regulator there is one thin wall containing both colors; its pre-wall current is still required.

At a node collision, including color confluence, (11) and the original one-sided periods define the grouped continuation. Individual terms of (13) can have artificial denominators and must not be bounded separately before that continuation. The subset expansion is an exact generic algebraic identity, not an assertion that each summand extends with a uniform norm through every collision.

## Sparse mark and normalization

Let $q$ be the number of distinct original roots represented in $J$. Then

$$
q\le k\le D.
\tag{15}
$$

There remain $n=r-q$ unmarked original roots. Counting the marked roots, captured auxiliaries, and free auxiliaries gives exactly

$$
M=q+k+(D-k)=q+D\le2D
\tag{16}
$$

exceptional physical slots. This count does not depend on the depth of a descendant represented by the residual $P_{D-k}$.

For a wall containing both colors, classify its marked roots into three types: only a $t$ child, only a $u$ child, or both children. If their counts are $q_t,q_u,q_b$, then

$$
q=q_t+q_u+q_b,\qquad
k=q_t+q_u+2q_b.
\tag{17}
$$

The number of assignments of those types to the original root labels is

$$
\frac{r!}{(r-q)!\,q_t!q_u!q_b!}.
\tag{18}
$$

After the original Weyl factor $1/r!$, the exact coefficient is therefore

$$
\boxed{
\frac1{(r-q)!\,q_t!q_u!q_b!}.
}
\tag{19}
$$

For a one-color wall, set the absent type counts to zero. The factor $1/(D-k)!$ remains in (13). In particular, no uncanceled $r!$ or factorial in the unmarked core rank has been introduced. Even without exploiting (19), the raw number of subsets is at most $\sum_{k\le D}\binom{2r}{k}\le(D+1)(1+2r)^D$, an allowed $O(D\log N)$ combinatorial logarithm. This is a coefficient count only; scalar residues and their cancellations remain part of the operator.

For the physical common-root chart and $n\ge1$, write marked offsets as $a_1,\ldots,a_q$ and unmarked offsets as $\xi_1,\ldots,\xi_n$. Its exact trace and coarea are still

$$
\sum_{i=1}^n\xi_i+\sum_{j=1}^qa_j=0,
\qquad
\frac r{\sqrt n}\,dc\,d^qa\,dH_{n-1}(\xi),
\qquad \xi_i,a_j\in[-L,L].
\tag{20}
$$

The closed common mean $c$ can be integrated as before. Captured complex scalar translates do not enter (20). If every original root is marked, retain the full trace section directly; the sparse signed-core application concerns $r>D$ and hence $n\ge1$.

## Full exceptional kernel

The subset formula can be rewritten without assigning any exceptional pair zero to the retained core. Partition $V=U\cup W$, where $W$ contains the $q$ marked original roots. Before taking the $k$ selected residues, let $Z$ consist of $W$, the $k$ to-be-captured auxiliary variables, and the remaining $D-k$ auxiliaries. Then $|Z|=M=q+D$, and the original kernel has the exact factorization

$$
K_N(U\cup Z)
=K_n(U)K_M(Z)
\prod_{u\in U,\,z\in Z}Q(z/u).
\tag{21}
$$

Each term (13), after multiplication by the original-root kernel, is obtained by taking the designated $k$ residue circles of the complete $K_M(Z)$ in (21), while keeping the complete cross factor and $F(U,Z)$. At generic separated nodes these are closed residue circles. Thus the squarefree capture representation preserves the full exceptional kernel; it is not a product of isolated star bounds. The frozen seed factors in (13) are precisely the result of those residues.

The natural retained-core expression supplied by this factorization is

$$
\mathcal H(Z)
=\mathcal J_{n,\mathrm{trace}}
\left[\prod_{u\in U,\,z\in Z}Q(z/u)\,F(U,Z)\right],
\tag{22}
$$

with the original affine trace and signed $K_n(U)$ measure. Before that core operation is justified, its raw source contains the poles

$$
z=s w\quad\hbox{and}\quad z=w/s,
\qquad w\in U,\quad s=t,u.
\tag{23}
$$

These lie inside the fixed source annulus for the small regulator in (3). The bare holomorphy of $F$ therefore does not make the bracket in (22) a holomorphic fixed-width source. It remains necessary to prove a jointly continued, bounded core operation which groups the crossings of (23).

There is also a cycle condition: the marked original roots in (20) run over real trace sections of arcs. They are not the independent full unit circles required by the annular signed-block norm. The residue circles of the captured auxiliaries are closed, but that fact does not close the marked-root variables. An additional completion or lift must preserve both the trace measure and the kernel before the $M\le2D$ norm can be invoked.

## Consequence and remaining requirement

Equations (8), (14), and (19) give an exact growing-deficit resummation of all simultaneous forward-node captures. The number of radial stages is at most two, the generic mark support is at most $D$, the full exceptional alphabet has size at most $2D$, and the combinatorial cost has logarithm at most $O(D\log N)$. The construction retains the actual physical source and uses the same fixed source width for every allowed $D$.

The identities settle the finite subset bookkeeping of the restoration current. They do not settle its analytic norm: the core output (22) must be holomorphic and bounded on the required full annulus, the marked-root trace sections must be completed to admissible closed cycles, and node/color collisions must be grouped before estimates. None of these requirements follows solely from the squarefree subset count.

The complementary [source-retaining residue capacity](double-scalar-source-retaining-residue-capacity.md) bounds one subsequent central-core capture operation by $2D$ further roots, while retaining an arbitrary coupled physical source. Combined with the $D$ primitive marks here, it gives a conditional $3D$ marked-root count. Its required completed central deformation and signed-source norm remain substantive conditions; they are not supplied by the radial identity (8).
