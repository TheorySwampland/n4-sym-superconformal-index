# Radial level reduction of the mixed projector

Date: 2026-10-20. The outer equal-radius groups in each circle monomial of the completed mean current can be moved to a temperature-scale weighted staircase before any angular restriction is inserted. This is an exact deformation of the inherited current. All mixed interactions between distinct radial groups then have a total logarithmic cost $O(D^2)$, with no quadratic regulator logarithm or $D^2\log D$ loss. Only mixed contacts within one equal-radius group retain regulator powers. Consequently the actual mixed mean-sector estimate extends through $D\le\kappa N$ whenever the sum of the within-level mixed pair counts is $O(D)$, even if there are $\Theta(D^2)$ mixed contacts between different levels. The new deduction awaits independent review.

The initial completed current is [double-scalar-closed-mean-current.md](double-scalar-closed-mean-current.md). Its mixed physical estimate is [double-scalar-sparse-mixed-projector.md](double-scalar-sparse-mixed-projector.md), with the source input of [double-scalar-mixed-core-source.md](double-scalar-mixed-core-source.md). The weighted-distance device is the one used for the closed scalar block in [double-scalar-annular-signed-block.md](double-scalar-annular-signed-block.md); here it is applied directly to the outer circles of the actual completed mean representation.

## Deformation before phase selection

Retain $r=N-D$ original compact roots $\nu_i=e^{2\pi i\xi_i}$, $\sum_i\xi_i=0$, the exact original trace measure, and the physical source $F=e^{R_N}B_N$. Let $\delta_t,\delta_u\asymp N^{-2}$ be the positive exterior scalar radial logarithms. Use the guarded radii of the mixed-projector construction,

$$
b=e^{-\delta_{\min}/2},\qquad
R_j=e^{4(j+1)(\delta_t+\delta_u)},\qquad
R=e^H,\qquad H=h_0\beta,
\tag{1}
$$

with sufficiently small fixed $h_0$. The mean annulus is $1<|z|<R$. Expand the complete annular polynomial into full circle monomials, retaining its signed coefficients. Their normalized coefficient mass is at most $4^D$.

Fix one monomial. Let $n_0$ be the number of its inner-circle variables on $C_{Rb}$, and let $n_1,\ldots,n_\ell$ be the multiplicities of its occupied outer levels, in increasing radial order. Thus

$$
n_0+\sum_{j=1}^\ell n_j=D.
\tag{2}
$$

If $n_0=0$, the mean annulus contains no mean pole, and that monomial contributes zero to the completed mean residue. Hence assume $n_0\ge1$. Choose a fixed spare radial budget $a=c_0\beta$, with $c_0$ sufficiently small relative to $h_0$ and all physical source and nonzero nome-layer margins. Keep the inner group fixed, and move outer group $j$ to logarithmic radius

$$
x_j=H+\frac{a}{4D}
\left(n_0+2\sum_{1\le i<j}n_i+n_j\right),
\qquad x_0=H+\log b.
\tag{3}
$$

Assume $D\delta_{\max}\le c a$, which holds for $D\le\kappa N$ and large $N$ at fixed temperature. Every target outer radius stays above $R\max(|t|,|u|)$, and distinct target groups stay separated by more than all first-layer scalar radial logs. A simultaneous linear interpolation of their logarithmic radii preserves these inequalities. Equal-level variables remain on a common circle. No root–auxiliary or auxiliary-pair divisor is crossed. The full physical source remains in its original fixed annulus.

This deformation is performed with **full auxiliary circles**, before inserting a phase indicator or contact-graph restriction. The mean residue can be defined by the difference of the two closed mean boundary integrals, and the preceding pole exclusions hold on both boundaries. Ordinary contour deformation therefore gives an exact identity for the inherited completed current. No root variable or trace face moves.

The target radii may depend on the occupied multiplicities of the monomial. This is an equality of its periods, not an assertion that the resulting family is one new formal $P_D$ polynomial with common nodes. The signed coefficients and their total mass are unchanged.

After this exact deformation, one may partition the auxiliary phases and mean residue into the sectors of the mixed-projector construction. Those are components of the deformed representation of the same physical current. A sharp phase-restricted component of the original narrow circles is not asserted to be invariant under the radial motion; deforming such an open arc would require its radial side faces.

## Weighted mixed clearance

For $0\le i<j\le\ell$, define

$$
d_{ij}=n_i+2\sum_{i<h<j}n_h+n_j.
\tag{4}
$$

Equations (1) and (3) imply

$$
x_j-x_i\ge\frac{a\,d_{ij}}{4D}.
\tag{5}
$$

Subtracting any of the first-layer mixed radial shifts $\pm\delta_t,\pm\delta_u,\pm(\delta_t+\delta_u)$ leaves at least a fixed fraction of (5), after the regulator constant is sufficiently small. Thus every mixed first-layer pole between different groups has physical radial clearance at least

$$
c a\,d_{ij}/D.
\tag{6}
$$

All groups still lie in a sufficiently small common temperature-scale annulus. Nonzero nome layers retain the same fixed scaled normal margin as in the mixed physical source theorem. For the exact mixed multiplier

$$
v_b(d)e^{-\pi(b+b^{-1})y}
\Psi_b(y)\Psi_b(y+\kappa_t)\Psi_b(y+\kappa_u),
\tag{7}
$$

the first-layer part is consequently bounded, for a pair from levels $i,j$, by

$$
\exp(C/\beta^2)
\left(1+\frac{C\beta D}{a\,d_{ij}}\right)^3.
\tag{8}
$$

The exact vector multiplier and all remaining external physical factors are retained. Their allowed logarithmic cost is $O(D^2/\beta^2)$, as in the mixed-projector proof. Equation (8) does not discard a physical mixed wall; it estimates it on a pole-free contour obtained by the exact full-circle deformation.

The weighted product prevents a quadratic logarithm of the number of levels. Partition $1,\ldots,D$ into consecutive blocks of lengths $n_i$. If $u$ is in block $i$ and $v$ in block $j>i$, then $v-u\le d_{ij}$. Hence

$$
\sum_{i<j}n_i n_j\log\frac{D}{d_{ij}}
\le\sum_{u<v}\log\frac{D}{v-u}
\le CD^2.
\tag{9}
$$

The same upper bound applies to any subset of mixed pairs after harmless constant terms are included. Since $a\asymp\beta$, multiplying (8) over all interlevel mixed pairs costs at most

$$
\boxed{\exp(CD^2/\beta^2).}
\tag{10}
$$

In particular, neither the number of tangentially near-wall interlevel pairs nor the number of occupied radial groups introduces a regulator power.

## Equal-level remainder

Now restrict to a genuine mean sector on which every auxiliary is near one of the two light orientations $\pm1/3$ relative to that mean. Let $p_j,q_j$ be the positive and negative counts in radial group $j$, so $p_j+q_j=n_j$. Define

$$
E_{\rm eq}=\sum_{j=0}^\ell p_jq_j.
\tag{11}
$$

This is a conservative count of all within-level mixed pairs. It may be reduced to the actual tangential contact edges of the earlier mixed-projector definition; the bound below does not require that refinement.

For an equal-radius pair, its radial difference is zero. Its product and outgoing wall distances are therefore bounded below by $c\delta_{\min}$, exactly as in the mixed-projector note. Keeping the three first-layer factors together costs at most

$$
\left(C\beta/\delta_{\min}\right)^3
\tag{12}
$$

per such pair, in addition to its ordinary $\exp(C/\beta^2)$ allowance. The full mixed external factor on the deformed component thus obeys

$$
\boxed{
\exp(CD^2/\beta^2)
\left(C\beta/\delta_{\min}\right)^{3E_{\rm eq}}.
}
\tag{13}
$$

The raw two-orientation Cauchy reduction still exposes at most $2D$ original roots, retains rank at least $N-3D$, and leaves the original real affine trace intact. The shifted mass normals are in the same fixed strips because the added radial budget is a sufficiently small multiple of $\beta$. Outer raw denominators have the improved clearance (6) from the core; retaining the coarser bound of $2D$ regulator powers is already sufficient. The physical source and collective filter bounds are unchanged.

Consequently the genuine deformed mean-sector contribution $\widetilde{\mathcal I}_{D,\gamma}$ has

$$
\boxed{\begin{aligned}
\log\left|\frac{\widetilde{\mathcal I}_{D,\gamma}}{\mathcal M_N}\right|
\le{}&-\frac{cND}{\beta^2}
+\frac{CNDL_1^2}{\beta^2}
+\frac{CND}{\beta}+CND
+\frac{CD^2}{\beta^2}\\
&+CD\log(N/\beta)
+3E_{\rm eq}\log(C\beta/\delta_{\min}).
\end{aligned}}
\tag{14}
$$

The bound applies to a sum of deformed monomial-sector components with $E_{\rm eq}\le AD$: the complete normalized coefficient mass is still at most exponential in $D$, so their sum has the same allowance. For fixed $A$, the usual parameter order gives

$$
\left|\widetilde{\mathcal I}_{D,\gamma}/\mathcal M_N\right|
\le e^{-c'ND/\beta^2},\qquad D\le\kappa N.
\tag{15}
$$

A sufficient condition is bounded radial block multiplicity, $\max_jn_j\le B$, because

$$
E_{\rm eq}\le\frac14\sum_jn_j^2\le BD/4.
\tag{16}
$$

Thus dense cross-level phase contacts are already controlled by an exact deformation of the inherited current; they need no new square-capture estimate.

## Remaining current

The unresolved dense mixed interaction is concentrated in equal-radius groups of large multiplicity. The all-inner monomial is one such group, so this reduction does not eliminate the previously established actual-trace absolute obstruction. Its paired orientations still place the product wall and outgoing walls on opposite sides of the relevant local continuation. That is precisely where a grouped signed current or a completed merger construction is required.

The theorem concerns mean sectors with all $D$ auxiliaries in the two far light arcs. A general phase decomposition also has neutral slots and other far heavy arcs; their support and boundary currents must be retained separately. The radial deformation is an exact full-current operation, but the physical estimate (14) is only asserted on the stated sectors. No phase indicator was moved through a contour deformation, no constructed replacement cycle was substituted for an inherited one, and no original real trace constraint was altered.
