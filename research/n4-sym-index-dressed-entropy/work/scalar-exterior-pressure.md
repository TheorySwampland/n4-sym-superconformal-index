# Exterior scalar pressure and string deficit

Date: 2026-10-18. The global open-string identity in [scalar-chain-continuation.md](scalar-chain-continuation.md) permits the physical cover to be applied after continuation. Its singleton principal block is the same scalar Cauchy core as in scalar-border.md. Clearing the first light pole also permits a small negative first decay and small complex displacements of the external masses. The resulting estimates preserve a loss linear in rank times the string deficit. A bounded deficit, in turn, permits a fixed exterior scalar annulus. These new deductions await independent review.

The two estimates proved here are the exterior inputs needed for the finite-deficit contour split in [scalar-filter-contour.md](scalar-filter-contour.md). This note does not perform the final filtered coefficient extraction or compare distinct scalar roots.

## Parameter and conclusion

Fix a sufficiently small temperature and the scalar-onset branch of scalar-onset.md. The independent transverse logarithmic radii are denoted by $b_\perp=(b_2,b_3,b_p)$. They may vary in a sufficiently small compact neighborhood of $(\beta,\beta,\beta)$. The balanced decay is $b_q=b_1+b_2+b_3-b_p$.

The formal phase maximum extends analytically to a fixed small interval of negative first decay. Write

$$
P(-\tau,b_\perp)
=P_0(b_\perp)+a_0(b_\perp)\tau+O_\beta(\tau^2),
\qquad 0\le\tau\le\tau_0,
\tag{1}
$$

where $a_0$ is the first scalar component of the onset core. The remainder is uniform on the stated compact set. The two dominant conjugate phase boxes remain separated, their phase Hessians remain negative definite, and their first scalar phases stay in fixed neighborhoods of $\pm2\pi/3$.

Let $\mathcal T_{N,D}(t,z,w,p)$ be the sum of the partition terms of deficit $D=N-k$ in scalar-chain-continuation (4), including $t^{-N(N-1)/2}$ and the abelian inverse that converts the result to $SU(N)$. Thus, wherever the full exterior formula is valid,

$$
I_N^{\rm ac}=\sum_{D=0}^{N-1}\mathcal T_{N,D}.
\tag{2}
$$

Absolute sums below can also be taken over the individual partition integrals, before summing terms of the same deficit.

There are a fixed $c>0$, $\gamma_\beta>0$, and $B_\beta(c)<\infty$ such that, on $|t|=e^{c/N}$ and the fixed transverse radius torus, for all sufficiently large $N$,

$$
\boxed{
\sup|I_N^{\rm ac}|
\le\exp\!\left[(N^2-1)P(-c/N,b_\perp)+B_\beta(c)N\right],
}
\tag{3}
$$

and, for every integer $1\le H\le N$,

$$
\boxed{
\sup\sum_{D\ge H}|\mathcal T_{N,D}|
\le\exp\!\left[(N^2-1)P(-c/N,b_\perp)
+B_\beta(c)N-\gamma_\beta NH\right].
}
\tag{4}
$$

For each fixed $H$, every term with $D<H$ is holomorphic on a common fixed annulus $1<|t|<e^{\tau_H}$. For every fixed $0<\tau<\tau_H$,

$$
\boxed{
\sup_{|t|=e^\tau}
\sum_{D<H}|\mathcal T_{N,D}|
\le\exp\!\left[(N^2-1)P(-\tau,b_\perp)
+B_{\beta,H}(\tau)N\right],
}
\tag{5}
$$

with $B_{\beta,H}(\tau)<\infty$ independent of $N$. The constants in (3)–(5) need not remain bounded when $c$ or $\tau$ tends to zero. The order of limits is fixed parameters first, then rank. In particular (3) retains the required linear-rank correction:

$$
\log\sup|I_N^{\rm ac}|
\le(N^2-1)P_0+c\,a_0N+B_\beta(c)N+O_\beta(1).
\tag{6}
$$

## Analytic domain

Choose $\rho<1$ so that, throughout the transverse compact set,

$$
|z|,|w|,|p|,|zw/p|\le\rho.
\tag{7}
$$

The explicit scalar-regular letter has the form $a_m=(1-t^m)h_m/m$. On $|t|\le R$ with $\rho R<1$,

$$
|h_m(t)|\le C_{\rho,R}(\rho R)^m,
\qquad |a_m(t)|\le\frac{C_{\rho,R}}m(\rho R^2)^m.
\tag{8}
$$

If a partition has $D<H$, every string has length at most $H$. The more conservative bound $H+1$ is also sufficient. Its power-sum product on the center torus is bounded by $N^2R^{Hm}$. Thus the regular source converges normally whenever

$$
\rho R^{H+2}<1.
\tag{9}
$$

All weighted Cauchy denominators are nonzero on the center torus when $|t|>1$. Each fixed-deficit integral is therefore holomorphic throughout the annulus in (9), independently of rank. This is an assertion about the actual closed integrals in the global string formula. No restricted physical-cover cell is being continued.

For the full sum at $R=e^{c/N}$, choose $c$ sufficiently small that $\rho e^{2c}<1$. Then the source annulus required by every composition, including strings of length $N$, is valid for all large ranks. The abelian inverse is

$$
I_{U(1)}^{-1}=(1-t)\exp\!\left(-\sum_m a_m(t)\right).
\tag{10}
$$

It is bounded on these exterior tori, uniformly in rank. Near the two dominant scalar phases it is also bounded away from zero. Its inclusion costs a fixed constant in upper estimates.

## Cleared compact estimate beyond zero decay

The compact input needed here is a small extension of the already scalar-cleared estimate of scalar-border.md, not of the uncleared light-flavor theorem. For one first-scalar light argument $y$, the exact clearing factor is

$$
Q_{\rm phys}(y)=1-e^{2\pi s y}.
\tag{11}
$$

The product $Q_{\rm phys}(y)\Psi_b(y)$ is holomorphic at the first pole because $y\Psi_b(y)$ is holomorphic and $Q_{\rm phys}(y)/y$ is bounded. The remaining pole layers have a fixed separation after the same finite Geronimus factor used in scalar-border.md. These are precisely the facts that made its constants uniform as the first positive decay approached zero.

They also allow a small neighborhood across zero. Enlarge the compact mass parameter set by a fixed sufficiently small amount. The first pole remains canceled identically by (11). Every remaining pole is separated from the actual segment, fixed Gaussian box, and endpoint rectangles by the old margin minus the chosen enlargement. The finite pole-clearing product can be chosen once for this enlarged set, increasing its fixed degree if necessary. Its coefficients, the holomorphic cleared remainder, and their fixed derivatives remain uniformly bounded there. The usual quadratic asymptotic bounds on the actual line remain uniform on this compact mass set.

The low-FI row estimate, the high-FI endpoint estimate, and the finite determinant comparison used in scalar-border.md depend on these analytic bounds and pole separations. After the cancellation (11), they use no positivity of the first decay. Repeating those same inequalities on the enlarged compact set therefore gives the same compact source estimate for a small negative first decay and for small complex displacements of external physical coordinates. All physical endpoint pieces and the exact trace projection remain present.

This extension does not estimate an oscillatory integral by pulling a pointwise multiplier through it. The exact shifted light weights enter the finite row and determinant theorem. Nor does it infer analyticity on the Gaussian box from a smaller physical Fourier annulus. The finite pole clearing is carried out on the full box and both endpoint rectangles.

The central zero-external compact integral needs no light cancellation: its real chiral brackets remain uniformly near $1/3$, away from every pole. Its exact modular source and grouped normalization are holomorphic for the same small negative first decay. The source-amplitude proof, including its good period circle and continuation of the difference from one, consequently applies there with the same fixed real bracket margins. The chemical potential $\Delta_1$ is held fixed on that circle. Thus its normalization is still the exact formal scalar $e^{(N^2-1)\mathcal F}$; no free $O(N^2)$ error has been added.

Choose $\tau_0$ small enough that $\tau_0/\beta$ lies in this enlarged mass compact set. For complex external displacements use the same enlargement. In the $c/N$ regime it is enough to require $c/\beta$ small. In the fixed-deficit regime it is enough to require $H\tau/\beta$ small.

## Singleton core and original mixed action

For a partition term write $r=m_1$ for the number of singletons, $j$ for the number of nontrivial strings, and $L$ for their total number of members. Then

$$
D=N-r-j,
\qquad j\le D,\qquad L=D+j\le2D.
\tag{12}
$$

Use a physical clump cover after the global formula. Every nontrivial string member is treated as external, including members whose real angle happens to lie near the clump. If $h_s$ singleton variables are external, the initial singleton core has size $n=r-h_s$. The full external particle count is $h=L+h_s$, while the weighted determinant has only $h_c=j+h_s$ external centers. Its principal singleton block is the ordinary scalar Cauchy block. The border expansion and principal-intersection identity retain a principal core of rank at least $N-4D-3h_s$.

The exact partition measure is $1/(r!\prod_{\ell\ge2}m_\ell!)$. Selecting the $h_s$ external singleton labels changes the singleton factor to $1/(n!h_s!)$. The remaining core has exactly its ordinary Weyl normalization. Marked singleton coordinates have the coarea factor of scalar-chain-continuation (16); there is no coarea in dependent string-member coordinates. The common center circle factors out because the integrand depends only on ratios. These facts leave only polynomial label and measure costs per external center or marked coordinate.

All regular source pairs are retained. The exact product identity in scalar-chain-continuation expresses the weighted determinant as the physical scalar pair factors between different strings together with its explicit within-string residue factors. In the border form this same information is retained algebraically by the determinant and $e^{R_N}$. In particular the original pair baseline is kept for all $N(N-1)/2$ pairs, including pairs inside strings. Removing a principal core does not discard an $O(Nh/\beta^2)$ baseline.

For real external coordinates the scalar-onset mixed-action estimate, with the enlarged cleared parameter set just described, has the same form

$$
\begin{aligned}
\log|\text{conditional density}|-(N^2-1)\operatorname{Re}\mathcal F
\le{}&-c_0\frac{NQ}{\beta^2}
+A\frac{Nf\Gamma^2}{\beta^2}
+B\frac{h^2}{\beta^2}
+C\frac{Nh}{\beta}\\
&+C_c h_c\log(N+1)+C h_c\log(h_c+1).
\end{aligned}
\tag{13}
$$

Here $Q$ is the sum of squared real external displacements from the clump center, $f$ is the retained light-flavor count, and $\Gamma$ is the fixed light-wall width. For a fixed exterior radius, $C_c$ in the determinant term is replaced by a finite $C_\tau$. The ordinary physical cover parameters are chosen in the same order as in scalar-onset.md. The new constants are uniform on the enlarged compact mass set.

To justify using $h=L+h_s$ in (13), first apply the old conditional core argument to the singleton core and all external string members. It is pointwise in the external positions and does not require those positions to be independent integration variables. String members lying near the core create no light or heavy wall; they are the same central analytic insertions as the marked near-core coordinates in scalar-onset.md. Their number is at most $2D$, and their lower-order cost is included in $Nh/\beta+h^2/\beta^2$. The forced string separation below pays for these extra near-core members.

The marked-core identity is unchanged. If $S_X$ and $Q_X$ are the sum and sum of squares of the marked real singleton coordinates, the enlarged external sums satisfy $U'-isT'=U$. The added term $NQ_X$ has favorable real coefficient. The affine heavy correction is bounded by $Ch^2/\beta^2$. Thus (13) retains the original $Q$ and has no unaccounted $Nh/\beta^2$ term.

## Complex displacement

Write a string member's additive external coordinate as $a_e+i y_e$, with $a_e$ its real phase displacement from the core center. At $|t|=e^{c/N}$,

$$
|y_e|=\frac{c j_e}{2\pi N},\qquad
\sum_e|y_e|
=\frac{c}{4\pi N}\sum_a\ell_a(\ell_a-1)
\le\frac{cD}{4\pi}.
\tag{14}
$$

The last inequality uses $\ell_a\le N$ and $\sum_a(\ell_a-1)=D$. At fixed deficit $D<H$ and $|t|=e^\tau$, instead

$$
\sum_e|y_e|
\le C\tau H^2.
\tag{15}
$$

The original mixed quadratic action is a fixed coefficient of order $\beta^{-2}$ times $NQ-U^2$. Replacing real coordinates by $a_e+i y_e$ changes it by at most

$$
\frac C{\beta^2}
\left[N\sum_e(|y_e|+y_e^2)
+\left(\sum_e|y_e|\right)^2
+h\sum_e|y_e|\right]
\le\frac{CN}{\beta^2}\sum_e|y_e|,
\tag{16}
$$

after reducing the fixed displacement margin. The exact heavy correction is a polynomial on each retained bracket chart and has the same derivative bound. Light-wall arguments are kept in their exact cleared weights rather than differentiated across a bracket discontinuity. The compact row estimate from the preceding section applies to their complex shifted masses.

Consequently the additional leading-action cost in the shrinking exterior layer is at most $CcND/\beta^2$. At bounded deficit on a fixed exterior circle it is at most $C_\beta\tau H^2N$. All other source and reference changes remain in the lower-order terms of (13), with uniform constants. This proves the needed complex-mass extension while preserving cancellation in the core integral.

## Deficit suppression

In either dominant chemical phase box, adjacent real members of a string are separated by a fixed positive angle. Scalar-chain-continuation (17) gives

$$
Q_{\rm string}\ge c_*D.
\tag{17}
$$

The ordinary external singleton geometry gives $Q_{\rm singleton}\ge c d_0^2h_s$, where $d_0$ is the fixed physical cover width. Light singleton flavors also have a fixed distance from the clump center. Thus a fixed part of $Q$ controls their number, while the string light-flavor count is at most $6D$. Split the negative term in (13) among these three uses of $Q$.

Choose the cover and light widths as in scalar-onset.md, with $\Gamma$ small enough to absorb the string light-flavor term using (17). Choose the sparse fraction small enough to absorb $h^2/\beta^2$, and then $\beta$ small enough to absorb $Nh/\beta$. Finally choose $c>0$ small enough to absorb the extra $CcND/\beta^2$ in (16), retaining a fixed fraction of (17). In a dense physical cell, (17) also forces $D=O(\kappa N)$, and the singleton core remains of size $N-O(\kappa N)$ as required by the compact theorem.

After these choices, every sparse partition-cell integral is bounded by the original formal scalar times

$$
\exp\!\left[-\gamma_1ND-\gamma_2Nh_s
+C_c(D+h_s)\log(N+1)\right],
\tag{18}
$$

with fixed positive $\gamma_1,\gamma_2$. The partition multiplicity count at deficit $D$ is at most $e^{O(D\log(D+1))}$, and the border and label sums have already been included in (18). For sufficiently large rank their logarithmic factors are absorbed by half of the two linear-rank gaps. Summing the external singleton counts and all deficits $D\ge H$ therefore preserves a factor $e^{-\gamma_\beta NH}$.

Diffuse configurations have a fixed $N^2$ gap. For them, use the actual weighted determinant bound directly, which costs $e^{O_c(N\log N)}$, and the uniform regular-source radial comparison in scalar-chain-continuation (23), which costs $e^{C_\beta cN}$. The real string configuration is an ordinary empirical gauge distribution, so the same scalar-regular diffuse Fourier gap applies. Since $D\le N$, a fixed part of its $N^2$ gap supplies $e^{-\gamma_\beta ND}$, and the remainder absorbs all determinant, partition, and cover costs.

Outside the two dominant chemical phase boxes the scalar-regular phase-exterior gap is also fixed on the $N^2$ scale, for every real empirical gauge distribution. The same determinant and radial comparison apply there. This proves the corresponding deficit estimate on the whole four-phase torus, including overlap with the local boxes. No exact formal phase value is inferred from a bound on the local boxes alone.

The singleton term $D=0$ is the actual exterior real-torus integral. Its central compact part has the continued source amplitude and exact formal scalar; its sparse and diffuse complements are controlled as above. Together with the deficit sum this proves (3)–(4). All remaining global normalization and finite-cover factors are at most polynomial in rank or exponential in the external counts already absorbed. Bounding any residual polynomial by $e^{B_\beta(c)N}$ gives the stated conservative linear-rank allowance. There is no residual $O(N\log N)$ or $o(N^2)$ term hidden in $B_\beta(c)N$.

## Fixed deficit at a fixed exterior radius

Fix $H$. Choose $\tau_H>0$ smaller than the analytic radius from (9), the negative-decay compact margin, and the complex-mass margin divided by $H+1$. For $D<H$ the singleton core loses only finitely many variables to the string system before the ordinary physical cover is applied.

Apply the same argument at a fixed $0<\tau<\tau_H$. The scalar matrix entry bound is now $(e^\tau-1)^{-1}$, and all constants are finite at this fixed radius. Equation (15) makes the complex mixed-action cost $O_{\beta,H,\tau}(N)$. Keep this term explicitly, without requiring it to be absorbed by the string deficit. The ordinary external singleton sum still has its $e^{-cNh_s}$ coercivity. Border labels and the finitely many deficit patterns contribute at most $N^{O(H)}$ after that sum.

The chemical first decay is now $-\tau$. The scalar-regular letter still has uniform geometric tails because the other four decays remain positive and (9) holds. Its fixed-mode Cardy expansion and phase classification therefore persist for sufficiently small $\tau_H$: the same leading real phase functional has its two maxima, while the bounded subleading coefficients vary over a compact set. The local formal maximum is the analytic value in (1). This supplies the phase and diffuse gaps needed outside the continued compact-core boxes at these fixed negative first radii.

The exact pair baseline and core normalization give $(N^2-1)\operatorname{Re}\mathcal F(-\tau)$ in each local box. Scalar powers from restoring $I_N$ and from the principal-intersection formula differ from their core values by $O(\tau N(D+h_s))$; for fixed $D$ the first part is $O_H(N)$, while the external-singleton part is absorbed by its coercivity after reducing $\tau_H$. All remaining constants have the same form. The compact, sparse, diffuse, and phase-exterior estimates consequently prove (5).

The source convergence and kernel separation established in (9) hold on the entire annulus between $e^{c/N}$ and $e^\tau$. Hence each low-deficit term in (2) can be moved between those scalar circles by ordinary Cauchy deformation. This is the point where the global formula matters: the deformation concerns closed center-torus integrals, not separately continued occupancy cells.

## Use in the scalar coefficient problem

Equation (4) permits a fixed cutoff $H$ to be chosen so that the high-deficit tail at $e^{c/N}$ lies below the retained rank-$N-d$ root contribution, including all its linear-rank losses. For the finitely many terms below that cutoff, equation (5) and (1) give a scalar coefficient cost

$$
-a\tau N^2+O_\beta(\tau^2N^2)+O_{\beta,H,\tau}(N)
\tag{19}
$$

at any fixed outward dressing $a>0$, after canceling the onset slope $a_0\tau$. Choosing $\tau$ small enough makes the first term dominate. The exact filter normalization and the treatment of the other scalar roots are supplied separately by the filtered contour and root-comparison arguments. The estimates here retain the deficit and both contour scales needed for that final comparison.
