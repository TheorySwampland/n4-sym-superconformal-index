# Smooth core action and its real variation

Date: 2026-10-22. The complete physical pair kernel gives an explicit complex quadratic functional for every fixed smooth folded density. Its affine term \(x\,h\) makes the uniform density fail the real stationarity equation. A fixed smooth cosine perturbation increases the actual core modulus at quadratic rank scale. Conversely, the real pair potential has a uniform negative second derivative on each ordered difference interval, giving an \(O(\varepsilon^2)\) upper bound on the possible gain over the uniform core for every fixed smooth increasing profile on the unit interval.

The Gaussian phase, the affine term, and all periodic modes are retained. These are statements about the original unlifted core weight and its continuum functional. They do not estimate the signed core integral, the complete binary conditional period, or the original index. The new deductions await independent review.

## Physical functional

Use the [exact affine pair form](finite-beta-affine-pair-normal-form.md), with

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
L=-\beta-\frac{\pi i}{5},\qquad p=e^L,\qquad
\delta_N=\frac{\beta}{N^2},\qquad K=N-1.
\tag{1}
$$

At zero regulator, write

$$
S_0=\frac{3\beta}{2}+\frac{7\pi i}{10},\qquad
\varepsilon=e^{-\pi\sqrt{15}/2}<0.003,
$$
$$
h(x)=\sum_{n\ge1}C_n(e^{2\pi inx}-e^{-2\pi inx}),
\qquad
v(x)=\sum_{n\ge1}V_n(e^{2\pi inx}+e^{-2\pi inx}).
\tag{2}
$$

Here \(C_n,V_n\) are the full physical coefficients in that note, with its fixed logarithms. For real \(x\notin\mathbb Z\), choose the additive pair logarithm

$$
\mathcal K(x)=
2S_0-\frac{i\pi}{6}+i\pi x^2+xh(x)+v(x)
+2\log|2\sin\pi x|.
\tag{3}
$$

This is the logarithm fixed by the exact factorization of \(W_0(p^x)\); no independent principal-branch choice is made.

Let \(\phi:[0,1]\to[0,1]\) be a fixed smooth increasing diffeomorphism with \(\phi(0)=0,\phi(1)=1\), and set

$$
q_j=\phi\!\left(\frac{j+1/2}{K}\right),\qquad
\mathcal C_{K,N}(\phi)=\prod_{j<\ell}W_{\delta_N}(p^{q_j-q_\ell}).
\tag{4}
$$

Its pushforward density \(\rho\) is defined by
\(\rho(\phi(s))\phi'(s)=1\). The continuum action is

$$
\boxed{
\mathcal F[\rho]
=\frac12\int_0^1\!\int_0^1
\mathcal K(x-y)\rho(x)\rho(y)\,dx\,dy.
}
\tag{5}
$$

For each such fixed profile,

$$
\log\mathcal C_{K,N}(\phi)
=K^2\mathcal F[\rho]+O_\phi(K\log K).
\tag{6}
$$

The diagonal and endpoint logarithmic vector zeros account for the stated Riemann-sum error. The remaining terms are smooth on the real difference interval. The regulator changes the analytic pair logarithm by \(O(\delta_N)\) there, so its total contribution to (6) is only \(O(K^2\delta_N)=O(1)\). Uniform finite-rank errors over profiles with unbounded derivatives are not asserted.

Define the moments

$$
\mu_r=\int_0^1x^r\rho(x)\,dx,\qquad
P_n=\int_0^1e^{2\pi inx}\rho(x)\,dx,\qquad
M_n=\int_0^1x e^{2\pi inx}\rho(x)\,dx.
\tag{7}
$$

The sine Fourier series and the affine term give the exact full-mode expression

$$
\boxed{
\begin{aligned}
\mathcal F[\rho]
={}&S_0-\frac{i\pi}{12}
+i\pi(\mu_2-\mu_1^2)
+\sum_{n\ge1}\left(V_n-\frac1n\right)P_nP_{-n}\\
&+\sum_{n\ge1}C_n
\left(M_nP_{-n}-M_{-n}P_n\right).
\end{aligned}
}
\tag{8}
$$

For real densities \(P_{-n}=\overline{P_n}\) and \(M_{-n}=\overline{M_n}\). The last line of (8) depends on the actual additive lift \(x\). It is not a periodic one-body term and cannot be dropped when the density changes.

At \(\rho=1\), the nonzero \(P_n\) vanish, \(M_n=(2\pi in)^{-1}\), and \(\mu_2-\mu_1^2=1/12\). Thus

$$
\mathcal F[1]=S_0.
\tag{9}
$$

## Complete coefficient bound

The exact zero-regulator dual parameters are

$$
Q=-i\varepsilon^5,\qquad
a_1=-i\varepsilon,\quad a_2=a_3=-\varepsilon^2,\qquad
b_1=\varepsilon^4,\quad b_2=b_3=i\varepsilon^3.
\tag{10}
$$

Therefore

$$
|C_n|
\le
\frac{\varepsilon^n+2\varepsilon^{2n}
+2\varepsilon^{3n}+\varepsilon^{4n}}
{n(1-\varepsilon^{5n})}
\le\frac{2\varepsilon^n}{n}.
\tag{11}
$$

The explicit \(V_n\) formula in the affine pair note also gives the convenient bound

$$
\boxed{|V_n|\le\frac{6\varepsilon^n}{n}.}
\tag{12}
$$

Here is a direct coefficient estimate for (12). At the benchmark, every prefactor
\(1-\Delta_I/\tau\) and \(1+(1-\Delta_I)/\tau\) in that formula has modulus less than five, and \(|\tau|^{-1}<7\). With
\(B_n^{\rm abs}=\varepsilon^n+2\varepsilon^{2n}+2\varepsilon^{3n}+\varepsilon^{4n}\), the three displayed terms are bounded by

$$
\frac{5B_n^{\rm abs}+2\varepsilon^{5n}}{n(1-\varepsilon^{5n})},
\qquad
\frac{B_n^{\rm abs}}{2\pi n^2(1-\varepsilon^{5n})},
\qquad
\frac{7\varepsilon^{5n}B_n^{\rm abs}}{n(1-\varepsilon^{5n})^2}.
\tag{13}
$$

Their sum is less than \(6\varepsilon^n/n\) for \(\varepsilon<0.003\). These bounds retain every mode.

The first coefficient has a definite imaginary part:

$$
C_1=
\frac{-i\varepsilon-2\varepsilon^2-2i\varepsilon^3-\varepsilon^4}
{1+i\varepsilon^5},
\qquad
|C_1+i\varepsilon|\le3\varepsilon^2.
\tag{14}
$$

In particular, \(\operatorname{Im}C_1<0\).

## Density variation at the uniform core

Let \(f\) be a real smooth zero-mass perturbation and set \(\rho_a=1+af\). Write

$$
p_n=\int_0^1e^{2\pi inx}f(x)\,dx,\qquad
m_n=\int_0^1x e^{2\pi inx}f(x)\,dx,\qquad
\nu_1=\int_0^1x f(x)\,dx.
\tag{15}
$$

The exact first variation is

$$
\boxed{
D\mathcal F_1[f]
=\int_0^1
\left[
i\pi(x^2-x)+
\sum_{n\ge1}\frac{C_n}{\pi in}\cos(2\pi nx)
\right]f(x)\,dx.
}
\tag{16}
$$

Thus the real first-variation potential, modulo a constant, is

$$
\operatorname{Re}\mathcal V_1(x)
=\sum_{n\ge1}\frac{\operatorname{Im}C_n}{\pi n}\cos(2\pi nx).
\tag{17}
$$

It is nonconstant by (14). Uniform density is not a stationary point of the actual real functional. The periodic \(v\) and the Coulomb term have no linear variation there; the real driving term in (17) comes entirely from the affine source.

The complete second density variation is

$$
\boxed{
\frac12D^2\mathcal F_1[f,f]
=-i\pi\nu_1^2
+\sum_{n\ge1}\left(V_n-\frac1n\right)p_np_{-n}
+\sum_{n\ge1}C_n(m_np_{-n}-m_{-n}p_n).
}
\tag{18}
$$

Equations (16) and (18) are exact: the functional is quadratic in the measure. In particular, neither the Gaussian phase nor the affine coupling has been replaced by a real Coulomb approximation.

## Ordered transport curvature and a global upper bound

For a transport variation \(\phi_a(x)=x+a\xi(x)\), with \(\xi(0)=\xi(1)=0\), the first variation can also be written as

$$
\boxed{
D\mathcal F_{\rm id}[\xi]
=\int_0^1
\left[i\pi(2x-1)+h(x)\right]\xi(x)\,dx.
}
\tag{19}
$$

The order-one Gaussian phase gradient is present even though the real gradient is small. Differentiating the actual pair potential gives

$$
\mathcal K''(x)
=2i\pi-2\pi^2\csc^2(\pi x)
+2h'(x)+xh''(x)+v''(x).
\tag{20}
$$

The full-mode bounds (11)–(12) imply, for \(|x|\le1\),

$$
|2h'(x)+xh''(x)+v''(x)|
\le
\frac{16\pi\varepsilon}{1-\varepsilon}
+\frac{64\pi^2\varepsilon}{(1-\varepsilon)^2}
<3.
\tag{21}
$$

Set \(m_0=2\pi^2-3>0\). For \(-1<x<1\), \(x\ne0\), it follows that

$$
\boxed{
\operatorname{Re}\mathcal K''(x)
\le-m_0\csc^2(\pi x)\le-m_0.
}
\tag{22}
$$

For example, at the uniform profile,

$$
D^2\operatorname{Re}\mathcal F_{\rm id}[\xi,\xi]
=\frac12\int_0^1\!\int_0^1
\operatorname{Re}\mathcal K''(x-y)
[\xi(x)-\xi(y)]^2\,dx\,dy<0
\tag{23}
$$

for every nonzero endpoint-fixed \(\xi\). The singular factors in (23) are integrable after multiplication by the squared difference. This strict negative transport curvature does not imply stationarity: the first variation (19) is nonzero. Since the point is not stationary, its transport Hessian must not be identified with the density Hessian (18).

The same argument gives a global bound on the entire class of fixed smooth increasing maps. Let \(d=\phi-\mathrm{id}\), let \(\bar d=\int_0^1d\), and interpolate by \(\phi_a=\mathrm{id}+ad\), \(0\le a\le1\). Every pair remains ordered and its difference lies in \((-1,1)\), so (22) gives

$$
\frac{d^2}{da^2}\operatorname{Re}\mathcal F[\phi_a]
\le-m_0\operatorname{Var}(d),
\qquad
\operatorname{Var}(d)=\int_0^1(d-\bar d)^2.
\tag{24}
$$

The real part of (19), followed by integration of (24), yields

$$
\boxed{
\begin{aligned}
\operatorname{Re}\mathcal F[\phi]
&\le\frac{3\beta}{2}
+\int_0^1\operatorname{Re}h(s)[d(s)-\bar d]\,ds
-\frac{m_0}{2}\operatorname{Var}(d)\\
&\le\frac{3\beta}{2}
+\frac{\|\operatorname{Re}h\|_{L^2(0,1)}^2}{2m_0}.
\end{aligned}
}
\tag{25}
$$

Subtracting the mean is exact because \(h\) has zero mean. Parseval and (11) give

$$
\|\operatorname{Re}h\|_2^2
=2\sum_{n\ge1}(\operatorname{Im}C_n)^2
\le\frac{8\varepsilon^2}{1-\varepsilon^2}.
$$

Consequently,

$$
\boxed{
\sup_\phi\operatorname{Re}\mathcal F[\phi]
\le\frac{3\beta}{2}
+\frac{4\varepsilon^2}{(2\pi^2-3)(1-\varepsilon^2)}.
}
\tag{26}
$$

This does not require a small deformation, an existence theorem for a maximizing smooth profile, or a classification of that profile. It bounds the unlifted core functional, before any additional binary-lift pressure or signed period is considered.

## An explicit fixed deformation with larger modulus

Consider the positive density

$$
\rho_a(x)=1-a\cos(2\pi x),\qquad 0<a<1.
\tag{27}
$$

Its profile \(\phi_a\) is the inverse of

$$
s=x-\frac{a}{2\pi}\sin(2\pi x).
\tag{28}
$$

Thus \(\phi_a\) is a smooth increasing endpoint-fixed map and
\(\|\phi_a-\mathrm{id}\|_\infty\le a/(2\pi)\). A fixed \(a\) does not shrink with rank.

For this density, only \(P_{\pm1}=-a/2\) are nonzero. Substitution into the full expression (8) gives

$$
\boxed{
\mathcal F[\rho_a]
=S_0+\frac{i(C_1-1)}{2\pi}a
+\left[\frac{V_1-1}{4}-\frac{iC_1}{8\pi}\right]a^2.
}
\tag{29}
$$

All higher modes vanish in this substitution because the relevant Fourier moments are exactly zero. Equation (29) is not a first-mode approximation to the kernel.

Write the real quadratic coefficient as

$$
B_{\mathbb R}
=\frac{\operatorname{Re}V_1-1}{4}
+\frac{\operatorname{Im}C_1}{8\pi}.
$$

Equations (12) and (14) give

$$
-0.26\le B_{\mathbb R}\le-0.24,
\qquad
\operatorname{Re}\mathcal F[\rho_a]-\frac{3\beta}{2}
=-\frac{\operatorname{Im}C_1}{2\pi}a+B_{\mathbb R}a^2.
\tag{30}
$$

Choosing the fixed amplitude \(a=\varepsilon/\pi\) proves

$$
\boxed{
\operatorname{Re}\mathcal F[\rho_{\varepsilon/\pi}]
\ge\frac{3\beta}{2}+\frac{\varepsilon^2}{5\pi^2}
>\frac{3\beta}{2}.
}
\tag{31}
$$

The maximizer along this one density line has
\(a_*=\varepsilon/\pi+O(\varepsilon^2)\), with gain
\(\varepsilon^2/(4\pi^2)+O(\varepsilon^3)\).

Combining (6) and (31), this is an actual smooth macroscopic family of physical unlifted core configurations whose modulus has a larger quadratic rate than the uniform grid. Its phase is also explicit: the linear coefficient in (29) contains \(-i/(2\pi)\), which is of order one. Therefore the larger modulus is not a stationary-phase argument or a lower bound for a signed integral over a macroscopic core region. The missing signed comparison must retain that phase and the complete conditional current.
