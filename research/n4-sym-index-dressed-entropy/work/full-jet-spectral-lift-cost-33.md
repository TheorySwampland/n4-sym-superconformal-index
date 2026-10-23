# Full derivative cost of a spectral rank lift

Block evaluation is compatible with the classical gauge and supercharge differential, including covariant derivatives. It is not the same operation as projecting generic rank-\(N\) fields into a spectral rank-\(M\) subspace. The latter operation needs corrections for the eliminated fields. A precise obstruction appears when all derivative letters are retained: any common scalar denominator clearing the projector jets through derivative order \(r\) has degree at least

\[
\boxed{(2r+1)M(N-M).}
\tag{1}
\]

For \(M/N\to\rho\in(0,1)\), this is already quadratic at fixed \(r\), and becomes superquadratic whenever \(r\to\infty\). Thus a common-denominator extension of a fixed-letter spectral construction cannot uniformly lift the full derivative complex into a fixed \(N^2\)-scale charge window. The proof is an explicit two-color collision calculation, not an appeal to signed cancellation.

This statement concerns scalar denominators on the labeled eigenvalue cover that clear all entries of all projector jets. It does not exclude pole cancellations after complete gauge-invariant operators are assembled, cancellations after summing over spectral subsets, an alternative connection or presentation, or an entropy-relevant lift on a restricted family of states.

## Evaluation and projection

Let \(N>M\ge2\). Embed traceless \(M\times M\) matrices into traceless \(N\times N\) matrices as \(A\mapsto A\oplus0\). For every matrix-valued field, ghost, and gauge connection, perform the same substitution and set the complementary and off-block entries to zero.

The classical transformations use matrix commutators, products, and covariant derivatives. For example, in the full BPS-letter convention of [Kim et al., equation (2.3)](https://arxiv.org/html/2606.27955v1#S2), one has \(Q_0\phi^m=Q_0\lambda_\alpha=0\), \(Q_0\psi_m\) a scalar commutator, \(Q_0f\) a scalar–fermion commutator, and \([Q_0,D_\alpha]\) an adjoint action of \(\lambda_\alpha\). The gauge BRST operations have the same naturality:
\(sA=Dc\), \(s\Phi=[c,\Phi]\), and \(sc=-c^2\), with convention-dependent signs.

Block evaluation commutes with all these operations because

\[
[A\oplus0,B\oplus0]=[A,B]\oplus0,
\qquad
D_N(\Phi\oplus0)=(D_M\Phi)\oplus0.
\tag{2}
\]

Thus there is a downward classical cochain map on invariant local operators. The derivative and gauge sectors do not obstruct this evaluation map.

The upward construction is different. For a rank-\(M\) projector \(P\) and generic rank-\(N\) matrices \(A,B\),

\[
P[A,B]P-[PAP,PBP]
=PA(1-P)BP-PB(1-P)AP.
\tag{3}
\]

The right side is generically nonzero. Consequently, replacing every lower-rank letter by \(P\Phi P\) does not preserve its supercharge transformation. For instance, the projected variation of a fermion whose variation is \([\phi^2,\phi^3]\) contains the two spectator terms in (3).

This distinction is already visible before any cohomology or Euler-character comparison. Evaluation removes the spectator fields from the input. Internal projection keeps them in the original theory, where they continue to enter the differential.

## Known fixed-letter construction

[De Mello Koch–Kim–Liu, Theorem 3.1 and equation (81)](https://arxiv.org/html/2610.21592v1#S3) constructs a BMN class from the rank-two \(O_{24}\) core at every \(N\ge3\). Corrected spectral letters cancel the spectator terms. Multiplication by

\[
\Delta_S^K,\qquad
\Delta_S=\prod_{i\in S,\;j\notin S}(\lambda_i-\lambda_j),
\qquad |S|=2,\quad K\ge13,
\tag{4}
\]

followed by summing over pairs yields a polynomial class. Its scalar charge cost is \(2K(N-2)\). The block detector returns a nonzero scalar multiple of \(O_{24}\); the source does not establish a tensor-product splitting of core and hair or a map on the full derivative tower.

The fixed exponent in (4) controls the finite list of letters appearing in that particular BMN operator. The following theorem explains why an exponent independent of derivative order cannot control a full spectral letter map.

## Common-denominator theorem

Work on the cover where the eigenvalues \(\lambda_1,\ldots,\lambda_N\) of one scalar \(X\) are labeled. Fix a subset \(S\) of size \(M\), and let \(P_S(X)\) be its spectral projector. Take one spacetime derivative \(D\); it may be either of the allowed BPS derivative directions.

Let \(d(\lambda)\) be a nonzero scalar polynomial, independent of the remaining matrix entries and their jets. Suppose that, for all allowed matrix jets, every entry of

\[
d(\lambda)D^kP_S,\qquad 0\le k\le r,
\tag{5}
\]

extends regularly across every divisor \(\lambda_i=\lambda_j\) with \(i\in S\), \(j\notin S\). Then

\[
\boxed{
\Delta_S^{\,2r+1}\mid d(\lambda),
\qquad
\deg_\lambda d\ge(2r+1)M(N-M).
}
\tag{6}
\]

Permutation symmetry within \(S\) and its complement is natural for a scalar clearing factor, but the divisibility conclusion does not need that symmetry. The polynomial is considered on the traceless eigenvalue hyperplane; its distinct cross-gap linear factors remain distinct prime divisors for \(N\ge3\).

### Two-color witness

Fix one cross pair \(i\in S,j\notin S\). All other eigenvalues can be held at generic distinct constants. In this two-color plane choose the scalar field along a coordinate \(t\) to be

\[
X(t)=
\begin{pmatrix}
0&1\\
\delta^2/4+t&0
\end{pmatrix},
\qquad A_t=0.
\tag{7}
\]

An irrelevant scalar multiple of the identity may be added to position the pair among the other eigenvalues. At \(t=0\) the pair has eigenvalues \(\lambda_i=\delta/2\), \(\lambda_j=-\delta/2\), so its cross gap is \(\delta\). Select the positive eigenvalue. The corresponding projector is

\[
P_+(t)
=\frac12I+\frac{X(t)}{\sqrt{\delta^2+4t}},
\qquad
(P_+(t))_{12}=(\delta^2+4t)^{-1/2}.
\tag{8}
\]

Since \(A_t=0\), the covariant derivative on this configuration is the ordinary derivative. Direct differentiation gives

\[
\boxed{
(D^rP_+)_{12}\big|_{t=0}
=(-1)^r\frac{(2r)!}{r!}\,
\delta^{-(2r+1)}.
}
\tag{9}
\]

All original matrix-jet data are polynomial:

\[
X(0)=
\begin{pmatrix}0&1\\ \delta^2/4&0\end{pmatrix},
\qquad
DX(0)=E_{21},
\qquad
D^kX(0)=0\quad(k\ge2).
\tag{10}
\]

Thus the pole in (9) is not imported through singular input fields or a singular gauge connection. A generic coefficient of \(d\) transverse to this divisor cannot cancel it unless \(d\) vanishes to order at least \(2r+1\).

The same construction is available at each cross pair, while the remaining eigenvalues are generic. Hence every cross-gap factor divides \(d\) to that order. Their coprimeness proves (6).

### Gauge-invariant branch witness

The pole is not confined to an untraced projector entry. Let \(Y=E_{21}\) in the two-color plane, with all its other entries zero, and define the traceless projected scalar

\[
Y_S=P_SYP_S-\frac{\operatorname{Tr}(P_SY)}{M}P_S.
\]

The branch observable \(\operatorname{Tr}(Y_S^2)\) is invariant under simultaneous conjugation of the original matrices, though it still carries the chosen spectral-subset label. On (7),

\[
\operatorname{Tr}(Y_S^2)
=\left(1-\frac1M\right)(P_+)_{12}^{\,2}
=\frac{1-1/M}{\delta^2+4t}.
\tag{11}
\]

Consequently its \(r\)-th derivative has a nonzero pole of order \(2r+2\). Gauge invariance of an individual selected-branch trace therefore does not by itself remove the growing poles. A sum over subsets, or a specially grouped complete operator, may still do so.

## Retaining the connection and curvature

For a scalar spectral projector, \(Q_0P_S=0\), but its covariant derivative is generally nonzero. Differentiating \([X,P_S]=0\) gives

\[
[X,DP_S]=-[DX,P_S].
\tag{12}
\]

On the cross-block subspace, solving (12) uses the inverse of \(\operatorname{ad}_X\), hence cross-gap denominators. Repeated derivatives generate the growth witnessed by (9).

The natural induced connection on the selected subbundle is \(\nabla_S=P_SD\). Its curvature is

\[
F_S=P_SFP_S+
P_S(DP_S)\wedge(DP_S)P_S.
\tag{13}
\]

This follows by applying \(\nabla_S^2\) to a section in the image of \(P_S\) and using \(P_S(DP_S)P_S=0\). The second term is forced by the varying projector. Projecting the original field strength as \(P_SFP_S\) alone therefore does not retain the derivative commutator algebra. Gauge and derivative corrections must be included together in any full-letter lift.

## Charge consequence

The denominator in (6) is homogeneous in the scalar \(X\) eigenvalues. Turning it into scalar dressing requires at least

\[
d_{\mathrm{hair}}\ge(2r+1)M(N-M)
\tag{14}
\]

units of that scalar charge for the stated common-denominator method.

If \(M/N\to\rho\in(0,1)\), then

\[
\frac{d_{\mathrm{hair}}}{N^2}
\ge (2r+1)\rho(1-\rho)+o(1)
\tag{15}
\]

for fixed \(r\). If \(r=r_N\to\infty\), the intensive cost diverges. In particular, a derivative order \(r_N\asymp N^2\), which is kinematically permitted in an \(O(N^2)\)-charge sector, forces a cost of order \(N^4\) for this universal clearing scheme.

For a fixed rank-two core, the bound is instead \((2r+1)2(N-2)\), explaining why a fixed BMN letter content can have merely linear scalar cost while an all-derivative extension cannot use the same rank-only exponent.

This does not prove that the entropy-carrying states require a large derivative on a single letter. A successful lower transport might select a restricted family with controlled jet order, or exploit collective cancellations before clearing denominators. The precise excluded step is a uniform polynomial spectral substitution for the entire derivative complex, using one scalar denominator with a cost bounded at the intensive \(N^2\) scale.
