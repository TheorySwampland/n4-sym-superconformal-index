# Exponential bath normalization and a linear first-mode core

Date: 2026-10-25. Batch 43, baseline `5e61708`. At the physical source $\theta=1.3$, the complete higher-mode bath normalization approaches its stable product exponentially in rank. A signed Laguerre expansion also controls the actual first-mode transform on a window proportional to $N$. Integrating that window on the physical Laplace cycle gives an exponentially accurate decomposition into the stable product and one retained signed tail.

Every higher mode is kept. The argument uses the already certified strict inequality $\operatorname{Re}f_m<0.21<1/2$ for $m\ge2$, exact finite-degree Haar moments, and a unitary oscillator matrix element. It requires no saddle approximation, small-bath hypothesis, or numerical calculation. The entry was reread in full. This is a new analytic derivation, awaiting separate review; it does not determine the remaining tail or the physical pressure.

## Physical integral and notation

Use the physical coefficients, probability Haar measure, and Cartan factor of the [full bath reduction](one-nome-first-mode-bath-reduction-42.md):

$$
p_m(U)=\operatorname{Tr}U^m,\qquad
f_m=1-\frac{(1-\xi^m)^3}{(1-p^m)(1-q^m)},\qquad
\mathcal C=\exp\sum_{m\ge1}\frac{f_m}{m},
$$
$$
\mathcal H_N=\sum_{m\ge2}\frac{f_m}{m}|p_m|^2,\qquad
Z_N(z)=\mathbb E_{U(N)}e^{z|p_1|^2+\mathcal H_N},\qquad
\mathcal I_N=\mathcal C^{-1}Z_N(f_1).
\tag{1}
$$

The entire first-mode transform is

$$
B_N(s)=\mathbb E\left[e^{\mathcal H_N}I_0(2\sqrt{s}\,|p_1|)\right],\qquad
B_\infty=\prod_{m\ge2}(1-f_m)^{-1}\ne0.
\tag{2}
$$

Define the resummed bath coefficient

$$
r_m=\frac{f_m}{f_m-1},\qquad m\ge2.
\tag{3}
$$

The certified higher-mode real-part bound implies

$$
|f_m-1|^2-|f_m|^2=1-2\operatorname{Re}f_m>0.58,
\qquad |r_m|<1.
\tag{4}
$$

Since $f_m$ decays exponentially, so does $r_m$. Consequently there exists $\tau>1$ such that

$$
\tau^m|r_m|<1\quad(m\ge2),\qquad
\sum_{m\ge2}\tau^m|r_m|<\infty.
$$

Fix any such $\tau$ and set

$$
K_\tau=\prod_{m\ge2}\frac{1+\tau^m|r_m|}{1-\tau^m|r_m|}<\infty.
\tag{5}
$$

The constants can be large and the admissible $\tau-1$ can be small. Only their strict positivity and independence of rank are used. Existence follows by first controlling the exponentially decaying tail and then choosing $\tau$ close enough to one for the finitely many remaining modes. No unproved uniform gap for the numbers $|r_m|$ is needed.

## Laguerre bound and exact Gaussian matching

Use ordinary Laguerre polynomials

$$
L_k(x)=\sum_{j=0}^k\binom kj\frac{(-x)^j}{j!},\qquad x\ge0.
$$

Their generating identity gives

$$
\boxed{
e^{fx}=\frac1{1-f}\sum_{k\ge0}
\left(\frac f{f-1}\right)^kL_k(x),
\qquad \operatorname{Re}f<\frac12.
}
\tag{6}
$$

Indeed, $\sum_{k\ge0}r^kL_k(x)=(1-r)^{-1}\exp[-xr/(1-r)]$, and $r=f/(f-1)$ gives $(1-f)e^{fx}$ on the right. The condition in (6) is exactly $|r|<1$.

The bound needed for an infinite bath is

$$
\boxed{|L_k(x)|\le e^{x/2},\qquad k\ge0,\ x\ge0.}
\tag{7}
$$

For a direct proof, let $a,a^\dagger$ be the harmonic-oscillator annihilation and creation operators, with number state $|k\rangle$. The Weyl displacement $D(t)=\exp[t(a^\dagger-a)]$ is unitary for real $t$. Its normal-ordered form gives

$$
\langle k|D(t)|k\rangle
=e^{-t^2/2}\sum_{j=0}^k
\frac{(-t^2)^j}{(j!)^2}\frac{k!}{(k-j)!}
=e^{-t^2/2}L_k(t^2).
$$

Taking the modulus and using unitarity proves (7) at $t=\sqrt{x}$. Thus no asymptotic estimate in $k$ is required.

For a finitely supported sequence $\boldsymbol k=(k_1,k_2,\ldots)$, write

$$
D(\boldsymbol k)=\sum_{m\ge1}mk_m,\qquad
A(\boldsymbol k)=\#\{m:k_m>0\},\qquad
\Lambda_{\boldsymbol k}(U)=\prod_{m\ge1}
L_{k_m}\left(\frac{|p_m(U)|^2}{m}\right).
$$

The exact Haar moment identity proves two complementary facts:

$$
\boxed{
\mathbb E\Lambda_{\boldsymbol k}=0
\quad\text{if }0<D(\boldsymbol k)\le N,
\qquad
|\mathbb E\Lambda_{\boldsymbol k}|\le2^{A(\boldsymbol k)}
\quad\text{for every }N.
}
\tag{8}
$$

For the first assertion, expand the finite product into powers of $|p_m|^2$. Its largest weighted degree is $D(\boldsymbol k)$. Through degree $N$, the balanced Haar trace moments agree exactly with those of independent circular Gaussians of variance $m$. Under those Gaussians, $|p_m|^2/m$ is an independent mean-one exponential variable, and

$$
\int_0^\infty e^{-x}L_k(x)\,dx=\mathbf1_{\{k=0\}}.
$$

At least one nonconstant factor therefore forces the expectation to vanish. For the second assertion, (7) and the Schur moment inequality give

$$
\mathbb E|\Lambda_{\boldsymbol k}|
\le\mathbb E\exp\left[\frac12\sum_{m:k_m>0}\frac{|p_m|^2}{m}\right]
\le\prod_{m:k_m>0}(1-1/2)^{-1}=2^{A(\boldsymbol k)}.
\tag{9}
$$

The last inequality follows by expanding the nonnegative exponential and using $\mathbb E|p_\lambda|^2\le z_\lambda$. It also permits $m=1$ when that mode is active.

## Exponential normalization of the complete bath

Applying (6) mode by mode gives the exact signed expansion

$$
\frac{B_N(0)}{B_\infty}
=\sum_{\boldsymbol k:\,k_1=0}
\left(\prod_{m\ge2}r_m^{k_m}\right)
\mathbb E\Lambda_{\boldsymbol k}.
\tag{10}
$$

Only finitely supported multi-indices occur. The expansion is absolutely convergent after taking the Haar expectation: its sum of absolute bounds is at most

$$
\prod_{m\ge2}\left(1+2\sum_{k\ge1}|r_m|^k\right)
=K_1<\infty.
$$

For fixed rank, the original bath and its finite truncations converge uniformly on $U(N)$ because $|p_m|\le N$ and $\sum |f_m|/m<\infty$. The displayed summable bound permits removal of the mode cutoff in (10), uniformly in rank. Thus there is no hidden factor exponential in $N^2$ in this interchange.

The zero multi-index contributes one. Every other term through weighted degree $N$ vanishes by (8). Multiplying a term of weighted degree $D\ge N+1$ by $\tau^D/\tau^D$ therefore proves

$$
\boxed{
\left|\frac{B_N(0)}{B_\infty}-1\right|
\le\tau^{-N-1}(K_\tau-1).
}
\tag{11}
$$

This is a quantitative statement about the actual complex normalization, not its positive majorant. In particular the full higher-mode partition function is nonzero for every sufficiently large rank, with an explicit sufficient condition $\tau^{-N-1}(K_\tau-1)<1$.

## Signed transform on a growing field window

The elementary exponential-generating identity

$$
\boxed{
I_0(2\sqrt{sx})=e^s\sum_{j\ge0}\frac{(-s)^j}{j!}L_j(x)
}
\tag{12}
$$

holds for every complex $s$ and $x\ge0$. To verify it, insert the finite polynomial formula for $L_j$, exchange the two sums, and sum the remaining exponential. Equation (7) makes this exchange absolutely convergent.

Combining (12) with the entire bath expansion yields

$$
\frac{B_N(s)}{B_\infty}
=e^s\sum_{\boldsymbol k}
\frac{(-s)^{k_1}}{k_1!}
\left(\prod_{m\ge2}r_m^{k_m}\right)
\mathbb E\Lambda_{\boldsymbol k}.
\tag{13}
$$

The sum is locally uniformly absolutely convergent in $s$, by (9); its sum of absolute bounds before the factor $e^{\operatorname{Re}s}$ is at most $K_1(2e^{|s|}-1)$. It preserves all bath phases and is an identity for the complete first-mode transform at each rank.

Again, the only term with weighted degree at most $N$ that survives is the constant term. The same weighted-tail bound as in (11) gives

$$
\boxed{
\left|\frac{B_N(s)}{B_\infty}-e^s\right|
\le\tau^{-N-1}e^{\operatorname{Re}s}
\left[K_\tau(2e^{\tau|s|}-1)-1\right].
}
\tag{14}
$$

This contains (11) at $s=0$. Along a ray $s=te^{i\phi}$, the simpler bound

$$
\boxed{
|B_N(te^{i\phi})-B_\infty e^{te^{i\phi}}|
\le2|B_\infty|K_\tau\tau^{-N-1}
e^{(\tau+\cos\phi)t}
}
\tag{15}
$$

is sufficient for Laplace integration. It supplies exponentially accurate signed control for a suitable interval $0\le t\le cN$ with fixed $c>0$. It does not supply control on a macroscopic $t\asymp N^2$ interval.

## Physical Laplace core and retained tail

Let $z=f_1$ and choose the already valid physical ray $\phi=5\pi/6$. Set

$$
d_\phi=\operatorname{Re}(e^{i\phi}/z)>0,\qquad
\alpha_\phi=d_\phi-\cos\phi,\qquad
\beta_{\phi,\tau}=\tau-\alpha_\phi.
\tag{16}
$$

The certified physical enclosure $z^{-1}=a-ib$, $0.057<a<0.058$, $0.128<b<0.130$ gives $d_\phi=(b-\sqrt3a)/2>0$ and $0<\alpha_\phi<1$. Hence $\beta_{\phi,\tau}>0$ for every admissible $\tau>1$.

The exact finite-rank cycle from the [Ward-tail reduction](one-nome-first-mode-ward-tail-42.md) is

$$
Z_N(z)=\frac{e^{i\phi}}z\int_0^\infty
e^{-e^{i\phi}t/z}B_N(e^{i\phi}t)\,dt.
$$

Keep its actual signed tail

$$
\mathcal T_N(R)=\frac{e^{i\phi}}z\int_R^\infty
e^{-e^{i\phi}t/z}B_N(e^{i\phi}t)\,dt.
\tag{17}
$$

At each finite rank this is absolutely convergent. Substitute (15) only on $[0,R]$, and integrate the Gaussian term exactly. The result is

$$
\boxed{
\left|Z_N(z)-\frac{B_\infty}{1-z}-\mathcal T_N(R)\right|
\le\frac{|B_\infty|}{|1-z|}e^{-\alpha_\phi R}
+\frac{2|B_\infty|K_\tau}{|z|\beta_{\phi,\tau}}
\tau^{-N-1}(e^{\beta_{\phi,\tau}R}-1).
}
\tag{18}
$$

Choose the linearly growing cutoff

$$
R_N=\frac{(N+1)\log\tau}{\tau},\qquad
\gamma_\tau=\frac{\alpha_\phi\log\tau}{\tau}>0.
\tag{19}
$$

Since $\alpha_\phi+\beta_{\phi,\tau}=\tau$, the two exponents in (18) balance. In particular,

$$
\boxed{
\left|Z_N(f_1)-\frac{B_\infty}{1-f_1}-\mathcal T_N(R_N)\right|
\le |B_\infty|
\left[\frac1{|1-f_1|}+
\frac{2K_\tau}{|f_1|\beta_{\phi,\tau}}\right]
e^{-(N+1)\gamma_\tau}.
}
\tag{20}
$$

Multiplication by the fixed Cartan factor $\mathcal C^{-1}$ gives the corresponding exact-index statement. The finite-degree Laguerre cancellation has replaced the logarithmic core and power-law error by a linear core and exponential error. It also supplies the quantitative normalization needed when comparing this tail with any separate exact expression for the complete finite-rank correction.

## Certified physical choice

The [256-bit Arb certificate](one-nome-laguerre-physical-certificate-43.py), with [saved output](one-nome-laguerre-physical-certificate-43.json), makes the constants concrete at $\theta=1.3$:

$$
\boxed{
\tau=\frac{21}{20},\qquad
\tau^m|r_m|<0.969\ (m\ge2),\qquad
\log K_\tau<83.
}
\tag{21}
$$

The finite check retains modes through $256$. For $m\ge d=257$, the physical geometric bound $|f_m|\le C_dP^m$ from [batch 41](one-nome-clock-hessian-41.md) gives

$$
\tau^m|r_m|\le D_d(\tau P)^m,
\qquad D_d=\frac{C_d}{1-C_dP^d},\qquad \tau P<1.
$$

If $u_d=D_d(\tau P)^d$, its complete logarithmic product tail is at most
$2u_d/[(1-\tau P)(1-u_d)]$. Adding it to the finite sum gives an upper enclosure $82.01838792119\ldots$ for $\log K_\tau$. Thus (21) includes every source mode.

The same certificate gives

$$
\frac{R_N}{N+1}=0.0464668230185066695860\ldots,
\qquad
\gamma_\tau=0.0409272065549563251989\ldots>0.04.
\tag{22}
$$

For the normalized index, put

$$
C(f)=\prod_{m\ge1}(1-f_m),\qquad
\mathscr R_N=C(f)Z_N=\frac{\mathcal I_N}{\mathcal I_\infty}.
$$

Since $C(f)B_\infty=1-f_1$, the constant in the normalized version of (20) is

$$
1+\frac{2|1-f_1|K_\tau}{|f_1|(\tau-\alpha_\phi)}<e^{86}.
$$

Consequently the complete physical quantity obeys the concrete signed decomposition

$$
\boxed{
\left|\mathscr R_N-1-C(f)\mathcal T_N(R_N)\right|
\le \exp\!\left[86-0.04(N+1)\right].
}
\tag{23}
$$

The [native-nome corridor contraction](marked-corridor-trace-contraction-43.md) identifies this same retained tail with the actual finite signed polynomial of degree $348N^2$, up to explicit errors exponentially small in rank. The auxiliary cutoff $R_N$ is distinct from a cutoff on the physical variable $|\operatorname{Tr}U|$.

## Remaining signed question

The terms controlled here are the complete higher-mode normalization and the complete signed first-mode core; no particle configuration was restricted. The physical first coefficient itself satisfies $\operatorname{Re}f_1>1/2$, so its Laguerre ratio $f_1/(f_1-1)$ lies outside the unit disk. Directly extending the absolutely convergent normalization series to that mode would be invalid. The convergent Bessel transform and its physical Laplace tail in (17) preserve precisely this unresolved contribution.

Equation (20) does not make $\mathcal T_N(R_N)$ small and does not determine whether it has a nonzero exponential contribution. The nonuniform response now begins beyond a rigorously controlled field interval of length proportional to rank. A signed estimate, or a contributing full-bath saddle, on the remaining macroscopic part of the physical cycle is still required.
