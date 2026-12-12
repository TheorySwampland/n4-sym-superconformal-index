# Bounding a thermal one-point functional by separated differences

There is a local alternative to the large exterior norm in [the vacuum estimate](diagonal.md). It uses thermal covariances of **differences** of fields at a few fixed positive separations. Both the identity contribution and spatially constant pieces drop out. There is no hypothesis on a screening gap, an integrated heat capacity, a large-distance tail, a temperature derivative of a thermodynamic limit, or the size of a disconnected one-point function. A rank bound for the stated fluctuation test is still needed.

## A finite-region Ward inequality

Use the flat thermal state at $\beta=1$, and the stress tensor $T$ in the normalization of the translation charge. Use ordinary separated Euclidean Ward identities, with symmetric conserved traceless stress tensor, and reflection positivity for the physical-time and spatial transfer Hilbert spaces. For background on thermal dilatation identities see [Marchetto, Miscioscia and Pomoni](https://arxiv.org/abs/2306.12417). We keep a spatial boundary and use the local Ward identity on the lift of the cylinder. The argument below works for linear combinations $X$ of local scaling fields of finite spectral support. Denote by $D X$ the sum with each field multiplied by its scaling dimension at the origin. Descendants are allowed. All correlators used in the bounds are separated.

Let $\mathbf a=3\mathbf e_1$. For a real bosonic component $A$ write $A^{*t}$ and $A^{*\mathbf n}$ for the corresponding reflected adjoint components in the physical and spatial reconstructions, respectively. In particular a tensor index normal to a reflection contributes its usual sign. Define two nonnegative quadratic forms
$$
\begin{aligned}
 Q_t(A)&=\|A(0,\mathbf0)-A(0,\mathbf a)\|_{1/2,t}^2,\qquad
 \|A\|_{1/2,t}^2=\langle A^{*t}(1/2,\mathbf0)A(0,\mathbf0)\rangle,\\
 Q_{\mathbf n}(A)&=\langle A^{*\mathbf n}(0,\mathbf n/2)A(0,\mathbf0)\rangle
             -\langle A^{*\mathbf n}(0,\mathbf n)A(0,\mathbf0)\rangle .
\end{aligned}
\tag{1}
$$
In the norm of a spatial difference, translate the reflected field by the same spatial displacement. Replacing $\mathbf a$ by $-\mathbf a$ gives the same norm by translation invariance. $Q_t$ is nonnegative by reflection at the middle of a time interval of length $1/2$. For spatial unit $\mathbf n$, $Q_{\mathbf n}$ has spectral weight $e^{-E/2}-e^{-E}$ in spatial transfer energy $E\ge0$. Write $Q(A)=Q_t(A)+\sup_{\mathbf n} Q_{\mathbf n}(A)$, including also the corresponding adjoint choices if the reflection mixes components. For a tensor use a sum over a fixed orthonormal component basis and rotations. It suffices here to use $X$ projected to spatial scalars and $T$ with its ordinary component signs. With complex linear combinations one can use the sum for the real and imaginary parts.

With an absolute geometric constant $C$ one has
$$
 \boxed{\displaystyle
 |\langle D X\rangle|^2\le C Q(T)\,Q(X).}
 \tag{2}
$$
For a scalar invariant under spatial rotations the spatial supremum in (1) is just one choice of axis. For $T$ use the sum over all components, also rotation invariant. Thus (2) uses a fixed finite list of axis and displaced midpoint two-point data.

**Proof.** In the lift $-1/2\le\tau\le1/2$ use the cylinder
$$
 V=\{(\tau,\mathbf y):|\tau|\le1/2,\ |\mathbf y|\le1\}.
$$
Let $a=(0,\mathbf a)$. Up to the conventional overall sign the Ward flux
$$
 \int_{\partial V}dS^\mu\,x^\nu
 \left\langle \big[T_{\mu\nu}(x)-T_{\mu\nu}(x+a)\big]\,
              \big[X(0)-X(-a)\big]\right\rangle
 \tag{3}
$$
equals $\langle D X\rangle$. Indeed only the first pairing has a contact inside $V$. For each shifted stress the vector field $x^\nu$ is a dilatation about another origin and the current still has zero divergence away from insertions. The box can equivalently be cut just short of its time endpoints followed by a limit through separated configurations. The flat metric has no trace anomaly away from contacts. The action at zero is the dilatation generator, with no translation term. This argument retains the spatial face even for a static long-range covariance.

The two time faces combine by periodicity. The terms with $\nu\ne0$ cancel and the coefficient of $T_{00}$ is one. Their contribution is bounded in modulus by the volume of the unit ball times $\sqrt{Q_t(T_{00})Q_t(X)}$ by midpoint Cauchy–Schwarz and spatial translation invariance.

For the side consider one component
$$
 L(\mathbf y)=\langle T_{\mu\nu}(\tau,\mathbf y)X(0)\rangle .
$$
For $|\mathbf y|=r\ge1$ take transfer axis $\mathbf n=\mathbf y/r$. At this point the longitudinal derivative multiplies by $-E$ and either transverse derivative by a momentum of modulus at most $E$. Here only the noncompact spectral cone $|\mathbf p|\le E$ is needed, from the spatial reconstruction in [the local argument](local.md). The real time-circle translation has unit modulus. Use the transfer axis fixed at the point of differentiation, so there is no derivative of a moving component frame. For all $E\ge0$,
$$
 E e^{-Er}\le 2(e^{-E/2}-e^{-E}).
$$
Cauchy–Schwarz in the positive matrix spectral representation therefore gives $|\nabla L|\le C\sqrt{Q(T)Q(X)}$. In particular a possible static zero-energy component creates no loss.

On the side the four terms in (3) are $L(\mathbf y)-2L(\mathbf y+\mathbf a)+L(\mathbf y+2\mathbf a)$. All three spatial points have radii between one and seven. Each adjacent pair can be joined at radii at least one by a path of length at most $12+\pi$, first along radii and then on the unit sphere. The gradient bound controls both differences. The surface area and $|x|$ are bounded, proving (2).

The two translations in (3) are important. Subtraction of an unknown thermal expectation is unnecessary in (1), and one cannot simply drop the spatial face of a finite Ward flux.

## Application to the actual curl source

Use [the notation for vacuum coefficient vectors](diagonal.md#a-polynomially-weighted-bound-for-the-vacuum-curl-pair). Project the state at each energy to the sector with allowed homogeneous thermal one-point functions, including spatial rotations and R symmetry. Denote by $\mathcal O_a(F)$ the local conformal-primary field at zero with coefficient vector $F$ in this sector. Pairings are linear with the convention $\langle\mathcal O_a(F)\rangle=\langle B_{a,N}^{\rm th},F\rangle$. For a test $\phi$ of [the signed theorem](signed.md#statement) let $\eta$ be smooth, one on $[-1,1]$, zero outside $[-2,2]$, and put
$$
 X_{N,L}(\phi)=
 \sqrt c\sum_{\Delta_a>0,m}
 \frac{\eta(\Delta_a/L)\,R^{\Delta_a}\sin(\pi\Delta_a/2)
          \phi(\Delta_a,m)}{\Delta_a}
 \,\mathcal O_a(F_{a,N,m}),\qquad R=5/6.
 \tag{4}
$$
This is a finite sum. The coefficient directions and scaling dimensions in (4) are vacuum data. One does not use the thermal one-point values in making the field. One can add arbitrary finite sums of total translation derivatives to (4), since they and their dilatations have zero expectation in the homogeneous state.

Equation (2) gives
$$
 |\langle\mathcal B_{N,R},\eta(\cdot/L)\phi\rangle|^2
 \le C\, Q(T/\sqrt c)\, Q(X_{N,L}(\phi)).
 \tag{5}
$$
The cutoff can be removed on the left at fixed rank by the strict radial margin. Thus the following input at each large finite coupling suffices for [the proposition](../input/problem.md), with the local hypotheses of [the signed theorem](signed.md).
$$
 \exists N_j\to\infty,\quad
 \forall\phi\in\mathcal S,\qquad
 \sup_j Q(T/\sqrt c)
 \liminf_{L\to\infty} Q(X_{N_j,L}(\phi))<\infty .
 \tag{6}
$$
Use $c$ and $T$ at rank $N_j$ inside the supremum. Equivalently in this implication the last $Q$ can be reduced by an infimum over additions of total derivatives. No limit of local fields in (4) is necessary. The order of the liminf is useful in a cluster that straddles an energy cutoff.

There is a vacuum check of the scale. For the primary choice in (4) set all expectations in (1) to vacuum two-point functions on flat space at the indicated separations. Then $Q^{\rm vac}(X_{N,L}(\phi))\le C_\phi$ independently of rank, coupling and cutoff. In a vacuum orthonormal primary basis the reflected norm at either axial separation $1/2$ has weight $4^{\Delta_a}$, by the inversion tensor. Two spatial translates cost at most four times this norm. Sum over $m$ by Cauchy–Schwarz, costing at most $C(1+\Delta_a)$ since $|m|\le\Delta_a+4$. The exponential margin $R^{2\Delta_a}$ absorbs this loss and the polynomial in [the diagonal estimate (9)](diagonal.md#a-polynomially-weighted-bound-for-the-vacuum-curl-pair). The identity is absent and positive nonidentity dimensions are bounded away from zero by unitarity. The vacuum stress tensor also has $Q^{\rm vac}(T/\sqrt c)=O(1)$ in the fixed normalization.

The remaining step is a **thermal fluctuation bound** on the particular vacuum-prepared combinations (4), together with the stress-tensor factor, at the specified finite separations. Control of each individual primary in its vacuum norm would be too strong for thermal composites. The field is combined before forming the difference norm. This keeps cancellations of nearby dimensions and uses the suppression of connected fluctuations relative to a squared thermal mean. Neither this control nor (6) follows just from the vacuum check.

## A complementary zero-momentum version

One can instead use a susceptibility of the source in the very Gibbs prescription of [the question](../input/problem.md#theory-current-and-thermal-state). Here is a version that does not commute an unsmeared derivative with the flat limit. It also allows projecting to equal cylinder energies **before** taking that limit.

Write $X=\sum_d X_d$ for any finite sum of spatial scalar scaling fields at $\beta=1$. On $S^3_s$ of volume $V_s$ use the corresponding cylinder fields in local frames and set
$$
 \overline X_s(\beta)=\int_{S^3_s}\sum_d\beta^d X_{d,s}(\mathbf x)\,dV .
$$
Choose the conformally transported representatives with the prescribed flat limit and no explicit temperature dependence in $X_{d,s}$. Assume their one-point functions and the energy density have this limit. At fixed rank convergence of $\langle\overline X_s(\beta)\rangle/V_s$ and $\beta^4\langle H_s\rangle/V_s$ on compact positive $\beta$ intervals is uniform by scaling to radius $s/\beta$. A temperature-independent Casimir shift in $H_s$ with vanishing flat density is harmless. Denote the flat energy density at $\beta=1$ by $\varepsilon$.

Let $w\ge0$ be smooth with compact support in $\beta>0$ and integral one. Use the Gibbs inner product $\|A\|_{\beta,s}^2=\operatorname{Tr}(\rho_{\beta,s}^{1/2}A^\dagger\rho_{\beta,s}^{1/2}A)$, and let $\Pi_s A=\sum_E P_E A P_E$ with $P_E$ the cylinder energy projections. Then
$$
 \begin{aligned}
 \chi_s(X)&=\int w(\beta)\frac{\beta^{-3}}{V_s}
 \big\|\Pi_s\big(\overline X_s(\beta)-\langle\overline X_s(\beta)\rangle\big)\big\|_{\beta,s}^2\,d\beta ,\\
 |\langle D X\rangle|^2
 &\le 4\varepsilon\,\liminf_{s\to\infty}\chi_s(X).
 \end{aligned}
 \tag{7}
$$
The second line is meant when the liminf is finite. Dropping $\Pi_s$ gives a sufficient, larger norm.

Indeed write $f_s=\langle\overline X_s(\beta)\rangle/V_s$. At finite radius
$$
 \beta\operatorname{Cov}(H_s,\overline X_s(\beta))/V_s
 =\sum_d d\,\beta^d\langle X_{d,s}\rangle-\beta f_s' .
$$
The left side averaged against $w$ tends to $\langle D X\rangle$ by integration by parts, since $f_s$ tends to a constant. In the covariance only the diagonal energy blocks of the second factor enter. Apply Cauchy–Schwarz in the direct integral of Gibbs inner products with weights $\beta^{5/2}$ and $\beta^{-3/2}$ and with both extensive fields divided by $\sqrt{V_s}$. The squared first norm is
$$
 \int w(\beta)\beta^5\,\operatorname{Var}(H_s)/V_s\,d\beta
 =\int (w(\beta)\beta^5)'\langle H_s\rangle/V_s\,d\beta
 \longrightarrow 4\varepsilon .
$$
This proves (7). It uses only the finite-volume Gibbs derivative with separated products or the corresponding energy sums, followed by the stated local limits.

Thus in (5) one may alternatively use $4(\varepsilon/c)\liminf_s\chi_s(X_{N,L}(\phi))$ on the right, first at each fixed $N,L$. This option introduces a global fluctuation estimate and an energy-density factor. It discards all off-diagonal transitions and needs no spatial screening representation for the projected fields. It does not give a uniform bound on the diagonal blocks by itself.
