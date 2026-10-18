# A scalar-dressed coefficient region

Date: 2026-10-18. The exact coefficient-window equality holds on an open four-dimensional scalar-dressed region adjoining every sufficiently large symmetric scalar onset. The proof combines the nonzero retained-rank residue, a compact coefficient filter, and the global open-string continuation. Finite string deficits permit a fixed outward contour; the remaining tail is suppressed before that contour is moved. These new deductions await independent review. They do not settle the universal proposition or the finite benchmark $(5,3,3,0)$.

## Statement

Use the four independent logarithmic radii $b=(b_1,b_2,b_3,b_p)$, with $b_q=b_1+b_2+b_3-b_p$. Fix a sufficiently small temperature $\beta$ and a sufficiently small open neighborhood $V$ of $b_\perp=(\beta,\beta,\beta)$ on the scalar boundary $b_1=0$. All other physical decays remain strictly positive. The formal pressure $P$ and its unique maximizing core are the branches established in [scalar-onset.md](scalar-onset.md) and [quantitative-core-coefficient.md](quantitative-core-coefficient.md). Put

$$
P_0(b_\perp)=P(0,b_\perp),\qquad
\alpha_0(b_\perp)=-\nabla_bP(0,b_\perp),
$$

$$
S_0(b_\perp)=P_0(b_\perp)
+b_\perp\cdot\alpha_{0,\perp}(b_\perp).
\tag{1}
$$

After shrinking $V$ if necessary, define

$$
\mathcal U=\{\alpha_0(b_\perp)+a e_1:
b_\perp\in V,\ a>0\}.
\tag{2}
$$

Then $\mathcal U$ is open in $\mathbb R^4$, lies in the specified domain $\mathscr D$, and is genuinely scalar-dressed. With the limits and exact signed coefficients fixed in the question,

$$
\boxed{
s_-(\alpha)=s_+(\alpha)
=\widehat s_{\rm dress}(\alpha)=S_0(b_\perp),
\qquad
\alpha=\alpha_0(b_\perp)+a e_1\in\mathcal U.
}
\tag{3}
$$

The rank limit is through all integers, at each fixed charge window, before that window shrinks. No uniformity in arbitrarily large scalar-root order is required.

On the symmetric slice, the onset and entropy are

$$
\alpha_0=(a_0,B,B,0),\qquad
a_0=\frac{s^3}{2},\qquad B=\frac{s^3-s}{2},\qquad
\beta=\frac\pi{\sqrt{(s+1)(3s-1)}},
$$

$$
S_0=\frac\pi2(s-1)\sqrt{(s+1)(3s-1)}.
\tag{4}
$$

Thus (3) includes every fixed $a>0$ on $(a_0+a,B,B,0)$ for all sufficiently large real $s$. Its neighborhood allows unequal transverse electric charges and a nonzero angular-charge difference.

The entropy in (4) follows from the core in [geometry.md](geometry.md): with $q=(s^2-1)/4$, its area variable is $A=q(3q+1-s)=(s-1)^2(s+1)(3s-1)/16$.

## Geometric value and upper bound

The geometric canonical maximizer remains unique at $b_1=0$, as proved in scalar-onset.md. The other four elementary decay costs are positive. The maximizing core has quotient charge $\alpha_0$, and adding the first electric dressing $a e_1$ has zero canonical cost. Consequently

$$
\widehat s_{\rm dress}(\alpha_0+a e_1)=S_0,
\qquad a\ge0.
\tag{5}
$$

The lower inequality follows by retaining that core and adding the stated nonnegative dressing. The reverse inequality follows from the canonical geometric bound at $(0,b_\perp)$. Uniqueness of the canonical core also means that the maximizing configuration is dressed when $a>0$.

The whole-torus index upper bound at every nearby positive first decay gives

$$
s_+(\alpha_0+a e_1)
\le P(\delta,b_\perp)
+(\delta,b_\perp)\cdot(\alpha_0+a e_1),\qquad \delta>0.
$$

Take $\delta\downarrow0$ after the prescribed coefficient-window limits. This proves

$$
s_+(\alpha_0+a e_1)\le S_0.
\tag{6}
$$

The remaining task is the lower bound.

## Rational scalar phase

First fix $b_\perp$ for which the selected maximizing scalar phase $\zeta=e^{i\theta_1^*(b_\perp)}$ is a root of unity, of fixed order $d$. The neighborhood is chosen so that $\zeta\ne1$ and $\zeta\ne\overline\zeta$. Let

$$
r_*=N-d,\qquad
\mathbf q_N=\operatorname{round}
\bigl[(r_*^2-1)\alpha_{0,\perp}(b_\perp)\bigr],
\qquad
\mathcal E_N=(N^2-1)P_0+b_\perp\cdot\mathbf q_N.
\tag{7}
$$

Coordinatewise nearest-integer rounding suffices. In particular $\mathbf q_N/N^2\to\alpha_{0,\perp}$ and its positive transverse grading is $O_\beta(N^2)$.

The endpoint amplitude of [scalar-endpoint-amplitude.md](scalar-endpoint-amplitude.md) extends from its symmetric integer specialization to this parameter set. Its proof uses a unique transverse phase maximum with fixed scalar phase, a nondegenerate three-dimensional complex Hessian, and the pointwise source-amplitude estimate. These properties persist on the chosen small neighborhood. The Gaussian margin is bounded away from zero there; at the symmetric high-temperature limit it is $(\sqrt3/2)^{3/2}$. Choosing the temperature sufficiently small makes the source error smaller than this margin. Rounding changes the Gaussian displacement by $O(1)$, which is already permitted by that argument. The polynomial degree, inward rank suppression, and endpoint-disk bounds are unchanged. The conjugate saddle is absent from the fixed scalar-phase slice.

Define $b_n=n(n-1)/2$, and let $\overline Q_r=I_{U(1)}^{-1}Q_r$, with this normalization applied before transverse extraction. The complete selected-root theorem of [scalar-retained-residue.md](scalar-retained-residue.md) therefore gives

$$
A_N=\frac{\zeta^{-b_N+b_d}}{d^2}
\overline Q_{N-d,\mathbf q_N}(\zeta),
$$

$$
\boxed{
|A_N|\ge c_{b_\perp,d}N^{-2}
\exp\!\left[\mathcal E_N-2dP_0N+d^2P_0\right].
}
\tag{8}
$$

Its full scalar-root contribution at charge $L=O(N^2)$ is $\zeta^{-L}A_N(1+O(e^{-cN}))$, after reducing the positive constant to absorb polynomial factors. All statements hold for every sufficiently large rank, without a congruence condition on $N$.

## Filter in the requested window

Fix $a>0$, write $\alpha=\alpha_0+a e_1$, and fix any sufficiently small window width $\epsilon>0$. Choose integers $K_N,M_N$ such that

$$
M_N\asymp\epsilon N^2,\qquad
K_N+\frac{M_N}{2}=\alpha_1N^2+O(1),
$$

$$
[K_N,K_N+M_N]
\subset\{L\ge0:|L/N^2-\alpha_1|<\epsilon\}.
\tag{9}
$$

For large $N$, the transverse label in (7) also lies strictly inside the other three components of $W_{N,\epsilon}(\alpha)$. Apply the compact filter

$$
\mathcal L_N(f)=2^{-M_N}\sum_{j=0}^{M_N}
\binom{M_N}{j}\zeta^{K_N+j}f(K_N+j).
\tag{10}
$$

Its absolute weights sum to one, so its magnitude is bounded by the maximum absolute exact coefficient in this slice of the requested window.

Let

$$
C_N(t)=[z^{q_{N,2}}w^{q_{N,3}}p^{q_{N,4}}]
I_{SU(N)}(t,z,w,p)=H_N(t)+R_N(t),
\tag{11}
$$

where $H_N$ is polynomial and $R_N$ is proper rational. Its finite poles are scalar roots on the unit circle. The uniform phase and root-order argument of [scalar-window-filter.md](scalar-window-filter.md) applies unchanged to the rounded labels and nearby radii above. It proves

$$
\mathcal L_N([t^L]R_N)=A_N(1+O(e^{-cN})).
\tag{12}
$$

In particular every other root is already controlled, including the conjugate phase. The proof retains the rank penalty $Nd'$ for root order $d'$ and the filter penalty $N^2/d'^2$; their sum is at least a positive multiple of $N^{4/3}$. Only $H_N$ remains.

## Polynomial contribution

The exact outer-contour identity in [scalar-filter-contour.md](scalar-filter-contour.md) gives, for every allowed $R>1$,

$$
\mathcal L_N([t^L]H_N)
=\frac1{2\pi i}\oint_{|t|=R}
C_N(t)\zeta^{K_N}t^{-K_N-1}
\left(\frac{1+\zeta/t}{2}\right)^{M_N}dt.
\tag{13}
$$

The proper part has zero outer integral; this identity does not estimate the polynomial part separately. On $|t|=e^x$ the kernel, including $dt/t$, has norm at most

$$
\exp\left[-\left(K_N+\frac{M_N}{2}\right)x
+\frac{M_Nx^2}{8}\right].
\tag{14}
$$

Use the actual global string continuation of [scalar-chain-continuation.md](scalar-chain-continuation.md), initially on $R_N=e^{c/N}$. Its deficit is $D=N-\text{number of strings}$. The estimates of [scalar-exterior-pressure.md](scalar-exterior-pressure.md) give fixed $c,\gamma>0$ and $B(c)<\infty$ such that the sum over $D\ge H$ is bounded on the full fugacity torus by

$$
\exp\left[(N^2-1)P(-c/N,b_\perp)+B(c)N-\gamma NH\right].
\tag{15}
$$

Transverse Cauchy extraction adds exactly $b_\perp\cdot\mathbf q_N$. Since

$$
P(-x,b_\perp)=P_0+\alpha_{0,1}x+O_\beta(x^2),
\tag{16}
$$

equations (9), (14), and (15) bound the tail's filtered outer integral by

$$
\exp\left[\mathcal E_N-{ac+\gamma H-B(c)\}N+O_\beta(1)\right].
\tag{17}
$$

Choose a fixed integer $H$ so large that

$$
ac+\gamma H-B(c)>2dP_0+1.
\tag{18}
$$

The constant $\gamma$ is independent of this fixed cutoff. Equations (8) and (17) make the high-deficit contribution $o(|A_N|)$.

For the finitely many deficits $D<H$, every string has bounded length. Their actual closed center-torus integrals are holomorphic on a common fixed annulus $1<|t|<e^{\tau_H}$. This domain is established before any physical cover is applied. On each fixed circle $|t|=e^\tau$ in that annulus their summed norm satisfies

$$
\sup\sum_{D<H}|\mathcal T_{N,D}|
\le\exp\left[(N^2-1)P(-\tau,b_\perp)+B_H(\tau)N\right],
\tag{19}
$$

where $B_H(\tau)$ is finite and independent of rank. Thus each of their scalar integrals in (13) may be moved from $R_N$ to this fixed circle. Transverse extraction commutes with the move by normal convergence on the common transverse chamber.

By (14), (16), and (19), the resulting contribution is bounded by

$$
\exp\left[\mathcal E_N
-\{a\tau-C_{\beta,\epsilon}\tau^2\}N^2
+O_{\beta,H,\tau}(N)\right].
\tag{20}
$$

Choose $0<\tau<\tau_H$ sufficiently small that $C_{\beta,\epsilon}\tau<a/2$. This choice is made after $H$ and is independent of rank. The $N^2$ gap in (20) dominates the linear-rank loss in (8). Combining (17)–(20) proves

$$
\boxed{\mathcal L_N([t^L]H_N)=o(|A_N|).}
\tag{21}
$$

The two contour scales are essential: the high-deficit tail is estimated at $e^{c/N}$, while each bounded-deficit term is moved to a fixed circle. No estimate of all strings on a fixed exterior annulus is asserted.

## Exact coefficient lower bound

Equations (10)–(12) and (21) give, at every sufficiently large rank,

$$
\max_{L\in[K_N,K_N+M_N]}|c_N(L,\mathbf q_N)|
\ge\frac12|A_N|.
\tag{22}
$$

Taking logarithms in (8) and dividing by $N^2$ yields the lower rate

$$
P_0+b_\perp\cdot\alpha_{0,\perp}=S_0.
$$

The support in (9) lies in each prescribed window for all large ranks. Taking the rank liminf first and then $\epsilon\downarrow0$ proves $s_-(\alpha)\ge S_0$ for every rational maximizing scalar phase. Together with (5)–(6), this proves (3) on that subset.

## Density and openness

The rational phase restriction can now be removed by window containment. On the symmetric onset family,

$$
\theta_1^*(s)=\frac{2\pi(s-1)}{3s-1},\qquad
\frac{d\theta_1^*}{ds}=\frac{4\pi}{(3s-1)^2}>0.
\tag{23}
$$

The phase depends real analytically on the three transverse radii. Its differential is nonzero at the symmetric base point by (23), and stays nonzero on a sufficiently small neighborhood. Hence points with $\theta_1^*/(2\pi)\in\mathbb Q$ are dense in $V$. Each such point has a finite root order, although those orders need not be bounded along an approximating sequence.

For arbitrary $b_\perp\in V$ and $a>0$, choose rational-phase points $b_{\perp,j}\to b_\perp$. Put

$$
a_j=\alpha_1-\alpha_{0,1}(b_{\perp,j}),\qquad
\alpha_j=\alpha_0(b_{\perp,j})+a_j e_1.
\tag{24}
$$

Then $a_j>0$ eventually, $\alpha_j\to\alpha$, and $S_0(b_{\perp,j})\to S_0(b_\perp)$. For every fixed window around $\alpha$, a sufficiently small window around one sufficiently late fixed $\alpha_j$ lies inside it. The already-proved rank liminf at that fixed point supplies the lower rate $S_0(b_{\perp,j})$ in the original window. Letting the original window shrink and then using continuity proves $s_-(\alpha)\ge S_0(b_\perp)$. The rank limit is never exchanged with the root-order or parameter limit.

Finally, the radial Hessian $D^2P$ is positive definite on this boundary neighborhood. Its transverse principal block is therefore invertible. The map

$$
(b_\perp,a)\longmapsto
\bigl(\alpha_{0,1}(b_\perp)+a,\alpha_{0,\perp}(b_\perp)\bigr)
\tag{25}
$$

has nonzero Jacobian determinant, equal up to sign to that transverse Hessian determinant. It maps $V\times(0,\infty)$ onto an open four-dimensional set. This establishes the stated openness as well as the exact entropy equality throughout that genuinely dressed set.

## Scope

The result covers one high-density scalar-dressed phase and its open neighborhood in the four index charges. It does not extend the temperature threshold to the finite fifth-root benchmark, settle all ordinary-core charges, or cover every other dressing phase and their interfaces. The universal statement remains unresolved. The root filter, analytic continuation, and deficit estimates above control the exact signed index coefficients in the stated region; no unsigned state-counting interpretation is used.
