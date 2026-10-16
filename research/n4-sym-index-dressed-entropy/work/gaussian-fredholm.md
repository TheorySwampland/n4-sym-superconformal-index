# Gaussian scalar Fredholm representation

This note gives an exact Gaussian–Fredholm form of the scalar rank convolution, its analytic domain, and two uniform estimates. It does not control the signed microcanonical coefficient envelope at charge of order $N^2$. Gaussian representations of double-trace unitary models and their relation to free fermions are established background; see [Murthy, arXiv:2202.06897v2](https://arxiv.org/abs/2202.06897v2). The scalar normalization used below is adapted to [scalar-cycle.md](scalar-cycle.md).

## Setup

Put $t=x_1$, $z=x_2$, $w=x_3$, $p=y$, $q=tzw/p$, and define

$$
h_m=1-\frac{(1-z^m)(1-w^m)}{(1-p^m)(1-q^m)},\qquad
\gamma_m=(1-t^m)h_m,\qquad f_m=t^m+\gamma_m.
$$

Thus the residual exponent is $R_N=\sum_{m\ge1}\gamma_m p_m(U)p_{-m}(U)/m$. The notation $\gamma_m/m$ equals $a_m$ in scalar-cycle.md. Write $I_N=\mathcal I_{U(N)}$, $b_N=N(N-1)/2$, and

$$
J_N=t^{b_N}I_N,\qquad
\Xi(s,t)=\sum_{N\ge0}s^N J_N,\qquad
\Xi_0(s,t)=\prod_{n\ge0}(1+st^n),\qquad Q=\Xi/\Xi_0.
$$

The conversion to the specified $SU(N)$ index is $\mathcal I_{SU(N)}=\exp[-\sum_m f_m/m]I_N$. This rank-independent factor must still be retained for exact coefficient questions.

## Exact determinant

On $L^2(S^1,du/(2\pi i u))$ define

$$
K_t(u,v)=\frac1{1-tu/v}=\sum_{n\ge0}t^n u^nv^{-n}.
$$

For $|t|<1$ it is trace class, with eigenvalues $t^n$ on the nonnegative Fourier modes and zero on the negative modes. In particular $\|K_t\|_1=(1-|t|)^{-1}$ and $\det(1+sK_t)=\Xi_0(s,t)$.

Let $\xi_m$ be independent standard complex Gaussians, normalized by $\mathbb E\xi_m\overline\xi_n=\delta_{mn}$, and put

$$
V_\xi(u)=\sum_{m\ge1}\sqrt{\gamma_m/m}\left(\xi_m u^m+\overline\xi_m u^{-m}\right).
$$

Either square-root branch gives the same expectation. The elementary Gaussian identity gives

$$
\mathbb E\exp\!\left[\sum_{i=1}^N V_\xi(u_i)\right]
=\exp R_N(u).
$$

Consequently the Cauchy determinant from scalar-cycle.md and the Fredholm expansion imply

$$
\boxed{\quad
J_N=[s^N]\mathbb E\det(1+sK_tM_{e^{V_\xi}}),\qquad
\Xi=\mathbb E\det(1+sK_tM_{e^{V_\xi}}).
\quad}
$$

The first equality is a fixed-rank Gaussian integral. The second is always a formal identity in $s$ and the transverse fugacities; its interpretation as an ordinary expectation of an entire function needs an additional bound stated below. Formal Gaussian expectation can be defined by Wick contraction with covariance $\gamma_m/m$, so no square root of a multivariable formal series is required. At fixed transverse charge only finitely many contractions contribute.

For $s\ne-t^{-n}$ define

$$
R_{s,t}=sK_t(1+sK_t)^{-1},\qquad
R_{s,t}u^n=\frac{st^n}{1+st^n}u^n\quad(n\ge0).
$$

Factoring $1+sK_t$ gives the exact normalized identity

$$
\boxed{\displaystyle
Q(s,t)=\mathbb E\det\!\left(1+R_{s,t}M_{e^{V_\xi}-1}\right).}
$$

It also holds as a formal series near $s=0$. For real $t\in(0,1)$ and $\gamma_m\ge0$, $V_\xi$ is real and $K_tM_{e^{V_\xi}}$ has the same Fredholm determinant as the positive operator $M_{e^{V_\xi/2}}K_tM_{e^{V_\xi/2}}$.

## Trace class and expectation

If

$$
\sum_{m\ge1}\sqrt{|\gamma_m|/m}<\infty,
$$

then $V_\xi$ is bounded almost surely: its Fourier coefficient absolute sum has finite expectation. Thus each sample operator is trace class and each sample determinant is entire in $s$. Geometric decay of $\gamma_m$ suffices and holds on compact transverse subchambers at fixed $|t|<1$.

At every fixed rank the Gaussian integral is absolutely convergent. Indeed $|p_m(U)|\le N$, and $\mathbb E\exp[\operatorname{Re}\sum_iV_\xi(u_i)]$ is bounded uniformly on the gauge torus by a finite exponential proportional to $N^2$. This is not by itself a bound uniform in the rank sum.

A useful sufficient condition for absolute expectation of the entire Fredholm series is the following. Set $r=|t|$ and

$$
\delta_m=\frac{|\gamma_m|+\operatorname{Re}\gamma_m}{2},\qquad
k_m=\frac{\delta_m}{1-r^m}.
$$

Suppose $0\le k_m<1$ and $\sum_m k_m<\infty$. Then

$$
\mathbb E\sum_{N\ge0}\frac{|s|^N}{N!}
\int\left|\det[K_t(u_i,u_j)]\right|
e^{\operatorname{Re}\sum_iV_\xi(u_i)}\prod_i\frac{du_i}{2\pi i u_i}
\le \Xi_0(|s|,r)\prod_{m\ge1}(1-k_m)^{-1}.
$$

To prove this, Cauchy–Binet gives

$$
\det[K_t(u_i,u_j)]
=\sum_{0\le n_1<\cdots<n_N}t^{\sum_jn_j}
\left|\det[u_i^{n_j}]\right|^2,
$$

so its absolute value is bounded by $\det[K_r(u_i,u_j)]$. Also

$$
\mathbb E e^{\operatorname{Re}\sum_iV_\xi(u_i)}
=\exp\!\left[\sum_m\frac{\delta_m}{m}|p_m(U)|^2\right].
$$

The scalar Hall–Littlewood estimate proved next bounds each normalized rank coefficient by $\prod_m(1-k_m)^{-1}$. The resulting scalar rank sum is $\Xi_0(|s|,r)$.

This condition is sufficient, not necessary. Outside a justified expectation domain, the formal rank identity remains valid. Sample trace class alone does not justify exchanging the Gaussian expectation with an infinite rank sum, taking a logarithm through that expectation, or assigning an analytic grand-rank function to the formal series.

## Hall–Littlewood contraction

Fix real $0\le t<1$ and let $\mathbb E_{N,t}$ denote normalized scalar expectation,

$$
\mathbb E_{N,t}F
=\frac{\int_{U(N)}F(U)\exp[\sum_m t^m|p_m(U)|^2/m]dU}{I_N(t^m)},
\qquad I_N(t^m)=\frac1{(t;t)_N}.
$$

This is the finite-variable Hall–Littlewood inner product. Let $\phi_j(t)=\prod_{r=1}^j(1-t^r)$ and $b_\lambda(t)=\prod_{r\ge1}\phi_{m_r(\lambda)}(t)$. The finite and stable norm identities are

$$
\mathbb E_{N,t}\left[P_\lambda\overline{P_\mu}\right]
=\delta_{\lambda\mu}\frac{\phi_N(t)}{\phi_{N-\ell(\lambda)}(t)b_\lambda(t)},
\qquad
\langle P_\lambda,P_\mu\rangle_t=\frac{\delta_{\lambda\mu}}{b_\lambda(t)}.
$$

The first formula is for partitions of length at most $N$; longer partitions specialize to zero. These are the usual Hall–Littlewood norm formulas, equivalently the $q=0$ finite Macdonald norm, with the finite scalar product normalized by its vacuum norm; see [Macdonald, *Symmetric Functions and Hall Polynomials*, Chapter III §4 and Chapter VI §9](https://math.berkeley.edu/~corteel/MATH249/macdonald.pdf).

Since $\phi_N/\phi_{N-\ell}\le1$, specialization to $N$ variables contracts this norm. In particular, for a power-sum partition $\mu$,

$$
\mathbb E_{N,t}|p_\mu|^2
\le z_\mu\prod_{i=1}^{\ell(\mu)}(1-t^{\mu_i})^{-1}.
$$

Expand the residual exponential in independent variables $h_m$. Its normalized coefficient at $\prod_mh_m^{j_m}$ is nonnegative and at most one: the factor $\prod_m(1-t^m)^{j_m}/(m^{j_m}j_m!)$ cancels the displayed stable norm bound. Hence, whenever $h_m\ge0$, $h_m<1$, and $\sum_mh_m<\infty$,

$$
\boxed{\displaystyle
1\le\frac{I_N(t^m+(1-t^m)h_m)}{I_N(t^m)}
\le\prod_{m\ge1}(1-h_m)^{-1},\qquad N\ge0.}
$$

For complex $h_m$, set $h_m^+=(\operatorname{Re}h_m)_+$. The same proof applied after taking absolute values in the scalar expectation gives

$$
\left|\frac{I_N(t^m+(1-t^m)h_m)}{I_N(t^m)}\right|
\le\prod_m(1-h_m^+)^{-1}
$$

if all $h_m^+<1$ and their sum is finite. This permits arbitrary imaginary parts, but still requires real scalar $t$. A separate formal coefficient majorant follows by replacing $h_m$ with $|h_m|$.

## Gaussian moment

In the positive real case define the random scalar-normalized coefficient

$$
X_N(\xi)=\frac{[s^N]\det(1+sK_tM_{e^{V_\xi}})}{t^{b_N}/(t;t)_N}
=\mathbb E_{N,t}e^{\sum_iV_\xi(u_i)}.
$$

Write the latter integrand as $|F_\xi(U)|^2$, where

$$
F_\xi=\exp\!\left[\sum_m\sqrt{\gamma_m/m}\,\xi_mp_m\right].
$$

The stable Hall–Littlewood norm evaluates directly in the power-sum basis. Norm contraction gives

$$
X_N(\xi)\le \exp\!\left[\sum_mh_m|\xi_m|^2\right].
$$

Moreover $X_N(\xi)$ increases to the right side as $N\to\infty$: in the Hall–Littlewood expansion each finite norm factor $\phi_N/\phi_{N-\ell}$ increases to one, and the partition length cutoff increases. Consequently, for every positive integer $k$,

$$
\mathbb E X_N^k\uparrow\prod_m(1-kh_m)^{-1},
$$

with the right side interpreted as $+\infty$ if some $kh_m\ge1$. Under a strict integrability margin the moments are uniformly bounded at every rank. When $2h_m<1$ for every mode and the product converges, the limiting relative variance is

$$
\lim_{N\to\infty}\frac{\operatorname{Var}X_N}{(\mathbb EX_N)^2}
=\prod_m\frac{(1-h_m)^2}{1-2h_m}-1.
$$

It is positive whenever at least one $h_m$ is positive. Thus the Gaussian representation does not become a deterministic sample as the rank grows. If some $h_m\in[1/2,1)$, the mean stays bounded while the second moment diverges in the rank limit.

## Determinantal variance

For real $t\in(0,1)$ and $s>0$, $R_{s,t}$ is a determinantal point process kernel with occupation probabilities

$$
\rho_n=\frac{st^n}{1+st^n},\qquad n\ge0.
$$

The normalized grand-rank scalar process satisfies

$$
Q(s,t)=\mathbb E_{\mathrm{DPP}}
\exp\!\left[\sum_m\frac{(1-t^m)h_m}{m}|p_m|^2\right].
$$

Its Fourier means vanish and its exact Fourier variance is

$$
\mathbb E_{\mathrm{DPP}}|p_m|^2
=\sum_{n\ge0}\rho_n(1-\rho_{n+m})
=\frac{\sum_{n=0}^{m-1}\rho_n}{1-t^m}.
$$

The last equality telescopes using $(1-t^m)\rho_n(1-\rho_{n+m})=\rho_n-\rho_{n+m}$. Thus the first interaction cumulant is exactly

$$
\left.\partial_\lambda\log Q(s,t;\lambda h)\right|_{\lambda=0}
=\sum_{m\ge1}\frac{h_m}{m}\sum_{n=0}^{m-1}\rho_n.
$$

For $h_m\ge0$, Jensen gives the same expression as a lower bound on $\log Q$. The upper bound is $-\sum_m\log(1-h_m)$ by the rankwise Hall–Littlewood estimate. The apparent scalar divergence $1/(1-t^m)$ therefore cancels from this first cumulant exactly.

At fixed particle number, the scalar process is a mixture of projection processes over $N$-element sets $S\subset\mathbb Z_{\ge0}$ with weights proportional to $t^{\sum_{n\in S}n}$. For each such projection process,

$$
\mathbb E_S|p_m|^2=N-|S\cap(S-m)|\le N.
$$

Hence the canonical scalar variance obeys both bounds $\mathbb E_{N,t}|p_m|^2\le N$ and $\mathbb E_{N,t}|p_m|^2\le m/(1-t^m)$. For $m=1$ it is exactly $(1-t^N)/(1-t)$.

## Uniform scalar boundary layer

There is a useful bound that does not require $|h_m|<1$. Let $t\in[0,1)$, allow arbitrary complex perturbations $\gamma_m$, and put

$$
c_m=\sqrt{|\gamma_m|/m},\qquad S=\sum_mc_m.
$$

If $NS^2<1$, then

$$
\boxed{\displaystyle
\left|\frac{I_N(t^m+\gamma_m)}{I_N(t^m)}-1\right|
\le\frac{NS^2}{1-NS^2}.}
$$

Here is a direct proof. Absolute values in the residual exponential reduce the difference to its nonnegative counterpart with couplings $|\gamma_m|$. Decouple these by the real Gaussian field $V=2\operatorname{Re}\sum_mc_m\xi_mu^m$. For any projection occupation set $S_N$ of size $N$, the linear-statistic expectation is a positive Gram determinant. Hadamard's inequality bounds it by $(\int_{S^1}e^V)^N$, because each diagonal entry equals $\int e^V$. Mixing over $S_N$ preserves this bound. Hölder's inequality with weights $c_m/S$, followed by $I_0(2x)\le e^{x^2}$, yields

$$
\int_{S^1}e^V
\le\prod_m I_0(2S|\xi_m|)^{c_m/S}
\le\exp\!\left[\sum_mSc_m|\xi_m|^2\right].
$$

Its Gaussian expectation after raising to the $N$th power is $\prod_m(1-NSc_m)^{-1}\le(1-NS^2)^{-1}$. Subtracting one proves the claim. The case $S=0$ is immediate; infinite mode sets follow by truncation and the displayed summability.

For $\gamma_m=(1-t^m)h_m(t)$,

$$
S^2\le(1-t)\left(\sum_m\sqrt{|h_m(t)|}\right)^2.
$$

Consequently uniformly geometric transverse data give

$$
N(1-t_N)\longrightarrow0
\quad\Longrightarrow\quad
\frac{I_N(t_N^m+(1-t_N^m)h_m(t_N))}{I_N(t_N^m)}\longrightarrow1.
$$

This proves uniform cancellation near the real scalar point on an $o(N^{-1})$ scale, including complex transverse fugacities with uniformly bounded geometric majorants. It is a statement about analytic index values. It does not estimate Fourier coefficients at a nonreal scalar phase or justify interchanging the scalar boundary limit with charge extraction.

## Benchmark and remaining gap

The formal plateau potentials at $\alpha=(5,3,3,0)$ in plateau-potential.md have

$$
t=e^{-2\pi i/5},\quad z=w=r e^{-3\pi i/5},\quad p=q=r e^{\pi i/5},\quad r=e^{-\pi/\sqrt{15}}.
$$

Direct substitution gives

$$
h_1\simeq0.739094-3.065469i,\qquad |h_1|\simeq3.153310,
\qquad f_1\simeq3.735153-2.366323i.
$$

The real positive scalar estimates therefore do not cover this point. Along a radial approach to this scalar root, $\delta_1/(1-|t|)$ in the sufficient absolute-expectation condition diverges. At the root itself $K_t$ is not trace class. These are failures of the sufficient positive-measure control, not proofs that the exact index or formal coefficient expansion is ill-defined.

The normalized determinant packages the complete cycle subtraction into a familiar operator, and the Hall–Littlewood argument supplies uniform analytic and Gaussian-moment bounds. It does not remove the signed rank convolution, control its scalar-degree distribution, or prove that one complex contribution survives coefficient extraction at order $N^2$. Extending the positive real boundary estimate to a nonreal root while retaining phase information is a distinct unresolved step.
