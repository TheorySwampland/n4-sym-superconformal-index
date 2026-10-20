# Uniform growth on the long collision interval

Date: 2026-10-20. The complementary determinant has a relative large-parameter asymptotic uniform as \(m\to0\):

$$
\boxed{
C_m(g^2)
=\frac{e^{gL_{\rm c}(m)}}{2\pi g}
\left(1+O(|g|^{-1})\right),
\qquad
L_{\rm c}(m)=2\mathsf K(1-m).
}
\tag{1}
$$

There exist \(\epsilon,G,A>0\) such that the relative error in (1) has modulus at most \(A/|g|\) whenever

$$
0<|m|<\epsilon,\qquad
|\arg m|<\pi,\qquad
|\arg g|\le\frac{\pi}{8},\qquad
|g|\ge G.
\tag{2}
$$

There is no upper bound on \(|g|\) in terms of \(\log(1/|m|)\). The proof keeps the physical length of each half interval and bounds a weighted \(L^1\) perturbation of the inverse-square Bessel equation. It does not enlarge the compact-\(g\) Gamma-function asymptotic by an uncontrolled parameter-dependent constant.

The exact elliptic partial-fraction representation and its hyperbolic comparison are inputs from [the collision wave construction](complex-gap-collision-wave-asymptotic.md#hyperbolic-comparison-on-the-long-interval). The canonical Wronskian normalization is established in [the uniform Bessel construction](complex-gap-uniform-bessel-growth.md#canonical-normalization). The uniform long-interval estimate below is new and awaits independent review. Its use in excluding simultaneous collision and large accessory parameter is given separately in [the joint collision argument](complex-gap-joint-collision-exclusion.md).

## Length-independent Bessel estimate

Let \(\nu\in\{0,1\}\), let \(R\ge1\), and consider

$$
f''-\left(k^2+\frac{\nu^2-1/4}{x^2}\right)f=q(x)f,
\qquad 0<x\le R,
\tag{3}
$$

with the normalized endpoint behavior

$$
f(x)=x^{\nu+1/2}(1+o(1)).
\tag{4}
$$

For \(\nu=0\), (4) means the branch without a logarithm. Assume

$$
|\arg k|\le\frac{\pi}{4},\qquad |k|\ge1,
\qquad
\int_0^R\chi_\nu(x)|q(x)|\,dx\le M,
\tag{5}
$$

where

$$
\chi_1(x)=1,\qquad
\chi_0(x)=1+\log(1+1/x).
\tag{6}
$$

The constant \(M\) is independent of \(R\). The potential is allowed to be complex.

Put \(\rho=|k|\), \(\sigma=\operatorname{Re}k\), and define

$$
a_\nu(x)=
\left(\frac{x}{1+\rho x}\right)^{\nu+1/2}e^{\sigma x},
\qquad
b_\nu(x)=
\left(\frac{x}{1+\rho x}\right)^{\nu-1/2}e^{\sigma x}.
\tag{7}
$$

The normalized unperturbed solution is

$$
f_\nu^0(x;k)
=2^\nu\Gamma(\nu+1)k^{-\nu}\sqrt{x}\,I_\nu(kx).
\tag{8}
$$

Then, with constants depending on \(M\) but not on \(R\),

$$
|f-f_\nu^0|\le\frac{C_M}{\rho}a_\nu,
\qquad
|f'-(f_\nu^0)'|\le\frac{C_M}{\rho}b_\nu.
\tag{9}
$$

The same bounds for the difference of two such normalized solutions have \(C_M\|q_1-q_2\|_{L^1(\chi_\nu dx)}/\rho\) on the right, provided both potentials satisfy the common bound in (5).

### Kernel proof

The Volterra Green kernel is

$$
G_\nu(x,u;k)=\sqrt{xu}
\left[
I_\nu(kx)K_\nu(ku)-K_\nu(kx)I_\nu(ku)
\right],
\qquad 0<u\le x.
\tag{10}
$$

Its derivative in \(x\) equals one at \(x=u\), so the normalized solution satisfies

$$
f(x)=f_\nu^0(x)+
\int_0^xG_\nu(x,u;k)q(u)f(u)\,du.
\tag{11}
$$

The small-argument forms and the uniform large-argument expansions of \(I_\nu,K_\nu\), including their derivatives, give

$$
\frac{|G_\nu(x,u;k)|a_\nu(u)}{a_\nu(x)}
\le C\frac{u\,\chi_\nu(\rho u)}{1+\rho u},
\tag{12}
$$
$$
\frac{|\partial_xG_\nu(x,u;k)|a_\nu(u)}{b_\nu(x)}
\le C\frac{u\,\chi_\nu(\rho u)}{1+\rho u}.
\tag{13}
$$

These estimates hold for all \(0<u\le x<\infty\). The required Bessel forms are [DLMF 10.30.1–10.30.4](https://dlmf.nist.gov/10.30) and [DLMF 10.40.1–10.40.4](https://dlmf.nist.gov/10.40); on the remaining compact argument range their bounds follow by continuity.

For clarity about the length independence, the elementary global envelopes used in (12) are

$$
|I_\nu(kx)|
\le
C\frac{(\rho x)^\nu}{(1+\rho x)^{\nu+1/2}}e^{\sigma x},
\tag{14}
$$
$$
|K_\nu(kx)|
\le
C\frac{(1+\rho x)^{\nu-1/2}}{(\rho x)^\nu}
e^{-\sigma x}\chi_\nu(\rho x).
\tag{15}
$$

The first product in (10) immediately gives the right side of (12). For the second product, the extra factor is bounded by

$$
\left[
\frac{(1+\rho x)/x}{(1+\rho u)/u}
\right]^{2\nu}
e^{-2\sigma(x-u)}
\le1,
\tag{16}
$$

and \(\chi_\nu(\rho x)\le\chi_\nu(\rho u)\). Differentiated versions of (14)–(15), with the weights \(b_\nu\), give (13) by the same calculation.

The integrated absolute Volterra majorant is therefore

$$
\begin{aligned}
\mu(x)
&=C\int_0^x
\frac{u\,\chi_\nu(\rho u)}{1+\rho u}|q(u)|\,du\\
&\le
\frac C\rho\int_0^x\chi_\nu(u)|q(u)|\,du
\le\frac{CM}{\rho}.
\end{aligned}
\tag{17}
$$

Here \(\rho\ge1\) and the critical weight is decreasing. In particular the exact critical logarithm is \(\chi_0(\rho u)\); replacing it by a logarithm of a unit-interval coordinate is unnecessary and would obscure the uniform bound.

The \(n\)-fold ordered Volterra integral is bounded by \(\mu(x)^n/n!\). Summation gives (9), and differentiating (11) with (13) gives its derivative estimate. Subtracting the two Volterra equations gives the stated stability estimate. This proof uses only absolute values of the potentials.

At \(x=R\ge1\), the large-argument expansion of \(I_\nu\) and (9) now imply

$$
\boxed{
\begin{aligned}
f(R)
&=\frac{2^\nu\Gamma(\nu+1)}{\sqrt{2\pi}}\,
k^{-\nu-1/2}e^{kR}
\left(1+O_M(\rho^{-1})\right),\\
f'(R)
&=\frac{2^\nu\Gamma(\nu+1)}{\sqrt{2\pi}}\,
k^{-\nu+1/2}e^{kR}
\left(1+O_M(\rho^{-1})\right).
\end{aligned}}
\tag{18}
$$

The unperturbed remainder \(O((\rho R)^{-1})\) is absorbed by \(O(\rho^{-1})\). The right-sector assumption makes the growing modified-Bessel term dominant uniformly.

## Uniform norm on the rotating collision ray

Use the scaled coordinate and midpoint from the collision wave construction:

$$
\alpha=\frac{\pi}{2\mathsf K(m)},\qquad
Z=\alpha\mathsf K(1-m),\qquad
Q=e^{-2Z},\qquad
\lambda=\frac g\alpha.
\tag{19}
$$

As \(m\to0\) in the principal logarithmic strip,

$$
\alpha=1+O(m),\qquad
2\mathsf K(1-m)=\log(16/m)+O(m\log m),
\qquad
Q=\frac m{16}(1+O(m\log m)).
\tag{20}
$$

Thus \(\operatorname{Re}Z\to\infty\), \(\operatorname{Im}Z\) stays bounded, and

$$
\theta:=\arg Z\longrightarrow0
\tag{21}
$$

uniformly in \(|\arg m|<\pi\).

Let \(\mathcal V_{m,\nu}\) denote the actual scaled endpoint partner potential, with \(\nu=1\) at the left endpoint and \(\nu=0\) at the reflected right endpoint. The exact partial-fraction identity gives

$$
\mathcal V_{m,\nu}(s)
=V_\nu^{\rm hyp}(s)+E_{m,\nu}(s),
\tag{22}
$$

where

$$
V_1^{\rm hyp}(s)
=\frac{1+2\cosh s}{4\sinh^2s},
\qquad
V_0^{\rm hyp}(s)
=\frac{1-2\cosh s}{4\sinh^2s},
\tag{23}
$$

and, along the segment \(0\le s\le Z\),

$$
|E_{m,\nu}(s)|
\le C|Q|e^{\operatorname{Re}s}.
\tag{24}
$$

The difference is bounded at zero because the inverse-square principal parts agree. Equations (22)–(24), including their uniformity on a bounded logarithmic strip, are the hyperbolic comparison already proved in the collision wave note.

Rotate this segment by writing \(s=e^{i\theta}x\), \(0\le x\le R:=|Z|\), and put \(k=\lambda e^{i\theta}\). After normalizing the endpoint phase, the equation has exactly the form (3), with

$$
q_{m,\nu}(x)
=e^{2i\theta}\mathcal V_{m,\nu}(e^{i\theta}x)
-\frac{\nu^2-1/4}{x^2}.
\tag{25}
$$

Its weighted \(L^1\) norm is uniformly bounded. Indeed,

$$
e^{2i\theta}V_\nu^{\rm hyp}(e^{i\theta}x)
-\frac{\nu^2-1/4}{x^2}
=O(1)\quad(x\to0),
\tag{26}
$$

uniformly for small \(|\theta|\). For \(x\ge1\) its modulus is at most

$$
C\left(e^{-cx}+x^{-2}\right),
\tag{27}
$$

for fixed \(c>0\). These bounds are integrable with \(\chi_\nu(x)\). The elliptic correction satisfies

$$
\int_0^R
\chi_\nu(x)|E_{m,\nu}(e^{i\theta}x)|\,dx
\le
C|Q|\left(1+\int_1^R e^{x\cos\theta}\,dx\right)
\le C|Q|^{1/2}.
\tag{28}
$$

Here \(R\cos\theta=\operatorname{Re}Z\) and
\(|Q|e^{\operatorname{Re}Z}=|Q|^{1/2}\). Hence

$$
\boxed{
\int_0^R\chi_\nu(x)|q_{m,\nu}(x)|\,dx\le M
}
\tag{29}
$$

with one constant \(M\) for all sufficiently small \(m\). The difference from the hyperbolic reference has norm \(O(|m|^{1/2})\).

Choose \(\epsilon\) small enough that \(|\arg\alpha|+|\theta|\le\pi/8\) and \(R\ge1\). Then (2) implies

$$
|\arg k|\le\pi/4,\qquad |k|\asymp|g|.
\tag{30}
$$

All hypotheses of the length-independent lemma are satisfied without comparing \(|g|\) to \(R\).

## Endpoint factor and determinant

Let \(F_+\) and \(F_-\) be the scaled regular solutions with endpoint normalizations

$$
F_+(s)\sim s^{3/2},
\qquad
F_-(s)\sim s^{1/2}.
\tag{31}
$$

The second solution is measured outward from the right endpoint, so its contribution to the global right solution is \(F_-(2Z-s)\). Undoing the rotation in (18) gives

$$
\begin{aligned}
F_+(Z)
&=\sqrt{\frac2\pi}\lambda^{-3/2}e^{\lambda Z}
\left(1+O(|g|^{-1})\right),\\
F_+'(Z)
&=\sqrt{\frac2\pi}\lambda^{-1/2}e^{\lambda Z}
\left(1+O(|g|^{-1})\right),\\
F_-(Z)
&=\frac1{\sqrt{2\pi}}\lambda^{-1/2}e^{\lambda Z}
\left(1+O(|g|^{-1})\right),\\
F_-'(Z)
&=\frac1{\sqrt{2\pi}}\lambda^{1/2}e^{\lambda Z}
\left(1+O(|g|^{-1})\right).
\end{aligned}
\tag{32}
$$

All powers are continued in the indicated right sector. The endpoint rotation phase \(e^{i\theta(\nu+1/2)}\) cancels the phase in \(k^{-\nu-1/2}\), leaving precisely the powers of \(\lambda\) in (32).

For the canonically normalized scalar determinant, the unscaled physical endpoint solutions have coefficients \(t^{3/2}/(2\sqrt2)\) and \((L_{\rm c}-t)^{1/2}/\sqrt2\). Consequently the Wronskian of the unit-leading endpoint solutions obeys

$$
C_m(g^2)
=-\frac14 W_t(f_{\rm L},f_{\rm R})
=-\frac1{4\alpha}
W_s\bigl(F_+(s),F_-(2Z-s)\bigr).
\tag{33}
$$

This is the same canonical normalization used in the earlier Bessel and collision-wave notes. At \(s=Z\), the derivative of the reflected factor is \(-F_-'(Z)\). Thus (32) gives

$$
W_s\bigl(F_+(s),F_-(2Z-s)\bigr)
=-\frac{2}{\pi\lambda}e^{2\lambda Z}
\left(1+O(|g|^{-1})\right).
\tag{34}
$$

Finally,

$$
\alpha\lambda=g,\qquad
2\lambda Z=gL_{\rm c}(m),
\tag{35}
$$

exactly, with no asymptotic replacement of a large spectral parameter. Equations (33)–(35) prove (1).

The same Volterra stability estimate and (28) show that replacing the elliptic half-interval solutions by their exact hyperbolic counterparts changes (32), relative to their growing scales, by

$$
O\!\left(\frac{|m|^{1/2}}{|g|}\right).
\tag{36}
$$

Thus the original desired elliptic-to-hyperbolic perturbation is small uniformly even beyond the logarithmic spectral scale. The \(O(|g|^{-1})\) error in (1) already includes the remaining hyperbolic-to-Bessel comparison.

In particular, after increasing \(G\), the explicit lower bound is

$$
\boxed{
|C_m(g^2)|
\ge
\frac{\exp(\operatorname{Re}(gL_{\rm c}(m)))}{4\pi|g|}.
}
\tag{37}
$$

The angle assumptions imply
\(\operatorname{Re}(gL_{\rm c}(m))\ge c|g|\log(1/|m|)\)
for sufficiently small \(|m|\). This supplies the uniform growing determinant required once the other target equation places \(g\) in the small right sector.
