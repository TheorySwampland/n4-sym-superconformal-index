# First-mode Ward current and the retained contour tail

Date: 2026-10-25. The two unstable first-Fourier directions can be restored in the actual full unitary integral while keeping every higher-mode interaction. A circle integration-by-parts identity gives a quantitative first-mode response estimate with an explicit $1/N$ factor, uniformly over the complex auxiliary field. At the physical source $\theta=1.3$, it yields

$$
Z_N(f)=\frac{B_N(0)}{1-f_1}
+\mathcal T_N(R_N)+O(N^{-\kappa}),
\qquad R_N=\frac{\log N}{\sin^2(5\pi/12)},\qquad \kappa>0.94.
\tag{1}
$$

Here $B_N(0)$ is the full higher-mode bath integral and $\mathcal T_N$ is one explicit signed tail on a globally valid Laplace contour. The tail is retained, not set to zero. Thus (1) does not prove confinement or the physical pressure. It identifies the entire remaining obstruction after a growing auxiliary-field core has been integrated with controlled error.

The entry was reread in full. This new analytic derivation awaits separate review. It uses the physical source bounds already certified in [batch 41](one-nome-clock-hessian-41.md); no new numerical worker or independent review was used.

## Full source and bath moment norm

Use probability Haar measure on $U(N)$, put $p_m(U)=\operatorname{Tr}U^m$, $p_{-m}=\overline{p_m}$, and $p_0=N$. The physical index is

$$
\mathcal I_N=\mathcal C^{-1}Z_N(f),
\qquad
Z_N(f)=\mathbb E_{U(N)}\exp\left[\sum_{m\ge1}\frac{f_m}{m}p_mp_{-m}\right].
\tag{2}
$$

The source is

$$
p=e^{-\theta/17-5\pi i/102},\qquad q=p^{50},\qquad
\xi=ie^{-\theta},\qquad
f_m=1-\frac{(1-\xi^m)^3}{(1-p^m)(1-q^m)}.
\tag{3}
$$

Separate only the first mode:

$$
\mathcal B(U)=\sum_{m\ge2}\frac{f_m}{m}|p_m|^2,
\qquad
a_1=0,\quad a_m=\max(\operatorname{Re}f_m,0)\quad(m\ge2),
$$
$$
v_m=\frac{m}{1-a_m},\qquad
C_b=\prod_{m\ge2}(1-a_m)^{-1}.
\tag{4}
$$

At $\theta=1.3$, the certificate gives $a_m<0.21$ for every $m\ge2$. The source decays exponentially, so $C_b$ and every weighted sum used below are finite. No modulus of $f_m$ is substituted for its real part in the stability condition.

For every finite sequence of nonnegative integers $\nu_m$,

$$
\boxed{
\mathbb E\left[
\prod_m|p_m|^{2\nu_m}
e^{\sum_{m\ge2}a_m|p_m|^2/m}
\right]
\le C_b\prod_m v_m^{\nu_m}\nu_m!.
}
\tag{5}
$$

To justify (5), the Frobenius expansion and unitary Schur orthogonality give

$$
\mathbb E|p_\lambda|^2
=\sum_{\mu\vdash|\lambda|,\,\ell(\mu)\le N}\chi^\mu(\lambda)^2
\le\sum_{\mu\vdash|\lambda|}\chi^\mu(\lambda)^2
=z_\lambda.
$$

Expand the positive exponential in (5), apply this inequality termwise, and sum
$\sum_{k\ge0}a^k(k+\nu)!/k!=\nu!(1-a)^{-\nu-1}$ independently in each mode. Truncation and monotone convergence cover the infinite bath. In particular,

$$
\mathbb E e^{\operatorname{Re}\mathcal B}\le C_b.
\tag{6}
$$

A version with a real linear first-mode source will also be needed. For real $x$, rotation invariance discards unequal powers in the expansion of $e^{x(p_1+p_{-1})}$. The same argument gives

$$
\mathbb E\left[e^{x(p_1+p_{-1})+\sum_{m\ge2}a_m|p_m|^2/m}\right]
\le C_b e^{x^2},
\tag{7}
$$

with a factor $v_m$ for an additional $|p_m|^2$, $m\ge2$, and a factor $1+x^2$ for an additional $|p_1|^2$. For distinct higher modes, these factors multiply. These are balanced polynomial moment bounds, not an assertion of independence under the finite-rank bath.

## Entire first-mode response

Define

$$
F_N(a,b)=\mathbb E e^{\mathcal B+a p_1+b p_{-1}}.
$$

For fixed $N$, compactness of the unitary group makes this entire in both variables. Common rotation of $U$ implies

$$
F_N(a,b)=B_N(ab),\qquad
B_N(s)=\sum_{k\ge0}\frac{s^k}{(k!)^2}
\mathbb E\left[|p_1|^{2k}e^{\mathcal B}\right].
\tag{8}
$$

Equivalently, $B_N(s)=\mathbb E[e^{\mathcal B}I_0(2\sqrt{s}\,|p_1|)]$; the power series makes the square-root choice irrelevant. Set

$$
h(s)=\frac{|s|+\operatorname{Re}s}{2}.
$$

Choosing $a=b=\sqrt{s}$ in (7) proves the rank-uniform bound

$$
\boxed{|B_N(s)|\le C_b e^{h(s)}.}
\tag{9}
$$

The [full bath reduction](one-nome-first-mode-bath-reduction-42.md) proves compact convergence of this transform and the stable higher-mode limit. The next estimate controls the signed departure from the finite-rank Gaussian response $B_N(0)e^s$, with an explicit rate and a field window that grows with rank.

## Exact circle Ward identity

Let $z_j=e^{i\theta_j}$ and let $\Delta(z)$ be the Vandermonde. Integrate the periodic total derivative

$$
\sum_{j=1}^N\partial_{\theta_j}
\left[z_j e^{\mathcal B+a p_1+b p_{-1}}|\Delta(z)|^2\right]
$$

over all eigenangles. The density is smooth and vanishes at collisions, so there is no collision-boundary term. The identity

$$
\sum_j z_j\partial_{\theta_j}\log|\Delta|^2
=i(N-1)p_1
$$

follows by pairing $j,k$ and using
$(z_j-z_k)\cot((\theta_j-\theta_k)/2)=i(z_j+z_k)$.
Differentiating the complete source then gives

$$
\boxed{
Nb\bigl(B_N'(s)-B_N(s)\bigr)
=-a\,\mathbb E[p_2e^V]
+\sum_{m\ge2}f_m\,
\mathbb E[(p_mp_{1-m}-p_{m+1}p_{-m})e^V],
}
$$
$$
s=ab,\qquad V=\mathcal B+a p_1+b p_{-1}.
\tag{10}
$$

Every higher mode remains in (10). Exponential source decay justifies differentiating and summing before integration.

Rotation charge gives entire functions $S_{2,N}$ and $R_{m,N}$ such that

$$
\mathbb E[p_2e^V]=b^2S_{2,N}(s),\qquad
\mathbb E[p_mp_{1-m}e^V]=bR_{m,N}(s),\quad m\ge2.
$$

Therefore the apparent division by $b$ in (10) is removable, and

$$
\boxed{
N(B_N'-B_N)=J_N,
\qquad
J_N(s)=-sS_{2,N}(s)
+\sum_{m\ge2}f_m\bigl(R_{m,N}(s)-R_{m+1,N}(s)\bigr).
}
\tag{11}
$$

This is an exact current identity. It is not a closed differential equation for $B_N$: the signed bath correlations on its right remain necessary data.

## Uniform bound for the retained current

Introduce finite constants

$$
A=\sqrt{v_2/2},
\qquad
D=\sum_{m\ge2}|f_m|
\left(\sqrt{v_mv_{m-1}}+\sqrt{v_mv_{m+1}}\right),
$$
$$
L=\max\left\{
e(A+D),\quad
\sqrt{v_2}+D+(\sqrt2-1)|f_2|\sqrt{v_2}
\right\}.
\tag{12}
$$

For example, if $a_m\le\alpha<1$, then

$$
A\le(1-\alpha)^{-1/2},\qquad
D\le\frac{2}{1-\alpha}\sum_{m\ge2}m|f_m|.
\tag{13}
$$

First expand each charged expectation at the origin. The $k$th coefficient of $R_{m,N}$ contains

$$
\frac{\mathbb E[p_mp_{1-m}p_1^kp_{-1}^{k+1}e^{\mathcal B}]}
{k!(k+1)!}.
$$

Weighted Cauchy–Schwarz and (5) bound this by
$C_b\sqrt{v_mv_{m-1}}/k!$. When $m=2$, the extra first-mode factor changes the two factorials but gives the same bound. Similarly the $k$th coefficient of $S_{2,N}$ is bounded by
$C_b\sqrt{v_2}/\sqrt{k!(k+2)!}\le C_bA/k!$. It follows that

$$
|J_N(s)|\le C_b(A|s|+D)e^{|s|}.
\tag{14}
$$

For large fields, the real-source estimate (7) is stronger. Put $a=b=\sqrt{s}$, $r=|s|$, and $x=\operatorname{Re}\sqrt{s}$, so $x^2=h(s)$. Weighted Cauchy–Schwarz gives

$$
|\mathbb E[p_2e^V]|\le C_b\sqrt{v_2}e^{h(s)},
$$
$$
|\mathbb E[p_mp_{1-m}e^V]|
\le C_b\sqrt{v_mv_{m-1}}e^{h(s)}\quad(m\ge3),
$$
$$
|\mathbb E[p_2p_{-1}e^V]|
\le C_b\sqrt{v_2(1+h(s))}e^{h(s)}.
\tag{15}
$$

Divide (10) by $b$ and use $|a/b|=1$. For $r\ge1$, one has $h(s)\le r$ and $\sqrt{1+h(s)}/\sqrt r\le\sqrt2$, giving the second constant in (12). For $r\le1$, (14) gives the first. Thus

$$
\boxed{
|B_N'(s)-B_N(s)|\le\frac{C_bL}{N}e^{h(s)}
\quad\text{for every }s\in\mathbb C.
}
\tag{16}
$$

Integrating the exact identity (11) from the origin yields

$$
B_N(s)-B_N(0)e^s
=\frac1N\int_0^s e^{s-z}J_N(z)\,dz.
\tag{17}
$$

For a ray $s=Re^{i\phi}$ with $\phi\not\equiv0\pmod{2\pi}$, let

$$
c_\phi=\cos^2(\phi/2),\qquad g_\phi=\sin^2(\phi/2).
$$

Equations (16)--(17) prove

$$
\boxed{
|B_N(Re^{i\phi})-B_N(0)e^{Re^{i\phi}}|
\le\frac{C_bL}{Ng_\phi}
\left(e^{c_\phi R}-e^{R\cos\phi}\right).
}
\tag{18}
$$

This estimate holds with the entire complex bath at every rank. In particular, on the negative real axis it is at most $C_bL/N$, uniformly over the whole axis. It is stronger than a compact-field central-limit statement.

## Global physical Laplace contour

Write $f=f_1$ and $w=1/f$. For $\operatorname{Re}w>0$, the Bessel Laplace identity and finite-rank Fubini give

$$
Z_N(f)=\frac1f\int_0^\infty e^{-s/f}B_N(s)\,ds.
\tag{19}
$$

For each fixed $N$, (6) and $|p_1|\le N$ also give

$$
|B_N(s)|\le C_b\exp\bigl(2N|\operatorname{Re}\sqrt{s}|\bigr).
\tag{20}
$$

Thus (19) can be rotated to any ray reached through a sector on which $\operatorname{Re}(e^{i\phi}/f)>0$. The closing arcs vanish by (20), and $B_N$ has no pole. This is a deformation of the complete finite-rank integral, not a formal large-rank Gaussian contour.

The existing physical enclosure at $\theta=1.3$ implies

$$
\frac1{f_1}=a-ib,
\qquad 0.057<a<0.058,\qquad0.128<b<0.130.
\tag{21}
$$

Choose $\phi=5\pi/6$. Then

$$
d_\phi:=\operatorname{Re}(e^{i\phi}/f)
=\frac{b-\sqrt3a}{2}>0.
$$

The entire angular sector from $0$ to $5\pi/6$ has a positive quadratic margin. Hence

$$
\boxed{
Z_N(f)=\frac{e^{i\phi}}f\int_0^\infty
e^{-e^{i\phi}t/f}B_N(e^{i\phi}t)\,dt,
\qquad\phi=5\pi/6.
}
\tag{22}
$$

Define

$$
\alpha_\phi=d_\phi-\cos\phi>0,
\qquad e_\phi=c_\phi-d_\phi>0,
\qquad g_\phi=\alpha_\phi+e_\phi,
$$
$$
\mathcal T_N(R)=\frac{e^{i\phi}}f\int_R^\infty
e^{-e^{i\phi}t/f}B_N(e^{i\phi}t)\,dt.
\tag{23}
$$

The integral defining this tail is absolutely convergent at each fixed rank by (20). Its sign and phase are not discarded.

Insert (18) only into the finite interval $[0,R]$ of (22), and integrate $B_N(0)e^s$ exactly. This gives

$$
\boxed{
\left|Z_N(f)-\frac{B_N(0)}{1-f}-\mathcal T_N(R)\right|
\le C_b\left[
\frac{e^{-\alpha_\phi R}}{|1-f|}
+\frac{L\,e^{e_\phi R}}{N|f|g_\phi e_\phi}
\right].
}
\tag{24}
$$

For $R_N=\log N/g_\phi$, both errors have the same rank power:

$$
\boxed{
\kappa=\frac{\alpha_\phi}{g_\phi}
=\frac{2\sqrt3(1-a)+2b}{2+\sqrt3}>0.94.
}
\tag{25}
$$

Equations (24)--(25) prove (1) with a completely specified finite constant. The bath factor $B_N(0)$ can subsequently be replaced by its stable higher-mode limit if a corresponding convergence estimate is supplied; (24) itself does not require that replacement.

## Why a bent contour does not remove the remaining estimate

The rank-uniform positive envelope (9) has a pointwise obstruction that is stronger than a straight-ray test. At the physical source,

$$
h(s)-\operatorname{Re}(s/f)
=\frac{|s|}{2}+\operatorname{Re}\left[\left(\frac12-\frac1f\right)s\right]
\ge\delta|s|,
$$
$$
\boxed{\delta=\frac12-\left|\frac12-\frac1f\right|>0.}
\tag{26}
$$

Indeed, $\delta>0$ is equivalent to $\operatorname{Re}f>1$. Consequently this particular positive majorant is nonintegrable along every proper unbounded contour, including bent and spiraling contours. This is a failure of the majorant, not a lower bound on the signed integrand or on the physical index.

For comparison, among straight rays with $d_\phi>0$, the smallest positive-Haar coefficient produced after taking the auxiliary Gaussian modulus is

$$
\inf_\phi\frac{c_\phi}{d_\phi}=\operatorname{Re}f
\qquad (\operatorname{Re}f>0).
\tag{27}
$$

To see this, put $t=\tan(\phi/2)$ and $w=a-ib$. The ratio is
$[a(1-t^2)+2bt]^{-1}$; its minimum occurs at $t=b/a$ and equals $a/(a^2+b^2)=\operatorname{Re}f$. Thus an optimized Gaussian rotation does not improve on the direct first-mode triangle bound. The earlier [complete Gaussian contour](one-nome-gaussian-contour-35.md) repaired fixed-rank integrability; (26) explains why allowing a nonlinear Laplace path does not by itself repair its growing-rank positive estimate.

The Ward identity supplies a different gain: the signed response in the growing core has a controlled $1/N$ current. It reduces the unknown part of the full integral to $\mathcal T_N(R_N)$ in (23). The [complete first-mode reduction](one-nome-first-mode-bath-reduction-42.md) also proves $B_N(0)\to\prod_{m\ge2}(1-f_m)^{-1}$, and the [nonlinear first-trace bound](one-nome-first-trace-nonlinear-tail-42.md) controls the original full-integral region $|p_1|\ge0.99N$. The auxiliary tail still contains the nonuniform first-mode response and all higher-mode correlations. Proving it small, finding a nonzero saddle contribution to it, or controlling its cancellations is the remaining problem. No restriction of particle configurations and no omission of the two unstable directions was used in reaching this exact decomposition.

The auxiliary-field tail is not an event of the form $|p_1|\ge rN$ in the original unitary integral. The separate [nonlinear first-trace estimate](one-nome-first-trace-nonlinear-tail-42.md) controls such an extreme-trace event. Combining the two estimates requires keeping this distinction: no direct identification of their integration domains has been made.
