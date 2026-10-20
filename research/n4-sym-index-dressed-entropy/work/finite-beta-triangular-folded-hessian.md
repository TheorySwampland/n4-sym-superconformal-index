# The folded triangular Hessian

Date: 2026-10-20. This note strengthens the isotropic-subspace statement in [finite-beta-triangular-core-obstruction.md](finite-beta-triangular-core-obstruction.md). For the complete physical source, period transfers have nonzero mixed pairing with folded-density variations. They therefore cannot be removed as null directions of the Hessian. The calculation is exact at zero regulator, and a fixed admissible mixed pairing persists at $\delta_N=\beta/N^2$. It supplies an obstruction to this proposed quotient, not a signed pressure theorem or an obstruction to a complex descending cycle. The new deductions await independent review.

## Folded energy

Use the full pair factor and its transport multiplier

$$
\begin{aligned}
W(x)&=\frac{\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)
\Gamma_e(vx;p,p)^2\Gamma_e(v/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)},\\
R(x)&=-x\frac{\theta_p(tx)\theta_p(vx)^2}
{\theta_p(t/x)\theta_p(v/x)^2},
\end{aligned}
\tag{1}
$$

where

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad
t=e^{-\delta+2\pi i/5},\qquad
v=pe^{4\pi i/5+\delta/2},\qquad tv^2=p^2.
\tag{2}
$$

The exact identities established in the linked note are

$$
W(p^kz)=R(z)^kW(z),\qquad
R(pz)=R(z),\qquad R(z^{-1})=R(z)^{-1}.
\tag{3}
$$

For real $s$ define

$$
K_\delta(s)=\log|W(p^s)|,\qquad
r_\delta(s)=\log|R(p^s)|.
\tag{4}
$$

The first function is even and has integrable logarithmic singularities. The second is odd and one-periodic. All expressions below retain the full source.

Write $s=x+k$, with $0<x<1$ and $k\in\mathbb Z$, and let $\mu_k(x)\,dx$ be the measure on branch $k$. Define its folded density and lift moment by

$$
\rho(x)=\sum_k\mu_k(x),\qquad
\kappa(x)=\sum_k k\mu_k(x).
\tag{5}
$$

For finitely many branches with bounded densities, (3) gives the exact real pair energy

$$
\boxed{
\mathcal E_\delta(\rho,\kappa)
=\frac12\int_0^1\!\!\int_0^1
K_\delta(x-y)\rho(x)\rho(y)\,dx\,dy
+\int_0^1\kappa(x)(r_\delta*\rho)(x)\,dx,
}
\tag{6}
$$

where convolution is on the unit circle. Indeed, the logarithm of a pair with branch labels $k,l$ is

$$
K_\delta(x-y)+(k-l)r_\delta(x-y).
$$

After summing the labels, oddness of $r_\delta$ combines the two lift terms into the second term of (6).

For the triangular measure on $-1<s<1$, the only branches are

$$
\mu_0(x)=1-x,\qquad \mu_{-1}(x)=x,\qquad
\rho_\triangle(x)=1,\qquad \kappa_\triangle(x)=-x.
\tag{7}
$$

Since $r_\delta*1=0$, the energy restricted to the fiber $\rho=1$ is independent of $\kappa$. But a variation away from that fiber couples to $\kappa$ through (6). Constancy on the fiber does not imply that the functional descends to a quotient that discards $\kappa$.

## Exact physical coefficient

Set

$$
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
\Delta_1=\frac15+\frac{i\delta}{2\pi},\qquad
\Delta_2=\Delta_3=\frac3{10}+
\frac{i(\beta-\delta/2)}{2\pi}.
\tag{8}
$$

Then $p=e^{2\pi i\tau}$, $t=e^{2\pi i\Delta_1}$, $v=e^{2\pi i\Delta_2}$ and $\sum_I\Delta_I=2\tau+1$. Introduce

$$
Q=e^{-2\pi i/\tau},\qquad
a_I=e^{-2\pi i\Delta_I/\tau},\qquad
u=e^{2\pi i s},\qquad
\prod_I a_I=Q.
\tag{9}
$$

An exact alternative representation of the multiplier is

$$
\boxed{
R(p^s)=-u\prod_{I=1}^3
\frac{\theta_Q(a_I/u)}{\theta_Q(a_Iu)}.
}
\tag{10}
$$

Here $\theta_Q(z)=(z;Q)_\infty(Q/z;Q)_\infty$. To verify (10), regard both sides as meromorphic functions of complex $s$. Both have periods $1$ and $1/\tau$: on the right, the second follows from theta quasiperiodicity and $\prod_Ia_I=Q$. Their zeros are $s=-\Delta_I/\tau$ modulo the period lattice, and their poles are $s=\Delta_I/\tau$ modulo that lattice, with matching multiplicities. Their ratio is therefore constant on the compact torus. Both equal $-1$ at $s=0$, fixing that constant. This argument avoids any logarithm branch choice.

For $\delta$ in a sufficiently small interval containing zero,

$$
|Q|<|a_I|<1.
\tag{11}
$$

The convergent theta product expansion

$$
\log\theta_Q(z)
=-\sum_{m\ge1}\frac{z^m+(Q/z)^m}{m(1-Q^m)}
\tag{12}
$$

then gives, on real $s$,

$$
\begin{aligned}
r_\delta(s)&=\sum_{m\ge1}b_m(\delta)\sin(2\pi ms),\\
b_m(\delta)&=-2\operatorname{Im}C_m(\delta),\\
C_m(\delta)&=
\frac{\sum_Ia_I^m-\sum_I(Q/a_I)^m}{m(1-Q^m)}.
\end{aligned}
\tag{13}
$$

The series and every fixed derivative in $s$ converge uniformly for $\delta$ in a sufficiently small closed interval. In particular, $r_\delta\to r_0$ uniformly as $\delta\to0$.

At zero regulator, put

$$
\varepsilon=e^{-\pi\sqrt{15}/2}.
\tag{14}
$$

The exact values are

$$
\frac1\tau=-\frac{15}{4}-\frac{5i\sqrt{15}}4,\qquad
Q=-i\varepsilon^5,\qquad
a_1=-i\varepsilon,\qquad
a_2=a_3=-\varepsilon^2.
\tag{15}
$$

Substitution into (13) yields

$$
\boxed{
\begin{aligned}
b_m(0)&=0 &&(m\text{ even}),\\
b_m(0)&=
\frac{2(-1)^{(m-1)/2}\varepsilon^m
(1-\varepsilon^{4m})(1+\varepsilon^{2m})^2}
{m(1+\varepsilon^{10m})}
&&(m\text{ odd}).
\end{aligned}
}
\tag{16}
$$

In particular $b_1(0)>0$, and every odd Fourier coefficient is nonzero.

One direct algebraic check of (16) is to set $\sigma=(-1)^{(m-1)/2}$ for odd $m$. The numerator of $mC_m(0)$ before division by $1+i\sigma\varepsilon^{5m}$ is

$$
-2\varepsilon^{2m}-\varepsilon^{4m}
-i\sigma(\varepsilon^m+2\varepsilon^{3m}).
$$

Taking its imaginary part after division gives

$$
-\frac{\sigma\varepsilon^m
(1-\varepsilon^{4m})(1+\varepsilon^{2m})^2}
{1+\varepsilon^{10m}},
$$

as required. Thus nonzero mixed coupling follows from an exact coefficient of the actual physical source.

## Mixed Hessian

Let $T_\delta f=r_\delta*f$. Equation (13) gives

$$
T_\delta\cos(2\pi mx)
=\frac{b_m(\delta)}2\sin(2\pi mx),\qquad
T_\delta\sin(2\pi mx)
=-\frac{b_m(\delta)}2\cos(2\pi mx).
\tag{17}
$$

Consequently

$$
\int_0^1\sin(2\pi mx)
\,T_\delta\cos(2\pi mx)\,dx
=\frac{b_m(\delta)}4.
\tag{18}
$$

For real fold and lift perturbations $(f,0)$ and $(0,g)$, the quadratic part of (6) on their two-plane is

$$
\frac{A_\delta}{2}\eta^2+B_\delta\eta\xi,\qquad
A_\delta=\iint K_\delta(x-y)f(x)f(y)\,dx\,dy,\qquad
B_\delta=\int g\,T_\delta f.
\tag{19}
$$

Its Hessian and determinant are

$$
\boxed{
H_\delta=
\begin{pmatrix}
A_\delta&B_\delta\\
B_\delta&0
\end{pmatrix},
\qquad
\det H_\delta=-B_\delta^2.
}
\tag{20}
$$

Thus any nonzero mixed pairing gives an indefinite real Hessian section. In particular, a transfer direction with such a pairing is not in the Hessian kernel. The raw modes $f=\cos(2\pi x)$ and $g=\sin(2\pi x)$ demonstrate the nonzero pairing, but require modification to become two-sided positive perturbations near the endpoints of (7).

That modification does not remove the conclusion. Smooth compactly supported functions on $(0,1)$ are dense in $L^2(0,1)$. Approximate the two modes by such functions and correct the mean of $f$ with a compactly supported bump. The mixed pairing remains nonzero for sufficiently close approximations. Since both background branch densities in (7) are bounded below on these compact supports, sufficiently small perturbations of either sign preserve positivity.

## First-moment constraint

The same conclusion survives fixing both first moments. In the two-branch coordinates,

$$
M_{\pm1}=\int_0^1p^{\pm x}
\left[\rho(x)+(1-p^{\mp1})\kappa(x)\right]dx.
\tag{21}
$$

It is enough to choose real $f,g\in C_c^\infty(0,1)$ satisfying

$$
\int_0^1 f=0,\qquad
\int_0^1p^{x}f=\int_0^1p^{-x}f=0,\qquad
\int_0^1p^{x}g=\int_0^1p^{-x}g=0.
\tag{22}
$$

Each complex equation represents at most two real linear constraints. Thus the admissible fold and lift spaces have finite codimension in their respective real test-function spaces.

The operator $T_0$ has infinite rank by (16)–(17). Its bilinear form cannot vanish on the product of two finite-codimensional subspaces. Indeed, if it did, $T_0$ would map the constrained fold space into the finite-dimensional annihilator of the constrained lift space. Adding the finitely many excluded fold directions would then make $T_0$ finite rank, a contradiction. This reasoning applies first to the closed constrained subspaces of $L^2$; compactly supported smooth functions satisfying (22) are dense in them, since the finitely many moment constraints can be corrected by fixed compactly supported test functions.

There are therefore fixed real $f,g\in C_c^\infty(0,1)$ satisfying (22) with

$$
B_0=\int_0^1g\,T_0f\ne0.
\tag{23}
$$

The constraints involve only $p$, which is independent of $\delta$. By the uniform convergence following (13), this same pair obeys

$$
|B_\delta|\ge\frac{|B_0|}{2}
\quad\text{for all sufficiently small }\delta\ge0.
\tag{24}
$$

It consequently gives the indefinite section (20) at $\delta_N=\beta/N^2$ for every sufficiently large $N$. This argument needs only continuity of one fixed mixed pairing; it does not assert infinite rank at each positive regulator.

The conditional pair kernel is $W_{>1}(x)=e^{-g_1(x+x^{-1})}W(x)$. Its real pair energy differs by $-\operatorname{Re}(g_1M_1M_{-1})$. On the two-plane chosen in (22), both moments are constant, so this subtraction contributes no Hessian term. A fixed external field is linear in the measure and likewise contributes no Hessian term. Thus (20)–(24) also obstruct treating these transfers as null directions in the conditional fixed-field formulation.

## Finite-section qualification

There is a precise conditioning fact, but it must not be mistaken for a pressure correction. On the real span of the sine and cosine modes with $m=1,3,\ldots,2M-1$, the singular values of $T_0$ are $|b_m(0)|/2$, each twice. Therefore

$$
\begin{aligned}
\log\prod_{\substack{1\le m\le2M-1\\m\ {\rm odd}}}
\frac{|b_m(0)|}{2}
&=M^2\log\varepsilon
-\sum_{\substack{1\le m\le2M-1\\m\ {\rm odd}}}\log m+O(1),\\
\log|\det T_0^{(M)}|
&=2M^2\log\varepsilon+O(M\log M).
\end{aligned}
\tag{25}
$$

The bounded remainder in the first line follows from the summability of the logarithms of the correction factors in (16). Equation (25) describes only a boundary convolution operator and an arbitrarily chosen Fourier section. It neither identifies $M$ with the eigenvalue rank $N$ nor supplies a determinant or Gaussian prefactor for the original integral. In particular, the exponentially weak high modes cannot all be treated as localized Gaussian variables without controlling their actual integration range and lift current. No $N^2$ pressure obstruction follows from (25).

## Scope

The exact full-source transport identity makes the transfer-transfer Hessian block vanish, while (16) makes its mixed block nonzero and of infinite rank at the boundary regulator. A fixed mixed direction survives all first-moment constraints and the sequence $\delta_N=\beta/N^2$. The transfer fiber is therefore not a family of Hessian-null directions that can be removed by a direct quotient or justified as a critical manifold from transport alone.

This conclusion does not select the physical lift current, prove that the triangular candidate contributes, or determine its signed local pressure. A successful treatment must retain the coupled folded density and lift variables, or supply another exact integration or contour argument that handles their coupling. The full finite-rank lift factor remains relevant to that separate problem.
