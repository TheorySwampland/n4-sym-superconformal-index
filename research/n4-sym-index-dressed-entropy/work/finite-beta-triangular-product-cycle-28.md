# A physical product cycle through the triangular configuration

Date: 2026-10-23. The triangular midpoint construction admits a smaller tilt with a better force error and an explicit pole-free physical cycle. At every sufficiently large integer rank, the complete regulated force at the new configuration is $O(N^{-1/2}\log N)$, and its complete pair action tends to $S_0$; a logarithmically refined tilt improves both errors to \(O(\sqrt{\log N/N})\). A fifth-periodic common radial graph contains the configuration and deforms from the unit circle without crossing any pole of the full elliptic-gamma density. Its projection gives an exact determinant-one cycle with nonvanishing holomorphic volume. Changing one coordinate on the product representative leaves all pair ratios between the other coordinates unchanged. A polynomially small trace-section patch has a nonzero signed integral with quadratic rate \(\Re S_0\).

The same geometric criterion places the previously certified exact critical points at ranks $16,32,64$ on such physical cycles. This is inclusion in an explicitly homologous cycle, not a nonzero Lefschetz intersection number, global dominance theorem, or lower bound for the complete signed integral. All new deductions await separate independent review.

## Full physical divisor criterion

Keep the original benchmark and regulator:

\[
\beta=\frac\pi{\sqrt{15}},\qquad \gamma=\frac\pi5,\qquad
p=e^{-\beta-i\gamma},\qquad
t=e^{-\delta+2i\gamma},\qquad
v=e^{-\beta+\delta/2+3i\gamma},\qquad
\delta=\frac\beta{N^2}.
\tag{1}
\]

The full pair factor is

\[
W_\delta(x)=
\frac{\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)
\Gamma_e(vx;p,p)^2\Gamma_e(v/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)}.
\tag{2}
\]

The vector factor equals $-x^{-1}\theta_p(x)^2$, so it has no pole on $\mathbb C^\times$. The elliptic-gamma product shows that every possible remaining pair pole lies at

\[
x=(tp^k)^{\pm1}\quad\hbox{or}\quad x=(vp^k)^{\pm1},\qquad k\ge0.
\tag{3}
\]

The multiplicities and possible cancellations do not enlarge this list. In particular, no truncation to the scalar Cauchy factor is made.

Let $h:\mathbb R\to\mathbb R$ be continuous, piecewise smooth, and $2\gamma$-periodic. Define

\[
\Gamma_{u h}=\{e^{u h(\theta)+i\theta}:\theta\in\mathbb R/(2\pi\mathbb Z)\},
\qquad 0\le u\le1,
\tag{4}
\]

and put

\[
B_h=\sup_\theta|h(\theta+\gamma)-h(\theta)|.
\tag{5}
\]

Then the following sufficient criterion preserves the complete physical density:

\[
\boxed{B_h<\beta-\delta/2
\quad\Longrightarrow\quad
\Gamma_{u h}^{,N}\text{ avoids every pair pole for every }0\le u\le1.}
\tag{6}
\]

To prove it, a pole with base $a=tp^k$ or $vp^k$ requires an angular difference $-\arg a$ modulo $2\pi$, and a logarithmic radial difference $-\log|a|>0$. Modulo the graph period $2\gamma$, the angular difference is either (0) or $\gamma$. At shift zero the graph-height difference vanishes. At shift $\gamma$ its absolute value is at most $uB_h$. The full base list is

| Base | Radial cost | Phase modulo $2\gamma$ |
| --- | --- | --- |
| $tp^{2j}$ | $\delta+2j\beta$ | $0$ |
| $tp^{2j+1}$ | $\delta+(2j+1)\beta$ | $\gamma$ |
| $vp^{2j}$ | $(2j+1)\beta-\delta/2$ | $\gamma$ |
| $vp^{2j+1}$ | $(2j+2)\beta-\delta/2$ | $0$ |

The smallest radial cost at half period is $\beta-\delta/2$, attained by $v$. This proves (6), including both inverse orientations in (3). The scalar zero-shift cost is the positive original $\delta_N$; it is not set to zero during the homotopy. Compactness gives a pole-free neighborhood of each finite-rank homotopy. Vector zeros are harmless for this contour statement.

The scalar nesting criterion in [the common-contour note](finite-beta-scalar-contour-rigidity.md) gives only the fifth-periodicity requirement in the zero-regulator limit. Equation (6) additionally retains the nearest regular chiral family and every descendant. It is the latter condition that must be checked before using an independent common contour for the full physical source.

## Sharper quantile quadrature

Write $T(s)=(1-|s|)_+$, let $Q_T$ be its quantile function, and set

\[
s_i=Q_T\!\left(\frac{i-1/2}{N}\right),\qquad
\mu_N=\frac1N\sum_i\delta_{s_i},\qquad d\mu=T(s)\,ds.
\tag{7}
\]

The midpoint construction has the exact cumulative-discrepancy bound

\[
\sup_x|\mu_N(({-\infty},x])-\mu(({-\infty},x])|\le\frac1{2N}.
\tag{8}
\]

For an absolutely continuous complex function $f$ on $[-1,1]$, integration by parts therefore gives

\[
\left|\int f\,d(\mu_N-\mu)\right|
\le\frac1{2N}\int_{-1}^1|f'(y)|\,dy.
\tag{9}
\]

The endpoint term vanishes because both measures have the same total mass and support. The estimate applies to complex $f$ directly by the integral triangle inequality.

The full force is $F_\delta(r)=\partial_r\log W_\delta(p^r)$. As in [the quantile theorem](finite-beta-triangular-quantile-configuration.md), remove its diagonal pole and write

\[
e^{i\eta}F_\delta(e^{i\eta}s)=\frac2s+R_{\delta,\eta}(s).
\tag{10}
\]

On the fixed real difference interval $[-2,2]$, the singular terms of $R$ are $2/(s-ke^{-i\eta})$ for $k=\pm1,\pm2$, with a uniformly holomorphic remainder. For a nonreal $z$,

\[
\int_\mathbb R\left|\frac{d}{dy}\frac1{x-y-z}\right|\,dy
=\int_\mathbb R\frac{dy}{|x-y-z|^2}
=\frac\pi{|\operatorname{Im}z|}.
\tag{11}
\]

For sufficiently small positive $\eta$, equations (9)--(11) give, uniformly in $x\in[-1,1]$ and $0\le\delta\le\beta/4$,

\[
\left|\int R_{\delta,\eta}(x-y)\,d(\mu_N-\mu)(y)\right|
\le\frac C{N\eta}.
\tag{12}
\]

The omitted $j=i$ term is zero because $R_{\delta,\eta}$ is odd. This replaces the earlier Lipschitz/Wasserstein estimate $C/(N\eta^2)$; the improvement comes from integrating the derivative of the off-axis Cauchy pole before bounding it.

The already proved diagonal principal-value estimate is $O(N^{-1/2})$, uniformly through the outermost quantile. The exact full-source positive-tilt boundary force has continuum error $O(\eta\log(1/\eta))$, by [the boundary-force theorem](finite-beta-triangular-boundary-force-26.md). Consequently

\[
\boxed{
\max_i\left|\frac1N\sum_{j\ne i}
e^{i\eta}F_{\delta_N}(e^{i\eta}(s_i-s_j))\right|
\le C\left[\eta\log(1/\eta)+N^{-1/2}+\frac1{N\eta}\right].}
\tag{13}
\]

This argument keeps every physical source mode. The smaller tilt hierarchy below is thus available without degrading the force error.

## An all-rank common graph

Choose

\[
\eta_N=\frac\gamma{2\beta\sqrt N},\qquad
r_i=e^{i\eta_N}s_i,\qquad z_i=p^{r_i}.
\tag{14}
\]

Symmetry gives $\sum_i r_i=0$ at every integer rank, including odd rank. Since $\max_i|s_i|=a_N=1-N^{-1/2}$, all $z_i$ lie on the straight radial arc

\[
h(\theta)=k_N\theta,\qquad |\theta|\le A_N,
\tag{15}
\]

where

\[
\begin{aligned}
A_N&=a_N(\gamma\cos\eta_N+\beta\sin\eta_N),\\
k_N&=\frac{\beta\cos\eta_N-\gamma\sin\eta_N}
{\gamma\cos\eta_N+\beta\sin\eta_N}>0.
\end{aligned}
\tag{16}
\]

Indeed $\arg z_i=-(\gamma\cos\eta_N+\beta\sin\eta_N)s_i$ and $\log|z_i|=-(\beta\cos\eta_N-\gamma\sin\eta_N)s_i$. No phase wrapping occurs on this arc.

The arc lies strictly inside one fifth-sector. Writing $d=N^{-1/2}$ and using $\sin\eta\le\eta$, $\cos\eta\le1$,

\[
A_N\le\gamma(1-d)(1+d/2),\qquad
\gamma-A_N\ge\frac\gamma{2\sqrt N}.
\tag{17}
\]

Set \(A_N'=A_N+\gamma/(8\sqrt N)<\gamma\), extend the same linear arc to \(|\theta|\le A_N'\), and complete it to a $2\gamma$-periodic graph by the single linear segment from $(A_N',k_NA_N')$ to $(2\gamma-A_N',-k_NA_N')$. Equivalently, use the odd graph on $[-\gamma,\gamma]$, with $h(\pm\gamma)=0$, and extend periodically. The original nodes are now a distance at least \(\gamma/(8\sqrt N)\) inside the linear arc. Its two possible slopes are

\[
k_N\quad\hbox{and}\quad-\frac{k_NA_N'}{\gamma-A_N'}.
\tag{18}
\]

Since both slopes are at most $k_N$, every integral of $h'$ over an interval of length $\gamma$ is at most $k_N\gamma$. The integral over its complementary half period is the negative of that integral. Thus

\[
B_h\le k_N\gamma.
\tag{19}
\]

There is a strict quantitative full-source margin. The exact identity is

\[
\beta-\gamma k_N
=\frac{(\beta^2+\gamma^2)\sin\eta_N}
{\gamma\cos\eta_N+\beta\sin\eta_N}.
\tag{20}
\]

For $N\ge2$, one has $\eta_N<1/3$, $\sin\eta_N\ge3\eta_N/4$, and the denominator is at most $3\gamma/2$. Since $\gamma^2=3\beta^2/5$,

\[
\beta-\gamma k_N\ge\frac{2\beta}{5\sqrt N}.
\tag{21}
\]

Also $\beta/(2N^2)<\beta/(5\sqrt N)$ for $N\ge2$. Hence

\[
\boxed{
\beta-\frac{\delta_N}2-B_h
\ge\frac\beta{5\sqrt N}>0.}
\tag{22}
\]

Equations (6) and (22) prove a pole-free deformation from the original product gauge torus through the configuration (14), at its actual regulator. The periodic connectors and all four rotated copies remain in this cycle; none is discarded.

The graph is Lipschitz with $\operatorname{Lip}h=O(\sqrt N)$, by (17)--(18). If a smooth representative is desired, smooth only in sufficiently small neighborhoods of its corners, preserving oddness and periodicity and leaving the graph exactly linear near every specified node. The uniform perturbation can be less than $\beta/(40\sqrt N)$, which preserves a strict version of (22). Equivalently, the piecewise smooth cycle itself follows by approximation inside its strict pole clearance.

From (13), the new configurations obey

\[
\boxed{
\max_i\left|\frac1N\sum_{j\ne i}F_{\delta_N}(r_i-r_j)\right|
=O(N^{-1/2}\log N).}
\tag{23}
\]

The action estimate already proved in the quantile note applies whenever $\eta>0$ is small:

\[
|\mathcal A_{N,\eta}-S_{\delta_N}|
\le C\left[\eta\log(1/\eta)+N^{-1/2}
+N^{-1}\log(N+1)+(N\eta)^{-1}\right].
\tag{24}
\]

It therefore gives $\mathcal A_{N,\eta_N}=S_0+O(N^{-1/2}\log N)$, with $\Re S_0=\pi\sqrt{15}/10$. This is the complete pair action at the included configuration. The positive-tilt prescription is the physical lower-sector prescription derived in the boundary-force note; the general collinear-saddle background is [Choi–Jeong–Kim–Lee, section 3](https://arxiv.org/html/2111.10720v2#S3).

There is also a useful rate refinement. Replace (14) by
\(\widetilde\eta_N=\gamma/[2\beta\sqrt{N\log(N+1)}]\). Equations (13) and (24) give force and action errors \(O(\sqrt{\log N/N})\). The arc-fit proof (17) is unchanged, and (20) supplies full-source half-period clearance at least \(\beta/[5\sqrt{N\log(N+1)}]\) for every sufficiently large \(N\). Thus the same physical-cycle and local-integral constructions below apply to this refined hierarchy as well. The simpler choice (14) retains the explicit bound (22) for all \(N\ge2\).

## Exact determinant-one cycle

Let the original maximal torus be

\[
\mathbb T_{SU}=\{\boldsymbol\theta\in(\mathbb R/2\pi\mathbb Z)^N:
\sum_i\theta_i=0\pmod{2\pi}\}.
\tag{25}
\]

For any graph satisfying (6), define on this torus

\[
\bar h(\boldsymbol\theta)=\frac1N\sum_jh(\theta_j),\qquad
Z_i(u,\boldsymbol\theta)
=\exp\{u[h(\theta_i)-\bar h(\boldsymbol\theta)]+i\theta_i\}.
\tag{26}
\]

Then $\prod_iZ_i=1$ exactly. Its angular projection is the identity on the original torus, so it is an embedded closed cycle, and it starts at the original $SU(N)$ gauge cycle. Moreover

\[
\frac{Z_i}{Z_j}
=e^{u[h(\theta_i)-h(\theta_j)]+i(\theta_i-\theta_j)}.
\tag{27}
\]

Thus the complete pole proof for the independent product graph applies unchanged. At the configuration (14), $\sum_i\theta_i=\sum_i h(\theta_i)=0$, so (26) contains the exact specified determinant-one point, with no additional common rescaling.

The trace-section Jacobian also stays nonzero. Let $H=\{x\in\mathbb R^N:\sum_i x_i=0\}$, $P$ its orthogonal projection, and $D=\operatorname{diag}(h'(\theta_i))$. The complex eigenangle differential of (26), in one fixed real orthonormal basis of $H$, is

\[
J_H=I_H-iu(PD)|_H.
\tag{28}
\]

The compression $(PD)|_H$ is a real selfadjoint operator, since $\langle x,PDy\rangle=\langle x,Dy\rangle$ for $x,y\in H$. Its eigenvalues $\lambda_j$ are real and bounded in absolute value by $L=\operatorname{Lip}h$. Consequently

\[
\boxed{
1\le|\det J_H|
=\prod_{j=1}^{N-1}\sqrt{1+u^2\lambda_j^2}
\le(1+L^2)^{(N-1)/2}.}
\tag{29}
\]

For (18), this costs $O(N\log N)$ in logarithmic modulus. The same statement holds almost everywhere before smoothing. In any other fixed independent trace coordinate, the reference change-of-basis factors cancel between the deformed and original volume forms.

The full density is a holomorphic top form on a neighborhood of this pole-free homotopy. Stokes' theorem gives the exact finite-rank identity

\[
\boxed{
\int_{\mathbb T_{SU}}\Omega_{N,\delta_N}
=\int_{\mathcal C_{N,h}}\Omega_{N,\delta_N},}
\tag{30}
\]

including its original Cartan and Weyl normalization. No $U(1)$ factor or replacement gauge group is introduced. The proof uses the original Weyl torus; the vector zeros already encode its Haar factor in the pair density.

## A signed local contribution

The same representative gives an actual nonzero integral over a small trace-section patch. This strengthens the pointwise action statement without estimating the complementary current.

Let \(\theta_i^*\) be the angles of (14), put \(\varepsilon_N=N^{-5}\), and use independent real coordinates

\[
\theta_i=\theta_i^*+\xi_i\quad(i<N),\qquad
\theta_N=\theta_N^*-\sum_{i<N}\xi_i,\qquad
|\xi_i|\le\varepsilon_N.
\tag{31}
\]

Every angular displacement is at most \(N\varepsilon_N\), which is smaller than the linear-arc margin above. Thus \(h(\theta_i)=k_N\theta_i\) throughout this patch and \(\bar h=0\). In these coordinates the holomorphic torus volume is exactly

\[
\prod_{i<N}\frac{dZ_i}{2\pi iZ_i}
=\left(\frac{k_N+i}{2\pi i}\right)^{N-1}
\prod_{i<N}d\xi_i.
\tag{32}
\]

Its phase is constant; there is no varying Jacobian estimate in the following argument.

The full physical density has a coherent logarithm on a complex neighborhood of this patch. At its center, \(|s_i-s_j|\ge|i-j|/N\) gives distance at least \(1/N\) from the diagonal vector zero. For every nonzero integer \(k\), the line \(e^{i\eta_N}\mathbb R\) is a distance \(|k|\sin\eta_N\) from \(k\). Hence internal vector zeros have distance at least \(cN^{-1/2}\), and all vector zeros together have distance at least \(c/N\). Every chiral divisor stays outside the fixed horizontal strip from the boundary-force theorem when \(N\) is large.

The trace-coordinate perturbations in (31) move a pair difference by \(O(N\varepsilon_N)\), so these clearances persist on the entire complex coordinate box of the same radius. The full force there satisfies \(|F_{\delta_N}(r_i-r_j)|\le CN\), by its integer-pole decomposition and uniformly bounded holomorphic remainder. Each independent \(\xi_i\) changes only \(r_i\) and \(r_N\), with bounded derivatives. It follows that

\[
\left|\partial_{\xi_i}\log\prod_{j<\ell}
W_{\delta_N}(Z_j/Z_\ell)\right|\le CN^2,
\qquad
\sup_{\rm box}\left|\log\frac{\mathcal W_N(\boldsymbol Z)}
{\mathcal W_N(\boldsymbol z^*)}\right|
\le CN^3\varepsilon_N=O(N^{-2}).
\tag{33}
\]

This is an estimate on the entire analytic pair product, not on its individual signed series coefficients. No derivative of a logarithm is taken through a vector zero.

Let \(I_{1,\delta_N}=(p;p)_\infty^2\Gamma_e(t;p,p)\Gamma_e(v;p,p)^2\), and include the original \(SU(N)\) Weyl factor. The local physical subcurrent \(\mathcal Q_N\) determined by (31) consequently has

\[
\boxed{
\int_{\mathcal Q_N}\Omega_{N,\delta_N}
=\frac{I_{1,\delta_N}^{\,N-1}}{N!}
\prod_{i<j}W_{\delta_N}(z_i^*/z_j^*)
\left(\frac{k_N+i}{2\pi i}\right)^{N-1}
(2\varepsilon_N)^{N-1}
\,[1+O(N^{-2})].}
\tag{34}
\]

The leading factor is nonzero. The Cartan factor has a finite nonzero limit as \(\delta_N\downarrow0\), and the volume, Weyl normalization, and constant Jacobian have logarithmic size \(O(N\log N)\). Equation (24) therefore proves

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\left|\int_{\mathcal Q_N}\Omega_{N,\delta_N}\right|
=\Re S_0=\frac{\pi\sqrt{15}}{10}.}
\tag{35}
\]

The patch is a subcurrent of the physical Haar-homologous cycle (30), including the exact trace constraint and its physical source. It is not a closed cycle and does not give a lower bound for the integral over its complement plus itself. The complementary current could have the same exponential rate and cancel it.

## The certified finite-rank critical point

The exact reflected critical points of [the rank-$16,32,64$ theorem](finite-beta-triangular-stationary-point-27.md) also satisfy a robust graph criterion. For each saved root $r_i=x_i+iy_i$, use

\[
\theta_i=-\gamma x_i-\beta y_i,\qquad
H_i=-\beta x_i+\gamma y_i.
\tag{36}
\]

Sort these angles inside $(-\gamma,\gamma)$ and interpolate the heights cyclically with period $2\gamma$. The maximum in (5) for a piecewise linear graph occurs among its nodes and their half-period translates. The [Arb calculation](finite_beta_triangular_product_cycle.py) and [certificate](finite_beta_triangular_product_cycle.json) enclose these finitely many values and every interpolation branch.

The pre-existing critical-point theorem gives a complex-polydisk radius $R=10^{-9}$ around the saved centers. Therefore the angular and height shifts of each true node are bounded by

\[
d_\theta,d_H\le(\beta+\gamma)R.
\tag{37}
\]

Let $h_0$ be the saved-center interpolant and $L_0$ its Lipschitz constant. The piecewise linear coordinate map carrying each saved angular node to the true node differs from the identity by at most $d_\theta$. Interpolation in this transported parameter changes the height by at most $d_H$. Thus the true interpolant satisfies

\[
\|h-h_0\|_\infty\le d_H+L_0d_\theta,
\qquad
B_h\le B_{h_0}+2(d_H+L_0d_\theta).
\tag{38}
\]

The certificate also verifies node-order preservation. The resulting strict half-period margins are larger than $0.10059$, $0.04728$, and $0.03422$, respectively. A smooth graph through the actual nodes can be obtained by local interpolation with arbitrarily small uniform change, preserving these open inequalities and reflection symmetry. Equations (26)--(30) then place each exact critical point on a smooth physical determinant-one cycle. This uses the earlier existence theorem as input; it performs no new stationary solve and makes no inference about a rank limit from those three points.

## What the new representative supplies

The common graph removes one specific difficulty of the shared-cutoff representative in [the coupled-contour theorem](finite-beta-coupled-regular-source.md): moving one angular coordinate no longer returns every other radius to the unit circle. By (27), every untouched pair ratio stays exactly fixed, even after enforcing determinant one. The periodic connectors, rotated copies, and all mixed populations are still present and must be estimated.

The approximate critical configuration, its pointwise action, and the signed local contribution (34)--(35) are now available together at every rank on an explicit physical representative. The known exact finite-rank points have the same inclusion property. A local signal can be inserted into a homologous cycle without surviving cancellation against the rest. In particular, this note establishes neither a nonzero thimble coefficient nor an integrated Gaussian lower bound for a complete saddle sector. Uniform nonlinear stationarity, the complete local fluctuation measure, and the signed contribution of the independent-contour population sum remain necessary before asserting a pressure or coefficient-window result.
