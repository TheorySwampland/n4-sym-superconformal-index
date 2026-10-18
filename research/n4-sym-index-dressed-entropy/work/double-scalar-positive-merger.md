# Positive root merger

Date: 2026-10-18. The complete fixed-deficit Young current has at most a simple pole when one root reaches a positive scalar content of another root. Its logarithmic residue is the positive activity of a single merged Young diagram, with the former root marked at that content. The unique disjoint split is the principal-filter split. Overlapping collision alphabets cancel all principal parts, including every derivative of the holomorphic source. The finite algebraic proof also gives a one-center annular identity under explicit source and radius margins. A multistep contour construction remains a separate task. This new deduction awaits independent review.

## Statement

Use the kernel, activities, and full source of [double-scalar-grouping.md](double-scalar-grouping.md):

$$
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\qquad A_\lambda=c^{|\lambda|}C_\lambda.
$$

The grouped density of [double-scalar-attached-current.md](double-scalar-attached-current.md) is

$$
\mathcal G_{N,r}(V)=
\sum_{\substack{\lambda_1,\ldots,\lambda_r\ne\varnothing\\
\sum_k|\lambda_k|=N}}
\left(\prod_k A_{\lambda_k}\right)
\mathcal K_{\boldsymbol\lambda}(V)
F(V_{\boldsymbol\lambda}(V)).
\tag{1}
$$

Put $D=N-r$. Fix distinct root labels $i,j$, a nonzero positive lattice point

$$
p=(a,b)\in\mathbb Z_{\ge0}^2\setminus\{(0,0)\},
\qquad \alpha=t^a u^b v_i.
$$

At generic scalar parameters and generic spectator roots, the complete expression (1) has at most a simple pole at $v_j=\alpha$. Its residue is

$$
\boxed{
\operatorname*{Res}_{v_j=\alpha}
\mathcal G_{N,r}(V)\frac{dv_j}{v_j}
=
\sum_{\substack{Y,\;(\lambda_k)_{k\ne i,j}\\
p\in Y,\quad |Y|+\sum_{k\ne i,j}|\lambda_k|=N}}
A_Y\left(\prod_{k\ne i,j}A_{\lambda_k}\right)
\mathcal K_{\rm merged}\,
F(V_{\rm merged}).
}
\tag{2}
$$

Here $Y$ is based at $v_i$, the root $v_j$ is removed, every spectator diagram and every pair factor involving it is retained, and the source is evaluated on the full merged alphabet. The coefficient in (2) is $+1$. For a given $Y$ and mark $p$, its sole surviving disjoint two-cluster representation is

$$
\lambda=Y\setminus(p+\mathbb Z_{\ge0}^2),
\qquad
\mu=\bigl(Y\cap(p+\mathbb Z_{\ge0}^2)\bigr)-p.
\tag{3}
$$

The source need only be symmetric and holomorphic near the finite collision alphabets under consideration, including its parameter dependence. At nongeneric scalar intersections, (2) is an identity of meromorphic continuations; separate divergent shape terms are not assigned values there.

## Reduction to two clusters

Fix the spectator diagrams in (1). All their activities are constant in the merging variable. Their pair factors with the two merging clusters, their mutual factors, and the original insertion combine into a symmetric holomorphic function $\Phi$ of the two-cluster alphabet, near a generic root collision. Thus it suffices to study

$$
\sum_{|\lambda|+|\mu|=n}
A_\lambda A_\mu K_{\lambda,\mu}(w)
\Phi\bigl(\lambda\cup w\mu\bigr),
\qquad w=v_j/v_i,
\tag{4}
$$

with the common scale $v_i$ retained in $\Phi$. Write

$$
w=t^a u^b e^\epsilon,
\qquad A=\lambda,\qquad B=p+\mu.
$$

The two cluster alphabets at the wall are $A$ and $B$, with multiplicity. The measure is exactly $dw/w=d\epsilon$.

For finite lattice sets, use the same letter for their character, for example $A=\sum_{x\in A}t^{x_1}u^{x_2}$. Set

$$
P=(1-t)(1-u),\qquad
\Lambda\!\left[\sum_\gamma n_\gamma\gamma\right]
=\prod_\gamma(1-\gamma)^{n_\gamma}.
$$

The arm-leg identity proved in [double-scalar-common-circle.md, equation (29)](double-scalar-common-circle.md) gives

$$
A_\lambda=\Lambda[P\lambda\lambda^*-1],
$$

and hence the complete two-cluster weight is

$$
W_{A,B}(\epsilon)
=A_\lambda A_\mu K_{\lambda,\mu}(t^a u^b e^\epsilon)
=\Lambda\!\left[
P(A+e^\epsilon B)(A^*+e^{-\epsilon}B^*)-2
\right].
\tag{5}
$$

Equation (5) is used as an identity of canceled rational products. The constant monomials inside each individual Young activity already cancel. Orientation will be determined explicitly below from $1-e^{-\epsilon}$, rather than inferred from an Euler character.

Define the symmetric valuation pairing

$$
\kappa(E,H)=\operatorname{CT}
P(EH^*+HE^*).
\tag{6}
$$

Its lattice coefficients are $2$ at offset zero, $-1$ at the four horizontal and vertical neighbor offsets, and $+1$ at the two offsets $(1,1),(-1,-1)$. Thus

$$
\operatorname{ord}_{\epsilon=0}W_{A,B}=\kappa(A,B).
\tag{7}
$$

Negative order denotes a pole.

## Collision family

Let $Q_p=p+\mathbb Z_{\ge0}^2$, and split the first diagram into

$$
O=A\setminus Q_p,\qquad L=A\cap Q_p.
$$

The sets inside $Q_p$ will be written in coordinates based at $p$. Both $L$ and $B$ are Young diagrams in these coordinates, allowing $L$ to be empty. Put

$$
I=L\cap B,\qquad J=L\cup B.
\tag{8}
$$

A fixed collision multiset determines $O,I,J$ uniquely: multiplicity two identifies $I$, and multiplicity at least one inside $Q_p$ identifies $J$. Thus all colorings of this data form exactly one collision family.

Suppose first that $I\ne\varnothing$. Then $p\in A$, so $p$ is addable to the Young diagram $O$. The condition that $O\cup L$ be a global Young diagram restricts $L$ to a rectangle

$$
R=[0,w_0)\times[0,h_0).
\tag{9}
$$

Here $w_0=\infty$ if $b=0$; otherwise it is the length of the row of $O$ immediately below $p$, minus $a$. Similarly $h_0=\infty$ if $a=0$; otherwise it is the height of the column of $O$ immediately to the left of $p$, minus $b$. The finite lengths are positive. A Young diagram $L$ based at $p$ gives a global Young diagram $O\cup L$ precisely when $L\subset R$.

Decompose the skew diagram $J\setminus I$ into its rook-connected components $C_1,\ldots,C_k$. Different components are incomparable in the coordinatewise order. Every component must lie entirely in one color: adjacent exclusive boxes in different colors would violate downward closure for one color. Conversely, any allocation of whole components preserves the Young property of both diagrams inside $Q_p$.

A component contained in $R$ is free to choose either color. A component not contained in $R$ is forced into $B$. Let $f$ be the number of free components. The valid two-diagram representations of the collision multiset are consequently a Boolean cube $\sigma\in\{0,1\}^f$, where $\sigma_i=1$ places $C_i$ in $A$ and $\sigma_i=0$ places it in $B$.

## Pole order bound

The corner formula gives the following exact pairing on the positive quadrant based at $p$:

$$
\kappa\bigl(O,\{p+s\}\bigr)
=-\mathbf 1_{s=0}
+\mathbf 1_{s=(w_0,0)}
+\mathbf 1_{s=(0,h_0)}.
\tag{10}
$$

An indicator with an infinite coordinate is omitted. To see (10), use the canceled corner product for $O$. Its only positive addable content in $Q_p$ is $p$. No reverse corner lies in $Q_p$: an interior reverse corner is an occupied box of $O$, and an axis reverse corner has a negative coordinate. The only numerator corners in $Q_p$ are the two finite endpoints of the rectangular cap in (9). This also proves (10) directly as a finite-difference identity for the seven coefficients following (6).

The elementary skew-diagram pairings are

$$
\kappa(I,I)=2,\qquad
\kappa(I,C_i)=-1,\qquad
\kappa(C_i,C_j)=0\quad(i\ne j).
\tag{11}
$$

For completeness, $\operatorname{CT}(PEE^*)=1$ for a nonempty connected skew Young diagram $E$. Its finite-difference count is cells minus horizontal and vertical adjacencies plus filled unit squares; a connected skew Young diagram has no holes. Also $I\cup C_i$ is Young. Applying the quadratic identity to $I\cup C_i$ gives the middle equality in (11). Incomparability of different components gives the last equality, separately for each oriented constant term.

Let $m$ be the number of finite cap markers $(w_0,0),(0,h_0)$ contained in $J$. They do not lie in $I$. Equations (10)-(11) give the same valuation for every coloring:

$$
v:=\operatorname{ord}_{\epsilon=0}W_\sigma
=-1+2-k+m
=1-k+m.
\tag{12}
$$

Every forced component contains a cap marker. Indeed, a box outside the cap is connected inside $J\setminus I$ to the first marker on the corresponding axis; $I\subset R$ cannot interrupt that path. Hence $m\ge k-f$, and

$$
\boxed{v\ge1-f.}
\tag{13}
$$

An overlap family with $f$ free components therefore has pole order at most $f-1$. This allows higher poles in individual summands. For example, $\lambda=\mu=(3,2,1)$ at $w=t$ has an individual double pole.

## Cancellation of every principal part

Write the zero-character exponents in (5) as

$$
n_+(\sigma)=\operatorname{CT}(P B_\sigma A_\sigma^*),
\qquad
n_-(\sigma)=\operatorname{CT}(P A_\sigma B_\sigma^*),
\qquad n_++n_-=v.
\tag{14}
$$

Moving one free component $C$ from $B$ to $A$ changes $n_+$ by $-1$. In fact, all oriented constant interactions between distinct components vanish. The change is

$$
\operatorname{CT}(P I C^*)
-\operatorname{CT}\bigl(P C(I+O)^*\bigr)=-1.
\tag{15}
$$

The second constant term vanishes because no box of $I$ or $O$ lies northeast of a box of $C$. The first is $-1$ by (11). Therefore

$$
n_+(\sigma)=n_+(0)-|\sigma|.
\tag{16}
$$

The complete zero-character factor is explicit:

$$
(1-e^\epsilon)^{n_+}(1-e^{-\epsilon})^{n_-}
=(-1)^{n_+}\epsilon^v
e^{(n_+-n_-)\epsilon/2}
\left(\frac{2\sinh(\epsilon/2)}{\epsilon}\right)^v.
\tag{17}
$$

Thus its only coloring-dependent leading sign is $(-1)^{|\sigma|}$. After removing this sign and the common power $\epsilon^v$, its Taylor coefficient of order $q$ is a polynomial of Boolean degree at most $q$ in the free bits.

The same degree bound holds for all nonzero-character factors in (5). Give a box shift bit $\tau_x$, equal to zero in $A$ and one in $B$; it is constant on a free component and equals either $\sigma_i$ or $1-\sigma_i$ according to convention. Every regular factor has the form

$$
1-\gamma e^{\epsilon(\tau_x-\tau_y)},\qquad \gamma\ne1.
$$

Its logarithmic Taylor term of order one has Boolean degree at most one. At order $q\ge2$, it has degree at most two, hence at most $q$. The order-zero product is common to all colorings because the collision multiset is fixed. Products and exponentiation preserve the rule that Taylor order $q$ has Boolean degree at most $q$.

Finally, the same rule holds for the source $\Phi$. Symmetry permits a common labeling of the collision multiset. Each moving coordinate is $e^{\epsilon\tau_x}$ times its collision value, and the ordinary multivariate Taylor expansion shows that the coefficient of $\epsilon^q$ has Boolean degree at most $q$. Explicit holomorphic parameter dependence does not change this bound. This step retains every source derivative that could accompany a higher pole.

Consequently the complete contribution of an overlap family has the form

$$
\epsilon^v
\sum_{\sigma\in\{0,1\}^f}(-1)^{|\sigma|}H_\sigma(\epsilon),
\qquad
\deg_{\rm Boolean}[\epsilon^q]H_\sigma\le q.
\tag{18}
$$

The alternating sum of a polynomial of Boolean degree less than $f$ is zero. The sum in (18) is therefore $O(\epsilon^f)$, and (13) gives

$$
\boxed{\text{Every overlap family is }O(\epsilon^{v+f})=O(\epsilon).}
\tag{19}
$$

This proves cancellation of all its principal parts, including source-derivative terms. No assumption of termwise simplicity is used.

## Disjoint support and sign

Now let $I=\varnothing$. Since $B$ contains its root $p$, the first Young diagram cannot contain any box in $Q_p$: otherwise downward closure would put $p$ in $A$. Thus $A=O$, and the collision family has a unique coloring.

If $p$ is not addable to $O$, the corner product of $O$ has no pole anywhere in $Q_p$, so this term has no root-merger pole. If $p$ is addable, (10) applies and

$$
\operatorname{ord}_{\epsilon=0}W_{O,B}
=-1+\#\{\text{finite cap markers contained in }B\}.
\tag{20}
$$

A pole occurs precisely when $B\subset R$. Equivalently, $Y=O\cup B$ is a global Young diagram. This gives exactly the split (3), and the pole is simple.

Its sign is fixed without an orientation convention hidden in the character notation. Since $B\subset Q_p$ and $O\cap Q_p=\varnothing$,

$$
\operatorname{CT}(PBO^*)=0,
\qquad
\operatorname{CT}(POB^*)=-1.
$$

The sole zero-character pole factor is therefore $(1-e^{-\epsilon})^{-1}$. Multiplying (5) by $1-e^{-\epsilon}$ and setting $\epsilon=0$ leaves

$$
\Lambda[PYY^*-1]=A_Y.
$$

Because $d w/w=d\epsilon$ and $1-e^{-\epsilon}=\epsilon+O(\epsilon^2)$,

$$
\operatorname*{Res}_{w=t^a u^b}
W_{O,B}\frac{dw}{w}=+A_Y.
\tag{21}
$$

The holomorphic source is evaluated at $Y$. Together with (19)-(20), this proves (2), including its assertion that the complete root pole is at most simple.

## Deficit and normalization

The merger replaces two nonempty diagrams by one of the same total size. Thus

$$
r\longmapsto r-1,\qquad D=N-r\longmapsto D+1.
$$

The merged diagram has at most $D+2$ boxes, since all $r-2$ spectator diagrams are nonempty. It therefore has at most $D+1$ nonroot marks. More generally, for any resulting ordered $(r-1)$-diagram list, the total number of possible nonroot marks across all its components is

$$
\sum_{k=1}^{r-1}(|\lambda_k|-1)=D+1.
\tag{22}
$$

Equation (2), for a specified pair and specified mark, has coefficient one. In the grouped measure $\mathcal G_{N,r}/r!$, summing the removed root label converts $r/r!$ to $1/(r-1)!$; the remaining sum is over the marks in (22). This gives one reserve factor $D+1$.

Equivalently, in the labeled attached-current measure $c^N/(r!D!)$, the former root becomes one of $D+1$ auxiliary labels. After the root-label cancellation, comparison with $c^N/((r-1)!(D+1)!)$ gives the same factor $D+1$. The factorial ratio and the mark count describe the same multiplicity and must not be multiplied together.

This is finite marked-Young closure of the positive merger residue. A particular root-contour deformation still requires its geometric domain, crossed-wall list, and orientation.

## One center annulus

There is an immediate ordinary contour consequence when the source annulus is large enough. Fix $r-1$ roots $V$, let the last root be $w$, and assume generic exterior scalars. Write

$$
1<q_{\min}\le |t|,|u|\le q_{\max},\qquad
v_{\min}\le |v_i|\le v_{\max},\qquad
v_{\max}<q_{\min}v_{\min}.
$$

Choose fixed circles with strict margins

$$
v_{\max}<R_{\rm in}<q_{\min}v_{\min},
\qquad
R_{\rm out}>v_{\max}q_{\max}^{D+1}.
\tag{23}
$$

Require $F$ to be holomorphic on a neighborhood of a product annulus whose inner radius is below $v_{\min}$ and whose outer radius is above $R_{\rm out}q_{\max}^{D}$. This includes every Young evaluation occurring while $w$ traverses the closed annulus. A Laurent polynomial source automatically satisfies the source condition.

The mixed-sign center divisors and diagonals are removable in the complete fixed-deficit density by [double-scalar-outward-current.md](double-scalar-outward-current.md). For a Laurent polynomial source, that cancellation holds as a rational identity. Normal Laurent approximation on the larger source annulus extends it to the holomorphic sources just specified.

Every remaining center-pole candidate has the form $w/v_i=t^a u^b$, with $|a|+|b|\le D+1$. This bound follows directly from two cluster contents and one scalar edge: the two cluster deficits sum to at most $D$. Negative-quadrant candidates lie inside $R_{\rm in}$. Positive candidates lie strictly between the circles in (23), and (2) classifies their residues. There are no additional source poles in the annulus.

Summing all positive residues gives

$$
\sum_{\substack{i,\;p\in\mathbb Z_{\ge0}^2\\p\ne0}}
\operatorname*{Res}_{w=v_i t^{p_1}u^{p_2}}
\mathcal G_{N,r}(V,w)\frac{dw}{w}
=(D+1)\mathcal G_{N,r-1}(V).
\tag{24}
$$

Indeed, a fixed resulting Young list appears once for each nonroot box that can serve as the removed root, and the exact number of such boxes is (22). The ordinary residue theorem now yields

$$
\boxed{
\oint_{|w|=R_{\rm out}}
\mathcal G_{N,r}(V,w)\frac{dw}{2\pi i w}
-\oint_{|w|=R_{\rm in}}
\mathcal G_{N,r}(V,w)\frac{dw}{2\pi i w}
=(D+1)\mathcal G_{N,r-1}(V).
}
\tag{25}
$$

This is an exact deformation of one specified center circle. Its factor $D+1$ is already the complete mark multiplicity. Further center deformations need their own compatible source domains and crossed-wall bookkeeping; no norm estimate follows from (25).
