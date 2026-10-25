# Complete-bath gap below the macroscopic source edge

Date: 2026-10-25. Batch 45, baseline `fd973bf`. The entry was reread in full. This note proves a quantitative estimate for the complete complex higher-mode bath at an auxiliary field of order $N^2$. It gives an actual zero-free region for that source transform, including a complex neighborhood of its positive macroscopic axis. The estimate is uniform up to a shrinking neighborhood of the edge $s=N^2/4$.

The mechanism is exact Schur projection followed by a Poissonized Plancherel tail estimate. The complete bath is summed with the established weighted Laguerre expansion; no fixed higher-mode truncation is retained in the conclusion. At the physical first coupling, the theorem also evaluates a macroscopic positive-ray core and its actual closing sector: both have positive $N^2$ modulus rate, with opposite leading phases, while their sum is the stable product up to an exponential rank error. The remaining unbounded physical-ray tail is retained and remains unbounded by this argument.

## Physical bath and statement

Use the fixed physical source at $\theta=13/10$ and write

$$
\mathcal H_N=\sum_{m\ge2}\frac{f_m}{m}|p_m|^2,
\qquad
B_N(s)=\mathbb E_{U(N)}e^{\mathcal H_N}I_0(2\sqrt s\,|p_1|).
\tag{1}
$$

The Bessel series makes $B_N$ entire. Common rotation gives

$$
B_N(s)=\mathbb E_{U(N)}
e^{\mathcal H_N+a(p_1+p_{-1})},\qquad a^2=s.
\tag{2}
$$

Set

$$
C_\infty^{\mathrm b}=\prod_{m\ge2}(1-f_m)^{-1},\qquad
r_m=\frac{f_m}{f_m-1},\qquad \tau=\frac{21}{20}.
$$

The [batch-43 physical certificate](one-nome-laguerre-physical-certificate-43.json) establishes

$$
K_\tau:=\prod_{m\ge2}
\frac{1+\tau^m|r_m|}{1-\tau^m|r_m|}<e^{83},
\qquad C_\infty^{\mathrm b}\ne0.
\tag{3}
$$

Choose $0<h_0<1/2$ and define

$$
\eta=\operatorname{arcosh}\frac1{2h_0},\qquad
c=\eta-\tanh\eta>0,\qquad d(s)=|s|-\operatorname{Re}s.
\tag{4}
$$

For every integer $1\le K\le N$ and $|s|\le N^2h_0^2$, the complete signed transform satisfies

$$
\boxed{
\left|\frac{B_N(s)}{C_\infty^{\mathrm b}e^s}-1\right|
\le K_\tau e^{d(s)}
\left[
\tau^{-K-1}
+\frac{(30N^2)^K e^{K\eta-Nc}}{2\sinh\eta}
\right].
}
\tag{5}
$$

This is an inequality for the actual full complex bath. In particular, put

$$
L_N=\log(30N^2)+\eta,\qquad
K_N=\left\lfloor\frac{Nc}{2L_N}\right\rfloor.
$$

Whenever $K_N\ge1$, it is automatically at most $N$, and (5) gives

$$
\boxed{
\left|\frac{B_N(s)}{C_\infty^{\mathrm b}e^s}-1\right|
\le K_\tau e^{d(s)}
\left[
\tau^{-K_N-1}
+\frac{e^{-Nc/2}}{2\sinh\eta}
\right].
}
\tag{6}
$$

For fixed $h_0$, the bracket is $\exp[-\Omega(N/\log N)]$. Thus (6) controls a genuinely macroscopic field interval, not only the previous $s=O(N)$ core.

## Exact Schur projection

Let $\mathscr F$ be the Hall Hilbert space in which Schur functions are orthonormal, and let $\Pi_N$ project onto partitions of length at most $N$. For holomorphic symmetric polynomials $A,B$, unitary character orthogonality gives

$$
\mathbb E_{U(N)}A(U)\overline{B(U)}
=\langle\Pi_N B,\Pi_N A\rangle_{\mathscr F}.
\tag{7}
$$

The same identity applies to the convergent coherent vectors $e^{ap_1}A$. In the full Hall space the coordinates $p_m/\sqrt m$ are independent standard complex Gaussian variables. In particular, if

$$
A_{\boldsymbol\ell}=
\prod_{m\ge2}\frac{p_m^{\ell_m}}{\sqrt{m^{\ell_m}\ell_m!}},
\qquad d_{\boldsymbol\ell}=\sum_{m\ge2}m\ell_m,
$$

then its normalized full-space matrix element is

$$
e^{-s}\langle A_{\boldsymbol\ell}e^{\overline a p_1},
A_{\boldsymbol\ell}e^{ap_1}\rangle_{\mathscr F}=1.
\tag{8}
$$

The finite-rank discrepancy is exactly the matrix element of $1-\Pi_N$. Multiplication by $p_m$ only adds $m$ boxes to the Schur diagram, by the Murnaghan--Nakayama formula. Hence multiplication by $A_{\boldsymbol\ell}$ can increase length by at most $d_{\boldsymbol\ell}$, and

$$
(1-\Pi_N)A_{\boldsymbol\ell}
=(1-\Pi_N)A_{\boldsymbol\ell}(1-\Pi_{N-K}),
\qquad d_{\boldsymbol\ell}\le K.
\tag{9}
$$

On the homogeneous degree-$d$ subspace, creation by $p_m$ has norm at most $\sqrt{d+m}$. This follows directly from the power-sum orthonormal basis: $p_m$ multiplies its basis vector by $\sqrt{m(k_m+1)}$, where $mk_m\le d$. Applying the creation factors successively and discarding their normalizing denominators gives the sufficient bound

$$
\|A_{\boldsymbol\ell}v_d\|^2
\le(d+K)^K\|v_d\|^2,
\qquad d_{\boldsymbol\ell}\le K.
\tag{10}
$$

The bound includes the constant monomial. It deliberately sacrifices powers to retain a simple uniform expression.

## Poissonized partition tail

Write $\mu=|a|^2=|s|$. The squared normalized Schur coefficients of $e^{|a|p_1}$ are the Poissonized Plancherel distribution:

$$
\mathbb P_\mu(\lambda)
=e^{-\mu}\mu^{|\lambda|}
\left(\frac{f^\lambda}{|\lambda|!}\right)^2,
\qquad M=|\lambda|\sim\operatorname{Pois}(\mu).
\tag{11}
$$

The coefficients of $e^{ap_1}$ have the same absolute values. Combining (9)--(11), and using Cauchy--Schwarz for the two complex coherent vectors, bounds the normalized discrepancy in (8) by

$$
e^{d(s)}\,
\mathbb E_\mu[(M+K)^K\mathbf1_{\{\ell(\lambda)>N-K\}}].
\tag{12}
$$

Transposition preserves Plancherel measure, so the length event has the same probability as $\lambda_1>N-K$. The determinantal point process for $\lambda_i-i$ has kernel

$$
\mathsf K_\mu(x,y)=\sum_{j\ge1}
J_{x+j}(2\sqrt\mu)J_{y+j}(2\sqrt\mu).
\tag{13}
$$

This is the sole external probabilistic input: [Johansson, Theorem 1.3 and Lemma 3.7(ii)](https://arxiv.org/pdf/math/9906120). The remaining estimate follows directly from that kernel.

For $L\ge0$, the expected number of particles at $x\ge L$ yields

$$
\mathbb P_\mu(\lambda_1>L)
\le\sum_{k\ge L+1}(k-L)J_k(2\sqrt\mu)^2.
\tag{14}
$$

The generating function $e^{\sqrt\mu(z-z^{-1})}$, integrated on $|z|=e^\eta$, gives

$$
|J_k(2\sqrt\mu)|\le
e^{-k\eta+2\sqrt\mu\sinh\eta}.
$$

Take $L=N-K$ and use $\sqrt\mu\le Nh_0$ and $2h_0\sinh\eta=\tanh\eta$. Summing the geometric series in (14) gives the finite-rank estimate

$$
\mathbb P_\mu(\ell(\lambda)>N-K)
\le\frac{e^{-2Nc+2K\eta}}{4\sinh^2\eta}.
\tag{15}
$$

No limiting edge distribution is needed for (15).

For completeness, a rough Poisson moment bound sufficient here is

$$
\left[\mathbb E_\mu(M+K)^{2K}\right]^{1/2}
\le(20N^2)^K,
\quad 1\le K\le N,\quad \mu\le N^2/4.
\tag{16}
$$

To verify it, put $r=2K$ and $u=r/(\mu+r)\le1$. The inequality $y^r\le(r/(eu))^re^{uy}$ and the Poisson moment generating function imply

$$
\mathbb E(M+K)^r
\le\left(\frac{\mu+r}{e}\right)^r
e^{uK+\mu(e^u-1)}
\le[e^{3/2}(\mu+2K)]^{2K}.
$$

Here $uK\le r/2$, $e^u-1\le u+u^2$, and $\mu u,\mu u^2\le r$ were used. Since $e^{3/2}(N^2/4+2N)<20N^2$, equation (16) follows. Applying Cauchy--Schwarz to (12), then using (15)--(16), gives the monomial discrepancy bound

$$
e^{d(s)}(20N^2)^K
\frac{e^{-Nc+K\eta}}{2\sinh\eta}.
\tag{17}
$$

## Complete Laguerre sum

The exact expansion from [batch 43](one-nome-laguerre-bath-tail-43.md) is

$$
e^{\mathcal H_N}
=C_\infty^{\mathrm b}
\sum_{\boldsymbol k}\left(\prod_{m\ge2}r_m^{k_m}\right)
\Lambda_{\boldsymbol k},
\qquad
\Lambda_{\boldsymbol k}=
\prod_{m\ge2}L_{k_m}\left(\frac{|p_m|^2}{m}\right).
\tag{18}
$$

Write $D(\boldsymbol k)=\sum_{m\ge2}mk_m$ and $A(\boldsymbol k)=\#\{m:k_m>0\}$. The Laguerre estimate $|L_k(y)|\le e^{y/2}$ and the Schur Gaussian inequality with the linear first-mode source give

$$
\left|e^{-s}\mathbb E\left[
e^{a(p_1+p_{-1})}\Lambda_{\boldsymbol k}\right]\right|
\le 2^{A(\boldsymbol k)}e^{d(s)/2}.
\tag{19}
$$

Indeed, the absolute value of the linear factor has real coefficient $\operatorname{Re}a$; its Gaussian norm is $e^{(\operatorname{Re}a)^2}$, and $(\operatorname{Re}a)^2-\operatorname{Re}s=d(s)/2$. Each active higher mode contributes a factor $2$. Equation (3) therefore dominates the entire series in (18), including at macroscopic $s$.

The portion with $D(\boldsymbol k)>K$ is at most

$$
K_\tau\tau^{-K-1}e^{d(s)/2}.
\tag{20}
$$

For $D(\boldsymbol k)\le K$, expand each Laguerre polynomial into the normalized monomials of (8). The sum of the absolute binomial coefficients is

$$
2^{\sum_m k_m}\le2^{K/2}.
$$

Its full Hall expectation is $\mathbf1_{\{\boldsymbol k=0\}}$, since the Gaussian higher modes are independent of $p_1$. Thus (17) bounds its difference from that value. Summing the absolute coefficients of (18) costs at most $K_\tau$. Finally, $2^{K/2}(20N^2)^K\le(30N^2)^K$. Combining this head estimate with (20) proves (5).

The use of absolute values here controls the error between two complex quantities. The limiting coefficient remains the physical product $C_\infty^{\mathrm b}$, with its full phase.

## Shrinking edge interval and actual zero gap

Take $h_0^2=1/4-\delta_N$, with $0<\delta_N<1/4$. Then

$$
\eta_N=\operatorname{artanh}(2\sqrt{\delta_N}),\qquad
c_N=\operatorname{artanh}(2\sqrt{\delta_N})-2\sqrt{\delta_N}
\sim\frac83\delta_N^{3/2}.
\tag{21}
$$

If $\delta_N\to0$ and

$$
\frac{N\delta_N^{3/2}}{\log N}\longrightarrow\infty,
\tag{22}
$$

then $K_N\to\infty$ and both terms in (6) tend to zero uniformly on the real interval $0\le s\le N^2(1/4-\delta_N)$. Consequently

$$
\sup_{0\le v\le1/4-\delta_N}
\left|\frac{e^{-N^2v}B_N(N^2v)}{C_\infty^{\mathrm b}}-1\right|
\longrightarrow0.
\tag{23}
$$

This quantifies how the complete bath approaches its constant below the critical edge. It does not assert an approximation inside the remaining edge interval, nor require one for a dominated-convergence proof of the critical heat limit.

More generally, define

$$
E_N=K_\tau\left[
\tau^{-K_N-1}+\frac{e^{-Nc/2}}{2\sinh\eta}
\right].
$$

Whenever $E_N<1/2$, the full transform is nonzero on the explicitly specified complex region

$$
\boxed{
|s|\le N^2h_0^2,\qquad
|s|-\operatorname{Re}s<\log\frac1{2E_N},
\qquad
|B_N(s)|\ge\frac12|C_\infty^{\mathrm b}|e^{\operatorname{Re}s}.
}
\tag{24}
$$

Thus (24) is a proved zero gap, with a quantitative modulus. At a fixed positive macroscopic field $s=N^2v$, its transverse width in the macroscopic coordinate $x=s/N^2$ is of order $(N\log N)^{-1/2}$ for fixed $h_0$. The estimate concerns $G_N(0,x)=B_N(N^2x)$, the exact initial data for radial heat evolution. It includes both linear first-mode directions through $x=ab$ and every higher interaction.

The gap (24) concerns the initial source transform. The [critical heat profile](one-nome-critical-heat-zero-profile-45.md) proves that subsequent heat evolution actually produces zeros in its shrinking probe layer near first coupling one.

## Physical signed core and closing sector

The macroscopic estimate also evaluates an actual signed sector at the physical first coupling. Put

$$
g=f_1,\qquad \kappa=1-\frac1g,
\qquad 0<v<\frac14,\qquad S_N=N^2v.
$$

The established enclosure $0.057<\operatorname{Re}(1/g)<0.058$ implies $\operatorname{Re}\kappa>0.942$. Both the positive auxiliary ray and the ray of angle $\phi=5\pi/6$ are admissible for the complete physical Laplace integral. Define its positive-ray core by

$$
\mathcal C_N(v)=\frac1g\int_0^{S_N}e^{-s/g}B_N(s)\,ds.
\tag{25}
$$

Take $h_0=\sqrt v$ in (6), and use its real-axis bound $E_N$. Integrating the full Gaussian comparison exactly gives

$$
\left|\mathcal C_N(v)
-\frac{C_\infty^{\mathrm b}}{g-1}(e^{\kappa S_N}-1)\right|
\le\frac{|C_\infty^{\mathrm b}|E_N}{|g|\operatorname{Re}\kappa}
\left(e^{S_N\operatorname{Re}\kappa}-1\right).
\tag{26}
$$

It follows that the actual full-bath signed core has the asymptotic

$$
\boxed{
\mathcal C_N(v)=
\frac{C_\infty^{\mathrm b}}{g-1}e^{N^2v\kappa}
\left[1+O\left(E_N+e^{-N^2v\operatorname{Re}\kappa}\right)\right],
\qquad
\lim_{N\to\infty}\frac1{N^2}\log|\mathcal C_N(v)|
=v\operatorname{Re}\kappa>0.
}
\tag{27}
$$

The relative error is $\exp[-\Omega(N/\log N)]$. Both the phase and amplitude in (27) are fixed. No particle configuration or higher-mode interaction was removed; only the explicitly displayed auxiliary contour segment was selected. The same endpoint argument applies to any fixed macroscopic annular segment with endpoints $N^2v_1,N^2v_2$, where $0\le v_1<v_2<1/4$.

Every closing sector can be retained explicitly. Let

$$
R_N=\frac{(N+1)\log\tau}{\tau},\qquad
\mathcal C_N^{\phi}=
\frac1g\int_0^{R_Ne^{i\phi}}e^{-s/g}B_N(s)\,ds,
$$

and let $\Gamma_N$ go from $S_N$ to $S_Ne^{i\phi}$ along the circular arc, then radially back to $R_Ne^{i\phi}$. Define the actual closing integral

$$
\mathcal A_N(v)=\frac1g\int_{\Gamma_N}e^{-s/g}B_N(s)\,ds.
$$

The integrand is entire, so finite-contour transport gives the exact identity

$$
\mathcal C_N(v)+\mathcal A_N(v)=\mathcal C_N^{\phi}.
\tag{28}
$$

The [complete physical-ray core theorem](one-nome-laguerre-bath-tail-43.md), equations (19)--(20), supplies a fixed constant $M$ and $\gamma_\tau>0.04$ such that

$$
\boxed{
\left|\mathcal C_N(v)+\mathcal A_N(v)
-\frac{C_\infty^{\mathrm b}}{1-g}\right|
\le M e^{-\gamma_\tau(N+1)}.
}
\tag{29}
$$

Consequently the closing integral itself has the opposite exponential leading term:

$$
\boxed{
\mathcal A_N(v)=
-\frac{C_\infty^{\mathrm b}}{g-1}e^{N^2v\kappa}
\left[1+O\left(E_N+e^{-N^2v\operatorname{Re}\kappa}\right)\right].
}
\tag{30}
$$

Equations (27) and (30) evaluate two genuine signed sectors of a transported physical contour. Equation (29) controls their cancellation much more accurately than subtracting their separate leading asymptotics would do. A positive $N^2$ rate of an individual sector therefore does not establish a positive rate for their sum.

In the normalization used by the frozen finite operator, $C(f)=\prod_{m\ge1}(1-f_m)=(1-g)/C_\infty^{\mathrm b}$, the two leading terms simplify to $-e^{N^2v\kappa}$ and $+e^{N^2v\kappa}$, respectively. Their normalized sum is $1+O(e^{-\gamma_\tau N})$. This is the same physical normalization as the retained finite-sector corridor.

The entire physical observable still contains the full retained ray tail:

$$
Z_N(g)=\mathcal C_N(v)+\mathcal A_N(v)
+\frac{e^{i\phi}}g\int_{R_N}^{\infty}
e^{-e^{i\phi}t/g}B_N(e^{i\phi}t)\,dt.
\tag{31}
$$

No closing piece or unbounded segment is discarded in (31). The last term is exactly the previous physical tail; the new sector asymptotics do not bound it. A zero-free path to the physical point, or a signed bound for that remaining complete tail, is still required to determine the physical pressure.
