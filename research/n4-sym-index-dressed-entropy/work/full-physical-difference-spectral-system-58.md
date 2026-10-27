# Full physical difference spectral system

The complete physical source has an exact finite multiplicative-difference representation. Four nome shifts of its one-sided infinite product equal eight shifted characteristic polynomials at every finite rank. The balanced two-sided pair force obeys the homogeneous version of the same difference equation. Its first nome difference is an elliptic function with a finite theta divisor; the force itself generally has infinitely many poles. Thus the natural exact structure is an elliptic difference spectral problem with prescribed divisor and analytic data, rather than an automatic finite algebraic one-cut curve.

## Source and product

Let \(0<|p|,|q|,|x_j|<1\) and

\[
pq=x_1x_2x_3,\qquad
a_m=1-f_m
=\frac{\prod_{j=1}^3(1-x_j^m)}
{(1-p^m)(1-q^m)}.
\tag{1}
\]

These identities apply to all four physical phases. In particular they apply throughout the scale family \(|x_j|=e^{-c}\), \(|p|=e^{-c/17}\), \(|q|=e^{-50c/17}\); they impose no additional phase relation.

For \(S\subset\{1,2,3\}\), write

\[
x_S=\prod_{j\in S}x_j,\qquad x_\varnothing=1,\qquad
\epsilon_S=(-1)^{|S|}.
\]

Let \(T_bh(z)=h(bz)\). Define the convergent germ and its normalized exponential by

\[
H(z)=\sum_{m\ge1}a_m z^m,\qquad
\Psi(z)=\exp\left[-\sum_{m\ge1}\frac{a_mz^m}{m}\right],
\qquad |z|<1.
\tag{2}
\]

With \((t;p,q)_\infty=\prod_{r,s\ge0}(1-tp^rq^s)\), the complete product is

\[
\Psi(z)=\prod_{S\subset\{1,2,3\}}
(x_Sz;p,q)_\infty^{\epsilon_S}.
\tag{3}
\]

This gives a meromorphic continuation to \(\mathbb C^*\), with \(\Psi(0)=1\) in its original germ. No source mode is truncated.

Define the finite rational factor and its logarithmic derivative by

\[
r(z)=\prod_S(1-x_Sz)^{\epsilon_S}
=\frac{(1-z)\prod_{i<j}(1-x_ix_jz)}
{\prod_j(1-x_jz)(1-pqz)},
\]

\[
R(z)=\sum_S\epsilon_S\frac{x_Sz}{1-x_Sz}
=-z\partial_z\log r(z).
\tag{4}
\]

Coefficient multiplication in (1), or direct cancellation of the product (3), yields the exact identities

\[
\boxed{\quad
\frac{\Psi(z)\Psi(pqz)}{\Psi(pz)\Psi(qz)}=r(z),
\qquad
(1-T_p)(1-T_q)H(z)=R(z).
\quad}
\tag{5}
\]

The second formula also reads

\[
(1-T_p)(1-T_q)H
=(1-T_{x_1})(1-T_{x_2})(1-T_{x_3})
\frac{z}{1-z}.
\]

The Taylor normalization at zero selects the full physical solution of (5): every positive coefficient is uniquely divided by \((1-p^m)(1-q^m)\).

## Finite rank characteristic polynomial

For arbitrary nonzero holonomies \(z_1,\ldots,z_N\), set

\[
Q_N(z)=\prod_{i=1}^N(1-z/z_i),\qquad
\Psi_N(z)=\prod_{i=1}^N\Psi(z/z_i).
\]

Multiplying (5) gives the exact finite-rank spectral relation

\[
\boxed{\quad
\frac{\Psi_N(z)\Psi_N(pqz)}{\Psi_N(pz)\Psi_N(qz)}
=\prod_SQ_N(x_Sz)^{\epsilon_S}
=
\frac{Q_N(z)\prod_{i<j}Q_N(x_ix_jz)}
{\prod_jQ_N(x_jz)Q_N(pqz)}.
\quad}
\tag{6}
\]

In the last expression the product \(i<j\) ranges over the three chiral labels, not the \(N\) holonomies. Formula (6) couples the complete infinite physical product to eight evaluations of one degree-\(N\) polynomial.

Use the ordinary normalized holonomy resolvent and the one-sided physical logarithmic force

\[
\Omega_N(z)=\frac1N\sum_{i=1}^N\frac{z+z_i}{z-z_i},
\qquad
V_N(z)=\frac1N z\partial_z\log\Psi_N(z)
=-\frac1N\sum_{i=1}^NH(z/z_i).
\]

Since

\[
\frac1N z\partial_z\log Q_N(z)
=\frac{\Omega_N(z)+1}{2},
\qquad \sum_S\epsilon_S=0,
\]

the logarithmic derivative of (6) is

\[
\boxed{\quad
(1-T_p)(1-T_q)V_N
=\frac12(1-T_{x_1})(1-T_{x_2})(1-T_{x_3})\Omega_N.
\quad}
\tag{7}
\]

This is an exact relation at every rank, not an equation obtained after discarding the higher physical modes. At the original germ, \(V_N(0)=0\) and \(\Omega_N(0)=-1\).

## Balanced pair and homogeneous completion

Use the product convention

\[
\Gamma_e(t;p,q)=\frac{(pq/t;p,q)_\infty}{(t;p,q)_\infty}.
\]

The full unordered physical pair factor is

\[
W(z)=
\frac{\prod_{j=1}^3\Gamma_e(x_jz;p,q)\Gamma_e(x_j/z;p,q)}
{\Gamma_e(z;p,q)\Gamma_e(1/z;p,q)}.
\tag{8}
\]

Balancing and the reflection identity \(\Gamma_e(t)\Gamma_e(pq/t)=1\) give

\[
\boxed{\quad
W(z)=\Psi(z)\Psi(1/z)
=\prod_S\Gamma_e(x_Sz;p,q)^{-\epsilon_S}.
\quad}
\tag{9}
\]

The complement \(S\mapsto S^c\) has \(x_{S^c}=pq/x_S\) and \(\epsilon_{S^c}=-\epsilon_S\). Therefore

\[
r\left(\frac1{pqz}\right)=r(z)^{-1},
\qquad
R\left(\frac1{pqz}\right)=R(z).
\tag{10}
\]

For the first identity, the extra factors from \(1-1/(x_Sz)=-(1-x_Sz)/(x_Sz)\) cancel because \(\sum_S\epsilon_S=0\) and \(\prod_Sx_S^{\epsilon_S}=1\). Thus no logarithm branch is needed. Equations (5), (9), and (10) imply

\[
\boxed{\quad
W(z)W(pqz)=W(pz)W(qz).
\quad}
\tag{11}
\]

The logarithmic physical pair force is consequently

\[
K(z)=z\partial_z\log W(z)=H(1/z)-H(z),\qquad K(1/z)=-K(z),
\]

\[
\boxed{\quad
K(z)-K(pz)-K(qz)+K(pqz)=0.
\quad}
\tag{12}
\]

Here \(H\) is meromorphically continued from (2). The two terms in \(H(1/z)-H(z)\) must not be interpreted as simultaneously convergent Taylor series. The homogeneous equation arises from the complete balanced pair; it does not mean that the physical force vanishes.

For every fixed holonomy configuration, the paired probe product

\[
B_N(z)=\prod_{i=1}^NW(z/z_i)
\]

satisfies (11) as well, and

\[
F_N(z)=\frac1N z\partial_z\log B_N(z)
=\frac1N\sum_{i=1}^NK(z/z_i)
\]

satisfies (12) away from its poles. Evaluating a physical finite-rank saddle requires omitting the self term: the equations are \(\sum_{j\ne i}K(z_i/z_j)=0\). The holonomy-independent physical scalar does not change these force equations.

## Elliptic increment and divisor

Define \(\theta(t;q)=(t;q)_\infty(q/t;q)_\infty\), so

\[
\Gamma_e(pt;p,q)=\theta(t;q)\Gamma_e(t;p,q),
\qquad
\theta(qt;q)=-t^{-1}\theta(t;q).
\]

The first nome quotient of the complete pair is the finite theta quotient

\[
E_p(z)=\frac{W(pz)}{W(z)}
=\prod_S\theta(x_Sz;q)^{-\epsilon_S}.
\tag{13}
\]

The same cancellations as in (10) give

\[
E_p(qz)=E_p(z),\qquad
K(pz)-K(z)=z\partial_z\log E_p(z).
\tag{14}
\]

Thus the first \(p\)-difference of the force is a meromorphic function on the elliptic curve \(\mathbb C^*/q^{\mathbb Z}\), with at most eight simple pole locations \(z=x_S^{-1}\) modulo \(q^{\mathbb Z}\), after combining coincident locations. The analogous first \(q\)-difference is elliptic with nome \(p\). Each increment has a finite elliptic description even when the original force is not elliptic.

The full divisor is retained explicitly by (3):

\[
\operatorname{div}\Psi
=\sum_S\epsilon_S\sum_{r,s\ge0}
[x_S^{-1}p^{-r}q^{-s}],
\]

\[
\boxed{\quad
\operatorname{div}W
=\sum_S\epsilon_S\sum_{r,s\ge0}
\left([x_S^{-1}p^{-r}q^{-s}]+[x_Sp^rq^s]\right).
\quad}
\tag{15}
\]

These are signed divisor sums, so all balancing cancellations and coincident multiplicities are combined rather than ignored. A point \(\zeta\) of order \(n_\zeta\) in (15) gives

\[
K(z)=\frac{n_\zeta\zeta}{z-\zeta}+O(1).
\tag{16}
\]

In particular \(W\) has a double zero at \(z=1\), the Haar collision, and \(K\) has residue \(2\) there.

For generic independent physical phases the vector factor already gives infinitely many uncanceled divisor points. Indeed

\[
\frac1{\Gamma_e(z)\Gamma_e(1/z)}
=-z^{-1}\theta(z;p)\theta(z;q),
\tag{17}
\]

with zeros on \(p^{\mathbb Z}\cup q^{\mathbb Z}\); generic chiral translates do not cancel them. Hence \(K\) is generically not algebraic over \(\mathbb C(z)\): an algebraic function has only finitely many finite singular locations, whereas these poles accumulate at zero and infinity.

This statement concerns the force. It does not prove that every special equilibrium resolvent must be nonalgebraic; a particular measure can produce additional cancellations.

## Continuum spectral problem and closure requirement

For a fixed finite complex measure \(\mu\) of mass one on a candidate contour \(C\), define

\[
\Omega(z)=\int_C\frac{z+w}{z-w}\,d\mu(w),\qquad
V(z)=-\int_CH(z/w)\,d\mu(w),\qquad
F(z)=\int_CK(z/w)\,d\mu(w).
\tag{18}
\]

On common analytic domains, with all terms using the same measure and contour, the exact identities pass under the integral:

\[
(1-T_p)(1-T_q)V
=\frac12(1-T_{x_1})(1-T_{x_2})(1-T_{x_3})\Omega,
\qquad
(1-T_p)(1-T_q)F=0.
\tag{19}
\]

The force difference \(F(pz)-F(z)\) is \(q\)-elliptic. Its singular support is made from the finite theta-divisor translates of \(C\); the full force contains all the translates prescribed by (15).

In the annular germ where the full decaying source series converges on the relevant ratios,

\[
K(z)=\frac{z+1}{z-1}
+\sum_{m\ge1}f_m(z^m-z^{-m}),
\]

\[
F(z)=\Omega(z)+
\sum_{m\ge1}f_m\bigl(z^m\rho_{-m}-z^{-m}\rho_m\bigr),
\qquad \rho_m=\int_Cw^m\,d\mu(w).
\tag{20}
\]

Consequently the original continuum saddle requires the mean boundary value of \(F\) to vanish on its occupied cut, equivalently the self-consistent force condition

\[
\frac{\Omega_+(z)+\Omega_-(z)}2
+\sum_{m\ge1}f_m\bigl(z^m\rho_{-m}-z^{-m}\rho_m\bigr)=0,
\qquad z\in C,
\tag{21}
\]

whenever this germ reaches the cut. Outside that domain the meromorphic formula (18) supplies the continuation. The density jump, mass normalization, cut location, and physical contour continuation must be imposed together. Equation (19) is linear for a fixed measure; (21) becomes nonlinear because both that measure and its cut are unknown.

The homogeneous difference equation alone does not supply these data. For example, adding a meromorphic \(p\)-periodic or \(q\)-periodic function preserves its homogeneous part. In addition, iterating the \(p\)-shift on the \(q\)-elliptic curve generally produces an infinite orbit of the divisor and cut translates. That orbit is finite precisely when \(p^L\in q^{\mathbb Z}\) for some positive integer \(L\). In the stated physical modulus family this requires

\[
L=50M,\qquad M(51\alpha-\sigma)\in2\pi\mathbb Z
\]

for an integer \(M>0\). It is a special phase condition, not a property of the full four-phase torus. Even on such a torsion locus, (13) can be nonconstant and the period and cut data remain necessary.

Equations (6), (7), (12), and (19) therefore give an exact full-source difference spectral system. A finite algebraic closure, a contributing one-cut saddle, or an upper bound for the actual exceptional-region index requires additional analytic and physical-cycle information; none follows from the finite number of shifts alone.
