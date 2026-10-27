# Gaussian boundary expansion for the complete physical source

Date: 2026-10-27. Batch 62. The diagonal of the complete finite-fermion packet has an exact expansion in deformed Hall pairings. At source mode cost \(D\), its terms are indexed by ordinary partitions of \(D\), and each term has at most \(\sqrt D\) boundary channels. This channel count is different from the number of occupation variables in a diagonal polynomial; the latter need not be small.

The expansion retains the original signed physical source before any norm. It also gives an exact cancellation benchmark: when all Adams modes are specialized consistently to one positive monomial, the diagonal depends only on the initial occupied run. The companion [pinched-packet theorem](scalar-full-source-pinched-coefficient-bound-62.md) gives a finite quadratic upper envelope for the complete physical diagonal. The linked-Schur formula here retains additional cancellation structure that may improve that envelope; it supplies no sharper all-source bound by itself.

## Packet and formal Gaussian pairing

Use the unilateral shift and currents from the [complete signed-assembly transfer](scalar-dense-assembly-finite-head-transfer-61.md):
\[
S e_j=e_{j+1},\qquad A_m=d\Gamma(S^m),\qquad
\delta_m(B)=[B,A_m],\qquad
C_\nu=\left(\prod_m\delta_m^{\nu_m}\right)
\prod_m(A_m^*)^{\nu_m}.
\tag{1}
\]
Here
\[
D(\nu)=\sum_m m\nu_m,\qquad
z_\nu=\prod_m m^{\nu_m}\nu_m!,\qquad
\mathcal F_h=\sum_\nu\frac{h_\nu}{z_\nu}C_\nu.
\tag{2}
\]
All commutators are formed on the infinite unilateral shift before their finite-head compression.

Introduce commuting auxiliary variables \(z_m,w_m\) and the formal moment functional
\[
\mathbb E_h\prod_m z_m^{a_m}w_m^{b_m}
=\prod_m\delta_{a_m b_m}\,a_m!
\left(\frac{h_m}{m}\right)^{a_m}.
\tag{3}
\]
This is an algebraic pairing. The physical \(h_m\) may be signed or complex, so (3) is not asserted to be a positive probability measure.

Set
\[
T=\sum_{m\ge1}z_m S^m,\qquad
L=\sum_{m\ge1}w_m(S^*)^m.
\]
Commutativity of the raising currents and separately of the lowering currents gives
\[
\boxed{
\mathcal F_h
=\mathbb E_h\,\Gamma(e^{-T}e^Le^T).
}
\tag{4}
\]
Indeed, the coefficient of \(z^\nu w^\nu\) in
\(e^{-d\Gamma(T)}e^{d\Gamma(L)}e^{d\Gamma(T)}\)
is \(C_\nu/(\prod_m\nu_m!)^2\). Contracting by (3) gives exactly \(h_\nu C_\nu/z_\nu\).

Let \(S_0=\{s_1<\cdots<s_n\}\subset\mathbb Z_{\ge0}\) be a finite occupied set. Exterior second quantization turns (4) into a principal minor:
\[
\langle S_0|\mathcal F_h|S_0\rangle
=\mathbb E_h\det\bigl[(e^{-T}e^Le^T)_{S_0,S_0}\bigr].
\tag{5}
\]
The symbol \(S_0\) denotes an occupied set, while \(S\) in (1) remains the unilateral shift.

## Toeplitz and Hankel factor

Define
\[
a(\zeta)=\exp\sum_{m\ge1}z_m\zeta^m,
\qquad b(\zeta)=\exp\sum_{m\ge1}w_m\zeta^m,
\]
\[
H_a=(a_{i+r+1})_{i,r\ge0},\qquad
H_b=(b_{j+r+1})_{j,r\ge0},\qquad
A=a(S)^{-1}H_a.
\tag{6}
\]
Multiplication of the unilateral Toeplitz matrices gives the exact identity
\[
b(S^*)a(S)-a(S)b(S^*)=H_aH_b^{\mathsf T}.
\]
Consequently
\[
\boxed{
e^{-T}e^Le^T=b(S^*)+A H_b^{\mathsf T}.
}
\tag{7}
\]
The first matrix is upper triangular with unit diagonal. All nontrivial principal-minor corrections are carried by the displayed boundary factor.

Use alphabets \(Z,W\) defined by \(p_m[Z]=mz_m\), \(p_m[W]=mw_m\). Then \(a_j=h_j[Z]\) and \(b_j=h_j[W]\). The hook Jacobi–Trudi identity gives
\[
A_{ir}
=\sum_{\ell=0}^i(-1)^{i-\ell}e_{i-\ell}[Z]h_{\ell+r+1}[Z]
=(-1)^i s_{(r+1,1^i)}[Z].
\tag{8}
\]

Choose increasing sets \(I=\{i_1<\cdots<i_k\}\subset S_0\) and \(R=\{r_1<\cdots<r_k\}\subset\mathbb Z_{\ge0}\). Let \(\lambda(I,R)\) have Frobenius arms \(r_k,\ldots,r_1\) and legs \(i_k,\ldots,i_1\). Giambelli then yields
\[
\det A_{I,R}=(-1)^{\sum I}s_{\lambda(I,R)}[Z],
\qquad
|\lambda(I,R)|=\sum I+\sum R+k.
\tag{9}
\]
Since both sets have distinct nonnegative entries,
\[
\boxed{\quad |\lambda(I,R)|\ge k^2.\quad}
\tag{10}
\]
This is the boundary-channel bound. It imposes no bound on the degree of an occupation polynomial after all fermionic contractions.

## Linked skew shape and exact sign

For the same \(I,R\), form the ordered set
\[
T_0=(S_0\setminus I)\cup\{-r-1:r\in R\}
=\{t_1<\cdots<t_n\}.
\tag{11}
\]
Take \(M=1+\max R\), and define partitions
\[
\mu_j=s_{n+1-j}+M-(n-j),\qquad
\eta_j=t_{n+1-j}+M-(n-j),\qquad 1\le j\le n.
\tag{12}
\]
Replacing nonnegative occupied levels by negative ones can only decrease their ordered values. Thus \(\eta\subseteq\mu\), and
\[
|\mu/\eta|=\sum I+\sum R+k=|\lambda(I,R)|.
\tag{13}
\]

Expand the determinant in (7) in boundary rows and columns, and apply Cauchy–Binet to the Hankel product. For fixed \(I,R\), summing over the removed columns is one Laplace expansion: in the principal matrix of \(b(S^*)\), replace row \(i_a\) by
\((h_{s_j+r_a+1}[W])_j\).
Sorting those replaced rows into the order of \(T_0\) gives
\[
(-1)^{\sum_{i\in I}\operatorname{pos}_{S_0}(i)}
s_{\mu/\eta}[W],
\tag{14}
\]
where \(\operatorname{pos}_{S_0}(i)=|\{s\in S_0:s<i\}|\) starts at zero. Moving the selected rows to the front and reversing their negative-level order gives exactly this sign. The sorted determinant is Jacobi–Trudi, since its entries are \(h_{s_j-t_i}[W]\).

Define the bilinear deformed Hall pairing by
\[
\langle p_\nu,p_\kappa\rangle_h
=\delta_{\nu\kappa}z_\nu h_\nu.
\tag{15}
\]
Equation (3) is exactly this pairing on the two alphabets. Combining (5)–(15) proves
\[
\boxed{
\begin{aligned}
\langle S_0|\mathcal F_h|S_0\rangle
={}&1+\sum_{\substack{\varnothing\ne I\subset S_0\\
R\subset\mathbb Z_{\ge0},\ |R|=|I|}}
(-1)^{\sum_{i\in I}(i+\operatorname{pos}_{S_0}(i))}
\langle s_{\lambda(I,R)},s_{\mu/\eta}\rangle_h.
\end{aligned}
}
\tag{16}
\]
At fixed mode cost \(D\), the pair \((I,R)\) is equivalent to a partition \(\lambda\vdash D\) whose Frobenius leg set is contained in \(S_0\). There are therefore at most \(p(D)\) terms, independently of the occupied-set size or height. Equation (16) is coefficientwise finite when each \(h_m\) has positive physical degree at least \(m\).

In character notation each pairing is explicitly
\[
\langle s_\lambda,s_{\mu/\eta}\rangle_h
=\sum_{\nu\vdash D}
\frac{\chi^\lambda(\nu)\chi^{\mu/\eta}(\nu)}{z_\nu}
h_\nu.
\tag{17}
\]
The skew character is that of the linked shape (12); it cannot be replaced by an unrelated skew-shape maximum without losing the useful geometry.

## Consistent monomial cancellation

There is an all-order specialization of (16) that illustrates why keeping the complete Adams source matters. Suppose \(h_m=t^m\) for every \(m\), and let
\[
\rho(S_0)=\min\{j\ge0:j\notin S_0\}
\tag{18}
\]
be the initial occupied-run length. Then
\[
\boxed{
\langle S_0|\mathcal F_t|S_0\rangle
=\sum_{\ell(\lambda)\le\rho(S_0)}t^{|\lambda|}
=\frac1{(t;t)_{\rho(S_0)}}.
}
\tag{19}
\]

To prove this, the pairing in (16) becomes
\(t^D\langle s_\lambda,s_{\mu/\eta}\rangle\)
in the ordinary Hall product. Let \(i_* =\max I\). The linked skew shape has at most
\(\operatorname{pos}_{S_0}(i_*)+1\) nonempty rows: all occupied levels above \(i_*\) are unchanged. Its Schur expansion consequently contains only partitions with at most that many rows. But \(\ell(\lambda)=i_*+1\). If any level below \(i_*\) is absent, then \(\operatorname{pos}_{S_0}(i_*)<i_*\), and the pairing vanishes.

The surviving sets \(I\) lie entirely in the initial run. Higher occupied levels do not enter the resulting skew diagram. In that run the upper partition is a rectangle, and its complement is the rotated straight shape \(\lambda\). Thus \(s_{\mu/\eta}=s_\lambda\), the Hall pairing is one, and the sign in (16) is positive because \(\operatorname{pos}_{S_0}(i)=i\). Summing all Frobenius partitions with leg lengths below \(\rho(S_0)\) gives (19).

This conclusion concerns a consistent monomial alphabet, including all its Adams modes. It does not hold when only \(h_1\) is retained, and it is not a bound for the full physical virtual alphabet.

## Full physical insertion and remaining norm

Return to the actual source and relation
\[
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)},\qquad
q=xuv/p,\qquad g=(1-x)h.
\tag{20}
\]
For every head occupation \(S_0\subset\{0,\ldots,K-1\}\), insert (16) into
\[
o_{S_0}
=\left[
\operatorname{PE}[-g]\,
\langle S_0|\mathcal F_h|S_0\rangle
\right]_{H\le K}.
\tag{21}
\]
This is the diagonal of the actual signed operator in batch 61. The SU factor, every derivative descendant, and the relation among the original fugacities remain present. The complete scalar polynomial is therefore exactly
\[
[\mathscr P_N]_{H\le K}
=\sum_{\substack{S_0\subset\{0,\ldots,K-1\}\\|S_0|\le N}}
o_{S_0}\,x^{e_N(S_0)}
\prod_{j=N-|S_0|+1}^N(1-x^j),
\tag{22}
\]
with the exponents already proved in the [finite-head transfer](scalar-dense-assembly-finite-head-transfer-61.md). This includes the entire original signed composition sum by continuation from the interior scalar domain.

Only these diagonal coefficients are needed. For example, define
\[
\mathfrak D_{N,K}
=\sum_{d,\beta:\,H(\beta)\le K}
\max_{\substack{S_0\subset\{0,\ldots,K-1\}\\|S_0|\le N}}
\left|[x^d u^{\beta_1}v^{\beta_2}p^{\beta_3}]o_{S_0}\right|.
\tag{23}
\]
The same scalar transfer proof gives
\[
\boxed{
\|[\mathscr P_N]_{H\le K}\|_{R_N}
\le R_N^{(N+2)K}(2K+1)^N\,\mathfrak D_{N,K}.
}
\tag{24}
\]
Here the equal original monomials in (21) are grouped before taking absolute values. Equations (16), (17), and (21) provide an explicit linked-Schur formula for the remaining quantity (23), with no off-diagonal operator norm required.

The partition count and the channel bound (10) do not by themselves control the character products in (17). A generic skew-character estimate can be factorially large. Likewise, a Gaussian norm estimate made before the signed boundary sum can restore an unwanted quadratic-rank loss. An improvement over the companion's finite quadratic envelope must exploit the relation between the Frobenius shape and its linked skew shape, or retain the cancellation among them after the physical substitution. No such sharper all-source bound or quadratic scalar-capture theorem is claimed here. The [window-upper argument](scalar-full-source-window-upper-62.md) uses the companion envelope to bound the actual four-charge window from above without needing scalar capture; a matching lower bound remains separate.

## Bounded algebraic check

The new [exact diagnostic](scalar-gaussian-boundary-62.py) compares the Frobenius formula with the original unilateral-shift commutator for every occupation subset of \(\{0,1,2,3\}\) through degree four. It also checks (19) against the complete multi-mode commutator sum in those cases. All 128 comparisons pass. No artificial upper shift boundary is used.

For the previously identified signed occupation \(S_0=\{0,2,3,4\}\), the new linked-tableau formula gives
\[
[h_1^5]\langle S_0|\mathcal F_h|S_0\rangle
=\frac1{5!}\sum_{\lambda\vdash5}
\varepsilon(S_0,\lambda)f^\lambda f^{\mu/\eta}
=-\frac{151}{120}.
\tag{25}
\]
This verifies the sign and factorial conventions of the new expansion at a nontrivial example. The general result is the derivation above; the finite check supplies no asymptotic claim.
