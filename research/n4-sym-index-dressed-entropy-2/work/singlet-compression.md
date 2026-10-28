# Exponentially accurate singlet compression

Date: 2026-10-28. Status: complete analytic reduction with an explicit error bound; the physical lower pressure and the dressed entropy proposition remain unresolved. The entry and current report were reread before this continuation. No numerical calculation or independent review was performed.

## Result

The positive replica trace can be modified so that its non-singlet contamination is exponentially small at scale \(N^2\). The modification is a gauge heat filter at time \(TN\), where one fixed \(T\) suffices uniformly for charge centers in a prescribed compact set and for every Gaussian strength \(\kappa\ge\kappa_0>0\). It retains all four original charges and the complete SU(\(N\)) source.

For the exact Gaussian singlet norm \(Z_{N,\kappa}(\alpha)\), the filtered positive norm \(Z^{\mathrm{heat}}_{N,\kappa,T}(\alpha)\) constructed below satisfies

\[
0\le Z^{\mathrm{heat}}_{N,\kappa,T}(\alpha)
       -Z_{N,\kappa}(\alpha)
\le O_{\kappa_0}(N^4)e^{-\eta N^2},
\tag{1}
\]

with an explicit finite choice of \(T\) for any desired \(\eta>0\). In particular, no \(T\to\infty\) limit is needed. A lower bound for this filtered norm above the displayed leakage is a lower bound for the actual singlet norm.

There is also an exact finite differential projection on any original charge prefix \(j(a)\le HN^2\). It uses \(O_H(N^4)\) descending factors in the gauge quadratic Casimir. Every intermediate factor is contractive on the surviving finite character space, and the final result is precisely the signed gauge singlet. The number of steps is polynomial; this does not assert that evaluating their expanded symbolic expressions is efficient.

These results repair the uncontrolled replacement of the singlet by the diagonal replica trace identified in [the preceding norm note](localized-norm.md). They do not evaluate the resulting filtered norm at a positive entropy rate.

## Original coefficient kernel

Keep the exact unintegrated index

\[
\mathcal A_N(U;X)
=\exp\!\left[
\sum_{m\ge1}\frac{f(X^m)}m
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)\right]
=\sum_a A_{N,a}(U)X^a,
\qquad q=x_1x_2x_3/p.
\tag{2}
\]

Write its virtual gauge-character expansion as

\[
A_{N,a}(U)=\sum_\lambda m_{N,a,\lambda}\chi_\lambda(U),
\qquad m_{N,a,\mathbf1}=c_N(a).
\tag{3}
\]

For \(n=N^2\), set

\[
w(a)=e^{-2\kappa|a-n\alpha|_2^2/n},
\qquad
q_{N,\lambda}=\sum_a w(a)|m_{N,a,\lambda}|^2.
\tag{4}
\]

Then

\[
Z_{N,\kappa}(\alpha)=q_{N,\mathbf1},
\qquad
Q_{N,\kappa}(\alpha)=\sum_\lambda q_{N,\lambda}
=\sum_a w(a)\|A_{N,a}\|_2^2.
\tag{5}
\]

The second quantity is the gauge-diagonal replica trace. The first retains all internal cancellations in the physical singlet coefficient. Convergence of these sums follows from the full coefficient estimate below.

## The exact Casimir gap

Normalize the positive gauge Laplacian \(\mathcal C_N\) by

\[
\mathcal C_N\chi_\lambda=C_2(\lambda)\chi_\lambda,
\qquad
C_2(\lambda)=\frac12(\lambda,\lambda+2\rho),
\tag{6}
\]

where roots have squared length two. Every character in (3) has trivial center: the original integrand consists entirely of adjoint characters and their Adams operations. Its highest weight is therefore in the root lattice of \(SU(N)\).

Represent such a dominant highest weight as integers

\[
\lambda_1\ge\cdots\ge\lambda_N,
\qquad \sum_i\lambda_i=0,
\qquad
\rho_i=(N+1-2i)/2.
\]

Put \(S_j=\sum_{i=1}^j\lambda_i\). For a nonzero dominant root-lattice weight, every \(S_j\), \(1\le j<N\), is a positive integer. Indeed, the average of an initial segment of a nonconstant decreasing sequence is strictly larger than the average of the full sequence whenever the initial sum could otherwise vanish. The full average is zero. Furthermore, \(\sum_i\lambda_i^2\ge2\). Hence

\[
(\lambda,\rho)=\sum_{j=1}^{N-1}S_j\ge N-1,
\qquad
\boxed{C_2(\lambda)\ge N\quad(\lambda\ne\mathbf1).}
\tag{7}
\]

Equality is attained by the adjoint highest weight \((1,0,\ldots,0,-1)\). This is the exact gap for the representation class actually present in the index, including \(N=2\).

The same formula shows that every such Casimir is an integer. The first term \(\frac12\sum_i\lambda_i^2\) is integral because \(\sum_i\lambda_i^2\equiv\sum_i\lambda_i=0\pmod2\), and the second term is the integer \(\sum_j S_j\).

## Positive filtered norm

Define the gauge heat semigroup \(\mathsf H_s=e^{-s\mathcal C_N}\). It acts diagonally on the irreducible characters and is a contraction on gauge \(L^2\). Form the completely charge-localized amplitude

\[
\Phi_{N,\kappa,\alpha}(U,\theta)
=\sum_a A_{N,a}(U)
e^{-\kappa|a-n\alpha|_2^2/n}e^{ia\cdot\theta}.
\tag{8}
\]

All torus and gauge measures here have mass one. The proposed positive approximation is

\[
\boxed{
Z^{\mathrm{heat}}_{N,\kappa,T}(\alpha)
=\int_{SU(N)\times\mathbb T^4}
\left|\mathsf H_{TN/2}\Phi_{N,\kappa,\alpha}(U,\theta)\right|^2
\,dU\,d\theta
=\sum_\lambda e^{-TN C_2(\lambda)}q_{N,\lambda}.}
\tag{9}
\]

The square is taken after both the original four-charge filter and the gauge heat convolution. Thus (9) keeps the cancellations inside every coefficient and every gauge representation. It has the exact finite-rank bounds

\[
\boxed{
Z_{N,\kappa}(\alpha)
\le Z^{\mathrm{heat}}_{N,\kappa,T}(\alpha)
\le Z_{N,\kappa}(\alpha)+e^{-TN^2}Q_{N,\kappa}(\alpha).}
\tag{10}
\]

This follows term by term from the physical gap (7); there is no representation-count factor or dimension factor to estimate.

Equivalently, if \(K_{N,\kappa,\alpha}\) is the gauge kernel of the preceding norm note, then

\[
Z^{\mathrm{heat}}_{N,\kappa,T}
=\operatorname{Tr}\bigl(e^{-TN\mathcal C_N}K_{N,\kappa,\alpha}\bigr).
\]

The usual heat convolution kernel gives an exact coupled-replica integral as well. That integrand need not be pointwise positive before its gauge and phase integrations. The nonnegative expression in (9), or its positive character expansion, is the asserted positivity.

## Explicit full-source leakage bound

Choose any \(b>0\), and use the legal original torus

\[
|x_1|=|x_2|=|x_3|=e^{-2b},\qquad |p|=|q|=e^{-3b},
\qquad \beta=b(2,2,2,3).
\]

Retain the complete positive majorant from [the four-charge proof](four-charge-localization.md),

\[
C_b=\sum_{m\ge1}
\frac{3e^{-2bm}+3e^{-4bm}+2e^{-3bm}+2e^{-6bm}}
{m(1-e^{-3bm})^2}<\infty.
\tag{11}
\]

The same Cauchy estimate applies before the gauge integral, uniformly in \(U\):

\[
|A_{N,a}(U)|\le e^{(n-1)C_b+\beta\cdot a}.
\tag{12}
\]

Indeed, \(|\operatorname{Tr}U^m|^2-1\) has absolute value at most \(n-1\), and (11) bounds the full physical letter, including its denominator and SU subtraction. No positive model is substituted for the signed coefficients.

Completing the square in the full lattice sum gives

\[
\begin{aligned}
Q_{N,\kappa}(\alpha)
\le{}&
\left(1+\sqrt{\frac{\pi n}{2\kappa}}\right)^4
\\
&\times\exp\left[
2(n-1)C_b+2n\beta\cdot\alpha
+\frac{n|\beta|_2^2}{2\kappa}\right].
\end{aligned}
\tag{13}
\]

The Gaussian lattice estimate is uniform in its translated center. In particular, (13) controls the entire physical charge tail, not merely a fixed prefix.

Let \(\mathcal K\subset\mathbb R^4\) be compact, fix \(\kappa_0>0\), and define

\[
B_{b,\mathcal K,\kappa_0}
=2C_b+2\sup_{\alpha\in\mathcal K}\beta\cdot\alpha
+\frac{|\beta|_2^2}{2\kappa_0}.
\tag{14}
\]

Choose any positive \(T\) with \(T\ge B_{b,\mathcal K,\kappa_0}+\eta\). Equations (10) and (13) prove the explicit version of (1):

\[
\boxed{
0\le Z^{\mathrm{heat}}_{N,\kappa,T}(\alpha)-Z_{N,\kappa}(\alpha)
\le\left(1+\sqrt{\frac{\pi N^2}{2\kappa_0}}\right)^4
e^{-\eta N^2},
\quad \alpha\in\mathcal K,\ \kappa\ge\kappa_0.}
\tag{15}
\]

The strength is fixed before the rank limit. The heat time itself is \(TN\), as required by the rank-dependent gap. This is not an assertion that a rank-independent heat time has the same precision.

With the added one retained, (15) gives

\[
\frac{1}{2N^2}\log(1+Z^{\mathrm{heat}}_{N,\kappa,T})
-\frac{1}{2N^2}\log(1+Z_{N,\kappa})\longrightarrow0
\tag{16}
\]

uniformly on the stated parameter set. Combining (16) with the established four-charge recovery theorem yields both original local rates by first taking their respective all-rank limits in (9), then sending \(\kappa\to\infty\). No additional heat-strength limit is needed.

## Two-time lower certificate

The Casimir gap also gives a lower certificate that can be used before paying the global diagonal majorant. For any \(T\ge0\) and \(\sigma>0\), the positive spectral expansion in (9) gives

\[
Z^{\mathrm{heat}}_{T+\sigma}-Z
\le e^{-\sigma n}\bigl(Z^{\mathrm{heat}}_T-Z\bigr).
\]

Here \(N,\kappa,\alpha\) are held fixed and omitted only from the notation. Rearranging proves the finite-rank, full-source lower bound

\[
\boxed{
\max\left\{0,
\frac{Z^{\mathrm{heat}}_{T+\sigma}
      -e^{-\sigma n}Z^{\mathrm{heat}}_T}
{1-e^{-\sigma n}}\right\}
\le Z_{N,\kappa}(\alpha)
\le Z^{\mathrm{heat}}_{T+\sigma}.}
\tag{16a}
\]

The added-one version has exactly the same form: replace all three \(Z\)'s by \(1+Z\), and replace the lower outer zero by one. Thus it continues to cover vanishing norms and zero limiting entropy.

For example, suppose a prospective analysis supplies all-rank bounds

\[
\liminf_N\frac1{2n}\log Z^{\mathrm{heat}}_{T+\sigma}\ge s>0,
\qquad
\limsup_N\frac1{2n}\log(1+Z^{\mathrm{heat}}_T)\le u,
\qquad u-\sigma/2<s.
\tag{16b}
\]

Then (16a) gives \(\liminf_N(2n)^{-1}\log(1+Z_{N,\kappa})\ge s\). This is a constructive lower-bound test involving two completed positive heat norms, with a quantified suppression of every non-singlet contribution. Neither of the positive rates in (16b) has been established for the target dressed region here. In particular, a lower value for the unfiltered trace alone remains insufficient.

## Repair of the scalar example

On the pure-scalar slice used in [localized-norm.md](localized-norm.md), a direct pointwise bound gives

\[
Q_N^{\mathrm{sc}}(r)\le (1-r)^{-2(N^2-1)}.
\]

Consequently its heat-filtered trace satisfies

\[
0\le Z_N^{\mathrm{sc,heat}}(r)-Z_N^{\mathrm{sc}}(r)
\le e^{-TN^2}(1-r)^{-2(N^2-1)}.
\tag{17}
\]

For any fixed \(T>-2\log(1-r)\), this difference tends to zero exponentially at scale \(N^2\). The filtered norm is therefore uniformly bounded at large rank, whereas the unfiltered diagonal trace has the previously proved positive pressure when \(r>1/2\). The new filter removes that specific exponential contamination with a proved error.

## Exact finite character space

There is a direct finite construction complementary to heat filtering. Define the original positive physical grading

\[
j(a)=2(a_1+a_2+a_3)+3a_4.
\]

For an integer \(M\ge0\), retain the complete coefficient prefix \(j(a)\le M\), and set \(D=\lfloor M/2\rfloor\). Every coefficient in this prefix is a virtual summand of

\[
\bigoplus_{d=0}^{D}(V\otimes V^*)^{\otimes d}.
\tag{18}
\]

To see this, each monomial of the \(m\)-th Adams letter has physical grading at least \(2m\), while \(\chi_m(U)=\operatorname{Tr}U^m\operatorname{Tr}U^{-m}-1\) is a virtual character of bidegree at most \((m,m)\) in the fundamental and antifundamental. Products preserve the stated bound. This argument includes fermionic signs and the subtracted singlet.

For a highest weight in (18), put \(L=\sum_{\lambda_i>0}\lambda_i\). Then \(L\le D\), since every weight of a fundamental-antifundamental pair has positive mass at most one. Therefore

\[
\frac12\sum_i\lambda_i^2\le L^2,
\qquad
(\lambda,\rho)\le L(N-1),
\]

and hence

\[
\boxed{C_2(\lambda)\in\{0\}\cup
\{N,N+1,\ldots,J\},\qquad J=D(D+N-1).}
\tag{19}
\]

Only a subset of these integers need occur. There are at most

\[
\sum_{d=0}^{D}p(d)^2
\le (D+1)e^{2\pi\sqrt{2D/3}}
\tag{20}
\]

possible dominant weights: their positive and negative parts are partitions of the same integer at most \(D\). Thus the number of representation types is subexponential at \(D=O(N^2)\), although their signed multiplicities may have quadratic exponential size.

## Descending Casimir projection

On the finite coefficient space in (18), define

\[
\boxed{
\mathsf P^{(M)}_N
=\prod_{j=N}^{J}\left(1-\frac{\mathcal C_N}{j}\right).}
\tag{21}
\]

If \(J<N\), the product is the identity because only the singlet is present. Otherwise, (19) shows that (21) is exactly the orthogonal singlet projector: its eigenvalue is one at Casimir zero and zero at every possible nonzero Casimir.

Apply its factors in descending order \(j=J,J-1,\ldots,N\). Before the factor at \(j\), every surviving nonzero Casimir is at most \(j\); the higher integer levels have already been annihilated. Thus this next factor has eigenvalues in \([0,1]\) on the surviving space. Each intermediate operation is a contraction, and the completed projection has no uncontrolled operator-norm cost.

For the original truncated integrand this gives the exact identity

\[
\mathsf P^{(M)}_N
\sum_{j(a)\le M}A_{N,a}(U)X^a
=\sum_{j(a)\le M}c_N(a)X^a,
\tag{22}
\]

whose right side is constant in \(U\). The operation commutes with extraction and Gaussian weighting of the four physical charges. It does not move those charges or separate a coefficient's signed contributions.

The projector can be written as an explicit differential operation. With eigenvalues \(z_i\) and \(D_i=z_i\partial_{z_i}\), its Casimir on symmetric Laurent polynomials is

\[
\mathcal C_N
=\frac12\sum_iD_i^2
 +\frac12\sum_{i<j}\frac{z_i+z_j}{z_i-z_j}(D_i-D_j)
 -\frac1{2N}\left(\sum_iD_i\right)^2.
\tag{23}
\]

The last term vanishes on the center-neutral coefficients here. Apparent collision denominators cancel on symmetric Laurent polynomials. Equation (23) follows by conjugating the flat Cartan operator with the Weyl alternant; on the alternant of highest weight \(\lambda+\rho\), subtracting the vacuum eigenvalue gives (6). Therefore (22) may be evaluated at any gauge point after these regular differential operations, without another gauge integral.

At \(M=O(N^2)\), the number of factors is \(O(N^4)\). Exact contraction does not provide a lower bound on the surviving norm: the contractions can remove an exponential fraction, as the scalar example already shows. The value of (22), or an effective estimate of the full contraction sequence, is still a substantive signed calculation.

## Full-tail transfer and retained source

A quadratic prefix suffices for exponentially accurate evaluation of the fully localized gauge amplitude as well. On a compact set of centers, let \(J_{\mathcal K}=\sup_{\alpha\in\mathcal K}j(\alpha)\), and choose \(H>J_{\mathcal K}\). For \(j(a)>HN^2\), Cauchy--Schwarz gives

\[
|a/N^2-\alpha|_2>
R_H:=\frac{H-J_{\mathcal K}}{\sqrt{21}}.
\]

Apply (12), and split the Gaussian penalty after using
\(2\beta\cdot u\le\kappa|u|^2+|\beta|^2/\kappa\). The omitted diagonal norm obeys

\[
\limsup_N\frac1{N^2}\log Q^{>H}_{N,\kappa}(\alpha)
\le 2C_b+2\sup_{\gamma\in\mathcal K}\beta\cdot\gamma
+\frac{|\beta|^2}{\kappa_0}
-\frac{\kappa_0R_H^2}{2},
\tag{24}
\]

uniformly for \(\alpha\in\mathcal K\), \(\kappa\ge\kappa_0\). The remaining Gaussian lattice factor has subquadratic logarithm. Increasing the fixed \(H\) makes this bound arbitrarily negative. Singlet projection and gauge heat filtering are contractions, so the same omitted-amplitude bound remains valid after either operation.

Consequently the exact finite compression (21) can be used on a quadratic physical prefix while preserving the complete Gaussian norm up to any desired negative exponential error. This also applies coefficientwise to the retained source assembly of [signed-remainder.md](signed-remainder.md), since its physical letters and normalized adjoint insertions stay in the same bounded tensor space at each prefix. Its proved error between signed Haar integrals may then be used as stated. That signed error is not automatically a bound on the unprojected gauge norm; no such stronger inference is made here.

## Remaining input

Equations (15) and (22) give two controlled ways to keep the actual singlet when using a replica norm: a positive heat-filtered approximation with explicit leakage, and an exact finite contraction on a charge prefix. Their definitions use the full original coefficient array and do not replace it by the diagonal gauge trace.

Neither the heat-filtered norm nor the finite contraction has yet been bounded below at the proposed gravitational rate. A large unfiltered trace, a large occupation term, or the small number of representation types in (20) does not imply such a lower bound. The useful remaining target is a bound on the completed contraction, potentially using the finite low-mode source and retained insertion family, with its physical charge extraction intact.

The proof uses the exact index, the global coefficient majorant and Gaussian recovery from [four-charge-localization.md](four-charge-localization.md), and the kernel decomposition from [localized-norm.md](localized-norm.md). The Casimir gap, finite-spectrum bound, descending projector, and explicit leakage estimate are derived above. The [extensive trace](extensive-trace.md), its antipodal positive domain, and the [retained signed source tail](signed-remainder.md) were read as concrete continuation anchors. Their separate estimates are not promoted to a noncancellation assertion.
