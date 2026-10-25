# A column-cleared Schur recurrence for the eight-site pencil

Date: 2026-10-25. This analytic reduction supplies a bounded arithmetic route for the actual midpoint-grid primitive pair \((n,k)=(3,5)\). It retains all eight coefficient directions and uses the high-row chart of the [exact minority-size Schur reduction](finite-beta-two-minority-heun-schur-reduction-39.md). The column support lowers the cleared determinant degree from thirty-six to thirty, with only an explicit scalar divisor. A separate exact trace-form calculation explains why the complete seven-state algebra cannot use a positive real weighted Hermite form. No determinant or root scan is used here, and no Bloch zero-exclusion theorem is claimed. The deduction awaits separate independent review.

## Entry and scalar pivot

Write

\[
A(z)=z^3+z^2+\rho z+q,
\qquad B(z)=\sum_{j=0}^5c_jz^j,
\qquad c_5=1.
\]

The accessory coefficients may be treated as elements of the seven-dimensional stationary quotient algebra. The formulas below also work before imposing that quotient. Let \(t=\theta\), and set \(A_0=q,A_1=\rho,A_2=A_3=1\). For the \(\beta=z^j\) column, the row-\(i\) coefficient is

\[
T_{ij}=A_{i-j}\left[(i+t)(i+t-8)
+\lambda\{5(i-j)-3(j+t)\}\right],
\tag{1}
\]

with out-of-range \(A\)-indices set to zero. For the \(\alpha=z^h\) column, \(0\le h\le2\), it is

\[
C_{ih}=c_{i-h}\left[(i+t)(i+t-8)
+\lambda\{5(h+t)-3(i-h)\}\right].
\tag{2}
\]

Use rows \(3,\ldots,7\) to eliminate \(\beta_0,\ldots,\beta_4\). The resulting upper triangular block has diagonal

\[
U_j=(j+t-5)(j+t+3-3\lambda),\qquad0\le j\le4.
\tag{3}
\]

Its diagonal depends only on \(t,\lambda\), not on either accessory coordinate. If \(|\lambda|<1\) and \(0\le t\le1/2\), every \(U_j\ne0\): the first factor is at most \(-1/2\), while the second has strictly positive real part. Frequency reflection covers \(1/2\le t\le1\). At \(t=0\), this chart is regular in the open coupling disk and retains the translation zero in the residual determinant. It should not be used without continuation at the boundary point \((t,\lambda)=(0,1)\).

Set \(v_j=j+t+3\). The three upper off-diagonal entries in row \(j+3\) are

\[
\begin{aligned}
V_{j,1}&=v_j(v_j-8)+\lambda(16-3v_j),\\
V_{j,2}&=\rho\,[v_j(v_j-8)+\lambda(8-3v_j)],\\
V_{j,3}&=q\,[v_j(v_j-8)-3\lambda v_j].
\end{aligned}
\tag{4}
\]

For source column \(h\), the eliminated coefficients satisfy

\[
U_j\beta_{j,h}+
\sum_{m=1}^3V_{j,m}\beta_{j+m,h}
=-C_{j+3,h}.
\tag{5}
\]

## Minimal column denominator

The source \(\alpha=z^h\) has output degree at most \(5+h\). Therefore

\[
\beta_{j,h}=0\quad\text{for}\quad j>m_h:=2+h.
\tag{6}
\]

Each source column needs only its own tail product:

\[
\Delta_j^{(h)}=\prod_{p=j}^{m_h}U_p,
\qquad
\delta_h=\Delta_0^{(h)},
\qquad
W_{j,h}=\Delta_j^{(h)}\beta_{j,h}.
\tag{7}
\]

Empty products are one and \(W_{j,h}=0\) for \(j>m_h\). Multiplication of (5) by \(\Delta_{j+1}^{(h)}\) gives the denominator-free recursion

\[
\boxed{
\begin{aligned}
W_{j,h}={}&-\Delta_{j+1}^{(h)}C_{j+3,h}
-V_{j,1}W_{j+1,h}\\
&-V_{j,2}U_{j+1}W_{j+2,h}
-V_{j,3}U_{j+1}U_{j+2}W_{j+3,h}.
\end{aligned}
}
\tag{8}
\]

Only scalar multiplication and coefficient-algebra multiplication occur. No inverse in the seven-state algebra is needed. The \(t\)-degree is bounded by

\[
\deg_tW_{j,h}\le2(m_h-j+1).
\tag{9}
\]

Let \(\Pi_j=\prod_{p=0}^{j-1}U_p\). The remaining low rows \(i=0,1,2\), after clearing source column \(h\) by \(\delta_h\), are

\[
\boxed{
\Gamma_{ih}
=\delta_h C_{ih}
+\sum_{j=0}^{i}T_{ij}\Pi_jW_{j,h}.
}
\tag{10}
\]

Thus the three columns of \(\Gamma\) have \(t\)-degrees at most \(8,10,12\), respectively.

## Exact determinant and acoustic factor

The high triangular determinant is \(\delta_2=\prod_{j=0}^4U_j\), while the column-cleared Schur determinant is \(\det\Gamma=(\delta_0\delta_1\delta_2)\det S_H\). Therefore

\[
\boxed{
\det H_t
=\frac{\det\Gamma}
{\delta_0\delta_1}
=\frac{\det\Gamma}
{(U_0U_1U_2)^2U_3}.
}
\tag{11}
\]

With the original \(\alpha\)-first monomial domain, moving the high rows first and the \(\beta\) columns first produces equal permutation signs, so there is no net sign in (11). Any consistent convention also cancels in \(\det H_t/\det K\).

The numerator in (11) has \(t\)-degree at most thirty. The known scalar divisor is monic of degree fourteen, leaving the required degree-at-most-sixteen determinant. Division by these scalar monic factors is exact in any commutative coefficient algebra; no field assumption or accessory pivot is needed. The calculation can then divide out \(t(1-t)\) and use reflection to obtain the degree-seven polynomial in \(s=t(1-t)\).

For zero exclusion on a regular cell, it is enough to retain \(\det H_t/[t(1-t)]\), because \(\det K\) is a known nonzero unit independent of frequency. A normalized determinant or inverse estimate must restore that multiplication-map factor. The chart does not eliminate an optical direction or the acoustic translation mode.

This improves the uniform five-pivot denominator construction: clearing every source column by \(\delta_2\) would create a degree-thirty-six numerator and a degree-twenty scalar divisor. Equation (11) keeps the source support and lowers both degrees without changing the target.

## Quotient arithmetic and positivity limitation

The finite accessory calculation gives a seven-dimensional staircase with leading monomials \(q^4,\rho^3,\rho^2q,\rho q^2\) and basis

\[
1,\rho,q,\rho^2,\rho q,q^2,q^3.
\]

The author calculation retains the exact Gröbner basis and both generator multiplication matrices in the [accessory algebra artifact](finite-beta-three-minority-accessory-algebra-41.json). The [bounded Schur program](finite-beta-three-minority-cleared-schur-41.py) has computed all nine entries of \(\Gamma\), saved as seven-vectors in the [compact matrix artifact](finite-beta-three-minority-cleared-schur-41.json). With multiplication by \(\rho\) and \(q\) cached in this basis, each intermediate in (8)–(11) remains a seven-vector with the explicit frequency-degree bounds above. The recurrence itself needs no Gröbner calculation or accessory inverse.

The compact matrix construction completed before the more expensive final determinant expansion. That expansion was stopped at batch closure; the preserved program deliberately emits the matrix only. Equations (8)–(11) give its exact interpretation, but no expanded nonacoustic polynomial or nonzero-frequency stability certificate is claimed.

At zero coupling the actual primitive accessory polynomial factors as

\[
(\rho-1)(\rho^2+1)(\rho^2+2\rho-1)(9\rho^2-10\rho+3).
\]

Its real coefficient algebra is \(\mathbb R^3\times\mathbb C^2\). Each real factor contributes one positive direction to \(\operatorname{Tr}(m_{fg})\); each complex factor contributes the real form \(2\operatorname{Re}(fg)\), with one positive and one negative direction. The unweighted trace form therefore has inertia \((5,2)\).

More generally, let a real algebraic weight take the value \(w=\alpha+i\beta\ne0\) at one complex factor. In the real basis \(1,i\), the weighted trace form is

\[
2\begin{pmatrix}\alpha&-\beta\\-\beta&-\alpha\end{pmatrix},
\qquad
\det=-4(\alpha^2+\beta^2)<0.
\tag{12}
\]

It still has one positive and one negative direction. A weight that vanishes there makes the form degenerate instead. Thus no real scalar weight can make the complete seven-state trace/Hermite form positive definite. A positivity proof must isolate the adjacent real branch or use an explicitly different conjugating structure. This obstruction does not prevent the exact quotient calculation above or a matrix zero-exclusion certificate of another kind.
