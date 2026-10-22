# Finite-rank central contour defect

Date: 2026-10-22. After the complete captured-family resummation, the remaining common-circle difference has a finite-rank moment representation. Completing the adjacent angular cuts first makes the difference a closed contour around the inverse-positive pole pool. Its moment rank is at most that pool's total pole degree, independently of the number of central auxiliary slots absorbed into the signed core.

This is an exact contour and determinant interface. It does not estimate the physical Fourier contraction, discard the affine trace scalar, or bound individual confluent residues. Those analytic inputs are separate. The new deduction awaits independent review.

The full-family identity is [central defect resummation](double-scalar-central-defect-resummation.md). The original two-layer incidence is [base central inverse](double-scalar-base-central-inverse.md), and the completed auxiliary paths are [nonterminal joint contour](double-scalar-nonterminal-joint-contour.md).

## Completed central path

Use the equal-modulus setting

$$
|t|=|u|=e^\delta,\qquad
b=C_{-\delta/2},\quad p=C_{\delta-\epsilon},\qquad
0<\epsilon<\delta/2.
\tag{1}
$$

Let \(X=(x_1,\ldots,x_m)\) remain on the complete positive cloud around the original-root nodes \(tv_i,uv_i\). Take its logarithmic radial width smaller than a fixed fraction of \(\min(\delta,\delta-\epsilon)\). Its inverse providers lie between \(b\) and \(p\); its forward providers lie above \(p\).

The original roots remain on their original central paths and retain their original Fourier marks. The cloud \(\rho\) is anchored only to those original roots. It is not enlarged by declaring newly absorbed central auxiliary slots to be additional anchors.

Fix a central angular interval with endpoints \(a_-,a_+\), wider than the original-root and inverse-\(X\) clouds by a fixed angular margin. Choose common reference endpoints on these two rays. For \(h=b,p\), let

$$
\widehat\gamma_h
=\gamma_h+c_{-,h}-c_{+,h},
\tag{2}
$$

where \(\gamma_h\) is the central arc at level \(h\), and the \(c_{\pm,h}\) run from the common reference endpoints to its endpoints. Thus both completed paths have the same boundary. Their difference is the positively oriented closed central slab boundary:

$$
\widehat\gamma_p-\widehat\gamma_b=\partial\mathcal S.
\tag{3}
$$

Equation (3) must be obtained from the actual adjacent angular currents and their matching connectors. Two bare open arcs do not have this property. Their difference would leave endpoint integrals, which need not have finite moment rank.

The broad \(q_i\) and \(R\) circles in the resummation satisfy

$$
|q_i|\max(|t|,|u|)<|b|,\qquad
|R|\max(|t|,|u|)<|b|.
\tag{4}
$$

Consequently neither orientation of their scalar images lies in this slab. The physical nonzero nome layers stay outside it by the original fixed-temperature guards. On the central phase chart, original-root and central-to-central scalar poles have the wrong phase. The only light poles in (3) are therefore

$$
\mathcal P_X=\{x_a/t,x_a/u:1\le a\le m\},
\tag{5}
$$

with their actual net multiplicities after numerator cancellation.

There is also a fixed-contour interpretation of the old positive primitive during the moment operation. The forward images of an unmarked \(b\)-roof have level \(\delta/2\), below the narrow positive cloud. Those of an unmarked \(p\)-roof have level \(2\delta-\epsilon\), above it. The images of the common endpoint connectors have angles outside that cloud. Thus the same fixed \(\rho\) continues to enclose exactly the original marked-root forward pool while both unmarked moment contours are present.

## Moment rank

Work first at a fixed realization of the original auxiliary fields. Let the common one-variable weight \(w(z;X)\) contain the full physical analytic source and the actual light denominators. Let \(a_i(z),b_j(z)\) be the two holomorphic moment alphabets. In particular, the following argument applies to the two exponential alphabets in the physical signed-core determinant. Define the unmarked moment matrix

$$
\mathsf M_\gamma(0)_{ij}
=\int_\gamma a_i(z)b_j(z)w(z;X)\,dz.
\tag{6}
$$

The integration measure may include its inherited normalization in \(w\). Put

$$
\mathsf E_X
=\mathsf M_{\widehat\gamma_p}(0)
-\mathsf M_{\widehat\gamma_b}(0).
\tag{7}
$$

Let the distinct poles in (5) be \(\zeta_e\), with net orders \(d_e\), and write their principal parts as

$$
w(z;X)=\sum_{h=1}^{d_e}c_{e,h}(z-\zeta_e)^{-h}+O(1).
\tag{8}
$$

The residue theorem gives an exact factorization

$$
\boxed{\mathsf E_X=U C V^{\mathsf T},\qquad
\operatorname{rank}\mathsf E_X\le H_X:=\sum_e d_e\le2m.}
\tag{9}
$$

Here, with \(0\le r,s<d_e\),

$$
U_{i,(e,r)}=\frac{a_i^{(r)}(\zeta_e)}{r!},\qquad
V_{j,(e,s)}=\frac{b_j^{(s)}(\zeta_e)}{s!},\qquad
C_{(e,r),(e,s)}=
\begin{cases}
2\pi i\,c_{e,r+s+1},&r+s<d_e,\\
0,&r+s\ge d_e,
\end{cases}
\tag{10}
$$

and the other blocks of \(C\) vanish. If the measure in (6) contains \(1/(2\pi i)\), remove the corresponding factor from \(C\). Formula (10) is simply the product-rule coefficient of \((z-\zeta_e)^{-1}\).

At coincident providers, (9) counts the complete pole degree and retains the grouped contour. It introduces no inverse distance between distinct poles. The entries in (10) are an algebraic representation, not a proposed separate norm for source derivatives. The original field expectation and collective insertion may be applied afterward to this same pointwise identity.

## Original Fourier-marked subset

Let \(n=r+h\) central coordinates be represented by one determinant: \(r\) original Fourier-marked coordinates and \(h\) unmarked auxiliaries. Write

$$
\mathsf A(\lambda)_{ij}
=\int_{\gamma_{\rm original}}
a_i(z)b_j(z)e^{-i\lambda z}w(z;X)\,dz,
\qquad
\mathsf B=\mathsf M_{\widehat\gamma_b}(0).
\tag{11}
$$

The generalized Andreief identity with the original Weyl factors gives

$$
\frac1{r!h!}
\int_{\gamma_{\rm original}^{\,r}\times\gamma^{\,h}}
\det[a_i(z_j)]\det[b_i(z_j)]
\prod_{j\le r}e^{-i\lambda z_j}
\prod_j w(z_j;X)\,dz_j

=[u^h]\det\bigl(\mathsf A(\lambda)+u\mathsf M_\gamma(0)\bigr).
\tag{12}
$$

Only the original \(r\) coordinates receive the Fourier character. The unmarked contour difference therefore acts by

$$
\boxed{
[u^h]\left\{
\det\bigl(\mathsf A(\lambda)+u\mathsf B+u\mathsf E_X\bigr)
-\det\bigl(\mathsf A(\lambda)+u\mathsf B\bigr)
\right\}.
}
\tag{13}
$$

Other central contour populations may be tracked by additional coefficient variables in the same determinant. The rank bound in (9) is unchanged when those common matrices are included in the base matrix.

For \(\mathsf T=\mathsf A(\lambda)+u\mathsf B\), ordinary determinant multilinearity gives, without assuming \(\mathsf T\) invertible,

$$
\det(\mathsf T+u\mathsf E_X)-\det\mathsf T
=
\sum_{k=1}^{\min(H_X,n)}u^k
\sum_{\substack{S,J\subseteq\{1,\ldots,n\}\\|S|=|J|=k}}
(-1)^{\sum S+\sum J}
\det(\mathsf E_X)_{S,J}
\det\mathsf T_{S^c,J^c}.
\tag{14}
$$

After extracting \(u^h\), only \(k\le h\) can contribute. Thus the defect removes at most \(H_X=O(m)\) rows from the enlarged signed central core, even when \(h\) is large. The remaining \(h-k\) unmarked coordinates stay in that core; no assertion \(h\le H_X\) is made. The minor count costs at most \(\exp[O(H_X\log(n+1))]\) combinatorially, before any analytic estimate.

## Retained physical scalar and scope

Equations (9), (13), and (14) retain the original physical source and original Fourier-marked subset. They do not impose zero total trace on the enlarged \(n\)-coordinate core. In particular, any rank-one affine Gaussian depending on the enlarged core trace remains part of the physical integral and must be included in its own auxiliary-field representation or Fourier contraction. It cannot be dropped because the original \(r\)-coordinate trace vanishes.

The finite-rank statement is pointwise in every unchanged external current and original-root endpoint parameter. It may therefore be combined with the complete resummation before taking a norm or estimating endpoint contributions. It relies on the actual completed slab (3), the provider guards (4), and the common physical moment weight. If an additional seed supplies a pole in that slab, its full pole degree must be added to \(H_X\).

The result isolates the contour defect in \(O(m)\) moment rows. A physical signed-core estimate for the remaining minors, including the correct enlarged-trace Gaussian and all original-source fields, is still required for a uniform bound.
