# An unsuppressed signed cap current

Date: 2026-10-20. The complementary cap in the explicit pole-free triangular cycle contains a nonzero signed subcurrent with the same quadratic rate \(P_*=3\beta/2\) as the basic grid sector. Only one eigenvalue enters the cap. Thus a uniform fixed action gap on the whole cap is impossible for this representative. The cap integral can still exhibit cancellation between its pieces, and this result is not a lower bound for the full physical index.

The proof uses the exact cycle from [the triangular lift geometry](finite-beta-triangular-lift-cycle.md) and the holomorphic pair-factor estimate from [the coherent lift patch](finite-beta-coherent-lift-patch.md). Its new content is the physical incidence and signed asymptotic of a box lying entirely in the cap remainder, rather than inside the triangular strip.

## Cycle and boundary grid

Use

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\pi}{5},\qquad
L=-\beta-i\gamma,\qquad p=e^L,\qquad
\delta_N=\frac{\beta}{N^2},
$$
$$
t=e^{-\delta_N+2i\gamma},\qquad
v=p\,e^{4i\gamma+\delta_N/2}.
\tag{1}
$$

The full pair factor and gauge form are

$$
W_\delta(x)=
\frac{\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)
\Gamma_e(vx;p,p)^2\Gamma_e(v/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)},
$$
$$
\mathcal W_{N,\delta}(\mathbf z)
=\prod_{i<j}W_\delta(z_i/z_j),\qquad
\Omega_{N,\delta}
=\mathscr N_{N,\delta}\,\mathcal W_{N,\delta}(\mathbf z)
\prod_{j=0}^{N-1}\frac{dz_j}{2\pi i z_j}.
\tag{2}
$$

The normalization is the same as in the coherent-patch note and has logarithmic modulus \(O(N\log N)\). There is no conditional first-mode external field.

The radial profile used in the physical representative is

$$
h(\theta)=
\begin{cases}
\beta\theta/\gamma,&-\gamma\le\theta\le\gamma,\\
\beta-\beta(\theta-\gamma)/(\pi-\gamma),
&\gamma\le\theta\le2\pi-\gamma.
\end{cases}
\tag{3}
$$

It is made periodic at the endpoints. Its increasing segment is \(\Gamma:p\to1\to p^{-1}\); its decreasing segment is the cap \(D:p^{-1}\to p\). The shortest-path correction produces a pole-free coupled cycle \(\mathcal C_N\) with

$$
\mathcal C_N=\Gamma^N+\mathcal R_N.
\tag{4}
$$

Choose the contact parameter \(C_N=C_0N^4\), with \(C_0\) fixed and positive, large enough to meet the cycle construction's bounds.

Consider the grid

$$
z_j^*=p^{-1+j/N},\qquad
\theta_j^*=\gamma(1-j/N),\qquad j=0,\ldots,N-1.
\tag{5}
$$

The first point is \(z_0^*=p^{-1}\), the endpoint shared by the strip and the cap. All other points lie in the interior of the last period segment of \(\Gamma\). Since (5) is a common rescaling of the basic grid \(p^{j/N}\), ratio invariance gives

$$
\mathcal W_{N,\delta_N}(\mathbf z^*)=\mathcal W^*_{N,N}\ne0.
\tag{6}
$$

The basic-grid product result, as recorded in the coherent-patch note, gives

$$
\log|\mathcal W^*_{N,N}|
=N^2P_*+O(N\log N),\qquad P_*=\frac{3\beta}{2}.
\tag{7}
$$

## A box inside the cap remainder

Put \(\varepsilon_N=N^{-4}\). Restrict the angle parameters of the coupled cycle to

$$
\begin{aligned}
\theta_0&=\gamma+\eta_0,
&\varepsilon_N\le\eta_0\le2\varepsilon_N,\\
\theta_j&=\theta_j^*+\eta_j,
&-\varepsilon_N/2\le\eta_j\le\varepsilon_N/2,
\qquad 1\le j\le N-1.
\end{aligned}
\tag{8}
$$

All coordinates are oriented by increasing \(\eta_j\). For sufficiently large \(N\), exactly the first coordinate lies outside \(J=[-\gamma,\gamma]\), and it lies strictly inside the cap. Denote the image of this parameter box by \(\mathcal Q_N^{\mathrm{cap}}\).

The coupled correction vanishes throughout (8). Indeed, all pair-angle differences belong to

$$
\left[-\gamma+\frac{\gamma}{N}-3\varepsilon_N,\,
\gamma-\frac{\gamma}{N}+3\varepsilon_N\right].
\tag{9}
$$

The four protected pole phases are \(-\gamma,-2\gamma,-3\gamma\), with \(-2\gamma\) occurring twice. Their circular distance from any difference in (9) is at least \(\gamma/N-3\varepsilon_N\). Consequently every directed contact cost obeys

$$
c_{ij}
\ge C_N(\gamma/N-3\varepsilon_N)>2\beta
\tag{10}
$$

for all sufficiently large \(N\). Every nonempty path then costs more than the entire height span \(2\beta\), so the empty path minimizes the corrected height at each vertex. The coupled image is exactly the product radial graph:

$$
u_j=h(\theta_j)\quad\text{on (8)}.
\tag{11}
$$

Thus \(\mathcal Q_N^{\mathrm{cap}}\) is an actual subcurrent of \(\mathcal R_N\), with coefficient \(+1\) and its inherited angle orientation. It is disjoint from \(\Gamma^N\).

Let the two logarithmic tangent factors be

$$
T_J=\frac{\beta}{\gamma}+i=-\frac L\gamma,
\qquad
T_D=-\frac{\beta}{\pi-\gamma}+i.
\tag{12}
$$

On (8), the coordinates take the exact form

$$
z_0=z_0^*e^{T_D\eta_0},
\qquad
z_j=z_j^*e^{T_J\eta_j}\quad(j\ge1),
\tag{13}
$$

so the logarithmic Jacobian is the constant \(T_DT_J^{N-1}\).

## Signed cap asymptotic

The coherent-patch estimate factors the full kernel in a fixed complex neighborhood of \([-2,2]\) as

$$
W_\delta(p^r)=(2\sin\pi r)^2H_\delta(r),
\tag{14}
$$

where \(H_\delta\), its inverse, and its derivative are uniformly bounded for all sufficiently small nonnegative \(\delta\). This is a holomorphic factorization, so it also controls the small complex displacements in (13).

At the grid, the pair exponents are

$$
r_{ij}^*=(i-j)/N,\qquad
\operatorname{dist}(r_{ij}^*,\mathbb Z)\ge1/N.
\tag{15}
$$

Each pair exponent in (13) differs from (15) by at most \(C\varepsilon_N\). Along the segment between these two exponents, the logarithmic derivative of (14) is therefore \(O(N)\). Summing the resulting bound over the \(O(N^2)\) pairs yields

$$
\sup_{\mathcal Q_N^{\mathrm{cap}}}
\left|
\log\frac{\mathcal W_{N,\delta_N}(\mathbf z)}
{\mathcal W^*_{N,N}}
\right|
\le C N^3\varepsilon_N=O(N^{-1}).
\tag{16}
$$

The logarithm is obtained continuously from the grid value through the zero-free segments. Equation (16) controls the complex phase as well as the modulus; it gives a relative estimate \(1+O(N^{-1})\) uniformly on the whole cap box.

Every coordinate interval in (8) has length \(\varepsilon_N\). Equations (12)–(16) give the actual signed integral

$$
\boxed{
\begin{aligned}
\mathcal J_N^{\mathrm{cap}}
&:=\int_{\mathcal Q_N^{\mathrm{cap}}}\Omega_{N,\delta_N}\\
&=\mathscr N_{N,\delta_N}\,
\mathcal W^*_{N,N}
\left(\frac{\varepsilon_N}{2\pi i}\right)^N
T_DT_J^{N-1}\,[1+O(N^{-1})].
\end{aligned}}
\tag{17}
$$

All factors in the main term are nonzero. Hence \(\mathcal J_N^{\mathrm{cap}}\ne0\) for all sufficiently large \(N\), and

$$
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log|\mathcal J_N^{\mathrm{cap}}|
=P_*=\frac{3\beta}{2}.}
\tag{18}
$$

The volume, normalization, and tangent factors have only \(O(N\log N)\) logarithmic cost. This is an unsuppressed signed subcurrent of the cap itself. It does not merely identify a large value on a set of zero volume.

## Boundary obstruction to an action gap

The attachment of the cap at \(p^{-1}\) is required by the chain boundary

$$
\partial\Gamma=[p^{-1}]-[p].
\tag{19}
$$

The configuration (5) lies in the interior of a boundary face of \(\Gamma^N\): only its first coordinate is an endpoint. The full pair factor there is regular and nonzero. Any complementary current whose boundary cancels that face must have support accumulating there. By continuity, a fixed strict pointwise action gap from the basic-grid value cannot hold on all of that complementary support.

This boundary observation alone says nothing quantitative about the volume or phase of a neighborhood. The explicit piecewise linear representative supplies both: (8) is polynomially sized, its Jacobian is constant and nonzero, and (16) controls its phase. Those additional facts are what strengthen the boundary observation to the signed estimate (18).

The construction does not force a positive fraction of eigenvalues onto the cap. One cap coordinate suffices to invalidate a uniform order-\(N^2\) action gap on the entire remainder. A stratification by the number of cap coordinates, or a signed grouping that combines cap pieces with adjacent strip pieces, remains possible.

## Remaining signed comparison

The exact physical decomposition may now be refined to

$$
\int_{\mathcal C_N}\Omega_{N,\delta_N}
=
\int_{\Gamma^N}\Omega_{N,\delta_N}
+\mathcal J_N^{\mathrm{cap}}
+\int_{\mathcal R_N-\mathcal Q_N^{\mathrm{cap}}}
\Omega_{N,\delta_N}.
\tag{20}
$$

Both a coherent strip subcurrent and the separate cap subcurrent (17) have rate \(P_*\). Neither fact provides a lower bound for the sum in (20). The unresolved issue is the signed relation among currents at the same exponential scale; it cannot be resolved by claiming a uniform strict action gap for the complete cap.
