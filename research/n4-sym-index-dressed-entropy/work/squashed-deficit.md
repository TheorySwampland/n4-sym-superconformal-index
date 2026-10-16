# Squashed core with rank deficit

Date: 2026-10-17. A nearly saturated pure Gaussian core with analytic one-body fields can be estimated as a minor of the saturated Fourier matrix. The resulting bound is normalized by the full saturated core; it never divides by an unspecified smaller determinant. It includes the actual compact trace section, asymmetric endpoints, arbitrary field amplitudes, and polynomial cofactors with zeros.

This extends the finite-matrix argument of [squashed-source.md](squashed-source.md). The Gaussian level in the theorem is a positive integer. A light-flavor hyperbolic density is not covered merely because its difference equation has an integer degree.

## Statement

Fix \(\Theta\Subset(0,\pi/2)\), a sufficiently small complex neighborhood of \(b=1\), a number \(\nu>0\), and a fixed endpoint ratio bound. Write

\[
\zeta=e^{-i\theta},\qquad
\mathcal S=\zeta[-R_-,R_+],\qquad
R_{\min}=\min(R_-,R_+),\quad R_{\max}=\max(R_-,R_+),
\]
\[
K,n\in\mathbb Z_{>0},\qquad
2\le n\le K,\qquad n\ge\nu K,\qquad H=K-n.
\tag{1}
\]

Use the two alphabets \(z_j=e^{2\pi b x_j}\), \(w_j=e^{2\pi x_j/b}\), and let

\[
f(z)=\sum_{m\ne0}t_mz^m,\qquad
k(w)=\sum_{m\ne0}u_mw^m,\qquad
F=\sum_{m\ne0}|t_m|e^{h|m|},\quad
G=\sum_{m\ne0}|u_m|e^{h|m|},\quad X=F+G.
\tag{2}
\]

Allow additional Laurent polynomials, or annular analytic functions, \(P,Q\), with weighted coefficient norms
\(P_0=\|P\|_h\), \(Q_0=\|Q\|_h\). Zero norms give the zero insertion. Put

\[
\mathcal W(x)=
\prod_{j=1}^n P(z_j)Q(w_j)e^{f(z_j)+k(w_j)},
\qquad
\delta_b=|\operatorname{Im}b^2|+|\operatorname{Im}b^{-2}|.
\tag{3}
\]

The compact product integral \(U_{n,K,\mathcal S}^L\) has measure \(d^nx/n!\), Gaussian \(e^{-\pi iK\sum x_j^2-\pi iL\sum x_j}\), and vector factor \(\Delta_b(x)\Delta_{1/b}(x)\). The compact trace integral \(J_{n,K,\mathcal S}^{T}\) has the induced transported measure on \(\sum x_j=T\), with the same \(1/n!\).

Choose a sufficiently large fixed \(\lambda\). There are fixed width thresholds, independent of \(K,n,H,F,G\), such that

\[
R_{\min}\gg 1+\lambda,\qquad
h-C R_{\max}\gg 1+\lambda+\lambda^2
\tag{4}
\]

imply

\[
\boxed{
\left|
\frac{J_{n,K,\mathcal S}^{T}[\mathcal W]}
{Z_{SU,K,b}^{\infty}}
\right|
\le
(P_0Q_0)^n
\exp\!\left\{
C\delta_b KH+HX+C(1+F^2+G^2)
\right\},
\quad T\in\zeta\mathbb R.
}
\tag{5}
\]

Here

\[
Z_{SU,K,b}^{\infty}
=\sqrt K\,
\exp\!\left[-\frac{\pi i(K^2-1)}{12}
(b^2+3+b^{-2})\right]\ne0.
\tag{6}
\]

The constants are uniform in the displayed parameter sets. A trace outside the compact cube gives a zero left side. The bound does not retain the favorable affine Gaussian when \(T\ne0\); it bounds the actual affine section uniformly. Formula (5) has the requested allowance \(O(KH)+O(HX)+O(F^2+G^2)\), and improves its first term to \(O(\delta_b KH)\).

For the physical scaling \(R_\pm\asymp D/\beta\), \(h\asymp\Gamma/\beta\), the ratio \(\Gamma/D\) can be chosen sufficiently large first, followed by \(D\) small and \(\beta\) small. No deficit-dependent enlargement of the analytic width is needed.

## Exact pure normalization

Write \(S_b=b^2+b^{-2}\) and

\[
A_{n,K}=K^{-n/2}
\prod_{d=1}^{n-1}\left(2\sin\frac{\pi d}{K}\right)^{n-d}.
\]

Direct Gaussian integration and the Vandermonde formula give

\[
U_{n,K,b}^{\infty}
=A_{n,K}
\exp\!\left[-\frac{\pi i n^2}{4}
-\frac{\pi iS_b}{12K}n(n^2-1)\right],
\qquad
Z_{SU,n,K,b}^{\infty}
=\sqrt K\,e^{\pi i/4}U_{n,K,b}^{\infty}.
\tag{7}
\]

Indeed, for \(\rho_j^{(n)}=(n+1-2j)/2\), the moment matrix is

\[
A^{(n,K)}_{jk}
=\frac{e^{-\pi i/4}}{\sqrt K}
\exp\!\left[-\frac{\pi i}{K}
(b\rho_j^{(n)}+b^{-1}\rho_k^{(n)})^2\right].
\tag{8}
\]

The remaining Fourier determinant is
\((-i)^{n(n-1)/2}\prod_{d=1}^{n-1}(2\sin(\pi d/K))^{n-d}\).
The identity \(\sum_j(\rho_j^{(n)})^2=n(n^2-1)/12\) then fixes the phase in (7).

The exact ratio to the saturated core is

\[
\frac{Z_{SU,n,K,b}^{\infty}}{Z_{SU,K,b}^{\infty}}
=A_{n,K}
\exp\!\left[
\frac{\pi iH(K+n)}4+
\frac{\pi iS_b H(K^2+Kn+n^2-1)}{12K}
\right].
\tag{9}
\]

The complementary-minor identity for the unitary \(K\)-point Fourier matrix gives
\(A_{n,K}=A_{H,K}\), with \(A_{0,K}=1\). Its complementary indices are consecutive residues cyclically, so the complementary Vandermonde has exactly this magnitude. In particular \(A_{n,K}\le1\). If \(H\ge1\) and \(q=\min(n,H)\), the inequalities \(q\le K/2\) and \(2\sin(\pi d/K)\ge4d/K\) for \(d<q\) give

\[
0\le-\log A_{n,K}
\le \frac q2\log K+\frac{q^2}{2}\log(K/q)+q^2
\le 2KH.
\tag{10}
\]

Thus the explicit pure deficit normalization and its reciprocal cost at most \(e^{CKH}\). Its framing ratio alone costs \(e^{C|b-1|^2KH}\), since \(S_b=2+O((b-1)^2)\). None of the estimates below require the reciprocal of this smaller pure integral.

## Centered padding and finite moment

Let \(a=\lfloor H/2\rfloor\), let \(\eta=H/2-a\in\{0,1/2\}\), and set

\[
q_j=\rho_j^{(K)}-\eta,\qquad
I=\{a+1,\ldots,a+n\}.
\]

Then \(q_{a+j}=\rho_j^{(n)}\). Let \(A_K^\eta\) be the full \(K\times K\) Gaussian moment matrix (8) with both indices \(q_j\), and let \(A_K=A_K^0\). The original \(n\times n\) moment matrix is precisely its \(I\times I\) minor. The normalized Fourier matrix with exponents \(q_j\) is unitary, even when \(\eta=1/2\). Consequently

\[
\|(A_K^\eta)^{-1}\|\le e^{C\delta_b K},
\qquad
\frac{\det A_K^\eta}{\det A_K}
=e^{-\pi i\eta^2(b+b^{-1})^2}.
\tag{11}
\]

The second factor is bounded above and below uniformly. It is a parity correction of order one, not a loss proportional to \(H^2\).

First take \(P=Q=1\). For \(g=e^f\), \(v=e^k\), retain their modes \(|m|<K\), and complete only these finite Laurent polynomials on the Gaussian line. The exact completed matrix is

\[
B_b(g)A_K^\eta B_{1/b}(v)^T,\qquad
B_b(g)=\sum_{|m|<K}g_m R_m.
\tag{12}
\]

Here \(R_m\) expresses the shifted Gaussian row in the full \(K\)-row basis. Integer row and column windings make the mixed factorization exact. At \(b=1\), \(R_1\) is a unitary cyclic shift \(U\), with \(U^K=(-1)^K I\). At general \(b\), \(R_m-U^m\) is supported in at most \(|m|\) endpoint rows. Their union for \(|m|\le r\) occupies at most \(2r\) rows. The shifted grid changes the wrap exponent by at most a fixed constant, so its norm is at most \(e^{C\delta_b(|m|+1)}\).

The same corner singular-value argument as in squashed-source.md therefore gives, for \(0\le q\le K\),

\[
\left\|\bigwedge^{K-q}B_b(g)\right\|
\le \exp\{C(1+F^2)+qF\},
\quad
\left\|\bigwedge^{K-q}B_{1/b}(v)\right\|
\le \exp\{C(1+G^2)+qG\}.
\tag{13}
\]

The important integer here is the exterior codimension \(q\); it need not equal the number of compact-contour error columns.

For clarity, the width requirements can be tracked before fixing thresholds. Reserve

\[
h_*=h-\pi\lambda\max(|b|,|b^{-1}|),\qquad
h_0=h_*-C\delta_b.
\]

Require \(h_0\ge1\). After stripping the low-FI Gaussian and diagonal factors, the actual compact error satisfies

\[
\|E_n\|\le e^{CX-\Omega K},
\quad
\Omega=\min\!\left\{
h_*-CR_{\max}-C(1+\lambda+\lambda^2),\
cR_{\min}^2-C(1+\lambda)R_{\max}
-C(1+\lambda+\lambda^2)
\right\}.
\tag{14}
\]

Fixed reductions of \(\Omega\) absorb polynomial factors in \(K\). It suffices that \(\Omega>C\delta_b+1\). The first term estimates the omitted Fourier coefficients on the actual compact segment. The second estimates both Gaussian tails of the retained finite polynomials. No infinite source is completed on the unbounded contour. Conditions (4) imply all these requirements uniformly in the deficit.

At zero FI, the compact \(n\times n\) matrix is
\(P_I B_b(g)A_K^\eta B_{1/b}(v)^T P_I^T+E_n\).
Expanding its determinant in \(j\) error columns, using contractivity of the coordinate projection, and writing \(q=H+j\), gives

\[
\begin{aligned}
\frac{|\det M_{n,\mathcal S}|}{|\det A_K|}
&\le C\sum_{j=0}^n\binom nj
\frac{\|\bigwedge^{n-j}A_K^\eta\|}
{|\det A_K^\eta|}
\|\bigwedge^{n-j}B_b(g)\|
\|\bigwedge^{n-j}B_{1/b}(v)\|
\|E_n\|^j\\
&\le
e^{C\delta_b KH+HX+C(1+F^2+G^2)}
\left(1+e^{CX-cK}\right)^n\\
&\le
e^{C\delta_b KH+HX+C'(1+F^2+G^2)}.
\end{aligned}
\tag{15}
\]

The exact identity used in the first line is
\[
\frac{\|\bigwedge^{n-j}A_K^\eta\|}
{|\det A_K^\eta|}
=\|\bigwedge^{H+j}(A_K^\eta)^{-1}\|.
\]
Thus Gaussian conditioning is paid on the \(H\) missing directions and the \(j\) error directions. The final line follows from
\(K\log(1+e^{CX-cK})\le C'(1+X^2)\), for every \(X\ge0\).

Polynomial cofactors require no logarithm and no nonvanishing condition. Normalize \(\widehat P=P/P_0\). In (12), replace \(g\) by \(e^f\widehat P\). The same coefficient and corner estimates hold. Factor only \(e^{f(U)}\), whose inverse is controlled; the remaining main operator is \(\widehat P(U)\), with norm at most one. Its perturbation by a corner operator has singular values at most \(1+s_j(\text{corner})\). Hence (13) remains valid. Applying this to both alphabets and restoring \(P_0,Q_0\) multiplies (15) by exactly \((P_0Q_0)^n\). This also proves the analytic completion of the cofactor statement.

## Exact trace projection

For \(|L|\le\lambda K\), each retained Gaussian moment contributes
\(e^{\pi iL^2/(4K)}\), the row factor \(e^{-\pi bLq_j/K}\), the column factor \(e^{-\pi b^{-1}Lq_k/K}\), and the rescaled fields

\[
g_L(z)=g(e^{-\pi bL/K}z),\qquad
v_L(w)=v(e^{-\pi b^{-1}L/K}w).
\tag{16}
\]

Their norms at width \(h_*\) are bounded by the original norms at width \(h\). The selected weights have sum zero, so the physical \(n\)-minor retains exactly
\(e^{\pi inL^2/(4K)}\), with no linear FI factor. For comparison, the full padded matrix does have the factor
\[
\exp\!\left[
-\pi i\eta^2(b+b^{-1})^2
+\pi\eta(b+b^{-1})L+\frac{\pi iL^2}{4}
\right]
\]
relative to \(\det A_K\). That full padded FI determinant is not the normalization used in the minor argument.

It follows that the low-FI bound is

\[
\boxed{
\frac{|U_{n,K,\mathcal S}^{L}[\mathcal W]|}{|\det A_K|}
\le
(P_0Q_0)^n
\left|e^{\pi inL^2/(4K)}\right|
e^{C\delta_b KH+HX+C(1+F^2+G^2)}.
}
\tag{17}
\]

The coarea identity for the actual compact section is

\[
J_{n,K,\mathcal S}^{T}[\mathcal W]
=\frac{\sqrt n}{2\zeta}
\int_{\mathbb R}
e^{\pi i\zeta^{-1}\ell T}
U_{n,K,\mathcal S}^{\zeta^{-1}\ell}[\mathcal W]\,d\ell.
\tag{18}
\]

For \(T\in\zeta\mathbb R\), the extra factor has modulus one. Dividing by
\(\sqrt K|\det A_K|\), the integral of the Gaussian in (17) has the exact absolute prefactor

\[
\frac{\sqrt n}{2\sqrt K}
\int_{\mathbb R}
e^{-\pi(n/K)\sin(2\theta)\ell^2/4}\,d\ell
=\frac1{\sqrt{\sin(2\theta)}}.
\tag{19}
\]

There is no power of \(K/n\), no FI window-length loss, and no missing center direction.

For \(|\ell|\ge\lambda K\), shift the actual finite real parameters \(x=\zeta u\) by a fixed small imaginary amount, retaining every endpoint curtain. A term with \(j\) curtain variables has a majorant

\[
(P_0Q_0)^n
\exp[CKn+nX-cKjR_{\min}^2]\,
e^{-\pi\epsilon(n-j)|\ell|}
\min\{\epsilon,(\pi|\ell|)^{-1}\}^{j}.
\tag{20}
\]

The Gaussian and vector estimate uses \(n\le K\); the coefficient \(CKn\) includes measures and combinatorics. The full reference and its reciprocal contribute at most \(e^{C K^2}\), which is \(e^{C_\nu Kn}\). If \(j\le n/2\), choose \(\lambda\) large to obtain \(e^{-cKn}\) after FI integration. If \(j>n/2\), choose \(R_{\min}\) large to obtain the same loss from the endpoints. For \(j=n\), the factor \(|\ell|^{-n}\) is integrated exactly; this is why (1) takes \(n\ge2\). Completing \(nX-cKn\) proves a normalized high-FI bound by
\((P_0Q_0)^n e^{C X^2-c'Kn}\).
Together with (17)–(19), this proves (5). For \(n=1\), the trace section is the single point \(x=T\), and it should be bounded directly rather than by an absolutely convergent all-curtain FI integral.

## Finite-rank forcing interface

There is a precise low-FI extension for additive moment-matrix forcing. After stripping the scalar and selected FI diagonal factors as above, suppose the matrix is

\[
M_n=P_I B_b(g)A_K^\eta B_{1/b}(v)^T P_I^T
+E_n+\sum_{e=1}^{f}u_ev_e^T,
\qquad q_e=\|u_e\|\,\|v_e\|.
\tag{21}
\]

Take \(P=Q=1\) here, or normalize their factors first. Rank-one multilinearity and (13)–(15) give

\[
\boxed{
\frac{|\det M_n|}{|\det A_K|}
\le
e^{C\delta_b KH+HX+C(1+F^2+G^2)}
\prod_{e=1}^{f}
\left(1+e^{C\delta_bK+X}q_e\right).
}
\tag{22}
\]

Indeed, a subset of \(r\) selected rank-one terms changes the exterior codimension from \(H+j\) to \(H+j+r\). The wedge norms of their column and row vectors are at most the products of their norms. Each label is selected at most once, so summing subsets gives the displayed product. There is no cost proportional to \(K\) times the number of individual residues inside a packet. If a residue packet has rank one but its grouped norm is not controlled, (22) does not supply that control.

For example, bounds \(\log(1+q_e)\le C K a_e^2+C_0\) charge
\(C K\sum_e a_e^2+Cf(\delta_bK+X+C_0)\). A complete trace theorem with forcing additionally needs these stripped norms to have an integrable FI majorant and needs control of the corresponding high-FI contribution. Neither follows from the rank statement alone.

## Rank above the integer level

There is also a useful upper bound on the other side of saturation. Suppose
\[
K<n\le2K,\qquad q=n-K\ge1.
\]
Choose a central \(K\)-element block of the rank-\(n\) centered alphabet. Its exponents have the form \(r_t=\rho_t^{(K)}+\eta\), with \(\eta=0\) or \(1/2\); write \(A_K^{-\eta}\) for the associated full Gaussian matrix. For every rank-\(n\) exponent \(a_j=\rho_j^{(n)}\) and retained integer mode \(|m|<K\), reduce uniquely
\[
a_j+m=r_t+\ell K.
\]
The row winding multiplier is exactly

\[
W_b(j,m)=
\exp[-\pi i b^2(2\ell r_t+\ell^2K)]
\exp[-2\pi i\ell r_1].
\tag{23}
\]

Define
\[
(C_g)_{jt}
=\sum_{\substack{|m|<K\\a_j+m\equiv r_t\;(\mathrm{mod}\ K)}}
g_m W_b(j,m),
\]
and define \(C_v\) in the other alphabet. The retained completed matrix satisfies

\[
M_{\mathrm{ret}}=C_g A_K^{-\eta}C_v^T,
\qquad \operatorname{rank}M_{\mathrm{ret}}\le K.
\tag{24}
\]

The two winding multipliers reproduce every mixed moment: their only additional cross factor is \(e^{-2\pi iK\ell\ell'}=1\). Thus (24) is an exact finite identity. It is valid with the normalized polynomial cofactors as well.

The central \(K\) rows of \(C_g\) are the square matrix already estimated in (13). Its \(q\) additional rows have total norm at most
\(C\sqrt q\,e^{F+C\delta_bK}\), since \(n\le2K\) bounds the winding numbers. Singular-value interlacing under this rank-\(q\) extension gives, for \(0\le r\le K\),

\[
\left\|\bigwedge^r C_g\right\|
\le
\exp\!\left[
C(1+F^2)+C\delta_bKq+Cq\log(q+1)
+(K-r+2q)F
\right].
\tag{25}
\]

One way to see the exponent is to retain the \(q\) possibly enlarged singular values with the crude extra-row bound, and use (13) on the remaining singular values by interlacing. When \(r\le q\), the direct operator bound gives the same inequality. The other alphabet has the analogous estimate.

Write the actual compact matrix as \(M_{\mathrm{ret}}+E_n\), with the width estimate (14), enlarged only by fixed constants. A determinant term with \(j\) error columns vanishes unless \(j\ge q\). For \(j\ge q\), the retained exterior degree is \(n-j=K-(j-q)\). Use (25) and the full inverse bound (11), and sum the nonzero terms. With \(a=\Omega-C\delta_b\), this gives

\[
\begin{aligned}
\frac{|\det(M_{\mathrm{ret}}+E_n)|}{|\det A_K|}
&\le
\exp\!\left[
C(1+F^2+G^2)+C\delta_bKq
+Cq\log(q+1)+CqX
\right]\\
&\qquad{}\times
\sum_{j=q}^{n}\binom nj e^{j(CX-aK)}\\
&\le \exp[C'(1+F^2+G^2)-cKq].
\end{aligned}
\tag{26}
\]

For the last step, split the negative term \(aKj\) in half. One half gives \(e^{-aKq/2}\); the remaining binomial sum is at most \(e^{C(1+X^2)}\). The terms \(qX\), \(q\log(q+1)\), and \(\delta_bKq\) are absorbed by the first half when the fixed geometric slack \(a\) is sufficiently large. This uses \(q\le K\), and requires no deficit-dependent change of the contour.

The original rank-\(n\) alphabet is centered, so its low-FI scalar remains \(e^{\pi inL^2/(4K)}\). Equations (18)–(19) therefore give the same normalization by \(\sqrt K\det A_K\). The high-FI curtain argument works with \(n\le2K\) after changing fixed constants and gives \(e^{CX^2-cKn}\). The final actual-section bound is

\[
\boxed{
\left|
\frac{J_{n,K,\mathcal S}^{T}[\mathcal W]}
{Z_{SU,K,b}^{\infty}}
\right|
\le (P_0Q_0)^n
e^{C(1+F^2+G^2)-cK(n-K)},
\qquad K<n\le2K,\quad T\in\zeta\mathbb R.
}
\tag{27}
\]

The constant \(c\) comes from both the analytic truncation slack and the Gaussian endpoint slack in (14); it is not asserted to be proportional to \(R_{\min}^2\). Greater fixed slack improves it. At no stage is the zero completed rank-\(n\) determinant used as a denominator. If an additive rank-\(f\) matrix is present, the algebraic compulsory-error count becomes at least \((n-K-f)_+\); quantitative use still requires its grouped norms.

## Linear field alternative

For \(n\le K\), the same actual-section estimate has an alternative dependence on large field amplitudes. The weighted coefficient algebra and the bound on \(R_m\) give
\(\|B_b(e^f)\|\le e^F\); the normalized polynomial cofactor does not change this bound. Using
\(\|\bigwedge^{n-j}B_b(e^f)\|\le e^{(n-j)F}\) in (15), rather than the corner estimate, gives
\[
\frac{|\det M_{n,\mathcal S}|}{|\det A_K|}
\le (P_0Q_0)^n
e^{C\delta_bKH+nX}
\left(1+e^{CX-cK}\right)^n
\le (P_0Q_0)^n e^{C\delta_bKH+C(1+nX)}.
\]
Here \(n e^{-cK}\) is uniformly bounded. The low-FI factor remains exact, and the high-FI argument can retain its original linear \(nX\) term instead of completing a square. Combining this alternative with (5) yields

\[
\boxed{
\left|
\frac{J_{n,K,\mathcal S}^{T}[\mathcal W]}
{Z_{SU,K,b}^{\infty}}
\right|
\le (P_0Q_0)^n
\exp\!\left[
C\delta_bKH+
C\!\left(1+\min\{HX+F^2+G^2,\ nX\}\right)
\right].
}
\tag{28}
\]

Thus analytic-field costs can be bounded linearly when the field amplitude exceeds the rank. This interpolation concerns the actual compact trace functional and does not assume a lower bound for a source-inserted determinant.

## Consequence for a sparse exterior sector

If \(H=O(h_{\rm ext})\) and polynomial cross-vector cofactors satisfy
\(\log(P_0Q_0)\le C h_{\rm ext}/\beta\), their cost in (5) is
\(C K h_{\rm ext}/\beta\). They need not be converted into an analytic logarithmic field, so their zeros cause no difficulty.

For the small quadratic modular source, Gaussian decoupling as in squashed-source.md gives a random \(X\) with a rank-independent sub-Gaussian bound and variance parameter \(\varepsilon\). The additional term \(HX\) then costs at most \(C(1+H^2\varepsilon)\); the \(F^2+G^2\) term remains integrable when \(\varepsilon\) is sufficiently small. Thus the deficit does not force a field norm of order \(h_{\rm ext}/\beta^2\).

This proves the nearly saturated pure or heavy analytic-core estimate required by a sparse sector decomposition. It does not prove a corresponding light-flavor compact-core estimate. In particular, a half-integer Gaussian level \(K=M-f/2\), a nontrivial gamma difference equation of degree \(M\), or a rank-\(f\) residue decomposition must first be related to the concrete matrix and norm hypotheses above.
