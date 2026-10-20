# Gluing the strip endpoint to its cap neighbor

Date: 2026-10-20. The endpoint connector at phase \(1\) can be removed by combining the actual strip sector with its adjacent short-cap sectors, while allowing the capturing cap roots to cross phase \(3\). This gives a complete fixed-width angular sector with an exact finite-rank residue expansion and a signed exponential gap. It retains all moved-core sources, the full projected Jacobian, and every internal face.

The improvement over [the overlapping-root sector](finite-beta-overlapping-cap-root-sector.md) is that neither the capturing roots nor their notches stop before the strip endpoint. The new sector includes cap-count changes among the child variables. No general fusion-forest theorem or estimate of the entire many-outlier complement is asserted.

## Enlarged sector

Use the physical parameters, complete pair kernel, and frozen midpoint core of the linked overlapping-root result. In particular,

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\pi}{5},\qquad
b=\frac{\beta}{\gamma},\qquad a=-\frac b4,
$$
$$
p=e^{-\beta-i\gamma},\qquad
t=e^{-\delta+2i\gamma},\qquad
v=p e^{4i\gamma+\delta/2},\qquad
\delta=\frac{\beta}{N^2},\qquad C=C_0N^4,
\tag{1}
$$
$$
W_\delta(x)=
\frac{\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)
\Gamma_e(vx;p,p)^2\Gamma_e(v/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)}.
\tag{2}
$$

Fix \(r\ge1\) labeled capturing caps and \(n\ge0\) labeled free children. There are \(K=N-r-n\) frozen triangular midpoint core vertices. The new parameter domain is

$$
\boxed{
\boldsymbol\Theta\in I^r,\qquad
\boldsymbol\vartheta\in J_+^n,\qquad
I=\left[\frac{59}{20}\gamma,\frac{61}{20}\gamma\right],
\qquad
J_+=\left[-\gamma,\frac{11}{10}\gamma\right].
}
\tag{3}
$$

Thus a child may lie either on the entire strip
\(J=[-\gamma,\gamma]\) or on its adjacent cap arc
\(D=[\gamma,11\gamma/10]\).
The original child profile is

$$
h_+(\theta)=
\begin{cases}
b\theta,&-\gamma\le\theta\le\gamma,\\
\displaystyle\frac{\beta(5-\theta/\gamma)}4,
&\gamma\le\theta\le11\gamma/10.
\end{cases}
\tag{4}
$$

For a capturing cap put

$$
h_\alpha=\frac{\beta(5-\Theta_\alpha/\gamma)}4,\qquad
Z_\alpha=e^{h_\alpha+i\Theta_\alpha},\qquad
\varphi_\alpha=\Theta_\alpha-2\gamma.
\tag{5}
$$

The numerical ranges used below are

$$
\frac{39}{80}\beta\le h_\alpha\le\frac{41}{80}\beta,\qquad
\frac{19}{20}\gamma\le\varphi_\alpha\le\frac{21}{20}\gamma.
\tag{6}
$$

The roots therefore cross \(3\gamma\), and their scalar resonance centers cross the child corner \(\gamma\).

## Actual graph on the enlarged domain

For sufficiently large \(N\), all capturing caps remain unchanged and every free child has actual corrected height

$$
\boxed{
U_+(\theta;\boldsymbol\Theta)=
\min\left\{
h_+(\theta),\
\min_\alpha
\left[h_\alpha+\frac\delta2+C|\theta-\varphi_\alpha|\right]
\right\}.
}
\tag{7}
$$

Every frozen-core height is given by the same formula with its original strip value in place of \(h_+\). This is again a statement about the complete shortest-path graph.

Only the new range checks are needed to extend the previous graph argument. The original profile \(h_+\) is Lipschitz with constant \(b\), satisfies \(h_+(\theta)\le b\theta\), and has no lowering edge within its own product. At a negative phase step \(1\), its target height minus source height is at most \(-7\beta/8\); at step \(2\), it is at most \(-15\beta/8\). Step \(3\) is separated from the angular range, whose width is only \(21\gamma/10\). The Lipschitz bound and \(C\gg b\) control the adjacent offset regions.

Cap-to-cap differences have magnitude at most \(\gamma/10\), and child-to-cap differences belong to \([37\gamma/20,81\gamma/20]\). These directions stay far from every selected negative phase. A cap-to-child \(tp\) edge is centered outside \(J_+\) by at least \(17\gamma/20\). The \(vp\) edge is dominated by the scalar edge. For the remaining \(v\) edge, centered at \(\psi_\alpha=\Theta_\alpha-3\gamma\), one has

$$
h_\alpha+\frac{\beta-\delta/2}{2}-b\psi_\alpha
\ge\frac{15}{16}\beta-\frac\delta4>0.
\tag{8}
$$

Since \(h_+\le b\theta\) and \(C\ge b\), this inequality rules out a \(v\) improvement at every child or core target.

A lowered child has height at least \(39\beta/80\), and its angle lies within \(41\beta/(80C)\) of some \(\varphi_\alpha\). For large \(C\), all such angles belong to \([9\gamma/10,11\gamma/10]\). They cannot propagate a further lowering step. In the \(tp\) direction,

$$
U_+(\theta)+\frac{\beta+\delta}{2}-b(\theta-\gamma)
\ge\frac{71}{80}\beta;
\tag{9}
$$

in the scalar direction,

$$
U_+(\theta)+\frac\delta2-b(\theta-2\gamma)
\ge\frac{111}{80}\beta.
\tag{10}
$$

Their \(v\) target center lies outside \(J_+\) by at least \(9\gamma/10\), and \(vp\) is again dominated. These bounds, together with feasibility of the original \(h_+\) profile, show that (7) obeys every directed edge inequality. Since it is itself a minimum of available empty and direct scalar paths, it equals the full shortest-path envelope.

Every moved frozen-core point is within \(41\beta/(80C)\) of a scalar center. The core spacing is at least \(\gamma/K\), so one root can be assigned at most one moved core for large \(N\). Assign a core to a minimizing root when several cones overlap. There are at most \(r\) moved core vertices in total.

## Endpoint face identity

For fixed roots define the actual full child path

$$
\mathsf P_+:
\theta\longmapsto e^{U_+(\theta)+i\theta},
\qquad
\mathsf S_+:
\theta\longmapsto e^{h_+(\theta)+i\theta},
\qquad \theta\in J_+.
\tag{11}
$$

Their two outer endpoints agree. At the right endpoint \(11\gamma/10\), every scalar center is at least \(\gamma/20\) away, so the angular cost is larger than the full height span for large \(C\). The left endpoint is also unchanged.

Split both paths at \(\theta=\gamma\):

$$
\mathsf P_+=\mathsf P_J+\mathsf P_D,\qquad
\mathsf S_+=\mathsf S_J+\mathsf S_D.
\tag{12}
$$

Let \(\mathsf V\) run radially from the original corner \(p^{-1}\) to the actual corner
\(q=e^{U_+(\gamma)+i\gamma}\).
The two closed difference chains are

$$
\mathsf L_J=\mathsf P_J-\mathsf S_J-\mathsf V,\qquad
\mathsf L_D=\mathsf P_D-\mathsf S_D+\mathsf V.
\tag{13}
$$

Hence

$$
\boxed{
\mathsf L_J+\mathsf L_D
=\mathsf P_+-\mathsf S_+.
}
\tag{14}
$$

The signs are fixed by their endpoints: the strip path ends at \(q\), while the adjacent cap path starts there.

There is a necessary qualification to a separate use of the two chains in (13). When \(\Theta_\alpha=3\gamma\), the auxiliary connector \(\mathsf V\) passes through the scalar pole \(Z_\alpha/t\). One must not pair that connector separately with the meromorphic source and then subtract two undefined integrals. Use the same small pole-avoiding replacement for \(\mathsf V\) in both chains, or cancel the connector as a chain before pairing. The sum (14) is independent of this auxiliary choice. Its actual and reference paths are pole-free throughout the root interval, including \(\Theta_\alpha=3\gamma\).

As the root crosses \(3\gamma\), the scalar residue moves from the strip-side difference to the cap-side difference. It remains present once in the closed full difference (14). Treating the strip-side formula alone as unchanged across the wall would lose this residue.

For \(n\) children the physical domain decomposition is the exact labeled identity

$$
\boxed{
\mathsf P_+^{\,n}
=\sum_{A\subseteq[n]}
\mathsf P_J^{[n]\setminus A}\times\mathsf P_D^{A}.
}
\tag{15}
$$

Each summand has \(r+|A|\) variables on a cap. On a common face \(\vartheta_j=\gamma\), the two adjacent summands use the same actual point and source, with opposite induced boundary orientations. Their connector faces cancel before a meromorphic estimate is taken. Multiple simultaneous corner faces obey the same product-chain identity. No term is removed merely because its angular support is narrow.

## Full source and determinant

The roots stay unchanged and the core envelope depends only on the root angles. For every moved core \(c\), select a minimizing root \(\alpha(c)\) and define

$$
\Xi(\boldsymbol\Theta)=
\prod_{c\ \mathrm{moved}}
\frac{C\,\operatorname{sgn}(\theta_c-\varphi_{\alpha(c)})+i}{b+i}.
\tag{16}
$$

The exact active-forest determinant therefore converts the complete projected sector into

$$
\boxed{
\mathcal I_{r,n}^{+}
=
\int_{I^r}
\Xi(\boldsymbol\Theta)
\prod_{\alpha=1}^r
\frac{(a+i)\,d\Theta_\alpha}{2\pi i}
\int_{\mathsf P_+^{\,n}}
\mathcal H(\boldsymbol\Theta;\mathbf z)
\prod_{j=1}^n\frac{dz_j}{2\pi i z_j},
}
\tag{17}
$$

where

$$
\mathcal H=
\frac{\mathcal W_N(\mathbf Z,\mathbf z,\mathbf w^{\,\mathrm{actual}})}
{\mathcal W_K(\mathbf w^{\,\mathrm{original}})},
\qquad
\mathcal W_\ell(\mathbf q)=\prod_{i<j}W_\delta(q_i/q_j).
\tag{18}
$$

Both the numerator and \(\Xi\) retain all moved-core dependence on every root angle. They are independent of the choice of strip/cap subinterval for a child. Thus (15) is valid after multiplication by the entire root/core form in (17), not merely for a simplified child measure. The change of the original tangent from \(b+i\) to \(a+i\) at the corner is already included in \(d\log z\) on the reference path.

## Common pole domain and finite residue sum

The swept region between \(\mathsf P_+\) and \(\mathsf S_+\) adds points only near phases \(19/20\) through \(21/20\), with heights at least \(39\beta/80\). For a pair between such a point and an original point of \(\mathsf S_+\), a forward selected pole would require the latter phase to be larger by \(1\), \(2\), or \(3\), outside \(J_+\). A reversed selected pole that has a phase in \(J_+\) has a strip target near \(0\) or \(-1\), whose height is smaller than the added point's height. Its radial pole equation requires the opposite inequality.

Two added points have a small phase difference and radial span less than \(41\beta/80+O(C^{-1})\); this excludes every non-scalar family, while the scalar phases are separated from their difference. Original reference-point pairs are pole-free by the range check preceding (8). For a root and an added point, the only enclosed pole is the root's simple scalar divisor. Higher \(t\) layers and the \(v\) family have radial distances at least \(\beta+\delta\) and \(\beta-\delta/2\), respectively. The remaining bases lie beyond the full height span.

Thus, after jointly clearing
\(\prod_{j,\alpha}(1-tz_j/Z_\alpha)\),
the complete free-child source is holomorphic on a common product neighborhood of the reference paths and all swept regions. This verifies the common-source hypothesis of [fusion capacity](finite-beta-fusion-capacity.md) on the enlarged domain; no collar is inferred from the capacity formula itself.

Every node

$$
\zeta_\alpha=Z_\alpha/t
\tag{19}
$$

lies inside the closed difference \(\mathsf P_+-\mathsf S_+\), with clockwise winding one. At its phase \(x=\Theta_\alpha/\gamma-2\), the original height minus the root height equals

$$
\frac{h_+(\gamma x)-h_\alpha}{\beta}
=
\begin{cases}
(5x-3)/4,&19/20\le x\le1,\\
1/2,&1\le x\le21/20.
\end{cases}
\tag{20}
$$

This is at least \(7/16\), while the corrected tip is at or below \(h_\alpha+\delta/2\). Hence the node stays strictly between the corrected and original paths even while it crosses the internal corner.

For \(E\subseteq[n]\) and an injection \(\phi:E\hookrightarrow[r]\), let

$$
\mathscr R_\phi\mathcal H
=
\left.
\left[\prod_{j\in E}(1-tz_j/Z_{\phi(j)})\right]\mathcal H
\right|_{z_j=\zeta_{\phi(j)},\ j\in E}.
\tag{21}
$$

Each clockwise simple residue is the pole-cleared evaluation in (21). The exact endpoint-glued expansion is

$$
\boxed{
\int_{\mathsf P_+^{\,n}}
\mathcal H\prod_j\frac{dz_j}{2\pi i z_j}
=
\sum_{E\subseteq[n]}
\ \sum_{\phi:E\hookrightarrow[r]}
\int_{\mathsf S_+^{[n]\setminus E}}
\mathscr R_\phi\mathcal H
\prod_{j\notin E}\frac{dz_j}{2\pi i z_j}.
}
\tag{22}
$$

The identities (15), (17), and (22) describe the same sum of neighboring physical sectors. Assignments with two children at one simple node vanish, while assignments to distinct roots retain all cross interactions.

For coincident roots, use the complete root/fusion block already derived in the overlapping-root result:

$$
\mathcal B_{ef}(\xi)
=W_\delta(\xi)^{1+ef}W_\delta(\xi/t)^eW_\delta(t\xi)^f,
\qquad e,f\in\{0,1\}.
\tag{23}
$$

Its vanishing orders at \(\xi=1\) are \(2,1,1,2\), so the individual injection terms extend without an inverse root-separation factor. The present root interval has the same width \(\gamma/10\) as that argument. Formula (22) can therefore be proved for distinct roots and continued across root collisions before integration.

## Uniform signed bound

Let

$$
F(z)=\prod_{k=0}^{K-1}W_\delta(z/w_k),\qquad
c_+=
\min_{59/20\le T\le61/20}
\mathfrak c_{\mathrm{profile}}(\gamma T)>0,
\tag{24}
$$

where \(\mathfrak c_{\mathrm{profile}}\) is the complete triangular spectator-potential cost. Every unfused reference child is on the original strip or original short cap. Its potential is at most \(B=3\beta\).

For a selected root, its fused child has height \(h_\alpha+\delta\), below the original profile by (20). If no core is assigned to that root, the outlier-only two-vertex case of [the component-potential inequality](finite-beta-two-cap-component-potential.md) applies at the exact phase difference \(2\). This includes a fused child whose angle lies just inside the cap.

If a core is assigned to the root, its phase lies within \(O(C^{-1})\) of \(\varphi_\alpha\), its height lies between the scalar lower envelope and its original height, and it belongs to the strip. Centering the root and possible fused child at that core phase changes angles and original heights by \(O(C^{-1})\). This remains true when the fused child is just to the cap side of the corner, because the original profile is Lipschitz there. The one-core independent-height inequality consequently applies with error \(O(\delta+C^{-1})\).

There is at most one fused child and one assigned moved core per root. With a moved core but no fused child, use an unchanged strip point at the core phase in the component estimate. With no core, use the two-vertex estimate when a child is present and the original cap cost when it is absent. Summing all groups gives, in every term of (22),

$$
\Delta_\phi
\le
-\frac34\sum_{\alpha=1}^r
\mathfrak c_{\mathrm{profile}}(\Theta_\alpha)
+O_{r,n}(\delta+C^{-1})
\le-\frac34r c_++O_{r,n}(\delta+C^{-1}).
\tag{25}
$$

The finite-rank spectator comparison from [the physical two-outlier bound](finite-beta-two-outlier-contact-gap.md) now applies to a fixed number of exceptional points. The new short-cap reference points have no spectator pole by the common-domain check above, so their truncated-logarithm comparison has the same \(O(\log N)\) error. Fused/core coincidences retain their vector zeros, the root blocks (23) are bounded, and all remaining finite pair factors and \(\Xi\) have polynomial bounds. The regulator error is \(O(K\delta|\log\delta|)=o(1)\).

It follows that, for every fixed \(r,n\) and every \(0<g<3c_+/4\), there is an exponent \(A_{r,n}\) such that

$$
\boxed{
|\mathcal I_{r,n}^{+}|
\le
N^{A_{r,n}}e^{-grK}|F(1)|^{r+n}
}
\tag{26}
$$

for sufficiently large \(N\). Absolute values are taken only after gluing the endpoint faces and performing (22), with the root blocks (23) intact. Equation (26) does not bound the variation of the original physical current, nor does it imply the same bound for each adjacent cap-count sector separately.

## Remaining scope

The phase-\(3\) endpoint wall is now included in a fixed-width domain, with its entire family of neighboring child cap-count sectors. No \(O(C^{-1})\) wall is discarded. The outer endpoints of \(J_+\) remain uncorrected, so no unresolved connector appears there within this domain.

The root interval \(I\) is closed and independent of \(N\). Its endpoint configurations are retained, and the pointwise child-current identity remains valid there. No root contour is deformed in obtaining (17) or (22). The root boundary faces remain the boundary faces of this restricted physical sector; none is omitted or asserted to cancel against a sector outside \(I^r\).

The proof uses the fact that capturing caps are unchanged and no lowered child can become a further lowering parent. The moving-cap chain exhibited in the overlapping-root note does not satisfy this property. Its successive source divisors and faces are not controlled by (22). Nor does the present argument glue every other cap boundary in the full angle torus. Extending the estimate to the entire fixed-number complement still requires such a global current organization; the local capacity or source-norm formula alone does not supply it.
