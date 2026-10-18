# Finite-temperature source at the fifth root

Date: 2026-10-18. At the finite benchmark $s=2$, the exact modular source has explicitly small coefficients on a fixed period circle, with certified bounds for every Fourier mode. This does not extend the large-core amplitude theorem to the benchmark. Its completed-moment error actually grows exponentially on the admissible central interval. A much smaller chart does satisfy an explicit Hubbard–Stratonovich bound, but its entire sourced amplitude is exponentially suppressed relative to the Cardy scalar. These are statements about the present contour mechanism, not a counterexample to the entropy prediction. No existing proof is being audited here; the task is its finite-temperature applicability.

## Exact parameter

Use the additive representative

$$
\beta=\frac\pi{\sqrt{15}},\qquad
\omega=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
\Delta_1=\frac15,\qquad
\Delta_2=\Delta_3=\frac3{10}+\frac{i}{2\sqrt{15}}.
\tag{1}
$$

Thus $\sigma=\tau=\omega$ and $\sum_i\Delta_i=1+\sigma+\tau$. This is the conjugate convention to the multiplicative representative in [plateau-potential.md](plateau-potential.md), with the same real action. To remove period coalescence, fix

$$
\alpha=1+\frac{\sqrt2}{8},\qquad
r=\frac12\log\alpha=0.08138954\ldots,
\qquad
\sigma=\omega e^d,\quad\tau=\omega e^{-d},
\quad
\Delta_{2,3}(d)=\frac25+\omega\cosh d,
\quad |d|=r.
\tag{2}
$$

The first potential stays fixed. Both periods remain in the upper half-plane. For $\omega'=\sigma,\tau$, set

$$
H_{\omega'}=e^{-2\pi i/\omega'},\qquad
T_{i,\omega'}=e^{-2\pi i\Delta_i/\omega'},\qquad
R_{i,\omega'}=H_{\omega'}/T_{i,\omega'},
\quad
A_\sigma=e^{2\pi i e^{-2d}},\quad A_\tau=e^{2\pi i e^{2d}}.
\tag{3}
$$

The exact independent-flavor coefficient is

$$
a_{\omega',m}
=\frac{\displaystyle
\sum_{i=1}^3\frac{R_{i,\omega'}^m-A_{\omega'}^mT_{i,\omega'}^m}
{1-A_{\omega'}^m}-H_{\omega'}^m}
{m(1-H_{\omega'}^m)}.
\tag{4}
$$

The source is $\sum_{\omega',m}a_{\omega',m}(P_{\omega',m}-1)$; the constant terms remain included. At $d=0$, put $\kappa=\pi\sqrt{15}/2=6.083668\ldots$. Then

$$
H=-i e^{-5\kappa},\qquad
T_1=-i e^{-\kappa},\qquad T_2=T_3=-e^{-2\kappa},
\qquad R_1=e^{-4\kappa},\quad R_2=R_3=i e^{-3\kappa}.
\tag{5}
$$

The two separate coefficient ladders in (4) are singular at $d=0$; their exact grouped limit includes the affine source. Equation (5) records their nomes, not a substitution into the singular quotient.

## Certified circle and tail

Since $\omega^{-1}=-15/4-5i\sqrt{15}/4$, define

$$
g=\frac{\pi\sqrt{15}}2-\pi\sqrt6(\sqrt\alpha-1)
=5.43115753\ldots.
\tag{6}
$$

The elementary inequalities $|e^{\pm d}-1|\le\sqrt\alpha-1$ and $|e^{\pm2d}-1|\le\alpha-1$, together with

$$
\frac{\Delta_{2,3}(d)}{\omega e^{\pm d}}
=\frac{2}{5\omega}e^{\mp d}+\frac{1+e^{\mp2d}}2,
$$

give the following full-disk bounds for both modular species:

| Factor | Lower bound for minus its logarithmic modulus |
|---|---:|
| $H$ | $5g>27.15$ |
| $T_1$ | $g>5.43$ |
| $R_1$ | $4g>21.72$ |
| $T_2,T_3$ | $2g-\pi(\alpha-1)>10.30$ |
| $R_2,R_3$ | $3g-\pi(\alpha-1)>15.73$ |

The normalized small divisor satisfies the explicit whole-circle bound

$$
D_m(e^{\pm2d})
:=\frac{|1-e^{2\pi im e^{\pm2d}}|}
{\max(1,|e^{2\pi im e^{\pm2d}}|)}
>\frac1{2m},\qquad m\ge1.
\tag{7}
$$

Here is a quantitative derivation. The two real endpoints obey $m\|m\alpha^{\pm1}\|>1/(8\sqrt2)$. For $\alpha$, write $\varepsilon=m\sqrt2/8-k$ and use the nonzero integer

$$
m^2-32k^2=8\sqrt2\,m\varepsilon-32\varepsilon^2.
$$

For $\alpha^{-1}$, write $\varepsilon=n-m\alpha^{-1}$ and use

$$
n^2-32(m-n)^2=8\sqrt2\,m\varepsilon-31\varepsilon^2.
$$

If $m|\varepsilon|\le1/(8\sqrt2)$, either integer belongs to $[-5/4,1)$; zero is excluded by irrationality and $-1$ by reduction modulo four.

The endpoint bounds control the full exponential circle. Put $L=\log\alpha<1/6$, $w=x+iy$ with $x^2+y^2=L^2$, and $F_q(x)=|e^w-q|^2$ for real $q$. With $\phi(x)=\cos y+x\sin(y)/y>0$,

$$
F_q'=2e^x\phi(x)\left(\frac{e^x}{\phi(x)}-q\right),
\qquad
\phi-\phi'=\frac{L^2}{y^3}(y\cos y-\sin y)<0.
$$

Thus $e^x/\phi$ decreases and every interior stationary point of $F_q$ is a maximum. The minimum distance to $q$ is attained at $e^w=\alpha$ or $\alpha^{-1}$. Therefore, with

$$
\delta_m=\min\{\|m\alpha\|,\|m\alpha^{-1}\|\},
\qquad d_m=1-e^{-2\pi\delta_m},
\tag{8}
$$

one has $D_m\ge d_m$. To see the last implication, normalize $e^{2\pi iz}$ to modulus at most one and take its principal logarithm. If $D(z)<1$, its logarithmic power series gives $2\pi\operatorname{dist}(z,\mathbb Z)\le-\log(1-D(z))$; the case $D(z)\ge1$ is immediate. Hence $D_m>1-e^{-\pi/(4\sqrt2 m)}$. For $m\ge3$, multiplying by $m$ gives a lower bound at least $3(1-e^{-\pi/(12\sqrt2)})>1/2$. For $m=1,2$, $\delta_m=m(1-\alpha^{-1})>m/8$, which gives (7) directly.

Normalize the numerator and denominator of the fraction in (4) by $\max(1,|A_{\omega'}|^m)$. The table and (8) imply

$$
\begin{aligned}
|a_{\omega',m}|&\le B_m,\\
B_m&=
\frac{\bigl(e^{-21.72m}+e^{-5.43m}
+2e^{-15.73m}+2e^{-10.30m}\bigr)/d_m+e^{-27.15m}}
{m(1-e^{-27.15m})}.
\end{aligned}
\tag{9}
$$

For every mode, (7) also gives the simpler bound

$$
|a_{\omega',m}|\le2.04e^{-5.43m}.
\tag{10}
$$

Indeed, after division by $e^{-5.43m}$, the resulting upper bound is at most

$$
\frac{2(1+e^{-16.29}+2e^{-10.30}+2e^{-4.87})+e^{-21.72}}
{1-e^{-27.15}}<2.031<2.04.
$$

For $h<2.715$, define $\rho_h=e^{h-2.715}$. The complete HS norm and scalar sum therefore satisfy

$$
\begin{aligned}
s_{\rm HS}(h)
&:=2\sum_{\omega',m}e^{hm}\sqrt{|a_{\omega',m}|}\\
&\le4\sum_{m=1}^{M}e^{hm}\sqrt{B_m}
+\frac{4\sqrt{2.04}\rho_h^{M+1}}{1-\rho_h},\\
a_*&:=\sum_{\omega',m}|a_{\omega',m}|
\le2\sum_{m=1}^{M}B_m+
\frac{4.08e^{-5.43(M+1)}}{1-e^{-5.43}}.
\end{aligned}
\tag{11}
$$

With $M=12$, exact rational interval arithmetic gives $a_*<0.014595$ and:

| $h$ | Certified upper bound for $s_{\rm HS}(h)$ | HS tail after mode 12 |
|---:|---:|---:|
| $0$ | $0.356$ | $2.873\times10^{-15}$ |
| $1/2$ | $0.603$ | $2.003\times10^{-12}$ |
| $1$ | $1.045$ | $1.447\times10^{-9}$ |
| $2$ | $3.802$ | $0.001028$ |

The certification uses rational square-root enclosures, Machin's formula with alternating-series bounds for $\pi$, and exponential Taylor sums with geometric remainder bounds. Its exact verifier is preserved as [finite-beta-source-check.py](../tmp/finite-beta-source-check.py), runnable with `uv run python research/n4-sym-index-dressed-entropy/tmp/finite-beta-source-check.py`. Formula (11) is the full-tail certificate; no numerical cutoff is treated as the infinite source. For comparison only, a separate 2048-point circle scan with 64 modes gave maxima of $s_{\rm HS}^2$ approximately $0.04716,0.13410,0.39442,4.54950$ at $h=0,1/2,1,2$. These sampled maxima are exploratory and are not used in any bound.

## Failure of the completion estimate

Write $\omega=i\rho e^{i\theta}$ and $\zeta=e^{-i\theta}$. At (1),

$$
\rho=\frac{\sqrt6}{15},\qquad
\sin\theta=\frac{\sqrt6}{4},\qquad
\cos\theta=\frac{\sqrt{10}}4.
\tag{12}
$$

A symmetric physical central interval $|u|\le D$ that keeps all pair differences inside the first scalar wall requires $2D<\Delta_1=1/5$. Its modular radius is therefore

$$
R=D/\rho<\sqrt{3/8}=0.612372\ldots.
\tag{13}
$$

The pure moment comparison already fails before inserting a source. At $b=1,L=0$, its $(1,1)$ moment has exponent

$$
\Phi_N(x)=-\pi iNx^2+2\pi(N-1)x.
$$

For its positive vertical endpoint tail, put

$$
q_N=2\pi\left[R\cos\theta+i(1-N^{-1}-R\sin\theta)\right].
$$

Direct substitution and $v=Nt$ give

$$
T_{+,N}
=-\frac{i e^{\Phi_N(\zeta R)}}N
\int_0^\infty e^{-q_Nv}e^{\pi iv^2/N}\,dv.
\tag{14}
$$

For $a=\operatorname{Re}q_N>0$,

$$
\left|\int_0^\infty e^{-q_Nv}e^{\pi iv^2/N}\,dv-\frac1{q_N}\right|
\le\frac{2\pi}{Na^3}.
\tag{15}
$$

The opposite endpoint tail is exponentially decreasing. Consequently the actual balanced-matrix error satisfies, for fixed $R$,

$$
\|\mathsf B^{\mathcal S}-\mathsf W\|
\ge |(\mathsf B^{\mathcal S}-\mathsf W)_{11}|
\sim\frac{
\exp\{2\pi NR\cos\theta(1-N^{-1}-R\sin\theta)\}}
{N|q_N|}.
\tag{16}
$$

At $b=1,L=0$ the balancing factors have unit modulus, so no normalization suppresses this error. Under (13), its exponent is positive already for $N\ge2$. Decay of this endpoint instead requires

$$
R>\csc\theta,
\qquad D>\frac\rho{\sin\theta}=\frac4{15},
\tag{17}
$$

incompatible with $D<1/10$. Thus the small-matrix-perturbation step of [squashed-contour.md](squashed-contour.md) cannot prove the benchmark central amplitude. Equation (16) is an actual error asymptotic, not merely an upper bound that happens to be too large.

The weighted source leaves limited analytic width as well. At a real endpoint $d=r$, the slower species has the unique leading term $T_1$ of decay $\kappa e^{-r}$. All its other nome terms decay faster, while $|1-A^m|\le2$. Hence the complete HS series diverges when

$$
h\ge\frac{\kappa e^{-r}}2=2.8040676\ldots.
\tag{18}
$$

The certified sufficient range (11) is slightly narrower. Even the limiting allowance $h<\kappa/2=3.041834\ldots$ would require $\lambda<\sqrt{15}/4<1$ in the existing reserve $h-\pi\lambda\max(|b|,|b^{-1}|)>0$. The theorem instead chooses a large fixed FI threshold and additional annular slack. Its unspecified constants cannot be asserted to satisfy these finite-temperature inequalities.

## A genuine small-chart certificate

Small HS coefficients can be certified on an actual chart without moment completion, but this does not provide the missing central amplitude. Take

$$
R=\frac1{16\pi},\qquad h=0.15,\qquad |d|\le r.
\tag{19}
$$

Here $|b|,|b^{-1}|<1.09$, so the fields are evaluated inside their Wiener annuli: $2\pi R\max(|b|,|b^{-1}|)<0.13625<h$. Set $X=F+G$. The inequality $|2\sinh z|\le2|z|e^{|\operatorname{Re}z|}$ bounds each paired Weyl factor by $K_R^2$, where

$$
K_R=4\pi R e^{\pi R S_*},\qquad
S_*\le |b|+|b^{-1}|<2.18.
$$

The trace-section volume is at most $\sqrt N(2R)^{N-1}$, and the Gaussian has modulus at most one. The inverse pure framing costs at most $e^{C_b(N^2-1)}$, with

$$
C_b\le\frac\pi{12}|b-b^{-1}|^2
<\frac\pi{12}(0.165)^2<0.0072.
$$

For $N\ge2$, after the exact $1/N!$ and $\sqrt N$ normalization, this gives

$$
|\mathcal K_N(e^{\sum(f+k)})|
\le e^{NX-aN^2},
\qquad
a\ge\frac{\log4-2.18/16}{2}-0.0072>0.6178.
\tag{20}
$$

Thus an arbitrary-field upper bound has the explicit coefficient $C_1=1/(2a)<0.810$ in front of $F^2+G^2$. Equations (11) and monotonicity in $h$ prove $C_1s_{\rm HS}(0.15)^2<0.295<1$.

Retaining the stronger negative term in (20), the HS field norm is bounded by the random variable $Y$ of source-amplitude.md. Since $NY\le Y^2+N^2/4$, the exact Gaussian estimate gives, on the circle and then throughout the disk,

$$
\boxed{
|\mathcal K_N(e^{\mathcal R_N})|
\le\frac{e^{0.014595}}{1-0.603^2}
e^{-0.3678N^2}
<1.6e^{-0.3678N^2}.
}
\tag{21}
$$

The physically small chart in (19) has halfwidth $D=\sqrt6/(240\pi)=0.0032487\ldots$. Its entire sourced contribution is exponentially smaller than the completed pure normalization. This explicit certificate separates two issues: the HS contraction can hold at the benchmark, while the pure compact baseline needed by source-amplitude.md can fail on that chart.

## General onset and remaining condition

For the general onset parameter $s>1$,

$$
\omega_s=-\frac1{2(3s-1)}
+\frac{i}{2\sqrt{(s+1)(3s-1)}},
\qquad\Delta_1=\frac{s-1}{3s-1}.
$$

The analogous necessary pure-tail and wall conditions are

$$
D>D_{\rm crit}(s)=\frac{2s}{(s+1)(3s-1)},
\qquad
D<D_{\rm wall}(s)=\frac{s-1}{2(3s-1)}.
\tag{22}
$$

There is room between them only when $s>2+\sqrt5$, whose first integer is five. This is necessary for this particular completion mechanism, not sufficient for the theorem. Its minimal modular decay grows as

$$
\kappa(s)=\frac{\pi(s-1)\sqrt{(s+1)(3s-1)}}s
\sim\pi\sqrt3\,s,
$$

while a fixed physical core has modular radius proportional to $s$. The asymptotic hierarchy can therefore eventually hold, but the existing notes do not quantify all FI, conditioning, source-corner, and cover constants. No explicit sufficient integer $s_0$ follows from them. Reaching $s=2$ requires a different signed compact-contour mechanism, rather than a numerical substitution into the small-temperature theorem.
