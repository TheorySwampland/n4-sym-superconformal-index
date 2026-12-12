# A finite contour at the critical frequency angle

## Result

The [real-frequency formula](frequency.md) retains cancellations between contributions of exponentially large magnitude. Here is a way of using a complex-frequency description up to a *finite* cutoff. The critical ray can be used exactly. There is no need to assume an open wedge of decay past that ray, an infinite convergent pole sum, or convergence of a Fourier integral after substituting the bounce time. There is an unknown rank estimate on the required finite deformation.

Use $g(z)=z^{-6}H(z)=D_{\rm time}+p(z)+p(1-z)$ and its positive-frequency spectral measure $d\mu$ as in [frequency](frequency.md). Let $z_b=(-1+i)/2$ and define a coarse size
$$
 A=1+\log\big(2+M_N(49/50)\big).
$$
The cutoff needed below is a power of $A$, not of $M$. Instead of using the partial sum norm one may take any $A\ge1$ with the following bounds for an absolute fixed $C$:
$$
 |p(z)|\le C e^A\quad(z\in U),\qquad
 g(s)\le C e^A s^{-6}\quad(0<s\le1/2),\qquad
 U=\{1/5<|z|<9/10,\quad \Im z>0\}.
\tag{1}
$$
Here $p$ on $U$ is the lift $z^{-6}H(z)-D_{\rm time}-p(1-z)$, which agrees with the initial germ on the overlap. Partial summation on the radial cover and positivity of the physical measure give (1) with the stated $A$. An exponential bound on a radial exterior norm also suffices by [the vacuum estimate](vacuum.md).

Fix a small disk $V$ of radius $1/100$ around $z_*=1/10+i/2$ and a constant $a>0$. For some $\Omega\ge1$ and $P\ge1$ make the following two **finite** estimates.

1. $\mu((0,\Omega])\le P$.
2. There is a complex measure $\nu$ in the closed fourth quadrant $\Re\omega\ge0,\ \Im\omega\le0$ such that
   $$
   \begin{aligned}
   \int e^{(\Re\omega+\Im\omega)_+/2}\,|d\nu(\omega)|&\le P,\\
   \sup_{z\in V}\left|\int_{0<\omega\le\Omega} e^{-z\omega}d\mu(\omega)
           -\int e^{-z\omega}d\nu(\omega)\right|&\le P e^{-a\Omega}.
   \end{aligned}
   \tag{2}
   $$
   It suffices to work with $|\omega|\le\Omega$ in this representation. The weight is one on and below $\arg\omega=-\pi/4$. For poles above that ray the weight is the actual growing exponential at $z_b$, with **no additional** fixed angular margin.

There are constants independent of rank with
$$
 \boxed{\displaystyle
 |H_N^\gamma(z_b)|\le D_{\rm time}/8+
 C P\exp\left[C\, A^{8/5}\Omega^{-3/5}\right].}
\tag{3}
$$
If $\Omega\ge A^{8/3}$ one can replace the exponential by a constant. Under the spatial hypotheses of [midpoint](midpoint.md), for this last range of cutoffs one has the stronger
$$
 \boxed{\displaystyle
 |H_N^\gamma(z_b)|\le D_0/8+C P .}
\tag{4}
$$
In particular with clustering the static temporal weight needs no independent estimate. Strictly speaking $P$ in (2) need not be small. For a polynomial conclusion the relevant requirement is $P=O(c_N^p)$ with $\Omega$ as above. We have not proved (2) for the prescribed SYM sequence.

## Why the finite test can use a contour

For instance, suppose the positive spectral measure up to a cutoff has a density admitting contour deformation from the positive real line to $\arg\omega=-\pi/4$. Include the deformed density times $d\omega$ and the signed residue or cut contributions in $\nu$. The closing arc has $\Re(z\omega)\ge c\Omega$ for $z\in V$ when its radius is $\Omega$, since both parts of $z$ are strictly positive there. Thus polynomial variation there is harmless. The same holds for a closing contour of comparable radius inside the quadrant. Enforce the first inequality of (2) on the retained pieces, including all crossed singularities with their actual weights. For example a bounded-width displacement from the critical ray toward the real axis costs just a constant, while a logarithmic displacement can cost a power. A loss of order $e^{b\Omega}$ from a cut cannot silently be included in a polynomial $P$.

One may keep a low-frequency portion with no continuation in $\nu$ on the real axis itself, paying its displayed weight. No analytic density is necessary for the statement (2). If higher-order pole derivatives appear, the analytic argument below only needs a holomorphic approximation with the bounds in (5). Finite derivatives of a kernel at $|\omega|\le\Omega$ can be accommodated at a polynomial cost if their order is fixed and the corresponding weighted strengths are controlled. These qualifications matter for the local observable after all spatial momenta have been included. A fixed-momentum large-frequency WKB calculation does not give (2).

## A pointwise continuation lemma

Set
$$
 \mathcal W=\{z_b+r e^{i\theta}:r>0,\ -\pi/4<\theta<\pi/2\}.
$$
For $z\in U\cap\mathcal W$, $x=\Re z$ and $y=\Im z$ obey $x>-1/2,\ y>0,\ x+y>0$. If $\omega=u-iv$ with $u,v\ge0$ then
$$
 -\Re(z\omega)=-xu-yv\le (u-v)_+/2.
$$
Thus $Q(z)=\int e^{-z\omega}d\nu$ is holomorphic and satisfies
$$
 |Q|\le P \quad\text{on }U\cap\mathcal W,\qquad
 |p-Q|\le C(e^A+P)e^{-a'\Omega}\quad\text{on }V
\tag{5}
$$
for some $a'>0$. Indeed above $\Omega$ use the real positive integral at $1/100$ and the strictly larger real part on $V$. In (5) one can take the component containing the horizontal interval from $z_b$ to $z_*$, with the tip omitted.

Here is a more general lemma. Let $F$ be holomorphic on a neighborhood of a closed disk about $z_b$ and a connected attachment to $V$, bounded there by $C e^A$. Suppose $Q$ is bounded by $P$ in the open sector of angle $\alpha\le\pi$ about $z_b$ in that disk and an open connected attachment to $V$, and holomorphic there. Assume the second estimate of (5) with $F$ in place of $p$. The attachments are fixed and the common domain between the sector and $V$ is open and connected. Then
$$
 \log^+\frac{|F(z_b)|}{C'P}\le
 C' A\min\big(1,(A/\Omega)^{\alpha/(2\pi-\alpha)}\big).
\tag{6}
$$
All constants may depend on the fixed geometry and $a'$. In particular the needed scale for bounded amplification relative to $P$ is $\Omega\gtrsim A^{2\pi/\alpha}$.

**Proof.** Normalize $F-Q$ by $C_1(e^A+P)$ so its modulus is at most one. Its log modulus is at most $-a'\Omega/2$ on a smaller disk in $V$ for large $\Omega$. Propagate this bound with a fixed positive factor to a middle subarc of a small circular sector about $z_b$. This is the elementary two-constants theorem along a finite chain of disks in the common domain, equivalently three-circles on successively overlapping disks. In coordinates $z-z_b=r e^{i\theta}$ rotated to $0<\theta<\alpha$, apply the subharmonic maximum principle in the small sector. With $\kappa=\pi/\alpha$, it gives
$$
 |F-Q|\le C_1(e^A+P)
 \exp[-c\Omega\, r^\kappa\sin(\kappa\theta)]
\tag{7}
$$
on a smaller fixed sector. For the harmonic-measure lower bound map by the $\kappa$th power to an upper half-disk. The harmonic measure of a middle subarc is bounded below by a constant times the imaginary coordinate near zero, by the reflected Poisson kernel. This argument does not need values of $Q$ at the tip.

Write $h=C_2(A/\Omega)^{1/\kappa}$. If $h$ is not sufficiently small the trivial bound on $F$ suffices, with a changed constant. Otherwise translate the sector vertex inward along the bisector by $h$. In the translated closed sector within the smaller disk, the distances from the two original boundary lines are at least $h\sin(\alpha/2)$. Because $\kappa\ge1$, we have $r^\kappa\sin(\kappa\theta)\ge c_\alpha h^\kappa$. For $C_2$ large, (7) implies $|F|\le C_3 P$ there.

Apply the maximum principle now to $F$ alone in the complementary sector about the translated vertex, with fixed sufficiently small outer radius. Its angle is $2\pi-\alpha$. Both straight edges are controlled by $C_3P$ and the outer arc by $Ce^A$. At $z_b$, of distance $h$ from this vertex, harmonic measure of that outer arc is at most $C h^{\pi/(2\pi-\alpha)}$, by the same power map. This proves (6). The second application is what allows the exact endpoint to be bounded from **one-sided** information.

With $F=p$ and $\alpha=3\pi/4$, equation (6) gives the exponential in (3). Also $|p(1-z_b)|\le P+C e^{A-\Omega}$ by splitting the physical integral and using (1). This is absorbed into (3), using the trivial estimate when $\Omega\le C_4 A$. This proves the claim on the specified branch. No bound on an open neighborhood of the endpoint by $P$ follows.

## Static contribution from the finite part of the spectrum

Here we prove (4) assuming the physical spacetime hypotheses of [midpoint](midpoint.md#space-time-input). The argument is useful independently of any contour deformation. In fact the first finite estimate alone gives
$$
 0\le g(1/2)-D_0\le C P
 \qquad\text{if}\quad\Omega\ge A^{8/3}.
\tag{8}
$$
Only the mild condition that $\Omega\ge C A^2\log(2+A)$ for large $A$ would be needed in this part. We can take $A$ large throughout, since otherwise (1) already bounds the midpoint.

Subtract $D_0$ from the spacetime kernel. Denote the remainder by $G_*$ and put
$$
 M=G_*(1/2,0),\qquad
 h(r)=G_*(1/2,r),\qquad \Phi(r)=G_*(0,r).
$$
As in [midpoint (6)](midpoint.md), the spatially constant atom is static and the temporal representation of the remainder has positive momentum measures. We have $|h(r)|\le M$ for real $r$ and $0\le\Phi(2r)\le\Phi(r)/2$. Let $S(r)$ be the remaining exactly static temporal part at spatial radius $r$, so $|S(r)|\le M$ for real $r$. For complex time $z$ with $0<\Re z=u\le1/4$, split the nonstatic integral at $\Omega$. By (1) at $u/2$,
$$
 |G_*(z,r)-S(r)|\le 2P+C u^{-6}\exp(A-\Omega u/2),
 \qquad r\ \text{real}.
\tag{9}
$$
Use the reflected ordering for the opposite half. At fixed real $0<r<1/4$, $G_*(z,r)-S(r)$ is holomorphic on $|z|<r$ by the spacelike seam. Average its log modulus on $|z|=r/2$. With
$$
 B=A+C_5\log(2+\Omega),\qquad L=B^2/\Omega
$$
the result is
$$
 |\Phi(r)-S(r)|\le
 CP\exp\!\left(C\min\{A+\log(2/r),\,L/r\}\right).
\tag{10}
$$
Here and below constants are absolute. To check the second upper bound in the minimum, after removing $\log(CP)$ the integrand is bounded by
$$
 \left(A+6\log(1/u)-\Omega u/2\right)_+.
$$
It vanishes for $u>C B/\Omega$. If $r>4C B/\Omega$, the density of $u$ there under the circle average is $O(1/r)$, and integration gives $O(B^2/(\Omega r))$. On the smaller radii the first bound, obtained by averaging the log with the damping dropped, is at most $C B^2/(\Omega r)$ as well by $r\log(1/r)=O(B^2/\Omega)$ in that range. The additive constants can be enlarged without changing (10).

On the fixed circle $|r|=1/8$ the spatial transfer estimate gives $|h(r)|\le\Phi(|\Re r|)$ away from two points, using evenness on the left. The logarithmic excess over $\log(M+CP)$ has bounded integral uniformly in rank. Indeed near zero the relevant integral is at most a constant times
$$
 \int_0^{1/8}\min\{A+\log(2/s),\,L/s\}\,ds
 \le C[1+L\log(2+A)] ,
$$
by splitting at $1/A$. The density for $s=|\Re r|$ is bounded near zero and integrable near $1/8$. Finally $L\log(2+A)=O(1)$ for $\Omega\ge A^{8/3}$, including arbitrarily larger $\Omega$. The Poisson bound for $\log|h|$ on half this disk now gives $|h|\le C(M+P)$ there. Evenness and Cauchy estimates yield for small fixed real $r>0$
$$
 M-Cr^2(M+P)\le h(2r)\le\Phi(2r)
 \le \tfrac12\left(M+CP\exp(C L/r)\right).
$$
Take $r$ fixed so $Cr^2<1/4$ and use the uniform bound on $L$. This proves (8). Since $D_{\rm time}-D_0\le M$, equation (3) gives (4).

## What the test leaves open

The coarse estimate (1) is automatic at fixed rank. Its rank rate matters only for selecting the finite interval if a frequency approximation is available to a specified depth. A polynomial rate for $A$ would let that depth be polynomial. However the positive spectral mass and especially the weighted complex representation in (2) still require a theorem. Large-frequency asymptotics of one pole trajectory, finite orders of the inverse-rank expansion, or a solution at a fixed spatial momentum do not imply that theorem. The local probe, the upper lift and the order of the flat limit have been retained in (1)–(9).
