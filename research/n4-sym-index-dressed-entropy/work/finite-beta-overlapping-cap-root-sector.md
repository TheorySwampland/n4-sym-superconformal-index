# A complete sector with overlapping cap roots

Date: 2026-10-20. Fix finitely many cap variables near phase \(3\) and let every other free variable run over the entire strip. On the angular sector specified below, the actual shortest-path correction has only scalar edges from those caps to strip vertices. This holds even when their contact intervals overlap. Integrating the complete corrected strip paths gives an exact sum over partial injections of free strip labels into cap labels. The full projected Jacobian, moved frozen-core points, and all source interactions remain in the formula.

The resulting signed integral has a uniform exponential gap for every fixed number of free variables. Cap angles need not stay apart: the complete interaction between two cap/fusion blocks has a removable singularity when the cap roots coincide. This extends [the single-star calculation](finite-beta-scalar-star-signed-collapse.md) to a complete physical angular sector, rather than a collection of independently truncated contact cells.

The sector does not cover the entire many-outlier complement. Its endpoint connectors and a concrete scalar chain outside the sector are recorded below. The derivation is new and awaits independent review.

## Physical sector

Use the complete pair kernel and coupled representative of [the triangular lift cycle](finite-beta-triangular-lift-cycle.md):

$$
\begin{gathered}
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\pi}{5},\qquad
b=\frac{\beta}{\gamma},\qquad a=-\frac b4,\\
p=e^{-\beta-i\gamma},\qquad
t=e^{-\delta+2i\gamma},\qquad
v=p e^{4i\gamma+\delta/2},\\
W_\delta(x)=
\frac{\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)
\Gamma_e(vx;p,p)^2\Gamma_e(v/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)}.
\end{gathered}
\tag{1}
$$

Let \(r\ge1\) be the number of labeled cap variables and \(n\ge0\) the number of labeled free strip variables. Both are fixed as \(N\) grows. There are \(K=N-r-n\) frozen triangular midpoint points \(w_k\), with original angles \(\theta_k\in[-\gamma,\gamma]\) and original heights \(b\theta_k\). Use

$$
\delta=\frac{\beta}{N^2},\qquad
C=C_0N^4,\qquad
J=[-\gamma,\gamma],\qquad
I_N=\left[\frac{29}{10}\gamma,\ 3\gamma-\frac{2\beta}{C}\right].
\tag{2}
$$

For sufficiently large \(N\), \(I_N\) is nonempty. The physical sector is

$$
(\Theta_1,\ldots,\Theta_r)\in I_N^r,\qquad
(\vartheta_1,\ldots,\vartheta_n)\in J^n.
\tag{3}
$$

The cap profile and cap points are

$$
h_\alpha=\frac{\beta(5-\Theta_\alpha/\gamma)}4,\qquad
Z_\alpha=e^{h_\alpha+i\Theta_\alpha},
\qquad
\varphi_\alpha=\Theta_\alpha-2\gamma.
\tag{4}
$$

In particular \(h_\alpha\ge\beta/2\) and
\(9\gamma/10\le\varphi_\alpha\le\gamma-2\beta/C\).
The corrected cap heights remain \(h_\alpha\). Every strip vertex, free or frozen, has corrected height

$$
\boxed{
U(\theta;\boldsymbol\Theta)
=\min\left\{
b\theta,\quad
\min_{1\le\alpha\le r}
\left[h_\alpha+\frac\delta2+C|\theta-\varphi_\alpha|\right]
\right\},
\qquad \theta\in J.
}
\tag{5}
$$

The absolute value in (5) is the relevant circular-distance branch on this domain. Formula (5) is the actual full-graph shortest-path answer, not an assumed star ansatz.

## Why the full graph has this form

It is enough to take \(C\ge10b\), in addition to \(N\) being sufficiently large. All uncorrected heights lie in \([-\beta,\beta]\). An edge whose cost exceeds \(2\beta\) cannot improve any height.

Cap-to-cap angle differences have magnitude at most \(\gamma/10\), so every selected negative phase is at distance at least \(9\gamma/10\). Strip-to-cap angle differences belong to \([19\gamma/10,4\gamma]\), uniformly separated from every selected negative phase. All such edges have cost greater than \(2\beta\), even if the strip source has already moved.

For a cap source \(\alpha\) and a strip target, the \(tp\) phase is centered at \(\Theta_\alpha-\gamma\in[19\gamma/10,2\gamma]\), outside the strip by at least \(9\gamma/10\). The \(vp\) edge has the same phase as \(t\) and a larger base cost. The remaining \(v\) edge is centered at

$$
\psi_\alpha=\Theta_\alpha-3\gamma\in[-\gamma/10,0].
$$

Its value above the original strip profile is bounded below by

$$
\begin{aligned}
&h_\alpha+\frac{\beta-\delta/2}{2}
+C|\theta-\psi_\alpha|-b\theta\\
&\quad=
\frac{\beta(19-5\Theta_\alpha/\gamma)}4-\frac\delta4
+C|\theta-\psi_\alpha|-b(\theta-\psi_\alpha)
\ \ge\ \beta-\frac\delta4>0.
\end{aligned}
\tag{6}
$$

Thus only the direct scalar cap-to-strip terms in (5) can lower a strip height.

A strip vertex lowered by (5) satisfies

$$
U(\theta)\ge\beta/2,\qquad
\theta\ge9\gamma/10-\beta/(2C).
\tag{7}
$$

Such a vertex cannot start a further lowering step. For its \(tp\) edge, the target phase center is \(\theta-\gamma\le0\), and

$$
U(\theta)+\frac{\beta+\delta}{2}-b(\theta-\gamma)\ge\beta.
\tag{8}
$$

For its scalar edge, the target center is \(\theta-2\gamma\le-\gamma\), and

$$
U(\theta)+\frac\delta2-b(\theta-2\gamma)\ge3\beta/2.
\tag{9}
$$

The inequality \(C\ge b\) extends these bounds to every strip target after adding its angular-offset cost. Its \(v\) target center is outside the strip by at least \(\gamma\), so that edge also has cost greater than \(2\beta\). The \(vp\) edge is again dominated by \(t\). An unchanged strip source already obeys all strip-to-strip inequalities because the original increasing strip is preserved by the coupled construction.

Consequently the candidate (5), together with the unchanged cap heights, obeys every directed edge inequality. It is also the minimum over available empty paths and direct scalar paths. Any feasible height assignment below the original profile is at most the full shortest-path envelope; conversely the envelope is at most this minimum of selected paths. These two inequalities prove (5).

A moved frozen-core point must lie in an interval

$$
|\theta_k-\varphi_\alpha|<\frac{\beta}{2C}
\tag{10}
$$

for at least one cap. Distinct midpoint-core angles have separation at least \(\gamma/K\). Since \(\beta/C<\gamma/K\), any one cap can lower at most one frozen-core point. Assign each moved core point to a minimizing cap in (5). There are at most \(r\) moved core points, and each cap receives at most one. Overlapping cap intervals can share a core point, but the point is counted only once.

## Complete path and switching face

For fixed \(\boldsymbol\Theta\), define the entire corrected strip path and the original strip path by

$$
\mathsf P_{\boldsymbol\Theta}:
\theta\longmapsto e^{U(\theta;\boldsymbol\Theta)+i\theta},
\qquad
\mathsf S:
\theta\longmapsto e^{b\theta+i\theta},
\qquad -\gamma\le\theta\le\gamma.
\tag{11}
$$

Both are oriented by increasing \(\theta\). The endpoint margin in (2) makes
\(U(\pm\gamma)=\pm\beta\), so their endpoints are the same \(p,p^{-1}\). Therefore
\(\mathsf D_{\boldsymbol\Theta}=\mathsf P_{\boldsymbol\Theta}-\mathsf S\)
is a closed chain.

The lower envelope in (5) may have any number of switches between cap cones, and the cones may overlap. These switches subdivide the same continuous path. Their endpoint boundaries cancel as oriented chains. There is no extra face at a switch and no integration-by-parts term to estimate there.

For each cap, the scalar pole

$$
\zeta_\alpha=Z_\alpha/t
\tag{12}
$$

has angle \(\varphi_\alpha\) and height \(h_\alpha+\delta\). At that angle the corrected path is at or below \(h_\alpha+\delta/2\), while the original strip height is above \(h_\alpha+\delta\), since

$$
b\varphi_\alpha-h_\alpha
=\frac{\beta(5\Theta_\alpha/\gamma-13)}4
\ge\frac{3\beta}{8}>\delta.
\tag{13}
$$

Thus \(\mathsf D_{\boldsymbol\Theta}\) has clockwise winding one about every distinct \(\zeta_\alpha\). This statement survives arbitrary overlap of the notches; it does not assign a separate physical cell to each cap.

## Joint pole domain

Let the swept set consist of the original strip together with the radial regions between it and \(\mathsf P_{\boldsymbol\Theta}\). Its additional points all have angle at least \(9\gamma/10-O(C^{-1})\), height at least \(\beta/2\), and height at most the original strip height.

Between an additional point and an original strip point, a selected pole in the forward orientation would require the strip spectator phase to be larger by \(1\), \(2\), or \(3\) dimensionless units, outside the strip. In the reversed orientation, a permitted phase has a smaller strip height, whereas the radial pole equation requires a larger height. Between two additional points, the phase difference is at most \(\gamma/10+O(C^{-1})\), separated from the scalar phases, and their radial separation is less than \(\beta/2+O(C^{-1})\), below the \(v,tp\) pole radii. Original strip-to-strip pairs are already pole-free.

For a cap-to-additional-point pair the only possible enclosed divisor is \(z=\zeta_\alpha\). Every higher \(t\) layer has radial distance at least \(\beta+\delta\), and the \(v\) family has radial distance at least \(\beta-\delta/2\), beyond this cap-to-high-strip span. The remaining bases have radial distance at least \(2\beta+\delta\), beyond the full height range.

It follows that, for pairwise distinct cap points, the complete free-strip source is jointly holomorphic on a product neighborhood of the swept set after clearing precisely

$$
\prod_{j=1}^n\prod_{\alpha=1}^r
(1-tz_j/Z_\alpha).
\tag{14}
$$

Every pole in a free coordinate is simple and located at one of (12). All free-free, free-core, and cross-fusion factors remain in this common source. In particular, taking a residue does not create an unaccounted pole on a remaining path or its swept region. This supplies the common-domain hypothesis needed for the simple-node case of [fusion capacity](finite-beta-fusion-capacity.md).

## Full projected form

Let \(\mathcal M(\boldsymbol\Theta)\) be the moved-core set. For each \(c\in\mathcal M\), select a minimizing cap \(\alpha(c)\), put

$$
\sigma_c=\operatorname{sgn}(\theta_c-\varphi_{\alpha(c)}),\qquad
\Xi(\boldsymbol\Theta)=
\prod_{c\in\mathcal M}
\frac{C\sigma_c+i}{b+i}.
\tag{15}
$$

The empty product is one. This function depends on all root angles but not on any free strip angle. At differentiability points the full active forest has roots at the caps and all unchanged strip vertices, with every changed vertex a direct child of a cap. Hence the full determinant, divided by the original \(K\) core tangents, converts the physical sector form into

$$
\boxed{
\Xi(\boldsymbol\Theta)
\prod_{\alpha=1}^r
\frac{(a+i)\,d\Theta_\alpha}{2\pi i}
\int_{\mathsf P_{\boldsymbol\Theta}^{\,n}}
\mathcal H(\boldsymbol\Theta;\mathbf z)
\prod_{j=1}^n\frac{dz_j}{2\pi i z_j}.
}
\tag{16}
$$

In (16),

$$
\mathcal H=
\frac{\mathcal W_N(\mathbf Z,\mathbf z,\mathbf w^{\,\mathrm{actual}})}
{\mathcal W_K(\mathbf w^{\,\mathrm{original}})},
\qquad
\mathcal W_\ell(\mathbf q)=\prod_{i<j}W_\delta(q_i/q_j).
\tag{17}
$$

Thus the source uses the actual lower-envelope height of every moved core and includes every interaction between caps, free variables, and core points. Formula (16) retains derivatives of moved core heights with respect to all cap angles. Keeping only their fixed angle differential would omit \(\Xi\). Switching sets have measure zero, while the continuous parametrized current includes their adjacent faces with opposite induced boundaries.

## Exact injection formula

For a free label \(j\) and a cap label \(\alpha\), define the oriented contact functional

$$
\mathscr R_{\alpha,j}\mathcal H
:=-\operatorname*{Res}_{z_j=\zeta_\alpha}
\left[\mathcal H\,\frac{dz_j}{z_j}\right]
=\left.(1-tz_j/Z_\alpha)\mathcal H\right|_{z_j=\zeta_\alpha}.
\tag{18}
$$

The minus sign is the clockwise orientation of
\(\mathsf P_{\boldsymbol\Theta}-\mathsf S\). For a subset \(E\subseteq[n]\) and an injection \(\phi:E\hookrightarrow[r]\), put

$$
\mathscr R_\phi\mathcal H
=
\left.
\left[\prod_{j\in E}(1-tz_j/Z_{\phi(j)})\right]\mathcal H
\right|_{z_j=\zeta_{\phi(j)},\ j\in E}.
\tag{19}
$$

The empty assignment is the identity. Joint pole isolation permits successive contour replacements in any coordinate order. An assignment sending two children to the same simple node vanishes by its quadratic child-child vector zero. The general capacity calculation is not needed again here; the simple-node case suffices. The exact result is

$$
\boxed{
\int_{\mathsf P_{\boldsymbol\Theta}^{\,n}}
\mathcal H\prod_{j=1}^n\frac{dz_j}{2\pi i z_j}
=
\sum_{E\subseteq[n]}
\ \sum_{\phi:E\hookrightarrow[r]}
\int_{\mathsf S^{[n]\setminus E}}
\mathscr R_\phi\mathcal H
\prod_{j\notin E}\frac{dz_j}{2\pi i z_j}.
}
\tag{20}
$$

All labels remain in the sum. In particular, (20) allows simultaneous fusion at several different cap roots. It does not replace the resulting source by a product of separate star activities.

Multiplication by the entire root/core prefactor in (16) and integration over \(I_N^r\) preserves (20). No cap variable is frozen after that multiplication. The root dependence of each residue location, the actual core positions, and all their interactions remain in the integrand.

## Root collision

The apparent cross poles in individual residue expressions can be handled before estimating them. Let \(e_\alpha\in\{0,1\}\) indicate whether cap \(\alpha\) receives a free child under \(\phi\). For a pair of roots set \(\xi=Z_\alpha/Z_\beta\). All interactions between their cap/fused blocks combine exactly into

$$
\boxed{
\mathcal B_{e_\alpha,e_\beta}(\xi)
=W_\delta(\xi)^{1+e_\alpha e_\beta}
W_\delta(\xi/t)^{e_\alpha}
W_\delta(t\xi)^{e_\beta}.
}
\tag{21}
$$

The direct root-root factor is essential. Near \(\xi=1\), it has zero order two. Each of \(W_\delta(\xi/t)\) and \(W_\delta(t\xi)\) has a simple scalar pole there. Consequently the net vanishing orders in the four cases are

$$
\begin{array}{c|cccc}
(e_\alpha,e_\beta)&(0,0)&(1,0)&(0,1)&(1,1)\\ \hline
\operatorname{ord}_{\xi=1}\mathcal B&2&1&1&2.
\end{array}
\tag{22}
$$

These blocks extend holomorphically across \(\xi=1\), uniformly for small \(\delta>0\). On the present cap interval their ratios lie in a fixed short neighborhood of \(1\), with no additional divisor. The own-cap contact factor
\(\rho_t=\left.(1-tx)W_\delta(x)\right|_{x=t^{-1}}\)
is also regular as \(\delta\to0\).

Thus every term of (20), with (21) kept intact, has a bounded continuation when two or more cap roots coalesce. Formula (20) may first be proved for distinct roots; its continuation and its use under the root integral require no lower bound on cap separation. Applying separate absolute estimates to the divergent factors in (21) would lose this property.

## Signed sector bound

Define the original-core insertion

$$
F(z)=\prod_{k=0}^{K-1}W_\delta(z/w_k).
\tag{23}
$$

Let \(V\), \(B=3\beta\), and \(\mathfrak c_{\mathrm{profile}}\) be the complete zero-regulator spectator potential, strip value, and original cap cost from [the two-outlier component inequality](finite-beta-two-cap-component-potential.md). Put

$$
c_*=\min_{29/10\le T\le3}
\mathfrak c_{\mathrm{profile}}(\gamma T)>0.
\tag{24}
$$

In any term of (20), every unfused free variable lies on the original full strip and has potential \(B\). A fused child of root \(\alpha\) has phase
\(\varphi_\alpha\) and height \(h_\alpha+\delta\). There is at most one such child. Assign every moved core to a minimizing cap as in (15); each cap receives at most one core. That core has height between \(h_\alpha+\delta/2\) and its original strip height, and its angle differs from \(\varphi_\alpha\) by \(O(C^{-1})\).

Apply the independent-height two-outlier inequality separately to each group consisting of a cap, its possible fused child, and its possible moved core. If a child is absent, an unchanged strip point can be inserted in that inequality without changing the group potential. A cap alone has the stronger original profile cost. Summing the groups gives

$$
\Delta_\phi
\le
-\frac34\sum_{\alpha=1}^r
\mathfrak c_{\mathrm{profile}}(\Theta_\alpha)
+O_{r,n}(\delta+C^{-1})
\le-\frac34r c_*+O_{r,n}(\delta+C^{-1}).
\tag{25}
$$

This grouping concerns the additive continuum spectator potential only. All finite pair interactions between groups remain in the residue source; (21) controls their root-collision behavior.

The finite-rank spectator comparison is the one used in [the physical two-outlier bound](finite-beta-two-outlier-contact-gap.md), with a fixed number of exceptional points. Original strip variables have the usual strip clearance. Fused points have no pole with strip spectators by the joint-domain argument. Cap interactions with actual core points have physical polynomial clearance. If a fused point coincides with a moved core at the cap's scalar divisor, its quadratic vector zero removes that simple cap-core pole. The root blocks (21) introduce no inverse cap-separation factor. All remaining finitely many pair factors and \(\Xi\) have polynomial bounds.

Truncation of logarithmic singularities gives \(O_{r,n}(\log N)\) spectator-grid error. The regulator correction is
\(O(K\delta|\log\delta|)=o(1)\).
The number of terms in (20) is fixed with \(r,n\), and the root and strip parameter domains have bounded volume. Therefore, for every
\(0<g<3c_*/4\), there is an exponent \(A_{r,n}\) such that the complete projected physical sector satisfies

$$
\boxed{
\left|
\int_{I_N^r}
\Xi(\boldsymbol\Theta)
\prod_{\alpha=1}^r\frac{(a+i)\,d\Theta_\alpha}{2\pi i}
\int_{\mathsf P_{\boldsymbol\Theta}^{\,n}}
\mathcal H\prod_{j=1}^n\frac{dz_j}{2\pi i z_j}
\right|
\le
N^{A_{r,n}}e^{-grK}|F(1)|^{r+n}.
}
\tag{26}
$$

The triangle inequality is taken after (20) and the root-block grouping (21). No absolute bound of this form is asserted for the original sector before those signed operations. In particular, a large absolute one-sign contact box can lie inside this exponentially suppressed signed sector.

## Endpoint connector

The endpoint margin in (2) has a specific purpose. If a cap approaches \(3\gamma\) closely enough, its notch reaches the upper strip endpoint. Then the corrected strip path no longer ends at \(p^{-1}\), and its difference from \(\mathsf S\) is not a closed chain.

Let \(\mathsf V_\pm\) be radial connectors from the original strip endpoint to its corrected endpoint at angle \(\pm\gamma\). The closed chain is

$$
\mathsf P-\mathsf S-\mathsf V_++\mathsf V_-,
\tag{27}
$$

so an endpoint-reaching fiber has the extra terms
\(\mathsf V_+-\mathsf V_-\) in its contour replacement. They must remain in every product-chain expansion. Although the parameter wall has width \(O(C^{-1})\), the contact Jacobian is of order \(C\), and its meromorphic pairing need not be small.

Those connectors meet the neighboring angular sector in which a free variable crosses the strip endpoint into the cap. Formula (26) does not supply the corresponding neighboring current or its cancellation. This is a concrete remaining boundary-gluing problem, not a negligible boundary set.

## A chain outside the sector

The two-level graph theorem cannot be applied to arbitrary cap phases. For example, choose \(0<\eta<1/10\) and phase centers

$$
T_0=7-\eta,\qquad
T_1=5-\eta,\qquad
T_2=3-\eta,\qquad
T_3=1-\eta.
\tag{28}
$$

The first three points are on the cap and the last is on the strip. Their original dimensionless heights are

$$
H_{0,0}=-\frac12+\frac\eta4,\qquad
H_{0,1}=\frac\eta4,\qquad
H_{0,2}=\frac12+\frac\eta4,\qquad
H_{0,3}=1-\eta.
\tag{29}
$$

At exact phase compatibility the scalar edges form the path
\(0\to1\to2\to3\).
Ignoring any additional vertex that could lower them further, the resulting path heights are

$$
H_j=H_{0,0}+\frac{j\delta}{2\beta},
\qquad 0\le j\le3.
\tag{30}
$$

All three lowering steps are active for small \(\delta\). This path is stable under a sufficiently small contact-box perturbation with angular-offset costs smaller than its strict height gains. It demonstrates the missing feature: cap variables themselves can become descendants, so they are no longer unchanged roots of independent strip fibers.

A capacity-one rule at each scalar node does not eliminate such a chain. Its successive residues retain the full source at \(Z_0/t,Z_0/t^2,\ldots\), including any new zeros and poles involving earlier ancestors. Outside the present sector, regular pole families and boundary connectors must likewise be determined from that complete source before applying a local capacity formula.

Equations (5), (20), and (26) settle the stated complete overlapping-root sector for fixed \(r,n\). Extending them to the entire physical complement requires a compatible decomposition that includes endpoint connectors and moving cap descendants; no such decomposition is asserted here.
