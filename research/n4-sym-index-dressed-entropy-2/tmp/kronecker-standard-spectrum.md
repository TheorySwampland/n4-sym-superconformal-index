# Kronecker formula and a nontorsion spectral zero

Date: 2026-10-28. Eleventh analytic batch. Status: exact character formula and an explicit obstruction to a torsion-only zero factorization, awaiting independent review. This companion leaves [arithmetic standard isolation](tall-standard-spectrum.md) intact and proves no quantitative inverse-determinant bound.

The complete standard eigenvalue is an exact second-dilation difference of a Kronecker theta quotient on the quotient elliptic curve. The period-carry constant in the raw character sum must be corrected before using this description. As a meromorphic function of the flavor parameter, the eigenvalue has additional zeros that need not be torsion. An explicit order-three example below proves this obstruction algebraically.

## Completed character section

Use the group and character

\[
H=\left\{\frac jm+\frac{k}{n}\left(\tau+\frac rm\right)\right\},
\qquad N=mn,
\]
\[
\chi_{b,c}(j,k)=\exp\left[2\pi i\left(
\frac{bj}{m}+\left(\frac cn+\frac{br}{mn}\right)k\right)\right].
\tag{1}
\]

Let

\[
E_1(t;\tau)=\frac{\theta_1'(t;\tau)}{\theta_1(t;\tau)},
\qquad
\widehat E_1(t;\tau)=E_1(t;\tau)
+2\pi i\frac{\operatorname{Im}t}{\operatorname{Im}\tau}.
\tag{2}
\]

The completed function is odd and doubly periodic. For a nontrivial character put

\[
T_\chi(t)=\sum_{h\in H}\chi(h)^{-1}\widehat E_1(t+h;\tau).
\tag{3}
\]

Because \(\sum_H\chi^{-1}=0\), the antiholomorphic part in \(t\) cancels. In the notation \(\ell=\theta_0'/\theta_0=E_1+\pi i\), this is

\[
T_\chi(t)=\sum_{h\in H}\chi(h)^{-1}\ell(t+h;\tau)
+2\pi i\sum_{h\in H}\chi(h)^{-1}
\frac{\operatorname{Im}h}{\operatorname{Im}\tau}.
\tag{4}
\]

The second term is generally nonzero. It corrects the additive constants generated when an \(H\)-translation carries a representative through a nome period. The corrected function obeys exactly

\[
T_\chi(t+h_0)=\chi(h_0)T_\chi(t).
\tag{5}
\]

On the quotient \(E_\tau/H\), it is a meromorphic section of the flat line bundle with these multipliers, with one simple pole at the origin and residue one in the original \(t\)-coordinate.

Write

\[
\tau'=\frac{m\tau+r}{n},\qquad
\eta_\chi=\frac{b\tau-c}{n},
\qquad
\Phi(z,\eta;\tau')=
\frac{\theta_1'(0;\tau')\theta_1(z+\eta;\tau')}
{\theta_1(z;\tau')\theta_1(\eta;\tau')}.
\tag{6}
\]

For \(\chi\ne1\), \(\eta_\chi\) is not a period on \(E_{\tau'}\). The exact formula is

\[
\boxed{T_\chi(t)=
m e^{2\pi i bt}\Phi(mt,\eta_\chi;\tau').}
\tag{7}
\]

To prove it, translation by \(1/m\) multiplies the right side by \(e^{2\pi ib/m}\). Translation by \((\tau+r/m)/n\) multiplies it by

\[
\exp\left[2\pi i\left(
\frac b m\tau'-\eta_\chi\right)\right]
=\exp\left[2\pi i\left(\frac cn+\frac{br}{mn}\right)\right].
\]

Its pole and residue agree with (3). Their difference is an entire function on the universal cover with unitary period multipliers. It is bounded on the plane and hence constant; a nontrivial multiplier then forces that constant to vanish.

The trivial-character identity is

\[
\boxed{\sum_{h\in H}\widehat E_1(t+h;\tau)
=m\widehat E_1(mt;\tau').}
\tag{8}
\]

Both sides have the same poles and residues. Their antiholomorphic derivatives are \(-N\pi/\operatorname{Im}\tau\), so their difference is an entire elliptic function. Oddness makes its constant zero.

## Exact spectral formula

For any function \(f\), define

\[
\mathfrak D f(t)=f(2t)-f(-2t)-2f(t)+2f(-t).
\tag{9}
\]

The full multiplier kernel is

\[
\mathcal K(h,\alpha)=\frac1{2\pi i}
\left[\ell(h+2\alpha)-\ell(h-2\alpha)
-2\ell(h+\alpha)+2\ell(h-\alpha)\right].
\]

Its complete raw eigenvalue is

\[
\Lambda_\chi(\alpha)
=\sum_{h\in H}\mathcal K(h,\alpha)[1-\chi(h)^{-1}].
\tag{10}
\]

Every completion term and every constant in (4) is annihilated by \(\mathfrak D\). Consequently

\[
\Lambda_\chi=\frac1{2\pi i}
\mathfrak D\left[
\sum_{h\in H}\widehat E_1(\,\cdot+h)-T_\chi\right](\alpha).
\tag{11}
\]

Put \(z=m\alpha\), \(\kappa=2\pi ib/m\), and

\[
S_\chi(z)=e^{\kappa z}\Phi(z,\eta_\chi;\tau')
+e^{-\kappa z}\Phi(z,-\eta_\chi;\tau').
\]

Using \(\Phi(-z,\eta)=-\Phi(z,-\eta)\) gives the useful exact expression

\[
\boxed{\Lambda_\chi(\alpha)=
\frac{m}{2\pi i}\left[
2E_1(2z;\tau')-4E_1(z;\tau')
-S_\chi(2z)+2S_\chi(z)\right].}
\tag{12}
\]

This includes the complete winding and every alias. No large-grid or small-nome limit is taken. The untwisted part is also

\[
2E_1(2z)-4E_1(z)=
\frac{\wp''(z)}{\wp'(z)}.
\tag{13}
\]

Equation (12) is a difference of theta quotients, not an established product factorization.

## Divisor after removing the character kernel

Let \(d=\operatorname{ord}\chi\ge2\), let \(K=\ker\chi\), and pass to \(E_0=E_\tau/K\). The image \(G=H/K\) is cyclic of order \(d\), and the induced character is faithful. Equation (8), applied to \(K\), shows that (10) descends exactly to the same finite sum over \(G\), with the Weierstrass functions of \(E_0\). Their periods use the original differential \(dt\); this retains the isogeny normalization.

The eigenvalue is an odd elliptic function of \(\alpha\) on \(E_0\). At a point \(t\in G\), write \(\chi(t)=e^{i\theta}\). Its residue in the coordinate \(\alpha-t\) is

\[
\operatorname{Res}_{\alpha=t}\Lambda_\chi
=-\frac{2(1-\cos\theta)^2}{2\pi i}.
\tag{14}
\]

Indeed the two doubled arguments contribute
\(\tfrac12[2-\chi(t)^2-\chi(t)^{-2}]\), while the two ordinary arguments contribute
\(-2[2-\chi(t)-\chi(t)^{-1}]\). Their sum is the numerator in (14).

If \(t\notin G\) but \(2t\in G\), the residue is

\[
\operatorname{Res}_{\alpha=t}\Lambda_\chi
=\frac{1-\cos\arg\chi(2t)}{2\pi i}.
\tag{15}
\]

There are no other poles. The poles are simple, with total degree

\[
\boxed{\deg\operatorname{Pole}(\Lambda_\chi)=
\begin{cases}
4d-4,&d\text{ odd},\\
4d-3,&d\text{ even}.
\end{cases}}
\tag{16}
\]

For the count, \(G\setminus\{0\}\) supplies \(d-1\) poles. The set of points with \(2t\in G\setminus\{0\}\) has \(4d-4\) elements, of which \(d-\gcd(2,d)\) already belong to \(G\).

At the origin, the linear Taylor term in (10) cancels, and the \(h=0\) singular term has weight zero. Hence \(\Lambda_\chi\) vanishes to order at least three there. It also vanishes at every regular nonzero two-torsion point of \(E_0\), by oddness. There are three such forced points for odd \(d\), and two for even \(d\). Equation (16) generally leaves additional zeros.

## Order-two factor

For \(d=2\), let \(t\) generate \(G\), and set

\[
e=\wp(t),\qquad
X=\wp(\alpha),\qquad Y=\wp'(\alpha),
\]
\[
P(X)=4X^3-g_2X-g_3,\qquad
M(X)=6X^2-g_2/2,\qquad M_e=M(e).
\tag{17}
\]

Here \(P(e)=0\). A direct addition-formula calculation gives

\[
\boxed{\Lambda_\chi(\alpha)=
\frac1{\pi i}\,
\frac{Y M_e}
{(X-e)[(X-e)^2-M_e/2]}.}
\tag{18}
\]

The zero divisor is precisely the forced one described above: the origin with order three and the two regular nonzero half-periods with order one. This low-order case has no additional moving zero.

## Order-three obstruction

For \(d=3\), let \(t\) generate \(G\), and retain (17). The symmetric weights of the two nonzero group elements add to three. Therefore

\[
\Lambda_\chi(\alpha)=\frac3{2\pi i}\mathcal K_e(\alpha),
\]
\[
\mathcal K_e(\alpha)=
2\zeta(2\alpha)-4\zeta(\alpha)
+\frac{\wp'(2\alpha)}{\wp(2\alpha)-e}
-\frac{2\wp'(\alpha)}{\wp(\alpha)-e}.
\tag{19}
\]

This follows from

\[
\zeta(t+u)-\zeta(t-u)
=2\zeta(u)+\frac{\wp'(u)}{\wp(u)-\wp(t)}.
\]

For any \(e\), the duplication formula reduces (19) to

\[
\mathcal K_e=
\frac{4Y A_e(X)}
{[M(X)^2-4P(X)(2X+e)](X-e)},
\]
\[
A_e(X)=M_eX^2-(2g_2e+3g_3)X
-\frac{g_2e^2}{2}-\frac{g_2^2}{8}-3g_3e.
\tag{20}
\]

Because \(3t=0\), duplication gives \(M_e^2=12eP(e)\). Away from the exceptional cases \(eM_e=0\), it follows that

\[
A_e(X)=M_e(X-e)(X-v),\qquad
\boxed{v=-\frac e2+\frac{g_2}{8e}.}
\tag{21}
\]

After cancellation, the exact expression is

\[
\boxed{\mathcal K_e=
\frac{4M_eY(X-v)}
{M(X)^2-4P(X)(2X+e)}.}
\tag{22}
\]

Besides the forced triple zero at the origin and the three regular half-period zeros, (22) has the pair \(\wp(\alpha)=v\). That pair need not be torsion.

Here is an explicit algebraic example. Take

\[
\mathcal E:\quad y^2+3xy-3y=x^3,\qquad t=(0,0).
\tag{23}
\]

The point \(t\) has order three. In Weierstrass coordinates

\[
X=x+\frac34,\qquad Y=2y+3x-3,
\]
\[
Y^2=4X^3-\frac{99}{4}X+\frac{207}{8},
\qquad e=\frac34,\qquad v=\frac{15}{4}.
\tag{24}
\]

The point \(P=(3,3)\) has \(X=v\) and \(Y=12\), and hence is an eigenvalue zero in (22). It is not a pole: \(\wp(2P)=3/2\ne e\). Direct substitution into (19) gives \(6+2-8=0\).

The point \(P\) has infinite order. The curve has discriminant \(-2916\), so it has good reduction at five and seven, where direct finite-field counts give

\[
\#\mathcal E(\mathbb F_5)=9,\qquad
\#\mathcal E(\mathbb F_7)=12.
\]

Reduction of rational torsion forces its order to divide three. But the rational doubling formula gives

\[
2P=\left(\frac34,\frac98\right)\ne -P=(3,-9).
\tag{25}
\]

Thus \(P\) is not torsion. The rational group law, discriminant, and the two finite-field counts were also checked exactly in Sage; the argument above does not depend on a numerical approximation or scan.

## Consequence for inverse control

The exact Kronecker expression (12) is a valid route to modularly adapted estimates. The divisor degree (16) depends on the character order, which can be as large as the full rank; it is not uniformly bounded for all characters.

The explicit infinite-order zero (23)–(25) rules out a universal product whose zeros are only prescribed torsion shifts. A theta quotient with moving nontorsion zeros can still represent the eigenvalue, but its value at the physical torsion section needs a quantitative separation estimate from those zeros. The qualitative modular argument proves that this separation is nonzero at the algebraic nome, without controlling its size.

The example concerns an auxiliary elliptic curve and flavor point. It is not a zero at the physical prime regulator and does not contradict the all-standard isolation theorem. No estimate for the inverse determinant, the complete standard sum, the nonstandard current, or the four-charge window follows here.
