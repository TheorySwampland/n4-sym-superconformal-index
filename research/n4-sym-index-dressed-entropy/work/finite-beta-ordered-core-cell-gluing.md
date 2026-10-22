# Ordered core-cell gluing with marked contact faces

Date: 2026-10-22. The exact one-outlier current extends from separated midpoint boxes to the full ordered folded-core chamber. Arbitrarily many core angles can lie in one contact band. Their finite-steepness transverse paths form a complete star, and their tensor contour identity removes every simultaneous multiple scalar fusion before any estimate. Internal cell faces, collision faces, and activation walls then leave no additional bulk current. The surviving terms are the full Bethe-residue bulk and the marked outer fold faces, including the fusion face. This is a signed current reduction; it is not a global pressure estimate or a nonvanishing statement. The deduction awaits independent review.

The starting source identity is [physical scalar cancellation](finite-beta-physical-scalar-source-cancellation.md). The necessary multiple-contact mechanism is [signed scalar-star collapse](finite-beta-scalar-star-signed-collapse.md), with the [active-forest Jacobian](finite-beta-contact-forest-jacobian.md) retained. The present extension does not discard a collision collar by its angular volume and does not take a dominated-convergence limit of the unpaired physical integrand.

## Domain and exact source

Use the same finite regulator, pair kernel, and contour as in physical scalar cancellation. Write

$$
\begin{gathered}
p=e^{-\beta-i\gamma},\quad t=e^{-\delta+2i\gamma},\quad
v=e^{-\beta+\delta/2+3i\gamma},\quad
b=\beta/\gamma,\quad a=-b/4,\\
w_j=p^{q_j},\quad \xi_j=-\gamma q_j,\quad
0<q_j<1,\quad
\theta_j=\xi_j+\eta_j\gamma,\quad \eta_j\in\{0,1\}.
\end{gathered}
\tag{1}
$$

There is initially no lower bound on \(|q_j-q_k|\). The ordered chamber is

$$
\mathcal O_K=\{0<q_0<q_1<\cdots<q_{K-1}<1\}.
\tag{2}
$$

Every cell has the orientation inherited from increasing physical core angles \(\xi_j\). In particular, changing from \(\xi_j\) to the decreasing angular parameter \(q_j\) does not change the prescribed contour orientation.

Retain throughout

$$
\mathcal W_K=\prod_{j<k}W(w_j/w_k),\qquad
A_j=\prod_{k\ne j}R(w_j/w_k),\qquad
A_k^S=A_kR(w_j/w_k).
\tag{3}
$$

No midpoint value is substituted in these factors. The full fusion source \(\Psi_j\), the naive binary source \(H_{\mathbf q}\), and the one-period primitive are exactly those of the earlier cancellation note:

$$
H_{\mathbf q}(z)=\prod_jW(z/w_j)[1+R(z/w_j)/A_j],\qquad
G_{\mathbf q}(z)=\frac{H_{\mathbf q}(z)}{\prod_jR(z/w_j)-1}.
\tag{4}
$$

The source is summed over binary lifts only after all marked contour identities have retained their labels. Let \(\mathcal B(\mathbf q)\) denote the aggregate logarithmic residue of \(G_{\mathbf q}\) at its Bethe divisor, with one representative per \(p\)-orbit. At a multiple Bethe root the aggregate contour residue is used, rather than a sum of undefined simple-root expressions.

## The complete contact graph is still a star

Fix the outlier angle \(y\). For sufficiently large steepness \(C\), the complete shortest-path correction with all cores on the two strip lifts has only four possible kinds of active band:

$$
\begin{array}{c|c|c|c}
\text{band}&\text{core lift}&\text{center}&\text{moving coordinate}\\ \hline
\text{left scalar}&\eta_j=1&y=\theta_j+2\gamma&\text{core }j\\
\text{left }v&\eta_j=1&y=\theta_j+3\gamma&\text{core }j\\
\text{right scalar}&\eta_j=0&y=\theta_j+8\gamma&\text{outlier}\\
\text{right }v&\eta_j=0&y=\theta_j+7\gamma&\text{outlier}.
\end{array}
\tag{5}
$$

Unlike the separated-box case, several labels can occupy one row at the same \(y\). On a left band the outlier is the unchanged root and all moved cores are independent children. On a right band only the outlier moves, and it takes the minimum of the competing core-anchor costs.

There is no extra core-to-core edge at an interior folded collision. The selected target-minus-source phases are \(-\gamma,-2\gamma,-3\gamma\), modulo \(10\gamma\). A potentially cheap core-to-core edge therefore has target angle at least \(\gamma-O(C^{-1})\) below its source. On the original strip its target height is at least \(\beta-O(C^{-1})\) lower. A scalar left correction lowers a core by at most \(\beta/2+O(C^{-1})\); a left \(v\) correction lowers it by at most \(\beta/4+\delta/4+O(C^{-1})\). Thus, after these corrections, the proposed target remains lower than its source, and a positive edge cost cannot improve it. The \(-3\gamma\) phase is separated from the entire core angle-difference interval. In particular, the two lifts at the same folded angle differ by \(+\gamma\) with the higher coordinate on the higher-angle sheet; this is not a cheap \(tp\) edge in the required direction.

The left scalar, left \(v\), right \(v\), and right scalar bands lie respectively near

$$
y/\gamma\in[13/5,3],\quad[19/5,4],\quad[6,31/5],\quad[7,37/5],
\tag{6}
$$

up to regulator and \(O(C^{-1})\) shifts. They are disjoint. At a left band there is no incoming cheap edge to the outlier from a strip core; at a right band there is no outgoing cheap edge from the lowered outlier to a strip core. These facts also exclude an improving longer path. The displayed star is therefore the complete shortest-path envelope, including overlapping core bands.

If a left star has \(m\) active children, its full logarithmic Jacobian is

$$
(a+i)\prod_{j\text{ active}}(C\operatorname{sgn}\varepsilon_j+i)
\prod_{k\text{ inactive}}(b+i).
\tag{7}
$$

Every factor \((C\operatorname{sgn}\varepsilon_j+i)d\varepsilon_j\) is exactly \(d\log z_j\) on the corresponding child path. Formula (7), rather than a frozen-core outlier differential, is used below. On a right band the full determinant is \((b+i)^K(C\operatorname{sgn}\varepsilon+i)\) on each minimizing-anchor branch. Changes of the minimizing anchor join the same continuous outlier path.

## Complete transverse path identity

At fixed left-root angle \(y\), fix a binary lift pattern. For every possibly moved child, let \(\Gamma_j\) be its complete physical path over its core interval, and let \(\gamma_j\) be the original strip path over the same interval. Let \(R_j^\pm\) be the endpoint radial path from the original endpoint to the physical endpoint, with the \(+\) endpoint taken in increasing-angle orientation. The closed difference chain is

$$
L_j=\Gamma_j-\gamma_j-R_j^++R_j^-,\qquad
\Gamma_j=\gamma_j+L_j+R_j^+-R_j^-.
\tag{8}
$$

This formula also applies when the interval truncates an active band. It is the reason the endpoint paths must be retained before gluing cells.

There is a common product neighborhood of all paths in a left star in which the only enclosed divisors are the coordinate scalar divisors

$$
z_j=z_*:=z_D(y)/t.
\tag{9}
$$

For a scalar star the swept children have angle \(y-2\gamma+O(C^{-1})\), radial span at most \(\beta/2+O(C^{-1})\), and height at least \(\beta/2+O(C^{-1})\). Their mutual phase differences are \(O(C^{-1})\), away from every selected scalar phase. A strip spectator on the other lift can have a selected phase only with the wrong radial ordering or with a required radial gap at least \(\beta+\delta\). The same-lift spectator check has radial gap at most \(\beta/2+O(C^{-1})\). These inequalities give joint pole isolation even if arbitrarily many folded core angles coincide. For a left \(v\) star the swept radial span is at most \(\beta/4+O(\delta+C^{-1})\), and the selected \(v\) pole is not crossed; the entire joint deformation is pole-free.

Use the complete kernel for this lift pattern, denoted \(\mathcal H_\eta\), including all core, outlier, and spectator pairs. The clockwise scalar residue functional is

$$
\mathscr R_j\mathcal H_\eta
=-\operatorname*{Res}_{z_j=z_*}
\mathcal H_\eta\frac{dz_j}{z_j}
=\left.(1-tz_j/z_D(y))\mathcal H_\eta\right|_{z_j=z_*}.
\tag{10}
$$

For two distinct children,

$$
\mathscr R_j\mathscr R_k\mathcal H_\eta=0.
\tag{11}
$$

Indeed their fused pair contributes \(W(1)=0\), with a quadratic vector zero, while the common pole-isolation check excludes a compensating pole. After one fusion, every other child kernel is holomorphic at its former scalar pole: its extra pair with the fused child cancels that pole and leaves a zero. This remains true when another child is integrated over an endpoint radial path.

Expand the tensor product of (8). Terms with no endpoint path give precisely the naive product current and the sum of single marked scalar fusion currents. Terms with at least two \(L\) marks vanish by (11). The remaining boundary functional is completely explicit: sum over disjoint sets \(S,T\) of labels, with

$$
S\ne\varnothing,\qquad |T|\leq1,
\tag{12}
$$

integrating \(\mathscr R_T\mathcal H_\eta\) over the endpoint radial paths for labels in \(S\) and the naive strip paths for all other unfused labels. Each choice \(R_j^+\) carries sign \(+1\), and each \(R_j^-\) carries sign \(-1\). The scalar mark has exactly the sign in (10). For a \(v\) star only \(T=\varnothing\) occurs. The root logarithmic measure and every untouched core measure are retained.

Call this full marked boundary functional \(\mathsf B_C\). It includes all higher endpoint-corner terms \(|S|>1\), as well as every single-fusion term with endpoint paths on other labels. In a separated cell only one core can move at a given root angle, and it reduces to the earlier connector \(\int_{\partial\mathcal Q}\mathfrak b\). No such single-moving-core formula is substituted on an overlap collar.

For later face bookkeeping one may average all sequential coordinate-prism orders. Equivalently, assign each \((S,T)\) corner term equally to its \(|S|\) radial endpoint faces. This gives an \(S_K\)-equivariant marked face current, denoted \(\mathfrak b_C^{\rm full}\). Its normal trace at label \(j\) contains an \(R_j\) factor in every term. This is a face current with the stated corner expansion, not a claim that all its terms are ordinary unmarked scalar functions.

## Right band and exact bulk source

For a right scalar band, hold all cores fixed and integrate the complete outlier path. Its difference from the naive path is a closed curve even when several anchors compete. It encloses once each pole \(z_o=w_j/t\) whose original scalar pole is crossed. The complete source residue is \(+r_\delta\Psi_j(w_j)\) with the convention of contact completion. A right \(v\) band encloses no pole and contributes zero after the full outlier path is integrated. There is no right core-endpoint transgression.

The left single-fusion terms from (10), summed over all remaining binary lifts, have exactly the hole source \(\Psi_j(z_D(y))\) of (4) in physical scalar cancellation. Thus neither overlap nor the order of transverse integration changes the source or its label.

For arbitrary folded coordinates the exact crossing thresholds are

$$
q_{L,c}=\frac25-\frac{4\delta}{5\beta},\qquad
q_{R,c}=\frac35+\frac{4\delta}{5\beta}.
\tag{13}
$$

The one-period shell \(C-pC\) contains exactly \(tw_j\) for \(q_j<q_{L,c}\) and \(w_j/t\) for \(q_j>q_{R,c}\). The source-residue identities of the cancellation note therefore remain valid with these exact label sets. The shell inventory also holds arbitrarily near \(q=0,1\): the first inward \(v\) descendant is below the inner profile at angle \((2-q)\gamma\), and the first outward descendant is above the outer profile at angle \((8-q)\gamma\); all later descendants lie outside the global height range. No endpoint spacing assumption is needed for this inventory.

## Fusion transport and activation wall

On the left crossing region define, using the same exact hole source,

$$
\begin{aligned}
z_c(x)&=z_D(x+2\gamma),\qquad z_t(x)=te^{(b+i)x},\\
E_j(x)&=\frac{r_\delta}{2\pi i}\int_{z_c(x)}^{z_t(x)}
\Psi_j(z)\,d\log z,\qquad x=\xi_j+\gamma.
\end{aligned}
\tag{14}
$$

Set \(E_j=0\) for \(q_j\geq q_{L,c}\). The radial length is \(\beta(2-5q_j)/4-\delta\), so this extension is continuous and is exactly zero on the crossing wall. Its derivative on the active side is

$$
E'_j(x)=\frac{r_\delta}{2\pi i}
\left[(b+i)\Psi_j(z_t(x))-(a+i)\Psi_j(z_c(x))\right].
\tag{15}
$$

There is no delta-current from differentiating its activity indicator: the putative coefficient is \(E_j\) on the wall and vanishes. Define

$$
\mu=\bigwedge_j\frac{(b+i)d\xi_j}{2\pi i},\qquad
\mathfrak e=\sum_j(-1)^j E_j(\xi_j+\gamma)\mu_{\widehat j}.
\tag{16}
$$

The geometric band-activation thresholds are different from the pole-crossing thresholds:

$$
\begin{array}{c|c}
\text{band}&\text{activation condition}\\ \hline
\text{left scalar}&q_j<2/5-2\delta/(5\beta)\\
\text{right scalar}&q_j>3/5+2\delta/(5\beta)\\
\text{left }v&q_j<1/5+\delta/(5\beta)\\
\text{right }v&q_j>4/5-\delta/(5\beta).
\end{array}
\tag{17}
$$

At a band-birth wall the deformation depth is zero, so the endpoint radial chain is zero. Between a scalar band-birth wall and its crossing wall there is a contact transgression but no fusion residue. At the scalar crossing wall use the common divisor puncture of the physical completion. The naive period jump and its scalar source jump cancel exactly. The radial primitives have continuous locally integrable limits there; after single fusion the remaining possible singularity is removed by (11). Thus the crossing wall carries no additional marked boundary current. No half-residue is assigned independently to either neighboring cell.

## Internal gluing and collision trace

The marked tensor formula gives direct cancellation under cell refinement. Split one increasing-angle interval \([a,c]\) at \(b\). The first subinterval contributes \(+R_j(b)\), while the second contributes \(-R_j(b)\), with identical complete source, root measure, spectator paths, and fusion marks. These terms cancel before taking an absolute value. If the same term also has other endpoint marks, the same cancellation holds in that tensor slot. Terms without an endpoint mark in the split coordinate add by ordinary path additivity. A scalar pole on the cut is treated with the common puncture, so its marked incidence also adds to the incidence of the unsplit interval. This proves the cancellation of every internal face and corner mark, including overlap collars.

To pass to ordered cells, use the permutation-equivariant prism average. On a collision wall \(q_i=q_j\), the full hole sources, paths, and their endpoint labels are exchanged by \(i\leftrightarrow j\). Their normal face traces are equal, while the induced boundary orientations are opposite. In particular,

$$
E_i=E_j\quad\text{on }q_i=q_j,
\qquad
\operatorname{tr}_{q_i=q_j}\mathfrak e
\ \text{has normal coefficient proportional to }E_i-E_j=0.
\tag{18}
$$

The same equality holds term by term after pairing the exchanged marks of \(\mathfrak b_C^{\rm full}\). Marks not containing a collided label contain the quadratic vector factor of the collided spectator pair. Marks containing a fusion have already been continued through the canceled scalar pole by (11). Thus the traces are finite; equality is not being asserted between two divergent expressions. At a higher collision the same argument is applied to the stabilizer permutation group and the surviving single-fusion marks.

The Bethe bulk is interpreted by the aggregate residue in (9) of the source note. Auxiliary root collisions or changes of root representatives are not new core faces. Physical core collisions are not poles of the original strip pair kernel. Consequently no separate collision residue has been omitted from the bulk.

These observations give the ordered-chamber version of the labelled cube identity. Equivalently, the complete labelled integral is \(K!\) times the ordered integral after the physical contour orientation is retained. Collision faces disappear in that quotient by the explicit equal-source, opposite-normal pairing above. Their surrounding finite-width contact fibers have already been evaluated by (8)–(12), rather than discarded as a set of measure zero.

## Global ordered-core identity

For any finite partition of the ordered chamber into compatible cells, sum the exact marked current identities with their induced orientations. The complete scalar source terms cancel the one-period primitive's source residues as in the box calculation. All internal marks cancel as just described. The result is

$$
\boxed{
\mathcal I_{\rm phys}(\mathcal O_K)
=-\int_{\mathcal O_K}\mathcal W_K(\mathbf q)\mathcal B(\mathbf q)\,\mu
+\mathsf B_C(\partial_{\rm fold}\mathcal O_K)
-\int_{\partial_{\rm fold}\mathcal O_K}\mathfrak e.
}
\tag{19}
$$

Here \(\mathsf B_C\) has the full endpoint/fusion marking specified in (12), including its higher corner terms. The fold boundary consists of the remaining \(q_0=0\) and \(q_{K-1}=1\) faces and their corners. Collision, activation, branch-tie, and artificial partition walls supply no further term. The unchanged common fugacity and Weyl prefactor can be restored to every term.

On the \(q_j=1\) fold face, no left core endpoint is lowered, so every normal \(R_j\) vanishes. Also \(E_j=0\). On the \(q_j=0\) face the \(\eta_j=0\) endpoint is uncorrected, whereas the \(\eta_j=1\) endpoint can move in the left scalar and left \(v\) bands. Its normal \(\mathsf B_C\) trace retains every allowed single-fusion and higher-endpoint mark. Its fusion trace is

$$
E_j(\xi_j=0)
=\frac{r_\delta}{2\pi i}
\int_{e^{\beta/2+3i\gamma}}^{t/p}\Psi_j(z)\,d\log z.
\tag{20}
$$

The two outer fold faces are not identified by collision symmetry. In particular, (20) cannot be removed by closing the outlier angle. Their continuation into the next core-cap population is given by the companion [outer fold and population completion](finite-beta-outer-fold-seam-population.md), with the marked current \(\mathfrak b_C^{\rm full}\) retained.

Equation (19) is a finite-\(C\), finite-regulator identity of signed currents, for a sufficiently steep admissible shortest-path representative. It remains valid with the chosen steep sequence \(C_N\); neither \(\mathsf B_C\) nor \(\mathfrak e\) has been dropped. If a later argument takes \(C\to\infty\), the complete paired and marked expression is its starting point. No exchange of a large-rank limit with an unpaired collision-collar integral is used here.
