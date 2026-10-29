# Cyclic-six branch and complete critical fiber

Date: 2026-10-28. Fourteenth analytic batch. Status: a new exact primitive-order-six branch construction, nodal coupled factor, and complete critical target-fiber cancellation, awaiting independent review. No numerical scan or unchanged-proof review was used. The finite jet calculation is an input; an exact theta identity, rather than extrapolation from that jet, proves the branch.

The primitive cyclic-six quintic found in the parallel calculation vanishes because an exact theta-section pencil lies in the Bethe zero set at the spectral collision. The inverse-character pencil gives a second transverse branch. At the explicit regular critical points below, the actual mixed cubic is nonzero, so the hard-eliminated map has an exact nodal common factor. The complete equal-target fiber then admits the full-source parity cancellation.

The result is established at these critical parameter points. It does not prove persistence of the common factor at nearby flavour, a uniform bound along the selected supporting regulator, or a general multiple-soft pressure theorem. Original global incidence is not assigned.

## Exact curve and character section

Use the nonsingular Tate curve

\[
y^2-2y=x^3-2x^2,
\qquad t=(0,0),\qquad 6t=0.
\]

In Weierstrass coordinates $X=x-2/3$, $Y=2y-2$,

\[
Y^2=4X^3-\frac{16}{3}X+\frac{44}{27},
\qquad \Delta=80,
\]
\[
t=(-2/3,-2),\qquad 2t=(4/3,2),\qquad 3t=(1/3,0).
\tag{1}
\]

Let $H=\langle t\rangle$, $\zeta=e^{\pi i/3}$, and $r=i\sqrt3$, so $\zeta=(1+r)/2$. The complete primitive character section, normalized to have residue one at zero, is the rational function

\[
\boxed{
T(u)=r+\frac{2r-Y_u}{q_u(q_u-2)}
-\frac{Y_u}{2(q_u-1)},\qquad q_u=X_u+2/3.}
\tag{2}
\]

Its only poles are the six points of $H$, with residues $\zeta^j$ at $jt$. In particular the pole at $3t$ is simple, despite the double zero of $X_u-1/3$: the numerator $Y_u$ supplies the needed cancellation. The function satisfies exactly

\[
\boxed{T(u+t)=\zeta T(u).}
\tag{3}
\]

One proof compares the poles of the two sides. Their difference is constant, and its regular part at zero vanishes because $T(0+u)=u^{-1}+r+O(u)$ while the regular part at $t$ is $r-3/2-r/2=\zeta r$. The [new rational certificate](cyclic-six-pencil-certificate.py) also verifies (3) directly using the algebraic group law, without numerical evaluation.

The local expansion is

\[
T(u)=u^{-1}+r+\frac73u+0u^2+O(u^3).
\tag{4}
\]

Let $v(a)$ be its local inverse, $T(v(a))=1/a$, $v(0)=0$. Then

\[
\boxed{
v(a)=a+r a^2-\frac23a^3+4r a^4+O(a^5).}
\tag{5}
\]

These are precisely the first four pure-character coefficients found by the actual hard elimination in [the cyclic-six jet calculation](finite-quotient-multisoft-current.md). The matching is an explicit geometric realization of those coefficients, not the proof that the entire formal series solves the Bethe equations.

## Actual theta-pencil configuration

Let

\[
Q_0(u)=\prod_{j=0}^5\theta_1(u-jt)
\]

in the same elliptic normalization. Since $T$ has only simple poles at the zeros of $Q_0$, the product $Q_1=Q_0T$ is a holomorphic section of the same degree-six theta line bundle. Define the full pencil

\[
\boxed{Q_a(u)=Q_0(u)-aQ_1(u)=Q_0(u)(1-aT(u)).}
\tag{6}
\]

Its six roots near the standard grid are exactly

\[
u_j(a)=jt+v(a\zeta^j),\qquad j=0,\ldots,5.
\tag{7}
\]

They remain distinct for small $a$. Their Abel sum is fixed because all $Q_a$ belong to one theta line bundle. An analytic common center therefore restores the SU condition without changing any pair difference.

The inverse-character section is obtained by $r\mapsto-r$ and satisfies $T_\chi(-u)=-T_{\chi^{-1}}(u)$. It gives the second pencil through the same standard configuration, with tangent in the inverse character direction.

## Degree-six defect and exact branch

For clarity, the finite-degree mechanism can be seen directly. Write $D_s(u)=T(u+s)-T(u)$. As a section on the quotient $E/H$, it has at most two simple poles and two zeros. The complete product of pair multipliers over a pencil fiber is

\[
\mathcal N(u)=R_H(u)
\frac{D_{2\alpha}(u)D_{-\alpha}(u)^2}
{D_{-2\alpha}(u)D_\alpha(u)^2},
\qquad
R_H(u)=\prod_{h\in H}R_\alpha(u-h).
\tag{8}
\]

At a fiber root, the self-factor is $R(0)=-1$, so the physical Bethe row is $A(u)=-\mathcal N(u)$. Every quotient multiplier cancels in (8), so $\mathcal N$ is elliptic on $E/H$.

The poles at the translates $0,\pm\alpha,\pm2\alpha$ cancel exactly against the divisor of $R_H$:

\[
\operatorname{div}R_H
=2[\alpha]+[-2\alpha]-2[-\alpha]-[2\alpha].
\]

The remaining poles of (8) are only the two zeros of $D_{-2\alpha}$ and the two zeros of $D_\alpha$, the latter counted twice. Consequently

\[
\boxed{\deg\operatorname{Pole}(\mathcal N)\le6.}
\tag{9}
\]

The stronger [general theta-pencil identity](theta-pencil-current.md) identifies this entire degree-six defect exactly. At every regular zero of the primitive eigenvalue, it vanishes identically, and therefore every configuration in (6) satisfies every Bethe equation. This gives an exact branch without any infinite-order extrapolation.

There is also a specialized finite-degree check using the newly computed cyclic-six jet. The exact covariance (7) implies $A_j(a)=A_0(a\zeta^j)$ and $\prod_jA_j=1$. Thus the local logarithmic row has no coefficient whose degree is a multiple of six. At a critical flavour, the eigenvalue and the matched hard coefficients kill degrees one through four, and the exact quintic certificate kills degree five. Degree six vanishes by the product identity. Hence $\mathcal N(u)+1$ has a zero of order at least seven at the quotient origin. Equation (9) then forces it to vanish identically. This finite argument supplies an independent interpretation of the observed quintic cancellation; it is not an assumption that a small finite jet determines an unrestricted analytic function.

## The explicit regular critical set

For (1), the primitive spectral equation has moving numerator

\[
\begin{aligned}
F_8(z)={}&32805z^8+109350z^7-29160z^6+194400z^5\\
&-419256z^4+165456z^3+76104z^2-43104z-2416,
\end{aligned}
\tag{10}
\]

where $z=X_\alpha$. The [parallel exact certificate](cyclic-six-jet-certificate.py) establishes that $F_8$ is squarefree, every corresponding flavour is regular, the other cyclic-six eigenvalues are nonzero, and the actual reduced mixed cubic is nonzero at every root of $F_8$. Both choices of $Y_\alpha$ are retained. Thus there are eight regular moving abscissae, or sixteen flavour points before identifying inverse pairs.

At each such flavour, both the primitive and inverse primitive theta pencils are exact Bethe branches by the preceding identity. This is a statement about the actual elliptic multiplier and its full finite-rank equations. It is not a zero at the original rational or finally selected supporting regulator.

## Exact nodal soft factor

Use the coefficients of a degree-six theta section as local coordinates near $Q_0$. Because its six roots are distinct, this is a local analytic coordinate chart on centered root configurations. The sections $Q_0T_{\chi^k}$ diagonalize the cyclic action. In particular the two primitive pencil coefficients are local soft coordinates $(a,b)$, and the remaining three nontrivial coefficients are hard coordinates.

At a flavour in (10), the three hard eigenvalues are nonzero. Their analytic implicit-function graph vanishes on each primitive pencil axis, because those axes consist of exact solutions of the full map. Therefore each retained soft component vanishes on both $a=0$ and $b=0$ and is divisible by their product:

\[
\boxed{G_s(a,b)=ab\,L(a,b).}
\tag{11}
\]

The nonzero actual mixed cubic in the cyclic-six certificate gives $\det DL(0)\ne0$. Thus $L$ is a local biholomorphism and the actual critical ideal is

\[
\boxed{(G_{s,1},G_{s,2})\simeq(ab)(a,b).}
\tag{12}
\]

The two continuous components are the two actual theta pencils. The nodal factor follows from their exact existence, not merely from vanishing of the axial quintic. This also explains why the primitive soft system is not a two-dimensional flat component: its mixed cubic remains nonzero.

The equations embed into higher rank by the exact $\ker\chi$ coset norm. In a full-rank application every character outside the primitive pair must still be quantitatively hard before using a two-variable reduced residue. This note does not discard any additional soft character.

## Complete critical target fiber and source

The involution $u_h\mapsto-u_{-h}$ exchanges the two pencils. Their coefficient normalization can be chosen so that

\[
S(a,b)=(-b,-a),\qquad G_s(Ss)=SG_s(s),\qquad L(Ss)=SL(s).
\]

The product $ab$ is invariant. In the coordinates $(x,y)=L(a,b)$, let

\[
c(t)=a(L^{-1}(t,t))b(L^{-1}(t,t)).
\]

It is even and has $c(t)=c_2t^2+O(t^4)$ with $c_2\ne0$.

The complete physical source uses the same exact period-carry correction as in the earlier packet theorem. For $h+h_{-h}=n_h+\ell_h\tau$,

\[
\mathcal Z_{\rm can}
=\mathcal Z\exp\!\left[-\frac12\sum_h\ell_h\log A_h\right]
\tag{13}
\]

is invariant. The hard logarithmic determinant and all coordinate Jacobians remain in the density. After the $L$ change its diagonal density $h(t)$ is even. No constant-source or elliptic-source replacement is made. On a fixed logarithmic target fiber, the correction in (13) is a known constant common to every root and tends to one at the physical target.

Set the three hard logarithmic targets to zero and the two primitive targets equal to $\eta$. Every ordinary root in this chart satisfies $x=y=t$ and

\[
t c(t)-\eta=0.
\tag{14}
\]

For a sufficiently small fixed circle $|t|=\rho$ and sufficiently small $\eta$, exactly three roots lie inside it. The full source sum over all three roots is, by the [complete transported-triple lemma](transported-soft-triple.md),

\[
\boxed{
\mathcal R^{\rm can}(\eta)
=\frac1{2\pi i}\oint_{|t|=\rho}
\frac{h(t)}{c(t)[t c(t)-\eta]}\,dt,}
\tag{15}
\]

and

\[
|\mathcal R^{\rm can}(\eta)|
\le C |c_2|^{-2}\rho^{-4}\sup_{|t|=\rho}|h(t)|.
\tag{16}
\]

The original source is restored by its common analytic target factor. Equation (15) includes every root and the limiting continuous-branch pieces; the negative fractional powers of $\eta$ from individual residues cancel. The physical target-removal limit exists.

Writing $c(t)=c_2t^2+c_4t^4+c_6t^6+\cdots$ and $h(t)=h_0+h_2t^2+h_4t^4+\cdots$, the completed value is exactly

\[
\boxed{
\mathcal R(0)=c_2^{-2}\left[
h_4-2\frac{c_4}{c_2}h_2+
\left(3\frac{c_4^2}{c_2^2}-2\frac{c_6}{c_2}\right)h_0
\right].}
\tag{17}
\]

Every full gamma and hard-density jet is retained in this expression. Since the curve and critical flavour set in (10) are fixed and regular, one may choose local radii and bounds uniformly over this finite set. This is an evaluated local cancellation in the actual primitive cyclic-six Bethe system.

## Scope of the new result

The general theta identity proves exact pencils at a spectral zero, and the explicit cyclic-six mixed cubic proves the nodal common factor at the critical points (10). These statements do not establish an exact common factor for nearby noncritical flavour. A generic deformation of a nodal map need not preserve its continuous branch, so the critical result cannot be silently promoted to a uniform nearby-parameter pressure theorem.

The complete critical fiber (15) is a local current with all its hard modes, physical source, and transported branch pieces included. Its weight in the original global cycle remains unassigned. A uniform all-rank supporting-family estimate would additionally need quantitative control of the nearby coupled deformation, any other soft character, and the full inherited exterior current. No such pressure conclusion or four-charge coefficient conclusion is asserted here.
