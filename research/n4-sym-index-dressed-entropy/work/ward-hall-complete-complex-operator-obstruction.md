# Complete complex Hall operator obstruction

Date: 2026-10-20. Fix a nonreal Hall parameter $u$ with $|u|<1$. The complete Ward operator cannot have a grand-fugacity coefficient norm bounded by $A\exp(C\sqrt d)$ with constants independent of the external degree $d$, even after any power-sum-diagonal similarity. More precisely, the normalized $p_1^d$ diagonal of its grand coefficient of order $N$ has a lower growth constant proportional to $N$ on the $\sqrt d$ scale. A fixed-rank Laplace calculation proves this; no asymptotic uniform in $N$ is required.

This rules out the corresponding uniform power bound and resolvent-circle bound for the complex Hall zero mode. It does not disprove a character estimate with an exponential tail factor, or a contraction that keeps the individual character shape. These deductions await review.

## Statement

Let

$$
\mathcal R_\xi(u)=J\mathsf R_\xi(0,u)J,
\qquad
R_N(u)=[\xi^N]\mathcal R_\xi(u),
\qquad
Jp_m=-p_m,
$$

and define

$$
r_{d,N}(u)
=[p_1^d]R_N(u)p_1^d.
\tag{1}
$$

This is also the diagonal matrix element on the normalized Hall vector $p_1^d/\sqrt{d!}$. It is unchanged by conjugation with $J$ or with any invertible power-sum-diagonal operator.

Put

$$
\kappa(u)
=\sqrt{2\bigl(|1-u|-1+\operatorname{Re}u\bigr)}
=2\left|\operatorname{Im}\sqrt{1-u}\right|.
\tag{2}
$$

The square root is the principal one. Since $\operatorname{Re}(1-u)>0$, one has $\kappa(u)>0$ for every nonreal $u$. For each integer $N\geq1$,

$$
\boxed{
\limsup_{d\to\infty}
\frac{\log|r_{d,N}(u)|}{\sqrt d}
\geq N\kappa(u).
}
\tag{3}
$$

We use $\log0=-\infty$. Let $S_d$ be any invertible power-sum-diagonal similarity on $\Lambda_d$ and let $\rho>0$. It follows that

$$
M_d(\rho,u)
:=\sum_{N=0}^d\rho^N
\left\|S_dR_N(u)S_d^{-1}\right\|_{\mathrm{op}}
$$

satisfies

$$
\boxed{
\limsup_{d\to\infty}
\frac{\log M_d(\rho,u)}{\sqrt d}
=+\infty.
}
\tag{4}
$$

In particular, a bound $M_d\leq A(\rho,u)\exp(C(\rho,u)\sqrt d)$ is impossible for finite constants $A,C$.

## Exact one-mode source

In the [complete affine Hall source identity](ward-hall-affine-source-domain.md), specialize the power-sum source to

$$
A_1=t,\qquad A_m=0\quad(m\geq2).
$$

The source multiplier kills every power-sum basis vector except $p_1^d$, on which it equals $t^d$. Consequently

$$
\mathcal F(t;\xi,u)
=\sum_{d\geq0}t^d
\langle p_1^d/\sqrt{d!},
\mathcal R_\xi(u)p_1^d/\sqrt{d!}\rangle
$$

has the exact expression

$$
\boxed{
\mathcal F(t;\xi,u)
=\frac{(\xi;u)_\infty}{1-t}
\sum_{n\geq0}\xi^n I_n(a(t),u),
\qquad
a(t)=\frac{u-t}{1-t}
=1-\frac{1-u}{1-t},
}
\tag{5}
$$

where $I_0=1$ and

$$
I_n(a,u)
=\int_{U(n)}
\exp\left[
a|\operatorname{Tr}V|^2
+\sum_{m\geq2}\frac{u^m}{m}
|\operatorname{Tr}V^m|^2
\right]\,dV.
\tag{6}
$$

Haar measure is normalized to have mass one. For each fixed $n$, the series in the exponent converges uniformly on the unitary group because $|u|<1$, and the integral is entire in $a$.

Write $c_k(u)=[\xi^k](\xi;u)_\infty$, so $c_0=1$. Extracting a fixed grand coefficient in (5) uses only finitely many ranks:

$$
\boxed{
G_N(t;u)
:=\sum_{d\geq0}r_{d,N}(u)t^d
=\frac1{1-t}
\sum_{k=0}^N c_k(u)I_{N-k}(a(t),u).
}
\tag{7}
$$

Every summand in (7) is holomorphic for $|t|<1$. Thus (7) does not require convergence of the infinite grand sum at the points used below. It follows first near $t=0$ from the source identity and then throughout that disk by analytic continuation.

## Fixed-rank Laplace calculation

For every fixed $n\geq1$, as $a$ tends to infinity in a closed angular sector inside $\operatorname{Re}a>0$,

$$
\boxed{
I_n(a,u)
=C_n\,a^{-(n^2-1)/2}
\exp\left[
n^2a+n^2\sum_{m\geq2}\frac{u^m}{m}
\right](1+o(1)),
\qquad C_n>0.
}
\tag{8}
$$

Only the fact that $C_n$ is nonzero matters. Here is a direct local proof. The function $|\operatorname{Tr}V|^2$ has maximum $n^2$ precisely on the central circle $V=e^{i\phi}I$. In transverse coordinates $V=e^{i\phi}e^{iH}$, where $H$ is a small traceless Hermitian matrix,

$$
|\operatorname{Tr}e^{iH}|^2
=n^2-n\operatorname{Tr}H^2+O(\|H\|^3).
\tag{9}
$$

The transverse real dimension is $n^2-1$. Haar measure has a positive smooth density there. The remaining exponential in (6) is smooth and takes the constant nonzero value

$$
\exp\left[n^2\sum_{m\geq2}u^m/m\right]
$$

on the central circle. Rescaling the transverse coordinates by $|a|^{-1/2}$ gives a nondegenerate complex Gaussian with positive real quadratic part. Its integral is a positive real constant times $a^{-(n^2-1)/2}$, using the branch in the right half-plane. This proves the leading term in (8). Away from a fixed small neighborhood of the central circle, $|\operatorname{Tr}V|^2\leq n^2-\delta$ for some $\delta>0$, and that part is smaller by an exponential factor in $\operatorname{Re}a$. The same Gaussian domination handles the local remainder. For $n=1$, (8) is the exact identity with $C_1=1$.

This argument fixes $n$ before taking $a\to\infty$. Its constants and remainder may depend on $n$.

## A complex ray inside the source disk

Set $A=1-u$, so $\operatorname{Re}A>0$ and $\operatorname{Im}A\neq0$. Choose

$$
-\frac\pi2<\theta<\frac\pi2,
\qquad
L=-Ae^{-i\theta},
\qquad
\operatorname{Re}L>0.
\tag{10}
$$

Such a choice exists because $A$ is nonreal. Approach the source boundary along

$$
t_\varepsilon=1-\varepsilon e^{i\theta},
\qquad \varepsilon\downarrow0.
\tag{11}
$$

Then $|t_\varepsilon|<1$ for sufficiently small $\varepsilon$ and

$$
1-|t_\varepsilon|
=\varepsilon\cos\theta+O(\varepsilon^2),
\qquad
a(t_\varepsilon)=1+\frac L\varepsilon.
\tag{12}
$$

Apply (8) to the finitely many ranks in (7). The term of rank $N$ has coefficient $c_0=1$ and a nonzero leading amplitude. Every rank $n<N$ is exponentially smaller, since

$$
\exp\bigl((n^2-N^2)\operatorname{Re}L/\varepsilon\bigr)\longrightarrow0.
$$

Therefore the finite grand-prefactor convolution cannot cancel the leading term, and

$$
\boxed{
\lim_{\varepsilon\downarrow0}
\varepsilon\log|G_N(t_\varepsilon;u)|
=N^2\operatorname{Re}L.
}
\tag{13}
$$

All powers of $a$ and the factor $(1-t)^{-1}$ contribute only logarithmic terms, which disappear after multiplication by $\varepsilon$.

## Coefficient growth

We use the elementary implication

$$
|a_d|\leq C_0e^{\gamma\sqrt d}
\quad\Longrightarrow\quad
\log\left|\sum_{d\geq0}a_dt^d\right|
\leq\frac{\gamma^2}{4s}
+O\!\left(\log\frac1s\right),
\qquad s=-\log|t|\downarrow0.
\tag{14}
$$

For example, bound the sum by $C_0\sum_d\exp(\gamma\sqrt d-sd)$ and complete the square in $\sqrt d$; summing the resulting Gaussian costs only a power of $s^{-1}$. The same conclusion holds if the coefficient estimate is imposed only for sufficiently large $d$.

Let

$$
\gamma_N
=\limsup_{d\to\infty}
\frac{\log|r_{d,N}(u)|}{\sqrt d}.
$$

If $\gamma_N=+\infty$, (3) is immediate. Otherwise, use any $\gamma>\max(\gamma_N,0)$ in (14), apply (12), and compare with (13). This gives

$$
N^2\operatorname{Re}L
\leq\frac{\gamma^2}{4\cos\theta}.
$$

Letting $\gamma$ decrease to the limiting growth constant shows

$$
\gamma_N
\geq2N\sqrt{\cos\theta\operatorname{Re}L}.
\tag{15}
$$

The right side is strictly positive, so the same argument also excludes $\gamma_N\leq0$. Write $1-u=c-ib$ with $c>0$. Optimization over the allowed rays gives

$$
\begin{aligned}
\max_\theta
\cos\theta\operatorname{Re}[-(1-u)e^{-i\theta}]
&=\max_\theta
\left(-c\cos^2\theta+b\sin\theta\cos\theta\right)\\
&=\frac{\sqrt{c^2+b^2}-c}{2}.
\end{aligned}
\tag{16}
$$

The maximizing ray has positive cosine and positive displayed product because $b\neq0$. Equations (15) and (16) prove (3).

For any fixed $N$ and any positive $\rho$, the normalized diagonal gives

$$
M_d(\rho,u)\geq\rho^N|r_{d,N}(u)|.
$$

The factor $\rho^N$ disappears on the $\sqrt d$ scale. Hence the limsup in (4) is at least $N\kappa(u)$ for every fixed $N$. Taking these fixed integers arbitrarily large proves (4). This order of quantifiers is why no uniform-in-rank Laplace estimate is needed.

## Consequence for powers and resolvents

Let $\widetilde D_{u,d}=S_dD_uS_d^{-1}|_{\Lambda_d}$ with the same arbitrary power-sum-diagonal similarity. A uniform power estimate

$$
\sup_{j\geq0}\|\widetilde D_{u,d}^{\,j}\|
\leq A e^{C\sqrt d}
\tag{17}
$$

would contradict (4). Indeed, the exact Newton coefficient formula is

$$
S_dR_N(u)S_d^{-1}
=\frac{\prod_{j=0}^{N-1}(\widetilde D_{u,d}-u^jI)}
{(u;u)_N}.
$$

Expand its numerator into powers of $\widetilde D_{u,d}$. At $U=|u|$, the sum of absolute scalar coefficients is $(-1;U)_N$, and $|(u;u)_N|\geq(U;U)_N$. Thus (17) would give, for every $N$,

$$
\|S_dR_N(u)S_d^{-1}\|
\leq A e^{C\sqrt d}
\frac{(-1;U)_\infty}{(U;U)_\infty}.
$$

Summing at any $\rho<1$ contradicts (4).

Likewise, fix any $R>1$. A resolvent bound

$$
\sup_{|z|=R}
\|(zI-\widetilde D_{u,d})^{-1}\|
\leq A_R e^{C_R\sqrt d}
\tag{18}
$$

would imply the forbidden complete estimate. To see this, the scalar functional calculus is

$$
\mathcal R_\xi(u)=f_\xi(D_u),
\qquad
f_\xi(z)=\frac{(\xi;u)_\infty}{(\xi z;u)_\infty}.
$$

For any $0<\rho<\rho'<R^{-1}$, this scalar function is uniformly bounded on $|z|=R$, $|\xi|\leq\rho'$. Cauchy's functional calculus on that $z$ circle, followed by Cauchy's coefficient estimate on $|\xi|=\rho'$, would turn (18) into $M_d(\rho,u)\leq A'e^{C_R\sqrt d}$. This contradicts (4). The conclusion concerns the supremum around the resolvent circle, not every individual resolvent point.

## All-shape tail base one is impossible

Character orthogonality turns the diagonal obstruction into a normalized character consequence. The regular character identity is

$$
\sum_{\mu\vdash d}f^\mu\chi^\mu(\nu)
=d!\,\mathbf1_{\nu=(1^d)}.
$$

Since $\mathsf K_\mu$ is diagonal in the power-sum basis and $J$ commutes with it, this gives the exact identity

$$
\boxed{
r_{d,N}(u)
=\frac1{d!}\sum_{\mu\vdash d}
f^\mu[\xi^N]X_\mu(\xi;0,u).
}
\tag{19}
$$

Suppose, at a fixed nonreal $u$ and a positive grand radius $\rho$, that one constant $A$ satisfied the all-shape estimate

$$
\sum_{N\geq0}\rho^N
|[\xi^N]X_\mu(\xi;0,u)|
\leq A\,p(d)f^\mu
\qquad(\mu\vdash d,\ d\geq1).
\tag{20}
$$

Use (19), the triangle inequality, and $\sum_{\mu\vdash d}(f^\mu)^2=d!$. They imply

$$
\sum_{N\geq0}\rho^N|r_{d,N}(u)|
\leq A\,p(d).
\tag{21}
$$

For each fixed $N$, the elementary partition bound $p(d)\leq\exp(\pi\sqrt{2d/3})$ would then give

$$
\limsup_{d\to\infty}
\frac{\log|r_{d,N}(u)|}{\sqrt d}
\leq\pi\sqrt{2/3}.
$$

Choosing a fixed integer $N>\pi\sqrt{2/3}/\kappa(u)$ contradicts (3). Thus (20) is false. In particular, the real-Hall all-shape theorem with tail base one cannot extend to a nonreal Hall parameter. A joint Hall Taylor coefficient bound with that same base on any positive Hall disk would imply (20) at a nonreal point of the disk, so it is also excluded.

This argument does not exclude a character bound with $B^{d-\mu_1}$ for $B>1$: in (19), that factor remains inside the sum over character shapes and can contribute exponentially in $d$.

## Scope

The [real attenuator theorem](ward-hall-real-attenuator-contraction.md) remains valid: when $u$ is real, $\kappa(u)=0$ and there is no ray satisfying (10). The present obstruction also leaves intact the degree-$d$ estimate $\|S_uD_uS_u^{-1}\|\leq\exp(O_u(\sqrt d))$ for a single zero mode. It is the proposed uniformity over all powers or all grand coefficients that fails.

The regular-character contraction excludes the all-shape normalized estimate with tail base one. A character-tail bound with $B>1$ allows an additional factor $B^{d-\mu_1}$ and contracts signed matrix entries with a specified character before estimation. The present argument does not control that factor or identify a counterfamily to such a bound. No disproof of the entropy proposition follows from this note.
