# Root-cycle Hardy boundary

Date: 2026-10-28. Seventh analytic batch. The full entry and current report were reread. Status: exact completed operator identity and arbitrary-field boundary estimates, awaiting independent review. Canonical rank extraction and its rare-field Gaussian estimate are separate tasks; no full index-pressure conclusion is made here.

## Completed identity

Let \(H_+=\ell^2(\mathbb Z_{\ge0})\), let \(Se_j=e_{j+1}\), and use the Toeplitz convention

\[
T(a)_{jk}=a_{j-k},\qquad a(z)=\sum_{m\in\mathbb Z}a_mz^m.
\]

For \(0<|x|\le1\), put \(D_xe_j=x^je_j\) and

\[
K=D_xT(e^V).
\]

Fix an integer \(d\ge1\). Define

\[
V_j(z)=V(x^{-j}z),\qquad a_j=e^{V_j},\qquad
F_k=\prod_{j=0}^{k}a_j,
\qquad A_d=F_{d-1}.
\tag{1}
\]

Then the exact cycle identity is

\[
\boxed{
K^d=D_x^d\,[T(A_d)+B_d],}
\tag{2}
\]
\[
\boxed{
B_d=-\sum_{k=1}^{d-1}
T(a_{d-1})\cdots T(a_{k+1})
H_+(a_k)H_-(F_{k-1}).}
\tag{3}
\]

An empty Toeplitz product is the identity. The Hankel conventions are

\[
H_+(a)_{jk}=a_{j+k+1},\qquad
H_-(b)_{jk}=b_{-j-k-1}.
\tag{4}
\]

The negative orbital shifts in (1) are required by the stated convention \(K=D_xT(e^V)\) with \(D_x^d\) on the left. At an exact root of unity their set agrees with the positive orbital set, but replacing them by positive shifts away from the root changes the identity.

The strongest scalar boundary formula is also exact off the root. The Toeplitz operator \(T(A_d)\) is invertible, and

\[
\boxed{
\det\!\left[T(A_d)^{-1}(T(A_d)+B_d)\right]
=\exp\left[-\sum_{m\ge1}mV_mV_{-m}
\Phi_d(x^{-m})\right],}
\tag{5}
\]
\[
\Phi_d(q)=\sum_{\ell=1}^{d-1}(d-\ell)q^\ell.
\]

There is no small-field assumption in (2)–(5). The full field and every Hardy-boundary excursion remain present.

## Analytic domain and proof

Use the analytic Wiener norm

\[
\|V\|_{\mathcal A_\sigma}
=\sum_{m\in\mathbb Z}|V_m|e^{\sigma|m|}<\infty.
\]

It suffices to assume

\[
\sigma>(d-1)|\log|x||.
\tag{6}
\]

Then all orbital symbols in (1) are bounded and analytic on a common annulus about the unit circle. If a positive analytic width \(\eta\) is used below, require the stronger margin
\(\eta+(d-1)|\log|x||<\sigma\).

Direct matrix multiplication gives

\[
T(a)D_x=D_xT(a(z/x)).
\tag{7}
\]

Iterating (7) gives

\[
K^d=D_x^dT(a_{d-1})\cdots T(a_0).
\]

This proof only uses bounded shifted Toeplitz operators. It does not invoke \(D_x^{-1}\) as a bounded operator when \(|x|<1\).

The omitted negative Hardy indices in a Toeplitz product give

\[
T(a)T(b)=T(ab)-H_+(a)H_-(b).
\tag{8}
\]

For example, the missing summand with index \(-\ell-1\) is
\(a_{j+\ell+1}b_{-\ell-k-1}\), which is exactly the matrix product in (4). Apply (8) successively to the prefix products \(F_k\). The recursion

\[
B_{k+1}=T(a_k)B_k-H_+(a_k)H_-(F_{k-1}),
\qquad B_1=0,
\]

proves (3). Equivalently, (3) resums every term in the expansion of the intermediate identity projections into positive and negative Hardy projections, except the all-positive path. It is not the first term of a boundary or field expansion.

## Nuclear bound at arbitrary field size

For a symbol \(a\), define its one-sided half-derivative norms

\[
h_+(a)^2=\sum_{m\ge1}m|a_m|^2,
\qquad h_-(a)^2=\sum_{m\ge1}m|a_{-m}|^2.
\]

These are exactly the Hilbert–Schmidt norms squared of the Hankel operators in (4). Schatten Hölder and (3) therefore give

\[
\boxed{
\|B_d\|_1\le
\sum_{k=1}^{d-1}
\left(\prod_{j=k+1}^{d-1}\|a_j\|_\infty\right)
h_+(a_k)h_-(F_{k-1}).}
\tag{9}
\]

This estimate detects the exact vanishing of the boundary when the whole field is one-sided: a positive field makes every \(H_-\) zero, and a negative field makes every \(H_+\) zero. In particular, (9) is more informative than replacing every factor by a common exponential amplitude bound.

There is also a direct bound in the field itself. Set

\[
m_j=\sup_{|z|=1}\operatorname{Re}V_j(z),\qquad
q_j^2=\sum_{m\in\mathbb Z}|m|\,|(V_j)_m|^2,
\qquad M=\sum_{j=0}^{d-1}m_j.
\]

The fractional Dirichlet identity on the circle, together with

\[
|e^a-e^b|\le e^{\max(\operatorname{Re}a,\operatorname{Re}b)}|a-b|,
\]

proves
\(h_+(e^W),h_-(e^W)\le e^{\sup\operatorname{Re}W}\|W\|_{\dot H^{1/2}}\).
Substitution in (9) yields

\[
\boxed{
|\operatorname{Tr}B_d|\le\|B_d\|_1
\le\frac{e^M}{2}
\left[\left(\sum_jq_j\right)^2-\sum_jq_j^2\right].}
\tag{10}
\]

At \(|x|=1\), all orbital \(q_j\) equal \(q=\|V\|_{\dot H^{1/2}}\), and all \(m_j\) equal \(m=\sup\operatorname{Re}V\). Thus

\[
\|B_d\|_1\le\frac{d(d-1)}2e^{dm}q^2.
\tag{11}
\]

These bounds are valid for large fields. They do not require replacing a complex field by a positive Gaussian covariance.

## Analytic boundary factor and singular value

For \(\eta>0\) satisfying the margin after (6), let

\[
E_\eta e_j=e^{-\eta j}e_j,
\quad
\alpha_{+,\eta}(a)=\sum_{m\ge1}|a_m|e^{\eta m},
\quad
\alpha_{-,\eta}(a)=\sum_{m\ge1}|a_{-m}|e^{\eta m}.
\]

The completed boundary has a two-sided factorization

\[
\boxed{B_d=E_\eta C_{d,\eta}E_\eta,}
\tag{12}
\]

where \(C_{d,\eta}\) is bounded and

\[
\begin{aligned}
\|C_{d,\eta}\|\le\mathfrak C_{d,\eta}(V)
:={}&e^{-2\eta}\sum_{k=1}^{d-1}
\left(\prod_{j=k+1}^{d-1}\|a_j\|_{\mathcal A_\eta}\right)\\
&\hspace{15mm}\cdot\alpha_{+,\eta}(a_k)
\alpha_{-,\eta}(F_{k-1}).
\end{aligned}
\tag{13}
\]

For a proof, each Hankel matrix in (4) admits the exact factorization
\(H_\pm(a)=e^{-\eta}E_\eta H_\pm(a^{[\eta]})E_\eta\), where the relevant positive or negative Fourier coefficient is multiplied by \(e^{\eta|m|}\). Commuting the left Toeplitz factors through the left \(E_\eta\) only replaces their symbols by \(a(e^\eta z)\). All resulting operators are bounded by the Wiener norms in (13). This constructs the bounded \(C_{d,\eta}\) directly; no unbounded conjugation is assumed.

If \(L_j=\|V_j\|_{\mathcal A_\eta}\) and \(L_\Sigma=\sum_jL_j\), the Banach-algebra exponential gives the simpler full-field estimate

\[
\boxed{
\mathfrak C_{d,\eta}(V)
\le\frac{e^{-2\eta+L_\Sigma}}2
\left(L_\Sigma^2-\sum_jL_j^2\right).}
\tag{14}
\]

Indeed \(\alpha_{\pm,\eta}(e^W)\le e^{\|W\|_{\mathcal A_\eta}}\|W\|_{\mathcal A_\eta}\); the positive and negative parts of the exponential come from its nonconstant terms.

Write \(C=\mathfrak C_{d,\eta}(V)\). Standard singular-value multiplication and Schatten Hölder applied to (12) now give

\[
\boxed{
s_j(B_d)\le C e^{-\eta(j-1)},\qquad
\|B_d\|_1\le\frac C{1-e^{-2\eta}}.}
\tag{15}
\]

The exterior powers give a sharper determinant consequence than inserting the nuclear norm into an exponential:

\[
\boxed{
|\det(I+zB_d)|
\le\prod_{j\ge0}(1+|z|C e^{-2\eta j}).}
\tag{16}
\]

To prove it, use cyclicity to write the determinant as \(\det(I+zC_{d,\eta}E_\eta^2)\). The absolute trace of its \(k\)-th exterior coefficient is at most
\(C^k\operatorname{Tr}(\wedge^kE_\eta^2)\), and sum the resulting positive Fredholm series. Thus the effective logarithmic determinant growth is quadratic in \(\log(1+|z|C)\), rather than exponential in \(C\). For example, with \(a=|z|C\),

\[
\log|\det(I+zB_d)|
\le\log(1+a)
+\frac{\tfrac12\log^2(1+a)+\pi^2/6}{2\eta}.
\tag{17}
\]

The elementary integral bound for \(\int_0^\infty\log(1+ae^{-s})ds\) proves (17). Equations (13) and (16), rather than the deliberately coarser (17), retain the most detailed field dependence.

## Finite boundary depth and field tail

Let \(P_L\) project onto the first \(L\) Hardy coordinates. Replacing every inner negative-space contraction in (3) by \(P_L\) gives

\[
B_d^{[L]}=-\sum_{k=1}^{d-1}
T(a_{d-1})\cdots T(a_{k+1})
H_+(a_k)P_LH_-(F_{k-1}),
\]

of rank at most \((d-1)L\). Define

\[
h_{\pm,\eta}(a)^2
=\sum_{m\ge1}m|a_{\pm m}|^2e^{2\eta m}.
\]

Whenever these quantities are finite, the two tails of the same Hankel contraction give

\[
\boxed{
\|B_d-B_d^{[L]}\|_1
\le e^{-2\eta L}
\sum_{k=1}^{d-1}
\left(\prod_{j=k+1}^{d-1}\|a_j\|_\infty\right)
h_{+,\eta}(a_k)h_{-,\eta}(F_{k-1}).}
\tag{18}
\]

An arbitrarily small additional analytic-width margin guarantees their finiteness. This is a completed boundary-depth truncation, not a truncation of the physical source exponential.

For a change of analytic field \(V\to\widetilde V\), put

\[
L_j^*=\max\{\|V_j\|_{\mathcal A_\eta},
\|\widetilde V_j\|_{\mathcal A_\eta}\},
\quad L^*=\sum_jL_j^*,
\quad \Delta=\sum_j\|V_j-\widetilde V_j\|_{\mathcal A_\eta}.
\]

Telescoping the exponential symbols in the explicit factorization behind (12) gives

\[
\boxed{
\|B_d(V)-B_d(\widetilde V)\|_1
\le\frac{e^{-2\eta+L^*}}{1-e^{-2\eta}}
\Delta\left(L^*+\frac{(L^*)^2}{2}\right).}
\tag{19}
\]

The estimate uses
\(\|e^U-e^W\|_{\mathcal A_\eta}
\le e^{\max(\|U\|,\|W\|)}\|U-W\|_{\mathcal A_\eta}\).
Each difference of a left Toeplitz product contributes at most its sum of field differences; each of the two Hankel differences contributes one field difference and the norm of its partner. Summing these terms gives the polynomial factor displayed in (19).

In particular, let \(\widetilde V\) retain only modes \(|m|\le M\), and suppose \(\|V\|_{\mathcal A_\sigma}<\infty\). Set

\[
\epsilon=\sigma-\eta-(d-1)|\log|x||>0.
\]

Then one may take

\[
L^*\le d\|V\|_{\mathcal A_\sigma},\qquad
\Delta\le d e^{-\epsilon(M+1)}\|V\|_{\mathcal A_\sigma}
\tag{20}
\]

in (19). This gives an explicit complete-source mode-tail error at arbitrary field size.

For \(|x|<1\), the full cycle difference is also trace class and obeys

\[
\|K(V)^d-K(\widetilde V)^d\|_1
\le\frac{e^{L^*}\Delta}{1-|x|^d}
+\|B_d(V)-B_d(\widetilde V)\|_1.
\tag{21}
\]

The first term is the retained bulk difference \(T(A_d)-T(\widetilde A_d)\), multiplied by the genuine trace-class \(D_x^d\). At an exact root, if both fields have zero orbital sum, this bulk difference vanishes and (19) alone applies.

## Exact relative boundary determinant

Write

\[
A_j^+=\sum_{m\ge1}V_mx^{-jm}S^m,\qquad
A_j^-=\sum_{m\ge1}V_{-m}x^{jm}(S^*)^m.
\]

The exact triangular Toeplitz identity is

\[
T(e^{V_j})=e^{V_0}e^{A_j^-}e^{A_j^+}.
\tag{22}
\]

All positive triangular exponents commute with one another, as do all negative ones. Their mixed commutators are trace class, with

\[
\operatorname{Tr}[A_j^+,A_k^-]
=-\sum_{m\ge1}mV_mV_{-m}x^{(k-j)m}.
\tag{23}
\]

Move every negative exponential left across the preceding positive exponentials in the ordered product
\(T(a_{d-1})\cdots T(a_0)\). The collected triangular product is exactly \(T(A_d)\), which is invertible. Each crossing with \(j>k\) contributes the multiplicative-commutator determinant
\(\exp\operatorname{Tr}[A_j^+,A_k^-]\).
This identity follows from the trace-class Duhamel argument recorded in [fermion-cluster-pressure.md](fermion-cluster-pressure.md), equation (16); bounded conjugation does not alter the Fredholm determinant. Summing (23) over the crossings proves (5).

This also proves that the relative determinant never vanishes. The formula includes all orders in the field: higher nested commutators are retained in the operator, while their contributions to this particular determinant cancel by the trace identity.

## Exact root and physical source

For \(x=\zeta_d\), the orbital sum is

\[
\sum_{j=0}^{d-1}V(\zeta_d^{-j}z)
=d\sum_{d\mid m}V_mz^m.
\tag{24}
\]

Therefore \(A_d=1\) if \(V_0=0\) and every nonzero resonant coefficient \(V_{dm}\) vanishes. In this case \(D_x^d=I\), and (2) becomes

\[
K^d=I+B_d.
\]

For \(d\nmid m\), the exact root sum is

\[
\Phi_d(\zeta_d^{-m})=-\frac d{1-\zeta_d^m}.
\]

Thus (5) reduces to

\[
\boxed{
\det(I+B_d)
=\exp\left[d\sum_{\substack{m\ge1\\d\nmid m}}
\frac{mV_mV_{-m}}{1-\zeta_d^m}\right].}
\tag{25}
\]

For the symmetric physical Gaussian representation, choose independent standard complex Gaussians \(\xi_m\) and set

\[
V_m=\sqrt{g_m/m}\,\xi_m,\qquad
V_{-m}=\sqrt{g_m/m}\,\overline{\xi_m},
\qquad g_m=(1-x^m)h_m.
\tag{26}
\]

Either consistent square-root choice gives the original double-trace source after Gaussian contraction. At an exact root, both resonant field coefficients vanish, so (24) gives \(A_d=1\) samplewise.

This conclusion depends on the linear-source convention. In the asymmetric representation with positive coefficient proportional to \((1-x^m)a_m\) and negative coefficient proportional to \(b_m\), resonant negative fields remain. Its orbital bulk is a negative analytic factor, not the identity. The two representations agree after their prescribed Gaussian operation, but must not be identified samplewise.

For (26), the natural analytic \(1/d\) root of the relative determinant in (5), normalized to one at zero field, is

\[
\boxed{
\mathcal C_d(x;\xi)
=\exp\left[\sum_{m\ge1}b_{d,m}(x)h_m|\xi_m|^2\right],
\qquad
b_{d,m}(x)=1-\frac1dS_d(x^{-m}),}
\tag{27}
\]
\[
S_d(q)=\sum_{j=0}^{d-1}q^j.
\]

Indeed

\[
-\frac{1-x^m}{d}\Phi_d(x^{-m})
=1-\frac1dS_d(x^{-m}).
\tag{28}
\]

At the exact root, \(b_{d,m}=1\) on nonresonant modes and zero on resonant modes. Equation (27) exposes the correct quadratic coefficient without an apparent resonance denominator. Its Gaussian product and uniform near-root integrability are treated in the parent [rational-jet pressure](rational-jet-pressure.md); no canonical coefficient or rare-field estimate is imported from (27) alone.

The full analytic field is legitimate, not just a polynomial field. On a strict physical transverse torus, \(|g_m|\le C_t t^m\). Hence (26) belongs almost surely to every \(\mathcal A_\sigma\) with \(e^\sigma\sqrt t<1\), since

\[
\mathbb E\|V\|_{\mathcal A_\sigma}
\le\sqrt{\pi C_t}\sum_{m\ge1}
\frac{(e^\sigma\sqrt t)^m}{\sqrt m}<\infty.
\tag{29}
\]

The same calculation bounds the expected field-norm tail above \(M\) by
\(\sqrt{\pi C_t}(e^\sigma\sqrt t)^{M+1}/[\sqrt{M+1}(1-e^\sigma\sqrt t)]\).
Thus (19)–(20) describe a genuine full-field completion; exchanging its nonlinear determinant with a Gaussian integral still requires the corresponding integrability estimate.

## Normalization warning and remaining task

The \(1/d\) normalization in (27) matters. At the physical Schur center

\[
x=i,\qquad u=v=p=t=2/9,\qquad q=it,
\]

one has

\[
h_1=1-\frac{1-t}{1-it}=\frac{22-14i}{85}.
\]

The unrooted boundary determinant in (25) contains
\(\exp(4h_1|\xi_1|^2)\), whose absolute Gaussian integral diverges because \(4\operatorname{Re}h_1=88/85>1\). This is an exact physical failure of an unnormalized absolute majorant. It is **not** an obstruction to the correctly rooted factor (27), whose first coefficient is only \(h_1\). The full rooted product has the uniform accretivity control supplied in the parent argument.

Finally, the determinant in (5) is the relative unweighted boundary determinant. The canonical Fredholm expression also contains the orbital bulk and a noncommuting resolvent. Replacing that expression by (5), even with the correct \(1/d\) root, would discard an unevaluated part of the original observable. Equations (2)–(28) provide the completed algebra, sharp quadratic determinant coefficient, and explicit boundary/tail estimates needed to study that remaining factor; they do not perform the rank extraction or establish the desired full signed pressure.
