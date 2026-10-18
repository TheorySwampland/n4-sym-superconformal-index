# Inner contour for the inverse current

Date: 2026-10-18. The grouped inverse-root term in the deficit-two contour decomposition has an exact two-auxiliary representation that keeps the entire rank-$N-2$ core. A strictly smaller inverse rectangle excludes the children of the other auxiliary boundary. The compact light estimate then has the same fixed contour margins as the one-current construction. This does not estimate the separate pure inverse-chain correction, whose outgoing cubic pole can meet the physical core. The new argument awaits independent review.

The kernel and fixed-deficit normalization are those of [double-scalar-attached-current.md](double-scalar-attached-current.md). The compact estimate uses [double-scalar-one-current.md](double-scalar-one-current.md), including its stated extension to fixed negative cap masses. It concerns an already justified compact core contour, with its original trace and endpoint terms.

## Inverse-root term

Put $r=N-2$, retain roots $V=(v_1,\ldots,v_r)$, and write

$$
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\qquad c=\frac{1-tu}{(1-t)(1-u)}.
\tag{1}
$$

For two auxiliaries $x,y$, define

$$
\mathscr K(x,y;V)
=Q(x/y)\prod_{j=1}^rQ(x/v_j)Q(y/v_j).
\tag{2}
$$

Let $\Gamma_1$ be a positively oriented rectangle around the forward scalar phase. At generic scalar parameters and roots, define the grouped inverse-root term by

$$
J_-[F](V)
=\oint_{\Gamma_1}
\sum_{j=1}^r\sum_{q\in\{t,u\}}
\operatorname*{Res}_{y=v_j/q}
\left[\mathscr K(x,y;V)F(V,x,y)\frac{dy}{y}\right]
\frac{dx}{2\pi ix}.
\tag{3}
$$

Each inverse pole is counted once at generic parameters. At a scalar or root collision, (3) means its grouped continuation, including confluent residues. It does not mean evaluation of separate divergent residues.

## Strict inner rectangle

Use additive coordinates $v_j=e^{2\pi iw_j}$ relative to the core mean. Suppose

$$
|\operatorname{Re}w_j|\le L_0,
\qquad |\operatorname{Im}w_j|\le\epsilon_v,
\qquad
t=e^{2\pi i\Delta_t},\quad u=e^{2\pi i\Delta_u},
$$

$$
|\operatorname{Re}\Delta_q-\phi|\le\epsilon_\phi,
\qquad |\operatorname{Im}\Delta_q|\le\epsilon_s,
\qquad \phi\approx\frac13.
\tag{4}
$$

All additive rectangles below are viewed on the cylinder modulo one. Let $R_1$ have center $\phi$, half-width $L_1$, and height $h_1$. Let $R_-$ have center $-\phi$, half-width $L_-$, and height $h_-$. Sufficient strict inequalities are

$$
L_0+\epsilon_\phi<L_-,
\qquad \epsilon_v+\epsilon_s<h_-,
$$

$$
L_-+|3\phi-1|+\epsilon_\phi<L_1,
\qquad h_-+\epsilon_s<h_1.
\tag{5}
$$

Take $L_0<L_-<L_1$ small compared with the separation of the three phase arcs. Then $R_-$ contains all inverse-root poles $w_j-\Delta_q$. Moreover,

$$
\overline R_-\Subset\Delta_q+R_1
\quad(q=t,u).
\tag{6}
$$

The shift by $3\phi-1$ in (5) is necessary: the center $2\phi$ of $\Delta_q+R_1$ is close to $-\phi$, but is not equal to it at finite temperature.

Let $\Gamma_-\subset\mathbb C^*$ be the image of $\partial R_-$ under the exponential map, with positive orientation. For $x$ on $\Gamma_1$, the possible reference poles in $y$ are

$$
y=qv_j,\quad v_j/q,\quad qx,\quad x/q,
\qquad q=t,u.
\tag{7}
$$

The first family lies near the forward phase and is outside $R_-$. The second family is inside. The third family lies on the boundary of $\Delta_q+R_1$ and is outside $\overline R_-$ by (6). The last family lies near phase zero and is outside. These are all the poles of the rational kernel (2) in the inverse rectangle; the rectangle also avoids zero.

If $F$ is holomorphic on the filled inverse rectangle for each $x\in\Gamma_1$, the residue theorem therefore gives the exact identity

$$
\boxed{
J_-[F](V)
=\oint_{\Gamma_1}\oint_{\Gamma_-}
\mathscr K(x,y;V)F(V,x,y)
\frac{dy}{2\pi iy}\frac{dx}{2\pi ix}.
}
\tag{8}
$$

There is no additional minus sign and no factor $1/2$. The signs of individual inverse residues are already included in (3). The two auxiliaries have distinct assigned contours; they are not an unordered pair on one contour.

The right side is jointly holomorphic through $t=u$ and through root collisions whenever its strict contour gaps and source domain persist. Thus it defines precisely the required grouped continuation. In particular, no principal root is removed before applying a core estimate.

## Physical source and margin

At the double onset, the two-scalar regular source has a convergent representation

$$
F(Z)=e^{R_N(Z)}B_N(Z),\qquad
R_N(Z)=\sum_{m\ge1}\frac{g_m}{m}p_m(Z)p_{-m}(Z),
\tag{9}
$$

where $B_N$ may be the analytic central cutoff. The uniform exponential decay of $g_m$ gives a gauge annulus of width $a_0\beta$ for fixed positive angular ratios; see [double-scalar-functional.md](double-scalar-functional.md). This domain persists under sufficiently small inward or outward scalar regulators.

Choose

$$
h_1=\rho_1\beta,\qquad h_-=\rho_-\beta,
\qquad 0<\rho_-<\rho_1,
\tag{10}
$$

with both constants small enough that the full root-and-auxiliary configuration remains inside that source annulus. Take the scalar and root radial spreads smaller than the strict gaps in (5). Then (9) is holomorphic on the filled domains needed in (8). This checks the complete source, rather than only the rational scalar reference. No additional elliptic pole is hidden inside the inverse rectangle.

On the product boundary, every approaching scalar cross denominator has modulus at least $c\beta$. For a core–auxiliary pair, horizontal sides supply radial separation and vertical sides supply angular separation. For the auxiliary pair, (6) supplies the same radial or angular margin. Consequently

$$
\sup_{\Gamma_1\times\Gamma_-}
|\mathscr K(x,y;V)|
\le\exp\left[C(r+1)\left(1+\log\frac1\beta\right)\right]
\tag{11}
$$

on the physical compact core segment. This is an insertion estimate; it is not applied to the total variation of the retained core.

Moving the two auxiliaries radially by $O(\beta)$ changes their regular mixed source with the core by $O(r/\beta)$. The horizontal cap masses have a fixed positive or negative normal distance from the first pole level. Choose both cap heights below a fixed fraction of the angular-period margins; their next pole levels remain separated. The fixed negative-cap variant and vertical-side heavy estimate are exactly those stated in double-scalar-one-current.md. There are at most six light flavors.

## Compact signed estimate

Restore the original factor $c^{r+2}\mathscr Q_r(V)/r!$, the physical $SU(N)$ abelian division, and the exact Cardy scalar as in [squashed-light-interface.md](squashed-light-interface.md). Formula (8) keeps the principal rank-$r$ density signed. Relative to

$$
\mathcal M_N=\exp\left[(N^2-1)\mathcal F\right],
\qquad
\mathcal F=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau},
\tag{12}
$$

the compact inverse-current contribution obeys

$$
\begin{aligned}
\log\left|\frac{I_{J_-}^{\rm compact}}{\mathcal M_N}\right|
\le{}&-\frac{cN}{\beta^2}
+\frac{CNL_1^2}{\beta^2}
+\frac{CN}{\beta}
+CN\left(1+\log\frac1\beta\right)\\
&+\frac C{\beta^2}+C\log\frac N\beta.
\end{aligned}
\tag{13}
$$

The negative term is the forced angular separation of the two auxiliary arcs from the core. The tangential light-mass allowance $CNL_1^2/\beta^2$ is retained explicitly; it is not part of the smaller radial displacement cost. The term $C/\beta^2$ permits the interaction between the two external labels. Fixed factorial and coarea factors fit the final logarithmic allowance. The physical unordered two-label convention differs from (8) by the fixed factor $2!$, not by a growing-rank factor.

First choose $L_1$ small, then the fixed temperature small, and finally take rank large. The right side of (13) is at most $-c'N/\beta^2$. Its constants are independent of the two scalar regulator gaps. An analytic central cutoff can be removed on this compact configuration using the leakage estimate of [double-scalar-analytic-localization.md](double-scalar-analytic-localization.md); all cross denominators have the margins just established.

This conclusion has the same compact-contour hypothesis as the one-current estimate. It does not deform the full closed central integral onto that contour.

## Inverse-chain distinction

The pure inverse three-chain correction is not covered by (8). Its support is $\{v,v/t,v/t^2\}$ or its $u$ analogue. After balanced fusion it has an outgoing pole when an additional core member reaches $v/t^3$ or $v/u^3$. On the exact physical diagonal,

$$
\frac{i(3d-1)}\sigma=-\sqrt v+i
\tag{14}
$$

in the notation of double-scalar-geometry.md. This displacement is tangent to the physical Gaussian line. It can lie inside the compact root interval, so cancellation at the original root does not give a fixed normal margin there. Its inherited contour indentation, an outgoing-merger term, or a signed boundary-value estimate must be retained separately.

Likewise, an individual confluent inverse-root residue is not justified by evaluating a fused diagonal weight. The elementary local model

$$
\operatorname*{Res}_{\epsilon=0}
\frac{x^2}{\epsilon^2(\epsilon-x)^2}\,d\epsilon
=\frac2x
\tag{15}
$$

shows how differentiating a canceled double pole can leave a simple core–marked pole. The contour identity (8) preserves the complete root and color sum and avoids that termwise step. It does not assert a bound for the separate residues in (3).
