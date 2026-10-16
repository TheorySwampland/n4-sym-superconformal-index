# Compact light core by triangular factorization

Date: 2026-10-17. The actual compact light core admits a finite-matrix bound with cost \(N\sum_{\rm light}(1+a_e^2)\), uniformly for periods near equality and for either sign of the rank deficit. The proof clears only a fixed number of low gamma layers, multiplies the actual moment matrix by triangular matrices of determinant one, and estimates the resulting analytic symbol on a fixed saddle domain. No reciprocal pole polynomial is introduced. No infinite analytic source is completed.

The full-annulus obstruction in [squashed-factorization.md](squashed-factorization.md) remains valid. The construction here uses a different domain and preserves the compact contour throughout. The source-free pure normalization is the same as in [squashed-deficit.md](squashed-deficit.md).

## Statement and parameter order

Fix \(\Theta\Subset(0,\pi/2)\), a sufficiently small complex neighborhood of \(b=1\), and \(\nu>0\). Let

$$
\zeta=e^{-i\theta},\qquad
\mathcal S=\zeta[-R_-,R_+],\qquad
M\in\mathbb Z_{>0},\qquad
\nu M\le n\le2M,\qquad n\ge2.
\tag{1}
$$

The endpoint ratio is bounded. Write \(R_{\min}=\min(R_-,R_+)\), \(R_{\max}=\max(R_-,R_+)\), and \(q=|n-M|\).

For \(p\) positive and \(r\) negative light flavors, set \(f=p+r\). Their masses have the physical form

$$
\mu_e=m_e^0-\varepsilon_e\zeta a_e,\qquad
\varepsilon_e\in\{1,-1\},\qquad a_e\in\mathbb R,
\tag{2}
$$

where the \(m_e^0\) vary in a fixed compact set with a strict normal margin from the pole and zero half-lattices. More explicitly, for \(\ell_\theta(u)=\operatorname{Im}(e^{i\theta}u)\), require

$$
\ell_\theta(ib),\ell_\theta(i/b)\ge c_0,\qquad
c_0\le\ell_\theta(m_e^0)
\le2\ell_\theta(\omega)-c_0,\qquad
\omega=\frac i2(b+b^{-1}).
\tag{3}
$$

Small independent flavor perturbations preserve these inequalities. The real displacements \(a_e\) are unrestricted in the local theorem.

Put

$$
\Psi_b(u)=e^{\pi i(b^2+b^{-2})/24}
e^{\pi i(u-\omega)^2/2}\Gamma_h(u;ib,i/b),
\qquad
W(x)=\prod_{e=1}^f\Psi_b(\mu_e+\varepsilon_ex).
\tag{4}
$$

Let the auxiliary fields have zero constant term and weighted norms

$$
g(z)=\sum_{m\ne0}t_mz^m,\quad
k(w)=\sum_{m\ne0}u_mw^m,\quad
F=\sum_{m\ne0}|t_m|e^{h|m|},\quad
G=\sum_{m\ne0}|u_m|e^{h|m|},\quad X=F+G,
\tag{5}
$$

with \(z=e^{2\pi bx}\), \(w=e^{2\pi x/b}\). The symbol \(h\) in (5) is analytic width.

Choose a large fixed FI threshold \(\lambda\), then a large fixed local radius \(r_0\), and then a fixed integer \(L_0\) large enough to clear the enlarged saddle domain specified below. Choose the flavor fraction \(\kappa>0\) small enough in terms of these fixed constants, and assume

$$
f\le\kappa M,\qquad
R_{\min}\gg r_0+\lambda,\qquad
h-CR_{\max}\gg1+\lambda+\lambda^2+r_0^2.
\tag{6}
$$

In physical scaling, the fixed ratio of the modular analytic margin to the cover width is chosen first. Then \(D\) is small, \(\kappa\) is small, and \(\beta\) is small. The constants \(L_0,\lambda,r_0\) do not grow with \(D/\beta\), the masses, or rank.

Let \(J_{n,M,\mathcal S}^T\) use the induced transported measure on the actual section \(\mathcal S^n\cap\{\sum_jx_j=T\}\), the factor \(1/n!\), the Gaussian \(e^{-\pi iM\sum x_j^2}\), and \(\Delta_b(x)\Delta_{1/b}(x)\). Set

$$
Z_{SU,M,b}^{\infty}
=\sqrt M\exp\left[
-\frac{\pi i(M^2-1)}{12}(b^2+3+b^{-2})
\right].
\tag{7}
$$

There are constants \(C\), uniform in the stated domains, such that for \(T\in\zeta\mathbb R\),

$$
\boxed{
\left|
\frac{
J_{n,M,\mathcal S}^T
[W(x)e^{\sum_j(g(z_j)+k(w_j))}]
}{
Z_{SU,M,b}^{\infty}
}
\right|
\le
\exp\left[
CM\sum_e(1+a_e^2)
+C\delta_b Mq+Cq
+C(1+F^2+G^2)+CfX
\right],
}
\tag{8}
$$

where \(\delta_b=|\operatorname{Im}b^2|+|\operatorname{Im}b^{-2}|\). The term \(CfX\) can be retained explicitly for Gaussian source integration. No nonzero smaller-rank determinant is used as a denominator. In particular, (8) covers \(n>M\).

Inside an integral, \(W(x)\) denotes \(\prod_{j=1}^nW(x_j)\).

The exact contact identity of squashed-factorization.md, equations (3)–(5), converts a bare level \(K=M-f/2\) with gamma factors to (8). On a fixed trace section its linear mass term is an external scalar, so the FI variable in the proof below remains on its original Gaussian line. If the original integrand already includes the light-block scalar, that scalar cancels the quadratic contact exactly; it must not be included twice.

## Fixed pole clearing

Choose a fixed complex box large enough to contain the points

$$
x_0=-\frac{i}{M}
\left[b(\rho_j+m)+b^{-1}(\rho_k+\ell)\right]
-\frac{L}{2M},
\qquad
\rho_j=\frac{n+1-2j}{2},
\tag{9}
$$

for \(|m|,|\ell|<n\), \(1\le j,k\le n\), \(|L|\le\lambda M\), together with radius \(2r_0\) and a fixed complex margin. This is a fixed box because \(n/M\le2\).

A pole \(\mu_e+\varepsilon_ex=-i(rb+s/b)\) in this box requires
\[
r+s\le C_{\rm box}/c_0.
\]
Indeed \(\ell_\theta(\mu_e)\) is independent of \(a_e\), while the two periods have the positive lower bound in (3). Choose \(L_0\) larger than this bound and define

$$
\begin{aligned}
P_+(z)
&=\prod_{\varepsilon_e=1}\prod_{j=0}^{L_0-1}
\left(1-e^{2\pi b\mu_e+2\pi ijb^2}z\right),\\
P_-(z^{-1})
&=\prod_{\varepsilon_e=-1}\prod_{j=0}^{L_0-1}
\left(1-e^{2\pi b\mu_e+2\pi ijb^2}z^{-1}\right).
\end{aligned}
\tag{10}
$$

Their constant terms are one, and their respective degrees are \(d_+=L_0p\), \(d_-=L_0r\). Write \(d=d_++d_-=L_0f\), and put

$$
H(x)=P_+(e^{2\pi bx})P_-(e^{-2\pi bx})W(x).
\tag{11}
$$

The shift identity
\[
\prod_{j=0}^{L_0-1}(1-e^{2\pi b(y+ijb)})\Gamma_b(y)
=
i^{-L_0}
e^{\pi L_0by+\pi ib^2L_0(L_0-1)/2}
\Gamma_b(y+iL_0b)
\]
proves that \(H\) is holomorphic in the whole enlarged box, uniformly through coalescing periods and masses. Repeated polynomial roots supply the full pole multiplicity. Surplus zeros are allowed and cause no difficulty because \(H\) is never inverted.

The shift and uniform quadratic asymptotics of the hyperbolic gamma, with conventions recorded in [van de Bult, section 5.2](https://pure.uva.nl/ws/files/4364984/53985_vdbult_tekst.pdf#page=133), give a common constant

$$
B=C\sum_e(1+a_e^2)
\tag{12}
$$

large enough that \(H\) is bounded by \(e^B\) on the enlarged fixed box. On the actual compact contour and on its fixed narrow endpoint rectangles,

$$
|W(x)|,\ |H(x)|
\le
\exp\left[B+Cf|x|^2+Cd|x|\right].
\tag{13}
$$

The unshifted weight \(W\) has no poles on these narrow rectangles, by (3). The coefficient norms of \(P_\pm\), at any fixed width, are at most \(e^B\). All constants here depend on the fixed box and \(L_0\), not on \(a_e,D,\beta\), or rank.

## Exact triangular identity

Consider the actual product-contour moment matrix with the full light weight and auxiliary source,

$$
\mathsf X_{jk}(L)
=\int_{\mathcal S}
e^{-\pi iMx^2-\pi iLx}
W(x)e^{g(z)+k(w)}
e^{2\pi(b\rho_j+b^{-1}\rho_k)x}\,dx.
\tag{14}
$$

Extend the row index \(j\) to all integers. Multiplication by \(z^m\) changes that row to \(j-m\).

Let \(\mathsf S\) be the lower nilpotent shift, \((\mathsf S A)_{j\bullet}=A_{j-1,\bullet}\) for \(j>1\), and zero in its first row. For \(P_+(z)=\sum_{m=0}^{d_+}p_mz^m\), \(P_-(z^{-1})=\sum_{\ell=0}^{d_-}q_\ell z^{-\ell}\), put
\[
T_+=\sum_mp_m\mathsf S^m,\qquad
T_-=\sum_\ell q_\ell(\mathsf S^*)^\ell.
\]
Both matrices are triangular with diagonal one. If \(\mathsf Y(L)\) denotes the actual moment matrix with \(W\) replaced by \(H\), then

$$
\boxed{
T_-T_+\mathsf X=\mathsf Y+\mathsf E,\qquad
\det\mathsf X=\det(\mathsf Y+\mathsf E),\qquad
\operatorname{rank}\mathsf E\le d.
}
\tag{15}
$$

More precisely, \(\mathsf E\) is supported only in the first \(d_+\) and last \(d_-\) rows. This follows directly from
\[
(T_-T_+\mathsf X)_{jk}
=
\sum_{\substack{0\le\ell\le d_-\\j+\ell\le n}}
\sum_{\substack{0\le m\le d_+\\m<j+\ell}}
q_\ell p_m\,\mathsf X_{j+\ell-m,k}.
\]
For \(d_+<j\le n-d_-\), this is the complete sum defining \(\mathsf Y\). There is no \(d_+d_-\) rank loss, no reciprocal polynomial, and no invertibility assumption on \(\mathsf X\).

The boundary rows use only extended indices \(1-d_+,\ldots,n+d_-\). Along \(x=\zeta u\), the Gaussian and (13) give
\[
-\operatorname{Re}(\pi iMx^2)+\log|W(x)|
+2\pi\operatorname{Re}[(b\rho_j+b^{-1}\rho_k)x]
\le B-cMu^2+CM|u|,
\]
after taking \(f/M\) small. The source is bounded by \(e^X\), while the physical FI factor has modulus one. Therefore every needed extended moment is bounded by
\(CM^{-1/2}e^{B+CM+X}\).
The factor \(\sqrt n\) in a row norm cancels \(M^{-1/2}\). Polynomial coefficients can be included by enlarging the common \(B\) in (12).

After the Gaussian and low-FI diagonal factors are stripped, each nonzero boundary row still has

$$
\|\widehat{\mathsf E}_{j\bullet}\|_2
\le e^{B+CM+X},
\qquad |L|\le\lambda M.
\tag{16}
$$

The stripping costs at most \(e^{CM}\) per row because \(\lambda\) is fixed. Thus the entire expensive correction has only \(d=O(f)\) directions.

## Analytic compact symbol

This section supplies the bound for \(\mathsf Y\) without inverting its symbol. First retain only modes \(|m|<n\) in the Laurent expansions of \(e^g,e^k\). Their omitted tails are estimated on the actual compact segment using (5), (6), and (13).

For each retained pair, split the actual segment at a large fixed local radius \(r_0\). The outer pieces are bounded by
\[
e^{B-cMr_0^2+CMr_0},
\]
since \(f+d\le C\kappa M\) and the retained exponents have size \(O(M)\). Deform only the central piece inside the pole-cleared box to a Gaussian segment through (9). Its connectors have the same bound. A local rotation to angle \(-\pi/4\) is also inside that box. Thus no unbounded light contour or pole-crossing prescription enters.

The retained moments have the exact Gaussian prefactor times the common analytic symbol

$$
a_M(s,t,L)
=
\sqrt M\,e^{i\pi/4}
\int_{-r_0}^{r_0}
e^{-\pi M u^2}
H\!\left(-i(bs+b^{-1}t)-\frac L{2M}
+e^{-i\pi/4}u\right)e^{-i\pi/4}\,du.
\tag{17}
$$

It is holomorphic on a fixed complex neighborhood of the required real \((s,t)\)-square, and \(|a_M|\le e^B\), after enlarging \(B\) by \(C_{r_0,\lambda}(f+d)\). This enlargement preserves (12).

For low FI, strip the scalar \(e^{\pi iL^2/(4M)}\) and the row and column factors
\[
D_{L,j}=e^{-\pi bL\rho_j/M},\qquad
E_{L,k}=e^{-\pi b^{-1}L\rho_k/M}.
\]
Both diagonal determinants equal one. Shift the source coefficients to
\(g_L(z)=g(e^{-\pi bL/M}z)\),
\(k_L(w)=k(e^{-\pi L/(bM)}w)\),
reserving the fixed width \(C\lambda\) in (5). The FI factor is not included in the cyclic shift comparison.

After also removing the pure quadratic row and column phases, the zero-source analytic matrix is

$$
\mathsf P_{jk}
=M^{-1/2}e^{-2\pi i\rho_j\rho_k/M}
a_M(\rho_j/M,\rho_k/M,L).
\tag{18}
$$

It satisfies \(\|\mathsf P\|_{\rm F}\le(n/\sqrt M)e^B\). Hence, by the arithmetic–geometric mean bound for the largest singular values,

$$
\left\|\bigwedge^{n-j}\mathsf P\right\|
\le
\left(\frac{n^2}{M(n-j)}\right)^{(n-j)/2}
e^{(n-j)B}
\le
e^{(n-j)B+C|n-M|+j/2}.
\tag{19}
$$

The case \(j=n\) is interpreted as exterior degree zero. This estimate works on either side of saturation and needs no inverse of \(\mathsf P\).

For the shifted symbols, a fixed smooth extension on a larger real square has absolutely summable double Fourier coefficients bounded by \(Ce^B\). Cauchy estimates from the fixed holomorphic neighborhood control the finitely many derivatives needed for that bound. Every Fourier term multiplies the pure Fourier matrix by two diagonal unitary matrices. The pure \(n\times n\) Fourier matrix in (18) has operator norm at most two for \(n\le2M\): it is a submatrix of the \(M\)-point Fourier matrix, with at most two copies of each residue when \(n>M\). Therefore every retained shifted analytic matrix has operator norm at most \(Ce^B e^{C\delta_b(|m|+|\ell|)}\).

## Periodic source corner

Let \(U_n\) be an auxiliary unitary cyclic shift of the actual \(n\) indices. Away from its wrapped rows and columns, shifting a source mode is exactly the shift of the symbol arguments in (17). For modes \(|m|,|\ell|\le r\), the difference from the cyclic source sandwich is supported in the first or last \(r\) rows or columns, and has rank at most \(4r\).

Gaussian row balancing conjugates \(U_n\) by the quadratic diagonal \(D_j=e^{-\pi ib^2\rho_j^2/M}\). Its \(m\)th power has norm at most \(e^{C\delta_b|m|}\): even across the cyclic endpoint, the difference of the squared centered indices is \(O(n|m|)\). The column statement is identical. Consequently the reserve in analytic width absorbs all these factors.

Factor out only the invertible source matrices \(e^{g_L(V_n)}\), \(e^{k_L(\widetilde V_n)}\), where \(V_n,\widetilde V_n\) are these balanced cyclic shifts. Their inverses have norms at most \(e^{CF},e^{CG}\). Their determinant logarithms contain only nonzero multiples of \(n\) in the source Fourier series and are bounded by \(Cn(F+G)e^{-cn}\). The analytic symbol matrix \(\mathsf P\) is not inverted.

After this factorization, the source error \(\mathsf C\) has singular values

$$
s_{4r+1}(\mathsf C)
\le C e^{B+CX-c h_0r},
\qquad h_0\ge1,
\tag{20}
$$

on the fixed smaller annulus. This follows by truncating the source modes at \(r\), using the rank-\(4r\) observation, and summing the remaining geometric coefficients. The omitted compact Fourier modes and the finite Gaussian connectors contribute an additional matrix \(\mathsf R\) with

$$
\|\mathsf R\|
\le e^{B+CX-\Omega M},
\qquad
\Omega>1.
\tag{21}
$$

Here \(\Omega\) is the minimum of the fixed local Gaussian loss
\(cr_0^2-C(1+\lambda)r_0-C\)
and the annular truncation loss
\(\nu[h-CR_{\max}-C(1+\lambda+\lambda^2)]\),
with fixed reductions for balancing and polynomial factors in rank. Conditions (6) make it positive and as large as needed.

Using (19), expand an exterior power in the singular rank-one terms of \(\mathsf C\). The common factor \(e^B\) cancels from their relative singular values. Summing
\(\log(1+Ce^{CX-ch_0r})\)
gives \(C(1+F^2+G^2)\). The full-rank error (21) contributes the same bound through
\[
n\log(1+e^{CX-\Omega M})
\le C(1+X^2).
\]
The result, including the factored source matrices, is

$$
\left\|
\bigwedge^{n-j}\widehat{\mathsf Y}
\right\|
\le
\exp\left[
(n-j)B+Cq+C(1+F^2+G^2)+Cj(X+1)
\right].
\tag{22}
$$

A fixed reduction of \(\Omega\) absorbs any binomial or polynomial factors in this exterior expansion. Crucially, the source cost is quadratic in \(F,G\), while the deterministic light cost is linear in \(nB\).

The relative determinant of the pure quadratic row and column phases is explicit:

$$
\log\left|
\frac{\det D_n\det E_n}{\det D_M\det E_M}
\right|
=
\frac{\pi\operatorname{Im}(b^2+b^{-2})}{12M}
\left[n(n^2-1)-M(M^2-1)\right].
\tag{23}
$$

Its absolute value is at most \(C\delta_bMq\). All Gaussian scalar phases have modulus one, apart from the FI factor already retained. Thus normalization by the full pure rank-\(M\) determinant is exact.

## Boundary determinant and trace

Decompose the correction in (15) into its at most \(d\) nonzero rows. Combine (16) with (22), selecting each row at most once in the determinant. The common factor \(e^B\) is charged on exactly \(n\) columns, including boundary columns. This gives

$$
\begin{aligned}
\frac{|U_{n,M,\mathcal S}^{L}
[W e^{\sum(g+k)}]|}
{|Z_{U,M,b}^{\infty}|}
\le{}&
\left|e^{\pi inL^2/(4M)}\right|\\
&\times
\exp\left[
nB+C\delta_bMq+Cq
+C(1+F^2+G^2)+CMd+CdX
\right].
\end{aligned}
\tag{24}
$$

The \(2^d\) subset count is absorbed in \(CMd\). Since \(d=L_0f\), \(n\asymp M\), and \(B\) has (12), this has the claimed flavor count. In particular there is no \(N X\) cost from the boundary rows.

For \(L=\zeta^{-1}\ell\), the retained factor is
\(e^{-\pi(n/M)\sin(2\theta)\ell^2/4}\).
The exact Fourier formula for the actual affine trace section is

$$
J_{n,M,\mathcal S}^T
=\frac{\sqrt n}{2\zeta}
\int_{\mathbb R}
e^{\pi i\zeta^{-1}\ell T}
U_{n,M,\mathcal S}^{\zeta^{-1}\ell}\,d\ell.
\tag{25}
$$

For \(T\in\zeta\mathbb R\), its extra factor has modulus one. Since
\(|Z_{SU,M,b}^{\infty}|=\sqrt M\,|Z_{U,M,b}^{\infty}|\),
the absolute low-FI Gaussian integral has prefactor
\(1/\sqrt{\sin(2\theta)}\), independently of \(M/n\). There is no FI window-length loss.

For \(|\ell|\ge\lambda M\), work directly with the original light weight \(W\) on the actual finite intervals. The normal margin (3) permits a fixed imaginary shift of their real parameters, with both endpoint curtains retained. Equation (13) and \(f/M\) small preserve Gaussian decay. A term with \(j\) curtains has majorant

$$
\exp\left[
nB+CMn+nX-cMjR_{\min}^2
\right]
e^{-\pi\eta(n-j)|\ell|}
\min\left(\eta,\frac1{\pi|\ell|}\right)^j.
\tag{26}
$$

For \(j\le n/2\), choosing \(\lambda\) large gives \(e^{-cMn}\) after FI integration. For \(j>n/2\), use the endpoint Gaussian and integrate \(|\ell|^{-j}\) exactly, including \(j=n\). The assumption \(n\ge2\) ensures integrability of this all-curtain term. After normalization and completing \(nX-cMn\), the high-FI contribution is at most
\[
\exp[nB+C\delta_bMq+C(1+X^2)-c'Mn].
\]
Combining this with (24)–(25) proves (8).

## Additional analytic numerator

Let \(V(x)\) be holomorphic on the same enlarged saddle box and the narrow contour rectangles, and bounded by \(e^{B_V}\), with \(B_V\ge0\), there and on the actual segment. Replacing \(W\) by \(WV\) changes (8) only by adding \(nB_V\) to its exponent. Indeed the clearing polynomial and its degree remain unchanged, the new analytic symbol is \(HV\), and the common scalar bound in every matrix and boundary-row estimate is \(B+B_V\). It is charged exactly \(n\) times in (24). Zeros of \(V\) are allowed.

In particular, \(V(x)=P(e^{2\pi bx})Q(e^{2\pi x/b})\) is admissible when its weighted coefficient norms at the width in (5) obey \(\|P\|_h\|Q\|_h\le e^{B_V}\). The width hypotheses contain the whole fixed box and the actual contour rectangles. This supplies the physical heavy and vector interface: a separately established coefficient bound \(B_V\le Ch_{\rm ext}/\beta\) costs \(CNh_{\rm ext}/\beta\), while an exponentially small analytic heavy field of norm \(Ch_{\rm ext}\epsilon_{\beta,D}\) costs \(CNh_{\rm ext}\epsilon_{\beta,D}\). These are one-body coefficient assumptions; no inverse or zero-free hypothesis is needed.

## Quadratic modular source and physical allowance

For a quadratic modular source
\[
\mathcal R_n
=\sum_{\omega,m}a_{\omega,m}
(p_{\omega,m}p_{\omega,-m}-1),
\]
use the finite-mode complex Gaussian decoupling from squashed-contour.md. Suppose its weighted coefficient norm is small enough that the resulting field norm \(X\) has
\[
\mathbb E e^{C X^2+tX}\le
C e^{C\epsilon(1+t^2)}.
\]
This follows directly from the same weighted Gaussian product used there. Apply it with \(t=Cf\) in (8), then pass to the actual compact Fourier limit by domination. One obtains

$$
\boxed{
\log\left|
\frac{J_{n,M,\mathcal S}^T[W e^{\mathcal R_n}]}
{Z_{SU,M,b}^{\infty}}
\right|
\le
CM\sum_e(1+a_e^2)
+C\delta_bMq+Cq+C(1+f^2\epsilon).
}
\tag{27}
$$

The additional analytic numerators just described retain their \(nB_V\) cost in (27). The physical mass bound \(|a_e|\le C\Gamma/\beta\) turns its first term into

$$
C Nf\Gamma^2/\beta^2+CNf.
\tag{28}
$$

Together with the exact contact and affine-trace scalar in (4)–(5) of squashed-factorization.md, this is the light-specific allowance required by squashed-global.md. The terms involving \(q=|M-n|=O(h)\) fit the lower-order sparse budget. Independent chiral walls only alter the list of masses and the count \(f\); they do not change the finite-section argument.

To use (27) through period coalescence, establish the small separate modular coefficient norm on a suitable parameter boundary and apply holomorphy to the grouped actual compact integral, as in the central source argument. The light estimate itself is uniform through coalescing periods and masses. No Diophantine hypothesis is imposed on its pole-clearing polynomial or triangular identity.

