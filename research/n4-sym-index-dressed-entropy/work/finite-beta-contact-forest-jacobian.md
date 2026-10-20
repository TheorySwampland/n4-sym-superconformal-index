# Active forest and contact Jacobian

Date: 2026-10-20. The shortest-path height correction in [finite-beta-contact-local-cycle.md](finite-beta-contact-local-cycle.md) has an exact Jacobian factorization at almost every configuration. Its derivative is similar to a real diagonal matrix. The pulled-back holomorphic volume form therefore never vanishes at those points, and its modulus is at least one throughout the homotopy.

Only one large derivative factor occurs per active forest edge. In forest coordinates, each such factor cancels the inverse width of that edge's contact strip. Thus increasing the contact parameter does not produce a small component activity by geometric volume alone. Pole factors remain a separate issue and can concentrate on the same strips. These deductions have not received independent review.

## Height correction and active predecessor

Use the additive edge costs

$$
c_{ij}(\boldsymbol\theta)
=\min_\ell\left\{
\frac{\gamma_\ell}{2}
+C\,d_{\mathbb T}(\theta_j-\theta_i,-\phi_\ell)
\right\},\qquad i\ne j,
\tag{1}
$$

and the shortest-path envelope

$$
v_j=\min_i\{h(\theta_i)+d_{ij}\}.
\tag{2}
$$

The strict positivity $c_{ij}\ge\gamma_{\min}/2>0$ is essential. Let $S=\max h-\min h$ and let $L_h$ be a Lipschitz constant for $h$.

At a configuration, call $j$ a root if $v_j=h(\theta_j)$. If it is not a root, a shortest minimizing path to $j$ has a last edge $p\to j$. Its prefix must also minimize the value at $p$: otherwise replacing that prefix would lower $v_j$. Hence one can select a predecessor satisfying

$$
v_j=v_p+c_{pj},\qquad v_p<v_j.
\tag{3}
$$

Selecting one such predecessor for every nonroot gives a directed forest. A directed cycle would require strict increases of $v$ around that cycle, which is impossible. Every backward predecessor chain ends at a root. If the forest has $r$ roots, it has $k=N-r$ edges.

Every selected edge is a contact edge. Indeed (3) and the height-range bound give

$$
c_{pj}=v_j-v_p\le S.
\tag{4}
$$

Except on equality sets of no consequence to the estimates below, an active edge that changes a height has $c_{pj}<S$.

## Exact factorization

Work at a point where the Lipschitz functions $v_j$, $h(\theta_j)$, and the selected distance branches are differentiable. This excludes a set of measure zero. A selected distance branch has derivative

$$
Dc_{pj}=\sigma_j C(e_j-e_p),\qquad \sigma_j\in\{-1,+1\},
\tag{5}
$$

where $e_j$ denotes the $j$th coordinate row vector. If several branches minimize, any differentiable selected branch has the same derivative as the minimum at a point where both are differentiable. The same touching argument applies to (3) and to $v_r=h(\theta_r)$ at roots.

Let $B$ be the forest incidence matrix whose root rows are $e_r$ and whose nonroot rows are $e_j-e_{p(j)}$. Ordering each parent before its children makes $B$ triangular with diagonal one, so $\det B=1$. Differentiating the tight relations gives

$$
B\,Dv=\Lambda B,
\qquad
\Lambda=\operatorname{diag}(\lambda_1,\ldots,\lambda_N),
\qquad
\lambda_j=
\begin{cases}
h'(\theta_j),&j\text{ a root},\\
\sigma_j C,&j\text{ a nonroot}.
\end{cases}
\tag{6}
$$

Thus $Dv=B^{-1}\Lambda B$ has only real eigenvalues, even though it need not be symmetric. For the coupled homotopy $z_j=\exp[\tau v_j+i\theta_j]$,

$$
\boxed{
\mathcal J_{N,\tau}
=\det(I-i\tau Dv)
=\prod_{r\text{ root}}(1-i\tau h'(\theta_r))
\prod_{e\text{ active}}(1-i\tau\sigma_e C).
}
\tag{7}
$$

In particular,

$$
\boxed{
1\le|\mathcal J_{N,\tau}|
\le(1+\tau^2L_h^2)^{r/2}
\,(1+\tau^2C^2)^{k/2}.}
\tag{8}
$$

The lower bound is independent of rank, contact width, and the number of components. There is no cancellation or pressure statement in (8): it concerns only the holomorphic volume form. Its phase in (7) still depends on the selected branches.

## Contact coordinates and width cancellation

Fix an active forest, a pole label for each edge, and a local lift of each edge difference. Use the root angles and the differences

$$
u_e=\theta_j-\theta_{p(j)}+\phi_{\ell(e)}
\pmod{2\pi}
\tag{9}
$$

as angle coordinates. This is a unimodular torus coordinate change: given all root angles and all edge differences, one reconstructs every descendant angle recursively. Its real Jacobian is one. Each active edge lies in $|u_e|\le S/C$ by (1) and (4).

Consequently the normalized angular volume of any region with this forest and these labels is bounded by

$$
\left(\frac{S}{\pi C}\right)^k.
\tag{10}
$$

Multiplying by (8) gives the geometric bound at $\tau=1$,

$$
\int_{\text{this forest region}}|\mathcal J_{N,1}|
\prod_j\frac{d\theta_j}{2\pi}
\le
(1+L_h^2)^{r/2}
\left[\frac{S}{\pi}\sqrt{1+C^{-2}}\right]^k.
\tag{11}
$$

Summing forests requires their combinatorial count and any overlap bookkeeping. Equation (11) is a bound for one specified forest and pole labeling, without an integrand factor.

The signed scaling is equally explicit. On an edge branch, set $s_e=C u_e$. Its Jacobian factor times the transverse measure is

$$
(1-i\tau\sigma_e C)\,du_e
=\left(C^{-1}-i\tau\sigma_e\right)ds_e.
\tag{12}
$$

For $\tau>0$ this has a finite, generally nonzero limit as $C\to\infty$. There is no remaining $C^{-1}$ factor per active edge. This identity explains why a contact set of small ordinary volume can carry residue-sized signed current.

## Pole concentration and scope

No bound for the complete contact integrand follows from (11). For an active edge of pole type $a=e^{-\gamma+i\phi}$, its tight height relation is $v_j-v_p=\gamma/2+C|u|$. At $\tau=1$ the selected denominator becomes

$$
1-a z_j/z_p
=1-\exp\left[-\frac\gamma2+|s|+i\frac{s}{C}\right],
\qquad s=Cu.
\tag{13}
$$

Near $s=\pm\gamma/2$, this approaches a pole from opposite angular sides as $C$ increases. Even after the geometric cancellation (12), absolute values can grow and signed boundary values can retain nonzero residues. For the balanced scalar pole, $\gamma=\beta/N^2$ also tends to zero, so a fixed-rank shrinking-strip calculation does not automatically justify exchanging the $C$ and $N$ limits.

The exact isolated-contact operators in [finite-beta-contact-residue-operator.md](finite-beta-contact-residue-operator.md) address the signed local contribution with its spectators retained. The forest factorization supplies the geometric part of that reduction; it neither bounds dense components nor proves cancellation among different contact forests. The complete physical source remains the one carried by the exact contact-local cycle.
