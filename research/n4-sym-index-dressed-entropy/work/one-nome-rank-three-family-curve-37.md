# Rank-three family curve and its compact period

Date: 2026-10-25. At every modulus on the specified one-nome path, the normalization of the ordered anchored regular $N=3$ family is a genus-two curve with ten deleted collision points. Its Jacobian admits a degree-three isogeny to the square of $E'=E/\langle1/3\rangle$. Thus the actual ordered anchored geometry has four compact homology directions in addition to nine independent boundary loops. A reduction of all family periods to collision residues requires an additional symmetry or descent argument; the projective-line parameter of the unordered fixed-Abel pencil does not supply that reduction.

The entry and input were read in full. This is a new analytic derivation, not an assignment of physical contour incidence. Its relation to the normal current retains the nome-carry issue identified in [the global wall calculation](one-nome-global-wall-pairing-35.md).

## Degree-three pencil

Let $E=\mathbb C/(\mathbb Z+\omega\mathbb Z)$, $a=1/3$, and let $L$ be the degree-three line bundle fixed by the Abel sum. Translation by $a$ has one-dimensional eigenspaces

$$
H^0(E,L)=V_0\oplus V_1\oplus V_2,
\qquad AR_j=\zeta^jR_j,
\qquad\zeta=e^{2\pi i/3}.
\tag{1}
$$

The degree-three complete linear system embeds $E$ in $\mathbb P^2$ by $[R_0:R_1:R_2]$. Translation by $a$ is represented by $\operatorname{diag}(1,\zeta,\zeta^2)$. Each coordinate point is outside the embedded curve: a coordinate point on the curve would be a fixed point of the nonzero translation $a$. The cubic equation is invariant under this diagonal action, rather than transforming by a nontrivial character, because a cubic of either nontrivial character has all coordinate points as zeros. Its invariant monomials are $X^3,Y^3,Z^3,XYZ$. All three pure-cube coefficients are nonzero. Rescaling the basis therefore writes the embedded curve as

$$
E:\quad X^3+Y^3+Z^3=\lambda XYZ,
\qquad\lambda^3\ne27.
\tag{2}
$$

Here $\lambda$ is the Hesse parameter of the degree-three evaluation embedding, not a deformation parameter of the Bethe equations.

Consider the family with missing $V_0$ component, $Q=c_1R_1+c_2R_2$. Its unordered fixed-Abel parameter is $t=-c_2/c_1=Y/Z$. On $Z\ne0$, write $x=X/Z$. The three roots of $Q$ are exactly the three points of the cubic fiber

$$
x^3-\lambda t x+(t^3+1)=0.
\tag{3}
$$

The marked-root cover of the pencil is the original elliptic curve $E\to\mathbb P^1_t$, of degree three. Its discriminant is

$$
\Delta(t)=4\lambda^3t^3-27(t^3+1)^2.
\tag{4}
$$

For $\lambda\ne0$ and $\lambda^3\ne27$, this polynomial has six distinct nonzero roots. Every such fiber has one double root and one simple root, giving a Weyl collision. The parameters $t=0,\infty$ are the two pure-eigensection fibers, each consisting of a complete $a$-orbit, and hence are chiral three-string collisions. There are no further nonregular fibers. Indeed, for $c_1c_2\ne0$, two roots separated by $a$ would give two independent linear relations between $R_1$ and $R_2$ at the same point, forcing $R_1=R_2=0$. That is impossible because the coordinate point $[1:0:0]$ lies outside (2).

## No equianharmonic exception on the physical path

At $\lambda=0$, the six discriminant points merge into three points of ramification index three. This smooth Fermat exception is excluded by the actual path

$$
\omega=-\frac5{204}+\frac{i\theta}{34\pi},\qquad\theta>0.
\tag{5}
$$

The Fermat cubic has $j=0$, so its period ratio is an $\mathrm{SL}_2(\mathbb Z)$ transform of $\rho=(-1+i\sqrt3)/2$. For coprime integers $c,d$, put $D=c^2-cd+d^2$. This integer is odd: modulo two, every primitive pair has $c^2-cd+d^2=1$. The real part of

$$
\frac{a\rho+b}{c\rho+d}
$$

has the form $n/(2D)$ for an integer $n$. Equality with $-5/204$ would imply $102n=-5D$, forcing the odd integer $D$ to be divisible by $102$. This is impossible. Thus $j(E)\ne0$ along (5), in particular $\lambda\ne0$. The six simple Weyl discriminant points described above exist throughout the allowed path.

## Ordered fixed-Abel cover

Let $C$ denote the normalization of the curve whose points are the ordered triples $(u_1,u_2,u_3)$ in this pencil, with their fixed Abel sum. It is the splitting cover of (3). The cubic degree-three cover is connected, and its six simple branch monodromies are transpositions, so its monodromy group is $S_3$. Consequently

$$
C\longrightarrow\mathbb P^1_t
\quad\text{has degree }6\text{ and deck group }S_3.
\tag{6}
$$

Above each of the six discriminant values lie three points of ramification index two. Riemann--Hurwitz gives

$$
2g(C)-2=6(-2)+6\cdot3=6,
\qquad g(C)=4.
\tag{7}
$$

The compact ordered cover has eighteen Weyl collision points. Each pure-eigensection value $t=0,\infty$ has six unramified ordered triples, giving twelve three-string points. The regular ordered fixed-Abel curve is therefore genus four with thirty punctures. Its first homology has rank $2\cdot4+30-1=37$.

## Anchored quotient

Anchoring sends an ordered fixed-Abel configuration to

$$
(u_1,u_2,u_3)\longmapsto(z_1,z_2)=(u_1-u_3,u_2-u_3).
\tag{8}
$$

Two fixed-Abel triples have the same image precisely when they differ by a common translation in $E[3]$. The group $E[3]$ permutes the three missing-component pencils transitively. The stabilizer of one pencil is $\langle a\rangle$.

For a direct theta verification of the last assertion, the operator

$$
(BQ)(z)=e^{2\pi iz}Q(z+\omega/3)
$$

preserves the degree-three automorphy and obeys $AB=\zeta BA$. It cyclically permutes the eigenspaces $V_j$, whereas $A$ preserves each missing-component pencil. Thus the union of the three fixed-Abel components, divided by its full central group $E[3]$, is the quotient of one component by $\langle a\rangle$.

The action of $a$ on the ordered curve is free, including at its collision points: a fixed ordered tuple would require $u_i+a=u_i$ for each coordinate. Hence the compact normalization of the anchored ordered family is

$$
\boxed{C_{\mathrm{an}}=C/\langle a\rangle,\qquad g(C_{\mathrm{an}})=2.}
\tag{9}
$$

All thirty punctures of $C$ have free orbits of length three. There are therefore six Weyl punctures and four string punctures on $C_{\mathrm{an}}$. Its regular part satisfies

$$
\boxed{\operatorname{rank}H_1(C_{\mathrm{an}}^{\mathrm{reg}},\mathbb Z)
=2\cdot2+10-1=13.}
\tag{10}
$$

The four normalized string punctures lie over two physical anchored configurations, $(z_1,z_2)=(a,2a)$ and $(2a,a)$, with two branches at each. The three fixed-Abel pencil lines intersect at their pure eigensections before the central quotient. Normalization retains the distinct approaching branches, which must not be collapsed in boundary-period bookkeeping.

The $S_3$ deck action commutes with translation and descends. Its quotient is $\mathbb P^1_T$, where $T=t^3$. The degree-six cover $C_{\mathrm{an}}\to\mathbb P^1_T$ has two Weyl branch values, each with three ramification-index-two points, and $T=0,\infty$, each with two ramification-index-three points. These give a second Riemann--Hurwitz calculation: $-12+6+8=2=2g-2$.

## Explicit genus-two equation

Order the roots in (3) and set

$$
x_1=rh,\qquad x_2=h,\qquad x_3=-(r+1)h,
\qquad A=r^2+r+1,\qquad B=r(r+1).
$$

Vieta's relations give $t=Ah^2/\lambda$ and, with $v=h^3$,

$$
A^3v^2-\lambda^3Bv+\lambda^3=0.
$$

Both $r$ and $v$ are invariant under the simultaneous translation action, which scales the $x_i$ by $\zeta$ and $t$ by $\zeta^2$. On setting $y=2A^3v/\lambda^3-B$, the anchored normalization is therefore the hyperelliptic curve

$$
\boxed{C_{\mathrm{an}}:\quad
y^2=r^2(r+1)^2-\frac4{\lambda^3}(r^2+r+1)^3.}
\tag{11}
$$

The affine construction determines its function field, so the displayed curve is the compact normalization, with the usual points at infinity included. Its sextic is squarefree for $\lambda\ne0$, $\lambda^3\ne27$. To check this without assuming the genus, write $F=B^2-4A^3/\lambda^3$. Since $A'=B'=2r+1$, a common zero of $F,F'$ either has $r=-1/2$, or obeys $2A=3B$. The first case gives $\lambda^3=27$; the second gives $r=1,-2$, again $\lambda^3=27$. The exceptional cases $A=0$ or $B=0$ cannot solve $F=0$. Thus (11) is smooth for every allowed modulus.

## Elliptic quotient and degree-three isogeny

Each ordered root defines a degree-two map

$$
\pi_i:C_{\mathrm{an}}\longrightarrow E'=E/\langle a\rangle,
\qquad [u_1,u_2,u_3]\longmapsto[u_i].
\tag{12}
$$

It is well defined because the quotient acts by a common $a$-translation. Before quotienting, marking one root gives the degree-two map $C\to E$; the commuting order-three quotient leaves the degree unchanged. The three maps obey $\pi_1+\pi_2+\pi_3=\mathrm{constant}$.

Let $\pi_i^*:E'\to\operatorname{Jac}(C_{\mathrm{an}})$ and $\pi_{i*}:\operatorname{Jac}(C_{\mathrm{an}})\to E'$ denote pullback and norm. Their diagonal compositions are $[2]$. For fixed $i$, the transposition of the other two root labels implies equality of the two cross-compositions. Applying $\pi_{i*}$ to the relation $\sum_j\pi_j^*=0$ then gives

$$
\boxed{\pi_{i*}\pi_j^*=
\begin{cases}[2],&i=j,\\[-1],&i\ne j.\end{cases}}
\tag{13}
$$

In particular, for

$$
F=(\pi_{1*},\pi_{2*}):\operatorname{Jac}(C_{\mathrm{an}})\longrightarrow E'^2,
$$

the principal-polarization dual satisfies

$$
FF^\vee=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.
\tag{14}
$$

The right-hand isogeny has degree $\det(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix})^2=9$. Hence $F$ is an isogeny and

$$
\boxed{\deg F=3,\qquad \operatorname{Jac}(C_{\mathrm{an}})\sim E'^2.}
\tag{15}
$$

The pulled-back differentials $\alpha_i=\pi_i^*(dz)$ obey $\sum_i\alpha_i=0$. They transform under the standard two-dimensional representation of $S_3$ and span $H^0(C_{\mathrm{an}},K)$; in particular $\alpha_1,\alpha_2$ are a basis. This also gives concrete elliptic coordinates for the compact periods.

## Period consequence and descent condition

The ten punctures provide nine independent boundary-loop classes. The compact curve contributes four more homology classes, on which a general meromorphic one-form has genuine periods. Residues at collision punctures alone cannot recover these four periods. The degree-three isogeny (15) identifies their compact homology up to finite index with that of $E'^2$.

The compact $S_3$-invariant and sign-isotypic homology sectors both vanish. Indeed, the full quotient is $\mathbb P^1_T$, and the quotient by $A_3$ is the double cover of $\mathbb P^1_T$ branched at its two Weyl values, hence also a projective line. Thus the four-dimensional compact homology is two copies of the standard representation. A scalar meromorphic tangent form that is genuinely $S_3$ invariant would descend to $\mathbb P^1_T$ and have no compact period. This is a useful sufficient condition, not a property assigned here to the physical excess current.

The intermediate quotient by $A_3$ is explicit. The square root of the cubic discriminant changes sign under odd permutations and is invariant under the simultaneous $a$-translation. With $T=t^3$, its equation is the rational conic

$$
\boxed{C_{\mathrm{an}}/A_3:\quad
\delta^2=4\lambda^3T-27(T+1)^2.}
\tag{16}
$$

The full rational representation of open-curve homology is also fixed by the boundary geometry. Each of the two Weyl orbits has three points with transposition stabilizer, giving $\mathbf1\oplus\mathrm{Std}$ in its permutation representation. Each of the two normalized string orbits has two points with $A_3$ stabilizer, giving $\mathbf1\oplus\mathrm{sgn}$. The one relation among all boundary loops removes a trivial summand. Consequently

$$
H_{1,\partial}\cong
3\mathbf1\oplus2\mathrm{sgn}\oplus2\mathrm{Std},
\qquad
\boxed{H_1(C_{\mathrm{an}}^{\mathrm{reg}},\mathbb Q)
\cong3\mathbf1\oplus2\mathrm{sgn}\oplus4\mathrm{Std}.}
\tag{17}
$$

Here the splitting is a rational representation statement; it follows from the boundary exact sequence and semisimplicity of finite-group representations in characteristic zero. The dimension is $3+2+8=13$, as in (10).

In particular, for forms with no poles on the regular family, the sign-isotypic sector has dimension two and is supported entirely on the string boundary. If $\gamma_{0,+},\gamma_{0,-}$ are positive loops about the two normalized string branches above $T=0$, and $\gamma_{\infty,+},\gamma_{\infty,-}$ the two above $T=\infty$, it is spanned by

$$
\gamma_{0,+}-\gamma_{0,-},\qquad
\gamma_{\infty,+}-\gamma_{\infty,-}.
\tag{18}
$$

The sign projector kills every Weyl boundary loop because its stabilizer contains an odd permutation, and it kills the entire compact homology. Thus a genuinely sign-equivariant meromorphic one-form with poles only at collision punctures, or a proved sign projection of the corresponding full current-cycle pairing, reduces its closed periods to these two string differences. This is stronger than a genus-zero heuristic: it gives the exact surviving boundary sector and specifies the equivariance and pole conditions needed to use it.

## Additional divisor of an individual normal coefficient

The pole condition in the preceding statement is substantive. The regular Bethe scheme has a nonzero normal Jacobian, but an individual Bethe denominator can have a vanishing normal coefficient. Set

$$
Q=qR_0+R_1-tR_2,
\qquad D_i=1-\chi_i=q a_i+O(q^2).
$$

The exact derivative in [the normal-form calculation](one-nome-regular-family-normal-form-36.md), equation (9), gives on $q=0$

$$
a_i=3i\sqrt3\,\frac{R_0(u_i)}{R_1(u_i)}
=3i\sqrt3\,\frac{x_i}{t}.
\tag{19}
$$

Thus $a_i$ vanishes when the corresponding cubic root $x_i$ is zero. This occurs at $t^3=-1$, where (3) is $x(x^2-\lambda t)=0$. Since $\lambda t\ne0$, its roots remain distinct and the configuration is regular. There are six ordered anchored points above $T=-1$, forming one free $S_3$ orbit. The individual divisor $D_i=0$ has an extra branch meeting the family there, although the common Bethe ideal remains reduced with normal rank one.

For example, the sum of reciprocal coefficients is exactly

$$
\boxed{\sum_{i=1}^3\frac1{a_i}
=\frac{\lambda t^2}{3i\sqrt3\,(t^3+1)}.}
\tag{20}
$$

Here Vieta's relations give $\sum_i1/x_i=\lambda t/(t^3+1)$. A symmetrized normal residue containing (20) may therefore have additional regular-family poles, unless its numerator supplies a cancellation. A nonzero collective normal Hessian alone does not supply that cancellation.

If this additional six-point orbit must be punctured, the open curve has sixteen punctures and $H_1$ has rank nineteen. Its rational representation is

$$
\boxed{H_1(C_{\mathrm{an}}\setminus\{\text{collision and }a_i=0\},\mathbb Q)
\cong4\mathbf1\oplus3\mathrm{sgn}\oplus6\mathrm{Std}.}
\tag{21}
$$

The new sign direction is the alternating sum of the six small loops in that free orbit. Establishing whether the complete color numerator cancels these poles is therefore necessary before reducing a physical sign current to only the two string-boundary differences (18).

The physical anchored kernel contains two independent Bethe denominators and an omitted anchor denominator. Its finite nome-color sum has denominator-omitted carry terms off the Bethe family. A normal residue of a double pole can detect their first normal jet. Consequently neither the genus-zero unordered pencil nor Weyl invariance of the original index alone proves that the physical tangent current descends as an invariant scalar differential. The current and its carry cocycle must be transported together, its additional regular-family poles must be checked, and the actual relative cycle still determines the resulting homology class. Equations (9)--(15) give the global curve and its compact period sector on which that remaining calculation must be performed.
