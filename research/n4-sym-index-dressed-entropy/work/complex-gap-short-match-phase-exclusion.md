# Global phase exclusion for the zero short-pair class

Date: 2026-10-22. The higher character \(\chi_1=(3,1,3)\) is impossible throughout the upper modulus half-plane, and \(\chi_2=(3,1,2)\) is impossible throughout the lower half-plane. These are exactly the classes with zero direct short-pair determinant on the respective sides. The proof uses an actual Dirichlet solution of the differential equation, the pointwise geometry of the two complementary spectra, and a controlled argument of the canonically normalized Fredholm product.

The result excludes one of the two possible higher characters at every nonreal principal modulus. It does not exclude the other class, whose direct short-pair determinant is nonzero. The derivation awaits independent review.

## Statement and marking

Write

$$
\mathcal D=\mathbb C\setminus
\bigl((-\infty,0]\cup[1,\infty)\bigr),\qquad
\tau=2m-1,\qquad \kappa=\frac1{4\pi^2},
$$
$$
R=D_{\rm r}=-\Delta_m(h),\qquad
C=D_{\rm c}=\Delta_{1-m}(-h),\qquad
S=D_{\rm s}.
$$

For \(\operatorname{Im}m>0\), the fixed interval in the coordinate

$$
t=\sqrt m\,\frac{1-u}{1+u}
$$

represents the canonical short match \(S=0\). Its first-order equation is

$$
Y'=\frac{V}{t(1-t)},\qquad
V'=\frac{hY}{t-m},\qquad 0<t<1.
\tag{1}
$$

Both analytic endpoint lines are \(\mathbb C e_1\). Thus a nonzero match with \(h\ne0\) supplies a nonzero solution with \(V(0)=V(1)=0\). The continuation of this interval and its upper-detour identification are proved in [the fixed-interval marking](complex-gap-negative-modulus-boundary-spectrum.md#exact-fixed-interval-coordinate).

The exact canonical identity is

$$
h(C^2-R^2)=S(S+2\pi i hCR).
\tag{2}
$$

Consequently \(S=0\), \(h\ne0\), implies \(R^2=C^2\). Define their common normalized amplitude

$$
Z=hR^2=hC^2.
\tag{3}
$$

**Amplitude statement.** If \(\operatorname{Im}m>0\), \(h\ne0\), and \(S=0\), then

$$
\boxed{|Z|\le\kappa\quad\Longrightarrow\quad
\operatorname{Im}Z>0.}
\tag{4}
$$

In particular \(Z=-\kappa\) is impossible. Since \(S=0\) is the unsquared condition selecting \(\chi_1\) on this side, this proves the upper-half-plane assertion. Canonical conjugation exchanges the two higher characters, proving the lower-half-plane assertion for \(\chi_2\). No statement on the slit boundary follows by replacing the strict inequality \(\operatorname{Im}m>0\) with equality.

## Dirichlet energy geometry

Eliminating \(Y\) from (1) gives

$$
\bigl((t-m)V'\bigr)'=
h\,\frac{V}{t(1-t)}.
$$

For the analytic Dirichlet endpoint solution, the boundary terms vanish. Put

$$
N_0=\int_0^1\frac{|V|^2}{t(1-t)}\,dt,\qquad
B_0=\int_0^1|V'|^2\,dt,\qquad
A_0=\int_0^1t|V'|^2\,dt.
$$

These are finite, \(N_0,B_0>0\), and \(0<A_0<B_0\). Integration by parts gives

$$
hN_0=mB_0-A_0.
$$

Therefore, with real numbers \(b_0=B_0/N_0>0\) and \(c=A_0/B_0\in(0,1)\),

$$
\boxed{h=b_0(m-c).}
\tag{5}
$$

In particular, if \(m=a+it\), \(t>0\), and \(h=u+iv\), then

$$
v=b_0t>0,\qquad u=b_0(a-c).
\tag{6}
$$

The real anchor \(c\in(0,1)\), not merely the sign of \(v\), will control the determinant arguments.

## Geometry of the complementary spectrum

The half-interval operator from [the Weyl normalization](complex-gap-weyl-transmission.md#half-interval-normalization) is

$$
A_\tau f=-w^{-1}(p_\tau f')',\qquad
p_\tau(x)=x(1-\tau x),\qquad
w(x)=\frac2{1-x^2},
\tag{7}
$$

with zero logarithmic flux at zero and vanishing endpoint value at one. Its inverse on \(L^2((0,1),w\,dx)\) has kernel

$$
K_\tau(x,y)=
\int_{\max(x,y)}^1\frac{ds}{s(1-\tau s)}.
\tag{8}
$$

The factorization

$$
K_\tau=T^*M_{(1-\tau s)^{-1}}T,
\qquad
(Tf)(s)=s^{-1/2}\int_0^s w(y)f(y)\,dy,
$$
$$
\|T\|_{\mathrm{HS}}^2=\frac{\pi^2}{4}=:L_0
\tag{9}
$$

makes this a holomorphic trace-class family for \(\tau\notin[1,\infty)\). The canonical real-parameter Fredholm identity continues on this domain. In particular, throughout \(\mathcal D\),

$$
\Delta_m(h)=\det(I-hK_\tau)
=\prod_j\left(1-\frac h{\alpha_j}\right),
$$
$$
C_m(h)=\det(I+hK_{-\tau})
=\prod_j\left(1+\frac h{\beta_j}\right).
\tag{10}
$$

The products include algebraic multiplicity and converge absolutely locally in \(h\). Their normalization has no additional exponential factor; see [the canonical Fredholm construction](complex-gap-real-spectral-product.md#holomorphic-determinant-family).

Apply the eigenfunction energy identity in (7). If \(\alpha_j\) is a right eigenvalue, let

$$
N=\int_0^1w|f|^2\,dx,\quad
A=\int_0^1x|f'|^2\,dx,\quad
B=\int_0^1x^2|f'|^2\,dx.
$$

Then \(0<B<A\), and

$$
\alpha_jN=A-(2m-1)B.
$$

Thus every right eigenvalue has the pointwise form

$$
\boxed{\alpha_j=b_j(c_j-m),\qquad b_j>0,\quad c_j>1.}
\tag{11}
$$

The corresponding calculation for \(A_{-\tau}\) gives

$$
\boxed{\beta_j=d_j(m+e_j),\qquad d_j>0,\quad e_j>0.}
\tag{12}
$$

The real quantities in (11)–(12) may depend on the individual eigenfunction and the parameter. No holomorphic labeling or termwise spectral ordering is asserted or needed.

Combining (5), (11), and (12),

$$
\operatorname{Im}\frac h{\alpha_j}
=\frac{v(c_j-c)}{b_j|c_j-m|^2}>0,
$$
$$
\operatorname{Im}\frac h{\beta_j}
=\frac{v(c+e_j)}{d_j|m+e_j|^2}>0.
\tag{13}
$$

This is the additional relative phase information supplied by the differential equation.

## Modulus forces a small spectral parameter

Suppose first that \(u=\operatorname{Re}h\le0\). By (6), \(a\le c<1\). Hence every \(\alpha_j\) has positive real part and negative imaginary part. Consequently

$$
\operatorname{Re}\frac h{\alpha_j}<0,
\qquad
\left|1-\frac h{\alpha_j}\right|>1.
$$

The right product in (10) therefore has modulus greater than one. The nonzero spectrum is nonempty here: \(\operatorname{Re}\tau<1\) makes the real part of the trace integral

$$
\operatorname{tr}K_\tau
=\int_0^1\frac{\log[(1+s)/(1-s)]}{s(1-\tau s)}\,ds
$$

strictly positive, and the trace-class eigenvalue trace formula applies.

If \(u\ge0\), then \(a\ge c>0\). Every \(\beta_j\) instead has positive real and imaginary parts, so

$$
\operatorname{Re}\frac h{\beta_j}>0,
\qquad
\left|1+\frac h{\beta_j}\right|>1.
$$

The complementary product has modulus greater than one; its nonzero spectrum is nonempty by the same trace argument, since \(\operatorname{Re}(-\tau)<1\).

The equality of squares in (2) now gives, in either case,

$$
\boxed{|R|=|C|>1.}
\tag{14}
$$

Thus \(|Z|\le\kappa\) implies

$$
0<|h|<\kappa,
\qquad
\delta:=|h|L_0<\frac1{16}.
\tag{15}
$$

Strictness of the product modulus survives the limit because the Fredholm products converge absolutely and at least one factor is present.

## Controlled argument of one determinant

Choose the determinant whose half-interval inverse has a uniform bound:

$$
D=
\begin{cases}
\Delta_m(h),& a\le1/2,\\
C_m(h),& a\ge1/2.
\end{cases}
\tag{16}
$$

For the first choice \(\operatorname{Re}\tau\le0\); for the second \(\operatorname{Re}(-\tau)\le0\). Equation (9) therefore gives

$$
\|K_{\rm chosen}\|_1\le L_0,
\qquad
\sum_j\operatorname{Re}\frac1{\xi_j}
=\operatorname{Re}\operatorname{tr}K_{\rm chosen}
\le L_0,
\tag{17}
$$

where \(\xi_j=\alpha_j\) or \(\beta_j\) accordingly. All the real parts in this sum are positive.

The relative phase in (13) can be bounded by this same sum. If \(a\le1/2\), then

$$
c_j-c<2(c_j-a),
\qquad
\operatorname{Im}\frac h{\alpha_j}
\le2v\operatorname{Re}\frac1{\alpha_j}.
$$

If \(a\ge1/2\), then

$$
c+e_j<2(a+e_j),
\qquad
\operatorname{Im}\frac h{\beta_j}
\le2v\operatorname{Re}\frac1{\beta_j}.
\tag{18}
$$

Every chosen factor has the form \(1\mp\omega_j\), with
\(|\omega_j|\le |h|\|K_{\rm chosen}\|\le\delta<1/16\).
It has positive real part, so its argument can be taken continuously from one. Equations (13), (17), and (18) give an absolutely convergent argument \(\Theta=\arg D\), normalized at \(h=0\), with

$$
|\Theta|
\le\frac1{1-\delta}
\sum_j\operatorname{Im}\omega_j
\le\frac{2vL_0}{1-\delta}.
\tag{19}
$$

Let \(\theta=\arg h\in(0,\pi)\). Since \(v=|h|\sin\theta\),

$$
2|\Theta|
\le\frac{4\delta}{1-\delta}\sin\theta
<\frac4{15}\sin\theta
<\min\{\theta,\pi-\theta\}.
\tag{20}
$$

For either choice in (16), \(hD^2=Z\), because \(R^2=C^2\) and \(R=-\Delta_m\). Therefore

$$
0<\theta+2\Theta<\pi,
$$

which proves \(\operatorname{Im}Z>0\) and establishes (4).

## Scope of the exclusion

The two higher targets require \(Z=-\kappa\). Equation (4) excludes the zero short-pair class on the upper side, namely \(\chi_1\). Marked conjugation excludes \(\chi_2\) on the lower side. On the real interval \(0<m<1\), both classes were already excluded by [the real spectral-product theorem](complex-gap-real-spectral-product.md).

Thus any remaining nonreal higher target must have the nonzero short-pair assignment:

| Modulus side | Only class not excluded here | Direct short-pair value |
|---|---|---|
| \(\operatorname{Im}m>0\) | \(\chi_2=(3,1,2)\) | \(\pm i/(2\pi)\) |
| \(\operatorname{Im}m<0\) | \(\chi_1=(3,1,3)\) | \(\pm i/(2\pi)\) |

For these nonzero values, the scalar solution does not have Dirichlet data at both short endpoints. The energy identity (5) is therefore unavailable. This is the remaining structural gap, rather than a failure of the canonical determinant normalization.

The strict use of \(t=\operatorname{Im}m>0\) also explains compatibility with the real negative-lip target sequence: the phase estimate becomes non-strict when \(t=0\), and that boundary sequence is not excluded.
