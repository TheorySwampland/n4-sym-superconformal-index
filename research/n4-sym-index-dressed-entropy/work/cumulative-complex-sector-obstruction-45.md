# Complex phase obstruction for a complete sector

Date: 2026-10-25. Batch 45. A nearby complex physical phase gives an exact cubic essential growth for the first complete Fredholm sector. For every fixed rank $N\ge1$,

$$
\boxed{\lim_{\tau\downarrow0}\tau^3\log
\left|G_N^{(1)}\left(x_i=e^{-2\epsilon},\ p=q=-e^{-3\epsilon}\right)\right|
=\frac{\pi^4}{384},\qquad
\epsilon=\tau(1-i\sqrt3).}
\tag{1}
$$

All five fugacity moduli are exactly the physical grading radii, and $pq=x_1x_2x_3$. Consequently a uniform $O(\tau^{-2})$ logarithmic Wiener estimate for an untruncated complete sector is false. There is also an obstruction to a finite-jet version with only $O(\sqrt H+\log H)$ additional degree cost. This is a statement about one signed sector, not a lower bound for the full index or its $N^2$ coefficient entropy. In particular, the rank and small-radius limits in (1) are not interchanged.

The [entry](../ENTRY.md) was reread in full. The exact first-sector formula and physical coefficient norm are those of [batch 41](cumulative-fredholm-upper-41.md) and [batch 42](cumulative-exterior-factor-42.md#projected-parity-obstruction). The purpose is to distinguish a possible estimate after joint physical projection or sector cancellation from an impossible estimate for each full sector separately. No numerical calculation is used; this new derivation awaits separate review.

## Exact first-sector integral

For $0<\kappa<2$, set $\rho=e^{-\kappa\tau}$. The exact convergent representation is

$$
G_N^{(1)}=-\frac1{2\pi i}\oint_{|y|=\rho}
\frac{y^{N+1}}{(1-y)^2}e^{H_\tau(y)}\frac{dy}{y},
\qquad
H_\tau(y)=\sum_{k\ge1}\frac{\gamma_k}{k}
(y^k+y^{-k}-2).
\tag{2}
$$

At the physical fugacities in (1),

$$
\gamma_k=
\begin{cases}
\displaystyle\frac{(1+e^{-3k\epsilon})^2}{(1-e^{-2k\epsilon})^3}-1,&k\text{ odd},\\[6pt]
\displaystyle\frac{(1-e^{-3k\epsilon})^2}{(1-e^{-2k\epsilon})^3}-1,&k\text{ even}.
\end{cases}
\tag{3}
$$

The annulus $e^{-2\tau}<|y|<e^{2\tau}$ is an absolute convergence domain for $H_\tau$. The only additional singularity relevant to a local deformation of (2) is the explicit pole at $y=1$.

Since $\epsilon^3=-8\tau^3$, expansion of the rational functions in (3) at the origin gives

$$
\gamma_k=-\frac1{16(k\tau)^3}+r_k\quad(k\text{ odd}),
\qquad
\gamma_k=r_k\quad(k\text{ even}),
\qquad |r_k|\le\frac C{k\tau}.
\tag{4}
$$

Here $C$ is independent of $k$ and $\tau$ for $0<\tau\le1$. In the odd case the would-be quadratic pole cancels: the expansion before substituting $\epsilon$ is $1/(2(k\epsilon)^3)+O((k\epsilon)^{-1})$. For $k\tau\ge1$, the actual rational functions decay exponentially, and the subtracted cubic term is bounded by $C/(k\tau)$, proving the same uniform estimate. The denominators have no zero along the ray $(1-i\sqrt3)\mathbb R_{>0}$.

## Unique leading saddle

On the unit circle, (4) gives

$$
H_\tau(e^{i\theta})=\tau^{-3}\Phi(\theta)+O(\tau^{-1}),
\qquad
\Phi(\theta)=\frac18\sum_{\substack{k\ge1\\k\text{ odd}}}
\frac{1-\cos(k\theta)}{k^4},
\tag{5}
$$

uniformly in $\theta$. The real function $\Phi$ has its unique maximum modulo $2\pi$ at $\theta=\pi$: every summand is bounded by $2/k^4$, and the $k=1$ summand is strictly smaller away from $\pi$. Its value and local expansion are

$$
\Phi(\pi)=\frac14\sum_{k\text{ odd}}\frac1{k^4}
=\frac{\pi^4}{384},
\qquad
\Phi(\pi+v)=\frac{\pi^4}{384}
-\frac{\pi^2v^2}{128}+O(|v|^3).
\tag{6}
$$

The error in (5) has the useful local difference bound

$$
\left|H_\tau(-e^{iv})-H_\tau(-1)
-\tau^{-3}\bigl[\Phi(\pi+v)-\Phi(\pi)\bigr]\right|
\le\frac C\tau |v|.
\tag{7}
$$

Indeed, after using (4), its left side is bounded by a constant times
$\tau^{-1}\sum_{k\ge1}\min\{v^2,k^{-2}\}=O(|v|/\tau)$.
With $v=\tau^{3/2}s$, equations (6) and (7) therefore give the ordinary Gaussian local limit

$$
H_\tau(-e^{i\tau^{3/2}s})-H_\tau(-1)
\longrightarrow-\frac{\pi^2s^2}{128}.
\tag{8}
$$

For completeness, this local limit can be used in the original contour without crossing the pole at one. Deform only a fixed small arc around $-\rho$ to the corresponding unit-circle arc, adding two short radial connectors away from $y=1$. On the undeformed circle and connectors, splitting the mode sum at $k\tau=1$ shows

$$
\operatorname{Re}H_\tau(re^{i\theta})
=\tau^{-3}\Phi(\theta)+O(\tau^{-1}),
\qquad e^{-\kappa\tau}\le r\le1.
\tag{9}
$$

For the cubic term in (4), the radial antisymmetric part is purely imaginary, and the real radial correction contains $\cosh(k\log r)-1=O((k\tau)^2)$ for $k\tau\le1$; its summed cost is $O(\tau^{-1})$. The residual modes obey the same bound, while the exponentially decaying tail is $O(1)$. Thus the part outside that arc is exponentially smaller than the maximum by $e^{-c/\tau^3+O(\tau^{-1})}$. Inside the arc, (7) supplies a Gaussian integrable bound after the scaling in (8). These estimates justify the local asymptotic even though the fugacities are complex.

For fixed $N$, the prefactor at the saddle is
$-(-1)^{N+1}/(1+1)^2=(-1)^N/4$. Consequently (2) has the more precise asymptotic

$$
\boxed{
G_N^{(1)}
=(-1)^N\frac{\sqrt2}{\pi^{3/2}}\tau^{3/2}
\exp\left[-4\sum_{k\text{ odd}}\frac{\gamma_k}{k}\right]
\bigl(1+o(1)\bigr).
}
\tag{10}
$$

The Gaussian factor is
$(2\pi)^{-1}\int_{\mathbb R}e^{-\pi^2s^2/128}\,ds=4\sqrt2/\pi^{3/2}$.
By (4), the real logarithm of the exponential in (10) is
$\pi^4/(384\tau^3)+O(\tau^{-1})$, proving (1).

## Consequence for physical coefficients

Write the fully refined sector as $G_N^{(1)}=\sum_c g_N(c)x^c$, using the four independent physical fugacities and their cone grading $h(c)$. Define

$$
A_N^{(1)}(H)=1+\sum_{h(c)\le H}|g_N(c)|,
\qquad
M_N^{(1)}(\tau)=1+\sum_c|g_N(c)|e^{-\tau h(c)}.
\tag{11}
$$

Evaluation at the phases in (1) cannot exceed the coefficient Wiener norm. Hence

$$
\boxed{
\liminf_{\tau\downarrow0}\tau^3\log M_N^{(1)}(\tau)
\ge\frac{\pi^4}{384}.
}
\tag{12}
$$

In particular, no bound $\log M_N^{(1)}(\tau)=O(\tau^{-2})$ is possible, even at one fixed rank.

The corresponding cumulative statement is

$$
\boxed{
\limsup_{H\to\infty}\frac{\log A_N^{(1)}(H)}{H^{3/4}}
\ge\frac{\pi\,2^{1/4}}3.
}
\tag{13}
$$

To prove it, suppose the limsup on the left is less than a number $K$. Then $A_N^{(1)}(H)\le C_K e^{K H^{3/4}}$. Abel summation, or the Laplace–Stieltjes identity for (11), yields

$$
\limsup_{\tau\downarrow0}\tau^3\log M_N^{(1)}(\tau)
\le\max_{z\ge0}\{Kz^{3/4}-z\}
=\frac{27K^4}{256}.
$$

Comparing with (12) proves (13). This argument uses absolute refined coefficients; specializing the three scalar variables together in (1) does not require their coefficients to have a common sign.

As a concrete restriction on a proposed projected estimate, there cannot be constants, at fixed $N$, giving for every $H$ and small $\tau$

$$
\log A_N^{(1)}(H)
\le H\tau+C\tau^{-2}+O(\sqrt H+\log(H+2)).
\tag{14}
$$

Choosing $\tau=H^{-1/3}$ in (14) would give $O(H^{2/3})$, contradicting (13). Thus the degree costs of the complete pairing cannot consist only of the $O(\sqrt d+\log d)$ terms coming from fixed finite Cauchy conditioning when $m=1$. A further degree cost, a restriction tied to the large-rank physical window, or cancellation between complete Fredholm sectors is required.

## Cancellation with the exact remainder

At these same phases, the original single-letter function does not have cubic growth. In fact,

$$
f_k=1-\frac{(1-e^{-2k\epsilon})^3}
{(1-(-1)^ke^{-3k\epsilon})^2},
\qquad |f_k|\le C e^{-k\tau},
\tag{15}
$$

with an absolute $C$. To see the uniform bound, treat odd and even $k$ as two functions of $s=k\tau>0$. Both have finite limit one at $s=0$, are bounded on compact positive intervals, and decay at least as $e^{-2s}$ at infinity. Their denominators cannot vanish on the ray $\epsilon/\tau=1-i\sqrt3$.

The exact $U(N)$ matrix integral therefore satisfies

$$
|I_N^U|\le\exp\left[C N^2\log\frac1{1-e^{-\tau}}\right].
\tag{16}
$$

For the stable factor
$F_\infty^U=\prod_{k\ge1}(1-p^k)(1-q^k)/\prod_i(1-x_i^k)$,
the elementary absolute product majorant gives

$$
\log|(F_\infty^U)^{-1}|
\le\sum_{k\ge1}\frac1k
\left[\frac{3e^{-2k\tau}}{1-e^{-2k\tau}}
+\frac{2e^{-3k\tau}}{1-e^{-3k\tau}}\right]
\le\frac{13\pi^2}{36\tau}.
\tag{17}
$$

Thus the exact normalized index $R_N=I_N^U/F_\infty^U$ obeys

$$
\log|R_N|\le C N^2\log\frac1{1-e^{-\tau}}
+\frac{13\pi^2}{36\tau}.
\tag{18}
$$

At fixed $N$, its magnitude is exponentially smaller than (10). Define the exact analytic remainder $E_N=R_N-1-G_N^{(1)}$. Equations (10) and (18) imply

$$
\boxed{E_N/G_N^{(1)}\longrightarrow-1}
\tag{19}
$$

along the phases in (1). Its formal coefficients are exactly those of the sum of the sectors $m\ge2$, understood with the finite physical cutoff; in particular its onset is $h\ge4(N+2)$. Equation (19) is a concrete cancellation of the first complete sector by the exact remaining series. It does not assume convergence of an infinite analytic sum of individual sector integrals. The analytic remainder is defined by subtraction from $R_N$, and its identification with higher sectors is coefficientwise.

## Scope for the large-rank problem

Equations (1) and (13) do not settle the original entropy conjecture. They keep $N$ fixed and concern a single complete sector. At $H\asymp N^2$, growth of order $H^{3/4}$ for a fixed sector is still subleading to $N^2$. No lower bound uniform at $m\asymp N$ is proved, and no lower bound survives automatically after summing signed sectors. The actual full-index cumulative $5/4$ upper bound from batch 42 is unchanged.

The obstruction explains why cancelling the apparent third scalar denominator in each fixed homogeneous relative metric need not produce a $\tau^{-2}$ bound after the whole physical contraction is summed: the omitted homogeneous degree cost must be large enough to reproduce (12). A viable improvement may retain that degree information inside the rank-dependent cutoff, or perform cancellation between sectors before applying an absolute norm. Treating the complete normal-ordered sector as a uniformly bounded two-denominator operator is excluded by (12).
