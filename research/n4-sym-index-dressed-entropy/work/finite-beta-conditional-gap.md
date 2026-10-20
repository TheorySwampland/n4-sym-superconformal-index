# Conditional field as a signed partition gap

Date: 2026-10-20. The scalar conditional function is exactly a restricted cylindric Plancherel sum. Its finite-rank restriction has a charge-projected finite-temperature Bessel determinant representation. The full physical higher-mode source is retained by an ordinary, normalized complex Gaussian average of the corresponding general-source gap functional. At the balanced fifth-root approach, the unrestricted partition factor has rate only $\beta/10$, and the remaining first-mode Laplace weight has a strictly positive decay constant. Thus the proposed pressure requires an exponentially large complex gap correction; a probability bound or a subexponential approximation to this correction cannot supply it.

These are exact reformulations and a necessary amplification estimate. They do not prove that the required amplification occurs, control its phase, or determine the pressure. The new derivations have not received an independent review.

## Convention

Use [finite-beta-stable-remainder.md](finite-beta-stable-remainder.md), with

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\zeta=e^{2\pi i/5},\qquad
t=t_\delta=\zeta e^{-\delta},\qquad
g_m=(1-t^m)h_m,
\qquad \delta_N=\frac{\beta}{N^2}.
\tag{1}
$$

The first-mode conditional function, with the complete higher source, is

$$
\mathcal H_{N,\delta}(ab)
=\int_{U(N)}
\exp\!\left[
\sum_{m\ge1}\frac{t^m}{m}|P_m|^2
+aP_1+bP_{-1}
+\sum_{m\ge2}\frac{g_m}{m}|P_m|^2
\right]dH_N.
\tag{2}
$$

Its exact transform is $I_N^U=\int_0^\infty e^{-x}\mathcal H_{N,\delta}(g_1x)\,dx$. All products and Gaussian integrals below are at positive $\delta$ before taking the balanced limit.

## Scalar partition identity

First set every $g_m$ with $m\ge2$ to zero and write the resulting function as $\mathcal H^0_N(w;t)$. Let $f^{\lambda/\mu}$ be the number of standard tableaux of a skew shape and put $k=|\lambda|-|\mu|$. The scalar Cauchy identity and unitary Schur orthogonality give

$$
\boxed{
\mathcal H^0_N(w;t)
=\sum_{\substack{\mu\subseteq\lambda\\\ell(\lambda)\le N}}
t^{|\mu|}w^k
\left(\frac{f^{\lambda/\mu}}{k!}\right)^2.}
\tag{3}
$$

Indeed, the scalar exponential is $\sum_\mu t^{|\mu|}s_\mu(U)s_\mu(U^{-1})$, while

$$
e^{aP_1}s_\mu
=\sum_{\lambda\supseteq\mu}
a^{|\lambda|-|\mu|}
\frac{f^{\lambda/\mu}}{(|\lambda|-|\mu|)!}s_\lambda.
\tag{4}
$$

Only $\lambda$ of length at most $N$ survives; this also enforces the restriction on $\mu$. The unrestricted sum is

$$
Z_\infty(w;t)
:=\sum_{\mu\subseteq\lambda}
t^{|\mu|}w^k\left(\frac{f^{\lambda/\mu}}{k!}\right)^2
=\frac{\exp[w/(1-t)]}{(t;t)_\infty}.
\tag{5}
$$

One direct proof of the last equality uses the Schur-basis trace of a single pair of exponential vertex operators. Their oscillator contraction is $e^{w/(1-t)}$, while the uninserted partition trace is $\prod_{j\ge1}(1-t^j)^{-1}$. Equivalently, the skew Cauchy identity iterated through the weight $t^{|\mu|}$ gives the same product. Absolute convergence follows by replacing $t,w$ with $|t|,|w|$ in (3), so (3)--(5) hold for every $|t|<1$ and complex $w$.

Define the scalar gap functional

$$
G^0_N(w;t)
:=(t;t)_\infty e^{-w/(1-t)}\mathcal H^0_N(w;t).
\tag{6}
$$

For $0<t<1$ and $w\ge0$, this is exactly the probability of $\ell(\lambda)\le N$ under the normalized weight in (3). For complex $t,w$, (6) is its holomorphic continuation, and it has no probability upper bound. Transposing both partitions preserves $f^{\lambda/\mu}$, so the same function is the continued first-row gap $\lambda_1\le N$.

## Charge projection and Bessel kernel

The determinantal process associated with the positive cylindric Plancherel weight includes an independent charge shift. The required charge distribution and Bessel kernel are given by [Betea--Bouttier, equations (2.5) and (5.1)--(5.3)](https://arxiv.org/html/1807.09022v2). Translating their formula to (3), fix a branch of $t^{1/2}$ and set

$$
L=\frac{\sqrt w}{1-t},\qquad
\Theta(z;t)=\sum_{c\in\mathbb Z}z^ct^{c^2/2},\qquad
\mathbb Z'=\mathbb Z+\frac12.
\tag{7}
$$

On $\ell^2(\{N+1/2,N+3/2,\ldots\})$, use

$$
K_z(x,y)
=\sum_{\ell\in\mathbb Z'}
\frac{J_{x+\ell}(2L)J_{y+\ell}(2L)}{1+z^{-1}t^\ell}.
\tag{8}
$$

Then the exact canonical formula is

$$
\boxed{
G^0_N(w;t)
=[z^0]\left\{\Theta(z;t)\det(1-K_z)_{x,y\ge N+1/2}\right\}.}
\tag{9}
$$

The coefficient can be taken on $|z|=1$, or any circle in $|t|^{1/2}<|z|<|t|^{-1/2}$. The charge projection is essential. A determinant at one fixed $z$ computes the charge mixture, rather than (6).

Here is a direct check of the normalization and the complex continuation. Define $G^0_j=0$ for $j<0$. Independence of the charge gives, first in the positive domain,

$$
\Theta(z;t)\det(1-K_z)
=\sum_{c\in\mathbb Z}z^ct^{c^2/2}G^0_{N-c}(w;t).
\tag{10}
$$

The coefficient at $z^0$ is (9), without an additional theta or partition factor. At fixed $|t|<1,w$, the right side converges normally on compact $z$ annuli: (3)--(6) give a bound on $G^0_j$ uniform in $j$, and the factor $|t|^{c^2/2}$ is Gaussian.

For completeness, the kernel remains trace class for complex $L$ and $t$ away from the displayed occupation poles. On the bilateral half-integer lattice, let

$$
B_L(x,n)=J_{x-n}(2L),\qquad
F_z(n)=\frac{zt^n}{1+zt^n},\qquad
P_N=\mathbf1_{x\ge N+1/2},\qquad P_-=\mathbf1_{n<0}.
$$

The Laurent symbol $\exp[L(v-v^{-1})]$ makes $B_L$ bounded and invertible, with inverse $B_{-L}$. Equation (8) equals $P_NB_LF_zB_L^{-1}P_N$. The diagonal difference $F_z-P_-$ is trace class because both tails decay geometrically. The two off-diagonal blocks involving $P_N$ and $P_-$ are Hilbert--Schmidt by the factorial decay of integer-order Bessel functions at fixed complex argument. Consequently $K_z$ is trace class. These facts give locally analytic Fredholm determinants and justify continuation of (10) from the positive domain.

The normalization in (9) can also be compared directly with the scalar Hardy determinant. If

$$
\Xi(s)=\sum_{M\ge0}s^Mt^{M(M-1)/2}\mathcal H^0_M(w;t),
$$

then setting $M=N-c$ in (10) gives

$$
\Theta(z;t)\det(1-K_z)
=Z_\infty(w;t)^{-1}z^Nt^{N^2/2}
\Xi(t^{1/2-N}/z).
\tag{11}
$$

The exact Cauchy-determinant identity is $\Xi(s)=\det(1+sD_tT_{e^{az+b/z}})$, where $D_te_n=t^ne_n$ on nonnegative Hardy modes and $ab=w$. Thus the apparent occupation poles on the left of (11) cancel in the complete theta-determinant product. Formula (9) is a dual representation of an exact scalar conditional integral, not a replacement by an unconstrained fermion ensemble.

## Complete higher-mode identity

There is an exact extension that retains every physical higher mode without assuming a positive scalar measure. For general linear fields define

$$
\mathscr L_N(\mathbf a,\mathbf b;t)
=\int_{U(N)}
\exp\!\left[\sum_{m\ge1}\frac{t^m}{m}|P_m|^2
+\sum_{m\ge1}(a_mP_m+b_mP_{-m})\right]dH_N,
\tag{12}
$$
$$
G^{\mathrm{lin}}_N(\mathbf a,\mathbf b;t)
:=(t;t)_\infty
\exp\!\left[-\sum_{m\ge1}\frac{ma_mb_m}{1-t^m}\right]
\mathscr L_N(\mathbf a,\mathbf b;t).
\tag{13}
$$

This is again a normalized restricted periodic Schur sum: use the specializations $p_m(A)=ma_m$ and $p_m(B)=mb_m$ in $s_{\lambda/\mu}(A)s_{\lambda/\mu}(B)$. Its unrestricted normalization is the exponential in (13) with the opposite sign, divided by $(t;t)_\infty$. At fixed $|t|<1$, geometric linear fields give absolute convergence. For example, Cauchy--Schwarz bounds the absolute skew sum by the square root of the two positive adjoint sums, whose exponents are $\sum_m m|a_m|^2/(1-|t|^m)$ and its $b$ counterpart.

For the complete physical higher source, choose either square root of each $g_m$ and put

$$
a_1=a,\quad b_1=b,\qquad
a_m=\sqrt{g_m/m}\,\xi_m,\quad
b_m=\sqrt{g_m/m}\,\overline{\xi_m}
\quad(m\ge2).
\tag{14}
$$

The $\xi_m$ initially have independent standard complex Gaussian laws. The same square root occurs in both fields, so $ma_mb_m/(1-t^m)=h_m|\xi_m|^2$, including its complex phase.

All physical $h_m$ with $m\ge2$ lie strictly inside a common unit disk. This follows from the all-mode certificate already proved in finite-beta-stable-remainder.md. For a nonresonant mode, let $r=e^{-\delta}$ and $d_m=1-\cos(2\pi m/5)$. Since

$$
|1-t^m|^2=(1-r^m)^2+2r^md_m,
\qquad
\frac{r^md_m}{|1-t^m|}\le\sqrt{\frac{r^md_m}{2}}\le1,
$$

its bound $\Lambda_m|g_m|\le0.89r^md_m$ implies $\Lambda_m|h_m|\le0.89$, with $\Lambda_m=e^{2(m-1)/5}$. On resonant modes the derivative estimate in that note gives

$$
\sum_{5\mid m}\Lambda_m|h_m|
\le0.611\delta<0.005
\quad\left(0<\delta\le\frac\beta{100}\right).
\tag{15}
$$

In particular, $\sum_{m\ge2}|h_m|$ is bounded uniformly in this regulator interval, and every $1-h_m$ is bounded away from zero. Define a normalized complex product Gaussian by

$$
d\nu_h(\boldsymbol\xi)
=\prod_{m\ge2}
\left[\frac{1-h_m}{\pi}
e^{-(1-h_m)|\xi_m|^2}\,d^2\xi_m\right].
\tag{16}
$$

Each factor has integral one. The product has finite total variation because $\operatorname{Re}h_m<1$ and $\sum_m|h_m|<\infty$. Define

$$
\mathcal G_{N,\delta}(ab)
:=\mathbb E_{\nu_h}
G^{\mathrm{lin}}_N(\mathbf a,\mathbf b;t),
\tag{17}
$$

with (14). The exact full-source identity is

$$
\boxed{
\mathcal H_{N,\delta}(w)
=C_\delta e^{w/(1-t)}\mathcal G_{N,\delta}(w),
\qquad
C_\delta=\frac1{(t;t)_\infty}
\prod_{m\ge2}\frac1{1-h_m}.}
\tag{18}
$$

To prove it, insert (13) into the original Gaussian decoupling of (2), then absorb the exact factor $e^{\sum_{m\ge2}h_m|\xi_m|^2}$ into the Gaussian density. This is a finite-rank calculation. It does not interchange a divergent large-rank sum and a Gaussian average. The combined integrand in (17), after inserting (13), is the original Gaussian integrand multiplied by a constant; its absolute integrability follows from $|P_m|\le N$ and $\sum_m\sqrt{|g_m|/m}<\infty$. Truncation followed by this same bound justifies the infinite-mode limit.

Equation (17) is an average of a signed finite-rank gap functional. It does not turn that functional into a probability. The Bessel formula (9) applies to the scalar one-mode slice; general fields in (13) require the corresponding general periodic-Schur kernel. No one-mode Bessel determinant is asserted for the full averaged function.

## Balanced bulk factor

The scalar infinite product has a simple leading rate at the fifth root:

$$
\log\frac1{(t;t)_\infty}
=\sum_{k\ge1}\frac{t^k}{k(1-t^k)}
=\frac15\sum_{\ell\ge1}\frac1{\ell(e^{5\delta\ell}-1)}
+O\!\left(\log\frac1\delta\right)
=\frac{\pi^2}{150\delta}
+O\!\left(\log\frac1\delta\right).
\tag{19}
$$

The error is complex, with the stated absolute bound. Indeed, on nonresonant congruence classes $|1-t^k|$ has a uniform positive lower bound, and their absolute sum is $O(\sum_ke^{-\delta k}/k)$. On the resonant class, compare $1/(e^x-1)$ with $1/x$: the difference summed through $\ell\le1/\delta$ is harmonic, while the remaining tail costs $O(1)$. This proves (19) without selecting a modular branch.

The uniformly convergent product over $h_m$ in (18) changes the logarithm by only $O(1)$. Therefore

$$
\boxed{
\frac1{N^2}\log|C_{\delta_N}|\longrightarrow
\frac{\pi^2}{150\beta}=\frac\beta{10}
=0.08111557351947\ldots.}
\tag{20}
$$

This bulk factor is not the physical finite-rank scalar partition. At zero field the latter is $(t;t)_N^{-1}$, and

$$
G^0_N(0;t)=\frac{(t;t)_\infty}{(t;t)_N}
=(t^{N+1};t)_\infty,
\qquad
\frac1{N^2}\log|G^0_N(0;t_{\delta_N})|
\longrightarrow-\frac\beta{10}.
\tag{21}
$$

Here $\log|(t;t)_N|=O(N\log N)$, directly from the finitely many resonant factors $1-e^{-5\delta_Nj}$ and the uniformly separated nonresonant factors. Thus replacing the finite-rank restriction by the unrestricted oscillator trace already makes an exponential relative error at zero field. For the complete higher source, the zero-field bound in finite-beta-stable-remainder.md similarly gives

$$
\limsup_{N\to\infty}\frac1{N^2}
\log|\mathcal G_{N,\delta_N}(0)|\le-\frac\beta{10},
\tag{22}
$$

with no lower bound if that signed conditional value vanishes.

## Required amplification on the retained interval

The exact benchmark value is

$$
h_1(0)=1-\frac{(1-p\zeta^2)^2}{(1-p)^2}
=0.73909434906130\ldots+3.06546904758567\ldots i,
\qquad p=e^{-\beta-i\pi/5}.
\tag{23}
$$

In particular $d_*:=1-\operatorname{Re}h_1(0)=0.26090565093869\ldots>0$. Substituting (18) into the exact first-mode transform gives

$$
\boxed{
I_N^U(\delta)
=C_\delta\int_0^\infty
e^{-(1-h_1(\delta))x}
\mathcal G_{N,\delta}(g_1(\delta)x)\,dx.}
\tag{24}
$$

The convergence is that of the original exact transform; no separate bound on $\mathcal G$ is assumed. In this representation the known Laplace weight decays on the original positive ray. The first-mode bulk oscillator does not itself supply the proposed positive pressure.

Let $\mathfrak J_N$ be the actual signed integral restricted to $x/N^2\in[1/4,16]$, as in equation (27a) of finite-beta-stable-remainder.md. Put

$$
M_N:=\sup_{1/4\le y\le16}
\left\{
\frac1{N^2}\log\left|
\mathcal G_{N,\delta_N}(g_1(\delta_N)N^2y)
\right|
-\bigl(1-\operatorname{Re}h_1(\delta_N)\bigr)y
\right\}.
\tag{25}
$$

Taking absolute values only at this final step gives

$$
\frac1{N^2}\log|\mathfrak J_N|
\le\frac1{N^2}\log|C_{\delta_N}|+M_N
+\frac{\log[(63/4)N^2]}{N^2}.
\tag{26}
$$

The earlier localization bounds $I_N^U-\mathfrak J_N$ at rate at most $0.96$, strictly below $P_*=3\beta/2$. Consequently, if the full index attains the proposed limsup rate $P_*$, necessarily

$$
\boxed{
\limsup_N M_N\ge P_*-\frac\beta{10}
=\frac{7\beta}{5}
=1.13561802927261\ldots.}
\tag{27}
$$

Since $y\ge1/4$ and $d_*>0$, this also requires

$$
\boxed{
\limsup_N\sup_{1/4\le y\le16}
\frac1{N^2}\log\left|
\mathcal G_{N,\delta_N}(g_1(\delta_N)N^2y)
\right|
\ge\frac{7\beta}{5}+\frac{d_*}{4}
=1.20084444200728\ldots.}
\tag{28}
$$

These are necessary conditions, not lower bounds proved for the actual gap function. They quantify the amount of complex amplification that a successful conditional-field analysis must find. A hypothetical uniform $e^{o(N^2)}$ bound for $\mathcal G$ on this interval would instead force the annulus integral to have rate at most $\beta/10-d_*/4=0.01588916078479\ldots$, while the complementary-region estimate would still leave the full-index upper rate at $0.96$.

The new numerical constants and the strict resonant bound in (15) are certified by [finite_beta_conditional_gap.py](finite_beta_conditional_gap.py) at 192-bit Arb precision. Run `uv run research/n4-sym-index-dressed-entropy/work/finite_beta_conditional_gap.py` from the repository root. The script certifies these scalar constants; it does not verify a Fredholm asymptotic or a signed lower bound.

## Exact-root rank collapse

The scalar one-mode slice also has an exact identity at fixed rank that makes the order of limits visible. Let

$$
F_N(w;t):=(t;t)_N\mathcal H^0_N(w;t),\qquad
r=N\bmod 5.
$$

The holomorphic scalar-root value satisfies

$$
\boxed{F_N(w;\zeta)=F_r(w;\zeta)\quad\text{for every finite complex }w.}
\tag{29}
$$

In particular $F_N(w;\zeta)=1$ when $5\mid N$.

To prove (29), use the Hall--Littlewood finite norm from [gaussian-fredholm.md](gaussian-fredholm.md). Put $\phi_j(t)=\prod_{i=1}^j(1-t^i)$ and $b_\lambda(t)=\prod_{j\ge1}\phi_{m_j(\lambda)}(t)$, and let $\rho_a$ be the specialization $p_1(\rho_a)=a/(1-t)$, $p_m(\rho_a)=0$ for $m>1$. The Cauchy identity and the finite norm give

$$
F_N(ab;t)
=\sum_{\ell(\lambda)\le N}
\left[\prod_{j=N-\ell(\lambda)+1}^{N}(1-t^j)\right]
b_\lambda(t)P_\lambda(\rho_a;t)P_\lambda(\rho_b;t).
\tag{30}
$$

At any fixed field degree this is a finite partition sum. Hall--Littlewood $P_\lambda$ is polynomial in $t$ and in the symmetric-function generators; the specialization introduces only powers of $1-t$, which is nonzero at $\zeta$. Every term with $\ell(\lambda)>r$ therefore vanishes at $\zeta$ because the displayed finite product contains $1-t^{5\lfloor N/5\rfloor}$. Every remaining product agrees with its rank-$r$ counterpart. This proves the identity coefficientwise.

The identity holds as an entire field identity, not merely as a formal series. The oriented scalar formula of [finite-beta-oriented-contour.md](finite-beta-oriented-contour.md) applies with insertion $e^{aP_1+bP_{-1}}$. On fixed strictly ordered gauge circles its denominators stay nonzero for $t$ in a neighborhood of $\zeta$, and its finite-dimensional integral is entire in $a,b$. This supplies the holomorphic extension of $F_N$ and locally uniform convergence of its field Taylor series. No estimate here is uniform when $a,b$ grow with $N$.

Thus setting the regulator to zero first erases the large-rank scalar conditional response on the subsequence $5\mid N$. The balanced problem keeps $\delta_N>0$ while $w$ grows like $N^2$, and (29) alone gives no control of that simultaneous limit. It supplies a boundary condition for a possible uniform Bessel-kernel or Hall--Littlewood analysis, rather than an asymptotic evaluation.

## Analytic obstacle

The scalar kernel in (8) does not approach an ordinary positive-temperature kernel uniformly. With the branch $t^{1/2}=e^{i\pi/5-\delta/2}$, at $z=1$ and $\ell=5/2$ its occupation denominator is

$$
1+t^{5/2}=1-e^{-5\delta/2}=\frac52\delta+O(\delta^2).
\tag{31}
$$

The occupation factor therefore grows as $N^2$ on the balanced approach. More generally, writing $\ell=5k+j+1/2$ separates five thermal classes; their complex poles approach five points on the charge circle. The pole-free round annulus for the coefficient contour has width $O(\delta_N)$, and $L=\sqrt w/(1-t)$ is of order $N$ with a nonreal direction on the benchmark ray. Positivity and positive-real-temperature edge estimates cannot be used here without a separate uniform continuation argument.

The theta product in (9) cancels the isolated occupation poles exactly, as (11) proves, but a norm of the separate kernel and theta factors can lose that cancellation. For the physical function one must additionally control the tilted higher-mode average (17); bounded total variation of its Gaussian law does not bound the signed gap integrand relatively. The remaining target is a uniform asymptotic of the complete projected gap functional, followed by its signed Laplace integral. Neither an unconstrained partition normalization nor a determinant at a fixed charge fugacity resolves that target.

A relevant methodological lead is [Cafasso--Mucciconi--Ruzza, 2601.05164v2](https://arxiv.org/abs/2601.05164v2), whose stated result computes quadratic-scale asymptotics of Fermi-weighted Plancherel averages by Riemann--Hilbert methods at fixed positive temperature parameter. The abstract was inspected on 2026-10-20. Its stated regime does not cover the complex fifth-root temperature with vanishing radial part here; no theorem from it is imported into the derivation above.
