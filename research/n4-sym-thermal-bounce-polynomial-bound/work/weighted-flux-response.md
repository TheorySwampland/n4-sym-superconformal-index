# Radially weighted null-flux response

The exact null-flux oscillator in [plane-wave-second-order.md](plane-wave-second-order.md) admits a uniform real-parameter expansion after a fixed exponential weight in string mass. The weight controls arbitrarily high oscillator levels without counting their degeneracy. Nevertheless, the weighted operator is not holomorphic on any disk around zero flux: genuine square-root thresholds from successive levels accumulate there. This gives a concrete string-theory benchmark for the distinction between uniformly small real corrections and a complex analytic-source disk.

The operator considered here is the completed internal nonzero-mode plane-wave oscillator, in its canonical occupation-space identification. It includes the bosonic and fermionic vacuum cancellation already established in the companion note. It excludes center-of-mass motion, the separate fermion-zero-mode splitting, and the mixed Freund–Rubin completion. Evaluation at a different flat rest momentum for each level is a direct sum of these specified benchmarks, not one fixed-$p^+$ background Hamiltonian on all states.

## Exact direct sum

Let $n\geq1$ label a closed-string oscillator level, and impose

\[
\sum_{r\geq1}rN_{r,L}=\sum_{r\geq1}rN_{r,R}=n,
\qquad N_r=N_{r,L}+N_{r,R}.
\]

At the flat rest value $p^+=m_n/\sqrt2$, set

\[
u=\sqrt{\alpha'}\mu,\qquad a_n^2=2nu^2,
\qquad
\mathcal D_n(u)=\alpha'\big[M^2_{n,\rm osc}(u)-M^2_{n,\rm osc}(0)\big].
\]

The exact completed operator on the occupation basis is

\[
\mathcal D_n(u)
=2\sum_{r\geq1}N_r
\left(\sqrt{r^2+2nu^2}-r\right).
\tag{1}
\]

For real $u$, its positive norm is attained by mode-one bosons in both chiral sectors:

\[
\|\mathcal D_n(u)\|
=4n\left(\sqrt{1+2nu^2}-1\right).
\tag{2}
\]

On $\mathcal H=\bigoplus_{n\geq1}\mathcal H_n$, let $\mathsf N$ act by $n$ and define the mass weight

\[
V_s=e^{-s\sqrt{\mathsf N}},\qquad s>0,
\qquad \mathcal D_s(u)=V_s\left(\bigoplus_n\mathcal D_n(u)\right)V_s.
\tag{3}
\]

For every real $u$, this is a bounded operator. Since $\sqrt{1+t}-1\leq t/2$ for $t\geq0$,

\[
\boxed{
\|\mathcal D_s(u)\|
\leq4u^2\sup_{n\geq1}n^2e^{-2s\sqrt n}
\leq\frac{64e^{-4}}{s^4}\,u^2.
}
\tag{4}
\]

There is no multiplicity factor: the norm of an orthogonal direct sum is the supremum of its block norms. A trace or a thermal source sum would require its own weights and overlaps and is not inferred from (4).

## Every finite order has a uniform remainder

Put $b_k=\binom{1/2}{k}$. The coefficient of $u^{2k}$ in (1) is

\[
\mathcal D_{n,k}
=2b_k(2n)^k\sum_{r\geq1}\frac{N_r}{r^{2k-1}},
\qquad
\|\mathcal D_{n,k}\|=2^{k+2}|b_k|n^{k+1}.
\tag{5}
\]

Define the weighted coefficient $\mathcal D_{s,k}$ by the direct sum and the two weights in (3). Its exact norm is

\[
C_k(s):=\|\mathcal D_{s,k}\|
=2^{k+2}|b_k|
\sup_{n\geq1}n^{k+1}e^{-2s\sqrt n}.
\tag{6}
\]

The absolute derivative of order $m\geq1$ of $\sqrt{1+t}$ decreases on $t\geq0$. Its integral Taylor remainder therefore obeys

\[
\left|\sqrt{1+t}-1-\sum_{k=1}^{K}b_kt^k\right|
\leq |b_{K+1}|t^{K+1},\qquad t\geq0.
\]

Using the occupancy constraint before taking the direct-sum norm proves, for every real $u$,

\[
\boxed{
\left\|\mathcal D_s(u)-\sum_{k=1}^{K}\mathcal D_{s,k}u^{2k}\right\|
\leq C_{K+1}(s)|u|^{2K+2}.
}
\tag{7}
\]

Thus each fixed-order remainder is controlled uniformly over all levels. At $K=1$, this specializes to the weighted version of the explicit quartic remainder in the companion note. Applying the real expansion only below a level cutoff is unnecessary for this weighted norm.

The coefficients have an explicit factorial bound:

\[
\begin{aligned}
C_k(s)
&\leq2^{k+2}|b_k|
\left(\frac{k+1}{s}\right)^{2k+2}e^{-2k-2}\\
&\leq\frac{|b_k|(2k+2)!}{2^k s^{2k+2}}.
\end{aligned}
\tag{8}
\]

For the second inequality use $\sup_{x\geq0}x^{2k+2}e^{-2sx}\leq(2k+2)!/(2s)^{2k+2}$. The first bound comes from the actual continuous maximum and is sharper. Since integer $n$ can approach $[(k+1)/s]^2$ with negligible relative error as $k\to\infty$, this also describes the leading growth of the coefficient norm. The mass weight does not turn the series into a convergent power series at zero.

Choosing the remainder index $m=K+1$ near $s/(\sqrt2|u|)$ in the first line of (8), and using $|b_m|=O(m^{-3/2})$, gives an optimized upper scale

\[
\inf_K
\left\|\mathcal D_s(u)-\sum_{k=1}^{K}\mathcal D_{s,k}u^{2k}\right\|
\leq O_s\!\left(|u|^{-1/2}e^{-\sqrt2s/|u|}\right)
\quad(u\to0,\ u\in\mathbb R).
\tag{9}
\]

This is an upper bound on an optimally truncated remainder, not a lower bound or a computed Stokes coefficient. It follows from (7)–(8); no Borel summability theorem is assumed.

## Complex sector and absence of an analytic disk

The branch continuing (1) from real $u>0$ is holomorphic in $\operatorname{Re}u>0$. On a compact subset of that half-plane, the weighted direct sum converges in operator norm, since the block growth is at most polynomial in $n$ and $|u|$.

For a fixed angular margin $0<\delta\leq\pi/2$, assume $|\arg u|\leq\pi/2-\delta$. Along the straight Taylor integral, $t=2nu^2/r^2$ satisfies $|\arg t|\leq\pi-2\delta$ and

\[
|1+vt|\geq\sin\delta\,(1+v|t|),\qquad0\leq v\leq1.
\]

The same derivative estimate then gives

\[
\left\|\mathcal D_s(u)-\sum_{k=1}^{K}\mathcal D_{s,k}u^{2k}\right\|
\leq(\sin\delta)^{1/2-(K+1)}
C_{K+1}(s)|u|^{2K+2}.
\tag{10}
\]

Consequently the optimally truncated upper scale in such a sector is
$\exp[-\sqrt{2\sin\delta}\,s/|u|]$ times a power of $|u|^{-1}$. A fixed angular margin is essential in this estimate.

There is no holomorphic disk around $u=0$, however small. The matrix element on a mode-one state in level $n$ is the nonzero weighted function

\[
4ne^{-2s\sqrt n}\left(\sqrt{1+2nu^2}-1\right),
\]

with genuine branch points

\[
u=\pm\frac{i}{\sqrt{2n}}.
\tag{11}
\]

If the full weighted operator had a holomorphic extension to a disk about zero, each bounded block matrix element would have one. Equation (11), with its accumulation at zero, contradicts that claim. Exponentially small block weights do not remove the branch points. The real expansion and sectorial remainder bounds are compatible with this failure of disk analyticity.

## Relation to the thermal source problem

At local string scale in the bounce core, the background RR strength in string units is small, of order $\sqrt\epsilon$ in the notation of [string-scale-core.md](string-scale-core.md). The present null-background benchmark shows how a fixed exponential mass weight can control a real perturbation even when no common complex-flux disk exists. Its exponentially small optimal-remainder scale can also be read directly from levels $n\asymp|u|^{-2}$, where the first oscillator threshold is reached.

This does not identify the thermal source vector with the weight $V_s$, nor prove that the corrected Kasner core has the exact plane-wave Hamiltonian. The flux parameter is not the boundary time variable in problem 117. The useful distinction is narrower: the analytic-source assumption in [radial-source-kernel.md](radial-source-kernel.md) cannot be inferred from levelwise analyticity plus radially damped real norm bounds. Conversely, failure of an analytic disk does not by itself imply a large real response or a large value at the selected bounce point. A complete thermal calculation must retain its actual spectral weight, complex contour, and the combined source and kinetic operator.
