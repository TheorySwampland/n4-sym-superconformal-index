# Complementary board folding and bilinear fusion

Date: 2026-10-22. A signed strand reversal identifies the transpose of an entire conic board with a board whose spectral ratios are inverted and whose colour parities are complemented. This identity includes the repeated vacuum and gives an exact substitution for the second scalar trace in the physical pairing. The original colour activities, hook metric, cutoff factors, and common bath remain present. Complete column projectors also admit dual induced-norm estimates and a rank-one trace-joining identity. No bound for the completed mixed-column physical pairing is proved. The deductions await independent review.

## Local transpose with parity complement

Let \(p\) specify the parity of every colour, including the vacuum colour \(0\), and let \(p^{\mathrm c}\) complement every parity. Use the local braided matrix from [Garbali–Gunna, Section 4.1 and Section 5.1](https://arxiv.org/html/2312.06138v2#S4.SS1). On two distinct colours its block is

\[
B_u(z)=\frac1{1-uz}
\begin{pmatrix}(1-u)z&1-z\\u(1-z)&1-u\end{pmatrix}.
\]

An equal-colour block is \(1\) for a bosonic colour and

\[
\rho_u(z)=\frac{z-u}{1-uz}
\]

for a fermionic colour. In particular, with \(T_i^p=\check R_i^p(0)\),

\[
\check R_i^p(z)
=\frac{(1-u)z}{1-uz}I
 +\frac{1-z}{1-uz}T_i^p,
\qquad (T_i^p-I)(T_i^p+uI)=0.
\tag{1}
\]

Fix a multiset of \(m\) colours. On its word basis let \(J_m\) reverse the strand positions, and let \(D_m\) multiply a word by \((-1)^{\operatorname{inv}(\text{word})}\). Use the paper's colour order, in which \(0\) is greatest, and put \(S_m=D_mJ_m\). If the multiplicities are \(n_a\), then

\[
S_m^{\mathsf T}=S_m^{-1},\qquad
S_m^2=(-1)^{\sum_{a<b}n_an_b}I.
\]

Thus \(S_m\) is a signed permutation, with induced norm one. Checking the distinct-colour block and the two equal-colour scalars gives

\[
S_m(T_i^p)^{\mathsf T}S_m^{-1}
=(1-u)I-T_{m-i}^{p^{\mathrm c}}.
\]

Substitution into (1) proves the complete local identity

\[
\boxed{
S_m\check R_i^p(z)^{\mathsf T}S_m^{-1}
=\rho_u(z)\check R_{m-i}^{p^{\mathrm c}}(z^{-1}).
}
\tag{2}
\]

All transposes are bilinear and fix the parameters. The parity complement is essential for repeated vacuum colours: the original vacuum scalar \(1\) equals \(\rho_u(z)\rho_u(z^{-1})\). A same-model identity would miss this factor.

On the distinct-colour block, \(B_u(u)=P_2^+\), while the complete right side of (2) has the finite value \(P_2^-\) at \(z=u\). The scalar zero and reciprocal matrix pole must be retained together.

## Complete projected board

Write an entire \(2r\)-strand board as the ordered product

\[
Z^p=\check R_{i_M}^p(z_M)\cdots\check R_{i_1}^p(z_1),
\qquad M=r^2.
\]

Define its complementary board by reversing the factor order, reflecting the strand indices, and inverting every spectral ratio:

\[
Z^{\mathrm{dual}}
=\check R_{2r-i_1}^{p^{\mathrm c}}(z_1^{-1})\cdots
 \check R_{2r-i_M}^{p^{\mathrm c}}(z_M^{-1}),
\qquad
\mathcal R(x;y)=\prod_{i,j=1}^r\rho_u(x_i/y_j).
\]

Equation (2) gives, as a rational identity before any content specialization,

\[
S_{2r}(Z^p)^{\mathsf T}S_{2r}^{-1}
=\mathcal R(x;y)Z^{\mathrm{dual}}.
\tag{3}
\]

Let \(V_L\alpha=0^r\otimes\alpha\), \(V_R\alpha=\alpha\otimes0^r\), and define

\[
W=V_L^{\mathsf T}Z^pV_L,
\qquad
W^{\mathrm{dual},R}=V_R^{\mathsf T}Z^{\mathrm{dual}}V_R.
\]

Since the appended vacuum is greatest, \(S_{2r}V_L=V_RS_r\). Consequently the complete partial matrix element satisfies

\[
\boxed{
S_rW^{\mathsf T}S_r^{-1}
=\mathcal R(x;y)W^{\mathrm{dual},R}.
}
\tag{4}
\]

The right side has the vacuum on the right and the complemented vacuum parity. It is not identified with the original left-vacuum board or its operator inverse.

For the original colour activity matrix \(D\), the product \(D^{\otimes r}\) commutes with \(S_r\): the latter preserves every colour multiset. Taking the complete colour trace in (4) therefore proves

\[
\boxed{
\operatorname{Tr}(D^{\otimes r}W)
=\mathcal R(x;y)
 \operatorname{Tr}(D^{\otimes r}W^{\mathrm{dual},R}).
}
\tag{5}
\]

The \(D\) on the right retains the original activities and signs. It is not replaced by the usual supertrace activity assignment for the complemented parity model. Equation (5) also holds on any fixed occupation sector, including the distinct-colour sector used for \(p_1^r\).

## Substitution inside the physical pairing

Use the exact normalization in [the conic cutoff pairing](ward-native-conic-cutoff-pairing.md):

\[
\gamma=\frac{u-h}{(1-h)(1-u)},\qquad
\mathsf W_\lambda=c_\lambda c'_\lambda h^{-2n(\lambda')},
\qquad L^\sharp=\mathsf W^{-1}L^{\mathsf T}\mathsf W.
\]

At an active transition \(\nu\subseteq\lambda\) of degree \(r\), the two raw scalar boards carry the factor

\[
\gamma^{2r}\frac{\mathsf W_\lambda}{\mathsf W_\nu}
 d_{\lambda/\nu}^{\,2}.
\tag{6}
\]

Equation (5) can be substituted into the second scalar board before the prescribed row-first content evaluation. On the conic locus, its scalar is

\[
\mathcal R(x;hx)
=\prod_{i,j=1}^r\frac{x_i-uhx_j}{hx_j-ux_i},
\qquad
\mathcal R(\chi;h\chi)
=\prod_{s,t\in\lambda/\nu}
 \frac{\chi_s-uh\chi_t}{h\chi_t-u\chi_s}.
\tag{7}
\]

This factor remains grouped with the dual board and (6). Neither (7), the hook metric ratio, nor a raw board is assigned a separate coefficient norm. The rational identity (5) is applied first; its right side then follows exactly the same complete row-first evaluation as its left side. No exchange of row-first and column-first limits is used here.

The active cutoff insertion \(\prod_s f_N(\chi_s)\) remains on the first board and the weight \(q^{|\nu|}R_{N,\nu}\) remains on the common bath. These are scalar on the colour space and commute with the folding operation. This is an exact substitution into the actual partition-weighted pairing, not an identification of its two scalar traces with one matched colour-space contraction. In particular it does not reduce the squared physical source cost.

The complementary [joint column fusion](ward-native-joint-column-fusion.md) treats the ordered evaluation and actual joint compression. Its results are not assumed in proving (2)–(7).

## Dual complete projector bound

On a fixed set of \(k\) distinct colours, the complete Hecke projectors satisfy

\[
\boxed{P_k^-=S_k(P_k^+)^{\mathsf T}S_k^{-1}.}
\tag{8}
\]

This follows either from their explicit rank-one formulas in [the colour fusion note](ward-native-colour-fusion.md), or from the generator relation preceding (2). The same signed reversal conjugates simultaneous parabolic column projectors, with their strand order reflected.

Let \(\overline A\) denote the entrywise joint parameter coefficient-majorant matrix, and set

\[
a(U)=\frac{1+U}{1-U}.
\]

The completed projector estimates are

\[
\|\overline{P_k^-}\|_1\le a(U)^k,
\qquad
\|\overline{P_k^+}\|_\infty\le a(U)^k,
\qquad
\|\overline{(P_k^+)^{\mathsf T}}\|_1
=\|\overline{P_k^+}\|_\infty.
\tag{9}
\]

The last equality is also the safe direct-transpose option and does not require a complementary board. No common \(\ell^2\) metric is asserted.

The rank-one formulas additionally give dimension-free trace functionals. For a completed matrix \(X\) whose indicated coefficient norm is finite,

\[
\|\operatorname{Tr}(P_k^+X)\|
\le a(U)^k\|\overline X\|_\infty,
\qquad
\|\operatorname{Tr}(P_k^-X)\|
\le a(U)^k\|\overline X\|_1.
\tag{10}
\]

For example, \(P_k^+=\mathbf1 b^{\mathsf T}/[k]_u!\), and the coefficient-majorant \(\ell^1\) norm of \(b/[k]_u!\) is at most \(a(U)^k\), while \(\|\mathbf1\|_\infty=1\). Thus (10) contains no factor from the \(k!\)-dimensional permutation module.

## Rank-one joining and conditional matched pairing

Suppose an actual fused block has a rank-one projector \(P\) and two complete boards satisfy

\[
W_A=W_AP,\qquad W_B=W_BP.
\]

Writing \(P=v\ell^{\mathsf T}\) with \(\ell^{\mathsf T}v=1\) proves the exact rational identity

\[
\boxed{\operatorname{Tr}(W_A)\operatorname{Tr}(W_B)
=\operatorname{Tr}(W_AW_B).}
\tag{11}
\]

For \(P=P_k^+\), attach any required common scalar normalization \(c\) before taking a norm and set \(X=cW_AW_B\). If this completed product has finite coefficient-majorant norm, then \(XP=X\) and (10) gives

\[
\|c\operatorname{Tr}(W_A)\operatorname{Tr}(W_B)\|
\le a(U)^k\|\overline X\|_\infty.
\tag{12}
\]

Only one projector functional is charged on the complete product. This does not assert a finite coefficient norm for a raw column board: canonical and hook factors may cancel apparent interior poles only after completion. Equation (11) is restricted to a verified rank-one fused block; it does not join independent mixed-column allocation sums.

There is a separate conditional matched-contraction lemma. For \(x\in\ell^1\), \(y\in\ell^\infty\), define the bilinear form

\[
\mathcal B(x,y)=y^{\mathsf T}S_k^{-1}x.
\]

By (8),

\[
\mathcal B(P_k^-x,P_k^+y)
=\mathcal B(P_k^-x,y)
=\mathcal B(x,P_k^+y).
\]

Therefore its joint coefficient norm obeys

\[
\|\mathcal B(P_k^-x,P_k^+y)\|
\le a(U)^k\|\overline x\|_1\|\overline y\|_\infty.
\tag{13}
\]

Tensor products of disjoint completed columns have the same bound with \(k\) replaced by their total degree. Common endpoint-scalar weights can remain in the direct-sum pairing without being charged twice. This statement applies only when the joint construction actually produces the displayed matched bilinear form. The two physical scalar traces in general remain a product, as in (6).

Equations (5), (11), and (13) provide exact folding and complete-block identities. A uniform bound for the normalized mixed-column product, with the finite cutoff and common bath retained, remains open.
