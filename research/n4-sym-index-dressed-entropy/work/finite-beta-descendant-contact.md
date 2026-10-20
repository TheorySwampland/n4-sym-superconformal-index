# A nonvanishing descendant contact

Date: 2026-10-20. The nearest scalar descendant pole, at the ratio $tp$, gives a nonzero first-order residue operator even after the complete physical regular source is retained. An exact two-particle test evaluates its center integral in modified Bessel functions. Along the physical field ray, this contact has a larger one-body exponential than two unshifted particles. Consequently a universal local cancellation or a one-body suppression estimate cannot dispose of these contact components. This is not a contribution estimate for the full rank-$N$ index. These new deductions await independent review.

The starting pair kernel and its one-period transport are those of [finite-beta-monodromy.md](finite-beta-monodromy.md). The calculation identifies a specific obstruction in the contact decomposition of [finite-beta-contact-local-cycle.md](finite-beta-contact-local-cycle.md). It does not replace the scalar string identities in [scalar-chain-continuation.md](scalar-chain-continuation.md).

## Parameter and convention

Put

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\zeta=e^{2\pi i/5},\qquad
p=e^{-\beta-i\pi/5},\qquad
t=\zeta e^{-\delta},\qquad
v=p\zeta^2e^{\delta/2},\qquad tv^2=p^2.
\tag{1}
$$

The quantitative statements below use $0\le\delta\le0.01$. The limit $\delta=0$ is harmless for the individual two-particle germs considered here; no claim is made about the complete rank-$N$ integral at that boundary.

Write $\Gamma(x)=\Gamma_e(x;p,p)$, $\theta(x)=\theta(x;p)$ and $K=(p;p)_\infty$. The full unordered-pair kernel is

$$
W(x)=\frac{\Gamma(tx)\Gamma(t/x)\Gamma(vx)^2\Gamma(v/x)^2}
{\Gamma(x)\Gamma(1/x)}.
\tag{2}
$$

It includes the Haar numerator, the scalar denominator and the complete regular source. Removing the first regular mode gives the conditional pair factor

$$
\widetilde W(x)=e^{-g_1(x+x^{-1})}W(x),\qquad
g_1=(1-t)\frac{2(v-p)+p^2-v^2}{(1-p)^2}.
\tag{3}
$$

Fugacity-only diagonal factors may be retained as an overall factor; they are nonzero and do not affect the local identities. Residues below use $dx/x$, without a factor $2\pi i$. Thus, with $x=se^q$, the logarithmic coordinate satisfies $dx/x=dq$ and the residue is the coefficient of $q^{-1}$.

## Exact descendant operator

The elliptic functional equation and balancing give

$$
W(px)=R(x)W(x),\qquad
R(x)=-x\frac{\theta(tx)\theta(vx)^2}
{\theta(t/x)\theta(v/x)^2}.
\tag{4}
$$

Define the holomorphic germs

$$
H(q)=qW(te^q),\qquad B(q)=qR(te^q).
\tag{5}
$$

Their values at zero are

$$
H(0)=r_t
=\frac{\Gamma(t^2)\Gamma(v/t)^2}
{K^2\Gamma(t^{-1})\Gamma(t)\Gamma(v)^2},
\tag{6}
$$
$$
B(0)=b_t
=-\frac{t\,\theta(t^2)\theta(vt)^2}
{K^2\theta(v/t)^2}.
\tag{7}
$$

For (7), use $\theta(e^{-q})=K^2q+O(q^2)$. In the parameter interval of (1), every displayed numerator and denominator factor is finite and nonzero. Indeed the gamma poles are $p^{-k}$ and its zeros are $p^{k+2}$ for $k\ge0$. The arguments $v$ and $v/t$ have modulus between $|p|$ and one, whereas $t$ and $t^2$ have modulus between $e^{-0.02}$ and one. The argument $t^{-1}$ has modulus between one and $e^{0.01}<|p|^{-1}$. Their phases exclude the only candidate at one. The theta zeros are $p^k$, $k\in\mathbb Z$: for $t^2$ only the modulus-one candidate is possible, and for $vt$ or $v/t$ only the modulus-$|p|$ candidate is possible at $\delta=0$. Their respective phases $4\pi/5$, $\pi$, and $\pi/5$ exclude those candidates. Compactness therefore gives a uniform nonzero lower bound for $|A_2|$, and a common neighborhood on which the germs and their derivatives are bounded.

Set

$$
s=tp,\qquad A_2=r_tb_t\ne0,\qquad
A_1=(HB)'(0),\qquad \ell=\frac{A_1}{A_2}.
\tag{8}
$$

Equation (4) is the exact germ identity

$$
W(se^q)=\frac{H(q)B(q)}{q^2}
=\frac{A_2}{q^2}+\frac{A_1}{q}+O(1).
\tag{9}
$$

For an arbitrary holomorphic test factor $\Psi$, this proves

$$
\boxed{
\operatorname{Res}_{x=s}W(x)\Psi(x)\frac{dx}{x}
=A_2\left[(x\partial_x)\Psi(x)+\ell\Psi(x)\right]_{x=s}.}
\tag{10}
$$

For an actual marked pair $z_i=xz_j$, $\Psi$ contains the first-mode subtraction in (3), the one-body fields of both particles, every interaction with every spectator, and the untouched spectator density. The derivative in (10) acts on all dependence on $z_i$. No spectator source has been frozen or omitted. The formula applies when the other coordinates are generic and the chosen local neighborhood contains no second divisor; intersecting contact divisors require the corresponding grouped residue.

There is a simple way to identify the cancellation that does occur. Balancing implies

$$
E(x)=\frac{\Gamma(x)\Gamma(v^2x)}{\Gamma(vx)^2},\qquad
W(x)=\frac{E(tx)}{E(x)}.
\tag{11}
$$

Thus the spectator interaction of a scalar contact pair is $W(x)W(tx)=E(t^2x)/E(x)$, with the intermediate divisors canceled. In contrast, the descendant contact has

$$
\boxed{W(x)W(tpx)=R(tx)\frac{E(t^2x)}{E(x)}.}
\tag{12}
$$

The extra theta multiplier remains. Formula (12) is an exact complete-source identity; the conditional kernel has in addition the nonvanishing entire multiplier from (3). Scalar telescoping therefore does not remove the descendant operator (10).

## Exact center integral

The absence of a universal cancellation can be established without making assumptions about a remaining signed core. Consider the following two-particle test with a large external field $L$:

$$
\mathcal T_L
=\oint_{|z|=1}\frac{dz}{2\pi iz}
\operatorname{Res}_{x=s}
\left[
W(x)e^{-g_1(x+x^{-1})}
e^{L[(1+x)z+(1+x^{-1})z^{-1}]}
\frac{dx}{x}
\right].
\tag{13}
$$

This test retains the full conditional pair source. It is deliberately a two-particle residue test, not the remaining rank-$N-2$ integral. The field may later be set to $L=Nc$ to test a proposed cost of order $N$ per contact.

Choose the square root with $\sqrt{s}=e^{-(\beta+\delta)/2+i\pi/10}$ and define

$$
\lambda_s=\sqrt{s}+\frac1{\sqrt{s}}
=2\cosh\frac{\beta+\delta-i\pi/5}{2},\qquad
\lambda'_s=\frac12\left(\sqrt{s}-\frac1{\sqrt{s}}\right).
\tag{14}
$$

The prime is the logarithmic derivative at $x=s$, rather than the derivative with respect to $s$. Laurent expansion of the entire exponential gives the exact identity

$$
\oint_{|z|=1}
e^{L[(1+x)z+(1+x^{-1})z^{-1}]}\frac{dz}{2\pi iz}
=I_0\left(2L\sqrt{(1+x)(1+x^{-1})}\right).
\tag{15}
$$

The right side is independent of the choice of square root because $I_0$ is even. Interchanging the compact center integral with the local residue is legitimate. Applying (10), using $I_0'=I_1$, yields

$$
\boxed{
\begin{aligned}
\mathcal T_L=e^{-g_1(s+s^{-1})}\bigl\{&
[A_1-A_2g_1(s-s^{-1})]I_0(2L\lambda_s)\\
&+2L A_2\lambda'_s I_1(2L\lambda_s)
\bigr\}.
\end{aligned}}
\tag{16}
$$

In particular, the derivative of the first-mode subtraction is retained. Neither balancing nor the higher-mode source annihilates (16).

## Uniform field asymptotic

Let

$$
c_y(\delta)=\sqrt{y}\,\sqrt{g_1(\delta)},\qquad
0.6\le y\le6.6,
\tag{17}
$$

where the square root has positive real part. On $0\le\delta\le0.01$, the products $c_y\lambda_s$ stay in a compact angular sector of the open right half-plane, and $A_2\lambda'_s$ is bounded away from zero. The usual one-dimensional Laplace expansion of the integral representation of $I_0$ and $I_1$ gives, uniformly in these parameters,

$$
I_\nu(z)=\frac{e^z}{\sqrt{2\pi z}}[1+O(|z|^{-1})],
\qquad \nu=0,1,\quad z=2Nc_y\lambda_s.
\tag{18}
$$

This is the sectorial expansion [DLMF 10.40.1](https://dlmf.nist.gov/10.40.E1). For completeness, it also follows by splitting the angular integral into a fixed neighborhood of its nondegenerate saddle at zero and its complement. In that neighborhood, rotate the local coordinate by $-\arg(z)/2$ and apply the Gaussian expansion of $\cos\theta$ and $\cos(\nu\theta)$; the endpoint connectors and the complementary arc are exponentially smaller uniformly in a fixed right-half-plane sector. The nonzero Gaussian coefficient is the one displayed in (18).

The $I_1$ term in (16) is larger by a factor of order $N$ than its other term. Hence

$$
\boxed{
\mathcal T_{Nc_y}
=\frac{e^{-g_1(s+s^{-1})}A_2\lambda'_s\sqrt{Nc_y}}
{\sqrt{\pi\lambda_s}}
e^{2Nc_y\lambda_s}[1+O(N^{-1})],}
\tag{19}
$$

uniformly on (17) and the regulator interval. The leading coefficient is nonzero, so the contact test is eventually nonzero throughout this compact parameter set. In particular,

$$
\log|\mathcal T_{Nc_y}|
=2N\operatorname{Re}(c_y\lambda_s)+\frac12\log N+O(1).
\tag{20}
$$

At $\delta=0$ the relevant constants are

$$
\sqrt{g_1}=1.8885276822554443+0.3747010257295784i,
$$
$$
\lambda_s=2.0607118322789350-0.2575896602463417i,
\tag{21}
$$

and

$$
2\left[\operatorname{Re}(\sqrt{g_1}\lambda_s)
-2\operatorname{Re}\sqrt{g_1}\right]
=0.4223501716217125\ldots>0.
\tag{22}
$$

The sign is also transparent from

$$
\begin{aligned}
\operatorname{Re}(c\lambda_s)-2\operatorname{Re}c
={}&2\operatorname{Re}c\left[
\cosh\frac{\beta+\delta}{2}\cos\frac\pi{10}-1\right]\\
&+2\operatorname{Im}c\sinh\frac{\beta+\delta}{2}\sin\frac\pi{10}.
\end{aligned}
\tag{23}
$$

Both terms are positive on the physical field ray. The bracket is already $0.0303559161\ldots$ at zero regulator.

An Arb interval calculation over the whole interval $0\le\delta\le0.01$ proves the convenient uniform bounds

$$
\left|\arg(\sqrt{g_1}\lambda_s)\right|<0.1,
\qquad
2[\operatorname{Re}(c_y\lambda_s)-2\operatorname{Re}c_y]
>0.39\sqrt y.
\tag{24}
$$

The standalone [Arb certificate](finite-beta-descendant-contact-certificate.py) runs with `uv run work/finite-beta-descendant-contact-certificate.py` from the unit root. Its interval calculation is reproduced below:

```python
from flint import acb, arb, ctx

ctx.dps = 80
pi = arb.pi()
beta = pi / arb(15).sqrt()
delta = arb("0.005", "0.005")
zeta = acb(0, 2 * pi / 5).exp()
p = (-beta - acb(0, pi / 5)).exp()
t = zeta * (-delta).exp()
v = p * zeta**2 * (delta / 2).exp()
g1 = (1 - t) * (2 * (v - p) + p**2 - v**2) / (1 - p)**2
c = g1.sqrt()
lam = 2 * acb((beta + delta) / 2, -pi / 10).cosh()
gain = 2 * (c.real * (lam.real - 2) - c.imag * lam.imag)
assert c.real > arb("1.87")
assert c.imag > arb("0.32")
assert abs((c * lam).arg()) < arb("0.1")
assert gain > arb("0.39")
print(gain.lower(), gain.upper())
```

The outward-rounded gain enclosure is contained in $(0.3964,0.4647)$. At the regulator $\delta_N=\beta/N^2$, (24) applies once $N\ge10$.

## Contact consequence

Two unshifted particles have one-body real action at most $4N\operatorname{Re}c_y$ on their unit circles. Equations (20) and (24) show that the descendant residue test exceeds that one-body exponential by at least $0.39\sqrt y\,N+O(\log N)$. Thus the descendant cannot be assigned a negative cost of order $N$ using the external field alone. Its complete regular pair factor does not cancel this enhancement: it remains explicitly in the nonzero coefficient of (19).

This establishes only a local obstruction. In the full rank-$N$ problem, the residue has $N-2$ spectators, and their fused interactions and their derivative in (10) can change the real action by order $N$ per contact. Their signed integral can also cancel against other contact packets or the complementary contour. None of those effects is bounded by the two-particle test. A fixed contact packet likewise does not by itself establish an order-$N^2$ pressure.

For the coupled contact cycle, shrinking the angular contact volume therefore cannot justify discarding the $tp$ component: its derivative and pole factors can leave precisely a residue such as (10), and that residue is not universally zero or locally field-suppressed. A successful contact estimate must retain the full fused spectator action or control cancellation in a grouped contact sum. The present calculation rules out the simpler local shortcut and leaves those global estimates open.
