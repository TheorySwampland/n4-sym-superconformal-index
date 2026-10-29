# A zero-center branch projection for the constrained source

Date: 2026-10-28. Sixteenth analytic batch, starting from `5427491`. Status: an actual polynomial-target replica family, its complete normal estimate, and an exact zero-center proper-branch projection. A universal action bound for the remaining projected source has not been obtained. The entry, sixteenth coordination, and report completion requirement were read in full. The path was checked absent before creation. No parameter scan or unchanged-proof rerun was used.

An unprojected constrained source norm outside the rank-$N$ basic packet contains nonbasic branches with source action $P_0$. These are genuine near-fiber configurations, not the original-gauge total-variation witness. They arise from odd replication of a smaller basic grid. Their full Bethe map is nonsingular, while the physical source vanishes at the coincident center. A common polynomial target disk isolates each entire analytic branch, so its exact physical-center trace can be projected out. This removes the stated norm witness and preserves the original trace exactly.

The proposed pointwise pair calibration has a separate precise limitation at the actual electric divisor. A bounded scalar calibration cannot cancel its positive logarithmic singularity on every translate. A grouped contact estimate may still be possible; no bound for that full grouped projected source is asserted here.

## Actual replicated Bethe root

Use the selected supporting parameters of [the complete standard theorem](../work/soft-regulator-pressure.md) at rank $N$, with all original phases, the small common real selection, and the original $SU(N)$ normalization unchanged. The exact pair multiplier is
\[
R(z)=\frac{\theta_p(z+2\alpha)\theta_p(z-\alpha)^2}
{\theta_p(z-2\alpha)\theta_p(z+\alpha)^2},
\qquad R(-z)=R(z)^{-1},\qquad R(0)=-1,
\tag{1}
\]
where theta arguments are additive. Put $K(z)=\partial_z\log R(z)$; it is even and holomorphic at $z=0$.

Fix an odd integer $k\ge3$, and take the infinite rank subsequence $N=km$. Let
\[
H_m=\{j\tau/m:j=0,\ldots,m-1\}\subset E_\tau.
\]
The proposed center consists of $k$ labeled copies of each point of $H_m$. This is a point in the original ordered quotient configuration space, with one copy of zero chosen as the anchor.

The standard subgroup identity, at these same rank-$N$ physical parameters, is
\[
\prod_{h\in H_m\setminus\{0\}}R(h)=1.
\]
Consequently every row at the replicated center satisfies
\[
\boxed{
A_{h,a}=R(0)^{k-1}
\prod_{h'\ne h}R(h-h')^k=1.}
\tag{2}
\]
Oddness of $k$ is essential. All coincident pairs here are vector collisions. The electric divisors are uniformly separated from the whole basic vertical circle on the stated physical phase box. In real torus coordinates $z=x+\tau y$, the flavor has
\[
x(\alpha_N)=-\frac{17}{36}+\frac{53}{48Q_N}+t_N.
\]
Its class and its double stay a fixed distance from $x=0$ for all sufficiently large ranks. Thus the complete Bethe map is holomorphic on a fixed-radius neighborhood of the replicated center even though the gamma source has vector zeros there.

## Every normal direction is controlled

Let $L_m$ be the full logarithmic Jacobian on the $m$ distinct basic sites, before removing common translation. Define
\[
S_m=\sum_{h\in H_m}K(h).
\tag{3}
\]
The full $N$-particle logarithmic derivative at (2) splits orthogonally into:

* The subspace constant within each cluster. Its nontranslation eigenvalues are $k$ times those of $L_m$.
* The internal zero-sum subspace of each cluster. Every one of its $m(k-1)$ eigenvalues is $kS_m$.

For an internal vector $v$ whose entries sum to zero in its cluster, the diagonal row term is $kS_m-K(0)$ and the other same-cluster terms contribute $+K(0)v$. All other cluster sums vanish. This proves the second statement directly from the actual Jacobian, without deleting the internal modes.

The required zero Fourier coefficient also has a direct complete-kernel estimate. Put $\sigma=-1/\tau$. The supporting modular chamber gives
\[
0<\operatorname{Im}(\alpha/\tau)
<\operatorname{Im}(2\alpha/\tau)
<\operatorname{Im}\sigma,
\tag{4}
\]
with uniform clearance. After the theta modular transformation, the horizontal means of $\theta_1'/\theta_1$ at the two positive shifts in (4) are $-\pi i$, while those at their negatives are $+\pi i$. The modular Gaussian terms cancel because both the coefficient sum and the coefficient-weighted shift sum in (1) vanish. Therefore
\[
\int_0^1K(\tau t)\,dt
=\frac{\pi i}{\tau}(-1+2-1+2)
=\frac{2\pi i}{\tau}.
\tag{5}
\]
The same fixed pole-free strip gives exponential decay of every nonzero Fourier coefficient. Exact sampling on the $m$-grid then yields
\[
\boxed{
S_m=\frac{2\pi i m}{\tau}
\bigl[1+O(e^{-c m})\bigr].}
\tag{6}
\]
Only this estimate, rather than an unproved exact formula for the zero Fourier alias, is used.

The [already completed basic spectrum](supporting-standard.md) is uniform on this physical phase box, including when its grid rank is $m$ while its physical regulator is the rank-$N$ one. With the normalized logarithmic convention $D=(2\pi i)^{-1}L$, every nontranslation eigenvalue of the replicated derivative therefore has
\[
\boxed{cN\le|\lambda|\le CN.}
\tag{7}
\]
In particular its internal eigenvalue is
\[
\lambda_{\rm int}
=\frac{kS_m}{2\pi i}
=\frac{N}{\tau}[1+O(e^{-cm})],
\qquad |1+\lambda_{\rm int}|\ge cN.
\tag{8}
\]
The full mean-zero derivative is normal in the Fourier/cluster decomposition. Its Euclidean inverse norm is at most $C/N$.

To pass to the actual anchored coordinates, extend an independent row target $\eta\in\mathbb C^{N-1}$ by $\eta_N=-\sum_{i<N}\eta_i$, solve on the mean-zero subspace, and then subtract the anchor coordinate. Since $\|\eta_{\rm full}\|_2\le CN\|\eta\|_\infty$, this gives a quotient inverse bound
\[
\|D_{\rm quot}^{-1}\|_{\infty\to\infty}\le C.
\tag{9}
\]
All row second derivatives cost at most $CN$ in the same norm, because every actual pair kernel and its fixed derivatives are uniformly bounded on the electric-pole-free chart.

## A common polynomial target disk

Equations (7)–(9) and the complete derivative bounds give a quantitative holomorphic inverse theorem. For sufficiently small fixed $c_0,c_1>0$, every ordered replica center has a unique analytic branch on
\[
\boxed{
\max_{i<N}|\log\kappa_i|<c_0N^{-1},
\qquad
\max_i|z_i(\boldsymbol\kappa)-z_i(\mathbf1)|<c_1N^{-1}.}
\tag{10}
\]
For example, on the gauge ball of radius $c_1/N$, the inverse-linearized nonlinear remainder has derivative at most $Cc_1<1/2$, and the inverse-linearized target displacement fits in half that ball. This is an actual contraction proof with every coordinate retained.

Any smaller common disk $|\kappa_i-1|\le cN^{-a}$, $a>1$, is therefore permitted. The omitted anchor row then also obeys $|\log A_N|=O(N^{1-a})$. Thus these are genuine configurations on a common polynomial target domain, rather than configurations satisfying only the real modulus equations.

The target disk can be made uniformly smaller so that its gauge branches are disjoint from every rank-$N$ basic labeling. A rank-$N$ basic grid has spacing comparable to $N^{-1}$, whereas the replicated center has $k$ coincident coordinates at each $m$-grid site. A ball of sufficiently small fixed radius times $N^{-1}$ cannot contain both configurations. Distinct ordered replicated centers are separated in the same way, apart from label permutations that fix the identical coordinate point.

For the fixed anchor, the number of distinct ordered replica centers is
\[
\frac{(N-1)!}{(k-1)!(k!)^{m-1}},
\tag{11}
\]
whose logarithm is $O(N\log N)$. This count is used only to describe the complete finite branch family; it is not an amplitude estimate.

## Exact vanishing of the physical-center trace

Let $\mathcal T_N(\boldsymbol\kappa)$ be the [established complete proper trace](../work/coherent-bethe-complement.md), with the original ordered quotient normalization. On a branch from (10), its ordinary local trace germ is
\[
r_\sigma(\boldsymbol\kappa)
=c_N\frac{
\mathcal W_N(z_\sigma(\boldsymbol\kappa))
\prod_{i<N}\theta_p(z_i/\kappa_i)/\theta_p(z_i)}
{\det_{i,j}[z_j\partial_{z_j}(1-\kappa_iA_i)]}
\bigg|_{z=z_\sigma(\boldsymbol\kappa)}.
\tag{12}
\]
Multiplicative notation is used in (12), as in the original trace formula. The denominator is a holomorphic unit on the entire disk (10). The vector identity
\[
[\Gamma_e(z_i)\Gamma_e(z_i^{-1})]^{-1}
=-z_i^{-1}\theta_p(z_i)^2
\]
removes the apparent anchor theta division. There is no electric pole in these charts. Hence the complete numerator in (12) is holomorphic jointly in gauge and target variables.

At the center $\boldsymbol\kappa=\mathbf1$, the compensator is exactly one after this holomorphic extension, and the full physical source vanishes at the vector collision. Thus
\[
\boxed{r_\sigma(\mathbf1)=0.}
\tag{13}
\]
This is not a vanishing Jacobian or an isolated-root formula applied to an excess component: the actual Bethe derivative is nonsingular by (7).

There are $m\binom{k}{2}$ same-cluster vector pairs. Their full source zero order is $m k(k-1)=(k-1)N$. The dynamic anchor factors have the form $\theta_p(z_i)\theta_p(z_iA_i)$, so their two linear zeros remain. Equation (8) excludes disappearance of the second linear factor along the internal splitting direction. Composing with the invertible target chart therefore gives the stronger local statement
\[
\operatorname{ord}_{\boldsymbol\kappa=\mathbf1}r_\sigma
=(k-1)N.
\tag{14}
\]
In particular these are nonzero holomorphic germs with zero center value; they are not declared identically zero at generic targets.

Sum (12) over the complete distinct ordered replica branches and define
\[
Q_{N,k}(\boldsymbol\kappa)=\sum_\sigma r_\sigma(\boldsymbol\kappa).
\]
The exact allowed projection is
\[
\boxed{
\mathcal T_N^{\rm proj}(\boldsymbol\kappa)
=\mathcal T_N(\boldsymbol\kappa)-Q_{N,k}(\boldsymbol\kappa),
\qquad
\mathcal T_N^{\rm proj}(\mathbf1)=I_N.}
\tag{15}
\]
It subtracts complete holomorphic branches on one common target domain. Product mean value also gives $\langle Q_{N,k}\rangle=0$ on every centered polydisk contained there. No local cap is assigned independently, and no additional Weyl or center factor is inserted into (12) or (15).

The [constrained-volume calculation](trace-constrained-volume.md) constructs explicit polynomially split boxes in these actual branches. The full source there has rate $P_0$, and the canonical mass has rate $2P_0$. Its anchor theta factors are controlled by (8). Equation (15) removes the whole analytic branch containing each such box. Therefore that new norm witness does not establish a lower bound for the projected remaining mass, the original signed trace, or its physical-center remainder.

## What the proposed pair calibration must retain

The [exact periodic source identity](nonstandard-periodic-potential.md) remains
\[
w_N(z)=\log|\mathcal W_N(z)|
-b_{\tau_N}(z)k_N(z),
\qquad k_N(z)=\log|R_N(z)|.
\tag{16}
\]
On actual row constraints, the sum of a calibration
\[
[a(z_i)-a(z_j)]k_N(z_i-z_j)
\]
over unordered pairs is $\sum_i a(z_i)\log|A_i|$. It is zero on the physical fiber, and for a bounded $a$ it has subquadratic cost on a common polynomial target domain.

There cannot, however, be a bounded pointwise upper calibration of the pair kernel by this mechanism alone. Put
\[
\gamma_N=\frac{\operatorname{Im}\alpha_N}{\operatorname{Im}\tau_N}
=\frac1{2Q_N}<\frac12.
\]
At the actual scalar electric contact $z=2\alpha_N+\varepsilon$, the complete pair source and multiplier give
\[
\log|\mathcal W_N(z)|=-\log|\varepsilon|+O(1),
\quad k_N(z)=-\log|\varepsilon|+O(1),
\]
\[
\boxed{
w_N(z)=-(1-2\gamma_N)\log|\varepsilon|+O(1).}
\tag{17}
\]
This is the true electric pole of the physical gamma source. For
\[
w_N(z-w)+[a(z)-a(w)]k_N(z-w)
\]
to remain bounded above as $z\to w+2\alpha_N$, it would be necessary that
\[
a(w+2\alpha_N)-a(w)\le-(1-2\gamma_N)
\quad\text{for every }w.
\tag{18}
\]
Iteration contradicts boundedness of $a$ on the torus. At the limiting rational flavor, the eighteen translates already close, and their summed inequality would be $0\le-18$. This rules out this specific ungrouped pointwise calibration, not a calibration that retains a full interacting contact orbit and its canonical opening Jacobian.

The exact eighteenth-translation cancellation of the completed pair kernel is an input. Using it for a general limiting measure would still require control of noninvariant weights, singular contacts, and their physical opening volume. The old bounded full-support diffuse theorem does not supply that control and is not repeated as an endpoint here.

## Remaining estimate

The concrete new result is the polynomial-domain projection (15): it eliminates an actual family that otherwise saturates the basic action in the constrained source norm. It leaves every other nonstandard, continuous, and excess proper-fiber component present. The separate grouped source/normal estimates for the completed standard and three-coset packets remain closed inputs.

No universal bound $\sup\mathcal A\le P_0$, or strict gap below $P_0$, has been proved for the source after these zero-center branch projections. No counterfamily with a proved nonzero physical-center trace above that scale has been established either. The missing estimate remains the complete projected canonical source/contact action or a signed bound for the remaining proper trace. Equations (15) and (18) identify respectively one exact removable sector and one currently unavailable pointwise proof mechanism; they do not decide the original four-charge entropy comparison.
