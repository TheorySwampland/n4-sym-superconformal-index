# Sharp slab transfer

Date: 2026-10-28. Status: a conditional transfer estimate specifying the complete all-mode hypothesis needed for the proposed sharp constant. The hypothesis is not established, and this note does not improve an original coefficient ceiling.

## Exact norm hypothesis

Retain the [finite-rank insertion formula](../../n4-sym-index-dressed-entropy/work/slab.md#macdonald-insertion) and the [corner thermal sum](../../n4-sym-index-dressed-entropy/work/corner-insertion.md#thermal-sum). Let \(A_m^{(d)}(t,v)\) be the exact multiplication matrix from partitions of size \(d\) to partitions of size \(d+m\), with both rank cutoffs retained:
\[
(A_m^{(d)})_{\kappa\nu}=[P_\kappa](p_mP_\nu).
\]
The hook product \(b_\nu(t,v)\) is holomorphic and nonzero on \(|t|,|v|<1\), and equals one at the origin. Its square root is therefore fixed by the holomorphic logarithm with value zero there. Define
\[
C_m^{(d)}(t,v)_{\kappa\nu}
=(A_m^{(d)})_{\kappa\nu}
\sqrt{\frac{b_\nu(t,v)}{b_\kappa(t,v)}}.
\tag{1}
\]
The matrix obtained by using \(\sqrt{|b_\nu|/|b_\kappa|}\) instead has the same \(2\)-operator norm, because the two are related by diagonal unitary matrices.

A sufficient hypothesis is the bound
\[
\boxed{
\sup_{\substack{|t|=T\\|v|=V}}
\|C_m^{(d)}(t,v)\|_{2\to2}
\leq K(T,V)^m\sqrt{d+m+1}
}
\tag{2}
\]
for every \(m\geq1\), \(d\geq0\), and integer rank \(N\), with the same \(K\). The supremum retains independent phases. The matrices in (2) are the complete exact multiplication matrices, including every internal path and its cancellation.

For \(\lambda=(1^{n_1}2^{n_2}\cdots)\), set \(h=|\lambda|\) and \(\ell=\ell(\lambda)\). The diagonal normalizations telescope under matrix multiplication. Order the modes increasingly as in the existing corner estimate. Hypothesis (2) then gives, for every source partition \(\nu\) of size \(d\),
\[
\sum_\kappa
|a_{\lambda,\nu}^{\kappa}|^2
\left|\frac{b_\nu}{b_\kappa}\right|
\leq
K^{2h}
\left(\prod_{m\geq1}m^{n_m}\right)
(d+2)_\ell .
\tag{3}
\]
This is a bound on the complete normalized insertion. A bound only for \(m=1\), or only for a single Pieri path, does not imply (3).

## Complete torus bound

Let
\[
L=\frac{TU}{V},\qquad Q=K(T,V)^2,\qquad
\eta_m(R)=
\frac{R^m(1+T^m)(1+U^m)(1+L^m)}
{(1-V^m)(1-(LR)^m)},
\]
where \(0<T,U,V,R<1\) and \(LR<1\). Set
\[
A(R)=\sum_{m\geq1}Q^m\eta_m(R).
\tag{4}
\]
The inherited bounds for \(H_N\) and \(R_{N,\kappa}\) are uniform in rank and partition at fixed \(T,V\). Denote the product of their bounds by \(M_{T,V}\). Taking modulus in the exact insertion only after using (3), and retaining the plethystic denominator \(z_\lambda=\prod_m m^{n_m}n_m!\), gives
\[
\boxed{
A(R)<1-U
\quad\Longrightarrow\quad
\sup_{\substack{N\geq1\\
|t|=T,\ |u|=U,\ |z|=R,\ |v|=V}}
|\mathcal I_N^U(t,u,z,v)|
\leq
\frac{M_{T,V}}{(1-A(R))^2}
Z\!\left(\frac{U}{1-A(R)}\right).
}
\tag{5}
\]
Indeed, the sum at each background degree is exactly
\[
\sum_{(n_m)}
(d+2)_{\sum_mn_m}
\prod_m\frac{(Q^m\eta_m)^{n_m}}{n_m!}
=(1-A)^{-d-2}.
\]
All modes remain. Multiplication by the inverse abelian factor gives the SU(N) bound, with another finite rank-independent factor. No uniformity of these prefactors as the radii approach one is needed: the original rank limit is taken at fixed radii.

No coefficient-norm conversion is necessary for the original local envelope. Four-variable Cauchy extraction applied directly to (5) yields
\[
|c_N(a)|\leq M(T,U,R,V)\,
T^{-a_1}U^{-a_2}R^{-a_3}V^{-a_4}.
\]
A fixed window contains only \(O(N^8)\) charges. Taking the all-integer rank limit and then shrinking the window proves
\[
s_+(\alpha)
\leq
-\alpha_1\log T-\alpha_2\log U
-\alpha_3\log R-\alpha_4\log V.
\tag{6}
\]
The absolute value is taken on every already-signed coefficient, as required.

## Leading constant

Set \(T=e^{-\beta}\) and \(U=V=e^{-\delta}\). Then \(L=T<1\). For \(QR\leq1/2\), (4) obeys
\[
A(R)\leq C\delta^{-1}QR
\]
with an absolute constant for small positive \(\beta,\delta\). Hence \(R=c\delta^2/Q\), with sufficiently small absolute \(c>0\), satisfies the strict condition in (5).

If the all-mode hypothesis supplies
\[
\log Q(e^{-\beta},e^{-\delta})
\leq\frac{\gamma}{\beta}
+O\!\left(\log\frac1{\beta\delta}\right)
\tag{7}
\]
uniformly along the required regime \(\beta\asymp\sqrt\delta\), then (6) at \(\alpha_\delta=(2,3,\delta,3)\) gives
\[
s_+(\alpha_\delta)
\leq
2\beta+\frac{\gamma\delta}{\beta}
+O\!\left(\delta\log\frac1\delta\right).
\]
Choosing \(\beta=\sqrt{\gamma\delta/2}\) proves the conditional transfer
\[
\boxed{
s_+(2,3,\delta,3)
\leq2\sqrt{2\gamma\delta}
+O\!\left(\delta\log\frac1\delta\right).
}
\tag{8}
\]
In particular \(\gamma=\pi^2/4\), equivalently a leading bound \(\log K\leq\pi^2/(8\beta)\), gives the proposed coefficient \(\pi\sqrt2\). The parameter \(\delta>0\) remains fixed throughout both original limits.

## Coefficient-norm alternative

Even if a full Wiener norm is desired, passing from a torus supremum does not itself cost a new leading \(1/\beta\) constant. For an analytic operator matrix \(C_m^{(d)}=\sum_{r,s\geq0}C_{m;r,s}^{(d)}t^rv^s\), define
\[
\|C_m^{(d)}\|_{\mathrm{op},T,V}
=\sum_{r,s\geq0}
\|C_{m;r,s}^{(d)}\|_{2\to2}T^rV^s.
\]
Operator-valued Cauchy integration gives
\[
\|C_m^{(d)}\|_{\mathrm{op},T,V}
\leq
\frac{K(T',V')^m\sqrt{d+m+1}}
{(1-T/T')(1-V/V')},
\qquad T<T'<1,\quad V<V'<1.
\tag{9}
\]
This uses no matrix-dimension factor. Its product norm is submultiplicative. Minkowski's inequality on each column gives
\[
\sum_\kappa
\|C_{\lambda;\kappa\nu}\|_{T,V}^2
\leq
\|C_\lambda\|_{\mathrm{op},T,V}^2.
\]
Thus the same all-mode argument yields the full coefficient norm with \(K\) replaced by
\[
\widetilde K=
\frac{\max(1,K(T',V'))}{(1-T/T')(1-V/V')}.
\]
Take \(T'=e^{-(\beta-\beta^2)}\) and \(V'=e^{-(\delta-\delta^2)}\). The extra logarithmic cost is \(O(\log(1/(\beta\delta)))\), while
\[
\frac1{\beta-\beta^2}=\frac1\beta+O(1).
\]
Therefore a sharp leading constant in (7), if valid on this neighboring pair of radii, survives the coefficient-norm conversion. The finite-rank factors retain their known coefficient-norm bounds. This argument concerns the operator Wiener norm; it does not identify it with the potentially larger matrix of entrywise Wiener norms.

## Limitation of an insertion prefactor

If (2) is weakened by a factor \(P(T,V)\) on its right for every mode, composing \(\ell\) modes pays \(P^\ell\). A factor with \(\log P\asymp1/\beta\) therefore contributes at the same leading scale to the source radius and cannot be discarded as an overall prefactor in (5).

By contrast, a large prefactor in a bound already uniform in the complete partition \(\lambda\) could sit outside the thermal sum. A single normalized-entry lower witness does not rule out that stronger correlated estimate. For example, a one-box squared entry of size \(\exp[(\pi^2/2+o(1))/\beta]\) at a source degree polynomial in \(1/\beta\) forces \(\log K^2\geq(\pi^2/2+o(1))/\beta\) in the specific hypothesis (2), but it is not a lower bound for the complete signed thermal sum or for the original index.

The transfer is therefore complete and quantitatively sharp enough for the named target. Its missing input is the stated uniform complete insertion estimate, not a loss caused by four-charge extraction or by replacing a torus supremum with a Wiener norm.
