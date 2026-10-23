# Admissible complex Möbius contour

Date: 2026-10-23. At the fixed amplified activity, the complete coherent integral admits a global complex Möbius contour with a common analytic collar for every source factor and every pure-vector pair factor. Strict invariance of one disk under both nomes proves this without truncating an affine sector or a source mode. This is an exact contour identity and an analytic domain, not an equilibrium or exterior-gap theorem.

The entry was read in full and the [batch-34 checkpoint](whittaker-complex-activity-34.md) was reread. Use

$$
p=\exp\left(-\frac{39}{510}-\frac{5\pi i}{102}\right),\quad
t=\frac45e^{-i\pi/32},\quad u=t^2,
\quad A(z)=\exp\sum_{m\ge1}\frac{z^m}{m|1-p^m|}.
$$

The actual canonical observable is $Z_N(u)=\mathcal T_{N,p}\prod_i A(tZ_i)^N A(t/Z_i)^N$.

## Disk geometry

Define $\phi_t(v)=(t+v)/(1+tv)$. Its image of the unit disk is

$$
D_h=\{U:|U-ih|<R_h\},\qquad
h=\frac{2\Im t}{1-|t|^2},\quad R_h=\sqrt{1+h^2}.
\tag{1}
$$

Every boundary circle passes through $\pm1$ and is invariant under $U\mapsto U^{-1}$, with its interior and exterior exchanged. Multiplication by $p$ maps the closed disk strictly into its interior whenever

$$
\boxed{|h|\,|1-p|+|p|R_h<R_h.}
\tag{2}
$$

Indeed, the image disk has center $pih$ and radius $|p|R_h$. The same condition applies to $\overline p$. It follows by composition that every $p^a\overline p^{\,b}$ with $a+b>0$ strictly preserves the disk.

The [interval certificate](whittaker-complex-mobius-circle-35.py), with [saved output](whittaker-complex-mobius-circle-35.json), proves

$$
h=-0.4356317347980471\ldots,\qquad
R_h=1.0907680818410282\ldots,
$$

$$
R_h(1-|p|)-|h||1-p|>0.00826282.
\tag{3}
$$

It also proves $t\in D_h$. Along the explicit circle isotopy with centers $ish$, $0\le s\le1$, condition (2) remains valid because $|sh|/\sqrt{1+s^2h^2}$ increases with $s$. The point $t$ stays inside: its disk-defining inequality is affine in $s$ and holds at both endpoints.

## Complete source and vector factor

Let $\beta_a=4^{-a}\binom{2a}{a}$. The binomial expansion gives the convergent exact product

$$
A(z)=\prod_{a,b\ge0}
(1-p^a\overline p^{\,b}z)^{-\beta_a\beta_b},
\qquad
\sum_{a+b=k}\beta_a\beta_b=1.
\tag{4}
$$

The $a=b=0$ factor is $(1-z)^{-1}$. Every inner source singularity $t p^a\overline p^{\,b}$ stays inside every disk in the isotopy, and its reciprocal outer singularity stays outside. Thus their inherited logarithms continue along the complete deformation. For a pure-vector zero one would need $U_j=p^kU_i$ with $k\ge1$. Condition (2) excludes this when both variables lie on the same contour. Pure-vector products have no gauge poles.

Consequently all $N$ eigenvalue contours may be deformed together from the original circles to $\partial D_h$. This keeps the full canonical integral, including its central charge projection. No center variable is fixed or discarded.

## Common analytic collar

The conjugated nome maps are

$$
\psi_\zeta(v)=\phi_t^{-1}(\zeta\phi_t(v))
=\frac{t(\zeta-1)+(\zeta-u)v}
{1-u\zeta+t(1-\zeta)v}.
\tag{5}
$$

The same certificate uses $r=1.0001$ and proves

$$
\sup_{|v|\le r}|\psi_p(v)|<0.999044837,
\qquad
\sup_{|v|\le r}|\psi_{\overline p}(v)|<0.984745402,
$$

$$
\boxed{
r^{-1}-\max_{\zeta=p,\overline p}\sup_{|v|\le r}|\psi_\zeta(v)|
>0.00085517.}
\tag{6}
$$

All their nonempty compositions therefore map $|v|\le r$ strictly inside $|v|<r^{-1}$. The maps commute, since they conjugate multiplication by the two nomes.

For $\zeta=p^a\overline p^{\,b}$ put $a_\zeta=t(1-\zeta)/(1-u\zeta)=-\psi_\zeta(0)$. Both transformed source factors are analytic and nonzero on $r^{-1}<|v|<r$, using

$$
1-t\zeta\phi_t(v)
=(1-u\zeta)\frac{1+a_\zeta v}{1+tv},\qquad
1-\frac{t\zeta}{\phi_t(v)}
=(1-u\zeta)\frac{1+a_\zeta/v}{1+t/v}.
\tag{7}
$$

For the vector factors,

$$
1-\zeta\frac{\phi_t(v)}{\phi_t(w)}
=\frac{1-t\zeta\phi_t(v)}{1+t/w}
\left(1-\frac{\psi_\zeta(v)}w\right).
\tag{8}
$$

Equation (6) excludes zeros of (8) on the product of the two annuli for every $\zeta=p^k$, $k\ge1$. Infinite products converge locally uniformly because the original factors approach one geometrically. This supplies a rank-independent analytic domain for the complete transformed one-body and regular pair kernels. It does not assert positivity or coercivity of the resulting real gas.

## Exact complex pole removal

Write $B(z)=(1-z)A(z)$, with inherited analytic continuation. The holomorphic Haar Jacobian and Vandermonde identity give

$$
\boxed{
Z_N(u)=(1-u)^{-N^2}
\int_{U(N)}W_{N,p}(\phi_t(V))
\prod_{i=1}^N
\left[B(t\phi_t(v_i))B(t/\phi_t(v_i))\right]^N\,dV.
}
\tag{9}
$$

Here $W_{N,p}$ is the complete normalized vector density relative to Haar measure. Its product expression, rather than a Fourier expansion outside its convergence annulus, is used on the complex contour. Equation (9) is the complex-activity extension of the real Möbius identity in [the canonical note](whittaker-coherent-canonical-sector-34.md).

In particular the Cauchy pole is removed exactly while the complete source, vector phase, and normalization remain present. The scalar factor $(1-u)^{-N^2}$ is complex and is retained.

## Equilibrium coordinate and theta transition

There is an exact bridge between the formal full-support equilibrium and the all-winding determinant. Put

$$
\Phi(z)=\frac{A(z)}{A(pz)},\qquad
T_t(U)=U\frac{\Phi(tU)}{\Phi(t/U)},\qquad
\omega_m=\frac{1-p^m}{|1-p^m|}.
$$

On the original annulus $|t|<|U|<|t|^{-1}$,

$$
\frac{UT_t'(U)}{T_t(U)}
=1+\sum_{m\ge1}\omega_mt^m(U^m+U^{-m}).
\tag{10}
$$

Elsewhere the product continuation of $T_t$ defines the left side; the displayed series need not converge. A closed inverse contour $T_t(U)=e^{is}$ is a candidate positive-mass parametrization of the formal full-support solution. Its local obstruction is a critical value with $|T_t(U_{\rm crit})|=1$, rather than merely a zero of the right side of (10) on the original unit circle. Existence of that inverse contour at the target has not been proved.

For the integer-gauge theta sections $\psi_j$ in the [affine Fredholm note](whittaker-affine-edge-fredholm-35.md), define

$$
\chi_j(U;y)=[A(tU)A(pt/U)]^N\psi_j(U;y).
$$

Their transition law is exactly

$$
\boxed{\chi_j(pU;y)=y^{-1}T_t(U)^{-N}\chi_j(U;y).}
\tag{11}
$$

Consequently auxiliary charge $y=e^{N\lambda}$ moves the balanced transition contour to $|T_t(U)|=e^{-\Re\lambda}$. The centered gauge adds the explicit factor $|p|^{-1/(2N)}$ to this level. This links the equilibrium and theta descriptions without deleting an affine winding or replacing the charge projection by a point evaluation. The companion note gives a sufficient argument-principle criterion for a unique closed inverse contour and states the separate inverse-growth and charge-cancellation estimates needed for an asymptotic result.

## Scope

The admissible circles also provide curved charts for a possible one-cut support. Any generic inversion-paired endpoints $z_*,z_*^{-1}$ lie on the circle through $\pm1$ with $h=(|z_*|^2-1)/(2\Im z_*)$. A circle satisfying (2) avoids every translated vector-zero collision on its entire arc, even when a straight chord between the endpoints would intersect a translated cut. The [complete one-cut note](whittaker-coherent-one-cut-35.md) derives the curved-chart Fredholm equation. Its bounded straight-chord diagnostic found no validated target saddle; the initially apparent root failed an independent force check. The curved chart has not been evaluated. This is an integration chart, not a proof that its density is positive or stationary.

The remaining requirements for a rank asymptotic are an actual equilibrium transport, real-gas coercivity, and an exterior gap for the complete original contour. The [quadratic Gaussian phase theorem](finite-beta-quadratic-gaussian-continuation-34.md) applies only after its hypotheses are established. The present identity does not establish large-rank pressure or settle the proposed degree-damped bound.

The scalar certificate used one core, about 30 MB, and 0.007 seconds. No new finite-rank sample was computed in this batch. All diagnostic jobs ended at this checkpoint.
