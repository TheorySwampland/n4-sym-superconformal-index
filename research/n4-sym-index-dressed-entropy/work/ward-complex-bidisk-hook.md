# Full hook norm on a complex parameter bidisk

The complete hook integral is bounded uniformly in rank on every centered parameter bidisk \(Q^2+U^2<1\), with real thermal \(h\) and a complex hook-source disk of radius proportional to \(1-h\). The explicit slope is \(\cos(\arcsin Q+\arcsin U)\). On \(Q^2+U^2\le3/4\), the universal source radius is \((1-h)/4\).

After summing the whole grand series and retaining the scalar factor, this gives a joint \((\xi,q,u,z)\) coefficient norm bounded by a fixed constant times \(\mathcal Z(h)\). The thermal variable is evaluated real; no absolute \(h\)-coefficient norm follows. These are new deductions awaiting independent review.

## Mode geometry

Fix \(0<h<1\), \(0\le Q,U<1\), and \(Q^2+U^2<1\). Set

$$
\kappa_m=\delta(Q^m,U^m),\qquad
\delta(x,y)=
\begin{cases}
(1-x)(1-y),&x+y\le1,\\[2pt]
(1-x^2-y^2)/2,&x+y\ge1,
\end{cases}
\tag{1}
$$

$$
c_m=\cos(\arcsin Q^m+\arcsin U^m),\qquad c=c_1>0.
\tag{2}
$$

The exact minimization recorded in [ward-finite-time.md](ward-finite-time.md#diagonal-estimate-uniform-in-rank) gives

$$
\operatorname{Re}M_m\ge\kappa_m>0,\qquad
M_m=(1-q^m)(1-u^m),\qquad |q|\le Q,\quad |u|\le U.
$$

The disk geometry of \(1-q^m\) also gives

$$
|\arg M_m|\le\arcsin Q^m+\arcsin U^m,
\qquad
\operatorname{Re}M_m\ge c_m|M_m|.
\tag{3}
$$

Both \(c_m\ge c\) and \(0<\kappa_m\le1\) hold.

Retain the complete hook activity

$$
A_m=h^m(1-(-z)^m),\qquad
a_m=1-\frac{M_m}{1-A_m}.
\tag{4}
$$

If

$$
\boxed{|z|\le c(1-h),}
\tag{5}
$$

then

$$
\boxed{\operatorname{Re}a_m\le1-\kappa_m\qquad(m\ge1).}
\tag{6}
$$

To prove this, put \(D=1-h^m>0\), \(e=h^m|z|^m\), and \(E=(-hz)^m\). Since \(c^m\le c_m\) and \((1-h)^m\le1-h^m\), equation (5) implies \(e\le h^mc_mD<D\). The reciprocal-disk identity is

$$
\min_{|E|\le e}\operatorname{Re}\frac{M}{D+E}
=\frac{D\operatorname{Re}M-e|M|}{D^2-e^2}.
\tag{7}
$$

By (3), its numerator is at least

$$
D\operatorname{Re}M_m(1-h^m)=D^2\operatorname{Re}M_m.
$$

Its denominator is at most \(D^2\). Thus the left side of (7) is at least \(\operatorname{Re}M_m\ge\kappa_m\), proving (6). The proof retains every mode and the whole source denominator.

## Uniform rank bound

Let \(I_N\) be the exact finite-rank term in [ward-hook-resummation.md](ward-hook-resummation.md#all-parameter-normal-ordering):

$$
I_N(h,z;q,u)
=\mathbb E_{U(N)}
\exp\left(\sum_{m\ge1}\frac{a_m}{m}|\operatorname{Tr}U^m|^2\right),
\qquad I_0=1.
\tag{8}
$$

Haar character orthogonality gives the Gaussian moment envelope

$$
\mathbb E_{U(N)}
\exp\left(\sum_{m\ge1}\frac{\gamma_m}{m}|\operatorname{Tr}U^m|^2\right)
\le\prod_{m\ge1}(1-\gamma_m)^{-1}
$$

for nonnegative \(\gamma_m<1\) with a convergent product. Apply it with \(\gamma_m=1-\kappa_m\) and use (6). Since \(1-\kappa_m\) decays geometrically,

$$
\boxed{
|I_N(h,z;q,u)|
\le B(Q,U):=\prod_{m\ge1}\kappa_m^{-1}<\infty
}
\tag{9}
$$

for every rank \(N\), all \(0<h<1\), and the whole centered source disk (5). This is an estimate of the completed signed integral, obtained from the full Gaussian moment envelope; no bound of the individual traces by \(N\) is used.

On the compact bidisk family \(Q^2+U^2\le3/4\),

$$
c=\sqrt{(1-Q^2)(1-U^2)}-QU
\ge1-Q^2-U^2\ge\frac14.
\tag{10}
$$

The first inequality follows after squaring from
\((1-Q^2-U^2)(Q-U)^2\ge0\). Equality in the final bound occurs in the explicit slope formula at \(Q=U=\sqrt{3/8}\). Thus the radius \((1-h)/4\) is uniform across that whole family.

The prefactor can also be uniform there. Put \(r_0=\sqrt3/2\). Formula (1) gives \(\kappa_1\ge1/8\), while for \(m\ge2\),

$$
Q^m+U^m\le(Q^2+U^2)^{m/2}\le r_0^m<1,
\qquad
\kappa_m=(1-Q^m)(1-U^m)\ge1-r_0^m.
$$

Consequently

$$
\boxed{
B(Q,U)\le B_0:=8\prod_{m\ge2}(1-r_0^m)^{-1}<\infty.
}
\tag{11}
$$

In particular, the result includes \(Q=U=0.6\), outside the activity-triangle condition \(Q+U+QU<1\).

## Joint coefficient norm

Choose fixed inner and outer radii

$$
0\le Q<Q_+<1,\qquad 0\le U<U_+<1,\qquad Q_+^2+U_+^2<1,
$$

and fixed slopes \(0\le c_-<c_+\le c(Q_+,U_+)\). For each \(0<h<1\), put

$$
T_-=c_-(1-h),\qquad T_+=c_+(1-h),
$$

$$
\mathfrak D=
\left[
\left(1-\frac{Q^2}{Q_+^2}\right)
\left(1-\frac{U^2}{U_+^2}\right)
\left(1-\frac{c_-^2}{c_+^2}\right)
\right]^{-1/2}.
\tag{12}
$$

Zero inner radii cause no problem; take positive outer radii. Parseval on the outer \(q,u,z\) torus, followed by Cauchy–Schwarz for the inner coefficient sum, converts (9) into

$$
\boxed{
\|I_N(h,\cdot;\cdot,\cdot)\|_{Q,U,T_-}
\le B(Q_+,U_+)\mathfrak D,
}
\tag{13}
$$

uniformly in \(N\) and \(h\). The norm is centered at \(q=u=z=0\); it is not merely a local parameter norm. The source-radius ratio in (12) is \(c_-/c_+\), so its cost does not deteriorate as \(h\uparrow1\).

The full trace is

$$
\mathcal T
=1+(1+z)\mathcal H
=Z_A R_\infty\sum_{N\ge0}\xi^NI_N,
\qquad
R_\infty=(\xi;q)_\infty(\xi u;u)_\infty.
\tag{14}
$$

For \(0\le\rho<1\),

$$
\|R_\infty\|_{\rho,Q,U}
\le J(\rho;Q,U)
:=(-\rho;Q)_\infty(-\rho U;U)_\infty.
$$

The thermal factor must be estimated at real \(h\) before replacing its source radius by a larger scalar. Direct expansion gives

$$
\begin{aligned}
\|Z_A\|_{T_-}
&\le\prod_{m\ge1}\frac1{1-h^m-(hT_-)^m}\\
&=\mathcal Z(h)
\prod_{m\ge1}
\left(1-\frac{(hT_-)^m}{1-h^m}\right)^{-1}
\le\mathcal Z(h)\mathcal Z(c_-),
\end{aligned}
\tag{15}
$$

because \((hT_-)^m/(1-h^m)\le c_-^m\). This preserves the exact leading partition pressure.

Combining (13)–(15) and summing the full grand series proves

$$
\boxed{
\|\mathcal T(h,\cdot;\cdot,\cdot,\cdot)\|_{\rho,Q,U,T_-}
\le
\frac{J(\rho;Q,U)B(Q_+,U_+)\mathfrak D\mathcal Z(c_-)}
{1-\rho}\,\mathcal Z(h).
}
\tag{16}
$$

All scalar and lower-rank terms remain in (16). There is no division by a possibly vanishing finite-rank integral.

For the hook generating function itself, division by \(1+z\) is legitimate in the source Wiener algebra, since \(T_-\le c_-<1\). Thus, with the constant in (16) denoted \(K\),

$$
\boxed{
\|\mathcal H(h,\cdot;\cdot,\cdot,\cdot)\|_{\rho,Q,U,T_-}
\le\frac{K\mathcal Z(h)+1}{1-c_-}.
}
\tag{17}
$$

If the outer bidisk satisfies \(Q_+^2+U_+^2\le3/4\), take \(c_+=1/4\), any fixed \(c_-<1/4\), and replace \(B(Q_+,U_+)\) by the numerical constant \(B_0\). The remaining prefactor depends only on fixed radius ratios, \(\rho,Q,U,c_-\), and not on \(h\) or rank.

## Thermal limitation

The bound in (16) is a genuine joint \(\xi,q,u,z\) Taylor coefficient estimate, with \(h\) evaluated real. In a coefficient such as \([\xi^nq^au^bz^\ell]\mathcal T(h)\), cancellation between different powers of \(h\) remains possible. Accordingly (16) does not bound the joint \(\xi,q,u,z,h\) Wiener norm and does not justify extraction of an external degree by a circle \(|h|=H\).

The proof of (7) uses \(D=1-h^m>0\). Its conclusion is not available on the full complex \(h\)-circle. Controlling that circle after signed recombination remains the next step; no such extension is asserted here.
