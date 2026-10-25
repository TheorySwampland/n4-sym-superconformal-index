# Complete clock insertion and its powered-nome collapse

Date: 2026-10-25. For $n$ equally spaced real spectators, the actual full physical insertion trace collapses exactly to a rank-two pair integral with all nomes and scalar fugacities raised to the $n$th power. Its asymptotic is

$$
R_n^{\mathrm{clock}}
=\frac{2}{(p^n;p^n)_\infty}+O_\theta(e^{-n\theta}).
$$

For $3\nmid n$, this is the complete $3n$-root, fifty-color Bethe trace; it reduces to three effective half-period roots. For $3\mid n$, the Bethe fiber is identically constant, but the same formula gives the canonical physical continuation and the same asymptotic. Thus an actual all-rank insertion has a controlled bounded trace on both regular and vertical-fiber subsequences. This does not give the full index pressure, because the remaining spectator integral samples configurations beyond this clock profile.

The entry was reread in full. The new analytic derivation awaits separate review. The finite bounds below were evaluated with Arb using the physical source and exact nome phase.

## Physical multiplication identity

Let

$$
w_j=\frac jn,\qquad j=0,\ldots,n-1,
\qquad
R_n^{\mathrm{clock}}=\int_0^1\prod_{j=0}^{n-1}W(z-w_j)\,dz.
\tag{1}
$$

This is the zero-charge insertion of [the all-rank physical fiber trace](one-nome-all-rank-fiber-trace-39.md), evaluated at a specific spectator divisor. No spectator integral or index normalization is included in (1).

The infinite-product definition of elliptic gamma gives the exact roots-of-unity multiplication formula

$$
\prod_{j=0}^{n-1}\Gamma_e(u+j/n;\omega,50\omega)
=\Gamma_e(nu;n\omega,50n\omega).
\tag{2}
$$

Indeed, each product over $j$ replaces $1-xe^{2\pi ij/n}$ by $1-x^n$ in both numerator and denominator. The same identity holds with $-j/n$, which only permutes the roots of unity.

Write $\Omega=n\omega$, $\Delta_n=n\Delta$, and let $W^{[n]}$ be the original physical pair weight with parameters $(\Omega,50\Omega,\Delta_n)$. Equivalently its multiplicative parameters are $(p^n,q^n,\xi^n)$, and the exact balancing relation $(\xi^n)^3=p^nq^n$ remains valid. Applying (2) to every gamma factor gives

$$
\boxed{
\prod_{j=0}^{n-1}W(z-j/n)=W^{[n]}(nz),
\qquad
R_n^{\mathrm{clock}}=\int_0^1W^{[n]}(v)\,dv.
}
\tag{3}
$$

The last equality uses the period-one integrand over $n$ periods. Formula (3) is exact for every integer $n\ge1$, including multiples of three. The phase $\xi^n=i^ne^{-n\theta}$ is retained; it is not replaced by a positive scalar fugacity.

## Compression of the actual Bethe trace

Set $a=1/3$. The signs in the reduced own-coordinate operator cancel:

$$
\chi_n(z)=(-1)^n\prod_{j=0}^{n-1}S(z-j/n)
=\left[
\frac{\theta_0(nz+na;n\omega)}
{\theta_0(nz-na;n\omega)}
\right]^3.
\tag{4}
$$

The same roots-of-unity product proves (4). If $n\equiv1\pmod3$, its effective operator is $-S_\Omega(v)$ with $v=nz$. If $n\equiv2\pmod3$, it is $[-S_\Omega(v)]^{-1}$. In both cases the equation $\chi_n=1$ has three effective roots

$$
v\in\left\{\frac12,\frac\Omega2,\frac{1+\Omega}2\right\}
\quad\text{on }E_\Omega=\mathbb C/(\mathbb Z+\Omega\mathbb Z).
\tag{5}
$$

The map $E_\omega\to E_\Omega$, $z\mapsto nz$, has degree $n$. Thus each root in (5) has $n$ preimages, giving exactly the $3n$ physical roots. The full fifty-color numerator also descends:

$$
\sum_{m=0}^{49}\prod_jW(z-m\omega-j/n)
=\sum_{m=0}^{49}W^{[n]}(v-m\Omega).
\tag{6}
$$

The logarithmic derivative in the original root trace is $n$ times the effective derivative. Its factor $1/n$ cancels the $n$ preimages of each root. Therefore, with

$$
h_{\mathrm{eff}}(v)=\frac1{2\pi i}\partial_v\log\chi_{\mathrm{eff}}(v),
$$

the complete physical trace is exactly

$$
\boxed{
R_n^{\mathrm{clock}}
=\sum_{v\text{ in }(5)}
\frac{\displaystyle\sum_{m=0}^{49}W^{[n]}(v-m\Omega)}
{h_{\mathrm{eff}}(v)},\qquad 3\nmid n.
}
\tag{7}
$$

The effective derivative includes its sign change between the two residue classes of $n$. All root incidences and all fifty colors in (7) come from the physical annulus theorem. This is a complete trace compression, not selection of one coherent cap.

If $3\mid n$, then $na$ is an integer and (4) is identically one. The original spectator divisor contains exact three-strings, so the finite root prescription cannot be substituted term by term. Nevertheless, the original marginal (1) is holomorphic in the real spectator neighborhood, and (3) evaluates it. Hence (3) is the unique limit of the complete regular root trace as the spectators approach this vertical-fiber configuration. It does not assign a reciprocal Jacobian to the constant fiber.

## Exact pure-vector reference

Put $P_n=|p|^n=e^{-n\theta/17}$, $Q_n=P_n^{50}$, and $r_n=|\xi|^n=e^{-n\theta}$. In the multiplicative variable $x=e^{2\pi iv}$, the exact physical product reads

$$
W^{[n]}(x)=V_n(x)\,B_n(x),\qquad
V_n(x)=(x;p^n)_\infty(x^{-1};p^n)_\infty,
\tag{8}
$$

where

$$
B_n(x)=
\prod_{b\ge1}(1-q^{nb}x)(1-q^{nb}/x)
\prod_{a,b\ge0}
\left[
\frac{(1-\xi^{2n}p^{na}q^{nb}x)(1-\xi^{2n}p^{na}q^{nb}/x)}
{(1-\xi^np^{na}q^{nb}x)(1-\xi^np^{na}q^{nb}/x)}
\right]^3.
\tag{9}
$$

This is [the physical continued product](one-nome-gww-full-bath-31.md) at powered parameters. Its vector zeros remain in $V_n$.

The Jacobi triple product evaluates the reference integral exactly:

$$
\boxed{\int_0^1V_n(e^{2\pi iv})\,dv
=\frac2{(p^n;p^n)_\infty}.}
\tag{10}
$$

For example, multiply the standard Laurent expansion of
$(x;p^n)_\infty(p^n/x;p^n)_\infty$ by $1-x^{-1}$. Its two constant-term contributions are both $1/(p^n;p^n)_\infty$.

## Uniform physical source bound

On $|x|=1$, the logarithm defined by the convergent products in (9) satisfies

$$
|\log B_n(x)|\le\varepsilon_n,
$$
$$
\boxed{
\varepsilon_n=
\frac{2Q_n}{(1-Q_n)^2}
+\frac{6(r_n+r_n^2)}{(1-r_n)(1-P_n)(1-Q_n)}.
}
\tag{11}
$$

For the $q$-vector product, use
$\sum_{b\ge1}Q_n^b/(1-Q_n^b)\le Q_n/(1-Q_n)^2$.
For each chiral factor, use $|\log(1-z)|\le|z|/(1-|z|)$, bound its denominator by $1-r_n$, and sum the two geometric nome series. This retains both the $\xi^n$ and $\xi^{2n}$ factors.

Since the Haar pair $H(x)=(1-x)(1-x^{-1})$ is nonnegative on the unit circle and has integral two,

$$
\int_0^1|V_n(e^{2\pi iv})|\,dv
\le2\exp\!\left[\frac{2P_n}{(1-P_n)^2}\right].
\tag{12}
$$

Combining (3), (8), and (10)--(12) proves the explicit bound

$$
\boxed{
\left|R_n^{\mathrm{clock}}-\frac2{(p^n;p^n)_\infty}\right|
\le
2\exp\!\left[\frac{2P_n}{(1-P_n)^2}\right]
\bigl(e^{\varepsilon_n}-1\bigr).
}
\tag{13}
$$

At fixed $\theta>0$, its right side is $O_\theta(e^{-n\theta})$. Thus

$$
\boxed{
R_n^{\mathrm{clock}}
=\frac2{(p^n;p^n)_\infty}+O_\theta(e^{-n\theta})
=2+O_\theta(e^{-n\theta/17}).
}
\tag{14}
$$

In particular, the insertion is eventually nonzero and

$$
\lim_{n\to\infty}\frac1n\log|R_n^{\mathrm{clock}}|=0
\tag{15}
$$

through all integers, including the constant-Bethe-fiber subsequence. No individual root/color contribution is bounded by (13); the bound is for their complete physical trace or its canonical continuation.

## Finite enclosure

The [Arb calculation](one-nome-clock-insertion-collapse-39.py) and its [saved output](one-nome-clock-insertion-collapse-39.json) enclose (13) at 256-bit precision for the actual complex nome

$$
p=\exp\!\left(-\frac\theta{17}-\frac{5\pi i}{102}\right).
$$

The reference Pochhammer product is truncated after $M$ factors. Its omitted logarithm is bounded by

$$
\frac{P_n^{M+1}}{(1-P_n)(1-P_n^{M+1})},
\tag{16}
$$

which is included in the complex ball before adding the absolute physical-source error (13). No numerical Bethe-root matching or gamma quadrature is used.

| $\theta$ | $n$ | Upper bound in (13), rounded upward |
| --- | --- | --- |
| $1.3$ | $17$ | $1.167\times10^{-8}$ |
| $1.3$ | $32$ | $1.387\times10^{-17}$ |
| $1.3$ | $48$ | $1.033\times10^{-26}$ |
| $1.3$ | $96$ | $7.588\times10^{-54}$ |
| $2$ | $17$ | $3.417\times10^{-14}$ |
| $2$ | $32$ | $2.069\times10^{-27}$ |
| $2$ | $48$ | $2.464\times10^{-41}$ |
| $2$ | $96$ | $4.951\times10^{-83}$ |

All twelve saved physical-insertion balls exclude zero, including $n=48,96$ where the unregularized Bethe fiber is identically one. The script was run with

```sh
uv run --with python-flint==0.9.0 python research/n4-sym-index-dressed-entropy/work/one-nome-clock-insertion-collapse-39.py
```

## Scope for large rank

Equations (7) and (14) expose a concrete cancellation mechanism in a complete high-rank physical root trace: roots-of-unity multiplication compresses the spectator product, the covering multiplicity cancels the derivative factor, and the resulting powered source contracts exponentially. This mechanism survives a subsequence on which the original finite-fiber Bethe description breaks down completely.

The clock spectator profiles for successive $n$ are different configurations. They cannot be inserted into the rank identity as though the whole spectator measure were supported on one profile. A full-index conclusion still needs control of the insertion over that measure, or a uniform neighborhood that captures its relevant contribution with signed cancellation controlled. The present result supplies an exact regular and singular benchmark for that next all-rank problem.
