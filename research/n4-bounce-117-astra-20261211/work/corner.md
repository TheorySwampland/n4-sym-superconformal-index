# A sharper finite frequency scale at the endpoint

## Consequence for #117

Use the fixed-rank setup, coarse size $A$, cutoff $\Omega$, comparison cost $P$ and complex measure test of [the sector argument (1)–(2)](sector.md). One can reduce the sufficient depth from $A^{8/3}$ to a constant times $A^{5/3}$. In fact
$$
 \boxed{\displaystyle
 |H_N^\gamma(z_b)|\le D_{\rm time}/8+
       C P\exp\!\left[C\,\min(A,A^{5/2}\Omega^{-3/2})\right] .}
 \tag{1}
$$
With the same spatial assumptions, [the static estimate](#removing-the-temporal-atom) replaces $D_{\rm time}$ by $D_0$ for $\Omega\ge C A\log(2+A)$. Hence a polynomial estimate on the cost at depth $C A^{5/3}$ suffices up to the spatial constant. For the rank question one can even allow $A^{5/2}\Omega^{-3/2}=O(\log c_N)$.

Under a more concentrated ray hypothesis the depth is linear. For instance suppose all comparison frequencies lie on or below the ray of argument $-\pi/4$ in the closed fourth quadrant and the comparison has the same accuracy and cost. Then $\Omega\ge C A$ suffices for $D_{\rm time}/8+C P$. If frequencies lie in a fixed-width band about this ray one obtains the same conclusion. The one-sided condition for frequencies **below** the ray uses the strictly positive imaginary part near the chosen tip. In all cases the test itself is still an additional dynamical input.

## Corner estimate

Here is the analytic statement behind (1). Let $0<a<1$, $\rho=2-a$ and use a sector of opening $\pi a$ with vertex $z_b$, plus the fixed connected attachment to the base disk from [the earlier lemma](sector.md#a-pointwise-continuation-lemma). Require $F$ analytic and bounded by $e^A$ on a fixed full neighborhood of the tip and on the attachment, with $A\ge1$. Let $Q$ be analytic and bounded by one inside the sector and on the attachment. Assume
$$
 |F-Q|\le C(e^A+1)e^{-b\Omega}
$$
on a fixed open base disk, with $b>0$. It suffices that the sector have small fixed radius. Then
$$
 \log^+ |F(z_b)|\le C\left[1+
    \min\left(A,(A^\rho/\Omega^a)^{1/(\rho-a)}\right)\right].
 \tag{2}
$$
For $a=1$ we have $|F(z_b)|\le C$ once $\Omega\ge C' A$.

Rotate and translate the sector to $|\arg z|<\pi a/2$ with vertex zero. For $a<1$ take a small closed disk centered on the bisector whose two tangents from zero are the boundary rays. Denote its center by $z_c$ and its convex hull with zero by $K$. For $a=1$ just take a small disk internally tangent at zero. Work with
$$
 K_h=z_c+(1-h)(K-z_c),\quad
 M=\max(1,\sup_K|F|),\quad M_h=\max(1,\sup_{K_h}|F|).
$$
For $0<h<h_0$ the following estimates use constants independent of $F,Q,A,\Omega$:
$$
 \begin{aligned}
 M_h&\le1+2M\exp[-c\Omega h^{1/a}]\qquad(\Omega\ge C_0 A),\\
 M&\le M_h\exp[C_1 A h^{1/\rho}].
 \end{aligned}
 \tag{3}
$$
The important normalization is by the *actual maximum* $M$ on the inner sector, which can be far smaller than $e^A$.

For the first line, propagation along a finite chain of disks in the attachment gives $|F-Q|\le e^{-c'\Omega}$ on a disk about $z_c$ for $\Omega\ge C_0 A$, by increasing $C_0$. In the interior of $K$ the difference is at most $2M$. The harmonic measure of the central disk as seen from $K_h$ in the punctured domain is at least $c'' h^{1/a}$, with value one inside the central disk. Indeed the distance to $\partial K$ is at least $c h$. Away from zero the boundary consists of a circular arc and tangent segments with a uniform interior disk condition on compact subarcs including the joins. Comparison on interior tangent disks with the harmonic function in a concentric annulus gives a lower bound proportional to distance. Near zero the set is an exact sector. Compare to the harmonic measure of a middle part of the outer arc of a small truncated sector. The power $1/a$ maps to a half-disk and gives the lower bound $c r^{1/a}\cos(\theta/a)$ in coordinates about zero. This is at least $c' h^{1/a}$ on $K_h$ there. The subharmonic maximum principle for $\log|F-Q|$ proves the first line. No boundary value of $Q$ at zero is used.

For the second line, all boundary points of $K_h$ admit an inward sector of opening $\pi a$ and fixed depth when $a<1$, uniformly in $h$. At and near the vertex one can translate the original small sector inwards, and the remainder follows by the interior disk condition. Given a point of $K\setminus K_h$, take a nearest point of $K_h$, at distance at most $C h$. Use the complementary sector of angle $\pi\rho$ at that point. Its straight sides are bounded by $M_h$ and the circular arc by $e^A$. The power $1/\rho$ and the upper half-disk harmonic measure give the second line. For $a=1$ use three circles about $z_c$ with outer radius slightly larger than that of $K$. In particular no inward straight half-disk at a curved boundary is needed.

Now put
$$
 L=\max\{1,(A^\rho/\Omega^a)^{1/(\rho-a)}\},
 \qquad h=(K_0 L/A)^\rho
$$
for a large fixed $K_0$. When $h<h_0$, $A h^{1/\rho}=K_0 L$ and $\Omega h^{1/a}\ge K_0^{\rho/a}L$. Choose $K_0$ so $2e^{C_1 A h^{1/\rho}-c\Omega h^{1/a}}\le1/2$, then absorb the $M$ term in (3). Otherwise the trivial bound $e^A$ gives (2), as it does for $\Omega<C_0 A$. At $a=1$ take $h=1/A$ for large $A$ and increase the constant in the linear cutoff. This proves the lemma.

Apply it to $p(z)$ of [the finite-frequency formula](frequency.md), dividing by $P$ first. The same estimates as in [the sector proof](sector.md) give the base comparison on the prescribed lift, with $a=3/4$. The ordinary term $p(1-z_b)$ costs at most $P+C e^{A-\Omega}$ and can be absorbed. This gives (1).

To see the linear-depth variants, $z=x+iy$ and $\omega=u-iv$ give $|e^{-z\omega}|=e^{-xu-yv}$. On the part $x+y\ge0,\ y>0$ one has $-xu-yv\le0$ for $v\ge u$. For $|u-v|\le C_2$ the same expression is at most $C_2 y$. The comparison is bounded on a half-disk about the tip and an attachment to the original base. More generally the same argument works if an exponential weight for $(u-v)_+$ with coefficient strictly **above** $1/2$ is affordable. At coefficient exactly $1/2$ and unrestricted angles, the smaller sector of (1) is the immediate one.

## Removing the temporal atom

Here the only frequency hypothesis is $\mu((0,\Omega])\le P$ in the time representation, with the coarse size from [sector (1)](sector.md). Use the spatial hypotheses of [the midpoint argument](midpoint.md). Subtract $D_0$ throughout, and set $M=G_*(1/2,0)$, $h(r)=G_*(1/2,r)$, $\Phi(r)=G_*(0,r)$, $S(r)$ the remaining zero-frequency Fourier term. Then $|S(r)|\le M$ for real $r$, $0\le\Phi(2r)\le\Phi(r)/2$, and
$$
 \mu((0,L])\le C e^A(1+L)^6 .
$$
We prove
$$
 \boxed{\displaystyle M\le C P\qquad
      (\Omega\ge C' A\log(2+A)).}
 \tag{4}
$$

Take $n=\lceil C_3(A+\log(2+\Omega))\rceil$, and $\delta=4 n/\Omega$. For real $r>\delta$ use the probability law of the sum of $n$ independent uniforms on $[-2/\Omega,2/\Omega]$, supported in $[-\delta/2,\delta/2]$. Its Fourier multiplier is $\operatorname{sinc}^n(2\omega/\Omega)$. On this spacelike time segment the spatial representation gives
$$
 G_*(it,r)\ge\Phi(r),
$$
since the two opposite modes combine into a hyperbolic cosine. For the use with $r<1/4$ this also follows without a spectral threshold by Taylor expansion at zero. All even moments follow inductively from the nonnegative finite differences of the spatial Fourier series and analyticity in $|z|<r$. More explicitly apply Fatou to $(2-2\cos(\lambda_n t))^k/t^{2k}$ integrated in the nonnegative spectral weights. The resulting finite moments allow termwise differentiation for each $k$. The Taylor series on the imaginary axis then has nonnegative coefficients.

In the time representation the average over the uniforms of the part above $\Omega$ has modulus bounded by $C e^A(1+\Omega)^6 2^{-n}$ by dyadic summation. One may take the boundary limit from positive real part since the filter gives absolute convergence. The part up to $\Omega$ costs at most $2P$ apart from $S(r)$. Thus for $\delta<r<1/4$
$$
 0\le \Phi(r)\le M+CP.
 \tag{5}
$$
Also $\Phi(r)\le C e^A r^{-6}$ on that interval and down to zero. For the latter estimate take a circle $|z|=r/2$ through the spacelike seam and use the two physical half-strip bounds $C e^A |\Re z|^{-6}$ times $(1+4z^2/r^2)^6$ in the maximum principle.

For $|r|<1/4$ use the even holomorphy of $h$ and the bound $|h(r)|\le\Phi(|\Re r|)$ off the imaginary axis. The coarse estimate just proved and the same circle multiplier on a fixed circle give $|h|\le C e^A$ throughout $|r|\le1/8$. On $\delta\le|\Re r|$ in this disk, (5) already gives $|h|\le M+CP$. In the remaining vertical rectangle $|\Re r|<\delta,\ |\Im r|<1/16$, the harmonic measure of the horizontal edges in the central half-height is $O(e^{-c/\delta})$ by the elementary strip kernel. Consequently
$$
 |h(r)|\le (M+CP)\exp(C A e^{-c/\delta})
   \qquad(|r|\le1/32).
$$
For $\Omega\ge C' A\log(2+A)$ and sufficiently large $C'$, the exponential is absolutely bounded and $\delta$ arbitrarily small compared to a fixed constant. Indeed $(A+\log(2+\Omega))/\Omega$ decreases for $\Omega\ge1$. By Cauchy and evenness, $h(2r)\ge M-C_4 r^2(M+P)$ for small real $r$. Choose $r$ fixed with $C_4r^2<1/4$ and ensure $\delta<r$. Compare with $h(2r)\le\Phi(2r)\le(M+CP)/2$ to obtain (4). This removes the static weight as claimed in (1).
