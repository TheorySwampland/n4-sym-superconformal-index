# Finite determinant density current

Date: 2026-10-25. Batch 43. The one-box finite Macdonald density defect is an exact finite determinant commutator. Its apparent infinite resolvent reduces to an \(N\)-term adjugate current by the finite spectral characteristic polynomial. The numerator has a finite difference-operator expression in the original variables, with no Macdonald projectors. This is an algebraic compression of the complete density current; it supplies no analytic coefficient-norm estimate for the physical weighted trace.

## Finite chamber and prior input

Work on symmetric polynomials in \(N\) variables over \(\mathbb Q(h,u)\), with the finite monic Macdonald basis \(P_\mu\), \(\ell(\mu)\le N\). Put \(M=M_{p_1}\). The density is the diagonal operator

\[
D_NP_\mu=D_{N,\mu}P_\mu,
\qquad
D_{N,\mu}=\prod_{i=1}^N
\frac{(u^{N-i+1};h)_{\mu_i}}
     {(hu^{N-i};h)_{\mu_i}}.
\tag{1}
\]

Its inverse is used only on this finite chamber. No inverse of the zero-extended density on the full stable space is asserted.

For an admissible addition in row \(i\), define

\[
x_i(\mu)=h^{\mu_i}u^{N-i},
\qquad
MP_\mu=\sum_{i\text{ admissible}}m_i(\mu)P_{\mu+\mathbf e_i}.
\tag{2}
\]

The already established [one-box density ratio](ward-macdonald-density-conjugation.md), equation (25), is

\[
\frac{D_{N,\mu+\mathbf e_i}}{D_{N,\mu}}
=\frac{1-ux_i}{1-hx_i},
\qquad
\frac{D_{N,\mu+\mathbf e_i}}{D_{N,\mu}}-1
=\frac{(h-u)x_i}{1-hx_i}.
\tag{3}
\]

Equation (3) is input, not a new result of this note. In particular it has no additional factor \(1-h\). Define the complete relative density current

\[
L_N=[D_N,M]D_N^{-1}=D_NMD_N^{-1}-M.
\tag{4}
\]

Its matrix coefficient on the edge in (2) is \((h-u)m_i(\mu)x_i/(1-hx_i)\).

## Finite spectral determinant

Let \(\mathscr E_{N,r}\), \(0\le r\le N\), be the commuting finite Macdonald difference operators, normalized by

\[
\mathscr E_{N,r}P_\mu
=e_r\bigl(x_1(\mu),\ldots,x_N(\mu)\bigr)P_\mu,
\qquad \mathscr E_{N,0}=I.
\tag{5}
\]

These are difference operators, not multiplication by the elementary symmetric functions. Define

\[
\Delta_N(z)=\sum_{r=0}^N(-z)^r\mathscr E_{N,r},
\qquad
\Delta_N(z)P_\mu=\prod_{j=1}^N(1-zx_j(\mu))P_\mu.
\tag{6}
\]

For each \(r\ge1\), the divided commutator

\[
\mathscr J_{N,r}=\frac{[\mathscr E_{N,r},M]}{h-1}
\tag{7}
\]

has the exact one-box coefficient

\[
\mathscr J_{N,r}:\quad
m_i(\mu)x_i(\mu)
e_{r-1}\bigl(x_1(\mu),\ldots,\widehat{x_i(\mu)},\ldots,x_N(\mu)\bigr).
\tag{8}
\]

Indeed adding a box multiplies precisely \(x_i\) by \(h\). The difference of the two elementary spectral eigenvalues is therefore \((h-1)x_ie_{r-1}(x_{\widehat i})\). The division in (7) is an exact cancellation in the full commutator.

Set

\[
\mathscr J_N(z)=\sum_{r=1}^N(-z)^{r-1}\mathscr J_{N,r}.
\tag{9}
\]

Then its complete numerator on the edge \(i\) is

\[
m_i(\mu)x_i\prod_{j\ne i}(1-zx_j).
\tag{10}
\]

Consequently right multiplication by \(\Delta_N(z)^{-1}\) cancels every spectator factor and gives

\[
\mathscr J_N(z)\Delta_N(z)^{-1}:\quad
m_i(\mu)\frac{x_i}{1-zx_i}.
\tag{11}
\]

This cancellation takes place before any absolute value. The order of the factors is essential: \(\Delta_N(z)^{-1}\) acts on the input partition \(\mu\).

Comparing (3) and (11) proves the finite current identity

\[
\boxed{
L_N=(h-u)\mathscr J_N(h)\Delta_N(h)^{-1}
=\frac{h-u}{h(1-h)}[\Delta_N(h),M]\Delta_N(h)^{-1}.
}
\tag{12}
\]

The second expression follows from
\([\Delta_N(z),M]=z(1-h)\mathscr J_N(z)\). The first expression in (12) displays the canceled factors and does not introduce artificial divisions by \(h\) or \(1-h\).

An equivalent relation without an inverse determinant is

\[
h(1-h)D_NMD_N^{-1}\Delta_N(h)
=(h-u)\Delta_N(h)M+(u-h^2)M\Delta_N(h).
\tag{12a}
\]

Every eigenvalue of \(\Delta_N(h)\) is
\(\prod_j(1-h^{\mu_j+1}u^{N-j})\), with constant term one. Thus this inverse is defined formally in the native parameters throughout the finite chamber. In particular no singular evaluation at \(z=1\), and no deletion of a finite-rank boundary factor, is used.

## Difference-operator numerator

There is a finite-variable realization of the numerator in (12). For \(Z=(Z_1,\ldots,Z_N)\), let \(T_I\) multiply \(Z_i\) by \(h\) for each \(i\in I\), and put

\[
a_I(Z)=\prod_{\substack{i\in I\\j\notin I}}
\frac{uZ_i-Z_j}{Z_i-Z_j}.
\]

The standard finite Macdonald operator formula is

\[
\mathscr E_{N,r}
=u^{r(r-1)/2}\sum_{|I|=r}a_I(Z)T_I.
\tag{13}
\]

This normalization and its spectral eigenvalues are recorded in [Kirillov--Noumi, *q-Difference raising operators for Macdonald polynomials*, §1, equations (1.1)--(1.4)](https://arxiv.org/pdf/q-alg/9605005). Since
\(T_Ip_1-p_1T_I=(h-1)(\sum_{i\in I}Z_i)T_I\), equation (7) becomes

\[
\boxed{
\mathscr J_{N,r}
=u^{r(r-1)/2}
\sum_{|I|=r}\left(\sum_{i\in I}Z_i\right)a_I(Z)T_I.
}
\tag{14}
\]

Thus (9) is an \(N\)-term finite difference current in the original variables. The sum preserves symmetric polynomials because it is the complete commutator (7). The apparent coordinate poles in the individual summands of (14) must remain inside that sum; taking their norms separately would discard the polynomial cancellation.

The same standard operator formula has the determinant form

\[
\Delta_N(z)
=\frac{1}{\det[Z_i^{N-j}]_{i,j=1}^N}
\det\!\left[Z_i^{N-j}\bigl(1-zu^{N-j}T_{\{i\}}\bigr)\right]_{i,j=1}^N.
\tag{14a}
\]

Applied to a symmetric polynomial, its numerator is alternating and therefore divisible by the Vandermonde over \(\mathbb Z[h,u,z]\). Thus \(\Delta_N(z)\) preserves symmetric polynomials over that coefficient ring, and \(\Delta_N(h)=I+O(h)\) has a formal inverse on every fixed degree block without introducing spectral projectors. Likewise the divided commutator (7) is polynomial in the fixed coordinates: its numerator vanishes at \(h=1\), and division by \(h-1\) is exact coefficient by coefficient. This is a regularity statement, not a bound for the resulting inverse or current.

More explicitly, let \(\mathsf A(z)\) be the matrix in (14a), and let \(\mathsf A^{[i]}(z)\) replace its \(i\)-th row by \([Z_i^{N-j+1}u^{N-j}T_{\{i\}}]_{j=1}^N\). Taking its commutator with \(M\) one row at a time gives the finite adjugate expression

\[
\mathscr J_N(z)
=\frac{\sum_{i=1}^N\det\mathsf A^{[i]}(z)}{\det[Z_i^{N-j}]_{i,j=1}^N}.
\tag{14b}
\]

## Cayley--Hamilton reduction

Put \(Q_N=\mathscr E_{N,1}\), and define the complete marked currents

\[
\mathscr C_0=M,
\qquad
\mathscr C_m=\left(\frac{\operatorname{ad}_{Q_N}}{h-1}\right)^mM
\quad(m\ge1).
\tag{15}
\]

The coefficient of \(\mathscr C_m\) on the edge \(i\) is \(m_i(\mu)x_i^m\), since the change of the first spectral eigenvalue is \((h-1)x_i\). The finite characteristic polynomial of \(x_1,\ldots,x_N\) therefore proves

\[
\boxed{
\mathscr C_N
-\mathscr C_{N-1}\mathscr E_{N,1}
+\mathscr C_{N-2}\mathscr E_{N,2}
-\cdots+(-1)^N\mathscr C_0\mathscr E_{N,N}=0.
}
\tag{16}
\]

All spectral operators in (16) act on the right. With that ordering, each matrix coefficient is exactly \(m_i(\mu)\prod_j(x_i-x_j)=0\).

Equivalently, the infinite marked-current series has the finite rational form

\[
\boxed{
\sum_{m\ge1}z^{m-1}\mathscr C_m
=\mathscr J_N(z)\Delta_N(z)^{-1}.
}
\tag{17}
\]

Thus the Sylvester relation

\[
(h-1)L_N-h[Q_N,L_N]=(h-u)[Q_N,M]
\tag{18}
\]

has the explicit finite determinant solution (12). Equation (18) follows directly from the edge multiplier in (3), while (16)--(17) explain why its apparent infinite resolvent reduces to \(N\) numerator terms.

The two numerator descriptions agree term by term through
\(\mathscr J_{N,r}=\sum_{k=0}^{r-1}(-1)^k\mathscr C_{k+1}\mathscr E_{N,r-1-k}\), again with the spectral factor on the right. These finite-order identities concern rank \(N\); they do not assert finite linear-algebraic rank on the entire graded polynomial space.

## Scope

The result reorganizes the actual finite density current, retaining \(D_N\), the finite chamber, and the complete spectator cancellation. It does not replace the physical weighted trace by an unweighted Gibbs trace. The already established [finite boundary commutator](ward-native-diagonal-commutator.md) and [determinant-layer packet](corner-native-layer-source-packet.md) remain prior results, rather than new conclusions here.

Neither the inverse determinant in (12) nor the finite difference numerator in (14) has been bounded inside the required joint coefficient norm. The Macdonald-coordinate spectator cancellation is not by itself a fixed-metric operator estimate. In particular no estimate uniform at physical source degree \(r\asymp N^2\), and no pressure conclusion, follows from these algebraic identities alone. No symbolic computation or endpoint scan was used.
