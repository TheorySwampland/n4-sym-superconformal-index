# Limitation of the passive-pencil argument

Date: 2026-10-20. This note gives an exact finite-dimensional model satisfying the joint positive-kernel identity, complementary Fredholm determinant normalization, the physical inverse-trace bound at \(\tau=0\), and all three target equations in the remaining opposite-sign sector. It shows that this subset of passivity and determinant arguments cannot by itself exclude the target. It is not a counterexample to the actual ODE: the model does not satisfy the physical zero-energy Weyl normalization or the global square identity.

Write

$$
\kappa=\frac1{4\pi^2}.
$$

The model has

$$
H_\tau(h)=i\pi,\qquad
R_\tau(h)^2=C_\tau(h)^2,\qquad
hC_\tau(h)^2=-\kappa,
\tag{1}
$$

while

$$
|\operatorname{Re}\tau|<\frac14,\qquad
\operatorname{Im}\tau<0<\operatorname{Im}h,\qquad
|h|>\kappa,\qquad
|R_\tau(h)|=|C_\tau(h)|<1.
\tag{2}
$$

Thus it also respects the strict necessary conditions already proved in [the uniform Weyl-sector result](complex-gap-uniform-weyl-sector.md).

## Exact parameter

Put

$$
\lambda=1+\sqrt2,\qquad
\zeta=e^{3\pi i/4}.
$$

Let \(r>0\) be the unique solution of

$$
15\arctan(\lambda r)+17\arctan r=\frac{\pi}{2}.
\tag{3}
$$

The left side is strictly increasing, starts at zero, and eventually exceeds \(\pi/2\), so this definition is unambiguous. The inequalities

$$
x-\frac{x^3}{3}<\arctan x<x\qquad(x>0)
$$

give the convenient bounds

$$
\boxed{\frac1{34}<r<\frac1{33}.}
\tag{4}
$$

For completeness, at \(r=1/34\) the left side of (3) is less than

$$
\frac{32+15\sqrt2}{34}
<\frac{745}{476}
<\frac{157}{100}
<\frac{\pi}{2}.
$$

Here \(\sqrt2<99/70\) was used. At \(r=1/33\), it is greater than

$$
\frac{32+15\sqrt2}{33}
-\frac{122+75\sqrt2}{3\cdot33^3}
>
\frac{53}{33}-\frac{469}{6\cdot33^3}
>\frac85>\frac{\pi}{2},
$$

using \(7/5<\sqrt2<3/2\).

Define

$$
t=\frac{1+r}{1-r},\qquad
z=\frac{1+it}{1-it},\qquad
u=\frac{i\zeta-t}{i\zeta+t},\qquad
c=\frac{1+z}{1+u},
\tag{5}
$$

and

$$
F=(z-u)c^{16}.
\tag{6}
$$

In particular,

$$
\frac{35}{33}<t<\frac{17}{16},\qquad
|z|=1,\qquad
\mu:=\operatorname{Im}z=\frac{2t}{1+t^2}>0.
\tag{7}
$$

The important exact phase is

$$
\boxed{F<0.}
\tag{8}
$$

Direct substitution into (5) gives

$$
z-u=\frac{2t(1-\zeta)}{(1-it)(t+i\zeta)},\qquad
c=\frac{t+i\zeta}{i\zeta(1-it)}.
$$

Since \((i\zeta)^{16}=1\),

$$
F=\frac{2t(1-\zeta)(t+i\zeta)^{15}}{(1-it)^{17}}.
\tag{9}
$$

Use the continuous arguments for \(t>1\):

$$
\arg(1-\zeta)=-\frac{\pi}{8},
$$
$$
\arg(t+i\zeta)
=-\frac{3\pi}{8}+\arctan(\lambda r),
$$
$$
\arg(1-it)=-\frac{\pi}{4}-\arctan r.
$$

The middle formula follows either from the tangent subtraction formula or from the angle at \(t=1\) and \(r=(t-1)/(t+1)\). Equation (3) now gives the argument of (9):

$$
\arg F
=-\frac{3\pi}{2}
+15\arctan(\lambda r)+17\arctan r
=-\pi.
$$

None of its factors vanishes, proving (8).

## Passive pencil

Fix the positive real constants

$$
a=\frac{\kappa}{-F},\qquad
b=\frac9{10}a,\qquad
W=\pi a\mu.
\tag{10}
$$

On \(\mathbb C^8\), let

$$
A_0=aI_8,\qquad B=bI_8,
$$

and fix a vector \(v\) with \(v^*v=W\), for example \(v=\sqrt W\,e_1\). Thus

$$
0<B<A_0.
$$

For variable parameters \(\tau,h\), define

$$
M_\tau(h)=v^*(A_0-\tau B-hI_8)^{-1}v,
$$
$$
H_\tau(h)=M_\tau(h)-M_{-\tau}(-h),
\tag{11}
$$

and the complementary Fredholm determinants

$$
R_\tau(h)
=-\det\!\left(I_8-h(A_0-\tau B)^{-1}\right),
$$
$$
C_\tau(h)
=\det\!\left(I_8+h(A_0+\tau B)^{-1}\right).
\tag{12}
$$

All inverses below exist at the constructed target.

The target parameters are

$$
\tau_*=\frac{10}{9}u,\qquad
h_*=a(z-u).
\tag{13}
$$

Consequently

$$
b\tau_*=au,\qquad h_*+b\tau_*=az.
$$

Because \(|z|=1\) and \(\operatorname{Im}z=\mu>0\),

$$
\begin{aligned}
H_{\tau_*}(h_*)
&=\frac Wa\left(\frac1{1-z}-\frac1{1+z}\right)\\
&=\frac Wa\frac{2z}{1-z^2}
=\frac{iW}{a\mu}
=i\pi.
\end{aligned}
\tag{14}
$$

The scalar factors in (12) obey

$$
p_-:=1-\frac{h_*}{a-b\tau_*}
=\frac{1-z}{1-u},\qquad
p_+:=1+\frac{h_*}{a+b\tau_*}
=\frac{1+z}{1+u}=c.
$$

Furthermore,

$$
\frac{p_-}{p_+}
=\frac{1-z}{1+z}\frac{1+u}{1-u}
=(-it)\frac{i\zeta}{t}
=\zeta.
$$

Since \(\zeta^8=1\), this gives

$$
R_{\tau_*}(h_*)=-c^8,\qquad
C_{\tau_*}(h_*)=c^8.
\tag{15}
$$

In particular their squares agree, and (6), (10) give the required amplitude exactly:

$$
h_*C_{\tau_*}(h_*)^2
=a(z-u)c^{16}
=aF=-\kappa.
\tag{16}
$$

## Sector and trace bound

Write

$$
D=t^2-\sqrt2t+1.
$$

The explicit value of \(u\) is

$$
u=\frac{1-t^2-i\sqrt2t}{D}.
\tag{17}
$$

For \(1<t<17/16\), one has \(D>2-\sqrt2\). Hence

$$
|\operatorname{Re}\tau_*|
=\frac{10}{9}\frac{t^2-1}{D}
<
\frac{10}{9}\frac{33/256}{2-\sqrt2}
<\frac14.
\tag{18}
$$

Equation (17) gives \(\operatorname{Im}u<0\), whereas \(\operatorname{Im}z>0\). Thus

$$
\operatorname{Im}\tau_*<0,\qquad
\operatorname{Im}h_*=a(\operatorname{Im}z-\operatorname{Im}u)>0.
\tag{19}
$$

The amplitude is strictly smaller than one because

$$
|c|^2
=\frac{t^2-\sqrt2t+1}{1+t^2}
=1-\frac{\sqrt2t}{1+t^2}
<\frac13.
\tag{20}
$$

For the last inequality, \(t/(1+t^2)\) decreases on this interval, and its endpoint value is \(272/545\); already \((7/5)(272/545)>2/3\). It follows that

$$
0<|C_{\tau_*}(h_*)|=|c|^8<1,\qquad
|h_*|=\frac{\kappa}{|C_{\tau_*}(h_*)|^2}>\kappa.
\tag{21}
$$

The physical trace budget at \(\tau=0\) also holds:

$$
\boxed{\operatorname{tr}A_0^{-1}<\frac{\pi^2}{4}.}
\tag{22}
$$

Indeed,

$$
|u|^2
=\frac{t^2+\sqrt2t+1}{D}<9
$$

by the interval (7), so \(|z-u|<4\). Combining this with (20),

$$
|F|=|z-u|\,|c|^{16}
<\frac4{3^8}.
$$

Therefore

$$
\operatorname{tr}A_0^{-1}
=\frac8a
=32\pi^2|F|
<\frac{128\pi^2}{6561}
<\frac{\pi^2}{4}.
\tag{23}
$$

The same model even satisfies the corresponding uniform trace-norm estimate throughout the strip:

$$
\|(A_0-\tau B)^{-1}\|_1
=\frac{8/a}{|1-\tfrac9{10}\tau|}
\le
\frac{\operatorname{tr}A_0^{-1}}{1-\tfrac9{10}\rho}
<
\frac{\pi^2}{4(1-\rho)}
$$

for \(|\operatorname{Re}\tau|\le\rho<1\). The complementary inverse satisfies the same estimate.

Only for orientation, the exact construction gives approximately

$$
\tau_*=-0.22310735-2.66653996i,\qquad
\frac{h_*}{\kappa}=744.00984+17837.63846i,
$$
$$
|C_{\tau_*}(h_*)|=0.00748415,\qquad
\operatorname{tr}A_0^{-1}=0.06016635.
$$

The proof uses the exact phase equation and interval bounds, not these numerical values.

## Positive kernel and symmetry

The model preserves the full two-parameter Gram-kernel identity, rather than only its scalar diagonal consequence. For \(x=(\tau,h)\), put

$$
Q_+(x)=(A_0-\tau B-hI_8)^{-1}v,\qquad
Q_-(x)=(A_0+\tau B+hI_8)^{-1}v.
$$

For \(y=(\sigma,k)\), define the positive kernels

$$
\mathcal N(x,y)
=Q_+(y)^*Q_+(x)+Q_-(y)^*Q_-(x),
$$
$$
\mathcal B(x,y)
=Q_+(y)^*BQ_+(x)+Q_-(y)^*BQ_-(x).
$$

The resolvent identity gives

$$
H_\tau(h)-\overline{H_\sigma(k)}
=(h-\bar k)\mathcal N(x,y)
+(\tau-\bar\sigma)\mathcal B(x,y).
\tag{24}
$$

Here \(\mathcal B=b\mathcal N\), and the Gram matrices of both kernels are positive semidefinite for every finite set of regular parameter pairs. In particular,

$$
\operatorname{Im}H_\tau(h)
=\operatorname{Im}h\,N
+\operatorname{Im}\tau\,B_{\rm diag},
\qquad N>0,\quad B_{\rm diag}=bN>0.
\tag{25}
$$

There are no resolvent poles on the product of the two upper half-planes. On that product, (25) has positive right side, so \(H\) is holomorphic and Pick. At the constructed target, the two terms in (25) have opposite signs, but their sum is positive because

$$
\operatorname{Im}h_*+b\operatorname{Im}\tau_*
=a\operatorname{Im}z>0.
$$

The real coefficients and the complementary definition also give

$$
H_{-\tau}(-h)=-H_\tau(h),\qquad
H_{\bar\tau}(\bar h)=\overline{H_\tau(h)},
\tag{26}
$$

and

$$
R_{-\tau}(-h)=-C_\tau(h),\qquad
C_{-\tau}(-h)=-R_\tau(h),
$$
$$
R_{\bar\tau}(\bar h)=\overline{R_\tau(h)},\qquad
C_{\bar\tau}(\bar h)=\overline{C_\tau(h)}.
\tag{27}
$$

Conjugation therefore produces the target with \(H=-i\pi\) and the reversed opposite-sign sector. Complementation alone reverses \(hC^2\), so it is not asserted to preserve the sign of the prescribed amplitude.

For fixed \(\tau\), both determinants are entire polynomials in \(h\), with

$$
R_\tau(0)=-1,\qquad C_\tau(0)=1.
$$

Thus the construction preserves determinant entirety as well as their normalization and complement relation.

## Missing physical identity

The physical Weyl function has the zero-energy normalization

$$
H_\tau(0)=\log(1+\tau)-\log(1-\tau),
\tag{28}
$$

whereas this model gives

$$
H_\tau(0)
=\frac{2Wb\tau}{a^2-b^2\tau^2}
=\frac{(9\pi/5)\mu\,\tau}{1-(81/100)\tau^2}.
\tag{29}
$$

These are different functions. For example, their derivatives at zero are \(2\) and \((9\pi/5)\mu\), respectively.

More fundamentally, the model does not satisfy the global physical square identity

$$
H_\tau(h)^2+\pi^2
=\frac{C_\tau(h)^2-R_\tau(h)^2}
{hC_\tau(h)^2R_\tau(h)^2}.
\tag{30}
$$

At the selected target, both sides of (30) vanish, but this is only a pointwise consequence of (1). It does not extend to a functional identity.

There is a simple obstruction to imposing (30) on any finite-dimensional resolvent model of this type. For fixed regular \(\tau\), equation (11) gives \(H_\tau(h)=O(1/h)\) as \(h\to\infty\), so the left side of (30) tends to \(\pi^2\). In the present model, \(R_\tau\) and \(C_\tau\) are polynomials of degree eight. The right side is therefore \(O(h^{-17})\) and tends to zero. The same degree comparison applies in any positive finite dimension.

The conclusion is consequently limited and precise: joint Pick positivity, positive complementary pencils, entire Fredholm determinants, the inverse-trace budget, and the three target equations are mutually compatible in the residual sector. An exclusion for the actual ODE must use additional physical structure, such as (28), (30), or the specific differential realization. No counterexample to that ODE has been constructed here.
