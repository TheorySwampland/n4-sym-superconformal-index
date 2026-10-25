# Complete center-boundary suppression

Date: 2026-10-25. Batch 46, baseline `91b79cd`. The entry was reread in full. The exact global conformal-center cycle has a uniformly negligible outer boundary region at large rank. This is an estimate over every centered shape, retaining the complete physical insertion and the complete center Jacobian.

The key elementary bound is

$$
\boxed{
\mathbb P_{\mathrm{CUE}(N)}
\{|a(U)|>1-\delta\}
\le e^{3N^2}\delta^{N^2/12},
\qquad N\ge6,\quad 0<\delta\le\frac18,
}
$$

where $a(U)$ is the conformal center. A center close to the disk boundary forces a fixed fraction of the original eigenvalues into a short arc. Haar repulsion suppresses that cluster quadratically in rank. Combining this fact with the complete complex-cycle comparison of batch 45 gives an explicit outer annulus whose total variation is at most $e^{-\eta N^2}$ for any prescribed $\eta>0$.

The resulting annulus may be very thin; its width is fixed independently of rank. The estimate removes the actual boundary from the unresolved signed problem. It does not control the remaining compact middle region. No numerical computation or separate review was used.

## A large center forces an eigenvalue cluster

Use the exact center/shape decomposition of [batch 44](one-nome-conformal-center-cycle-44.md). Away from a Haar-null degeneracy set, the conformal center is unique. Write

$$
a=re^{i\varphi},\qquad
z_j=e^{i\varphi}\frac{u_j+r}{1+ru_j},\qquad
|u_j|=1,\qquad\sum_{j=1}^Nu_j=0.
\tag{1}
$$

Let $k$ count the $u_j$ with $\operatorname{Re}u_j\ge-1/2$. Since the real parts sum to zero,

$$
0=\sum_j\operatorname{Re}u_j
\le k-\frac{N-k}{2}
$$

with a harmless limiting interpretation for the strict complementary inequality. Hence

$$
k\ge\left\lceil\frac N3\right\rceil.
\tag{2}
$$

For every such point,

$$
\left|\frac{u+r}{1+ru}-1\right|
=(1-r)\frac{|u-1|}{|1+ru|}
\le\frac4{\sqrt3}(1-r)<3(1-r),
\tag{3}
$$

because $|1+ru|^2\ge1+r^2-r\ge3/4$. Therefore $r>1-\delta$ forces at least $k_N=\lceil N/3\rceil$ original unit-circle eigenvalues into the chord disk

$$
|z-e^{i\varphi}|<3\delta.
\tag{4}
$$

This implication uses only the exact constraint $P_1(u)=0$. It imposes no bound on individual higher moments and does not restrict the centered shape to an even or finite-degree density.

## Haar probability of the cluster

Choose $Q=\lceil2\pi/\delta\rceil\le7/\delta$ equally spaced angular centers. Every point on the circle is within angular distance at most $\delta$ of one of them. Thus the event (4) implies that $k_N$ eigenvalues lie within chord distance $4\delta$ of one grid center.

Each resulting arc has normalized angular length at most $2\delta$. Indeed, for an angular difference $|t|\le\pi$, the inequality $|e^{it}-1|\ge2|t|/\pi$ gives $|t|\le2\pi\delta$. The distance between any two points in that arc is at most $8\delta$.

For a fixed one of these arcs $I$ and a fixed set of $k$ labeled particles in it, use the Weyl density

$$
\frac1{N!}|\Delta(z)|^2
\prod_{j=1}^N\frac{d\theta_j}{2\pi}.
$$

The cluster pairs have distance at most $8\delta$, and all other pairs have distance at most $2$. Consequently

$$
|\Delta(z)|^2
\le2^{N(N-1)}(4\delta)^{k(k-1)}.
\tag{5}
$$

Integrating the selected particles over $I$, taking the union over the $\binom Nk$ choices, and using $\binom Nk/N!\le2^N$ gives

$$
\mathbb P\{\text{at least }k\text{ particles in }I\}
\le2^{N^2+2k(k-1)+k}\delta^{k^2}
\le2^{3N^2}\delta^{k^2}.
\tag{6}
$$

No independence of the particle positions has been used. The factor $\delta^{k(k-1)}$ comes from their mutual Haar repulsion.

Taking the union over the $Q$ grid arcs yields the useful finite-rank form

$$
\boxed{
\mathbb P\{|a(U)|>1-\delta\}
\le7\,2^{3N^2}\delta^{k_N^2-1}.
}
\tag{7}
$$

For $N\ge6$, one has $k_N^2-1\ge N^2/12$ and $7\,2^{3N^2}\le e^{3N^2}$. This proves

$$
\boxed{
\mathbb P\{|a(U)|>1-\delta\}
\le\exp\left[N^2\left(3+\frac1{12}\log\delta\right)\right].
}
\tag{8}
$$

The constants are deliberately conservative. Their positivity and rank independence are the properties needed below.

## Transfer to the entire complex center cycle

Retain the complete smooth profile from [global center transport](one-nome-global-center-transport-45.md), with $Y=49/100$, local phase $\psi_0=-\tfrac12\arg(1-f_1)$, and

$$
J=\sup_{0\le r\le1}|1+ir\psi'(r)|<\infty,
\qquad
\eta_* =\operatorname{arsinh}\frac{Y}{2\cos(\psi_0/2)}.
$$

The profile gives the explicit bound

$$
J\le J_0:=\sqrt{1+\max\{\tan^2\psi_0,Y^2\}}.
$$

More generally, the proof below applies to any smooth admissible profile with $0\le\psi\le\psi_0$, height at most $Y$, and an explicit bound $J\le J_\sharp$. For the displayed batch-45 profile take $J_\sharp=J_0$. Only the Jacobian on the outer annulus is needed in (12). Thus the [certified interior-shell phase patch](one-nome-all-shape-center-shell-46.md), supported near $r=\sqrt{13}/12$, leaves this boundary constant unchanged for $\delta\le1/8$. Its positive reference center distribution is also unchanged.

Indeed, with $u=2r\sin\psi_0/[Y(1-r^2)]$, direct differentiation of that profile yields

$$
|r\psi'(r)|=
\frac{u^2\sqrt{\sin^2\psi_0+Y^2u^2}}
{(1+u^2)\sqrt{\cos^2\psi_0+u^2}}
\le\max\{\tan\psi_0,Y\}.
$$

Let $W_N(r,\varphi,w)$ be its original positive center weight, and $F_N(r)$ its integral over angle and centered shapes. The exact decomposition identifies the radial tail with the probability just bounded:

$$
\int_{1-\delta}^1rF_N(r)\,dr
=\mathbb P_{\mathrm{CUE}(N)}\{|a(U)|>1-\delta\}.
\tag{9}
$$

For the physical full insertion

$$
G_{\rm full}(z)=\mathcal C^N
\prod_{i<j}\frac{W(z_i/z_j)}{H(z_i/z_j)},
\qquad
\mathcal C=\exp\left(\sum_{m\ge1}\frac{f_m}{m}\right),
$$

the expectation is the complete trace-form partition function $Z_N(f_1)$. The center comparison from batch 45 is

$$
|\Phi_{G_{\rm full}}(c,c;w)|
\le C_{N,Y}M_{N,Y}W_N,
$$
$$
C_{N,Y}=(1+Y^2)^{(N^2-2)/2}e^{2N^2\eta_*},\qquad
M_{N,Y}\le|\mathcal C|^N V_Y^{N(N-1)/2}.
\tag{10}
$$

All physical factors, including their zeros, remain in this comparison. For clarity, a completely explicit convergent product for the last constant is obtained with $A_Y=e^{2\operatorname{arsinh}Y}$:

$$
V_Y=
\prod_{n\ge1}(1+A_Y|p|^n)^2(1+A_Y|q|^n)^2
\prod_{a,b\ge0}
\left[
\frac{1+A_Y|\xi|^2|p|^a|q|^b}
{1-A_Y|\xi||p|^a|q|^b}
\right]^6.
\tag{11}
$$

The physical pole clearance $2\operatorname{arsinh}Y<\theta$ makes every denominator positive. Hence $V_Y$ is finite and greater than one.

Denote by $\mathcal Z_N^{\rm out}(\delta)$ the portion of the exact transported center integral with $1-\delta<r<1$. Its total variation obeys

$$
\operatorname{TV}_{\rm out}(\delta)
\le J C_{N,Y}M_{N,Y}
\int_{1-\delta}^1rF_N(r)\,dr.
\tag{12}
$$

This estimate includes every shape in that annulus, both first-mode directions, and the exact center Jacobian. In particular it is not an estimate at a selected density.

Put

$$
\mathcal A_Y=
3+\frac12\log(1+Y^2)+2\eta_*
+\frac12\log V_Y+\log_+|\mathcal C|+\log J_\sharp,
\qquad \log_+x=\max(0,\log x).
\tag{13}
$$

Here $J\ge1$, and every quantity in $\mathcal A_Y$ is explicit and independent of rank. Combining (8)--(13) proves the actual all-shape estimate

$$
\boxed{
|\mathcal Z_N^{\rm out}(\delta)|
\le\operatorname{TV}_{\rm out}(\delta)
\le\exp\left[N^2\left(\mathcal A_Y+\frac1{12}\log\delta\right)\right],
\quad N\ge6,\quad0<\delta\le\frac18.
}
\tag{14}
$$

In particular, for any prescribed $\eta>0$, choose the fixed width

$$
\delta_\eta=\exp[-12(\mathcal A_Y+\eta)].
$$

Since $\mathcal A_Y\ge3$, this width is smaller than $1/8$, and

$$
\boxed{
\operatorname{TV}_{\rm out}(\delta_\eta)\le e^{-\eta N^2}
\quad\text{for every }N\ge6.
}
\tag{15}
$$

The fixed physical Cartan normalization and the fixed stable-index normalization do not change this $N^2$ rate. If an exact prefactor-free inequality is wanted for either normalized observable at every rank, its fixed modulus can be included in $\mathcal A_Y$ before choosing $\delta_\eta$.

## Consequence for the remaining center problem

At any desired exponential precision, the actual global physical integral may now be restricted to the compact center range $r\le1-\delta_\eta$. The discarded outer annulus has the complete bound (15); no Gaussian replacement of its centered-shape distribution was made.

This estimate combines on one actual cycle with the [certified full-shape shell bound](one-nome-all-shape-center-shell-46.md). On that note's phase-patched cycle, remove the shell $|r-\sqrt{13}/12|\le10^{-6}$ and the outer annulus $r>1-\delta_\eta$. If $\mathcal Z_N^{\rm rem}$ denotes the full signed integral over the remaining radii, then

$$
\boxed{
|Z_N(f_1)-\mathcal Z_N^{\rm rem}|
\le C N^4e^{-0.02N^2}+e^{-\eta N^2},\qquad N\ge6.
}
\tag{16}
$$

The phase patch is supported near radius $\sqrt{13}/12$, so the original profile and its Jacobian bound $J_0$ remain unchanged on the outer annulus. Every transition region of the patch remains in $\mathcal Z_N^{\rm rem}$. Equation (16) is therefore a controlled removal of two complete regions, with no omitted joining piece.

This distinction matters because the [exactly contracted Gaussian surrogate](conformal-dirichlet-signed-gaussian-46.md) of the center distribution diverges at $r=1$ at each fixed rank. Such a divergence does not describe the exact center measure: the constraint $P_1=0$ and finite-rank Haar repulsion force the cluster penalty proved above. Its [complete-profile Gaussian certificate](centered-gaussian-profile-46.md) may instead be used on the fixed compact disk supplied by (15) for the original unpatched profile. Transferring that Gaussian contraction to the exact shape integral is a separate question; its numerical certificate is not silently applied to the patched profile in (16).

The bound is not asserted for an arbitrary visibly large outer annulus, such as $r>0.9$. The explicit product majorant may make $\delta_\eta$ very small. Its role is to remove the genuine boundary uniformly in rank, leaving a compact middle-center problem where a full-mode shape bound or a signed comparison is still required. The physical endpoint pressure remains unresolved.
