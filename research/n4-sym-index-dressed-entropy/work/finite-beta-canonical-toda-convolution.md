# Canonical Toda convolution and the fugacity scale

Date: 2026-10-20. Restoring the vacuum factor in the general scalar Toda equation removes its rational fugacity coefficient. Rank extraction then gives an exact bilinear convolution over all rank splits. In the vacuum-normalized canonical function, the convolution weights are Gaussian binomial coefficients at $q^{-1}$. This supplies a closed triangular differential system, but not the ordinary Toda relation between three neighboring canonical ranks.

The source equation is [root-recurrence.md](root-recurrence.md), and the finite-regulator normalization is [finite-beta-scalar-toda.md](finite-beta-scalar-toda.md). The derivation below is algebraic and does not assume a zero-free source region. It also identifies the simultaneous small-fugacity and large-source regime needed by canonical asymptotics. A separate spectral argument in [finite-beta-grand-zero-scale.md](finite-beta-grand-zero-scale.md) proves the corresponding exponential scale of the nearest grand determinant zero.

## Vacuum removal

For $0<|q|<1$, define

$$
d=1-q,\qquad
\mathcal L_w=w\partial_w^2+\partial_w,
\qquad
V_q(s)=(-s;q)_\infty,
$$

$$
\Xi_q(s,w)
=\sum_{n\ge0}a_n(w;q)s^n,
\qquad
a_n=q^{n(n-1)/2}\mathcal H_n^0(w;q),
\qquad
B_q=\Xi_q/V_q.
\tag{1}
$$

The known equation is

$$
d^2\mathcal L_w\log B_q+q
=\frac{s+q}{s+1}
\frac{B_q(sq,w)B_q(s/q,w)}{B_q(s,w)^2}.
\tag{2}
$$

Since

$$
\frac{V_q(sq)V_q(s/q)}{V_q(s)^2}
=\frac{1+s/q}{1+s},
\tag{3}
$$

the rational factor cancels exactly after restoring $\Xi_q$. Multiplication by $\Xi_q^2$ gives the identity

$$
\boxed{
d^2\left[
\Xi_q\,\partial_w\Xi_q
+w\left(\Xi_q\,\partial_w^2\Xi_q-(\partial_w\Xi_q)^2\right)
\right]
=q\left[\Xi_q(sq,w)\Xi_q(s/q,w)-\Xi_q(s,w)^2\right].
}
\tag{4}
$$

Equation (4) is valid through zeros. It is first an analytic identity near $s=0$, and coefficient extraction only uses that local identity.

## Rank extraction

Introduce the symmetric bilinear differential expression

$$
\mathfrak B_w(f,g)
=\frac12(fg'+gf')
+\frac w2(fg''+gf''-2f'g'),
\tag{5}
$$

so that $\mathfrak B_w(1,f)=\mathcal L_wf/2$. Put

$$
\lambda_m(q)
=\frac{q(q^m+q^{-m}-2)}{(1-q)^2},
\qquad m\in\mathbb Z.
\tag{6}
$$

Symmetrizing the coefficient of $s^n$ in (4) gives

$$
\sum_{k=0}^n
\left[
\mathfrak B_w(a_k,a_{n-k})
-\frac{\lambda_{2k-n}}2a_ka_{n-k}
\right]=0.
\tag{7}
$$

The full split sum is essential: multiplication of grand generating functions becomes convolution in canonical rank.

For the normalized canonical function

$$
F_n(w;q)=(q;q)_n\mathcal H_n^0(w;q),
\qquad F_0=1,
\tag{8}
$$

the scalar factors in each summand satisfy

$$
\frac{
q^{k(k-1)/2}(q;q)_k^{-1}
q^{(n-k)(n-k-1)/2}(q;q)_{n-k}^{-1}
}{
q^{n(n-1)/2}(q;q)_n^{-1}
}
=q^{-k(n-k)}{n\brack k}_q
={n\brack k}_{q^{-1}}.
\tag{9}
$$

Consequently the exact canonical equation is

$$
\boxed{
\sum_{k=0}^n{n\brack k}_{q^{-1}}
\left[
\mathfrak B_w(F_k,F_{n-k})
-\frac{\lambda_{2k-n}}2F_kF_{n-k}
\right]=0.
}
\tag{10}
$$

Isolating the two endpoint terms yields a finite triangular system:

$$
\boxed{
(\mathcal L_w-\lambda_n)F_n
=\sum_{k=1}^{n-1}{n\brack k}_{q^{-1}}
\left[
\frac{\lambda_{2k-n}}2F_kF_{n-k}
-\mathfrak B_w(F_k,F_{n-k})
\right],
\qquad F_n(0;q)=1.
}
\tag{11}
$$

At each rank, the right side uses only lower ranks. If it is denoted by $R_n(w)=\sum_{j\ge0}R_{n,j}w^j$, the regular solution has

$$
F_{n,0}=1,\qquad
F_{n,j+1}
=\frac{\lambda_nF_{n,j}+R_{n,j}}{(j+1)^2}.
\tag{12}
$$

Thus this equation is a closed differential construction of every finite canonical rank. It is an alternative to the logarithmic grand-coefficient recurrence used by the certified computation, not an additional asymptotic theorem.

Every function in a given instance of (10) or (11) has the same $q$ and the same source $w$. In particular, applying it at the benchmark $q=q_N$, $w=N^2W$ involves $F_k(N^2W;q_N)$. It does not relate the physical diagonal sequence $F_k(k^2W;q_k)$ at three neighboring values of $k$.

## Neighboring-rank distinction

The ordinary Toeplitz Toda equation must not be substituted for (10). For example, an identity of the familiar normalized form

$$
\mathcal L_w\log F_1
\stackrel{?}{=}\frac{F_2F_0}{F_1^2}
\tag{13}
$$

already fails at first source order when $q\ne0$. Indeed,

$$
F_1=I_0(2\sqrt w)=1+w+\frac{w^2}{4}+O(w^3),
\qquad
F_2=1+(1+q)w+O(w^2),
$$

so that

$$
\mathcal L_w\log F_1=1-w+O(w^2),
\qquad
\frac{F_2}{F_1^2}=1+(q-1)w+O(w^2).
\tag{14}
$$

The grand identity therefore supplies the full convolution (10), rather than a Turán relation for the principal canonical minors. This calculation does not rule out a different integrable closure with additional auxiliary functions or deformation variables. It rules out importing the ordinary neighboring-rank relation without such an additional derivation.

## Root consistency

The already established exact-root collapse

$$
F_{5M+r}(w;\zeta)=F_r(w;\zeta),
\qquad 0\le r\le4,
\tag{15}
$$

from [finite-beta-conditional-gap.md](finite-beta-conditional-gap.md) is also transparent in (10). For $Q=\zeta^{-1}$, grouping five factors in the finite $Q$-binomial product gives

$$
{5M+r\brack 5j+t}_{Q}
=\binom Mj{r\brack t}_{Q},
\qquad 0\le t\le4,
\tag{16}
$$

where the right side vanishes for $t>r$. In fact,

$$
\prod_{\ell=0}^{5M+r-1}(1+Q^\ell z)
=(1+z^5)^M\prod_{\ell=0}^{r-1}(1+Q^\ell z),
$$

and comparison of coefficients proves (16), including the $Q^{k(k-1)/2}$ factors. Also $\lambda_{m+5}(\zeta)=\lambda_m(\zeta)$. Substitution of the periodic family $F_{5M+r}=F_r$ into (10) reduces it to $2^M$ times the rank-$r$ equation. The initial values and triangular uniqueness in (12) give (15). At $r=0$, the rank-zero equation is identically zero, and the result is $F_{5M}=1$.

This is a consistency derivation of an existing result. It also emphasizes why replacing $q_N$ by $\zeta$ inside the canonical equation before controlling the simultaneous source limit discards the desired effect. The root derivative results in [finite-beta-conditional-jet.md](finite-beta-conditional-jet.md) and [finite-beta-growing-jet.md](finite-beta-growing-jet.md) quantify that nonuniformity more strongly.

## Canonical fugacity scale

Let the reference rank be $N$, retain $q_N=\zeta e^{-\beta/N^2}$, and put $w=N^2W=N^2c^2$. If ranks $n=xN$ contribute on a quadratic exponential scale, their grand weight is

$$
s^na_n(N^2W;q_N).
$$

To make the fugacity term compete on the same $N^2$ scale, the natural chemical-potential coordinate is

$$
s=e^{-N\sigma}.
\tag{17}
$$

For example, a hypothetical asymptotic $a_{\lfloor xN\rfloor}=\exp[N^2 f(x,W)+o(N^2)]$ would give the exponent $N^2[f(x,W)-\sigma x]$. This is a scale identification, not a justified saddle approximation to the complex sum.

The corresponding exact Cauchy formula, for real $\sigma$, is

$$
a_N(N^2W;q_N)
=\frac{e^{N^2\sigma}}{2\pi}
\int_{-\pi}^{\pi}
\Xi_{q_N}(e^{-N\sigma+i\theta},N^2W)e^{-iN\theta}\,d\theta.
\tag{18}
$$

In the region $\operatorname{Re}\sigma\ge\sigma_0>0$, the vacuum normalization is harmless:

$$
|\log V_{q_N}(e^{-N\sigma})|
\le
\frac{e^{-N\operatorname{Re}\sigma}}
{(1-|q_N|)(1-e^{-N\operatorname{Re}\sigma})}
=O(N^2e^{-N\sigma_0}).
\tag{19}
$$

Thus $B_{q_N}$ and $\Xi_{q_N}$ have the same relative asymptotics on such exponentially small contours. This does not remove their zeros or control coefficient cancellation.

There is also an elementary exact trivial region. With $a=b=Nc$, $\operatorname{Re}c>0$, the Toeplitz symbol on the unit circle has norm at most $e^{2N\operatorname{Re}c}$. Hence

$$
\|D_{q_N}T(e^{Nc(z+z^{-1})})\|_1
\le\frac{e^{2N\operatorname{Re}c}}{1-|q_N|},
$$

$$
|\Xi_{q_N}(e^{-N\sigma},N^2c^2)-1|
\le
\exp\!\left[
\frac{e^{-N(\operatorname{Re}\sigma-2\operatorname{Re}c)}}
{1-|q_N|}
\right]-1.
\tag{20}
$$

The right side tends to zero if $\operatorname{Re}\sigma-2\operatorname{Re}c$ is bounded below by a positive constant. The complementary spectral estimate in [finite-beta-grand-zero-scale.md](finite-beta-grand-zero-scale.md) locates a zero at the exponential scale $e^{-2N\operatorname{Re}c}$, up to powers of $N$. Together these facts make an exponentially shrinking fugacity neighborhood an actual feature of the determinant.

At the exact root, the first grand source coefficient gives a direct warning about fixed-$s$ asymptotics:

$$
B_\zeta(s,w)
=1+\frac{s}{1-\zeta}\left[I_0(2\sqrt w)-1\right]+O(s^2).
\tag{21}
$$

On the simultaneous scale $w=N^2c^2$, $s=e^{-N\sigma}$, its displayed term has size proportional to

$$
N^{-1/2}e^{N(2\operatorname{Re}c-\operatorname{Re}\sigma)}
\tag{22}
$$

in a compact subsector $\operatorname{Re}c>0$. Equation (22) is a statement about this individual coefficient; it does not approximate the whole determinant when higher ranks compete. It shows that the distance in the source variable required to amplify the vanishing initial perturbation depends on $\log(1/|s|)$, precisely the parameter that grows with $N$ on a canonical contour.

Accordingly, a theorem with $s$ fixed while $w$ tends to infinity does not by itself cover (18). What is needed is control in the simultaneous regime $s=e^{-N\sigma}$, $w=N^2W$, including the phase around the full Cauchy contour and the radial regulator $q_N$. The compact-source root Fredholm continuation is consistent with this conclusion: its compactness hypothesis is lost when $w=N^2W$. The exact convolution preserves these distinctions, but supplies no uniform lower bound or zero-free canonical source domain on its own.
