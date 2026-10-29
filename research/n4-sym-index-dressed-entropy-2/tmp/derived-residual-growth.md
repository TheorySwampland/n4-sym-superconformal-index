# Sharp scalar poles and an exactly cancelling derived tower

Date: 2026-10-28. Fourteenth analytic batch, baseline 937bbcf. Status: new actual-cokernel construction, awaiting independent review. The unit entry, specified problem, and fourteenth coordination were read in full. The Markdown style skill is applied. No parameter scan, unchanged-proof review, report edit, or commit was performed.

The complete one-operator cokernel has classes at every fixed target \((A,B,C,0)\), with \(A\ge0\) and \(B,C>0\), whose canonical ordered-spectral images require a scalar clearing polynomial of degree \(\Theta(N^4)\). This includes both requested targets. The bound is not a nonphysical representation example: the classes use the original constant scalars and their original pair-fermion, survive the full original differential, and lie in the actual derived carrier.

There is also an exact cancellation. The pole-extremal construction produces a complete even free module and an odd free module with identical four-charge character. Their total signed Euler array is identically zero, including their entire scalar dressing and every rank. Thus scalar pole degree cannot be turned into a signed growth estimate before this parity cancellation is retained.

The obstruction concerns polynomial clearing of the canonical localized map on the complete cokernel, including its reflected channel. It does not prove a necessary denominator for every torsion-only comparison, every different map, or an Euler-equivalent quotient after cancellation. The full retained signed coefficient rate remains unknown.

## Actual module and original completion

Use the full principal-section coefficient dg algebra \(\mathscr B_N\) and its original differential \(Q\), as in [one Gauss-law correction](../work/gauss-law-correction-entropy.md), equations (1)–(9). Put
\[
R_N=\mathbb C[P_2(\Phi),\ldots,P_N(\Phi)],
\qquad
A_\Phi=[\Phi,-],
\qquad
\mathscr C_N=\mathscr B_N/A_\Phi\mathscr B_N.
\tag{1}
\]
The quotient in (1) is a module cokernel, not a quotient algebra. Products used below are formed in \(\mathscr B_N\) and then projected to \(\mathscr C_N\). Multiplication by a closed original invariant descends because it commutes with the derivation \(A_\Phi\).

The complete coefficient carrier is
\[
\mathcal A_N=x^{-1}\operatorname{sch}H_Q(\mathscr C_N).
\tag{2}
\]
The inherited exact identity \(\mathcal I_N=\mathcal E_N^{(1)}+\mathcal A_N\) has a complete zero-pressure error \(\mathcal E_N^{(1)}\), at every original local target and every fixed Gaussian strength. This is why the full cokernel is relevant to the current research. No identification of its individual classes with original gauge-invariant BPS operators is asserted.

Let \(Y=\phi^2(0)\), \(Z=\phi^3(0)\), and let \(\Psi\) be the nonzero constant multiple of the pair-fermion \(\psi_3(0)\) normalized so that
\[
QY=QZ=Q\Phi=0,
\qquad
Q\Psi=A_\Phi Y.
\tag{3}
\]
These are the original constant-mode transformations; see [the classical transformation, equation (2.2)](https://arxiv.org/html/2610.20340v1#S2.SS1). The remaining source, both derivative towers, and every other \(Q\)-term remain in \(\mathscr B_N\). They are not truncated to define the ambient cohomology.

The physical source weights are \(Y:u\), \(Z:v\), and \(\Psi:xu\). In particular the odd source has one additional first-scalar charge and the same second-scalar charge as \(Y\).

## Companion orientation and scalar weight

Write
\[
P(T)=T^N+c_2T^{N-2}+\cdots+c_N
\]
and use the companion section with subdiagonal entries one and last column
\[
(-c_N,-c_{N-1},\ldots,-c_2,0)^{\mathsf T}.
\tag{4}
\]
All other entries vanish. Under scalar dilation by \(r\), compensate by conjugation with
\[
g_r=\operatorname{diag}
\left(r^{(N-1)/2},r^{(N-3)/2},\ldots,r^{-(N-1)/2}\right).
\tag{5}
\]
The subdiagonal entries of \(r g_r\Phi g_r^{-1}\) remain one, and \(c_j\) acquires weight \(r^j\). Thus (5) is the original compensated scalar grading on this section.

Set
\[
y=Y_{N1},\qquad \psi=\Psi_{N1}.
\]
Their full four-charge weights are
\[
\boxed{
y:u\,x^{-(N-1)},\qquad
\psi:u\,x^{1-(N-1)}.}
\tag{6}
\]
The negative scalar weight is permitted in the derived module completion. At a fixed original transverse degree \(D\), the scalar depth is bounded below by \(-(N-1)D\), as in the inherited finite-completion theorem. Scalar-base powers can compensate that depth without making an individual charge piece infinite.

## Canonical ordered-spectral map

Pass to the ordered scalar cover
\[
S_N=\mathbb C[\lambda_1,\ldots,\lambda_N]/(\lambda_1+\cdots+\lambda_N),
\qquad
\Delta(\lambda)=\prod_{i<j}(\lambda_i-\lambda_j).
\tag{7}
\]
On \(\Delta\ne0\), let \(V\) diagonalize (4), with column \(i\) the eigenvector for \(\lambda_i\) whose last entry is one. Its row \(k\) is a monic polynomial of degree \(N-k\) in \(\lambda_i\). Hence
\[
V_{Ni}=1,\qquad
(V^{-1})_{i1}=\frac1{P'(\lambda_i)}.
\tag{8}
\]
For the second identity, use
\[
\sum_i\frac{\lambda_i^j}{P'(\lambda_i)}
=
\begin{cases}
0,&0\le j<N-1,\\
1,&j=N-1.
\end{cases}
\]
These are the leading-coefficient identities in Lagrange interpolation. Replacing powers by the monic row polynomials of \(V\) gives (8).

Specialize every matter matrix to commuting diagonal data in this eigenbasis. Use traceless diagonal entries \(y_i,z_i,\eta_i\) for \(Y,Z,\Psi\), respectively, with the \(\eta_i\) odd. Equations (8) give
\[
\boxed{
y\longmapsto F=\sum_i\frac{y_i}{P'(\lambda_i)},
\qquad
\psi\longmapsto G=\sum_i\frac{\eta_i}{P'(\lambda_i)}.}
\tag{9}
\]

This evaluation annihilates \(A_\Phi b\) for every \(b\in\mathscr B_N\), because the infinitesimal conjugation vector field vanishes on the commuting data. It therefore factors through the actual module cokernel (1). All brackets in the original differential vanish on the complete abelian target, so its differential is zero. We obtain a charge-preserving \(Q\)-map
\[
\mathscr C_N\otimes_{R_N}S_N[\Delta^{-1}]
\longrightarrow
\mathscr P_{\mathrm{ab}}[\Delta^{-1}],
\tag{10}
\]
where \(\mathscr P_{\mathrm{ab}}\) retains every abelian source and derivative generator. In particular, a closed class with nonzero value under (10) cannot be \(Q\)-exact in the original complete cokernel.

## A complete opposite-parity pair

For every \(N\ge3\) and integer \(d\ge1\), define classes by taking the following products before the cokernel quotient:
\[
e_d=P_3(\Phi)y^d,
\qquad
o_d=P_2(\Phi)\psi y^{d-1}.
\tag{11}
\]
The first is even and \(Q\)-closed. The second is odd, and
\[
Qo_d
=P_2(\Phi)(A_\Phi y)y^{d-1}
=\frac1d P_2(\Phi)A_\Phi(y^d).
\tag{12}
\]
Since \(P_2(\Phi)\) is invariant, the last expression belongs to \(A_\Phi\mathscr B_N\). Thus \(o_d\) is closed in the actual cokernel. This calculation does not multiply two abstract cokernel classes.

Their original weights agree exactly:
\[
\boxed{\operatorname{wt}(e_d)=\operatorname{wt}(o_d)
=x^{3-(N-1)d}u^d.}
\tag{13}
\]
Their images under (10) are
\[
P_3(\lambda)F^d,\qquad P_2(\lambda)GF^{d-1}.
\tag{14}
\]
Both are nonzero for \(N\ge3\). The odd assertion means that at least one coefficient of the independent odd diagonal generators is nonzero.

Let
\[
R_N'=R_N[P_2(Z),P_3(Z)].
\]
This is a polynomial algebra: the two added \(Z\)-Casimirs are algebraically independent of the \(\Phi\)-Casimirs for \(N\ge3\). Its action descends to cokernel cohomology because all its generators are closed original invariants.

Each of \(e_d,o_d\) freely generates an \(R_N'\)-module in \(H_Q(\mathscr C_N)\). Indeed, a polynomial relation would map under (10) to that polynomial times one of the nonzero expressions (14). The bosonic diagonal ring is a domain, and its exterior algebra is free over that domain; the polynomial must therefore vanish. Different \(d\) have different \(u\)-degree, and parity separates the two generators at the same \(d\). Consequently
\[
\mathsf F_N=
\bigoplus_{d\ge1}\left(R_N'e_d\oplus R_N'o_d\right)
\subset H_Q(\mathscr C_N)
\tag{15}
\]
is an actual graded submodule, with both parity summands retained.

The entire characters of its two parity parts are equal:
\[
\operatorname{ch}\mathsf F_N^{\mathrm{even}}
=\operatorname{ch}\mathsf F_N^{\mathrm{odd}}
=
\frac{\displaystyle\sum_{d\ge1}x^{3-(N-1)d}u^d}
{D_N(x)(1-v^2)(1-v^3)},
\quad
D_N(x)=\prod_{j=2}^N(1-x^j).
\tag{16}
\]
The series is read at fixed original transverse degree, so each original charge piece is finite. It follows exactly, coefficient by coefficient, that
\[
\boxed{
\operatorname{sch}\mathsf F_N=0,\qquad
\operatorname{sch}(x^{-1}\mathsf F_N)=0.}
\tag{17}
\]
Its local and full Gaussian added-one pressures are therefore zero at every target. The quotient by this entire paired submodule preserves the complete cokernel Euler array exactly. No splitting of the rest of cohomology, parity purity of its complement, or entropy conclusion for that complement follows. This is an explicit pole-extremal construction in the reflected cokernel channel; it is not a first general parity-pairing construction. The separate original collision-ideal machinery is recorded in [collision-parity-module.md](../work/collision-parity-module.md).

## Exact pole order on every collision divisor

At a generic point of the divisor \(\lambda_i=\lambda_j\), every other eigenvalue is distinct. Put \(h=\lambda_i-\lambda_j\), and let
\[
H=\prod_{k\ne i,j}(\lambda_j-\lambda_k)
\]
at \(h=0\). Then \(H\ne0\), and (9) gives
\[
F=\frac{y_i-y_j}{hH}+O(1),
\qquad
G=\frac{\eta_i-\eta_j}{hH}+O(1).
\tag{18}
\]
Thus \(F^d\) and \(GF^{d-1}\) have exact pole order \(d\), not merely an upper bound. The leading odd coefficient is
\[
\frac{(\eta_i-\eta_j)(y_i-y_j)^{d-1}}{H^d},
\]
which is nonzero in the diagonal exterior algebra.

For \(N\ge3\), neither \(P_2(\lambda)\) nor \(P_3(\lambda)\) vanishes identically on any root-collision divisor. The trace-free triple \((a,a,-2a)\) with all remaining entries zero already shows nonvanishing on its chosen collision for \(a\ne0\); a generic small perturbation of the other entries separates the remaining eigenvalues while preserving that collision. Permuting indices covers every pair. The \(Z\)-Casimirs are independent of the \(\lambda\) variables.

It follows that each expression in (14), and every nonzero monomial dressing by \(P_2(\Phi),P_3(\Phi),P_2(Z),P_3(Z)\), retains exact pole order \(d\) on every generic collision divisor. If a scalar polynomial \(a(\lambda)\in S_N\) clears either such expression into the polynomial diagonal target, then
\[
(\lambda_i-\lambda_j)^d\mid a(\lambda)
\quad\text{for every }i<j.
\]
These distinct linear factors are prime in the trace-zero polynomial ring for \(N\ge3\). Therefore
\[
\boxed{
\Delta(\lambda)^d\mid a(\lambda),\qquad
\deg a\ge d\,\frac{N(N-1)}2.}
\tag{19}
\]
Conversely, \(\Delta F\) and \(\Delta G\) are polynomial, so \(\Delta^d\) clears both expressions. The degree in (19) is exact for this canonical comparison. If the clearing polynomial is required to be symmetric, its collision valuations are even, and the least allowed discriminant power is \((\Delta^2)^{\lceil d/2\rceil}\).

## Classes inside the requested quadratic windows

Fix \(A\ge0\), \(B,C>0\). For each sufficiently large integer \(N\), choose integers
\[
\ell_N=AN^2+O(1),\qquad
d_N=BN^2+O(1),\qquad
c_N=CN^2+O(1).
\]
Set
\[
k_N=\ell_N+(N-1)d_N-2.
\tag{20}
\]
Every sufficiently large integer is a nonnegative combination of two and three. Choose scalar monomials
\[
M_\Phi=P_2(\Phi)^{a_N}P_3(\Phi)^{b_N},
\qquad 2a_N+3b_N=k_N,
\]
\[
M_Z=P_2(Z)^{r_N}P_3(Z)^{s_N},
\qquad 2r_N+3s_N=c_N.
\tag{21}
\]
For instance \(b_N,s_N\in\{0,1\}\) can fix the parity and the remaining exponents are nonnegative. This works through every sufficiently large integer rank, without a rank subsequence.

The two shifted cokernel classes
\[
x^{-1}M_\Phi M_Ze_{d_N},
\qquad
x^{-1}M_\Phi M_Zo_{d_N}
\tag{22}
\]
are nonzero, have opposite parity, and lie at exactly the same original charge
\[
\boxed{(\ell_N,d_N,c_N,0)
=N^2(A,B,C,0)+O(1).}
\tag{23}
\]
Their scalar monomials do not vanish generically on any pair-collision divisor. Hence (19) still applies:
\[
\boxed{
\deg a_N^{\mathrm{clear}}
\ge d_N\,\frac{N(N-1)}2
=\frac B2N^4+O(N^3).}
\tag{24}
\]

In particular this construction reaches
\[
(A,B,C)=
\left(1,\frac{544}{3375},\frac{544}{3375}\right)
\quad\text{and}\quad
(5,3,3).
\]
The large scalar-base degree \(k_N=\Theta(N^3)\) in (21) is offset by the genuine compensated degree of \(y^{d_N}\). It is compatible with the finite original-charge completion of the derived cokernel. It would be incorrect to reinterpret (22) as an original polynomial BPS word of that scalar-base degree: (22) belongs to the higher Gauss-law carrier (2).

## Consequence for a uniform conductor strategy

A finite reflection-group descent calculation on an ordinary polynomial Cartan algebra can have a scalar conductor independent of matter degree. It does not apply directly to (10). The actual complete cokernel contains the pole towers (22), already at the specified interior quadratic charge densities, and any polynomial scalar clearing of their canonical images incurs (24).

The old representative allowance \(\mathcal R_\lambda^{-D}\) is therefore not merely an artifact for the complete cokernel on a fully split chart: on the two-scalar tower it is sharp, with \(\mathcal R_\lambda=\Delta\). At an interior target with additional scalar dressing, the required order is still proportional to \(N^2\). A fixed-degree conductor for the canonical full carrier cannot replace it.

This statement is deliberately narrower than a universal impossibility claim. The classes have nonzero generic spectral images, so they occur in the reflected or torsion-free channel; they do not establish a lower pole order for the canonical torsion submodule alone. A different comparison map might treat a smaller subquotient. More importantly, the whole pole-extremal paired family (15) has the exactly vanishing Euler character (17). It can be removed before any polynomial clearing without changing the original signed carrier.

The new result therefore identifies both an actual obstruction and its required signed treatment: a successful growth estimate must retain or exploit the parity pairing before paying a worst-case scalar denominator. The remaining quotient, with all other reflected classes, torsion, and gluing terms present, is not estimated here. No original-window lower bound, improved complete upper cap, new equality region, or counterexample follows.

## Source boundary

* [One Gauss-law correction](../work/gauss-law-correction-entropy.md), equations (1)–(16), supplies the actual principal coefficient algebra, module cokernel, finite completion, and zero-error relation to the original index.
* [Gauss-law endpoint duality](../work/gauss-law-degree-localization.md) distinguishes the canonical torsion and reflected channels. Its endpoint formulas are not rerun.
* [Macroscopic block descent](../work/macroscopic-block-descent.md), equations (38)–(44), records the previous degree-dependent clearing allowance and its limitation. The present construction proves necessity only for the specified canonical complete-cokernel images, not its torsion-only map.
* [The original classical transformations](https://arxiv.org/html/2610.20340v1#S2.SS1) supply (3), after a harmless nonzero normalization of the pair-fermion. Companion interpolation, the free parity tower, the exact divisor orders, and the all-rank target dressing are derived above.
