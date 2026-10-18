# Double scalar attached current

Date: 2026-10-18. A fixed-deficit common-center integrand admits an exact current with only $D$ auxiliary variables and all $r=N-D$ singleton roots retained. The auxiliary cycle is defined by one simultaneous inward deformation with the roots frozen from the start. Its maximal-residue component selects attached Young diagrams and gives exactly $D!$ auxiliary labelings, with no sum over arbitrary flags or tableaux. The fixed-width exterior realization of this cycle remains an analytic problem; the algebraic representation alone does not give a norm estimate.

The notation and the grouped common-center theorem are those of [double-scalar-common-circle.md](double-scalar-common-circle.md). The local corner residue is proved in [double-scalar-grouping.md](double-scalar-grouping.md). This new current construction awaits independent review.

## Formula

Write $Q(z)=W_{t,u}(z)W_{t,u}(z^{-1})$ and $c=c(t,u)$. For $r\ge1$ fixed roots $V=(v_1,\ldots,v_r)$ and $D\ge0$ auxiliary variables $X=(x_1,\ldots,x_D)$, set

$$
\mathscr Q_r(V)=\prod_{i<j}Q(v_i/v_j),
$$

$$
\mathscr K_{D\mid r}(X;V)
=\prod_{a<b}Q(x_a/x_b)
\prod_{a=1}^D\prod_{j=1}^rQ(x_a/v_j).
\tag{1}
$$

Let $\Gamma^{\mathrm{att}}_{D\mid r}(V)$ be the cycle defined by the simultaneous deformation below, and use the empty-cycle value $F(V)$ when $D=0$. Define

$$
\mathscr A_{D\mid r}[F](V)
=\frac{c^D}{D!}
\int_{\Gamma^{\mathrm{att}}_{D\mid r}(V)}
\mathscr K_{D\mid r}(X;V)F(V\cup X)
\prod_{a=1}^D\frac{dx_a}{2\pi ix_a}.
\tag{2}
$$

Then, as a meromorphic identity at generic roots and subsequently by continuation,

$$
\boxed{
\mathcal G_{r+D,r}(V)
=c^r\mathscr Q_r(V)\,\mathscr A_{D\mid r}[F](V).
}
\tag{3}
$$

Thus the exact fixed-deficit contribution to the continued index is

$$
\frac{c^r}{r!}\oint_{\mathbb T^r}
\mathscr Q_r(V)\,\mathscr A_{D\mid r}[F](V)
\prod_j\frac{dv_j}{2\pi iv_j}.
\tag{4}
$$

Equation (4) is interpreted using the grouped common-center domain. It retains precisely the rank-$r$ reference kernel and Weyl factor. The full source remains $F(V\cup X)$.

## Cycle definition

The definition starts in an interior chamber. Write $\delta_t=-\log|t|>0$, $\delta_u=-\log|u|>0$, and $\delta_*=\max(\delta_t,\delta_u)$. Choose these parameters small enough for the source annulus. Give the root radii a small generic spread $\epsilon$ satisfying

$$
|\log|v_j||<\epsilon,
\qquad
4\epsilon<\min(\delta_t,\delta_u).
\tag{5}
$$

Choose the scalar logarithms and root radii generically so that the finite set of possible positive contents $v_jt^a u^b$, $a,b\ge0$, $a+b\le D+1$, has distinct radii. Also choose generic root phases so that contents belonging to distinct roots do not coincide or differ by a scalar factor. These generic choices only define a convenient cycle representative; the resulting meromorphic identity removes the restriction.

Freeze all roots. Start every auxiliary variable on the same circle $|x_a|=e^{2\epsilon}$. This circle lies outside every root and every first positive root pole, while all first reverse root poles lie outside it by (5). Simultaneously shrink the auxiliary circles down to $|x_a|=e^{-g}$, where

$$
g>(D+2)\delta_*+4\epsilon,
\tag{6}
$$

and the whole swept gauge annulus lies in the source's holomorphy domain.

Expand this deformation by the ordinary residue theorem. If a literal ordering of label crossings is desired, give the auxiliary circles arbitrarily small distinct fixed logarithmic offsets, smaller than every relevant content-radius separation and than $\min(\delta_t,\delta_u)/10$. Move their common logarithmic frontier while retaining these offsets, and take the zero-offset limit afterwards. All ratios of free auxiliary radii remain fixed and too close to one to meet a scalar pole. This is a regularization of the simultaneous homotopy, not a sum over residue flags.

At a crossing, the residue expansion has the usual two branches: the continuing inner-circle term and the residue term. In the latter, keep the captured auxiliary value frozen and continue shrinking the unassigned variables. Each branch carries the residues already taken and the common frontier for its remaining variables. Once a label occupies a newly added corner, that same content is not a positive addable pole for a second label; the canceled corner formula removes the potential duplicate capture.

The cycle $\Gamma^{\mathrm{att}}_{D\mid r}$ is the **codimension-$D$ residue component of this specified deformation**: retain precisely the branches in which all $D$ auxiliaries have attached to frozen roots or their descendants. Discard the branches with one or more auxiliary variables still on the final inner circle. Equivalently, this component is the finite sum of oriented iterated residue tori supplied by those branches, using their actual chronological crossing orders. This defines the cycle through a contour homotopy, without first choosing diagrams or summing arbitrary residue flags.

The orientation is inherited from the outer circle minus the inner circle at every crossing. In particular, a pole written as $(1-a/x)^{-1}$ contributes positive residue at $x=a$.

## Support and counting

At every stage the variables attached to a given root form a positive Young diagram. The local corner formula has positive addable poles $x=v_j\chi_a$ and reverse candidates $x=v_j\chi_a/(tu)$. A reverse candidate with both coordinates positive is an already occupied southwest box. An axis reverse candidate lies radially outside its already occupied axis parent. Hence every reverse candidate is behind the current inward frontier and is never crossed. A new positive corner lies strictly below the last parent that made it addable and is crossed in the forward direction.

The same argument applies simultaneously to every frozen root. At generic roots an attachment to one cluster is not a coincident pole of another. The final radius in (6) lies below every positive content that can arise using at most $D$ auxiliary variables. Thus a branch in the retained component consists exactly of $r$ nonempty Young diagrams with total size $r+D$, one root box assigned to each fixed $v_j$.

Fix such an ordered Young list and a bijection from the $D$ auxiliary labels to its $D$ nonroot boxes. The generic content radii put these boxes in one strict chronological order. Every box is addable when its turn arrives, because its parents have larger radii and therefore occurred earlier. This determines exactly one branch of the simultaneous deformation. Conversely, any retained branch determines the diagram list and the label-to-box bijection.

There are therefore exactly $D!$ branches for each ordered Young list. No additional tableau factor appears. For example, a three-box fork has two possible abstract Young growth orders, but the chosen relative radii of $t$ and $u$ select only one of them; its two auxiliary label assignments give the factor $2!$.

For each assignment, the local corner recursion gives the internal residue weight $\prod_j C_{\lambda_j}$. All intercluster factors remain the original pair factors, and the source is evaluated on the full box alphabet. Factoring out the original root-root pairs therefore gives

$$
\int_{\Gamma^{\mathrm{att}}_{D\mid r}}
\mathscr K_{D\mid r}(X;V)F(V\cup X)\,d\mu(X)
=D!\sum_{\substack{\lambda_1,\ldots,\lambda_r\ne\varnothing\\
\sum_j(|\lambda_j|-1)=D}}
\left(\prod_j C_{\lambda_j}\right)
\frac{\mathcal K_{\boldsymbol\lambda}(V)}{\mathscr Q_r(V)}
F(V_{\boldsymbol\lambda}(V)).
\tag{7}
$$

Multiplying (7) by $c^{r+D}/D!$ and using $A_\lambda=c^{|\lambda|}C_\lambda$ proves (3). The roots were frozen from the beginning, so arbitrarily many neutral singleton stages never arise. The construction always retains all $r=N-D$ root variables.

## Diagonal and exterior scope

The apparent division by $\mathscr Q_r$ in (7) is harmless at generic center diagonals after the complete fixed-deficit grouping. In the regular representation (32) of double-scalar-common-circle, each one-color cross-string factor contains $1-v_i/v_j$ and the remaining insertion is holomorphic. Hence $\mathcal G_{N,r}$ vanishes on each generic diagonal $v_i=v_j$. Symmetry under $v_i\leftrightarrow v_j$ forces its vanishing order to be at least two. Since $Q(v_i/v_j)$ has a double zero there, the quotient in (3) extends holomorphically across these generic diagonals. This argument concerns generic scalar parameters; further simultaneous scalar collisions require their own grouping analysis.

The interior construction defines an actual cycle and fixes its multiplicity. Equation (3) then supplies its meromorphic continuation to the exterior cones of the common-center theorem. It does **not** assert that this continued cycle is a fixed product of circles or that its total variation is bounded independently of scalar gaps.

At deficit one, the cycle consists of loops surrounding both sets of forward poles $t v_j$ and $u v_j$. For a small root clump near one and scalar phases near a nontrivial cube root, these forward poles can share a contour separated from inverse poles. At higher deficit, a second forward step reaches the inverse-root phase. Enlarging an auxiliary contour can therefore encounter additional poles. Their residues must be kept and grouped; a fixed-width higher-deficit current estimate is not a consequence of (3) alone.
