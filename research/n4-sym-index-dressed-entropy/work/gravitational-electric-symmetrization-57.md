# Global electric symmetrization of the gravitational pressure

Date: 2026-10-27. Batch 57, baseline `35a9ac0`. At the original chemical weights \(\beta(c)=(c,c,c,c/17)\), every positive gravitational entropy-minus-cost value is improved or preserved by equalizing the three electric angles. This is a global reduction on the original regular sheet, rather than a restriction to an equal-flavor ansatz. For each common electric angle, the positive-pressure spin maximum is unique and is specified by a quartic equation. The full gravitational pressure consequently reduces to a one-variable maximum on a compact interval.

The result sharpens the variational problem beyond the [ratio threshold](one-nome-gravitational-threshold-56.md). It does not evaluate the index integral or establish a coefficient entropy. The remaining scalar maximization is explicit below; uniqueness of its electric maximum is not asserted here. The [exploration entry](../ENTRY.md) was read in full. The style-markdown skill is used. No old certificate or independent review was run.

## Original angular functional

Let

\[
u=\frac1{17},\qquad v=\frac{50}{17},\qquad u+v=3.
\tag{1}
\]

By the original-sheet angle lemma in [the pressure comparison](four-phase-gravitational-pressure-56.md), every regular core has positive angles satisfying

\[
\theta_1+\theta_2+\theta_3+\psi_1+\psi_2=\pi,
\qquad
s=\frac{\sin\theta_1\sin\theta_2\sin\theta_3}
{2\sin\psi_1\sin\psi_2}>0,
\]
\[
q_i=s\cot\theta_i,\qquad j_a=s\cot\psi_a,
\qquad A(b)=s^2.
\tag{2}
\]

Conversely these formulas give a regular core for every such angle tuple. Indeed the angle sum and displayed scale imply the exact original complex sheet identity. Every pairwise charge sum is strictly positive because its two angles sum to less than \(\pi\). Also \(\sum_i\cot\theta_i>0\), since the electric-angle sum is less than \(\pi\), so the remaining positive-sheet condition holds. The parametrization therefore retains the original nonhomogeneous sheet and permits negative individual charges.

The actual entropy-minus-cost functional is

\[
\Phi_c(\boldsymbol\theta,\boldsymbol\psi)
=s\left[2\pi-c\left(
\sum_{i=1}^3\cot\theta_i+u\cot\psi_1+v\cot\psi_2
\right)\right].
\tag{3}
\]

All five dressing costs are positive. Approximating a regular core by arbitrarily small strictly positive dressing puts its quotient charge in \(\mathscr D\). Conversely every feasible dressed pair has entropy-minus-cost no larger than that of its core, and points of \(\overline B\) are limits of regular cores. Consequently

\[
\boxed{
\mathcal P_{\mathrm{grav}}(c)
=\sup_{\alpha\in\mathscr D}
\{\widehat s_{\mathrm{dress}}(\alpha)-\beta(c)\cdot\alpha\}
=\sup_{b\in B}\Phi_c(b).
}
\tag{4}
\]

The common supremum is at least zero by the small-core limit. Formula (4) is an equality of suprema; a maximizing undressed quotient need not itself be used as a fixed interior witness.

## Exact pair averaging

Fix the spin angles and the third electric angle \(a=\theta_3\). Write

\[
\theta_1+\theta_2=2h,\qquad
T=\sin\theta_1\sin\theta_2,
\qquad
H=2\pi-c(u\cot\psi_1+v\cot\psi_2).
\tag{5}
\]

Here \(0<2h<\pi\), \(0<a<\pi\), and

\[
2\sin\psi_1\sin\psi_2\,\Phi_c
=T\{H\sin a-c\cos a\}-c\sin a\sin(2h).
\tag{6}
\]

This follows from
\(T(\cot\theta_1+\cot\theta_2)=\sin(2h)\).
If \(\Phi_c>0\), the last term of (6) is strictly negative, hence

\[
K:=H\sin a-c\cos a>0.
\tag{7}
\]

Replacing \(\theta_1,\theta_2\) by their average preserves the angle sum and raises \(T\) to \(\sin^2h\). Since

\[
\sin^2h-T
=\sin^2\!\left(\frac{\theta_1-\theta_2}{2}\right),
\]

the complete functional changes by the exact amount

\[
\boxed{
\Phi_c(h,h,a;\boldsymbol\psi)
-\Phi_c(\theta_1,\theta_2,a;\boldsymbol\psi)
=\frac{K}{2\sin\psi_1\sin\psi_2}
\sin^2\!\left(\frac{\theta_1-\theta_2}{2}\right).
}
\tag{8}
\]

Thus every unequal pair can be averaged strictly upward whenever the starting pressure is positive. No assertion about the sign of \(H\) alone is needed, and the factor \(s\) is changed exactly as required by the original sheet.

Repeatedly average a largest and a smallest electric angle. The electric sum stays fixed; the variance about their common mean decreases by half the squared difference of the averaged pair. The variance therefore tends to zero. Positivity is retained at every step, so (7) applies throughout. Continuity at the limiting triple gives, with \(t=(\theta_1+\theta_2+\theta_3)/3\),

\[
\boxed{
\Phi_c(\boldsymbol\theta,\boldsymbol\psi)>0
\quad\Longrightarrow\quad
\Phi_c(\boldsymbol\theta,\boldsymbol\psi)
\le\Phi_c(t,t,t;\boldsymbol\psi).
}
\tag{9}
\]

If the initial triple is unequal, the inequality is strict. In particular every positive global maximizer has equal electric charges as well as equal electric angles. Points with nonpositive pressure do not affect a positive supremum.

## Rational spin coordinate

Set

\[
0<t<\frac\pi3,\qquad
\Psi=\psi_1+\psi_2=\pi-3t,
\qquad
r=\sin\Psi\,(\cot\psi_1-\cot\Psi)>0.
\tag{10}
\]

The coordinate \(r\) parametrizes every split \(0<\psi_1<\Psi\) exactly once. The corresponding cotangents are

\[
\cot\psi_1=\frac{\cos\Psi+r}{\sin\Psi},
\qquad
\cot\psi_2=\frac{\cos\Psi+r^{-1}}{\sin\Psi},
\]
\[
\frac1{\sin\psi_1\sin\psi_2}
=\frac{r+r^{-1}+2\cos\Psi}{\sin^2\Psi}.
\tag{11}
\]

For the electric coordinate define

\[
\begin{gathered}
x=\cos t\in(1/2,1),\qquad D=4x^2-1,\qquad
S=\sqrt{1-x^2}\,D=\sin3t,\\
d=-2\cos3t=-2x(4x^2-3),
\qquad B_c(x)=\frac{2\pi}{c}S-6x.
\end{gathered}
\tag{12}
\]

Using \(3(\cot t-\cot3t)=6\cos t/\sin3t\) and \(u+v=3\), the full regular-sheet functional becomes

\[
\boxed{
\Phi_c(x,r)
=\frac{c}{2D^3}
\bigl(r+r^{-1}+d\bigr)
\bigl(B_c(x)-ur-v/r\bigr).
}
\tag{13}
\]

The first factor in parentheses is strictly positive, since \(-2<d<2\). Positive pressure at this electric coordinate exists if and only if

\[
B_c(x)>\chi:=2\sqrt{uv}=\frac{2\sqrt{50}}{17}.
\tag{14}
\]

When (14) holds, the positive spin interval is

\[
r_-(x)<r<r_+(x),
\qquad
r_\pm(x)=
\frac{B_c(x)\pm\sqrt{B_c(x)^2-4uv}}{2u}.
\tag{15}
\]

The two roots have product \(v/u=50\). This positivity condition is the same sharp ratio comparison that produced \(c_*\), but the prefactor in (13) retains the scale of the core, so it now governs the full Legendre value.

## Unique spin maximum

For \(r>1\), replacing \(r^{-1}\) by \(r\) leaves the first parenthesis in (13) unchanged and increases the second by
\((v-u)(r-r^{-1})>0\).
Every positive global spin maximum therefore lies in \(r\ge1\).

On that half-line put

\[
z=r+r^{-1}\ge2,
\qquad a=\frac{u+v}{2},\qquad b=\frac{v-u}{2}>0,
\]
\[
H_x(z)=B_c(x)-az+b\sqrt{z^2-4}.
\tag{16}
\]

The numerator being maximized is \(G_x(z)=(z+d)H_x(z)\). For \(z>2\),

\[
H_x'(z)=-a+\frac{bz}{\sqrt{z^2-4}},
\qquad
H_x''(z)=-\frac{4b}{(z^2-4)^{3/2}}<0.
\tag{17}
\]

The derivative vanishes once, at

\[
z_0=\frac{u+v}{\sqrt{uv}},
\qquad r_0=\sqrt{v/u}=\sqrt{50},
\qquad H_x(z_0)=B_c(x)-\chi>0.
\tag{18}
\]

Where \(H_x>0\) and \(z\le z_0\), one has \(G_x'>0\). For every \(z>z_0\),

\[
G_x''(z)=2H_x'(z)+(z+d)H_x''(z)<0.
\tag{19}
\]

At \(z_0\), \(G_x'=H_x(z_0)>0\); at the upper zero of \(H_x\), \(G_x'<0\). Thus there is precisely one maximizing spin value, strictly above \(r_0\) and below \(r_+(x)\). In the original rational spin coordinate it is the unique root with \(r>\sqrt{50}\) of

\[
\boxed{
2u r^4-(B_c(x)-ud)r^3+(B_c(x)-vd)r-2v=0.
}
\tag{20}
\]

The uniqueness extends to the whole half-line \(r>\sqrt{50}\): (19) persists after \(H_x\) becomes negative, so its derivative cannot turn upward again. Denote this root by \(r_c(x)\). Its strict second derivative also gives smooth, indeed real-analytic, dependence on every interior parameter satisfying (14).

## One-variable global maximum

For \(0<c<c_*\), the positive set (14) is a single interval \((x_-(c),x_+(c))\) compactly contained in \((1/2,1)\). Here is a direct check of connectedness. The function \(S\) in (12) satisfies

\[
S'(x)=\frac{3x(3-4x^2)}{\sqrt{1-x^2}},
\qquad
S''(x)=\frac{24x^4-36x^2+9}{(1-x^2)^{3/2}}.
\tag{21}
\]

Its second derivative changes sign once on \((1/2,1)\), at \(x^2=(3-\sqrt3)/4\), from positive to negative. Also
\(B_c'(1/2)=4\pi\sqrt3/c-6>0\), because \(c<c_*<1.07<2\pi/\sqrt3\). Therefore \(B_c'\) first increases and then strictly decreases to a negative limit, crossing zero exactly once. Both endpoint values \(B_c(1/2)=-3\) and \(B_c(1)=-6\) lie below \(\chi\). The established threshold theorem ensures that the maximum exceeds \(\chi\) precisely in the range now considered.

At either endpoint of the positive interval, both roots in (15) tend to \(\sqrt{50}\), and the maximum in (13) tends to zero. Equations (4), (9), and (20) therefore prove the exact reduction

\[
\boxed{
\mathcal P_{\mathrm{grav}}(c)
=\max_{x\in[x_-(c),x_+(c)]}
\frac{c}{2(4x^2-1)^3}
\bigl(r_c(x)+r_c(x)^{-1}+d(x)\bigr)
\bigl(B_c(x)-ur_c(x)-v/r_c(x)\bigr)>0,
}
\tag{22}
\]

where the expression is extended by zero at the endpoints. A positive maximum occurs in the interior and corresponds to an actual regular core with three equal electric charges. For \(c\ge c_*\), the pressure is zero by the earlier global threshold theorem.

For a direct scalar stationarity calculation, write
\(A_x=r+r^{-1}+d\) and \(H_x=B_c-ur-v/r\) at the unique root (20). The envelope derivative vanishes precisely when

\[
\boxed{
d'(x)H_x+A_xB_c'(x)
-\frac{24x}{4x^2-1}A_xH_x=0,
\qquad d'(x)=-6(4x^2-1).
}
\tag{23}
\]

No derivative of \(r_c\) is required because the spin derivative already vanishes. Equations (20) and (23), together with the compact domain above, give a global scalar optimization interface. This note does not claim a unique electric stationary point or assign a numerical value to (22). It establishes that such an optimization computes the full gravitational comparison, with unequal electric cores and all possible individual-charge signs already accounted for.
