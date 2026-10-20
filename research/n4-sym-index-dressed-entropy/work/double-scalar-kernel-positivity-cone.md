# Full scalar kernel positivity cone

Date: 2026-10-20. On the coincident exterior scalar ray near a primitive cubic phase, the nonnegativity of every logarithmic Fourier coefficient has an exact threshold. The threshold is already detected by mode three. In this cone the complete scalar kernel has only a linear-rank radial singularity cost. Evaluating the diagonal Fourier sum exactly improves the regulator power from twice the rank to the rank itself. The argument concerns a complete kernel whose Haar zeros have been retained; it does not restore those zeros after they have been used in a retained-core determinant. These deductions await independent review.

The complete kernel and its earlier cubic-tube estimate are in [double-scalar-full-kernel-tube.md](double-scalar-full-kernel-tube.md). Write

$$
Q_{t,u}(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\qquad
K_m(Z)=\prod_{i<j}Q_{t,u}(z_i/z_j),
\qquad
c(t,u)=\frac{1-tu}{(1-t)(1-u)}.
\tag{1}
$$

All variables $z_j$ in this note lie on the unit circle. Simultaneous scalar inversion preserves $Q$ exactly.

## Exact threshold

Set

$$
t=u=e^{\eta+i\phi},\qquad
\phi=\frac{2\pi}{3}+\sigma,\qquad
\eta>0,\qquad
s=|\sigma|\le\frac{\pi}{36}.
\tag{2}
$$

The logarithmic Fourier coefficient after scalar inversion is

$$
A_k=\operatorname{Re}\left(1-e^{-k\eta}e^{ik\phi}\right)^2
=1-2e^{-k\eta}\cos(k\phi)+e^{-2k\eta}\cos(2k\phi).
\tag{3}
$$

The sign of the phase in the first expression does not affect its real part. Define

$$
\eta_{\mathrm c}(s)=\frac13\log\bigl(\cos(3s)+\sin(3s)\bigr).
\tag{4}
$$

Then

$$
\boxed{\quad A_k\ge0\text{ for every }k\ge1
\quad\Longleftrightarrow\quad
\eta\ge\eta_{\mathrm c}(s).\quad}
\tag{5}
$$

For $r=e^{-k\eta}$ and $\theta=k\phi$, factor (3) as

$$
A_k=\bigl(1-r(\cos\theta+|\sin\theta|)\bigr)
\bigl(1-r(\cos\theta-|\sin\theta|)\bigr).
\tag{6}
$$

The second factor is strictly positive. Hence $A_k\ge0$ is equivalent to

$$
e^{k\eta}\ge\cos(k\phi)+|\sin(k\phi)|.
\tag{7}
$$

At $k=3$, the right side is $\cos(3s)+\sin(3s)$, proving necessity.

For sufficiency, first consider $k=3\ell$. The induced $\ell^1$ operator norm of the planar rotation $R(x)$ is $|\cos x|+|\sin x|$. Its submultiplicativity gives

$$
\begin{aligned}
\cos(k\phi)+|\sin(k\phi)|
&=\cos(3\ell\sigma)+|\sin(3\ell\sigma)|\\
&\le\|R(3\sigma)^\ell\|_1\\
&\le\bigl(\cos(3s)+\sin(3s)\bigr)^\ell
=e^{k\eta_{\mathrm c}(s)}.
\end{aligned}
\tag{8}
$$

Now suppose $3\nmid k$. If $ks\le\pi/6$, the angle $k\phi$, up to sign and an integer multiple of $2\pi$, lies in $[\pi/2,5\pi/6]$. Therefore

$$
\cos(k\phi)+|\sin(k\phi)|\le1<e^{k\eta}.
\tag{9}
$$

If $ks>\pi/6$, use the following uniform lower bound on the threshold. The function $g(x)=\log(\cos x+\sin x)$ is concave on $[0,\pi/12]$, with $g(0)=0$. Thus $g(x)/x$ is decreasing there and

$$
\frac{\eta_{\mathrm c}(s)}s
=\frac{g(3s)}{3s}
\ge\frac{g(\pi/12)}{\pi/12}
=\frac{6\log(3/2)}\pi
>\frac{3\log2}\pi.
\tag{10}
$$

Consequently $k\eta\ge k\eta_{\mathrm c}(s)>\log\sqrt2$, while $\cos(k\phi)+|\sin(k\phi)|\le\sqrt2$. This proves (7) for the remaining modes. The case $s=0$ follows directly from (3).

The threshold has the expansion

$$
\eta_{\mathrm c}(s)=s-3s^2+6s^3+O(s^4).
\tag{11}
$$

Thus Fourier positivity extends slightly beyond the cone $s\le\eta$. When $\eta<\eta_{\mathrm c}(s)$, mode three is negative. This failure of Fourier positivity alone is not a lower bound on the kernel norm, and does not exclude a different norm argument outside this cone.

## Complete kernel bound

The following argument also applies to unequal exterior scalars. Put

$$
a=t^{-1},\qquad b=u^{-1},\qquad
\varepsilon=\min(1-|a|,1-|b|),\qquad r=1-\varepsilon,
\tag{12}
$$

and assume $0<\varepsilon\le1/2$, that $t,u$ lie in a fixed sufficiently small neighborhood of the same primitive cubic root, and that

$$
A_k=\operatorname{Re}\bigl[(1-a^k)(1-b^k)\bigr]\ge0
\qquad(k\ge1).
\tag{13}
$$

For $|z|=1$, define the positive function

$$
P_r(z)=|1-rz|^2
\frac{|1-rabz|\,|1-rab/z|}
{|1-raz|\,|1-ra/z|\,|1-rbz|\,|1-rb/z|}.
\tag{14}
$$

For every complex $d$ with $|d|\le1$ and $|z|=1$,

$$
\frac{|1-dz|}{|1-rdz|}\le r^{-1/2}.
\tag{15}
$$

Indeed, the difference of the squared denominator and $r$ times the squared numerator is $(1-r)(1-r|d|^2)\ge0$. For $d=a,b$, the reverse comparison satisfies

$$
\frac{|1-rdz|}{|1-dz|}
\le1+\frac{(1-r)|d|}{1-|d|}\le2.
\tag{16}
$$

Applying (15) to the two Haar factors and the two mixed numerator factors, and (16) to the four scalar denominator factors, yields

$$
|Q_{t,u}(z)|=|Q_{a,b}(z)|\le16r^{-2}P_r(z)\le64P_r(z).
\tag{17}
$$

The smoothing makes the Fourier series absolutely convergent:

$$
\log P_r(e^{i\theta})=-2\sum_{k\ge1}\frac{A_k r^k}{k}\cos(k\theta).
\tag{18}
$$

With $M=m(m-1)/2$ and $p_k(Z)=\sum_jz_j^k$, positivity gives

$$
\begin{aligned}
\log|K_m(Z)|
&\le M\log64-\sum_{k\ge1}\frac{A_k r^k}{k}\bigl(|p_k(Z)|^2-m\bigr)\\
&\le M\log64+m\sum_{k\ge1}\frac{A_k r^k}{k}.
\end{aligned}
\tag{19}
$$

The final sum should be evaluated before being bounded:

$$
\sum_{k\ge1}\frac{A_k r^k}{k}
=\log\frac{|1-ra|\,|1-rb|}{(1-r)|1-rab|}
\le\log\frac1\varepsilon+C.
\tag{20}
$$

The constant is uniform because $ab$ remains near a nontrivial cubic phase. The factor $c(t,u)$ is uniformly bounded on the same neighborhood. Therefore

$$
\boxed{\quad |c(t,u)^mK_m(Z)|\le e^{Cm^2}\varepsilon^{-m}.
\quad}
\tag{21}
$$

For the coincident ray (2) satisfying (5), $\varepsilon=1-e^{-\eta}\asymp\eta$ at small $\eta$, so (21) is $e^{Cm^2}\eta^{-m}$. It holds uniformly on the entire unit torus, including the Haar-zero locus by continuity. It also bounds the normalized torus integral of the modulus, with or without a Weyl factor $1/m!$.

On the exact cubic rays with unequal positive radial logs, the coefficient positivity proved in [double-scalar-full-kernel-tube.md](double-scalar-full-kernel-tube.md) verifies (13). Equation (20) consequently improves that note's regulator power from $\varepsilon^{-2m}$ to $\varepsilon^{-m}$ without imposing comparability of the two radial gaps.

## Scope

The threshold (5) is sharp for nonnegativity of every Fourier coefficient on the coincident ray. It is not asserted to be the boundary of all possible uniform kernel estimates. The result applies only after the full product (1), including its Haar zeros, has been assembled. Angular contour sides crossing poles, inherited residue operators, and the reconstruction of a full kernel after determinant extraction remain separate questions.
