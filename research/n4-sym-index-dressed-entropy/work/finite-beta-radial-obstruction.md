# Ordered-radius modulus obstruction

Date: 2026-10-18. Every admissible ordered product-circle contour in [finite-beta-oriented-contour.md](finite-beta-oriented-contour.md) has an integral of the absolute density with an exponential rate at least

$$
Q_*=1.49170963837720299327\ldots
>P_*={3\pi\over2\sqrt{15}}=1.21673360279208\ldots.
\tag{1}
$$

The estimate is uniform over all ordered radial profiles, including profiles depending on rank and approaching the regular-source annulus boundary. Consequently optimization of those radii, followed by an absolute-value estimate, cannot prove the proposed pressure. Partial Hall–Littlewood symmetrization into blocks of size $o(N)$ has the same obstruction on its corresponding product-circle contours. The argument concerns the modulus after these exact contour operations; it gives no lower bound for the signed physical index.

## Exact contour density

Use the balanced benchmark parameters

$$
\beta={\pi\over\sqrt{15}},\quad
\zeta=e^{2\pi i/5},\quad
p=e^{-\beta-i\pi/5},\quad
t_\delta=\zeta e^{-\delta},\quad
v_\delta=p\zeta^2e^{\delta/2},
$$
$$
g_m(\delta)=(1-t_\delta^m)
\left[1-{(1-v_\delta^m)^2\over(1-p^m)^2}\right],\qquad
A_\delta=\sum_{m\ge1}{g_m(\delta)\over m}.
\tag{2}
$$

For real radii coordinates $x_1\le\cdots\le x_N$, set $z_j=e^{x_j+i\theta_j}$ and assume

$$
x_N-x_1<\beta-\delta/2,\qquad \delta>0.
\tag{3}
$$

A common translation of the $x_j$ has no effect, so they may be centered to have sum zero. Define the exact scalar-normalized density

$$
D_{N,\delta,x}(\theta)
=\prod_{i<j}{1-z_i/z_j\over1-t_\delta z_i/z_j}
\exp\left\{
\sum_{m\ge1}{g_m(\delta)\over m}
\left(P_m(z)P_{-m}(z)-1\right)\right\}.
\tag{4}
$$

The ordered homotopy and condition (3) justify the exact formula

$$
I_N^{SU}(\delta)
={1\over\prod_{j=2}^N(1-t_\delta^j)}
\int D_{N,\delta,x}(\theta)\,dH^N(\theta),
\qquad dH(\theta)={d\theta\over2\pi}.
\tag{5}
$$

The regular source in (4) converges normally for every such finite-rank contour. Equal neighboring radii cause no difficulty at positive $\delta$; the numerator's collision zeros are integrable in the logarithmic calculation below.

## Two-moment test measure

Take the probability measure

$$
d\nu(\theta)=w(\theta)dH(\theta),\qquad
w(\theta)=\left(\cos\theta+{1\over\sqrt2}\right)^2
=1+\sqrt2\cos\theta+{1\over2}\cos2\theta.
\tag{6}
$$

It has only two nonzero positive-frequency moments,

$$
\nu_1={1\over\sqrt2},\qquad
\nu_2={1\over4},\qquad
\nu_m=0\quad(m\ge3),\qquad 0\le w<3.
\tag{7}
$$

In particular its relative entropy satisfies $\int w\log w\,dH\le\log3$. The Gibbs variational inequality, or Jensen applied with the product measure $\nu^{\otimes N}$, gives

$$
\log\int|D_{N,\delta,x}|\,dH^N
\ge \int\log|D_{N,\delta,x}|\,d\nu^N-N\log3.
\tag{8}
$$

This remains valid despite the isolated zeros of $w$ and the collision zeros of (4): their logarithms are integrable, and one can first truncate the logarithms from below.

Write

$$
b_m(\delta)=\operatorname{Re}g_m(\delta),\qquad
d_m(\delta)=1-\operatorname{Re}t_\delta^m>0.
\tag{9}
$$

For a pair with radial gap $s=x_j-x_i\ge0$, its averaged log modulus is exactly $2q_\delta(s)$, where

$$
q_\delta(s)
={b_1(\delta)\over2}\cosh s
 +{b_2(\delta)\over32}\cosh2s
-{d_1(\delta)\over4}e^{-s}
-{d_2(\delta)\over64}e^{-2s}.
\tag{10}
$$

Indeed, the oriented scalar logarithm averages to

$$
-\sum_{m=1}^2{d_m(\delta)\over m}e^{-ms}|\nu_m|^2,
$$

while the regular pair logarithm averages to $2\sum_{m=1}^2b_m(\delta)\cosh(ms)|\nu_m|^2/m$. Normal convergence justifies averaging the complete source first. All higher modes vanish by (7), so no Fourier cutoff or source-tail approximation enters (10). At $s=0$, the numerator logarithm follows by its integrable Abel limit. Including the diagonal source gives

$$
\int\log|D_{N,\delta,x}|\,d\nu^N
=(N-1)\operatorname{Re}A_\delta
+2\sum_{i<j}q_\delta(x_j-x_i).
\tag{11}
$$

## Uniform radial monotonicity

Put $\delta_0=\beta/100$. Uniformly for $0\le\delta\le\delta_0$,

$$
b_1(\delta)>3,\qquad -1<b_2(\delta)<0,\qquad \cosh\beta<1.35.
\tag{12}
$$

These broad bounds have an elementary finite certificate. Let $R=e^{-\beta}$ and $s_m=e^{-(\beta-\delta_0/2)m}$. Differentiating (2) gives

$$
|g_m'(\delta)|\le J_m
:={m(6s_m+4s_m^2)\over(1-R^m)^2}.
\tag{13}
$$

At $\delta=0$,

$$
b_1=3.42613594796232234150\ldots,\qquad
b_2=-0.65109419713876735999\ldots,
$$
$$
\delta_0J_1<0.092,\qquad \delta_0J_2<0.035,
\tag{14}
$$

which imply (12). Direct differentiation of (10) now gives, for $0\le s\le\beta$,

$$
q_\delta'(s)
={\sinh s\over8}
\left(4b_1(\delta)+b_2(\delta)\cosh s\right)
+{d_1(\delta)\over4}e^{-s}
+{d_2(\delta)\over32}e^{-2s}>0.
\tag{15}
$$

The parenthesis is greater than $12-1.35>0$. Combining (8), (11), and (15) proves the finite-rank bound

$$
\boxed{\displaystyle
\log\int|D_{N,\delta,x}|\,dH^N
\ge N(N-1)q_\delta(0)
+(N-1)\operatorname{Re}A_\delta-N\log3.}
\tag{16}
$$

The lower bound has no radial-profile dependent remainder. Moreover, $A_\delta$ is uniformly bounded on $[0,\delta_0]$, since the coefficients of its defining sum decay geometrically there. Therefore along $\delta_N=\beta/N^2$, uniformly over every profile satisfying (3),

$$
\boxed{\displaystyle
\liminf_{N\to\infty}{1\over N^2}
\log\int|D_{N,\delta_N,x}|\,dH^N
\ge Q_*:=q_0(0).}
\tag{17}
$$

The explicit value is

$$
Q_*={b_1(0)\over2}+{b_2(0)\over32}
-{1-\cos(2\pi/5)\over4}
-{1-\cos(4\pi/5)\over64},
$$
$$
1.49170963837720299327<Q_*<1.49170963837720299329,
\qquad Q_*-P_*>0.27497603558511942418.
\tag{18}
$$

The scalar prefactor in (5) has logarithm $O(N\log N)$ on this approach, as established in the oriented-contour note. Hence the same lower rate applies to the full absolute-value upper envelope for $|I_N^{SU}|$. The [Arb certificate](finite_beta_radial_obstruction.py) verifies (12), (14), and (18) at 192-bit precision; run it with `uv run research/n4-sym-index-dressed-entropy/work/finite_beta_radial_obstruction.py` from the repository root.

The constant $Q_*$ belongs to the oriented density (4). For comparison, the same measure (6) has original symmetric real-contour modulus energy $a_1/2+a_2/16=1.29069799643383129580\ldots$, where $a_m=\operatorname{Re}(f_m-1)/m$ as in [finite-beta-modulus-upper.md](finite-beta-modulus-upper.md). The scalar factor contributes twice as much to that symmetric pair logarithm. The two modulus functionals therefore have different witness values, even though their signed integrals are related exactly by symmetrization.

## Partial root-block grouping

Partition the ordered labels into contiguous blocks of sizes $k_a$, and perform the exact Hall–Littlewood symmetrization within each block. The identity replaces its internal oriented factor by

$$
\prod_{i<j\text{ in block}}{1-z_i/z_j\over1-t_\delta z_i/z_j}
\quad\longmapsto\quad
c_{k_a}(t_\delta)
\prod_{i<j\text{ in block}}S_{t_\delta}(z_i/z_j),
\qquad
c_k(t)={[k]_t!\over k!}.
\tag{19}
$$

This is an identity after integration, because the source and all cross-block products are invariant under the permutations in that block. Shift each block to a common radius, ordered between blocks, with total span satisfying (3). The cross-block oriented factors and the full source admit the same homotopy as before; the internal ratios remain on the unit circle, so their scalar poles stay off the contour for $\delta>0$.

Let $D^{\mathcal B}_{N,\delta,x}$ include the constants $c_{k_a}$ and the resulting internal symmetric factors. Its averaged log modulus differs from (11) by exactly

$$
\sum_a\log|c_{k_a}(t_\delta)|
-\kappa_\delta\sum_a\binom{k_a}{2},\qquad
\kappa_\delta={d_1(\delta)\over2}+{d_2(\delta)\over32}.
\tag{20}
$$

Along $\delta_N=\beta/N^2$, the first term is bounded below by $-O(N\log N)$. For example $|1-t_\delta^j|\ge1-e^{-\delta}\ge\delta/2$, $|1-t_\delta|\le2$, and $k!\le N^k$ give

$$
|c_k(t_\delta)|\ge\left({\delta\over4N}\right)^k.
\tag{21}
$$

If $\max_a k_a=o(N)$, then $\sum_a\binom{k_a}{2}=o(N^2)$. Since $\kappa_\delta$ remains bounded, (8), (16), and (20) prove

$$
\liminf_{N\to\infty}{1\over N^2}
\log\int|D^{\mathcal B}_{N,\delta_N,x}|\,dH^N\ge Q_*.
\tag{22}
$$

In particular exact five-label symmetrization, followed by any admissible block-radius optimization and taking the modulus, cannot remove the excess in (18). This statement concerns partial permutation grouping, not an integration over fused five-string residues or an arbitrary signed grouping of those residues. A genuinely signed estimate, a contour outside this product-circle class, or a grouping that changes a macroscopic fraction of pair interactions remains necessary.
