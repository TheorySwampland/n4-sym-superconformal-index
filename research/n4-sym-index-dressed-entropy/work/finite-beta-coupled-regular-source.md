# Full physical source on a coupled contour

Date: 2026-10-20. The monotone coupled-torus deformation extends to the complete physical higher-mode source under a radial-span condition twice as large as the elementary Fourier annulus. The two nearest families of regular poles have an orientation that protects them on the monotone patch. Every remaining regular pole lies at radial distance at least $2\beta-\delta/2$. The resulting theorem is an exact contour identity at finite rank; it does not prove dominance or prevent cancellation between parts of the contour. These new deductions await independent review.

## Physical pair product

Use the conventions of [finite-beta-conditional-concentration.md](finite-beta-conditional-concentration.md):

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\alpha=\frac{2\pi}{5},\qquad
\zeta=e^{i\alpha},\qquad
p=e^{-\beta-i\pi/5},
$$
$$
t=\zeta e^{-\delta},\qquad
v=p\zeta^2e^{\delta/2},\qquad
g_m=(1-t^m)
\frac{2(v^m-p^m)+p^{2m}-v^{2m}}{(1-p^m)^2},
\quad 0<\delta<\beta.
\tag{1}
$$

The one-sided regular factor, initially defined for $|x|<e^{\beta-\delta/2}$, is

$$
K_\delta(x)
=\exp\!\left(\sum_{m\ge1}\frac{g_mx^m}{m}\right).
\tag{2}
$$

Expanding $(1-p^m)^{-2}=\sum_{k\ge0}(k+1)p^{km}$ gives its meromorphic continuation:

$$
\boxed{
K_\delta(x)
=\prod_{k\ge0}
\left[
\frac{
(1-p^{k+1}x)^2(1-v^2p^kx)
(1-tvp^kx)^2(1-tp^{k+2}x)
}{
(1-vp^kx)^2(1-p^{k+2}x)
(1-tp^{k+1}x)^2(1-tv^2p^kx)
}
\right]^{k+1}.}
\tag{3}
$$

All apparent poles are therefore in the four families

$$
x=(vp^k)^{-1},\quad
p^{-k-2},\quad
(tp^{k+1})^{-1},\quad
(tv^2p^k)^{-1},\qquad k\ge0.
\tag{4}
$$

Some poles may cancel against numerator factors; retaining the full list is safe. The product converges normally on every compact subset avoiding its displayed poles: the tail of its logarithm is bounded by a constant times $\sum_{k\ge k_0}(k+1)|p|^k$. This justifies (3) independently of the convergence region of (2).

Removing the first regular Fourier mode changes the pair factor only by an entire, nonvanishing multiplier:

$$
K_\delta^{>1}(x)=e^{-g_1x}K_\delta(x).
\tag{5}
$$

Thus the complete higher-mode factor in the conditional integral is exactly

$$
\mathscr R_{N,\delta}(\mathbf z)
=\prod_{i,j=1}^N K_\delta^{>1}(z_i/z_j).
\tag{6}
$$

The diagonal terms $i=j$ are included. Equation (6) agrees with the original convergent Fourier source on the unit torus and defines its meromorphic continuation elsewhere.

## Coupled cycle

Use the construction and Jacobian theorem in [finite-beta-coupled-gate-cycle.md](finite-beta-coupled-gate-cycle.md). Let $I=(-A,A)$ have width $W=2A<7\pi/5$. Let $h$ be an increasing smooth real function on $I$, and let $\psi$ be a smooth cutoff supported in $I$, with $0\le\psi\le1$. It equals one on a smaller closed interval $J\subset I$. A smooth extension of $h$ outside $I$ is immaterial. Define

$$
\chi(\boldsymbol\theta)=\prod_{j=1}^N\psi(\theta_j),
\qquad
z_i(\tau,\boldsymbol\theta)
=\exp\!\left[
\tau\chi(\boldsymbol\theta)h(\theta_i)+i\theta_i
\right],
\quad 0\le\tau\le1.
\tag{7}
$$

Angles are coordinates on the original unit torus; $\psi$ is zero near the chosen angular seam. Put

$$
S=\sup_Ih-\inf_Ih.
\tag{8}
$$

On the entire swept cycle every ratio obeys

$$
|\log|z_i/z_j||\le S.
\tag{9}
$$

If $\chi>0$, all angles lie in $I$. For $d=\theta_i-\theta_j$ and $u=\tau\chi(h(\theta_i)-h(\theta_j))$, monotonicity gives

$$
-W<d<W,\qquad ud\ge0.
\tag{10}
$$

If $\chi=0$, every ratio has modulus one.

The scalar Cauchy denominator is $1-tz_i/z_j$. Its pole requires $d=-\alpha$ modulo $2\pi$ and $u=\delta>0$. The negative representative is incompatible with (10); the positive representative $2\pi-\alpha=8\pi/5$ is outside the interval of possible differences. Thus the scalar denominator never vanishes. This is the exact scalar pole argument, without any claim about the relative sizes of contour pieces.

## Protection of the nearest regular pole

The two largest-modulus denominator bases in (3) are

$$
v=e^{-\beta+\delta/2}e^{3\pi i/5},
\qquad
tp=e^{-\beta-\delta}e^{\pi i/5}.
\tag{11}
$$

Every other denominator base has modulus at most $e^{-2\beta+\delta/2}$. In particular,

$$
|vp|\le e^{-2\beta+\delta/2},\quad
|p^2|=|tv^2|=e^{-2\beta},\quad
|tp^2|=e^{-2\beta-\delta}.
\tag{12}
$$

Consider first a nearest base $a=|a|e^{i\phi}$ with $\phi\in\{\pi/5,3\pi/5\}$. At a putative pole, $d=-\phi$ modulo $2\pi$. Since $W<7\pi/5$, only the negative representative can lie in $(-W,W)$. By (10), $u\le0$, whereas the pole requires $u=-\log|a|>0$. These two pole families are therefore excluded independently of $S$.

Every remaining regular denominator is safe whenever

$$
\boxed{S<2\beta-\delta/2.}
\tag{13}
$$

Indeed, its argument has modulus at most $\exp[-(2\beta-\delta/2-S)]<1$ by (9) and (12).

It follows that (7) is a pole-free homotopy for the complete physical conditional integrand under (13). The pullback of its holomorphic top form therefore has the same integral at $\tau=0$ and $\tau=1$. The one-body linear field is entire on $(\mathbb C^\times)^N$ and adds no restriction. This proves the exact full-source contour identity for any complex field and any finite rank. In particular, on $J^N$ the final cycle is the complete product of the desired monotone critical arc.

The standard sufficient Fourier condition is $S<\beta-\delta/2$. Condition (13) strictly enlarges it. If the larger condition is used, the source on part of the swept cycle must be evaluated by (3), rather than by a Fourier series outside its convergence annulus.

## Uniform clearance

The pole exclusion above gives bounds uniform in rank. Let

$$
\gamma=2\beta-\delta/2-S>0,\qquad
\eta_\phi=\min\{\phi,2\pi-\phi-W,\pi/2\}>0.
\tag{14}
$$

For either nearest regular base in (11),

$$
|1-az_i/z_j|
\ge
\min\{1-e^{-\beta+\delta/2},\sin\eta_\phi\}.
\tag{15}
$$

To prove (15), when $d\le0$ use $u\le0$ and the radial bound $|az_i/z_j|\le|a|$. When $d\ge0$, its argument lies in $[\phi,\phi+W]$, whose distance from $2\pi\mathbb Z$ is at least $\min\{\phi,2\pi-\phi-W\}$. For any $r\ge0$,

$$
|1-re^{i\vartheta}|
\ge
\sin\!\left(\min\{d(\vartheta,2\pi\mathbb Z),\pi/2\}\right).
\tag{16}
$$

When $\chi=0$, the radial case applies directly. All remaining regular denominators satisfy

$$
|1-az_i/z_j|\ge1-e^{-\gamma}.
\tag{17}
$$

The scalar denominator has the analogous estimate

$$
|1-tz_i/z_j|
\ge
\min\{1-e^{-\delta},
\sin\min(\alpha,2\pi-\alpha-W,\pi/2)\}.
\tag{18}
$$

Consequently its reciprocal grows at most as $O(\delta^{-1})$. At $\delta=\beta/N^2$, Hadamard's determinant bound contributes only $\exp[O(N\log N)]$ apart from the one-body field. This statement concerns the exact scalar determinant, not the product of separate upper bounds for all scalar pair factors.

For parameters in a compact set with fixed positive margins in (13)--(15), (3) also gives

$$
\sup_{\tau,\boldsymbol\theta}
|\mathscr R_{N,\delta}(\mathbf z(\tau,\boldsymbol\theta))|
\le \exp(CN^2),
\tag{19}
$$

where $C$ is independent of $N$. One proof splits the product at a fixed $k_0$: (15)--(17) control its finitely many denominators, all numerator factors are uniformly bounded, and the remaining logarithmic tail is dominated by $\sum_{k\ge k_0}(k+1)|p|^k$. The entire multiplier in (5) is uniformly bounded on $|x|\le e^S$.

Zeros of numerator factors are harmless for the contour deformation. They do matter when choosing a logarithm of the continued source, so (19) is not a nonvanishing statement or a lower bound.

## Remaining action estimate

The exact homotopy removes an obstruction to reaching a wide monotone critical arc. It does not prove that the integral over $J^N$ controls the signed total. The gate $\chi$ is shared by all variables: one angle in a transition interval changes every radius. A bound for a fixed number of independent outliers therefore does not apply without an additional argument.

For the complete physical problem, the next required estimate is a comparison of the real action of the entire coupled transition region with that of an appropriate full-source critical configuration, followed by control of the phase of the retained integral. A critical arc of the scalar model is not automatically critical after the higher-mode source (6) is included. The elementary bound (19), although uniform, has an unspecified order-$N^2$ constant and does not settle either issue.

The physical concentration theorem confines any contribution with the proposed pressure to $0.6<y<6.6$. Numerical scalar critical arcs in this interval motivate the monotone geometry and have radial spans well below $2\beta$, but their existence, monotonicity, and complete-source action dominance throughout that interval are not asserted here as certified theorems.
