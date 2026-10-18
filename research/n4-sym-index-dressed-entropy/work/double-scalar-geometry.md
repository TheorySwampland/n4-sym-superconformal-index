# Geometry with two scalar decays zero

Date: 2026-10-18. This note solves the geometric canonical problem on the face with two electric decay rates zero. The result includes a unique global maximizing core, an exact diagonal parametrization, the formal additive potentials, the phase Hessian, and genuine open four-dimensional regions with two scalar dressings. These are geometric and algebraic statements. They do not prove an index coefficient asymptotic or a nonzero joint scalar residue. The derivation remains subject to independent review.

## Canonical problem

Use the black-hole sheet and projection of [geometry.md](geometry.md):

\[
\begin{gathered}
Q=q_1+q_2+q_3,\quad
K=q_1q_2+q_1q_3+q_2q_3,\quad T=q_1q_2q_3,\\
j=\frac{j_1+j_2}{2},\quad
A=K-j,\quad H=Q+\frac12,\\
F=T+\frac{j_1j_2}{2}-HA=0,\qquad
S=2\pi\sqrt A,\\
\pi(q,j)=(q_1+j_2,q_2+j_2,q_3+j_2,j_1-j_2).
\end{gathered}
\tag{1}
\]

The closure \(\overline B\) obeys all pairwise-sum inequalities. Every positive-entropy point in that closure is regular and has all pairwise inequalities strict, as proved in the continuity section of geometry.md.

Let

\[
(b_1,b_2,b_3,b_p,b_q)=(0,0,a+b,a,b),\qquad a,b>0.
\]

The canonical cost and pressure are

\[
W=a(q_3+j_1)+b(q_3+j_2),\qquad
P(a,b)=\sup_{\overline B}(S-W).
\tag{2}
\]

The variables \(a,b\) are independent coordinates on this face. In the four independent index radii they correspond to \((b_1,b_2,b_3,b_p)=(0,0,a+b,a)\). A nonnegative physical dressing has zero cost precisely when it uses only the first two electric directions.

## Sheet identity and compactness

Set

\[
x=q_3+j_1,\quad y=q_3+j_2,\quad
t=q_1+q_2,\quad z=q_3,\quad D=2t+1.
\]

At a regular core, \(x,y,t>0\). Eliminating the sheet equation gives the exact identities

\[
\boxed{
D(A+z^2)=xy,\qquad
q_1q_2=A-(t+1)z+\frac{x+y}{2}.
}
\tag{3}
\]

For example, write \(u_0=(x+y)/2=z+j\) and \(e=(x-y)/2=(j_1-j_2)/2\). Substitution into (1) gives \(D(A+z^2)=u_0^2-e^2\). In particular,

\[
|z|<u_0,\qquad j=u_0-z<2u_0,
\qquad W\ge2\min(a,b)u_0>\min(a,b)j.
\tag{4}
\]

Thus the sheet restores spin coercivity even though the full pair cone alone does not supply this inequality on the two-zero face.

A direct estimate also gives the necessary entropy coercivity without a separate large-charge theorem. Put \(s=x+y\). Equation (3) and the real-root inequality \(q_1q_2\le t^2/4\) imply

\[
A\le\frac{s^2}{4D},\qquad
A\le\frac{t^2}{4}+\frac{s(t+1)}{2\sqrt D}.
\tag{5}
\]

For \(s\ge1\), use the first bound when \(t>s^{2/3}\) and the second when \(t\le s^{2/3}\). For bounded \(s\), split at \(t=1\). This proves an absolute bound

\[
A\le C(1+s)^{4/3},\qquad
S-W\le C'(1+s)^{2/3}-\min(a,b)s.
\tag{6}
\]

Every positive superlevel \(S-W\ge\varepsilon>0\) therefore has bounded \(s\). Since \(W\ge0\), it also has \(A\ge(\varepsilon/(2\pi))^2\), and the first inequality in (5) bounds \(t\). Equation (3) bounds \(z,q_1q_2\), and hence both electric roots and both spins. Taking the closed superlevel inside \(\overline B\) proves compactness. Its positive entropy places every limit point in the regular sheet.

Full properness would be false. Fix \(u_0>0\), take \(z=0\), \(j_1=j_2=u_0\), and let \(q_1,q_2\) be the positive roots with sum \(t\) and product

\[
q_1q_2=u_0+\frac{u_0^2}{2t+1}.
\]

For sufficiently large \(t\), these are regular cores with fixed cost \((a+b)u_0\), while \(q_1\to\infty\), \(q_2\to0\), and \(A=u_0^2/(2t+1)\to0\). The compactness statement needed here is compactness of positive canonical superlevels.

## Exact threshold

Equation (3) gives \(A<xy\) at every regular core. If \(ab\ge\pi^2\), then

\[
2\pi\sqrt A<2\pi\sqrt{xy}\le ax+by.
\]

The vacuum in the closure has objective zero. Consequently

\[
\boxed{P(a,b)=0\quad\text{when }ab\ge\pi^2.}
\tag{7}
\]

If \(ab<\pi^2\), choose \(q_1=q_2=t/2\), \(q_3=0\), and

\[
j_1=\gamma r,\quad j_2=r/\gamma,\quad
\gamma=\sqrt{b/a},\quad
r^2=(2t+1)\left[\frac{t^2}{4}-\frac{\gamma+\gamma^{-1}}2r\right],
\]

where \(r\) is the positive root. These are regular cores with \(A=r^2/(2t+1)\), so

\[
S-W=2r\left[\frac\pi{\sqrt{2t+1}}-\sqrt{ab}\right]>0
\tag{8}
\]

for sufficiently small positive \(t\). Positive-superlevel compactness now proves that \(P(a,b)>0\) is attained at a regular core whenever \(ab<\pi^2\).

## Unique maximizing core

Every positive canonical maximizer has \(q_1=q_2\). Indeed, fix \(x,y,z\) in (3). The entropy radicand \(A=xy/(2t+1)-z^2\) strictly decreases with \(t\). If \(q_1\ne q_2\), their discriminant is positive, so a small decrease of \(t\) preserves real electric roots, the sheet, and all strict pair inequalities. It fixes the canonical cost and increases entropy, a contradiction.

Write \(q_1=q_2=t/2\). The remaining constrained problem is

\[
A=\frac{t^2}{4}+(t+1)z-\frac{x+y}{2},\quad
C=xy-D(A+z^2)=0,\quad L=t+1+2z.
\tag{9}
\]

The pair inequality \(t/2+z>0\) gives \(L>1\), so \(C_z=-DL\ne0\). Put \(k=\pi/\sqrt A\). The stationary equations \(k\,dA-a\,dx-b\,dy=\lambda\,dC\) first give

\[
\lambda=-\frac{k(t+1)}{DL},\qquad
A=\frac{tz(D+2z)}{2(t+1)},
\]

and then

\[
x=\frac D{t+1}\left[z+\frac{bL}{k}\right],\qquad
y=\frac D{t+1}\left[z+\frac{aL}{k}\right].
\tag{10}
\]

Since \(D+2z>t+1>0\), positive entropy forces \(z>0\). Substituting the sum and product of (10) into (9) yields

\[
\frac{a+b}{k}=\frac{t(t-2z)}{2D},\qquad
\frac{ab}{k^2}=\frac{tz}{2D}.
\tag{11}
\]

In particular, \(0<2z<t\). Introduce

\[
p=\frac{ab}{\pi^2},\qquad R=\frac{(a+b)^2}{ab}\ge4,
\qquad u=t-2z\in(0,t).
\]

The complete scalar system is

\[
\boxed{
R=\frac{tu^2}{(2t+1)(t-u)},\qquad
p=\frac{t+1}{(2t+1)(3t-u+1)}.
}
\tag{12}
\]

For each \(t>0\), the first equation has one root \(u=u_R(t)\in(0,t)\). Implicit differentiation gives

\[
u_R'(t)=\frac{u(2t^2+u)}{t(2t+1)(2t-u)}\in(0,1).
\tag{13}
\]

To see the upper bound, subtract numerator from denominator; the difference decreases with \(u\), vanishes at \(u=t\), and is positive for \(u<t\). Consequently the logarithmic derivative of the second expression in (12) is

\[
\frac1{t+1}-\frac2{2t+1}-\frac{3-u_R'(t)}{3t-u_R(t)+1}<0.
\]

Its limits are \(1\) at \(t\downarrow0\) and \(0\) at \(t\to\infty\). For the second limit, the first equation gives \(u=O(\sqrt t)\). Therefore (12) has exactly one solution for every \(0<p<1\).

Reconstruct the core by

\[
\begin{gathered}
z=\frac{t-u}{2},\quad L=2t-u+1,\quad
A=\frac{t(t-u)(3t-u+1)}{4(t+1)},\quad k=\frac\pi{\sqrt A},\\
q_1=q_2=\frac t2,\qquad q_3=z,\\
j_1=\frac{tz}{t+1}+\frac{(2t+1)Lb}{k(t+1)},\qquad
j_2=\frac{tz}{t+1}+\frac{(2t+1)La}{k(t+1)}.
\end{gathered}
\tag{14}
\]

All five charges are positive. Existence of a positive maximum and uniqueness of its stationary equations prove that (14) is the unique global maximizing core. Its pressure is

\[
\boxed{P(a,b)=\pi\sqrt A\,\frac{2t-u}{3t-u+1}.}
\tag{15}
\]

The nonvanishing derivatives used above also prove real analytic dependence on \((a,b)\) throughout \(a,b>0,\ ab<\pi^2\).

## Formal additive potential

The action and balancing convention are

\[
\mathcal F=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau},\qquad
\Delta_1+\Delta_2+\Delta_3-\sigma-\tau=1.
\tag{16}
\]

Put \(\kappa=\sqrt A\), \(q=t/2\), and

\[
d=\frac{2t-u}{2(3t-u+1)}\in(0,1/3),\qquad
T_c=-d(q-i\kappa).
\]

The maximizing core determines the exact formal potentials

\[
\boxed{
\Delta_1=\Delta_2=d,\quad
\Delta_3=d\frac{q-i\kappa}{z-i\kappa},\quad
\sigma=-d\frac{q-i\kappa}{j_1+i\kappa},\quad
\tau=-d\frac{q-i\kappa}{j_2+i\kappa}.
}
\tag{17}
\]

Substitution of (11)–(14) verifies the balancing equation and

\[
\Im\sigma=\frac a{2\pi},\quad
\Im\tau=\frac b{2\pi},\quad
\Im\Delta_3=\frac{a+b}{2\pi},\qquad
\mathcal F=-2\pi iT_c,\quad \Re\mathcal F=P(a,b).
\tag{18}
\]

The associated charge reconstruction is \(-T_c/\Delta_i=q_i-i\kappa\), \(T_c/\sigma=j_1+i\kappa\), and \(T_c/\tau=j_2+i\kappa\), in the convention of [cardy-torus-variational.md](cardy-torus-variational.md). It also verifies phase stationarity. Both scalar phases of zero decay coincide exactly, even when \(a\ne b\); this is stronger than a diagonal symmetry statement.

## Exact diagonal family

For \(a=b=\beta\), use \(r>1\) with

\[
\beta(r)=\frac\pi r\sqrt{\frac{r+1}{3r-1}}.
\tag{19}
\]

This is strictly decreasing from \(\pi\) to zero. Equivalently, \(r\) is the unique root above one of \(3\beta^2r^3-\beta^2r^2-\pi^2r-\pi^2=0\). The core is

\[
\begin{gathered}
q_1=q_2=\frac{r^2-1}{4},\quad
q_3=\frac{(r-1)^3}{4(r+1)},\\
j_1=j_2=\frac{(r-1)^2(2r^2-r+1)}{4(r+1)},\quad
A=\frac{(r-1)^4(3r-1)}{16(r+1)}.
\end{gathered}
\tag{20}
\]

Define

\[
B(r)=q_3+j=\frac{r^2(r-1)^2}{2(r+1)},\qquad
C(r)=q_1-q_3=\frac{r(r-1)}{r+1}.
\tag{21}
\]

The quotient core, entropy, and pressure are

\[
\begin{gathered}
\alpha_0=(B+C,B+C,B,0),\\
S_0=\frac{\pi(r-1)^2}{2}\sqrt{\frac{3r-1}{r+1}},\qquad
P_0=\frac{\pi(r-1)^3}{2\sqrt{(r+1)(3r-1)}}.
\end{gathered}
\tag{22}
\]

For the phase calculation it is useful to set

\[
v=\frac{3r-1}{r+1}\in(1,3),\qquad
r=\frac{v+1}{3-v}.
\]

Then the potentials are

\[
\begin{gathered}
\beta=\frac{\pi(3-v)}{\sqrt v(v+1)},\qquad
d=\Delta_1=\Delta_2=\frac{v-1}{2v},\\
\sigma=\tau=w=\frac{(3-v)(-1+i\sqrt v)}{2v(v+1)},\qquad
\Delta_3=1+2w-2d.
\end{gathered}
\tag{23}
\]

All three chiral real parts are strictly positive, the two period real parts are negative, and the period imaginary parts are positive.

## Phase Hessian

First hold both scalar potentials fixed at \(\Delta_1=\Delta_2=d\), and use \((\sigma,\tau)\) as independent variables. With \(c=1-2d\), the action becomes

\[
\mathcal F=-\pi i d^2\left[\frac c{\sigma\tau}+\frac1\sigma+\frac1\tau\right].
\]

Its complex transverse Hessian is

\[
H_\perp=-\frac{\pi i d^2}{\sigma^2\tau^2}
\begin{pmatrix}
2\tau(c+\tau)/\sigma&c\\
c&2\sigma(c+\sigma)/\tau
\end{pmatrix},
\tag{24}
\]

with determinant

\[
\det H_\perp=-\frac{\pi^2d^4}{\sigma^4\tau^4}
\bigl[4(c+\sigma)(c+\tau)-c^2\bigr].
\]

At the diagonal point (23), the orthonormal symmetric and antisymmetric period eigenvalues are

\[
H_s=-\frac{\pi i d^2(3c+2w)}{w^4},\qquad
H_a=-\frac{\pi i d^2(c+2w)}{w^4}.
\]

Their real parts are exactly

\[
\begin{aligned}
\Re H_s&=-\frac{4\pi v^{3/2}(v-1)^2(v^2+6v-3)}{(3-v)^4},\\
\Re H_a&=-\frac{4\pi v^{3/2}(v-1)^2(v^2-2v+5)}{(3-v)^4}.
\end{aligned}
\tag{25}
\]

Both are strictly negative for every \(1<v<3\). Thus \(\Re H_\perp\) is negative definite and the complex transverse Hessian is nonsingular.

The full four-phase Hessian is also negative definite in real part. Use independent variables \((\Delta_1,\Delta_2,\sigma,\tau)\), with \(\Delta_3=1+\sigma+\tau-\Delta_1-\Delta_2\), and write \(z_c=\Delta_3\). In the orthonormal symmetric and antisymmetric electric and period coordinates, the two electric entries and the only mixed entry are

\[
H_{e,a}=\frac{\pi i z_c}{w^2},\quad
H_{e,s}=\frac{\pi i(4d-z_c)}{w^2},\quad
H_{e,s;p,s}=-\frac{2\pi i d(w-z_c+d)}{w^3}.
\tag{26}
\]

The period entries are \(H_a,H_s\) above, and every other mixed entry vanishes. Direct substitution gives

\[
\begin{aligned}
\Re H_{e,a}&=-\frac{4\pi v^{3/2}(v-1)}{(3-v)^2},\\
\Re H_{e,s}&=-\frac{12\pi v^{3/2}(v-1)}{(3-v)^2},\\
\Re H_{e,s;p,s}&=-\frac{4\pi v^{3/2}(v-1)^2}{(3-v)^2}.
\end{aligned}
\tag{27}
\]

The determinant of the real symmetric-electric/symmetric-period block is

\[
\frac{16\pi^2v^4(v-1)^3(-v^2+10v+3)}{(3-v)^6}>0.
\tag{28}
\]

Equations (25), (27), and (28) prove strict negativity of the full real phase Hessian for every diagonal \(0<\beta<\pi\). Both full and transverse strict negativity persist on an open neighborhood in the two-dimensional face. This is a local formal phase maximum; global index contour dominance is a separate issue.

## Open region with two scalar dressings

For the unique maximizing core at any \(ab<\pi^2\), put \(\alpha_0=\pi(q,j)\). The canonical bound and the zero cost of the first two electric directions give the exact geometric plateau

\[
\boxed{
\widehat s_{\mathrm{dress}}(\alpha_0+A_1e_1+A_2e_2)
=S_0\qquad(A_1,A_2\ge0).
}
\tag{29}
\]

Indeed, that core with the indicated dressing attains \(S_0\). Every other feasible core has \(S\le P+W\le P+W(\alpha_0)=S_0\). Equality forces both the unique canonical core and a zero-cost physical dressing. If \(A_1,A_2>0\), both electric dressings are therefore necessary; an undressed or singly dressed maximizing core cannot tie.

These plateaux fill open four-dimensional sets near every diagonal point. The envelope identity is

\[
\nabla_{a,b}P=-(x,y),\qquad
\alpha_{0,3}=y,\quad\alpha_{0,4}=x-y.
\tag{30}
\]

At \(a=b=\beta\), the symmetric eigenvalue of \(D^2P\) is \(-dB/d\beta>0\), since \(B'(r)>0\) and \(\beta'(r)<0\). Equation (10) gives

\[
x-y=G(b-a),\qquad
G=\frac{DL}{k(t+1)}>0.
\tag{31}
\]

Symmetry makes \(t,z\) unchanged to first order along \((a,b)=(\beta+\delta,\beta-\delta)\), so the antisymmetric eigenvalue of \(D^2P\) is \(G>0\). The two-radius pressure Hessian is therefore positive definite. The transverse charge map \((a,b)\mapsto(\alpha_{0,3},\alpha_{0,4})\) is locally invertible. Adding independent \(A_1,A_2>0\) makes the map in (29) locally invertible in four dimensions, proving an open geometric phase with two strictly positive scalar dressings.

An exact benchmark is \(r=3\), or \(v=2\):

\[
\beta=\frac\pi{3\sqrt2},\quad
(q_1,q_2,q_3,j_1,j_2)=(2,2,1/2,4,4),\quad
\alpha_0=(6,6,9/2,0).
\]

Thus

\[
\boxed{
\widehat s_{\mathrm{dress}}(U_1,U_2,9/2,0)=2\pi\sqrt2
\quad(U_1,U_2\ge6).
}
\tag{32}
\]

## Common root condition

Both scalar fugacities have the same phase \(\zeta=e^{2\pi i d}\). On the diagonal they are roots of unity exactly when \(d\in\mathbb Q\), equivalently \(v\in\mathbb Q\). For \(v=m/n\) in lowest terms, the common order is

\[
\operatorname{ord}(\zeta)=\frac{2m}{\gcd(m-n,2m)}.
\tag{33}
\]

Equivalently, \(d=(r-1)/(3r-1)\) and

\[
\frac{d d}{dr}=\frac2{(3r-1)^2}>0.
\tag{34}
\]

The common scalar phase is an analytic submersion at every diagonal point, and remains so on a sufficiently small two-dimensional face neighborhood. Rational common-phase level sets are dense there. There are not two independent rationality conditions: \(\Delta_1=\Delta_2\) holds on the whole positive face. At the benchmark (32), both scalar fugacities are \(i\). The existence and nonvanishing of a joint index residue at these coincident scalar roots require an additional analytic calculation.

## High-density limit and approach

Let \(a=\beta t_p\), \(b=\beta t_q\), with \(t_p,t_q\) in a fixed compact subset of \((0,\infty)\). As \(\beta\downarrow0\), (12) gives \(t\sim\pi^2/(6ab)\), \(u\sim\sqrt{2Rt}\), and \(u/t\to0\), uniformly on that compact ratio set. Therefore

\[
\begin{gathered}
\beta^2q_i\longrightarrow\frac{\pi^2}{12t_pt_q}\quad(i=1,2,3),\\
\beta^3j_1\longrightarrow\frac{\pi^3}{6\sqrt3\,t_p^2t_q},\qquad
\beta^3j_2\longrightarrow\frac{\pi^3}{6\sqrt3\,t_pt_q^2},\\
\beta^2P\longrightarrow\frac{\pi^3}{6\sqrt3\,t_pt_q}.
\end{gathered}
\tag{35}
\]

On the diagonal the exact expression (22) further gives

\[
P(\beta,\beta)=\frac{\pi^3}{6\sqrt3\,\beta^2}-\frac{\pi^2}{3\beta}+O(1).
\tag{36}
\]

There is also a useful uniform geometric cost bound when both scalar decays approach zero from above. Let \(b_1=\beta t_1\), \(b_2=\beta t_2\), \(b_p=\beta t_p\), \(b_q=\beta t_q\), and \(b_3=\beta(t_p+t_q-t_1-t_2)\), with \(t_1,t_2\ge0\). Set \(m=\min(t_p,t_q)\) and assume \(t_1+t_2\le m/2\). The normalized cost is

\[
\frac W\beta=t_px+t_qy+t_1(q_1-z)+t_2(q_2-z).
\tag{37}
\]

If \(z<0\), the last two terms are positive by the pair inequalities. If \(z\ge0\), each \(q_i-z\ge-2z\ge-2u_0\). Using (4) in both cases yields

\[
\boxed{W\ge\frac{\beta m}{2}j.}
\tag{38}
\]

This is the uniform sheet-based replacement for the pair-cone estimate that degenerates at the two-zero face. The exact face solution and this approach estimate establish the requested geometric input. A double-scalar coefficient theorem still needs an actual index bound near both vanishing scalar decays, a justified joint root extraction with nonzero exponential-scale contribution, and the corresponding propagation to the dressed window.
