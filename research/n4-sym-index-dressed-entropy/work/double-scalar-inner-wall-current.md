# Inner-wall current

Date: 2026-10-18. The phase-supported sector current admits a concrete finite radial enlargement inside the physical regular-source domain. Every original heavy physical label remains separated from the central angular chart. The enlargement retains all induced side pieces and the complete Leray residue operators. At generic parameters, each history has at most $D$ auxiliary residue constraints and at most that many marked roots. This gives a finite relative-current construction and rank bookkeeping, not a uniform norm or separately holomorphic fixed-mark insertions. The new deduction awaits independent review.

The input is the original-kernel sector representation in [double-scalar-sector-support.md](double-scalar-sector-support.md). Its pure-annulus identity is in [double-scalar-annular-current.md](double-scalar-annular-current.md). The normalization and root-mark convention are those of [double-scalar-auxiliary-stop.md](double-scalar-auxiliary-stop.md). The polynomial projection in [double-scalar-phase-current.md](double-scalar-phase-current.md) is a separate construction.

## Concrete radial homotopy

Put $r=N-D$, fix the roots, and write

$$
\delta_- =\min_{q=t,u}\log|q|>0,
\qquad \delta_+=\max_{q=t,u}\log|q|.
$$

Take $0<\rho<1/8$, and assume

$$
|\log|v_j||<h_0<\delta_-/4,
\qquad
\delta_+<\frac{\rho\beta}{4(D+1)}.
\tag{1}
$$

The fixed angular root chart and the two scalar phases satisfy the central-separation hypotheses of the sector-support theorem. Choose generic label-dependent cuts $\pm\theta_a$, with

$$
2\theta_*\le\theta_a\le3\theta_*,
\tag{2}
$$

where the root chart is strictly smaller than $\theta_*$. A heavy label belongs to the complementary angular sector, including its two cut faces. Thus its physical argument is at least $2\theta_*$ away from the central direction.

One explicit initial radius family is

$$
\rho_-=-\delta_-/2,\qquad
\sigma=\frac{\rho\beta}{2(D+1)},\qquad
\log R_j=h_0+(j+1)\sigma\quad(0\le j\le D).
\tag{3}
$$

It has $v_{\max}/q_{\min}<e^{\rho_-}<v_{\min}$, $R_0>v_{\max}$, and $R_j>q_{\max}R_{j-1}$. All radii lie within $|\log|z||<\rho\beta$. Consequently they are valid for the annular-current identity and its sector subdivision.

For label $a$, set

$$
h_a=\frac{\rho\beta a}{D+1},\qquad
\rho_a(s)=(1-s)\rho_- -s h_a,
\qquad 0\le s\le1.
\tag{4}
$$

Replace its sector's inner wall by $\log|x_a|=\rho_a(s)$, keep its outer wall and angular cuts fixed, and retain the connecting radial side pieces. This is a homotopy of the complete closed sector boundary, not a change of the inner circular arc alone. It can be applied to every auxiliary label or only to the heavy labels.

Every physical coordinate throughout the filled homotopy satisfies $|\log|x_a||\le\rho\beta$. The root-and-auxiliary ratio span is therefore below $2\rho\beta$, strictly inside the sufficient regular-source strip $\beta-2\delta_+$ from [double-scalar-broad-contour.md](double-scalar-broad-contour.md). The exact source $F$ remains holomorphic there, subject to the stated holomorphy of any additional insertion. No condition $D\alpha\ll1$ on accumulated scalar phase is needed: the homotopy preserves each physical angle directly.

## Finite inherited residue current

Work first at generic scalar and root parameters. Use finitely many logarithmic charts for the angular sectors, writing $z_a=\log x_a$. The original scalar divisors are affine equations

$$
z_a-z_b=\pm\log q+2\pi i n,
\qquad
z_a-\log v_j=\pm\log q+2\pi i n,
\qquad q\in\{t,u\},
\tag{5}
$$

with only finitely many winding lifts meeting the compact homotopy. The sector bounds and (4) are affine inequalities in the real and imaginary parts and in the sweep parameter. Use this finite arrangement to subdivide the homotopy into cells.

Apply the residue form of Stokes cellwise. For a relative chain $C$ and a one-coordinate prism $P_aC$, its ordinary boundary is

$$
\partial P_a C=T_aC-C-P_a(\partial C).
\tag{6}
$$

Retain the side child $P_a(\partial C)$ and every polar Leray tube produced by the prism. At a polar intersection, retain the complete normal-circle operator in the original variables. In particular, do not replace it by a source value or assume a simple pole after another residue has been taken. At simultaneous intersections, compatible nested normal tubes give the corresponding iterated residue operator. The sum of inherited side and polar pieces is a relative boundary current; individual pieces need not be closed cycles.

Process each original label once, skipping a label already eliminated by a residue constraint. Side children consume the same processing event. The construction terminates because there are at most $D$ such events. One may keep the uncollapsed original coordinates throughout. If components are used for bookkeeping, the surviving representative is an original auxiliary label, and every captured physical coordinate retains its own domain inequality.

For a concrete count, let $K=O(D(N+D))$ include the original polar factors and labeled face types. A history has $O(D)$ continuation, side, and polar events. For each history, make one arrangement in the original logarithmic variables and at most $D$ sweep parameters; its real dimension is $O(D)$ and it has $O(K)$ affine constraints. Its number of cells and flags is $K^{O(D)}$. Including the history words and the initial normalized sector coefficient count preserves

$$
\exp\!\bigl[O(D\log(N+D))\bigr]
\tag{7}
$$

as a combinatorial complexity bound. This counts coefficients and geometric pieces. It does not bound periods, lengths of singular tube representatives, or derivative norms. No root-parameter-space triangulation is needed; the construction is local in fixed generic $(V,t,u)$.

The original sector integrals have the generic locally integrable interpretation established in the sector-support theorem. The subdivision can first omit neighborhoods of its transverse polar intersections. Stokes on the complement supplies their inherited boundary tubes; taking the joint limit gives the same current. This procedure does not assume that every descendant component integral remains locally integrable after residues are explicitly evaluated.

## Physical support and clipping

All homotopy cells retain the original inequalities for every physical slot. Thus every initial heavy label remains heavy. Small normal tubes may be chosen within a strict angular buffer, for example $|\arg x_a|>\theta_*$ for each heavy label, on any fixed generic parameter neighborhood. This is a local support statement, not a uniform lower bound on normal-tube radii near confluence.

If a component is evaluated as $x_a=\gamma_a y$, its inherited anchor domain is the intersection

$$
\arg y\in\bigcap_{a\in C}(I_a-\arg\gamma_a),
$$

$$
\max_{a\in C}(\ell_a-\log|\gamma_a|)
\le\log|y|\le
\min_{a\in C}(u_a-\log|\gamma_a|),
\tag{8}
$$

where $[\ell_a,u_a]\times I_a$ is the original physical slot domain at that stage. Keep its side faces and endpoints. The angular intersection has $O(|C|)$ endpoints. Component mergers update (8) by shifted intersection; they do not restore a whole original anchor contour.

For example, $x=ty$ and the physical constraint $\log|x|\ge-h_1$ impose $\log|y|\ge-h_1-\log|t|$. This may remove the deep inner cap of an already broadened $y$ contour. Omitting that clipping would both change the current and potentially lose the original heavy-label condition.

Every sector term surviving the capacity argument initially has at least $\lceil D/3\rceil$ heavy physical auxiliary labels. The entire radial construction preserves those same labels, including labels represented inside residue operators. It does not infer their number from a possibly repeated or non-Young captured alphabet.

## Mark count and confluence

At generic parameters, choose a spanning forest for the independent auxiliary pole constraints of a history. Every component is either anchored at an uneliminated auxiliary or at one original root. If $d$ auxiliary coordinates have been eliminated and $m$ distinct roots are marked by these generic captures, then

$$
m\le d\le D.
\tag{9}
$$

The unmarked root-root factors remain the original rank-$r-m$ reference kernel. After summing root labels, the exact fixed-set factor is $1/((r-m)!m!D!)$, as in the auxiliary-stop note. The original $D!$ is retained. Consequently the generic histories have retained rank at least $N-2D$, with at most $D+m\le2D$ exceptional physical slots. This is formal rank bookkeeping for the signed family.

The mark sets must not be united when different histories become confluent. Already for $D=1$, inverse locations

$$
a=v_1/t,\qquad b=v_2/u
$$

coalesce at $v_2=(u/t)v_1$. A local grouped period has the divided-difference form

$$
\frac{aH(a)-bH(b)}{a-b}.
\tag{10}
$$

The two generic histories each mark one root. Their separate fixed-mark terms are singular in the unmarked root, while their joint operator has the confluent derivative limit. Marking both incident roots on this stratum would incorrectly replace $m=1$ by $m=2>D$. Thus (9) is a generic-history count; confluence may require cancellation between different mark sets and different retained-core insertions.

Keep the full inherited current through this limit. The construction supplies neither separate holomorphy nor a separate signed-core bound for each fixed mark set.

There is a useful rank-preserving base case. The complete $D=1$ inverse-pole cloud can be collected before marking onto one fixed heavy rectangle $\Gamma_-$ enclosing every $v_j/t,v_j/u$ and excluding every forward pole:

$$
\sum_{j,q}\operatorname*{Res}_{x=v_j/q}
\left[\prod_iQ(x/v_i)F(V,x)\frac{dx}{x}\right]
=\oint_{\Gamma_-}\prod_iQ(x/v_i)F(V,x)\frac{dx}{2\pi ix}.
$$

This is the one-auxiliary version of the grouped contour in [double-scalar-inverse-current.md](double-scalar-inverse-current.md). With strict angular and radial margins of the physical source scale, the right side is holomorphic through color and cross-mark confluence, retains rank $r$, and its scalar insertion costs at most $\exp[Cr(1+\log(1/\beta))]$. Thus the divided difference alone is not a fatal obstruction: regrouping the complete pole cloud can restore a larger core. At higher depth, returning child poles and their simultaneous grouping require an additional argument.

## Remaining norm obstruction

The original-coordinate kernel continues to consist of the original simple $Q$ factors. Evaluating captured components can create higher poles even when $t\ne u$. For two square alphabets $S=T=\{1,t,u,tu\}$,

$$
\prod_{a,b\in S}Q(za/b)
\tag{11}
$$

has a double pole at $z=t/u$: four denominator zeros are offset by only two numerator zeros. A transverse arc-side pullback then has modulus comparable to $|\rho+i\theta|^{-2}$ and is not locally integrable. Hence the simple-star argument for the original free-coordinate sector current cannot be applied termwise to the collapsed component current.

Cumulative mass levels can control separated circular faces. If broad component sizes are $n_j$, with $B$ terminal rooted auxiliary slots, put $s_j=B+\sum_{i\le j}n_i$. The inequalities

$$
\sum_j n_j\log(D/s_j)\le D,
\qquad
\sum_{i<j}n_in_j\log\frac{D}{s_j-s_i}\le D^2
\tag{12}
$$

remove the artificial logarithm of $D$ in those circular-face pair estimates. They do not separate arbitrary clipped angular sides from scalar images of other circular faces. Internal and terminal residue factors are not covered either.

The finite radial current therefore resolves existence, physical support, and generic rank bookkeeping. A quantitative bound for its complete grouped Leray and side current, compatible with the cancellation-sensitive retained-core integral and uniform through the required confluences, remains open.

## Inverse Young remainder

There is a more restricted alternative remainder class if the common inner circle is broadened before angular subdivision. Write $b=C_-$, choose a deep circle $b'$ of radius $r_b$ with

$$
r_b q_{\max}^{D+1}<v_{\min},
\qquad |\log r_b|\le\rho\beta,
\tag{13}
$$

and keep the positive circles $C_j$ fixed. Under (1), $r_b=e^{-\rho\beta}$ is an available choice. All outer spectators lie beyond $q_{\max}b$, while all final inner spectators lie below every possible inverse content and its first scalar predecessor.

The identity $Q_{t^{-1},u^{-1}}(z)=Q_{t,u}(z)$ follows from $W_{t^{-1},u^{-1}}(z)=W_{t,u}(z^{-1})$. Therefore simultaneous inward motion of a collection of variables on $b$ produces precisely positive Young attachment for the inverted scalars: its physical alphabets are inverse Young lists. Free-free radii remain equal throughout, and the strict spectator margins exclude attachments to the fixed outer and final inner circles. Arbitrary forward-and-reverse forests are unnecessary for this particular step.

Let $a_d^-$ be the raw normalized inverse attached current, with no factor $c^d$, so that at generic parameters

$$
a_d^-[H](V)=\sum_{\Lambda:\,|\Lambda|-r=d}
b_\Lambda^-(V)\,H(V\cup X_\Lambda),
\qquad
X_\Lambda=\{v_i t^{-a}u^{-b}:(a,b)\in\lambda_i\setminus\{(0,0)\}\}.
\tag{14}
$$

Here $b_\Lambda^-$ contains every pair factor among the roots and captured slots, relative to the original root kernel $\mathscr Q_r(V)$, with the actual inverse corner residues and their orientations. It is the coefficient of the source evaluation in the $1/d!$-normalized labeled inverse current. No scalar normalization is changed to $c(t^{-1},u^{-1})=-c(t,u)$ in the formula below.

Put $P_f=L_f|_{b=0}$ as in the annular-current note, and $A_j'=C_j-b'$. For $f=D-d$, the exact convolution is

$$
\boxed{
a_D^+[F](V)=
\sum_{d=0}^D\frac{(-1)^d}{f!}
\sum_{\Lambda:\,|\Lambda|-r=d}b_\Lambda^-(V)
\int_{P_f(A_{d+1}',\ldots,A_D')}
\mathscr K_{f\mid r+d}(Y;V\cup X_\Lambda)
F(V\cup X_\Lambda\cup Y)\,d\mu(Y).
}
\tag{15}
$$

All pairs between free slots and both kinds of retained physical slot are inside $\mathscr K_{f\mid r+d}$. All free-free pairs are also present. The complete source is unchanged. The empty-cycle convention is $P_0=1$.

For normalization, the formal identity from the annular-current proof is

$$
L_D(b;C)=\sum_{k=0}^D\binom Dk(-b)^k
P_{D-k}(C_{k+1},\ldots,C_D).
\tag{16}
$$

The inward motion of $k$ baseline variables, with $d$ captured, gives $\binom kd d!$ times the normalized inverse current and leaves $k-d$ variables on $b'$. Setting $k=d+m$, the coefficient becomes

$$
(-1)^d\frac{D!}{f!}\binom fm(-b')^m.
$$

Summing $m$ gives $(-1)^dD!/f!$ times $L_f(b';C_{d+1},\ldots,C_D)$. The ordered-radius homotopy from the pure-annulus proof replaces that free chain in periods by $P_f(A_{d+1}',\ldots,A_D')$. This homotopy is valid with each inverse alphabet fixed: every possible pole involving that alphabet lies below the lowest positive circle. Finally divide by the original $D!$. This proves (15), with no additional choice, tableau, or mark factor.

The endpoint $d=D$ in (15) is exactly $(-1)^D a_D^-[F]$. Thus the identity isolates a canonical inverse Young remainder; it does not remove the all-captured current or justify iterating the operation to convergence.

### Actual-angle support

The free cycles in (15) are closed annular combinations, so the sector-support argument applies after keeping the captured alphabet fixed. At generic Young data the corner cancellation leaves simple unary free–captured poles. Their two corner families cannot coincide within a cluster, since two addable corners cannot differ by $(1,1)$; generic root anchors separate the clusters. The radial guards contain these nodes strictly. Choose the free cut angles to miss the angles of every scalar translate of every captured slot, across the finite set of inverse Young lists, as well as the free–free cut relations. Such cuts exist at fixed generic data. Then the captured factors are bounded on the free boundaries, and only the original simple free–free arc-side intersections remain, with the same local integrability argument as before. The angular classification and boundary margins are local when the roots or scalar parameters vary; no uniform global choice is inferred here.

Choose a narrow central wedge $U_*$ satisfying both the one-step and two-step scalar separation conditions. It contains the original root chart. Classify captured boxes by their actual physical angles: let $d_c$ be central and $d_f=d-d_c$ be outside $U_*$. No reduction of their depth modulo three is used.

A nonroot central Young box has a predecessor, and every such predecessor is far because $q^{\pm1}U_*\cap U_*=\varnothing$. Choosing a left predecessor when available and a lower predecessor otherwise gives $d_c\le2d_f$. The angular classification of the captured boxes depends only on occupied root labels, of which there are at most $d$; this step does not subdivide the unmarked core variables by extra angular conditions.

Let $\ell$ free labels have closed central boundaries and $k=f-\ell$ have complementary boundaries. Each far physical slot supplies at most two central candidate poles, counted with multiplicity, because a positive and an inverse candidate cannot both lie in $U_*$. A coarse estimate gives $\ell\le2(k+d_f)$ and hence $k+d_f\ge\lceil D/5\rceil$.

The full occupied alphabet improves this to the original one-third bound. Work first with distinct generic Young contents. At every captured central nonroot box $z$, its far predecessor supplies at least one candidate pole of the free one-variable kernel at $x=z$. The occupied factor $Q(x/z)$ has a double zero there. It cancels at least one unit of candidate pole order. These $d_c$ reductions occur at distinct nodes, so the total central pole order $M$ obeys

$$
M\le2(k+d_f)-d_c.
\tag{17}
$$

The central-capacity argument remains valid when candidate poles have multiplicity. At a fixed node of order $p$, assign $m$ central variables to that node. Their pair kernel contains a Vandermonde square of minimum total degree $m(m-1)$. The residue can use total degree only $m(p-1)$ after the denominator is removed. If $m>p$, the residue is zero for every holomorphic source. Summing over nodes gives $\ell\le M$. Therefore

$$
D=d_c+d_f+\ell+k\le3(d_f+k),
\qquad
\boxed{d_f+k\ge\lceil D/3\rceil.}
\tag{18}
$$

Thus every surviving generic term has at least $\lceil D/3\rceil$ far physical auxiliary slots, including both the captured and the free ones. This uses actual-angle separation and the occupied-slot zeros; it requires no $D\alpha$ restriction.

This reasoning is first an identity at generic Young data and generic sector cuts. Continue only the complete grouped sector periods. At scalar or root confluence, the inverse current can contain source jets that differentiate the free pair factors and raise individual pole orders. Equation (17) is not asserted as a pointwise pole-order bound for that confluent inverse kernel, nor is a separate fixed-mark norm inferred. The zero forbidden-profile periods continue jointly when their contour and angular-classification margins persist. The endpoint inverse current and its grouped confluence norm remain the terminal analytic problem.
