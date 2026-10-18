# Double scalar broad contour

Date: 2026-10-18. With the root cycles held fixed in a compact physical chart, finitely many auxiliary variables admit nested broad phase contours inside the physical regular-source annulus. Assigning distinct nesting levels gives a scalar-pair separation proportional to the difference of levels. Summing those distances bounds the scalar insertion by $\exp[C_\beta(rD+D^2)]$, without a $D^2\log D$ loss.

This is a source-domain and contour-norm construction. The contours allow forward and inverse attachments; they are not identified here with the positive attached cycle. An actual stopped deformation must retain its correction branches. No bound on a signed core integral follows by multiplying its pointwise integrand by this auxiliary norm.

The canonical attached current is defined in [double-scalar-attached-current.md](double-scalar-attached-current.md), the disjoint-depth alternative is in [double-scalar-band-current.md](double-scalar-band-current.md), and the exact deficit-two enlargement is in [double-scalar-deficit-two-cycle.md](double-scalar-deficit-two-cycle.md). The construction below addresses only auxiliary motion; it does not move retained roots or their mean cycle. The new deduction awaits independent review.

## Physical source margin

Write the scalar fugacities as $t,u$, the angular fugacities as $p,q$, and $w=pq/(tu)$. Take $0<\beta\le1$. On the diagonal physical family,

$$
|p|=|q|=e^{-\beta},\qquad
|\log|t||,|\log|u||\le\delta.
\tag{1}
$$

The exact regular source is

$$
R_N(Z)=\sum_{m\ge1}\frac{g_m}{m}p_m(Z)p_{-m}(Z),
\qquad
g_m=(1-t^m)(1-u^m)
\frac{w^m-p^m-q^m+(pq)^m}{(1-p^m)(1-q^m)}.
\tag{2}
$$

For $\delta<\beta/4$, the elementary modulus estimate is

$$
|g_m|\le
\frac{C e^{-(\beta-2\delta)m}}
{(1-e^{-\beta m})^2}.
\tag{3}
$$

The constant is independent of the two scalar radial regulators. Hence the series is normally convergent on any gauge-ratio domain

$$
\left|\log|z_i/z_j|\right|<\beta-2\delta
\tag{4}
$$

with a strict margin. This is a sufficient domain, not a maximal continuation statement. On every fixed smaller fraction of (4),
$\sum_m|g_m|e^{a\beta m}\le C_a/\beta^2$.

The source $F=e^{R_N}B_N$ therefore remains holomorphic on all filled domains below if the additional insertion $B_N$ is holomorphic there. In particular, a Laurent-polynomial analytic cutoff introduces no further gauge pole. The same construction works for unequal angular decays after replacing $\beta$ by their smaller decay and retaining fixed ratio margins.

## Nested phase domain

Let $D\ge1$, put $M=D+1$, and hold the root chart fixed inside

$$
|\arg v_j|<L_0,\qquad |\log|v_j||<h_0.
\tag{5}
$$

Take $\phi=2\pi/3$ and let

$$
\alpha=\max_{s=t,u}|\arg s-\phi|,
\qquad
\delta=\max_{s=t,u}|\log|s||.
\tag{6}
$$

All angular statements use the three fixed charts centered at $0,\phi,2\phi$ modulo $2\pi$. Choose constants

$$
0<\rho<\frac18,\qquad
0<L_0<L_*<\frac{\pi}{12},
$$

and assume the explicit margins

$$
h_0\le\frac{\rho\beta}{4},\qquad
M\delta\le\frac{\rho\beta}{4},\qquad
M\alpha\le\frac{L_*-L_0}{2}.
\tag{7}
$$

Define

$$
\sigma_h=\frac{\rho\beta-h_0}{M},
\qquad
\sigma_L=\frac{L_*-L_0}{M},
\qquad
h_k=h_0+k\sigma_h,\quad L_k=L_0+k\sigma_L,
\quad 0\le k\le M.
\tag{8}
$$

For $a\in\{0,1,2\}$, let

$$
B_{k,a}
=\{e^{\xi+i\theta}:|\xi|<h_k,
\ |\theta-a\phi|<L_k\},
\qquad
U_k=\bigcup_{a=0}^2B_{k,a},
\qquad
\Gamma_k=\partial U_k.
\tag{9}
$$

An arbitrarily small positive $h_0$ may be used for roots on the unit circle. The three components of each $U_k$ are disjoint. The last level $M$ is a guard domain; only levels $1,\ldots,D$ are integrated.

The margins in (7) imply

$$
\sigma_h-\delta\ge\frac{\rho\beta}{2M},
\qquad
\sigma_L-\alpha\ge\frac{L_*-L_0}{2M}.
\tag{10}
$$

Therefore both forward and inverse multiplication have strict containment:

$$
s^{\pm1}\overline B_{k,a}
\Subset B_{k+1,a\pm1},
\qquad s=t,u,
\tag{11}
$$

with the phase index read modulo three. This is a nested-container construction. Unlike the disjoint-depth lemma, it deliberately permits both signs of attachment.

Assign the $D$ auxiliary variables distinct levels, for example $x_k\in\Gamma_k$. A product of the same three-component contour would not have the pair separation proved below. If a symmetric prescription is required, average over the level assignments while retaining the corresponding normalization; symmetry of the original insertion makes the permuted integrals equal. The coefficient of such a prescription in a stopped contour expansion must be derived from that expansion and is not fixed by the geometry alone.

Every filled $U_k$ lies in $e^{-\rho\beta}<|z|<e^{\rho\beta}$. Thus any root-and-auxiliary configuration in the filled product has gauge-ratio logarithmic radial span less than $2\rho\beta$. By (7), this is strictly smaller than $\beta-2\delta$, with a margin independent of $D$. Equations (2)–(4) prove physical-source holomorphy on the full filled product, not merely on its boundary.

## Quantitative level separation

Let $1\le k<\ell\le D$ and $d=\ell-k$. For $s=t,u$,

$$
h_\ell-h_k-\delta=d\sigma_h-\delta
\ge d(\sigma_h-\delta)
\ge\frac{\rho\beta d}{2M},
$$

$$
L_\ell-L_k-\alpha
\ge\frac{(L_*-L_0)d}{2M}.
\tag{12}
$$

If $x_k$ and $x_\ell$ belong to the matching phase components, the point $s^{\pm1}x_k$ lies inside the component containing $x_\ell$, at the distances in (12) from its radial and angular sides. A boundary point $x_\ell$ must be separated in at least one of these two coordinates. If the components do not match, the angular separation is bounded below by an absolute positive constant. The elementary local comparison between $|1-e^z|$ and $|z|$, together with compact radial bounds, consequently gives

$$
\boxed{
\min_{s=t,u}
\left\{|1-sx_k/x_\ell|,\ |1-sx_\ell/x_k|\right\}
\ge c\beta\frac{|k-\ell|}{M}.
}
\tag{13}
$$

The constant depends on the fixed choices $\rho,L_0,L_*$, but not on $D$, rank, or the scalar regulators satisfying (7). For root–auxiliary pairs, the same calculation starts from level zero and gives

$$
\boxed{
\min_{s=t,u}
\left\{|1-sx_k/v_j|,\ |1-sv_j/x_k|\right\}
\ge c\beta\frac{k}{M}.
}
\tag{14}
$$

These estimates retain the full difference of levels. Replacing every distance by the nearest-level minimum $c\beta/M$ would introduce an unnecessary logarithm of $D$ in every pair.

## Product norm

Let

$$
\mathscr K_{D\mid r}(X;V)
=\prod_{k<\ell}Q(x_k/x_\ell)
\prod_{k,j}Q(x_k/v_j).
\tag{15}
$$

All numerator factors of $Q$ are uniformly bounded on these contours. Its four scalar denominator factors satisfy (13)–(14). Therefore

$$
\begin{aligned}
\log|\mathscr K_{D\mid r}|
\le{}&C(rD+D^2)\left(1+\log\frac1\beta\right)\\
&+4r\sum_{k=1}^D\log\frac{M}{k}
+4\sum_{d=1}^{D-1}(D-d)\log\frac{M}{d}.
\end{aligned}
\tag{16}
$$

The first sum is $D\log(D+1)-\log D!\le C D$. The second is at most $D$ times the analogous first sum and is $O(D^2)$. Hence

$$
\boxed{
\sup_{\prod_k\Gamma_k}|\mathscr K_{D\mid r}|
\le\exp\!\left[C\left(1+\log\frac1\beta\right)(rD+D^2)\right].
}
\tag{17}
$$

There is no $rD\log D$ or $D^2\log D$ term. The logarithmic lengths of all $\Gamma_k$ are bounded by a fixed constant, so the product contour measure contributes only $e^{CD}$. The factor $c^D$ has the same order because $t,u$ remain near the nontrivial cubic phase. A factor $1/D!$, if supplied by the exact current prescription, only improves this bound.

For comparison with the physical real auxiliary representatives $x_k^0=x_k/|x_k|$, while the roots remain fixed, (3) and a termwise power-sum difference give

$$
\left|R_{r+D}(V\cup X)-R_{r+D}(V\cup X^0)\right|
\le\frac C\beta(rD+D^2).
\tag{18}
$$

Indeed only $D$ coordinates move, by at most $\rho\beta$ in logarithmic radius; the difference of each quadratic power-sum term is bounded by $Cm\rho\beta(rD+D^2)e^{2\rho\beta m}$, and the remaining sum is $O(\beta^{-2})$. This is a pointwise source-displacement estimate. It preserves the exact source but does not compare two cancellation-sensitive core integrals.

## Physical depth and temperature

On the diagonal two-zero-decay family,

$$
\tau=\frac{\beta}{2\pi}\left(-\frac1{\sqrt v}+i\right),
\qquad d=\frac{v-1}{2v},\qquad
\beta=\frac{\pi(3-v)}{\sqrt v(v+1)},
\quad 1<v<3.
\tag{19}
$$

Consequently

$$
\left|2\pi d-\frac{2\pi}3\right|
=\frac{\beta(v+1)}{3\sqrt v}.
\tag{20}
$$

For the fixed three-chart construction, the angular condition in (7) thus requires $D\beta$ to be smaller than a fixed chart margin, with the same allowance for additional scalar phase splitting. This condition is available for each fixed stopping depth after reducing the temperature. It is not uniform in unbounded $D$ at fixed $\beta$.

The exact Gaussian-coordinate geometry explains why the earlier disjoint-depth rectangles have a different source constraint. With $x=X+iY$ and $z=e^{2\pi\tau x}$,

$$
\log|z|=-\beta\left(Y+\frac X{\sqrt v}\right).
\tag{21}
$$

The centers $c_n=nS-\lfloor n/3\rfloor P$, with $S=id/\tau$ and $P=i/\tau$, all satisfy $\Im c_n+\Re c_n/\sqrt v=0$. A filled rectangle of horizontal half-width $w_n$ and vertical half-height $R_n$ about $c_n$ therefore has radial half-width exactly
$\beta(R_n+w_n/\sqrt v)$. For two independent auxiliary extremes, its required ratio strip is twice this. Taking smaller $\beta$ does not help fit a fixed tall cap into a source strip whose width is itself proportional to $\beta$.

The broad contours (9) avoid that tall-cap requirement by leaving the root contour fixed and choosing their widths directly in the physical logarithmic coordinate. They provide no independent Gaussian endpoint suppression. In particular, depth three returns to the core phase with displacement

$$
2\pi(3d-1)=-\frac{\beta(v+1)}{\sqrt v},
\tag{22}
$$

which is only $O(\beta)$. Moreover the original disjoint-depth condition with a root band reaching $x=-i$ forces the depth-three filled band to contain
$T-i=-\sqrt v$, where $T=3S-P=-\sqrt v+i$. The bare Gaussian $e^{-\pi iKx^2}$ has zero real action there. By the maximum principle, no bounded enclosing boundary can have a uniform negative real Gaussian action everywhere. This prevents deriving a whole-boundary suppression statement from the depth geometry alone.

As a norm-only alternative, replace the three phase boxes by full annuli $e^{-h_k}<|z|<e^{h_k}$, with boundary equal to the outer circle minus the inner circle. The radial part of (12) then proves (13)–(18) for arbitrary scalar phases, with no condition $D\beta\ll1$. This alternative loses any forced angular separation and is therefore not an action-suppressed stopped contour by itself.

The useful conclusion is the explicit source-compatible auxiliary family and its $C_\beta(rD+D^2)$ insertion cost. Identifying the needed linear combination with the canonical attached cycle, marking every inverse-root correction, proving the appropriate signed retained-core bound, and controlling any terminal branch remain separate steps.
