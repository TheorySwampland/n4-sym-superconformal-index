# Weighted Hardy tail and complete phase transfer

Date: 2026-10-23. The weighted tail left open in [the Hardy cutoff note](one-nome-hardy-cutoff-33.md), equation (14), admits an explicit estimate with a determinant shift proportional to $N$. It gives a relative error in the complete complex Gram pairing, rather than an error multiplied by the global maximum of its density. Combining it with the full-phase approximation produces a lower bound in source degree $O(N^2)$ for the auxiliary positive-kernel Gram operator. The constants are too large to establish a lower bound for $(6/7)^{\mathsf D}D_N$ in the physical norm. The metric correction is retained below. This result concerns operator norms and does not assert a pressure for the signed index.

The entry, current report front and completion assessment were read in full. The actual Whittaker operator, including its bottom-part norm factor, is the one in [the norm obstruction](one-nome-whittaker-norm-obstruction-32.md). Only new weighted estimates are developed here. The derivation and interval author calculation await separate review.

## Weighted estimate

Use $K_k$, $b$, $M_\nu$, and $Q_k$ from the positive-kernel construction in the [Hardy note](one-nome-hardy-cutoff-33.md). Thus

$$
c_m\ge0,\qquad
b(U)=\exp\sum_{m\ge1}\frac{c_m}{m}|p_m(U)|^2,
$$
$$
E_k:=M_b-K_k
=\sum_\nu\frac{c_\nu}{z_\nu}M_\nu Q_kM_\nu^*.
\tag{1}
$$

After multiplication by the Vandermonde, $Q_k$ is the complement of the coordinate Fourier projection onto exponents at least $-k$. Let an additional positive pair weight be

$$
w(U)=w_0\exp\sum_{m\ge1}\frac{t_m}{m}|p_m(U)|^2,
\qquad t_m\in\mathbb R,\quad w_0>0.
$$

Fix $\rho>1$ such that $\sum_m c_m\rho^{2m}/m<\infty$, and define

$$
A_w=\sum_m\frac{|t_m|}{m},\qquad
A_{bw}=\sum_m\frac{|t_m+c_m|}{m},\qquad
B_c(\rho)=\sum_m\frac{c_m(\rho^{2m}-1)}m,
\tag{2}
$$

assuming the first two sums are finite. If $F$ is a symmetric Laurent polynomial with exponent at least $-L$ in every individual variable, put

$$
q_N=\frac{\rho^{-(k-L)}}{\rho-1}
\exp\left[N\left(2A_w+2A_{bw}+\frac12B_c(\rho)\right)\right],
\qquad
\delta_N=(1+q_N)^N-1.
\tag{3}
$$

Then the complete weighted tail obeys

$$
\boxed{
\sum_\nu\frac{c_\nu}{z_\nu}
\|Q_k(M_\nu^*F)\|_{L^2(w\,dU)}^2
\le\delta_N^2\int wb|F|^2\,dU.
}
\tag{4}
$$

In particular, taking $w=b|W_{N,p}|$ in the exact Cauchy–Schwarz reduction of the Hardy note gives

$$
\boxed{
\bigl\||W_{N,p}|^{1/2}E_kF\bigr\|_2
\le\delta_N
\left(\int b^2|W_{N,p}||F|^2dU\right)^{1/2}.
}
\tag{5}
$$

This is relative to the actual positive main integral. There is no global supremum of $b|W|$ on the right.

For $L=\beta N+O(\log N)$ and $k=\chi N+O(\log N)$, the error decays exponentially in $N$ whenever

$$
\boxed{
\chi>\beta+\mathcal C(\rho),\qquad
\mathcal C(\rho)=
\frac{2A_w+2A_{bw}+B_c(\rho)/2}{\log\rho}.
}
\tag{6}
$$

Thus the weighted bridge has an $O(N)$ coordinate threshold. Equation (6) is a sufficient bound, not a sharp threshold.

## Conditional oscillation

If the angles in a subset $J$ of $j$ coordinates are changed while all other angles remain fixed, then

$$
\bigl||p_m(U)|^2-|p_m(V)|^2\bigr|\le4Nj.
$$

Indeed, write the power sum as the unchanged part, of modulus at most $N-j$, plus the changed part, of modulus at most $j$. The cross term changes by at most $4(N-j)j$, and the squared changed part by at most $j^2$.

Consequently the ratio between the largest and smallest conditional values of a weight $\exp(\sum_m a_m|p_m|^2/m)$ is at most

$$
\exp\left(4Nj\sum_m\frac{|a_m|}{m}\right).
\tag{7}
$$

Only interactions involving the changed coordinates enter this bound. Using a global oscillation over all $N$ angles here would unnecessarily lose a factor $e^{O(N^2)}$ for a single tail.

## Coordinate tail proof

Write $G=\Delta F$, with $\Delta(z)=\det[z_i^{N-j}]$. Haar measure becomes flat torus measure on this antisymmetric function, and the minimum exponent of $G$ in each coordinate is still at least $-L$.

In the coordinate calculation below, $d\mu_{\mathbb T^N}$ denotes normalized flat torus measure. The common Weyl normalization cancels from both sides of the estimates.

Let $Q_j$ project onto Fourier exponents below $-k$ in coordinate $j$, and set $Q_J=\prod_{j\in J}Q_j$. A one-coordinate negative tail is exactly a radial continuation $z_j\mapsto z_j/\rho$, followed by convolution and a factor $\rho^{-k}$. The convolution multiplier at exponent $n<-k$ is $\rho^{n+k}$. Its kernel has $L^1$ norm at most

$$
\sum_{\ell\ge1}\rho^{-\ell}=\frac1{\rho-1}.
\tag{8}
$$

Jensen's inequality for the absolute convolution kernel, followed by (7) for $w$, therefore yields

$$
\|Q_J f\|_{L^2(w)}^2
\le(\rho-1)^{-2j}\rho^{-2kj}e^{4NjA_w}
\int w(U)|f(U_{J,\rho})|^2d\mu_{\mathbb T^N},
\tag{9}
$$

where $U_{J,\rho}$ divides the coordinates in $J$ by $\rho$. This argument uses no orthogonality in the weighted measure.

Apply (9) to $f=p_\nu(z^{-1})G(z)$ and sum the positive coefficients $c_\nu/z_\nu$. The Gaussian sum becomes

$$
\exp\sum_m\frac{c_m}{m}
|P_m^{\mathrm{rest}}+\rho^mP_m^J|^2.
$$

For $|P_m^{\mathrm{rest}}|\le N-j$ and $|P_m^J|\le j$, its ratio to $b(U)$ is bounded by

$$
\exp\left[Nj B_c(\rho)\right].
\tag{10}
$$

The required elementary inequality is

$$
2(\rho^m-1)(N-j)j+(\rho^{2m}-1)j^2
\le Nj(\rho^{2m}-1).
$$

Finally, multiply $G$ by $\prod_{j\in J}z_j^L$. The result is analytic in those coordinates, so ordinary polydisk radial contraction gives a factor $\rho^{2Lj}$. Comparing the conditional weight $wb$ to its conditional minimum and maximum costs at most $e^{4NjA_{bw}}$ by (7). Thus

$$
\sum_\nu\frac{c_\nu}{z_\nu}
\|Q_J(p_\nu^*G)\|_{L^2(w)}^2
\le q_N^{2j}\int wb|G|^2d\mu_{\mathbb T^N}.
\tag{11}
$$

The full complementary projection is the exact inclusion–exclusion sum

$$
Q_k=1-\prod_{j=1}^N(1-Q_j)
=\sum_{\varnothing\ne J}(-1)^{|J|+1}Q_J.
$$

Minkowski's inequality in the direct sum of the weighted spaces indexed by $\nu$ gives a bound by $\sum_{J\ne\varnothing}q_N^{|J|}=(1+q_N)^N-1$. Undoing the Vandermonde isometry proves (4). All sums are justified by positivity and the assumed exponential summability.

## Complete phase transfer

The estimate now combines with the existing full-phase approximation. Let

$$
\Phi(U)=\frac{\overline{W_{N,p}(U)}}{|W_{N,p}(U)|},
\qquad
\|G_N-\Phi\|_\infty\le\epsilon_N,
\tag{12}
$$

where $G_N$ is symmetric, has total central charge zero, and has minimum coordinate exponent at least $-L_N$. The Fourier construction in [the Hardy note](one-nome-hardy-cutoff-33.md) supplies $L_N=O(N)$ and $\epsilon_N=e^{-cN+O(\log N)}$ while retaining every mode of $W_{N,p}$.

Let $R'$ be the restriction map for the positive metric $g_m'=(1+c_m)^{-1}$ and $A_N'=R'^*M_WR'$. Use test vectors

$$
v_N=R'^*S^k1,\qquad z_N=R'^*S^kG_N.
$$

Both have homogeneous source degree $d=Nk$. Since $0\le K_k\le M_b$,

$$
\|v_N\|\,\|z_N\|
\le(1+\epsilon_N)Z_N,
\qquad Z_N=\int b\,dU.
$$

The Gram numerator is $\langle K_k1,W K_kG_N\rangle$. Write $M_N=\int b^2|W|dU$. Equation (5), applied to both test functions, bounds the two cross errors and the quadratic error relative to $M_N$. It gives the finite-rank lower estimate

$$
\boxed{
\|A_N'|_{\Lambda_{Nk}}\|
\ge
\left[\frac{1-\epsilon_N}{1+\epsilon_N}
-2\delta_N-\delta_N^2\right]\frac{M_N}{Z_N},
}
\tag{13}
$$

whenever the bracket is positive. This retains the complete complex phase of $W$; the absolute value appears only in the chosen comparison quotient after that phase has been approximated by an explicit test function.

For $c_m=\max(|1-p^m|^{-1}-1,0)$, the positive quotient estimate already established in the Hardy note yields

$$
\liminf_{N\to\infty}N^{-2}\log(M_N/Z_N)
\ge0.4940031
\qquad(\theta=1.3).
\tag{14}
$$

Therefore (13) is an actual lower bound at degree $O(N^2)$ for this auxiliary Gram operator, once the explicit cutoff condition (6) is met.

## Physical metric and damping cost

For the physical norm put $g_m=|1-p^m|$ and $g_m'=\min(g_m,1)$. In degree $d$, define the diagonal matrix

$$
T p_\nu=\left(\prod_{m\in\nu}\frac{g_m}{g_m'}\right)^{1/2}p_\nu,
\qquad
\|T\|\le\eta_0^d,
\qquad
\eta_0=\sup_m\max(g_m,1)^{1/(2m)}.
$$

The two finite Gram matrices satisfy $A_N'=T A_N T$. The actual Whittaker operator differs from $A_N$ only by the diagonal unitary stable-norm phase, including the full bottom-part correction. Hence

$$
\boxed{
\|r^{\mathsf D}D_N|_{\Lambda_d}\|
\ge r^d\eta_0^{-2d}\|A_N'|_{\Lambda_d}\|.
}
\tag{15}
$$

For $k/N\to\chi$, equations (13)–(15) supply the lower exponent

$$
0.4940031-\chi\left(\log(1/r)+2\log\eta_0\right).
\tag{16}
$$

The present constants do not make (16) positive at $r=6/7$.

For this application the weight coefficient is $t_m=c_m+\Re f_m^{(0)}\ge0$. If $g_m\le1$, it equals $g_m^{-1}-\Re(1-p^m)^{-1}\ge0$; if $g_m>1$, it equals $1-\Re(1-p^m)^{-1}>0$. Thus the absolute sums in (2) are ordinary positive sums here. At $\rho=103/100$, the [interval author calculation](one-nome-weighted-hardy-tail-34.py) gives

$$
1075.4355<\mathcal C(103/100)<1075.4356
\qquad(\theta=1.3).
\tag{17}
$$

This is the extra cutoff before the phase bandwidth is added. Even if the metric cost and phase bandwidth were omitted, $(6/7)^d$ would overwhelm the available positive rate. In fact, the comparison quotient itself is at most a fixed prefactor times $e^{A_wN^2}$, with $A_w<4.412$, so replacing the trial value $0.494$ by its maximal possible value would not repair this particular bound.

Equation (17) is a limitation of the explicit sufficient estimate, not a lower bound on the necessary bandwidth and not an obstruction to a better argument. The weighted Hardy bridge is now quantitative and complete for the positive kernel, but a sufficiently inexpensive transfer to the physical damped norm remains open. The actual signed trace requires additional cancellation information in any case.

## Author calculation

Run

```sh
uv run --with mpmath python research/n4-sym-index-dressed-entropy/work/one-nome-weighted-hardy-tail-34.py
```

The interval calculation retains all modes through explicit geometric tails and verifies (17), $A_w<4.412$, and the admissible annulus condition $\rho^2|p|<1$. It checks the new numerical constants only; it does not promote the auxiliary Gram lower bound to the physical damped target.
