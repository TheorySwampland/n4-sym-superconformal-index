# Critical full-bath heat profile and an actual zero obstruction

Date: 2026-10-25. Batch 45, baseline `fd973bf`. The complete physical higher-mode bath admits a macroscopic first-mode limit on the positive auxiliary axis. It gives the following locally uniform critical scaling, with both first-mode probes retained:

$$
\boxed{
\frac1{N^2}G_N\left(1+\frac\lambda{N^2},\frac\zeta{N^4}\right)
\longrightarrow B_\infty\,\mathfrak F(\lambda,\zeta),\qquad
\mathfrak F(\lambda,\zeta)=\int_0^{1/4}e^{\lambda v}I_0(2\sqrt{\zeta v})\,dv.
}
$$

The limit is uniform on every compact subset of $\mathbb C^2$. It is proved below for the actual complex bath, using a uniformly summable Laguerre expansion, an exact Toeplitz determinant identity below the auxiliary critical point, and an elementary positive-moment obstruction above it. No approximation uniform through the auxiliary critical edge is assumed.

Consequently the actual coupling has zeros at $1+(8\pi i k+o(1))/N^2$ for each fixed nonzero integer $k$. At coupling $g=1$, the actual source zeros occur at $-(j_{1,j}^2+o(1))/N^4$, the normalized macroscopic first-trace response tends to $1/8$, and the normalized complex first trace converges weakly to the uniform disk of radius $1/2$. The specified frozen-first finite operator has the same critical profile and zero obstruction.

These are actual asymptotic statements, not additional sufficient conditions. They rule out a uniform probe gap through the real critical coupling. The physical path $g=t f_1$, $0\le t\le1$, misses $g=1$, so its zero gap and the physical pressure remain unresolved. The entry was reread in full. No computation, child agent, or separate review was used.

## Complete source and bath

Write $p_m(U)=\operatorname{Tr}U^m$, and keep the fixed physical bath at $\theta=1.3$:

$$
H_N=\sum_{m\ge2}\frac{f_m}{m}|p_m|^2,
\qquad B_\infty=\prod_{m\ge2}(1-f_m)^{-1}\ne0.
$$

The physical coefficient certificate gives $\operatorname{Re}f_m<0.21<1/2$ for every $m\ge2$, and the coefficients decay exponentially. Define

$$
B_N(s)=\mathbb E[e^{H_N}I_0(2\sqrt s\,|p_1|)],
$$
$$
G_N(g,x)=\mathbb E[e^{H_N+g|p_1|^2}I_0(2N\sqrt x\,|p_1|)],
\qquad Z_N(g)=G_N(g,0).
\tag{1}
$$

These are the actual full-bath functions from the [radial heat equation](one-nome-radial-heat-zero-flow-44.md). The Bessel factor represents the two independent linear probes with product $x$; common rotation has not fixed a first-mode direction.

Set

$$
r_m=\frac{f_m}{f_m-1},\qquad
K_1=\prod_{m\ge2}\frac{1+|r_m|}{1-|r_m|}<\infty.
$$

The [batch-43 Laguerre identity](one-nome-laguerre-bath-tail-43.md) gives

$$
\frac{e^{H_N}}{B_\infty}
=\sum_{\boldsymbol k}
\left(\prod_{m\ge2}r_m^{k_m}\right)\Lambda_{\boldsymbol k}(U),
\qquad
\Lambda_{\boldsymbol k}=
\prod_{m\ge2}L_{k_m}(|p_m|^2/m).
\tag{2}
$$

Only finitely supported multi-indices occur. If $A(\boldsymbol k)$ is the number of active modes, the displacement-operator bound $|L_k(u)|\le e^{u/2}$ and the exact Haar moment inequality imply, for every real $h\ge0$,

$$
\boxed{
e^{-N^2h^2}\mathbb E\left[
e^{Nh(p_1+p_{-1})}|\Lambda_{\boldsymbol k}|
\right]\le2^{A(\boldsymbol k)}.
}
\tag{3}
$$

Indeed, replace each active Laguerre factor by $e^{|p_m|^2/(2m)}$, expand the real first-mode source, and apply the Schur moment bound to the balanced trace monomials. Each active higher mode contributes $(1-1/2)^{-1}=2$, while the first-mode sum is $e^{N^2h^2}$. Summing the absolute bounds in (3) against the coefficients in (2) gives exactly $K_1$, independently of $N$ and $h$. This is the control needed to pass from fixed higher-mode polynomials to the complete complex bath at a macroscopic first-mode source.

## Subcritical exponential-moment estimate

Fix $0\le h\le h_0<1/2$, a finite integer $M$, and independent complex probes $t_m,s_m$ for $2\le m\le M$. Let

$$
D_N(h;\boldsymbol t,\boldsymbol s)=
\mathbb E\exp\left[
Nh(p_1+p_{-1})+\sum_{m=2}^M(t_mp_m+s_mp_{-m})\right].
$$

This is the Toeplitz determinant with symbol

$$
\phi(z)=\exp\left[Nh(z+z^{-1})+
\sum_{m=2}^M(t_mz^m+s_mz^{-m})\right].
$$

The symbol is a nonvanishing exponential of a Laurent polynomial. Thus the analytic hypotheses of the exact Borodin--Okounkov identity hold. In the normalization of [Basor--Widom, equation (1)](https://arxiv.org/pdf/math/9909010), that identity is

$$
D_N(h;\boldsymbol t,\boldsymbol s)
=\exp\left[N^2h^2+\sum_{m=2}^M mt_ms_m\right]
\det(I-U_NV_N),
\tag{4}
$$

where $U_N(i,j)=b_{N+i+j+1}$, $V_N(i,j)=c_{-N-i-j-1}$, $b=\phi_-/\phi_+$, and $c=b^{-1}$. Here $\phi_+$ and $\phi_-$ are the positive- and negative-power factors of the displayed exponential.

Choose $R>1$ close enough to one that

$$
\eta=\log R-h_0(R-R^{-1})>0.
$$

This is possible because the derivative at $R=1$ is $1-2h_0>0$. On a fixed compact set of the complex probes, Cauchy's coefficient bound on $|z|=R$ for $b$ and on $|z|=R^{-1}$ for $c$ gives

$$
|b_n|+|c_{-n}|
\le C R^{-n}e^{Nh(R-R^{-1})},\qquad n\ge1.
$$

Summing the two Hankel Hilbert--Schmidt norms therefore proves

$$
\|U_NV_N\|_1
\le\|U_N\|_2\|V_N\|_2
\le C' e^{-2N\eta}.
$$

The elementary Fredholm determinant bound then yields the actual exponential-moment estimate

$$
\boxed{
e^{-N^2h^2}D_N(h;\boldsymbol t,\boldsymbol s)
=\exp\left[\sum_{m=2}^M mt_ms_m\right]
\left(1+O(e^{-2N\eta})\right).
}
\tag{5}
$$

It is locally uniform in all complex probes and uniform for $0\le h\le h_0$. Cauchy differentiation is therefore valid: all fixed polynomial moments of the higher traces converge to independent circular Gaussian moments of variance $m$. In particular,

$$
\boxed{
e^{-N^2h^2}\mathbb E[e^{Nh(p_1+p_{-1})}\Lambda_{\boldsymbol k}]
\longrightarrow\mathbf1_{\{\boldsymbol k=0\}}
\quad(0\le h<1/2).
}
\tag{6}
$$

This argument supplies convergence of analytic exponential moments and their derivatives, not merely a weak Gaussian limit. Equation (3) now allows dominated convergence in the complete signed expansion (2).

## Supercritical bound without a saddle assumption

Only suppression of the pure real-source integral above $h=1/2$ is needed. It follows from a finite Toeplitz positivity test.

Let $h>1/2$. Choose an integer $J\ge1$ such that

$$
d_J=2h\cos\frac\pi{J+2}-1>0,
\qquad
\epsilon_J=\frac{d_J^2}{2J(J+1)}>0.
$$

For any probability measure $\rho$ on the circle, the $(J+1)$-dimensional matrix $T(\rho)=(\rho_{j-k})_{j,k=0}^J$ is positive semidefinite. The matrix with diagonal one, first off-diagonals $h$, and all remaining diagonals zero has smallest eigenvalue $-d_J$. Testing $T(\rho)$ on the corresponding unit vector and using Cauchy--Schwarz proves

$$
\boxed{
|\rho_1-h|^2+\sum_{m=2}^J\frac{|\rho_m|^2}{m}
\ge\epsilon_J.
}
\tag{7}
$$

For detail, the difference of the two quadratic forms is at most $2\sum_{m=1}^J|\rho_m-h\mathbf1_{m=1}|$, and the square of this quantity is at most $2J(J+1)$ times the left side of (7).

Put $r=\exp[-\epsilon_J/(4(J+1))]$. The elementary inequality

$$
|1-e^{i\theta}|^2\le r^{-1}|1-re^{i\theta}|^2
$$

gives the smoothed Weyl bound

$$
\log|\Delta(U)|^2
\le-\sum_{m\ge1}\frac{r^m}{m}|p_m|^2
+N\log\frac1{1-r}-\frac{N(N-1)}2\log r.
$$

Apply (7) to the empirical probability measure of each unitary matrix. Since $1-r^m\le-m\log r$,

$$
2h\operatorname{Re}\rho_1-
\sum_{m=1}^J\frac{r^m}{m}|\rho_m|^2
\le h^2-\epsilon_J+J(-\log r).
$$

Combining these estimates in the normalized Weyl integral, and dropping its factor $1/N!\le1$, proves

$$
\boxed{
e^{-N^2h^2}D_N(h;\boldsymbol0,\boldsymbol0)
\le\exp\left[-\frac{3\epsilon_J}{4}N^2+
N\log\frac1{1-r}\right].
}
\tag{8}
$$

Every fixed Laguerre product is a polynomial in the bounded quantities $|p_m|^2\le N^2$. Its absolute value is at most a fixed power of $N$ times a fixed constant. Equation (8) therefore implies

$$
\boxed{
e^{-N^2h^2}\mathbb E[e^{Nh(p_1+p_{-1})}\Lambda_{\boldsymbol k}]
\longrightarrow0\quad(h>1/2)
}
\tag{9}
$$

for every fixed multi-index, including the zero index. The bound (3) again permits passage through the entire complex bath series. No full-bath positive equilibrium or complex saddle has been presumed.

## Macroscopic auxiliary limit and edge control

Let

$$
K_N(v)=e^{-N^2v}B_N(N^2v),\qquad v\ge0.
$$

Equations (2)--(3), (6), and (9) prove the actual signed limit

$$
\boxed{
K_N(v)\longrightarrow
\begin{cases}B_\infty,&0\le v<1/4,\\0,&v>1/4.
\end{cases}
}
\tag{10}
$$

The complete bath stays in the argument until dominated convergence has been justified. In particular, evaluating only the pure first-mode model would not establish (10).

The established real-source Schur bound gives, at every rank and every $v\ge0$,

$$
\boxed{|K_N(v)|\le C_b,\qquad
|K_N(v)|\le C_b e^{N^2(2\sqrt v-v)},}
\tag{11}
$$

where $C_b=\prod_{m\ge2}(1-\max(\operatorname{Re}f_m,0))^{-1}<\infty$. The second estimate only uses $|p_1|\le N$ after taking the bath modulus.

No limit is needed at $v=1/4$. More explicitly, an interval $|v-1/4|<\varepsilon$ contributes at most a fixed constant times $\varepsilon$ to any of the compact-parameter heat integrals below, uniformly in rank. One first applies (10) off this interval, then lets $\varepsilon\downarrow0$. Thus neither an unproved edge-uniform Gaussian approximation nor a prescribed shrinking edge width enters the critical limit.

The companion [macroscopic bath-gap estimate](one-nome-macroscopic-bath-gap-45.md), equation (23), supplies a stronger quantified version below the edge: convergence is uniform for $0\le v\le1/4-\delta_N$ whenever $N\delta_N^{3/2}/\log N\to\infty$. Its equation (24) also proves a source zero gap in a complex tube around the positive auxiliary axis. These strengthen the available initial heat data; the argument here only needs the fixed-$v$ estimate and the uniform bound (11).

## Joint critical heat limit

For $g$ near one, the exact full heat period on the positive real auxiliary axis is

$$
G_N(g,x)=\frac{e^{-N^2x/g}}g
\int_0^\infty e^{-s/g}
I_0\left(\frac{2N\sqrt{xs}}g\right)B_N(s)\,ds.
\tag{12}
$$

It is valid whenever $\operatorname{Re}(1/g)>0$; finite-rank compactness justifies its Bessel--Gaussian identity. Substitute

$$
g_N=1+\frac\lambda{N^2},\qquad x_N=\frac\zeta{N^4},\qquad s=N^2v.
$$

The exact rescaled expression is

$$
\frac{G_N(g_N,x_N)}{N^2}
=\frac{e^{-\zeta/(N^2g_N)}}{g_N}
\int_0^\infty
e^{\lambda v/g_N}
I_0\left(\frac{2\sqrt{\zeta v}}{g_N}\right)K_N(v)\,dv.
\tag{13}
$$

On a fixed compact set of $(\lambda,\zeta)$, the integrand is bounded on every finite $v$ interval by (11). For $v\ge16$, one has $2\sqrt v-v\le-v/2$, so the second bound in (11) absorbs the factors $e^{O(v)+O(\sqrt v)}$ uniformly for all sufficiently large ranks. Dominated convergence, including the supremum over the parameter compact set, now proves

$$
\boxed{
N^{-2}G_N(1+\lambda/N^2,\zeta/N^4)
\longrightarrow B_\infty\mathfrak F(\lambda,\zeta)
}
\tag{14}
$$

locally uniformly on $\mathbb C^2$, with $\mathfrak F$ as in the opening statement. Cauchy differentiation is valid for both parameters.

The rescaled functions satisfy the exact equation

$$
\partial_\lambda\mathfrak F_N
=(\zeta\partial_\zeta^2+\partial_\zeta)\mathfrak F_N,
\qquad
\mathfrak F_N=N^{-2}G_N(1+\lambda/N^2,\zeta/N^4).
\tag{15}
$$

The limiting integral satisfies the same equation. The connected critical response is therefore retained at leading order. This differs from assuming that the coupling derivative in a microscopic normalized source equation is negligible.

## Actual critical trace law

At zero probe,

$$
\mathfrak F(\lambda,0)=\frac{e^{\lambda/4}-1}{\lambda},
\qquad \mathfrak F(0,0)=\frac14.
\tag{16}
$$

In particular $Z_N(1)\ne0$ for all sufficiently large ranks, and

$$
\boxed{
Z_N(1)=\frac{B_\infty}{4}N^2(1+o(1)),\qquad
\frac{Z_N'(1)}{N^2Z_N(1)}\longrightarrow\frac18.
}
\tag{17}
$$

There is also an actual weak limit of the normalized complex measure. Tilt Haar by $e^{H_N+|p_1|^2}/Z_N(1)$ and push it to $p_1/N$. Its total variation is uniformly bounded: apply (17) to the real bath coefficients $\operatorname{Re}f_m$, which satisfy the same hypotheses, to obtain

$$
\frac{\mathbb E e^{\operatorname{Re}H_N+|p_1|^2}}{|Z_N(1)|}
\longrightarrow
\frac{\prod_{m\ge2}(1-\operatorname{Re}f_m)^{-1}}{|B_\infty|}<\infty.
$$

Equation (14) and Cauchy differentiation show that all moments of $y=|p_1|^2/N^2$ converge to

$$
\boxed{\langle y^k\rangle_{g=1}\longrightarrow\frac{4^{-k}}{k+1}.}
\tag{18}
$$

Compact support, the uniform variation bound, and polynomial approximation imply weak convergence to the uniform measure on $[0,1/4]$. Common-rotation invariance restores the angular coordinate. Thus the normalized complex measure of $p_1/N$ converges weakly to density $4/\pi$ on the disk $|w|\le1/2$.

## Coupling zero and source zero

Every nonzero zero $\lambda_k=8\pi i k$, $k\in\mathbb Z\setminus\{0\}$, of (16) is simple. Local uniform convergence and Rouche's theorem therefore give actual coupling zeros

$$
\boxed{g_{N,k}=1+\frac{8\pi i k+o(1)}{N^2}.}
\tag{19}
$$

For each fixed $k$, the corresponding zero is simple for sufficiently large rank. The complex bath need not preserve conjugation symmetry of the finite-rank corrections.

At $g=1$, integrating the Bessel series gives

$$
\mathfrak F(0,\zeta)=\frac{I_1(\sqrt\zeta)}{2\sqrt\zeta},\qquad
\boxed{
\frac{G_N(1,\zeta/N^4)}{Z_N(1)}
\longrightarrow\frac{2I_1(\sqrt\zeta)}{\sqrt\zeta}.
}
\tag{20}
$$

The ratios have their removable values at $\zeta=0$. Using $I_1(iu)=iJ_1(u)$ and the simple positive zeros $j_{1,j}$ of $J_1$, equation (20) gives actual source zeros

$$
\boxed{x_{N,j}=-\frac{j_{1,j}^2+o(1)}{N^4},\qquad j\text{ fixed}.}
\tag{21}
$$

The connection formula and simplicity are recorded in [DLMF 10.27.6](https://dlmf.nist.gov/10.27.E6) and [DLMF 10.21(i)](https://dlmf.nist.gov/10.21.i). These are order-one Bessel zeros, reflecting the full critical disk distribution. The order-zero Bessel profile that follows from a single concentrated radial saddle is not the limit here.

A small actual zero-free disk is proved as well. The series in (20) obeys

$$
\left|\frac{2I_1(\sqrt\zeta)}{\sqrt\zeta}-1\right|
\le e^{|\zeta|/4}-1.
$$

Consequently, for all sufficiently large ranks,

$$
\boxed{
\inf_{|x|\le N^{-4}}
\left|\frac{G_N(1,x)}{Z_N(1)}\right|\ge\frac12.
}
\tag{22}
$$

The gap is confined to the microscopic scale. By (21), any probe disk of radius $R_N$ with $N^2R_N\to\infty$ contains a source zero at $g=1$ for every sufficiently large rank. Thus the previously proposed macroscopic zero-gap condition genuinely fails at this coupling.

## Transfer to the specified finite operator

Let $p_*$, $g_*=f_1(p_*)$, and $\mathcal Y_N(g,x)$ be exactly the [frozen-first finite family](frozen-first-mode-finite-operator-44.md), with cutoff $348N^2$. Its approximation keeps the complete physical bath and satisfies, for $\operatorname{Re}g\le3$ and $|\zeta|\le A$,

$$
|\mathcal Y_N(g,\zeta/N^4)-C(p_*)G_N(g,\zeta/N^4)|
\le e^{2\sqrt A}\,41e^{64+67N-17N^2/5}.
\tag{23}
$$

Since $C(p_*)B_\infty=1-g_*\ne0$, the actual finite operator therefore has the locally uniform limit

$$
\boxed{
N^{-2}\mathcal Y_N(1+\lambda/N^2,\zeta/N^4)
\longrightarrow(1-g_*)\mathfrak F(\lambda,\zeta).
}
\tag{24}
$$

Its coupling zeros and source zeros obey (19) and (21), respectively, with their own $o(1)$ corrections. Its value at $(g,x)=(1,0)$ is $(1-g_*)N^2/4\,(1+o(1))$, and its normalized probe satisfies (20) and the gap (22). Thus the failure of a probe gap through $g=1$ has been proved for the prescribed finite family itself; it is not merely a condition transferred from an unknown complete integral.

## Uniform obstruction in the critical neighborhood

The obstruction extends beyond the single coupling $g=1$. For every fixed $\lambda$, the function $\zeta\mapsto\mathfrak F(\lambda,\zeta)$ is entire of order at most $1/2$, since

$$
|\mathfrak F(\lambda,\zeta)|
\le\frac14\exp\left(\frac{|\lambda|}{4}+\sqrt{|\zeta|}\right).
$$

It is nonconstant. Indeed, if all of its positive-degree coefficients vanished, then

$$
\int_0^{1/4}v^k e^{\lambda v}\,dv=0\qquad(k\ge1).
$$

All polynomial moments of the finite complex measure $v e^{\lambda v}\,dv$ would then vanish. Polynomial approximation on the compact interval would make that measure zero, which is impossible. By Hadamard factorization, a zero-free entire function of order strictly below one is constant. Thus $\mathfrak F(\lambda,\cdot)$ has a finite zero for every $\lambda$. If $\mathfrak F(\lambda,0)\ne0$, that zero is nonzero. This uses the same [factorization theorem](https://people.math.harvard.edu/~siu/math213a/weierstrass_and_hadamard_factorization_of_entire_function.pdf) as the exact finite-rank source product.

Let $\Lambda\subset\mathbb C$ be any compact set, including, if desired, zeros of $\mathfrak F(\lambda,0)$. At each $\lambda_0\in\Lambda$, choose a small circle around one zero of $\mathfrak F(\lambda_0,\cdot)$ whose boundary has no zero. Its boundary modulus has a positive minimum. Continuity in $\lambda$ preserves half this minimum on a neighborhood of $\lambda_0$, and Rouche's theorem preserves a positive zero count inside the circle. A finite subcover of $\Lambda$ gives finitely many circles and a common finite radius $R_\Lambda$ containing them all. The locally uniform convergence in (14) and (24) then transfers each positive zero count uniformly for all sufficiently large ranks.

Consequently there exist $R_\Lambda<\infty$ and $N_\Lambda$ such that

$$
\boxed{
\begin{gathered}
\text{for every }N\ge N_\Lambda\text{ and every }\lambda\in\Lambda,\\
G_N(1+\lambda/N^2,\cdot)\text{ has a zero in }|x|\le R_\Lambda/N^4,\\
\mathcal Y_N(1+\lambda/N^2,\cdot)\text{ has a zero in }|x|\le R_\Lambda/N^4.
\end{gathered}
}
\tag{25}
$$

The two functions need not have the same zero. If $\Lambda$ avoids the coupling-zero set $\{8\pi i k:k\ne0\}$, their values at $x=0$ are uniformly nonzero for sufficiently large ranks, by (14), (16), and (24), so the zeros supplied by (25) are nonzero. Excluding that set is only necessary when normalizing by the value at the origin; the zero-existence statement (25) itself needs no exclusion.

In particular, any sequence of couplings with $N^2(g_N-1)$ in a fixed compact set fails a zero-free probe-disc requirement with $N^2R_N\to\infty$. This includes complex detours around $g=1$ whose distance from it remains of order $N^{-2}$. No location of the individual zeros throughout $\Lambda$ was assumed; compactness and the proved joint limit supply the uniform obstruction.

## Scope of the obstruction

The critical window extends a controlled signed result across $\operatorname{Re}g=1$ by distances of order $N^{-2}$ and resolves the source scale $N^{-4}$. It establishes a macroscopic critical trace distribution, coupling-zero accumulation, and a uniform obstruction to the proposed probe gap throughout every bounded critical coupling window. Equation (17) also shows that $N^{-2}\log|Z_N(1)|\to0$: the nonzero limiting response $1/8$ and the accumulating zeros do not imply positive $N^2$ pressure at the critical point.

It does not exclude a zero-free complex path that stays away from that point. In particular the prescribed segment from $0$ to $g_*\approx2.886+6.486i$ never passes through $g=1$. The location and signed effect of zeros along that segment, and the physical finite-sector value at its endpoint, remain unresolved. The new result identifies an actual phase boundary that any proposed global continuation must distinguish from a path around it.
