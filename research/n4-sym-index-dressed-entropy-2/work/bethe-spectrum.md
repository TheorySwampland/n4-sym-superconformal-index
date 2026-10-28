# Continuous Bethe component at the fifth-root benchmark

Date: 2026-10-28. Status: new exact boundary-spectrum and normal-form results, awaiting independent review. No coefficient-window entropy bound is claimed.

At the scalar fifth-root supporting point, ranks $N=5K$ have ten explicit smooth regular components of the reduced Bethe equations. Each is a nonempty open subset of $\mathbb P^{2K-1}$, its reduced Jacobian has rank exactly $3K$, and the complete elliptic-gamma numerator is finite and nonzero there. The construction retains the full physical Bethe multiplier. It is not a finite-mode or Cardy approximation.

The physical inward scalar regulator breaks the torsion relation. Its first variation vanishes on every component above; an explicit second-order residual is given below. No rank-uniform continuation of these components or evaluation of their physical residue current is established. These results therefore identify a concrete extensive continuous sector that a complete boundary Bethe analysis must handle, without assigning it an entropy or asserting that it survives at positive regulator.

## Physical convention

Use the conjugate of the supporting point displayed in the current unit's [fifth-root source note](fifth-root-operator.md):

\[
\beta=\frac{\pi}{\sqrt{15}},\qquad
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
p=q=e^{2\pi i\tau},\qquad a=\frac15,
\]
\[
\Delta_1=a,\qquad
\Delta_2=\Delta_3=\tau+2a,
\qquad \Delta_1+\Delta_2+\Delta_3=2\tau+1.
\tag{1}
\]

Conjugating the fugacities gives the other supporting point; the exact index coefficients are real integers. Let $\theta(z)=\theta_0(z;\tau)$, so

\[
\theta(z+1)=\theta(z),\qquad
\theta(z+\tau)=-e^{-2\pi iz}\theta(z),\qquad
\theta(-z)=-e^{-2\pi iz}\theta(z).
\tag{2}
\]

After using the two $\tau$ shifts in (1), the complete physical pair transport multiplier is

\[
R(z)=
\frac{\theta(z+a)\theta(z+2a)^2}
{\theta(z-a)\theta(z-2a)^2}.
\tag{3}
\]

It is elliptic on $E=\mathbb C/(\mathbb Z+\tau\mathbb Z)$, obeys $R(-z)=R(z)^{-1}$, and has $R(0)=-1$. Equation (3) is also the zero-regulator multiplier in the pinned [cyclic torsion spectrum](../../n4-sym-index-dressed-entropy/work/finite-beta-cyclic-torsion-spectrum.md), written additively. The convention for contributing reduced roots used here is

\[
\mathcal A_i:=\prod_{j\ne i}R(u_i-u_j)=1,
\qquad i=1,\ldots,N.
\tag{4}
\]

The product of all equations is identically one. This convention is equivalent to the central-shift-selected reduced equations in [Benini–Rizi, section 2](https://arxiv.org/html/2102.03638v2#S2).

A configuration is called regular here when the $u_i$ are distinct in $E$ and

\[
u_i-u_j\not\equiv \pm a,\ \pm2a\pmod{\mathbb Z+\tau\mathbb Z}
\qquad(i\ne j).
\tag{5}
\]

This excludes every chiral multiplier zero and pole. It does not require a nonzero Bethe determinant; the components constructed below have positive dimension.

## Theta-section coordinate

Let $N=5K$ and let $V_N$ be the $N$-dimensional space of entire functions satisfying

\[
Q(z+1)=Q(z),\qquad
Q(z+\tau)=(-1)^N e^{-2\pi iNz}Q(z).
\tag{6}
\]

A nonzero $Q$ has $N$ zeros on $E$, counted with multiplicity, with Abel sum zero. Conversely such a divisor determines $Q$ up to scale. Thus $\mathbb P(V_N)$ is the fixed determinant-one root-divisor space. Near a simple divisor it is a holomorphic coordinate space for unordered $SU(N)$ holonomies.

Translation by $a$ preserves (6), because $N a\in\mathbb Z$. Put

\[
(\mathsf TQ)(z)=Q(z+a),\qquad
\zeta=e^{2\pi i/5},\qquad
V_r=\ker(\mathsf T-\zeta^r),\quad r\in\mathbb Z/5\mathbb Z.
\tag{7}
\]

Then

\[
V_N=\bigoplus_{r=0}^4V_r,\qquad \dim V_r=K.
\tag{8}
\]

For example, expand $Q(z)=\sum_{\ell\in\mathbb Z}c_\ell e^{2\pi i\ell z}$. Equation (6) relates $c_{\ell+N}$ to $c_\ell$ by a nonzero factor, so the $N$ residue classes modulo $N$ are free coordinates. The translation eigenvalue in the class $\ell$ is $\zeta^\ell$; each eigenvalue occurs $K$ times.

Write $Q_k=\mathsf T^kQ$. At a simple zero $u_i$ of $Q$, equation (4), including the $j=i$ factor $R(0)=-1$, is exactly

\[
\boxed{F(Q)(u_i)=0,\qquad
F(Q):=Q_1Q_2^2+Q_4Q_3^2.}
\tag{9}
\]

Regularity makes the denominator $Q_4(u_i)Q_3(u_i)^2$ nonzero. Hence (9) is an equivalent local system, rather than a clearing of poles that introduces spurious regular solutions.

## Exact component construction

Choose distinct $r,s\in\mathbb Z/5\mathbb Z$, and take

\[
Q=A+B,\qquad A\in V_r,\quad B\in V_s.
\tag{10}
\]

Put $d=s-r$ and $z_0=\zeta^d$. At a zero of $Q$, one has $B=-A$, and therefore

\[
Q_k=\zeta^{rk}(1-z_0^k)A.
\tag{11}
\]

Substitution into (9) gives

\[
F(Q)=A^3\left[
(1-z_0)(1-z_0^2)^2+
(1-z_0^{-1})(1-z_0^{-2})^2
\right]=0
\tag{12}
\]

at every zero of $Q$. Indeed the second term in brackets is $-z_0^{-5}$ times the first, and $z_0^5=1$. Thus every regular divisor of (10) solves the full reduced Bethe equations.

The regular set in $\mathbb P(V_r\oplus V_s)$ is nonempty. To see this, eigensections descend to sections of degree $K$ line bundles on $E/\langle a\rangle$. For $K\ge2$, those linear systems are base-point free, so $A,B$ can be chosen to have disjoint simple divisors. For $K=1$, their single quotient zeros are distinct: the two quotient degree-one line bundles differ by a nontrivial order-five character and hence are not isomorphic. Their pullback divisors are again disjoint.

For such $A,B$, a generic member $A+cB$ has simple roots: the meromorphic function $A/B$ has finitely many critical values. Also two roots cannot differ by a nonzero multiple of $a$. The two equations $A+B=0$ and $\zeta^{rj}A+\zeta^{sj}B=0$, with $1\le j\le4$, would force $A=B=0$. This proves (5).

Consequently each unordered pair $\{r,s\}$ supplies a nonempty regular open set

\[
\boxed{\mathcal C_{r,s}\subset\mathbb P(V_r\oplus V_s)
\cong\mathbb P^{2K-1}.}
\tag{13}
\]

There are ten pairs. Two such projective spaces intersect only in a pure eigenspace when they share a character, or not at all. A pure eigensection has a zero divisor invariant under $a$ and fails (5). Thus the ten regular loci are disjoint.

At every point of these regular loci, the full elliptic-gamma numerator of the Bethe integrand is finite and nonzero. Vector zeros require a coincidence modulo $E$, and chiral gamma zeros or poles require one of the differences excluded in (5). The diagonal abelian factor is likewise finite and nonzero at (1). Hence these components are not eliminated by a Weyl numerator zero.

## Exact normal rank

The families in (13) are genuine smooth reduced components of the regular Bethe scheme. Their normal rank can be computed without a numerical root search.

For $Q=A+B$ as above, define

\[
C=z_0+z_0^{-1}+2(z_0^2+z_0^{-2}).
\]

The identity of sections

\[
F(Q)=Q\left[2A^2+(C-2)AB+2B^2\right]
\tag{14}
\]

follows by expansion. In particular, at a root of $Q$, the bracket equals $(6-C)A^2$.

Let an infinitesimal section variation be

\[
E=\sum_{j=0}^4 E_j,\qquad E_j\in V_{r+jd}.
\tag{15}
\]

The corresponding zero displacement is $\dot u_i=-E(u_i)/Q'(u_i)$. Thus the moving-root linearization of (9) is

\[
\dot F(u_i)=DF_Q[E](u_i)-(6-C)A(u_i)^2E(u_i).
\tag{16}
\]

Direct substitution of (11) gives

\[
\boxed{\dot F(u_i)=A(u_i)^2
\left[c_2E_2(u_i)+c_3E_3(u_i)+c_4E_4(u_i)\right],}
\tag{17}
\]
\[
c_2=c_4=5(z_0^2+z_0^3-2),\qquad
c_3=-5(z_0^2+z_0^3+3).
\tag{18}
\]

The coefficients of $E_0,E_1$ vanish, as required by the exact family. The identity $z_0^4+z_0^3+z_0^2+z_0+1=0$ reduces the three others to (18). Since

\[
z_0^2+z_0^3\in
\left\{\frac{-1+\sqrt5}{2},\frac{-1-\sqrt5}{2}\right\},
\]

all three coefficients are nonzero, with

\[
|c_j|\ge\frac{25-5\sqrt5}{2}>0.
\tag{19}
\]

Suppose (17) vanishes at all roots. The section

\[
S=c_2E_2+c_3E_3+c_4E_4\in V_N
\]

then vanishes on the complete simple zero divisor of $Q$. The quotient $S/Q$ is a holomorphic elliptic function and is constant. But $S$ belongs to the three missing eigenspaces, whereas $Q$ belongs to the two occupied ones. Hence $S=0$, and (18) gives $E_2=E_3=E_4=0$.

After removing the projective scale, the tangent kernel is therefore exactly $T\mathcal C_{r,s}$, of dimension $2K-1$. The reduced Bethe Jacobian has

\[
\boxed{\operatorname{rank}J_{\mathrm{red}}=3K,
\qquad \dim\ker J_{\mathrm{red}}=2K-1.}
\tag{20}
\]

The ordinary holomorphic implicit-function theorem applied to $3K$ independent equations shows that the local full zero set is exactly the family (13); its known dimension already saturates the local bound. The same transverse equations prove local reducedness. No claim of completeness for the entire Bethe solution space is made.

The constants (19) are bounds in the theta-section algebra. They do not provide a rank-uniform lower bound for singular values in holonomy coordinates: the evaluation map at the roots and division by $A(u_i)$ can be poorly conditioned near the excluded divisor.

## Regulator response

Retain the original balanced inward path

\[
b(\delta)=\frac25-\frac{i\delta}{4\pi},\qquad
\Delta_1=1-2b(\delta),\qquad
\Delta_2=\Delta_3=\tau+b(\delta).
\tag{21}
\]

It gives the scalar fugacity $e^{2\pi i/5-\delta}$ and transverse flavor $p e^{4\pi i/5+\delta/2}$. For small positive $\delta$ all fugacities lie in the strict original chamber. The inherited balanced sequence is $\delta_N=\beta/N^2$.

For an arbitrary fixed section $Q$, the complete regulated numerator equivalent to (9) is

\[
F_b(Q)(u)=Q(u+2b)Q(u-b)^2+Q(u-2b)Q(u+b)^2.
\tag{22}
\]

For $Q=A+B$ in (10), keep a simple zero $u$ fixed and write $b=2/5+e$. A Taylor expansion using the exact eigensection relations gives

\[
\boxed{F_b(Q)(u)
=-5e^2 A(u)(z_0^2+z_0^3-1)
\left[A(u)(A''(u)+B''(u))-A'(u)^2+B'(u)^2\right]
+O_Q(e^3).}
\tag{23}
\]

Both the constant and first-order terms vanish identically on every component. In particular the first physical regulator derivative of every reduced Bethe equation vanishes there. The bracket in (23) is the explicit second-order source that must be balanced by a deformation of the roots. Equation (23) is at fixed rank and locally on the regular locus; its remainder constant is not asserted uniform in $N$ or near a boundary divisor.

The first-order cancellation can also be checked directly before differentiating any root. Insert $Q_k'=\zeta^{rk}A'+\zeta^{sk}B'$ into

\[
\partial_bF_b\big|_{b=2/5}
=2Q_4'Q_3^2-2Q_4Q_3Q_3'
-2Q_1'Q_2^2+2Q_1Q_2Q_2',
\]

then use $B=-A$ and $z_0^5=1$. The coefficients of both $A'$ and $B'$ vanish. The same finite expansion to second order gives (23). An exact symbolic reduction modulo $z_0^4+z_0^3+z_0^2+z_0+1$ checked (18) and (23); no numerical scan was used.

A positive regulator cannot simply be substituted into (10): translation by $b(\delta)$ no longer has order five, and its shifted evaluations are not the five eigensection values. Neither the normal rank (20) nor the second-order small residual proves persistence of the whole family. An actual continuation must solve the tangent compatibility conditions as well as the invertible normal equations, with estimates uniform on the physical sequence.

## Relation to exact residue assembly

The existing basic-sector theorem already gives a nonzero isolated residue of raw rate $3\beta/2$, uniformly on $\delta_N=\beta/N^2$, and a large modular collar contains no other regular root. Those are inherited results from [the basic sector](../../n4-sym-index-dressed-entropy/work/finite-beta-basic-bethe-sector.md) and [the modular collar](../../n4-sym-index-dressed-entropy/work/finite-beta-modular-bethe-collar.md), at the input's pinned evidence status. The present components lie outside that collar at zero regulator. They supply explicit complementary geometry, not a competing evaluated action.

[Generalized Bethe expansions, sections 2.2–2.4 and 6](https://arxiv.org/html/2411.12018v2) explains how continuous loci can localize to isolated residue prescriptions. Its concrete continuous calculation is for rank three; the contour-dependent residue integers are constrained using the independently computed index. Its large-rank continuous contribution remains a stated open direction. Therefore that paper does not supply an all-rank signed estimate for (13), or the needed coefficient-window bound.

For these components, a useful next calculation is now finite-dimensional and explicit: use (17) to integrate the $3K$ normal directions, retain the remaining $2K-1$-dimensional tangent current and its actual physical contour, and solve its regulated deformation using (23). The missing data include boundary strata where $A,B$ have a common zero or $Q$ has a repeated zero. Their contribution cannot be deleted on the basis of the regular normal form.

Finally, $p=q$ is a supporting specialization. It identifies a three-variable combination of original coefficients and does not extract the fourth charge $J_1-J_2$. Even a complete evaluation on this slice needs a neighborhood or another rigorous transfer that retains the four original charge windows. Neither that transfer nor a noncancellation estimate for the complete physical Bethe sum follows here.
