# Uniform long-determinant growth at infinite modulus

Date: 2026-10-22. The actual canonical right determinant has a relative large-parameter estimate uniform as the modulus tends to infinity. The estimate keeps the reciprocal elliptic period and the shifted spectral square root exactly; neither is replaced inside a large exponential by its limiting approximation. It therefore covers the regime \(|h/m|\to\infty\) omitted by the earlier compact-slope match.

The weighted potential estimate is proved in [the reciprocal-potential note](complex-gap-infinite-modulus-reciprocal-potential.md). This note fixes the period branch and the canonical determinant factor, then combines the resulting growth with [short-period phase localization](complex-gap-infinite-modulus-phase.md) to exclude all higher-target escape to infinite modulus. The new deductions await independent review.

## Uniform statement

Let

$$
\mathcal D=\mathbb C\setminus
\bigl(( -\infty,0]\cup[1,\infty)\bigr),
\qquad n=\frac1m,\qquad \lambda=\frac hm.
\tag{1}
$$

The elliptic integral \(\mathsf K\) uses its **parameter** convention. For large \(m\in\mathcal D\), put

$$
\sigma=\operatorname{sgn}\operatorname{Im}m,
\qquad
\mu=-m,\qquad
\Log\mu=\Log m-i\sigma\pi,
\tag{2}
$$
$$
\boxed{
\ell(m)=2\mathsf K(1-n)-2i\sigma\mathsf K(n),
\qquad
p=\sqrt{\lambda+\frac14}.
}
\tag{3}
$$

The sign of \(p\) is chosen in the right sector. The square root of \(\mu\) uses (2), so

$$
\sqrt\mu=-i\sigma\sqrt m,
\qquad
\frac1{\sqrt\mu}=\frac{i\sigma}{\sqrt m}.
\tag{4}
$$

Let \(R(m,h)=D_{\rm r}(m,h)=-\Delta_m(h)\), with the canonical continuation used throughout the matching construction.

**Theorem.** There exist constants \(M,P,B>0\) such that

$$
\boxed{
R(m,h)=-\frac{e^{p\ell(m)}}{2\pi p\sqrt\mu}
\bigl(1+E(m,p)\bigr),
\qquad |E(m,p)|\le\frac B{|p|},
}
\tag{5}
$$

whenever

$$
m\in\mathcal D,\qquad |m|\ge M,
\qquad |p|\ge P,
\qquad |\arg p|\le\frac\pi8.
\tag{6}
$$

There is no upper bound on \(|p|\) in terms of \(|m|\) or \(\log|m|\). After increasing \(P\),

$$
\boxed{
|R(m,h)|\ge
\frac{e^{\operatorname{Re}(p\ell(m))}}
{4\pi |p|\sqrt{|m|}}.
}
\tag{7}
$$

## Reciprocal period and branch

The original right Liouville equation is

$$
-\phi_{tt}+V_m(t)\phi=h\phi,
\qquad 0\le t\le 2\mathsf K(m),
\tag{8}
$$
$$
V_m(t)=
\frac{1+2\operatorname{cn}(t\mid m)}
{4\operatorname{sn}(t\mid m)^2}-\frac m4.
\tag{9}
$$

The straight segment in (8) represents the same canonical determinant by the holomorphic Wronskian continuation established in [the original Bessel construction](complex-gap-uniform-bessel-growth.md#uniform-regularity-in-the-modulus).

The reciprocal elliptic-integral identity is

$$
\sqrt m\,\mathsf K(m)
=\mathsf K(n)+i\sigma\mathsf K(1-n).
\tag{10}
$$

It is the parameter version of [DLMF 19.7.3](https://dlmf.nist.gov/19.7.E3), whose sign is fixed by the half-plane. With

$$
v=-i\sigma\sqrt m\,t,
\qquad
t=\frac{v}{\sqrt\mu},
\tag{11}
$$

the image of the endpoint is exactly

$$
-2i\sigma\sqrt m\,\mathsf K(m)
=\ell(m).
\tag{12}
$$

The reciprocal Jacobi formulas and imaginary transformation give the transformed equation

$$
-\phi_{vv}+U_+(v;n)\phi=-\lambda\phi,
\tag{13}
$$
$$
\boxed{
U_\pm(v;n)=
\frac{1\pm2\operatorname{cn}(v\mid1-n)
\operatorname{dn}(v\mid1-n)}
{4\operatorname{sn}(v\mid1-n)^2}.
}
\tag{14}
$$

For example, when \(\sigma=1\), first use
\(\operatorname{sn}(t\mid m)=m^{-1/2}\operatorname{sn}(\sqrt m\,t\mid n)\) and
\(\operatorname{cn}(t\mid m)=\operatorname{dn}(\sqrt m\,t\mid n)\), then set \(\sqrt m\,t=iv\). The same potential results for \(\sigma=-1\), since the relevant quotients are even. The transformation conventions are [DLMF 22.17.2–22.17.4](https://dlmf.nist.gov/22.17) and [22.6(iv)](https://dlmf.nist.gov/22.6#iv).

Writing

$$
a(v)=\frac1{2\operatorname{sn}(v\mid1-n)}
$$

gives \(U_\pm=a^2\mp a'\). Reflection about the full endpoint interchanges the partners:

$$
U_+(\ell-v;n)=U_-(v;n).
\tag{15}
$$

Thus the two endpoint solutions can be propagated along equal half-rays from zero, with the plus potential at the left endpoint and the minus potential at the reflected right endpoint.

The logarithmic elliptic expansion implies, uniformly on both principal sides,

$$
\ell(m)=\Log(16\mu)
+O\!\left(\frac{\log|m|}{|m|}\right).
\tag{16}
$$

In particular \(\operatorname{Re}\ell\to+\infty\), \(\operatorname{Im}\ell\) stays bounded, and \(\arg\ell\to0\). Equation (16) is used for direction and size bounds only. Substituting it for \(\ell\) in the exponential of (5) would require an additional restriction on \(|p|\), which is not imposed here.

## Uniform potential bound

At the reciprocal collision,

$$
U_+(v;0)=\frac14+\frac3{4\sinh^2v},
\qquad
U_-(v;0)=\frac14-\frac1{4\sinh^2v}.
\tag{17}
$$

Subtracting the constant \(1/4\) in (13) gives the exact spectral parameter \(-p^2\), with \(p\) from (3). The normalized endpoint powers remain \(v^{3/2}\) and \(v^{1/2}\), the latter without a logarithm.

The [reciprocal-potential proof](complex-gap-infinite-modulus-reciprocal-potential.md) uses

$$
\alpha=\frac\pi{2\mathsf K(n)},\qquad
Z=\alpha\mathsf K(1-n),\qquad Q=e^{-2Z}
\tag{18}
$$

and the exact normally convergent paired expansion

$$
\begin{aligned}
\operatorname{ns}(v\mid1-n)
=\alpha\Bigg[\coth(\alpha v)
&+\sum_{j\ge1}(-1)^j\bigl\{
\coth(\alpha v-2jZ)\\
&\hspace{42mm}+\coth(\alpha v+2jZ)
\bigr\}\Bigg].
\end{aligned}
\tag{19}
$$

On the half-ray ending at \(\ell/2\), the image remainder and its derivative are \(O(|Q|^2e^{2\operatorname{Re}(\alpha v)})\). The midpoint has
\(\alpha\ell/2=Z-i\sigma\pi/2\), so its real part is \(\operatorname{Re}Z\). The integrated image remainder is consequently \(O(|Q|)=O(|n|)\).

After rotating \(v=e^{i\theta}x\), \(\theta=\arg\ell\), and subtracting the endpoint inverse-square term, the weighted remainder obeys

$$
\int_0^{|\ell|/2}
\chi_\nu(x)|q_{\nu,m}(x)|\,dx\le C,
\qquad \nu=1,0,
\tag{20}
$$

where \(\chi_1=1\) and \(\chi_0(x)=1+\log(1+1/x)\). The bound is independent of \(m\) and the interval length. The hyperbolic inverse-square remainder is integrable. The constant change \((\alpha^2-1)/4\) contributes only \(O(|n|\log(1/|n|))\); the image term contributes \(O(|n|)\). Thus the constant subtraction in (17) is retained exactly rather than absorbed into an approximate spectral root.

The length-independent modified-Bessel Volterra estimate from [the long-interval theorem](complex-gap-uniform-long-interval-growth.md#length-independent-bessel-estimate) applies to (20), because \(|\arg(pe^{i\theta})|\le\pi/4\) for sufficiently large \(|m|\). For unit-leading endpoint solutions \(F_+\sim v^{3/2}\), \(F_-\sim v^{1/2}\), it gives

$$
W_v\bigl(F_+(v),F_-(\ell-v)\bigr)
=-\frac2{\pi p}e^{p\ell}
\left(1+O(|p|^{-1})\right),
\tag{21}
$$

uniformly under (6). The reflected derivative supplies the minus sign. No compactness assumption on \(p\), \(\lambda\), or the previous index \(\nu(\nu+1)=\lambda\) enters this estimate.

## Canonical endpoint factor

In the original variable \(t\), the actual canonical scalar solutions have endpoint coefficients

$$
\phi_{\rm L}(t)\sim\frac{t^{3/2}}{2\sqrt2},
\qquad
\phi_{\rm R}(t)\sim
\frac{(2\mathsf K(m)-t)^{1/2}}{\sqrt2}.
\tag{22}
$$

The original determinant convention is

$$
R=W_t(\phi_{\rm L},\phi_{\rm R}).
\tag{23}
$$

Under \(t=cv\), where \(c=1/\sqrt\mu\), the product of the two endpoint factors is \(c^2/4\), and the Wronskian derivative contributes \(1/c\). Hence

$$
\boxed{
R(m,h)=\frac1{4\sqrt\mu}
W_v\bigl(F_+(v),F_-(\ell-v)\bigr).
}
\tag{24}
$$

All endpoint powers are continued with the same half-plane branch as (2). Equation (24) agrees with the original holomorphic determinant and its marked path; no resetting of a period or peripheral stem is involved. Inserting (21) proves (5).

## Target comparison in the localized sector

Either higher target requires

$$
hR(m,h)^2=-\frac1{4\pi^2}.
\tag{25}
$$

Since \(|h|=|m||\lambda|\), (7) gives

$$
\boxed{
|hR^2|\ge
\frac{|\lambda|}{16\pi^2|p|^2}
e^{2\operatorname{Re}(p\ell)}.
}
\tag{26}
$$

For large \(|p|\), the prefactor ratio \(|\lambda|/|p|^2\) is bounded below by a positive constant. In the sector (6), (16) gives

$$
\operatorname{Re}(p\ell)
\ge c|p|\log|m|.
\tag{27}
$$

Thus (26) contradicts (25) uniformly when \(|m|\) and \(|\lambda|\) are sufficiently large and the short target condition places the chosen root in that sector.

The [short-period phase theorem](complex-gap-infinite-modulus-phase.md) gives, for \(k^2=\lambda\),

$$
|\operatorname{Im}(2\mathsf K(1/m)k)|\le C_0
\tag{28}
$$

at every sufficiently large target, with \(C_0=\log4\). Since \(2\mathsf K(1/m)\to\pi\), changing the sign of \(k\) makes it lie in an arbitrarily small fixed right sector for large \(|k|\) and \(|m|\). The root

$$
p=k\sqrt{1+\frac1{4k^2}}
\tag{29}
$$

then also satisfies (6). Equation (29) is used only to place the root in its sector; the exact \(p\) remains in (5).

The long-determinant theorem therefore excludes the unbounded natural-scale regime. The earlier [compact-slope match](complex-gap-infinite-modulus-long-match.md) covers bounded \(\lambda\). More precisely, (26)–(29) supply fixed thresholds \(M_1,L_1\) excluding targets with \(|m|\ge M_1\) and \(|\lambda|\ge L_1\); the earlier theorem supplies \(M_2\) excluding \(|m|\ge M_2\), \(|\lambda|\le L_1\). Consequently

$$
\boxed{
\text{There is }M_\infty<\infty\text{ such that no higher target has}
\quad m\in\mathcal D,\quad |m|\ge M_\infty,
\quad h\in\mathbb C.
}
\tag{30}
$$

No spectral restriction remains in this collision exclusion.
