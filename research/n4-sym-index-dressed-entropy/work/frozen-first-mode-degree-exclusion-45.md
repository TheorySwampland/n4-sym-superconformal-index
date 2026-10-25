# High bath-degree exclusion with the physical first mode retained

Date: 2026-10-25. Batch 45, baseline `fd973bf`. The exploration entry was reread in full. The actual finite family from [batch 44](frozen-first-mode-finite-operator-44.md) admits a further exclusion: all canonical bath-degree blocks $d\ge72N^2$ contribute at most $82e^{64-29N^2/5}$ at the physical first-mode source. On the unit probe disk the corresponding bound is $82e^{64-19N^2/5}$. The native nome cutoff stays $348N^2$, the scalar normalization stays inside that cutoff, and the complete first-mode heat operator remains exact. The physical and source-path approximation errors increase by less than a factor of two.

The exclusion uses the entire vector product after its first Taylor coefficient is removed, followed by two Cauchy estimates and the native onset $p^d$ of bath degree $d$. It is an estimate of the actual contracted degree blocks. It does not bound the signed value of the retained operator or establish its required zero gap. The new derivation awaits separate review.

## Canonical bath degree

Use the complete physical source and normalization

$$
f_k(p)=1-\frac{(1-\omega^{2k}p^{17k})^3}{(1-p^k)(1-p^{50k})},
\qquad \omega=e^{2\pi i/3},\qquad
C(p)=\prod_{k\ge1}(1-f_k(p)),
$$
$$
p_*=e^{-13/170-5\pi i/102},\qquad s=|p_*|,
\qquad g_*=f_1(p_*),\qquad D_N=348N^2.
\tag{1}
$$

For probability Haar measure on $U(N)$ write $p_k(U)=\operatorname{Tr}U^k$ and introduce an activity $u$ only in the higher-mode bath:

$$
\exp\left(\sum_{k\ge2}\frac{f_k(p)u^k}{k}|p_k(U)|^2\right)
=\sum_{d\ge0}u^dQ_d(p;U).
\tag{2}
$$

Initially (2) is a power series near $u=0$. Its coefficient is explicitly

$$
Q_d(p;U)=
\sum_{\substack{\nu\vdash d\\m_1(\nu)=0}}
\frac{f_\nu(p)}{z_\nu}\,p_\nu(U)p_\nu(U^{-1}),
\qquad
f_\nu=\prod_jf_{\nu_j},\quad
z_\nu=\prod_{k\ge2}k^{m_k(\nu)}m_k(\nu)!.
\tag{3}
$$

In particular $Q_0=1$, $Q_1=0$, and $Q_d(p;U)=O(p^d)$ because $f_k(p)=O(p^k)$. Frobenius expansion gives a sum of $s_\lambda(U)s_\mu(U^{-1})$ with $|\lambda|=|\mu|=d$. The definition through (2)--(3) precedes specialization to rank $N$; it remains canonical even when products of finite-rank Schur characters admit relations between different displayed degrees.

For a frozen first-mode source $g$ and radial probe $x$, define

$$
F_{N,d}(p;g,x)=C(p)\int_{U(N)}
e^{g|p_1|^2}I_0(2N\sqrt{x}\,|p_1|)Q_d(p;U)\,dU.
\tag{4}
$$

This is entire in $g,x$, holomorphic in $|p|<1$, and divisible by $p^d$. With the first-mode source held independent of $p$, the batch-44 family has the exact decomposition

$$
\mathcal Y_N(g,x)=\sum_{d=0}^{D_N}
\left(T_{D_N}^{(p)}F_{N,d}(p;g,x)\right)\big|_{p=p_*}.
\tag{5}
$$

Terms $d>D_N$ vanish under the nome Taylor operation by their native onset. In particular, $C(p)$ is retained inside each Taylor operation in (5).

## Continuation of the activity through the vector product

Set $q=p^{50}$ and $\xi=\omega^2p^{17}$, so that $\xi^3=pq$. The source splits as

$$
f_k=-\frac{p^k}{1-p^k}-\frac{q^k}{1-q^k}
+\frac{3(\xi^k-\xi^{2k})}{(1-p^k)(1-q^k)}.
\tag{6}
$$

Define the entire factor

$$
W(z)=(1-z)e^z.
$$

For all complex $z$,

$$
|W(z)|\le e^{|z|^2/2}.
\tag{7}
$$

Indeed, away from $z=1$, apply $\log t\le t-1$ to $t=|1-z|^2$ and add $2\operatorname{Re}z$; at $z=1$ the inequality is immediate. For $|z|<1$ the complementary denominator bound is

$$
\log|W(z)^{-1}|
\le\sum_{k\ge2}\frac{|z|^k}{k}.
\tag{8}
$$

The bath one-pair factor, initially defined near $z=0$, therefore has the continuation

$$
\begin{aligned}
E_2(p,z)
&=\exp\left(\sum_{k\ge2}\frac{f_k(p)z^k}{k}\right)\\
&=\prod_{a\ge1}W(p^az)\prod_{b\ge1}W(q^bz)
\prod_{a,b\ge0}
\left[\frac{W(\xi^2p^aq^bz)}{W(\xi p^aq^bz)}\right]^3.
\end{aligned}
\tag{9}
$$

For $|p|\le R<1$ this product is holomorphic whenever $|z|R^{17}<1$. The vector factors impose no finite singularity in $z$. Normal convergence of their products follows from their quadratic onset, and the displayed domain avoids every denominator zero. Thus (9) continues (2) beyond the convergence disk of its original logarithmic series. In particular, no separate modulus estimate for the compensating linear exponential is needed.

Let $z_1,\ldots,z_N$ be the unitary eigenvalues. The continued activity family is

$$
\mathcal F_N(p,u;g,x)=C(p)\int_{U(N)}
e^{g|p_1|^2}I_0(2N\sqrt{x}\,|p_1|)
\prod_{i,j=1}^NE_2(p,uz_i/z_j)\,dU.
\tag{10}
$$

It is holomorphic in the polydisk $|p|\le R$, $|u|\le2$ when $2R^{17}<1$. Near $u=0$, its coefficient of $u^d$ is exactly (4). At $u=1$ it agrees with the complete frozen family before the native Taylor operation.

## Uniform mixed-circle bound

Take $R=19/20$. Equations (7)--(9), on $|p|=R$ and $|z|=2$, give

$$
\log|E_2(p,z)|\le L(R),
\tag{11}
$$
$$
\begin{aligned}
L(R)={}&
2\left[\frac{R^2}{1-R^2}+\frac{R^{100}}{1-R^{100}}\right]
+\frac{6R^{68}}{(1-R^2)(1-R^{100})}\\
&+3\sum_{k\ge2}\frac{(2R^{17})^k}{k(1-R^k)(1-R^{50k})}.
\end{aligned}
\tag{12}
$$

The [new exact rational certificate](frozen_degree_certificate_45.py), with [saved output](frozen-degree-certificate-45.json), establishes

$$
2R^{17}<1,\qquad L(R)<41.
\tag{13}
$$

It evaluates the first two terms of (12) exactly and sums the final series through $k=32$. Writing $r=2R^{17}$, the remaining positive tail is bounded by

$$
3\sum_{k\ge33}\frac{r^k}{k(1-R^k)(1-R^{50k})}
\le\frac{3r^{33}}{33(1-r)(1-R^{33})(1-R^{1650})}.
\tag{14}
$$

The certified upper bound is below $40.369$, leaving a margin to (13). Only this new product estimate is calculated; the established nome-circle normalization and Cauchy margins are inherited from batch 44:

$$
\sup_{|p|=R}|C(p)|<e^{64},\qquad
\log(R/s)>\frac1{40},\qquad
\frac1{1-s/R}<41.
\tag{15}
$$

For $\operatorname{Re}g\le3$ and $|x|\le A$, probability Haar measure and $|p_1|\le N$ give

$$
\boxed{
\sup_{\substack{|p|=R\\|u|=2}}
|\mathcal F_N(p,u;g,x)|
\le M_N(A):=e^{64+(44+2\sqrt A)N^2}.
}
\tag{16}
$$

Here $41N^2$ comes from the complete bath product, $3N^2$ from the frozen first mode, and $2\sqrt A\,N^2$ from the Bessel probe. No linear-in-$N$ Weyl remainder is required for (16).

## Exclusion after both contractions

Cauchy's estimate in $u$ gives

$$
\sup_{|p|=R}|F_{N,d}(p;g,x)|\le M_N(A)2^{-d}.
\tag{17}
$$

Since $F_{N,d}=O(p^d)$, its nome Taylor polynomial at $p_*$ satisfies

$$
\begin{aligned}
\left|\left(T_{D_N}^{(p)}F_{N,d}\right)(p_*;g,x)\right|
&\le M_N(A)2^{-d}\sum_{j=d}^{D_N}(s/R)^j\\
&\le41M_N(A)\left(\frac{s}{2R}\right)^d,
\qquad 0\le d\le D_N.
\end{aligned}
\tag{18}
$$

This is where the actual native onset adds the gain $(s/R)^d$ to the activity gain $2^{-d}$. Put $\rho=s/(2R)$. Then $\rho<1/2$ and

$$
\log(1/\rho)=\log2+\log(R/s)
>\frac23+\frac1{40}=\frac{83}{120}.
\tag{19}
$$

The elementary inequality $\log2>2/3$ follows, for example, by integrating the strictly convex function $1/t$ on $[1,2]$ and using its midpoint value. Hence, for every integer $0\le K\le D_N+1$,

$$
\boxed{
\sum_{d=K}^{D_N}
\left|\left(T_{D_N}^{(p)}F_{N,d}\right)(p_*;g,x)\right|
\le82\exp\left[64+(44+2\sqrt A)N^2-\frac{83}{120}K\right].
}
\tag{20}
$$

Define $K_N=72N^2$ and retain only the lower canonical degrees:

$$
\widetilde{\mathcal Y}_N(g,x)
=\sum_{d=0}^{K_N-1}
\left(T_{D_N}^{(p)}F_{N,d}\right)(p_*;g,x).
\tag{21}
$$

The native cutoff in this definition is still $D_N=348N^2$. Equation (20) proves the actual finite-operator estimate

$$
\boxed{
|\mathcal Y_N(g,x)-\widetilde{\mathcal Y}_N(g,x)|
\le h_N(A):=82\exp\left[64-\left(\frac{29}{5}-2\sqrt A\right)N^2\right],
\quad \operatorname{Re}g\le3,\quad |x|\le A.
}
\tag{22}
$$

In particular, the bound is $82e^{64-29N^2/5}$ at $x=0$ and $82e^{64-19N^2/5}$ on $|x|\le1$. It controls the sum of the moduli of the already contracted high-degree blocks, so it also controls their signed sum without any assumption about cancellations between degrees.

## Physical approximation and finite output degree

Write $\mathcal A_N(p_*;g,x)$ for the complete physical frozen family of batch 44. Its existing nome error is

$$
\delta_N(A)=41\exp\left[64+67N-\left(\frac{17}{5}-2\sqrt A\right)N^2\right].
\tag{23}
$$

For $N\ge1$, the ratio of the new error to this error is

$$
\frac{h_N(A)}{\delta_N(A)}
=2e^{-67N-12N^2/5}<1.
\tag{24}
$$

Consequently

$$
\boxed{
|\mathcal A_N(p_*;g,x)-\widetilde{\mathcal Y}_N(g,x)|
\le\delta_N(A)+h_N(A)<2\delta_N(A),
\quad \operatorname{Re}g\le3,\quad |x|\le A.
}
\tag{25}
$$

At the actual source $g_*$ and zero probe this gives

$$
|R_N(p_*)-\widetilde{\mathcal Y}_N(g_*,0)|
<82e^{64+67N-17N^2/5}.
\tag{26}
$$

On the complete physical source segment $g=tg_*$, $0\le t\le1$, and the unit probe disk the error is less than $82e^{64+67N-7N^2/5}$. On the microscopic probe $x=\zeta/N^4$, $|\zeta|\le A$, it is less than $2e^{2\sqrt A}\delta_N(0)$. The corresponding actual-corridor estimate of batch 44 is unchanged except that its final term $\delta_N(0)$ may be replaced by $2\delta_N(0)$.

The retained balanced polynomial insertion is

$$
\widetilde P_N(U)=\sum_{d=0}^{K_N-1}
\left(T_{D_N}^{(p)}[C(p)Q_d(p;U)]\right)\big|_{p=p_*}.
\tag{27}
$$

It has a finite Schur expansion with both degrees at most $72N^2-1$. Its Toeplitz-minor probe $\widetilde H_N(\zeta)=\int\widetilde P_N(U)I_0(2\sqrt\zeta\,|p_1|)dU$ therefore remains in the $(N+1)$-dimensional [Bessel module](finite-native-bessel-module-44.md), now with

$$
\widetilde M_N=72N^2-1+\left\lfloor\frac{N^2}{4}\right\rfloor,
\qquad P_0=\left\lfloor\frac N2\right\rfloor,
$$
$$
\widetilde H_N(\zeta)=\sum_{j=0}^Nr_j(\zeta)V_j(\zeta),
\qquad
\zeta^{\widetilde M_N}r_j(\zeta)\in\mathbb C[\zeta],
\qquad
\deg(\zeta^{\widetilde M_N}r_j)\le\widetilde M_N+P_0.
\tag{28}
$$

Its scalar differential equation has order at most $N+1$ and polynomial-coefficient degree at most $(N+1)(\widetilde M_N+N+1+P_0)$. These are output-degree bounds; they do not bound the coefficient size or establish a polynomial-time evaluation algorithm.

The first mode is still restored exactly:

$$
\widetilde{\mathcal Y}_N(g,x)
=\int\widetilde P_N(U)e^{g|p_1|^2}
I_0(2N\sqrt{x}\,|p_1|)\,dU,
\qquad
\partial_g\widetilde{\mathcal Y}_N
=N^{-2}(x\partial_x^2+\partial_x)\widetilde{\mathcal Y}_N.
\tag{29}
$$

The complete heat-period formula from batch 44 applies with $\widetilde H_N$ in place of $H_{N,D}$. Its entire integration ray is retained, including the physical ray at $g=g_*$. Thus the exclusion introduces no additional auxiliary-field cutoff.

## Critical zeros remain in the retained degree range

The [complete-bath critical profile](one-nome-critical-heat-zero-profile-45.md), equation (24), proves an actual signed limit for the original frozen finite operator. The new exclusion transfers that limit to the retained degree range. For every compact set of $(\lambda,\zeta)\in\mathbb C^2$, equation (22), with $g=1+\lambda/N^2$ and $x=\zeta/N^4$, gives an exponentially small difference between the two finite operators. Consequently

$$
\boxed{
N^{-2}\widetilde{\mathcal Y}_N
\left(1+\frac\lambda{N^2},\frac\zeta{N^4}\right)
\longrightarrow
(1-g_*)\int_0^{1/4}e^{\lambda v}I_0(2\sqrt{\zeta v})\,dv
}
\tag{30}
$$

locally uniformly, with convergence of all fixed parameter derivatives. In particular,

$$
\widetilde{\mathcal Y}_N(1,0)
=\frac{1-g_*}{4}N^2(1+o(1)).
$$

Rouché's theorem applied to the simple zeros of the limiting functions gives actual coupling zeros $1+(8\pi i k+o(1))/N^2$, for fixed nonzero integer $k$, and actual probe zeros $-(j_{1,j}^2+o(1))/N^4$ at $g=1$, for fixed positive Bessel-zero index $j$. These are zeros of the retained operator itself. The compact-parameter argument in the critical-profile note also gives a probe zero of order $N^{-4}$ uniformly throughout each bounded window of $N^2(g-1)$.

Thus the source-zero obstruction near the real critical coupling is already carried by degrees below $72N^2$; it cannot be attributed solely to the discarded high-degree part. This is a corollary of the new exclusion and the independently proved critical profile, not a zero estimate at the physical endpoint $g_*$. The physical segment from $0$ to $g_*$ stays away from this critical point.

## Remaining signed question

The [finite zero-count criterion](one-nome-radial-heat-zero-flow-44.md) transfers directly. Put $\delta_N^{(1)}=\delta_N(1)$. On a common finite-length source path from $0$ to $g_*$ inside $\operatorname{Re}g\le3$, suppose $0<R_N^{\mathrm{probe}}\le1$, $N^2R_N^{\mathrm{probe}}\to\infty$, and the retained family has no zero in $|x|<R_N^{\mathrm{probe}}$ while

$$
\min_{|x|=R_N^{\mathrm{probe}}}
|\widetilde{\mathcal Y}_N(g,x)|\ge4\delta_N^{(1)}
\tag{31}
$$

uniformly along the path. The minimum-modulus principle and (25) then give a complete-family gap of at least $2\delta_N^{(1)}$, and Rouché's theorem transfers the zero count. The previous conditional zero-pressure implication, including its bound $A_N(g)\le4.4+o(1)$, follows with the same asymptotic constants. The factor $4$ in (31) replaces the earlier factor $2$ solely because (25) uses twice the earlier error.

Neither (31) nor a bound on $\widetilde{\mathcal Y}_N(g_*,0)$ is proved here. The new result excludes the actual interval of bath degrees $72N^2\le d\le348N^2$ after the physical first-mode contraction, and localizes the unresolved signed growth to the remaining lower-degree operator.
