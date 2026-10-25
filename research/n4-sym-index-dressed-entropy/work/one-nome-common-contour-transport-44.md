# Common-contour transport of the full physical tail

Date: 2026-10-25. A common Jordan contour can contain the proposed nome-aligned arc and still represent the original full $N$-particle period at every rank. The sufficient condition is that its total logarithmic radial span be less than $\theta$, the first chiral-pole cost. The resulting homotopy crosses vector zeros harmlessly, retains the exact complex measure, and transports the actual signed first-mode Laplace tail to the new full-dimensional cycle.

The arc must be closed. The exact period is a sum over every occupation of the arc and its closing segment; the all-arc sector alone is not a closed cycle. This construction supplies genuine global contour data, but it does not assign a saddle incidence or prove suppression of the closing-segment sector.

The entry was reread in full at baseline `3ee47cb`. This is a new analytic derivation awaiting separate review. No numerical worker, report edit, or commit was used.

## Complete pair weight and pole domain

Keep the physical source

$$
p=e^{-\epsilon-i\alpha},\qquad
\epsilon=\frac\theta{17},\qquad \alpha=\frac{5\pi}{102},
\qquad q=p^{50},\qquad \xi=ie^{-\theta}.
\tag{1}
$$

The continued physical product, already used in [the shell-force calculation](one-nome-outlier-vector-shell-force-43.md), is

$$
W(x)=H(x)
\prod_{n\ge1}(1-p^nx)(1-p^n/x)(1-q^nx)(1-q^n/x)
$$
$$
\hspace{6mm}\times
\prod_{a,b\ge0}
\left[
\frac{(1-\xi^2p^aq^bx)(1-\xi^2p^aq^b/x)}
{(1-\xi p^aq^bx)(1-\xi p^aq^b/x)}
\right]^3,
\qquad H(x)=(1-x)(1-x^{-1}).
\tag{2}
$$

All possible poles of (2) lie at

$$
x=\xi p^aq^b\quad\text{or}\quad
x=(\xi p^aq^b)^{-1},\qquad a,b\ge0.
\tag{3}
$$

Their moduli are at most $e^{-\theta}$ or at least $e^\theta$. Consequently the complete pair weight is holomorphic on

$$
e^{-\theta}<|x|<e^\theta.
\tag{4}
$$

Its Haar and vector zeros remain inside this annulus. They are zeros of the original integration form, not singularities of that form. A logarithmic action or its derivative may be singular there, so a branch-based saddle argument requires additional care even when the original contour deformation is valid.

For $N$ variables define

$$
\Omega_N=\left\{(z_1,\ldots,z_N)\in(\mathbb C^*)^N:
\max_j\log|z_j|-\min_j\log|z_j|<\theta\right\}.
\tag{5}
$$

The full pair product is holomorphic on $\Omega_N$, including its pair-collision and vector-zero subsets.

## Full-dimensional chain homotopy

Let $h:\mathbb R/2\pi\mathbb Z\to\mathbb R$ be continuous and piecewise $C^1$, and assume

$$
w:=\max h-\min h<\theta.
$$

Its radial graph

$$
\Gamma_h:\quad z(\phi)=e^{h(\phi)+i\phi},\qquad0\le\phi\le2\pi,
\tag{6}
$$

is a positively oriented Jordan contour of winding one. Use the simultaneous homotopy

$$
\mathscr H(t;\phi_1,\ldots,\phi_N)
=\left(e^{t h(\phi_1)+i\phi_1},\ldots,
e^{t h(\phi_N)+i\phi_N}\right),\qquad0\le t\le1.
\tag{7}
$$

Every pair on this homotopy satisfies

$$
e^{-tw}\le\left|\frac{z_i}{z_j}\right|\le e^{tw},
\tag{8}
$$

so the entire real $(N+1)$-chain lies in $\Omega_N$. Its boundary is $\Gamma_h^N-\mathbb T^N$, with no additional side boundary because each angular parameter is periodic. Thus

$$
\boxed{[\Gamma_h^N]=[\mathbb T^N]\quad\text{in }H_N(\Omega_N).}
\tag{9}
$$

Holomorphic $N$-forms on $\Omega_N$ are closed, so their integrals agree on the two cycles. This simultaneous proof is useful: it does not require independently deforming one coordinate through the union of all intermediate radial bands while holding the others fixed.

There is an explicit uniform clearance from every chiral denominator, in both ratio directions:

$$
\boxed{
\left|1-\xi p^aq^b\frac{z_i}{z_j}\right|,
\left|1-\xi p^aq^b\frac{z_j}{z_i}\right|
\ge1-e^{-(\theta-w)}|p|^a|q|^b
\ge1-e^{-(\theta-w)}>0.
}
\tag{10}
$$

The exact pullback of the measure is

$$
\boxed{\frac{dz}{2\pi iz}
=\bigl(1-i h'(\phi)\bigr)\frac{d\phi}{2\pi}.}
\tag{11}
$$

This complex Jacobian must be retained. It is not probability arclength measure on the deformed contour.

## A closed contour containing the nome-aligned arc

The proposed additive direction is $v=\alpha-i\epsilon$. For $T>0$ consider

$$
A_T:\quad z(t)=e^{itv}=p^{-t},\qquad -T\le t\le T.
\tag{12}
$$

Put $a=\alpha T$ and $H=\epsilon T$. If $a<\pi$, define a periodic radial graph on $[-a,2\pi-a]$ by

$$
h_T(\phi)=
\begin{cases}
(\epsilon/\alpha)\phi,&-a\le\phi\le a,\\[1mm]
H-\dfrac{H}{\pi-a}(\phi-a),&a\le\phi\le2\pi-a.
\end{cases}
\tag{13}
$$

The first part is precisely $A_T$. The second part is its closing segment $B_T$, with increasing argument and logarithmic radius decreasing from $H$ to $-H$. The full contour $\Gamma_T=A_T+B_T$ is Jordan, has winding one, and obeys

$$
\operatorname{osc}h_T=2\epsilon T.
$$

Therefore the sufficient pole-free condition is

$$
\boxed{2T<17.}
\tag{14}
$$

It also implies $\alpha T<\pi$ for the physical value of $\alpha$. In particular, the proposed $T=2.78=139/50$ satisfies (14). Its exact chiral margin is

$$
\theta-2\epsilon T=\frac{286}{425}\theta,
\qquad
\text{denominator clearance}\ge1-e^{-286\theta/425}.
\tag{15}
$$

At $\theta=1.3$, the logarithmic radial span is about $0.4252$, well below $1.3$. Formula (15) controls every pair continuously on the whole homotopy, rather than only sampled pair positions.

The two measure factors are explicit:

$$
\left.\frac{dz}{2\pi iz}\right|_{A_T}
=\frac{\alpha-i\epsilon}{2\pi}\,dt,
$$
$$
\left.\frac{dz}{2\pi iz}\right|_{B_T}
=\left(1+i\frac{H}{\pi-a}\right)\frac{d\phi}{2\pi}.
\tag{16}
$$

Piecewise smooth contours suffice for the homotopy argument. If desired, the two corners may be rounded inside an arbitrarily slightly larger band still satisfying (14).

This construction also applies to a finite configuration with distinct arguments modulo $2\pi$ and logarithmic radial span less than $\theta$: interpolate its logarithmic radii as a periodic piecewise linear function of argument. The resulting common contour contains every point and satisfies the same pole-domain theorem. Containing a stationary configuration on a homologous cycle does not determine its thimble coefficient.

A Möbius image of the unit circle is a generalized circle. It cannot contain an open segment of the nondegenerate logarithmic spiral (12), for which both $\epsilon$ and $\alpha$ are nonzero. The Jordan construction avoids that unnecessary geometric restriction.

## Nome-overlap regularization

The exact arc $A_T$ overlaps its nome translates: $A_T\cap p^nA_T$ contains an open arc whenever $n$ is an integer with $0<|n|<2T$. Consequently a logarithmic-derivative kernel with a pole at $w=p^nz$ has that pole on the integration arc for a whole interval of test points. The original integration form remains holomorphic, but an averaged logarithmic force on the exactly aligned arc needs a boundary prescription.

A single small cubic bending separates all these overlaps at once. On the central angular interval set

$$
h_\eta(\phi)=\frac\epsilon\alpha\phi+\eta\phi^3,
\qquad -a\le\phi\le a,
\tag{16a}
$$

and close it by the linear graph joining its endpoint values on the complementary angular interval. It remains odd under inversion of the central arc, and the complete radial width is at most $2H+2|\eta|a^3$. Thus both signs of $\eta$ obey the same pole-free homology theorem whenever

$$
2H+2|\eta|a^3<\theta.
\tag{16b}
$$

For $n>0$ and both $\phi,\phi-n\alpha\in(-a,a)$, the logarithmic radius of $p^nz$ is $h_\eta(\phi)-n\epsilon$. Its difference from the contour at that argument is exactly

$$
\boxed{
h_\eta(\phi-n\alpha)-\bigl[h_\eta(\phi)-n\epsilon\bigr]
=-\eta n\alpha
\left[3\left(\phi-\frac{n\alpha}{2}\right)^2
+\frac{(n\alpha)^2}{4}\right].
}
\tag{16c}
$$

The bracket is strictly positive. Therefore $p^nz$ lies outside the radial Jordan contour when $\eta>0$, and inside when $\eta<0$, throughout every central overlap. The corresponding statement for negative $n$ follows by inversion. These are simultaneous, explicit two-sided prescriptions for the vector-zero poles of the logarithmic derivative.

The full periods on the two bent contours are equal, since their interpolation stays within (16b), even when it passes through the exactly aligned zero set at $\eta=0$. Their intermediate logarithmic-force boundary values can differ by residue terms. Homology of the original form does not select one of those boundary values or authorize omitting the associated residue currents. Intersections involving the closing segment are still part of the complete contour bookkeeping.

## Exact full index on the deformed cycle

The difference-dependent full index may be written with $N$ unitary variables as

$$
\mathcal I_N=
\frac{\mathcal C^{N-1}}{N!}
\int_{\mathbb T^N}
\prod_{i<j}W(z_i/z_j)
\prod_{j=1}^N\frac{dz_j}{2\pi iz_j}.
\tag{17}
$$

The common unitary rotation has mass one in this representation; no additional $U(1)$ factor is to be inserted. Applying (9) gives the exact identity

$$
\boxed{
\mathcal I_N=
\frac{\mathcal C^{N-1}}{N!}
\int_{\Gamma_h^N}
\prod_{i<j}W(z_i/z_j)
\prod_j\frac{dz_j}{2\pi iz_j}.
}
\tag{18}
$$

Equation (18) is a full-rank contour deformation. It neither imposes an ansatz for particle positions nor discards a center coordinate by an unjustified constraint on the deformed curve.

## Transport of the actual first-mode response and tail

Let $f=f_1$ and retain the complete higher-mode pair weight and scalar normalization

$$
W_b(x)=W(x)e^{-f(x+x^{-1})},\qquad
\mathcal D=\exp\sum_{m\ge2}\frac{f_m}{m}
=\mathcal C e^{-f}.
$$

For complex particle positions put

$$
P_+(z)=\sum_jz_j,\qquad P_-(z)=\sum_jz_j^{-1},
\qquad Q(z)=P_+(z)P_-(z).
\tag{19}
$$

On the unitary cycle, $Q=|\operatorname{Tr}U|^2$. On $\Gamma_h^N$, it is the holomorphic product in (19), not an absolute square. The exact response of [the first-mode reduction](one-nome-first-mode-bath-reduction-42.md) has the deformed representation

$$
\boxed{
B_N(s)=\frac{\mathcal D^N}{N!}
\int_{\Gamma_h^N}
\prod_{i<j}W_b(z_i/z_j)
I_0\!\left(2\sqrt{sQ(z)}\right)
\prod_j\frac{dz_j}{2\pi iz_j}.
}
\tag{20}
$$

The Bessel series is entire in $sQ$, so its displayed square root introduces no branch. On the original unitary cycle, the factor $\mathcal D^N$ exactly restores the constant bath term removed when double traces are written as pair interactions. The homotopy then proves (20) for every complex field $s$.

The equivalent unaveraged insertion $e^{\sqrt s(P_++P_-)}$ may also be used after fixing a square-root branch; its contour integral is branch independent by the same period identity. The Bessel form is preferable for the subsequent pointwise Laplace integral because it retains the holomorphic double trace $Q$ explicitly.

Fix the actual Laplace ray $\phi=5\pi/6$ and write $d=\operatorname{Re}(e^{i\phi}/f)>0$. Define the entire incomplete kernel

$$
K_{f,\phi,R}(Q)=\frac{e^{i\phi}}f
\int_R^\infty e^{-e^{i\phi}t/f}
I_0\!\left(2\sqrt{e^{i\phi}tQ}\right)\,dt.
\tag{21}
$$

For $R=0$, the Bessel Laplace identity gives $K_{f,\phi,0}(Q)=e^{fQ}$. For arbitrary $R\ge0$, the actual signed tail is exactly

$$
\boxed{
\mathcal T_N(R)=\frac{\mathcal D^N}{N!}
\int_{\Gamma_h^N}
\prod_{i<j}W_b(z_i/z_j)
K_{f,\phi,R}(Q(z))
\prod_j\frac{dz_j}{2\pi iz_j}.
}
\tag{22}
$$

Thus the entire physical tail, with both first-mode directions and every higher mode retained, is transported to a common contour containing (12).

The required finite-rank Fubini estimate is available. On $\Gamma_h^N$,

$$
|Q(z)|\le N^2e^w,
\qquad
\left|I_0\!\left(2\sqrt{e^{i\phi}tQ(z)}\right)\right|
\le e^{2Ne^{w/2}\sqrt t}.
\tag{23}
$$

The pair weight is bounded on the closed ratio band $e^{-w}\le|x|\le e^w$. If $M_w=\sup|W_b(x)|$ on that band and

$$
L_h=\frac1{2\pi}\int_0^{2\pi}|1-ih'(\phi)|\,d\phi,
$$

then the absolute joint integral is bounded by a finite constant times

$$
\frac{|\mathcal D|^N L_h^N M_w^{N(N-1)/2}}{N!}
\int_R^\infty e^{-dt+2Ne^{w/2}\sqrt t}\,dt<\infty.
\tag{24}
$$

The fixed-rank domination in (24) justifies the interchange yielding (22), as well as compact-uniform holomorphy of (21) in $Q$. Its constants are not a useful growing-rank pressure bound, and it is used only for the exact transport.

At $R=0$, multiply (22) by $\mathcal C^{-1}$ and use
$\prod_{i<j}W_b=W^{\mathrm{pair}}e^{-f(Q-N)}$. Since $\mathcal D^Ne^{Nf}=\mathcal C^N$, this recovers (18), including its normalization.

## Closing-segment current and occupation sector

For $\Gamma_T=A_T+B_T$, one has

$$
\partial A_T=[p^{-T}]-[p^T],\qquad
\partial B_T=[p^T]-[p^{-T}].
\tag{25}
$$

The boundaries cancel in the complete contour. They do not cancel in $A_T$ alone. The product-chain boundary of $A_T^N$ retains an endpoint current in each coordinate, so the all-arc integral does not define a closed physical cycle.

For any symmetric holomorphic integrand $\Psi_N$ appearing above, the exact decomposition is

$$
\boxed{
\frac1{N!}\int_{\Gamma_T^N}\Psi_N
\prod_j\frac{dz_j}{2\pi iz_j}
=\sum_{k=0}^N\frac1{k!(N-k)!}
\int_{A_T^k\times B_T^{N-k}}\Psi_N
\prod_j\frac{dz_j}{2\pi iz_j}.
}
\tag{26}
$$

This applies to the full index, the response (20), and the actual signed-tail kernel (22). In the complete sum, endpoint currents cancel between adjoining occupation sectors. No such cancellation licenses keeping only $k=N$.

The arc (12) necessarily meets vector-zero divisors when two of its parameters differ by a nonzero integer within its span. Those zeros do not spoil (9), (18), or (22). They do prevent treating a single globally chosen logarithmic action as a nonsingular potential throughout the entire product contour. Local logarithmic-derivative residues and global homology of the original integration form are different pieces of information.

The outcome is an explicit global cycle, its exact measure, a continuous chiral-pole clearance, and the complete closing-segment bookkeeping. Establishing saddle incidence or dominance still requires analyzing the signed occupation sectors, including their boundary cancellations, on this actual transported cycle. No suppression of those sectors follows merely from the negative action of one stationary configuration or from the ability to place that configuration on $\Gamma_T^N$.
