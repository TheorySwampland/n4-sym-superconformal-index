# Ordered Hall–Littlewood saddle at finite rank

Date: 2026-10-18. A constrained complex Newton search finds a nonuniform critical point of the exact ordered density at $N=8$ and $N=16$. The points have strictly ordered radii and a substantial regular-source annulus margin. A common $45^\circ$ local contour direction decreases the real action at both points, although the original fixed-radius angular contour has one unstable direction at $N=16$. These are floating-point saddle observations, not an existence certificate, a global contour decomposition, or an index-pressure theorem. The explicit source-tail bounds below control truncation separately from floating-point error. The exact root identity imposes a strong global cancellation constraint on any eventual contour argument.

The reproducible [script](finite-beta-hl-saddle.py) and [point data](finite-beta-hl-saddle.json) retain every coordinate, Newton history, action, Hessian spectrum, and tail diagnostic. No previous small-temperature result is rechecked or extended here.

## Exact density

Use the parameters and exact oriented identity of [finite-beta-oriented-contour.md](finite-beta-oriented-contour.md):

$$
\beta=\frac\pi{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad
t=e^{-\delta+2\pi i/5},\qquad
b=p e^{4\pi i/5+\delta/2},\qquad tb^2=p^2.
\tag{1}
$$

For $z_i=e^{w_i}$ and $\sum_iw_i=0$, the logarithm of the scalar-normalized $SU(N)$ density is

$$
\mathcal L_N(w)=
\sum_{i<j}\log\frac{1-e^{w_i-w_j}}{1-te^{w_i-w_j}}
+\sum_{m\ge1}\frac{g_m}{m}
\left(P_mP_{-m}-1\right),
\quad
g_m=(1-t^m)\left[1-\frac{(1-b^m)^2}{(1-p^m)^2}\right].
\tag{2}
$$

The script enforces

$$
\Re w_1<\cdots<\Re w_N,\qquad
\gamma:=\beta-\delta/2-(\Re w_N-\Re w_1)>0.
\tag{3}
$$

For $\delta>0$, the fixed-radius torus through any point satisfying (3) is reachable from the original common torus through the ordered homotopy $\Re w_i\mapsto s\Re w_i$, $0\le s\le1$. Every oriented scalar denominator remains strictly inside $|te^{w_i-w_j}|<1$, and the regular-source series retains a positive margin. Thus the reported critical points are on admissible full-period contours of the exact density.

## Evaluation and truncation

The Fourier sum is evaluated through an auxiliary product expansion, retaining all Fourier modes. Set

$$
(a_\nu)=(b,p,p^2,b^2,tb,tp,tp^2),\qquad
(c_\nu)=(2,-2,2,-1,-2,2,-1).
$$

The balancing identity gives

$$
g_m=\frac{\sum_\nu c_\nu a_\nu^m}{(1-p^m)^2}.
\tag{4}
$$

Expanding $(1-p^m)^{-2}=\sum_{k\ge0}(k+1)p^{km}$ and summing $m$ gives

$$
U_0(d)=-\sum_{\nu,k\ge0}c_\nu(k+1)\log(1-a_\nu p^ke^d),
\tag{5}
$$

with derivatives

$$
U_1(d)=\sum_{\nu,k\ge0}c_\nu(k+1)\frac{a_\nu p^ke^d}{1-a_\nu p^ke^d},
\qquad
U_2(d)=\sum_{\nu,k\ge0}c_\nu(k+1)\frac{a_\nu p^ke^d}{(1-a_\nu p^ke^d)^2}.
\tag{6}
$$

Every logarithm is on its analytic branch inside the unit disk. If $d=w_i-w_j$, the pair force is

$$
-\frac{e^d}{1-e^d}+\frac{te^d}{1-te^d}
+U_1(d)-U_1(-d),
\tag{7}
$$

and its derivative is the pair Hessian weight. The complete source action is $(N-1)U_0(0)+\sum_{i<j}[U_0(d)+U_0(-d)]$.

The calculation retains $0\le k\le64$. To bound the omitted terms, put $r=|p|$, $\rho=e^{-\gamma}$, $K=64$, and $C=\sum_\nu|c_\nu|=12$. A uniform one-sided force tail is at most

$$
T_K=
\frac{C\rho r^{K+1}[(K+2)-(K+1)r]}
{(1-r)^2(1-\rho r^{K+1})}.
\tag{8}
$$

The maximum component of the full force error is at most $2(N-1)T_K$. A Hessian infinity-norm bound replaces this factor by $4(N-1)$ and the last denominator in (8) by its square. The saved data also compare against a direct Fourier sum. With a cutoff $M$, the corresponding full-force tail is bounded by

$$
\frac{2(N-1)C e^{-(M+1)\gamma}}
{(1-r^{M+1})^2(1-e^{-\gamma})}.
\tag{9}
$$

The Hessian bound follows by summing $m e^{-m\gamma}$ instead. These analytic truncation bounds do not include floating-point roundoff.

## Numerical point

Newton iteration uses an orthonormal real matrix $Q$ spanning $\sum_iw_i=0$, solves the complex reduced Hessian system, and backtracks to decrease the maximum force while retaining (3). The starting point is

$$
w_i=\frac{\log p}{N}\frac{N+1-2i}{2},
\qquad \delta=\frac\beta{N^2}.
\tag{10}
$$

Both solutions satisfy $w_{N+1-i}=-w_i$ to floating-point accuracy without imposing this symmetry.

| $N$ | $w_1$ | Radial span | Minimum radial gap | Source margin $\gamma$ | $\Re\mathcal L_N/N^2$ |
| --- | --- | --- | --- | --- | --- |
| 8 | $-0.227198674-0.297327984i$ | $0.454397347$ | $0.056828069$ | $0.350421234$ | $2.287237151$ |
| 16 | $-0.262470584-0.331185607i$ | $0.524941168$ | $0.028997636$ | $0.284630279$ | $2.228334152$ |

The maximum force residuals are $3.5\times10^{-14}$ and $1.1\times10^{-12}$. The reduced complex Hessian condition numbers are $3.79$ and $7.61$, with smallest singular values $132.01$ and $260.90$. Direct Fourier checks with $M=137$ and $169$ differ from the product evaluation by about $3\times10^{-14}$ in force and at most $2.6\times10^{-13}$ in Hessian entries. The coarse direct-mode force tails are below $1.5\times10^{-18}$, and the Hessian tails are below $4.9\times10^{-16}$; roundoff therefore dominates these comparisons.

A preliminary sixteen-start grid at each rank varied the initial width and imaginary slope. Eleven starts at $N=8$ and ten at $N=16$ converged to this same critical point. The remaining constrained iterations approached an ordering wall or the source-annulus boundary with nonzero force; they are failed searches, not additional saddles. This small grid does not establish uniqueness.

The saved continuation lowers $\delta$ first by a factor of ten and then to zero. At the exact scalar root, the limiting actions are

$$
\frac{\Re\mathcal L_8}{64}=2.303570140,
\qquad
\frac{\Re\mathcal L_{16}}{256}=2.232453414,
\tag{11}
$$

while the annulus margins remain $0.357094$ and $0.286279$. This continuation concerns the cleared density, which is analytic on the nested contour at the root; the scalar prefactor of the uncleared index is singular there.

## Local descending contour

Let $H=\partial_w^2\mathcal L_N$ and $H_r=Q^THQ$ at the critical point. On its fixed-radius torus, $w=w_*+iQ\theta$, the real angular Hessian is $-\Re H_r$.

| $N$ | Negative/positive angular eigenvalue count | Angular eigenvalue range | Eigenvalue range of $\Im H_r$ |
| --- | --- | --- | --- |
| 8 | $7/0$ | $[-164.825,-5.203]$ | $[131.076,472.547]$ |
| 16 | $14/1$ | $[-623.726,16.760]$ | $[258.854,1886.815]$ |

Thus $N=8$ is a local maximum of the real density action on this fixed-radius torus, whereas $N=16$ has one unstable angular direction. Both have the simple descending real plane

$$
\boxed{w=w_*+e^{i\pi/4}Q\xi,\qquad \xi\in\mathbb R^{N-1},}
\tag{12}
$$

because its real quadratic action is $-\tfrac12\xi^T(\Im H_r)\xi$. The real Hessian in all $2(N-1)$ real coordinates has inertia $(N-1,N-1)$ at both points. No global thimble intersection number has been calculated.

The plane (12) remains in the ordered source domain whenever

$$
\|\xi\|_2<\min\{\min_i\Re(w_{i+1}-w_i),\gamma\}.
\tag{13}
$$

A small supported rotation of the angular contour can therefore introduce this tangent plane while keeping all intermediate points inside the same pole-free domain. This supplies a legal local contour deformation, not a globally descending contour.

The script also bounds the third derivative of each pair term by absolute rational-function bounds. Combining those bounds with the computed positive minimum eigenvalue gives conservative descending-ball radius estimates $2.85\times10^{-4}$ and $6.30\times10^{-5}$ in the $\xi$ coordinates at the regulated points. The derivative bounds include the infinite product tail, but the eigenvalue inputs are floating-point values: these radii are diagnostics rather than interval-certified neighborhoods. The much larger margin in (13) concerns legality alone.

## Exact root cancellation constraint

Write $F_N=(t;t)_N I_N^U$ and retain the notation $E_N$ of the oriented-contour note. Their normalization is

$$
E_N=e^{-A}F_N,\qquad A=U_0(0).
\tag{14}
$$

The algebraic root identity in [hl-root.md, equation (9)](hl-root.md) gives $F_{5M+r}(\zeta)=F_r(\zeta)$, $0\le r<5$. It holds numerically for the full physical regular source on the nested contours used here: for a finite Fourier source, the nested integral is entire in its finitely many source coefficients, so equality of its formal Taylor coefficients gives equality of the numerical integrals. Normal convergence of the source in the strict annulus then passes this identity to the infinite source. The same argument applies to each fixed root jet; it does not control a jet order growing with rank.

Consequently $E_{5M}(\zeta)=e^{-A}$, and $E_{5M+1}(\zeta)=1$. In particular, the continued $N=16$ saddle has $\Re\mathcal L_{16}=571.508073911$, while its complete cleared integral is exactly $E_{16}(\zeta)=1$. Any global saddle decomposition must account for this cancellation. The exact root value alone does not determine the regulator scale $\delta=\beta/N^2$, since a growing root-jet order is not bounded by the fixed-jet identity.

The large critical actions therefore leave both contour participation and cancellation unresolved. They supply a concrete nonuniform candidate with a legal locally descending patch; they neither establish a competing pressure nor identify the geometric pressure $\pi\sqrt{15}/10$.

## Reproduction

From the repository root, the saved six-point calculation is reproduced by

```sh
uv run --with numpy --with scipy python \
    research/n4-sym-index-dressed-entropy/work/finite-beta-hl-saddle.py \
    --n 8 16 --continue-to-root \
    --output research/n4-sym-index-dressed-entropy/work/finite-beta-hl-saddle.json
```

Add `--grid` to repeat the preliminary initial-point search. The script records the scalar-prefactor modulus separately; it is excluded from $\mathcal L_N$ and is left undefined at a scalar root where that prefactor is singular.
