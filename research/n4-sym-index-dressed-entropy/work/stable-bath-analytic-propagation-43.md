# Analytic propagation through a general stable complex bath

Date: 2026-10-25. For every exponentially decaying complex higher-mode source satisfying $\sup_{m\ge2}\operatorname{Re}f_m<1$, the full first-mode Bessel response satisfies

$$
\boxed{
|B_N(s)-C_\infty^{\mathrm b}e^s|
\le 2C_D
\exp\!\left[\frac{|s|+\operatorname{Re}s}{2}
+\delta|s|-c_D(N+1)\right]
\quad(s\in\mathbb C),
}
\tag{1}
$$

where $\delta,c_D,C_D>0$ are fixed constants independent of rank and field. All higher Fourier modes retain their complex coefficients. In particular, the error is exponentially small on compact field sets, so every ordinary inverse-rank correction there vanishes.

The proof uses exact degree matching followed by bounded analytic propagation through a complex activity corridor. Its scope includes $1/2\le\operatorname{Re}f_m<1$, where the direct Laguerre contraction parameter $|f_m/(f_m-1)|$ is at least one. This general stable-bath extension is the purpose of the note; the physical source at $\theta=1.3$ is one application.

The entry was reread in full. This is a new analytic derivation awaiting separate review. No numerical worker was used, and no batch-42 certificate was rerun.

## Stable bath and the auxiliary degree parameter

Assume that there are constants $A_0<\infty$, $0<P<1$, and $0\le\alpha<1$ such that

$$
|f_m|\le A_0P^m,\qquad \operatorname{Re}f_m\le\alpha
\quad(m\ge2).
\tag{2}
$$

Write $p_m(U)=\operatorname{Tr}U^m$ and let Haar measure on $U(N)$ have mass one. The full bath response and its Gaussian candidate are

$$
B_N(s)=\mathbb E_{U(N)}\left[
e^{\sum_{m\ge2}f_m|p_m|^2/m}
I_0(2\sqrt s\,|p_1|)\right],
$$
$$
C_\infty^{\mathrm b}=\prod_{m\ge2}(1-f_m)^{-1}\ne0.
\tag{3}
$$

The Bessel power series defines (3) without choosing a square-root branch. Introduce an auxiliary complex degree parameter $t$ by

$$
F_N(t;s)=\mathbb E_{U(N)}\left[
e^{\sum_{m\ge2}t^mf_m|p_m|^2/m}
I_0(2\sqrt{ts}\,|p_1|)\right],
$$
$$
G(t;s)=e^{ts}\prod_{m\ge2}(1-t^mf_m)^{-1},
\qquad H_N(t;s)=F_N(t;s)-G(t;s).
\tag{4}
$$

At $t=1$, these are exactly the two terms in (1). The parameter $t$ counts the total trace degree; it is not asserted to be a physical fugacity path. No mode is truncated.

## Exact degree matching

For a partition $\lambda=1^k\prod_{m\ge2}m^{r_m}$, CUE Schur orthogonality gives

$$
\mathbb E|p_\lambda|^2=z_\lambda
=k!\prod_{m\ge2}m^{r_m}r_m!
\qquad\text{if }|\lambda|=k+\sum_{m\ge2}mr_m\le N.
\tag{5}
$$

For arbitrary degree, the left side is at most $z_\lambda$. One direct proof expands $p_\lambda$ in Schur functions: the Haar norm sums squared symmetric-group characters over partitions of length at most $N$. When $|\lambda|\le N$, that length restriction removes no partition, and character orthogonality gives (5).

Expand (4) at $t=0$. Its term indexed by $k,(r_m)$ has total $t$ degree $k+\sum mr_m$. At every degree at most $N$, (5) turns that coefficient into

$$
\frac{s^k}{k!}\prod_{m\ge2}f_m^{r_m},
$$

which is exactly the coefficient of $G(t;s)$. Thus, for every fixed complex $s$,

$$
\boxed{H_N(t;s)=O(t^{N+1})\quad(t\to0).}
\tag{6}
$$

Only finitely many mode indices can occur at any fixed degree, so this coefficient argument applies directly to the infinite bath. In a sufficiently small disk it also follows from absolutely convergent series.

## A fixed analytic corridor for the complex bath

The only source conditions used in this construction are

$$
\operatorname{Re}f_m\le\alpha<1\quad(m\ge2),
\qquad |f_m|=O(P^m),\qquad P<1.
\tag{7}
$$

Here is one explicit construction of a rank-independent domain containing the entire activity segment $[0,1]$. Set

$$
\delta_0=\frac{P^{-1}-1}{2},\qquad
R_0=1+\delta_0<P^{-1},\qquad
M_1=\sum_{m\ge2}mR_0^{m-1}|f_m|<\infty,
$$
$$
\boxed{
0<\delta=\min\left\{\frac14,\frac{\delta_0}{2},
\frac{1-\alpha}{4M_1}\right\},\qquad
D=\{t\in\mathbb C:\operatorname{dist}(t,[0,1])<\delta\}.
}
\tag{8}
$$

For a nonzero bath, $M_1>0$. For the zero bath, omit the last restriction. The stadium $D$ is bounded and simply connected, with $0$ and $1$ strictly inside.

For $t\in D$, choose $x\in[0,1]$ with $|t-x|<\delta$. Since $|t|<R_0$,

$$
|t^m-x^m|\le mR_0^{m-1}|t-x|.
$$

Put

$$
a_m=\max(\operatorname{Re}f_m,0),\qquad
b_m=a_m+\delta mR_0^{m-1}|f_m|.
$$

Then

$$
\operatorname{Re}(t^mf_m)\le b_m,
\qquad
0\le b_m\le\alpha+\frac{1-\alpha}{4}<1,
\qquad \sum_{m\ge2}b_m<\infty.
\tag{9}
$$

Consequently

$$
C_D:=\prod_{m\ge2}(1-b_m)^{-1}<\infty.
\tag{10}
$$

All products and finite-rank expectations in (4) are holomorphic in $t$ on this same domain. Exponential mode decay gives locally uniform convergence of the bath, and (9) excludes every zero of $1-t^mf_m$ there.

## Uniform analytic norm and the Schwarz estimate

The CUE moment inequality underlying (5) also gives the following bound for any nonnegative summable $b_m<1$ and any complex $u$:

$$
\left|\mathbb E\left[
e^{\sum_{m\ge2}c_m|p_m|^2/m}
I_0(2\sqrt u\,|p_1|)\right]\right|
\le\prod_{m\ge2}(1-b_m)^{-1}e^{h(u)},
$$
$$
\operatorname{Re}c_m\le b_m,
\qquad h(u)=\frac{|u|+\operatorname{Re}u}{2}.
\tag{11}
$$

For clarity, rotation invariance identifies the expectation with the linear probe $e^{\sqrt u(p_1+p_{-1})}$. Its modulus has real source $2\operatorname{Re}\sqrt u\,\operatorname{Re}p_1$. Expanding that real probe and the positive bath, then applying $\mathbb E|p_\lambda|^2\le z_\lambda$, sums to (11). This bound controls an analytic family; it does not replace the complex coefficients in (4).

The function $h$ is positively homogeneous and subadditive, and $h(z)\le|z|$. For $t=x+(t-x)$ as above,

$$
h(ts)\le xh(s)+h((t-x)s)\le h(s)+\delta|s|.
\tag{12}
$$

Apply (11) to $F_N$ and use $|1-t^mf_m|\ge1-b_m$ for $G$. Uniformly over $D$ and all ranks,

$$
\boxed{|H_N(t;s)|\le2C_D e^{h(s)+\delta|s|}.}
\tag{13}
$$

Let $\varphi:D\to\mathbb D$ be a Riemann map with $\varphi(0)=0$, and define

$$
q_D=|\varphi(1)|\in(0,1),\qquad c_D=-\log q_D>0.
\tag{14}
$$

For fixed $s$, divide $H_N$ by the right side of (13), compose with $\varphi^{-1}$, and apply the iterated Schwarz lemma to the zero of order $N+1$ in (6). It follows that

$$
|H_N(1;s)|\le2C_D e^{h(s)+\delta|s|}q_D^{N+1},
$$

which proves (1).

The positivity of $c_D$ already suffices for the theorem. A fully elementary, although very weak, explicit lower bound is available. The function $u(t)=-\log|\varphi(t)|$ is positive harmonic away from $0$. Since $D$ contains the disk of radius $\delta$ around $0$, Schwarz's lemma gives $u(\delta/2)\ge\log2$. Join $\delta/2$ to $1$ by $n=\lceil4/\delta\rceil$ equal steps. Disks of radius $\delta/2$ centered on this segment lie in $D$, and each step is at most half that radius. The disk Harnack inequality loses at most a factor three per step. Therefore

$$
\boxed{c_D\ge(\log2)\,3^{-\lceil4/\delta\rceil}>0.}
\tag{15}
$$

The first such disk has the pole $0$ only on its boundary, so the positive harmonic Harnack estimate applies in its interior. No numerical conformal map or unstated uniformity in rank is required. Bound (15) can be extremely small; it is an existence-scale estimate, not a practical rank threshold.

## Consequence for the loop expansion

For each fixed compact set of fields, (1) gives

$$
B_N(s)=C_\infty^{\mathrm b}e^s+O(e^{-c_DN}).
\tag{16}
$$

Cauchy estimates give the same exponential rate for every fixed derivative order. In particular, the exact Ward current of batch 42 obeys

$$
J_N(s)=N\bigl(B_N'(s)-B_N(s)\bigr)
=O(Ne^{-c_DN})
\tag{17}
$$

locally uniformly in $s$. Thus the $O(1/N)$ current bound from that batch was a useful global inequality, but it is not the beginning of a nonzero inverse-rank correction series on compact field sets. Every fixed algebraic correction to the full bath response vanishes.

This conclusion concerns the complete CUE response, including its nonlinear fluctuations. It does not identify that response with the isolated quadratic clock factor of batch 41, whose determinant has its own inverse-rank correction. Nor does (16) permit continuation under a nonuniform infinite Laplace integral.

## Extension beyond the Laguerre contraction domain

The [physical Laguerre contraction](one-nome-laguerre-bath-tail-43.md) gives a more explicit bound at the actual one-nome source. The condition in the present theorem is $\operatorname{Re}f_m<1$, rather than $\operatorname{Re}f_m<1/2$. These domains differ because

$$
\left|\frac{f_m}{f_m-1}\right|<1
\quad\Longleftrightarrow\quad
\operatorname{Re}f_m<\frac12.
\tag{18}
$$

For example, take $f_2=3/4+i$ and $f_m=0$ for $m\ge3$. This is a stable complex bath with $|f_2|>1$ and $|f_2/(f_2-1)|>1$. Neither an absolute Taylor expansion in $f_2$ nor a contracting Laguerre coefficient ratio applies at this point. Nevertheless, the corridor above exists with any $\alpha\in[3/4,1)$, and (1) proves

$$
B_N(s)=\frac{e^s}{1-f_2}+O(e^{-c_DN})
\tag{19}
$$

locally uniformly in the entire field plane. The complex source is unchanged; the analytic parameter transports exact small-activity degree matching to its endpoint through a uniformly stable domain.

## Brief physical application and remaining tail

The actual one-nome source at $\theta=1.3$ satisfies the stronger certified bound $\operatorname{Re}f_m<0.21$ for $m\ge2$, so this general theorem applies. On the exact $\phi=5\pi/6$ Laplace cycle of [batch 42](one-nome-first-mode-ward-tail-42.md), define

$$
g_\phi=\sin^2(\phi/2),\quad
d_\phi=\operatorname{Re}(e^{i\phi}/f_1)>0,\quad
\alpha_\phi=d_\phi-\cos\phi>0,
$$
$$
\mathcal T_N(R)=\frac{e^{i\phi}}{f_1}\int_R^\infty
e^{-e^{i\phi}t/f_1}B_N(e^{i\phi}t)\,dt.
\tag{20}
$$

Integrating (1) only over a finite initial segment, and balancing its exponentially small error against the omitted Gaussian segment, gives the immediate corollary

$$
\boxed{
Z_N(f_1)=\frac{C_\infty^{\mathrm b}}{1-f_1}
+\mathcal T_N(R_N)+O(e^{-\gamma(N+1)}),
\quad
R_N=\frac{c_D(N+1)}{g_\phi+\delta},\quad
\gamma=\frac{c_D\alpha_\phi}{g_\phi+\delta}>0.
}
\tag{21}
$$

For completeness, before balancing, the error is at most

$$
\frac{C_D}{|1-f_1|}e^{-\alpha_\phi R}
+\frac{2C_D}{|f_1|E}
e^{-c_D(N+1)+ER},
\qquad
E=g_\phi-\alpha_\phi+\delta>0.
\tag{22}
$$

The signed tail is retained. The auxiliary radius controlled here grows linearly with $N$; a macroscopic single-trace source lies at radius proportional to $N^2$. No estimate of that region, no nonzero saddle incidence, and no full-pressure conclusion follow from (1) or (21).

The general result does establish that every fixed-order local loop expansion is already Gaussian: the missing information is nonuniform in the field and beyond all algebraic orders on compact sets. Iterating a finite number of local Ward equations cannot determine the remaining physical contour contribution without an additional estimate on that nonuniform region.
