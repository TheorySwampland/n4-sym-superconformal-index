# Real Hall attenuator contraction

Date: 2026-10-20. At every real Hall parameter $0\leq u<1$, a positive power-sum-diagonal similarity turns the Hall zero mode into a contraction. A self-contained beam-splitter dilation realizes this operator as a vacuum compression of the Bernstein zero mode. Consequently the complete Hall character trace, with the absolute grand-fugacity coefficient norm at radius $\rho<1$, is bounded by $p(d)\dim\mu$ times one radius-dependent prefactor, for every character shape and with no tail cost. This real-parameter statement does not bound the joint Taylor norm in $u$. A Laguerre diagonal proves that the corresponding degree-uniform operator-norm argument fails at every nonreal $u$ in the open unit disc. This is a new derivation awaiting independent review.

## Fock convention

Use the ordinary positive Hermitian Hall space

$$
\mathcal F=\widehat{\bigoplus}_{d\geq0}\Lambda_d,
\qquad
\left\{\frac{p_\nu}{\sqrt{z_\nu}}:\nu\text{ a partition}\right\}
\text{ orthonormal}.
$$

The normalized oscillator operators are

$$
a_m^*=\frac{p_m}{\sqrt m},
\qquad
a_m=\sqrt m\,\partial_{p_m},
\qquad
[a_m,a_n^*]=\delta_{mn},
\qquad
N=\sum_{m\geq1}m a_m^*a_m.
\tag{1}
$$

The conjugated Hall zero mode from [the width reduction](ward-hall-width.md) is

$$
D_u=\operatorname{CT}_z
\exp\left(\sum_{m\geq1}\frac{z^m a_m^*}{\sqrt m}\right)
\exp\left(-\sum_{m\geq1}\frac{(1-u^m)z^{-m}a_m}{\sqrt m}\right).
\tag{2}
$$

At $u=0$, this is the ordinary Bernstein zero mode

$$
B_0s_\lambda=s_{(0,\lambda)},
\tag{3}
$$

with Jacobi--Trudi straightening understood. Its nonzero action on the Schur basis is a signed partial permutation. One direct description uses Frobenius coordinates $(a_i\mid b_i)$: a nonzero application sends them to $(a_i-1\mid b_i+1)$, and it vanishes when one of the arms is zero. This map is injective on its nonzero domain, while the empty partition is fixed. Therefore $B_0$ extends to a bounded operator on the full Hall Fock space and

$$
\boxed{\|B_0\|_{\mathcal F}=1.}
\tag{4}
$$

No selfadjointness is asserted for $B_0$ or for the operators below.

## Balanced similarity

Fix real $0\leq u<1$ and put $\eta_m=1-u^m\in(0,1]$. Define the algebra scaling

$$
S_up_m=\sqrt{\eta_m}\,p_m.
\tag{5}
$$

On every fixed $\Lambda_d$, this is a positive invertible diagonal matrix in the power-sum basis. Only this finite-degree invertibility is needed; no bounded inverse on the full Fock space is assumed. Let

$$
\widetilde D_u\big|_{\Lambda_d}
=S_uD_uS_u^{-1}\big|_{\Lambda_d}.
$$

Because conjugation scales creation by $\sqrt{\eta_m}$ and annihilation by its inverse, (2) becomes

$$
\widetilde D_u
=\operatorname{CT}_z
\exp\left(\sum_{m\geq1}\frac{\sqrt{\eta_m}z^m a_m^*}{\sqrt m}\right)
\exp\left(-\sum_{m\geq1}\frac{\sqrt{\eta_m}z^{-m}a_m}{\sqrt m}\right).
\tag{6}
$$

The similarity direction in (6) is $S_uD_uS_u^{-1}$.

## Vacuum compression

Take an independent environmental Hall Fock space with oscillator operators $b_m,b_m^*$ and vacuum $|0\rangle_E$. For every $m$, use the two-mode unitary rotation with

$$
U_u^*a_mU_u
=\sqrt{\eta_m}\,a_m+u^{m/2}b_m,
\qquad
U_u^*b_mU_u
=-u^{m/2}a_m+\sqrt{\eta_m}\,b_m.
\tag{7}
$$

The coefficients satisfy $\eta_m+u^m=1$. The direct sum of these rotations is unitary on the doubled one-particle space; its bosonic second quantization defines $U_u$. It fixes the joint vacuum and preserves the total weighted degree $N_A+N_E$. Equivalently, on states of total degree at most $d$ it is just the finite product of the rotations with $m\leq d$; the other modes remain in vacuum. This finite-degree description suffices for every identity used here.

Define an isometry $V_u:\mathcal F\to\mathcal F\otimes\mathcal F_E$ by

$$
V_u\psi=U_u(\psi\otimes|0\rangle_E).
$$

For a bounded system operator $A$, its vacuum compression is

$$
\Phi_u(A)=V_u^*(A\otimes I_E)V_u,
\qquad
\|\Phi_u(A)\|\leq\|A\|.
\tag{8}
$$

In particular, this defines a unital completely positive oscillator attenuator, but the norm inequality follows directly from the isometry and does not require a general channel theorem.

Apply (7) to the normally ordered vertex for $B_0$. The environmental vacuum expectation is

$$
{}_E\langle0|
\exp\left(\sum_m A_mb_m^*\right)
\exp\left(\sum_m B_mb_m\right)
|0\rangle_E=1.
$$

Thus it removes the environmental sources and leaves exactly the balanced system sources in (6). This proves

$$
\boxed{
\widetilde D_u=\Phi_u(B_0),
\qquad
\|\widetilde D_u\|_{\mathcal F}\leq1.
}
\tag{9}
$$

The vertex computation can be read entirely on finite total degree: $U_u$ preserves that degree, $B_0\otimes I_E$ preserves it, and the normally ordered constant term has only finitely many relevant monomials between such states. Consequently no interchange of an unbounded vertex field with an infinite thermal trace is used. Equation (8), rather than a pointwise norm of the vertex, supplies the bounded extension in (9).

## Complete grand coefficient

Write $\mathcal R_\xi=J\mathsf R_\xi(0,u)J$, where $Jp_m=-p_m$, and let $\widetilde{\mathcal R}_\xi=S_u\mathcal R_\xi S_u^{-1}$ degreewise. The [Hall divided-power identity](ward-axis-resolvent.md#exact-divided-power), after parameter exchange, gives

$$
[\xi^r]\widetilde{\mathcal R}_\xi
=\frac{\prod_{j=0}^{r-1}(\widetilde D_u-u^jI)}{(u;u)_r},
\qquad r\geq0.
\tag{10}
$$

The empty product is the identity. On $\Lambda_d$, the coefficient vanishes for $r>d$. For real $u<1$ all factors in $(u;u)_r$ are positive, so (9) and ordinary submultiplicativity imply

$$
\boxed{
\left\|[\xi^r]\widetilde{\mathcal R}_\xi\big|_{\Lambda_d}\right\|
\leq\frac{\prod_{j=0}^{r-1}(1+u^j)}{(u;u)_r}
=\frac{(-1;u)_r}{(u;u)_r}.
}
\tag{11}
$$

This bound needs neither normality nor selfadjointness of $\widetilde D_u$. For $0\leq\rho<1$, the elementary $u$-binomial identity gives

$$
\sum_{r\geq0}\rho^r\frac{(-1;u)_r}{(u;u)_r}
=\frac{(-\rho;u)_\infty}{(\rho;u)_\infty}.
\tag{12}
$$

For completeness, both sides have constant term one and solve $(1-\rho)F(\rho)=(1+\rho)F(u\rho)$; coefficient comparison gives the ratio $(1+u^{r-1})/(1-u^r)$ defining the left side. The products converge at these strict radii.

Combining (11) and (12) yields the degree-uniform complete coefficient estimate

$$
\boxed{
\sum_{r\geq0}\rho^r
\left\|[\xi^r]\widetilde{\mathcal R}_\xi\big|_{\Lambda_d}\right\|
\leq\frac{(-\rho;u)_\infty}{(\rho;u)_\infty}.
}
\tag{13}
$$

## Character contraction

Let $\mu\vdash d$, and let $\mathsf K_\mu p_\nu=\chi^\mu(\nu)p_\nu$. The operators $J$ and $S_u$ are power-sum diagonal and therefore commute with $\mathsf K_\mu$. Degreewise trace invariance gives

$$
X_\mu(\xi;0,u)
=\operatorname{Tr}_{\Lambda_d}(\mathsf K_\mu\widetilde{\mathcal R}_\xi).
\tag{14}
$$

The usual character bound gives $\|\mathsf K_\mu\|=f^\mu=\dim\mu$. Since $\dim\Lambda_d=p(d)$,

$$
\left|\operatorname{Tr}_{\Lambda_d}(\mathsf K_\mu A)\right|
\leq p(d)f^\mu\|A\|.
$$

Hence (13) proves

$$
\boxed{
\sum_{r\geq0}\rho^r
\left|[\xi^r]X_\mu(\xi;0,u)\right|
\leq p(d)f^\mu
\frac{(-\rho;u)_\infty}{(\rho;u)_\infty},
\qquad 0\leq u<1,\quad0\leq\rho<1.
}
\tag{15}
$$

Every factor $(1+\rho u^j)/(1-\rho u^j)$ is increasing in real $u$. Thus for $0\leq U<1$,

$$
\boxed{
\sup_{0\leq u\leq U}
\sum_{r\geq0}\rho^r
\left|[\xi^r]X_\mu(\xi;0,u)\right|
\leq p(d)f^\mu
\frac{(-\rho;U)_\infty}{(\rho;U)_\infty}.
}
\tag{16}
$$

This holds for every character shape, not only hooks or a prescribed tail. In a tail-dependent formulation it has base $B=1$ on this real-parameter slice.

## Complex diagonal obstruction

The real hypothesis in the compression argument is essential. A simple diagonal entry excludes a degree-uniform extension of (9) to nonreal $u$, even after any power-sum-diagonal similarity.

Applying (2) to $p_1^d$ gives

$$
\begin{aligned}
[p_1^d]D_up_1^d
&=\sum_{j=0}^d\binom dj\frac{(u-1)^j}{j!}\\
&=L_d(1-u),
\end{aligned}
\tag{17}
$$

where $L_d(x)=\sum_{j=0}^d\binom dj(-x)^j/j!$ is the ordinary Laguerre polynomial. This is also the diagonal entry on the normalized vector $p_1^d/\sqrt{d!}$. Its generating function follows directly from the finite definition:

$$
\sum_{d\geq0}L_d(x)z^d
=\frac1{1-z}\exp\left(-\frac{xz}{1-z}\right),
\qquad |z|<1.
\tag{18}
$$

For $\operatorname{Im}x\neq0$ and $\operatorname{Re}x>0$, choose $\theta\in(-\pi/2,\pi/2)$ such that $\operatorname{Re}(xe^{-i\theta})<0$. Such a choice exists by taking $\theta$ sufficiently close to the endpoint with sign opposite to $\operatorname{Im}x$. Put $z=1-\varepsilon e^{i\theta}$. For small positive $\varepsilon$, one has $|z|<1$ and $1-|z|\sim\varepsilon\cos\theta$. The magnitude of the right side of (18) is

$$
\frac{e^{\operatorname{Re}x}}\varepsilon
\exp\left(-\frac{\operatorname{Re}(xe^{-i\theta})}\varepsilon\right).
$$

It grows exponentially in $1/\varepsilon$. If the sequence $L_d(x)$ were bounded, its generating function would instead have magnitude $O((1-|z|)^{-1})=O(\varepsilon^{-1})$, a contradiction. Therefore

$$
\boxed{
\sup_{d\geq0}|L_d(1-u)|=\infty
\qquad\text{for every nonreal }u\text{ with }|u|<1.
}
\tag{19}
$$

Any invertible power-sum-diagonal similarity preserves (17), and an operator norm dominates the magnitude of a normalized diagonal entry. Thus no such similarity gives a degree-uniform operator norm at a fixed nonreal $u$. The same applies to the first grand coefficient

$$
[\xi]\mathcal R_\xi=\frac{D_u-I}{1-u},
$$

and consequently to a proposed degree-uniform operator majorant for the complete $\xi$ coefficient norm at any positive radius. This argument uses only (18), not an external Laguerre asymptotic theorem.

## Scope

Equations (15) and (16) are signed character estimates with absolute summation in the grand-fugacity degree and real pointwise control of the Hall parameter. They do not assert coefficientwise positivity of the complete Ward diagonal, selfadjointness of the balanced zero mode, or a two-parameter positive trace functional.

In particular,

$$
\sup_{0\leq u\leq U}\sum_r\rho^r|[\xi^r]X_\mu(\xi;0,u)|
$$

is different from the joint coefficient norm $\sum_{r,n}\rho^rU^n|[\xi^ru^n]X_\mu|$. The latter and the independent complex Macdonald-parameter neighborhood remain outside this result. The complex obstruction (19) blocks the direct balanced-operator extension; it does not rule out cancellations after taking the character trace.

The native Hall-metric Hilbert–Schmidt obstructions in [the thermal note](ward-hall-thermal-hilbert-schmidt.md) and [the deficit-filtered note](ward-hall-deficit-hilbert-schmidt.md) are compatible with (9): the finite-degree similarity has not been assigned a degree-uniform condition number, and the estimates concern different metrics and norms. No resolution of the full entropy proposition is claimed here.
