# Finite centered mark transport on the Hall axis

The exact affine Hall source transformation acts on polynomial marks of weighted degree at most $b$ with a joint Hall-parameter operator coefficient norm of $\exp(O(\sqrt b))$. The bound is uniform for $0\leq U\leq V<1$, where $V$ is a fixed real auxiliary Hall parameter and $U$ is the coefficient radius of the complex parameter $u$. This controls the finite mark transformation itself, including its $u$ coefficients. It does not bound the remaining complete bath functional. The deduction below awaits review.

## Finite mark space

Let

$$
\mathcal P_b=\bigoplus_{n=0}^b\Lambda_n
$$

with the ordinary Hall inner product, so $p_\nu/\sqrt{z_\nu}$ is an orthonormal basis. For an operator-valued Taylor series $T(u)$ on this finite space, define

$$
\|T\|_{\mathrm{op},U}^{\mathrm W}
=\sum_{a\geq0}U^a\|[u^a]T(u)\|_{\mathrm{op}}.
\tag{1}
$$

Fix a real $0\leq V<1$, and use the plethystic alphabet

$$
C=C_{u,V}=\frac{1-V}{1-u},
\qquad
c_m(u)=p_m[C]=\frac{1-V^m}{1-u^m}.
\tag{2}
$$

For $0\leq U\leq V$, the diagonal plethystic operator

$$
D_C f[A]=f[CA],
\qquad
D_Cp_\nu=c_\nu(u)p_\nu,
\qquad
c_\nu(u)=\prod_{m\in\nu}c_m(u)
\tag{3}
$$

is a contraction at every point $|u|\leq U$: indeed $|c_m(u)|\leq(1-V^m)/(1-U^m)\leq1$.

There is also a uniform operator Wiener estimate. Every Taylor coefficient of $c_\nu(u)$ is nonnegative, so

$$
\begin{aligned}
\|D_C\|_{\mathrm{op},U}^{\mathrm W}
&=\sum_{a\geq0}U^a\max_{|\nu|\leq b}[u^a]c_\nu(u)\\
&\leq\sum_{|\nu|\leq b}c_\nu(U)
\leq\sum_{n=0}^b p(n)=:\mathcal P(b).
\end{aligned}
\tag{4}
$$

This argument keeps $V$ fixed while expanding in $u$. It does not apply unchanged to the separate power substitution $V=u^K$.

## Translation norm

Write $S_{\pm1}f[A]=f[A\pm1]$. On $\mathcal P_b$,

$$
S_{\pm1}=\exp(\pm\mathsf A_b),
\qquad
\mathsf A_b=\sum_{m=1}^b\partial_{p_m}.
\tag{5}
$$

These exponentials are finite because every derivative lowers the weighted degree. Define the normalized annihilator $a_m=\sqrt m\,\partial_{p_m}$ and the weighted degree operator $D$. For $\psi\in\mathcal P_b$, weighted Cauchy–Schwarz gives

$$
\begin{aligned}
\|\mathsf A_b\psi\|^2
&=\left\|\sum_{m=1}^b\frac1m\bigl(\sqrt m\,a_m\psi\bigr)\right\|^2\\
&\leq\left(\sum_{m=1}^b\frac1{m^2}\right)
\sum_{m=1}^b m\|a_m\psi\|^2\\
&=\left(\sum_{m=1}^b\frac1{m^2}\right)\langle\psi,D\psi\rangle
\leq\frac{\pi^2b}{6}\|\psi\|^2.
\end{aligned}
\tag{6}
$$

Consequently

$$
\boxed{
\|S_{\pm1}\|_{\mathrm{op}}
\leq\exp\left(\pi\sqrt{b/6}\right).
}
\tag{7}
$$

The weight $m$ in the energy estimate is essential: it makes the translation constant independent of the number of allowed modes.

## Affine transport

The affine pullback in [the complete source comparison](ward-hall-affine-source-domain.md#complete-source-identity) is

$$
\mathcal L_Cf[A]=f[1-C+CA].
$$

It preserves $\mathcal P_b$ and has the exact centered conjugation

$$
\boxed{
\mathcal L_C=S_{-1}D_CS_1.
}
\tag{8}
$$

The pullbacks compose multiplicatively:

$$
\mathcal L_C\mathcal L_E=\mathcal L_{CE}.
\tag{9}
$$

In particular, the Hall parameter changes compose because

$$
C_{u,V}C_{V,W}=C_{u,W}.
$$

At each fixed complex point $|u|\leq U\leq V$, (7) and the contraction property in (3) imply

$$
\boxed{
\|\mathcal L_C\|_{\mathrm{op}}
\leq\exp\left(2\pi\sqrt{b/6}\right).
}
\tag{10}
$$

More strongly, submultiplicativity of the operator Wiener norm, (4), and (7) prove

$$
\boxed{
\|\mathcal L_C\|_{\mathrm{op},U}^{\mathrm W}
\leq\exp\left(2\pi\sqrt{b/6}\right)\mathcal P(b)
\leq(b+1)\exp\left(2\pi\sqrt{2b/3}\right),
\qquad 0\leq U\leq V<1.
}
\tag{11}
$$

For the final elementary estimate, the partition generating product gives $p(n)\leq\exp(\pi\sqrt{2n/3})$, hence $\mathcal P(b)\leq(b+1)\exp(\pi\sqrt{2b/3})$. The case $b=0$ is included. Thus the finite centered transport has a subexponential cost in the tail size, with no parameter-dependent exponential base.

For a Schur tail $\tau\vdash b$, one can keep the already-centered input explicitly:

$$
\mathcal L_C\bigl(s_\tau[A-1]\bigr)
=s_\tau[C(A-1)]
=S_{-1}D_Cs_\tau[A].
$$

Since $\|s_\tau\|=1$, its joint coefficient norm in the finite Hall space satisfies

$$
\boxed{
\sum_{a\geq0}U^a\bigl\|[u^a]s_\tau[C(A-1)]\bigr\|
\leq e^{\pi\sqrt{b/6}}\mathcal P(b).
}
\tag{12}
$$

## Use in a complete bath calculation

The normalized source action is

$$
T_C\mathcal F(A)
=\frac{\mathcal F(1-C+CA)}{\mathcal F(1-C)}.
$$

Where the denominators are defined and nonzero, it obeys $T_CT_E=T_{CE}$. The complete Ward source supplies exactly such an explicit nonzero normalization on strict parameter and grand-fugacity disks, as recorded in the linked affine comparison.

Equations (11)–(12) apply after a character calculation has reduced its marks to a finite polynomial space. They do not justify applying a finite-dimensional bound to the entire source, whose external degree is unbounded. Nor do they bound the Hall dual norm of the normalized, shifted bath functional against those marks. That functional must still be controlled after its complete signed bath and grand sums. This isolates the remaining task: the parameter transport of finite marks is already uniformly subexponential; the missing estimate is the full bath pairing.
