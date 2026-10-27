# Exact-wall neutral-block matching

Batch 62. Baseline: `8d73475`.

An anchor-free neutral cluster has only one surviving internal Taylor degree. This fact gives an exact contraction identity for several such clusters: after their internal residues are taken, their complete mutual physical interaction is a sum over matchings. Each edge has an explicit elliptic covariance. It depends on at most 100 transverse color modes, independently of the number of eigenvalues in the clusters.

The identity keeps an arbitrary actual lifted kernel polynomial, including its Bernoulli marks and inherited representative shifts. It therefore applies to every original residue flag that factors through the indicated disjoint neutral clusters, with its original coefficient. It does not assert that every flag has such a factorization. Primitive flags, later collisions of the cluster centers, and anchor-pole sectors remain to be controlled.

## Physical cluster

Keep the complete complex wall pair \(W\), the group \(G\) of 200 torsion points, and the Cartan factor \(C^{N-1}/N!\) of [the signed original-period recursion](exact-wall-signed-period-recursion-60.md). In particular,

\[
 W(Rz)=W(z)=W(z^{-1}),\qquad
 R=p^{100},\qquad
 v(g)=\operatorname{ord}_{z=g}W(z),\qquad
 V_{gh}=v(g/h).
 \tag{1}
\]

Let \(A=1,\ldots,m\) be disjoint labelled clusters. Cluster \(A\) has sites \(g_{Ai}\in G\), occupation \(\nu_A\), size \(n_A\), and neutral divisor charge:

\[
 V\nu_A=0,\qquad
 z_{Ai}=s_Ag_{Ai}e^{t_{Ai}},\qquad
 t_{Ar_A}=0.
 \tag{2}
\]

Here \(s_A\) is its surviving center and \(r_A\) is its chosen internal root. Take the centers initially distinct modulo \(G\), so every cross-cluster factor is regular and nonzero near the internal origins. Also exclude the auxiliary anchor from these local neighborhoods. The anchor can be chosen off \(G\) as in [the off-orbit anchor analysis](exact-wall-off-orbit-anchor-62.md); all its seeded sectors still belong to the full recurrence.

For each cluster keep an actual closed internal residue cycle \(\gamma_A\), or a signed linear combination of such cycles with the inherited incidences. Write its complete internal product as

\[
 F_A(t_A)=a_A H_A(t_A)U_A(t_A),\qquad
 H_A=\prod_{i<j}(t_{Ai}-t_{Aj})^{v(g_{Ai}/g_{Aj})},
 \qquad U_A=1+O(t_A^2).
 \tag{3}
\]

The nonzero scalar \(a_A\) contains every local leading pair coefficient. The absence of the linear term in \(U_A\) follows from the exact neutral orbit product, as proved in [the principal-part projection](exact-wall-principal-part-projection-61.md). Neutrality and \(v(1)=2\) give \(\deg H_A=-n_A\). Its \((n_A-1)\)-variable residue therefore selects exactly one internal Taylor degree from any holomorphic insertion.

Define the complete marked linear functional and its coefficients by

\[
 \ell_{Ai}=\operatorname{Res}_{\gamma_A}
 \left[H_A(t_A)t_{Ai}\prod_{j\ne r_A}dt_{Aj}\right],
 \qquad \ell_{Ar_A}=0,
 \qquad
 L_A=\sum_{i\ne r_A}\ell_{Ai}\partial_{t_{Ai}}.
 \tag{4}
\]

Residues are normalized by the usual powers of \(2\pi i\). Then, for every holomorphic local insertion \(f\),

\[
 \boxed{
 \operatorname{Res}_{\gamma_A}
 \left[F_A(t_A)f(t_A)\prod_{j\ne r_A}dt_{Aj}\right]
 =a_A(L_Af)(0).
 }
 \tag{5}
\]

This retains all high-order internal pole residues. It is not a simple-pole approximation. In particular, every physical derivative jet inside the neutral cluster has dropped out before the next calculation.

## Exact cross-cluster screening

For a neutral occupation, the complete orbit product is a nonzero constant:

\[
 S_{\nu_A}(z)=\prod_{g\in G}W(z/g)^{\nu_{A,g}}
 =K_A.
 \tag{6}
\]

Use inversion symmetry when exchanging the order of the two blocks. The cross-cluster product and its normalization are

\[
 F_{AB}(t_A,t_B)=
 \prod_{i\in A,j\in B}
 W\!\left((s_A/s_B)(g_{Ai}/g_{Bj})e^{t_{Ai}-t_{Bj}}\right),
 \qquad
 U_{AB}=\frac{F_{AB}}{K_A^{n_B}}.
 \tag{7}
\]

The denominator also equals \(K_B^{n_A}\). More strongly, applying (6) separately to every point in the other cluster gives the exact identities

\[
 \boxed{
 U_{AB}(t_A,0)=1,
 \qquad U_{AB}(0,t_B)=1.
 }
 \tag{8}
\]

Thus every nonconstant cross-cluster Taylor term uses at least one internal variable from each of its two clusters. This keeps all transverse interactions; it does not replace them by their collapsed value.

Let \(D=z\partial_z\). The only cross term that can survive one derivative per cluster is

\[
 M_{AB,ij}=
 -D^2\log W\!\left((s_A/s_B)(g_{Ai}/g_{Bj})\right),
 \qquad
 \mathcal B_{AB}(s_A/s_B)
 =\sum_{i,j}\ell_{Ai}\ell_{Bj}M_{AB,ij}.
 \tag{9}
\]

The logarithmic derivatives in (9) are single-valued meromorphic functions; no branch of a global logarithm is required. Their sign follows from the local argument \(t_{Ai}-t_{Bj}\). Because (8) kills both first derivatives, the mixed derivative of \(U_{AB}\) equals the mixed derivative of its logarithm.

## Complete matching identity

Let \(Q(t_1,\ldots,t_m;s)\) be any holomorphic insertion at these internal origins. It may be the actual lifted kernel polynomial of a terminal flag, with all integer representative shifts and all Bernoulli corrections kept. Denote a matching on \(\{1,\ldots,m\}\) by \(\mathfrak m\), and its unmatched vertex set by \(U(\mathfrak m)\). Equations (5) and (8) imply

\[
 \boxed{
 \begin{aligned}
 &\operatorname{Res}_{\prod_A\gamma_A}
 \left[
 Q\prod_AF_A\prod_{A<B}F_{AB}
 \prod_A\prod_{i\ne r_A}dt_{Ai}
 \right]\\
 &\quad=
 \left(\prod_Aa_A\right)
 \left(\prod_{A<B}K_A^{n_B}\right)
 \sum_{\mathfrak m}
 \left(\prod_{\{A,B\}\in\mathfrak m}\mathcal B_{AB}\right)
 \left[
 \left(\prod_{A\in U(\mathfrak m)}L_A\right)Q
 \right]_{t=0}.
 \end{aligned}
 }
 \tag{10}
\]

To prove (10), apply exactly one \(L_A\) to each cluster. A derivative striking a cross factor must be accompanied by a derivative from the other endpoint, by (8). No cluster has a second derivative available. Thus cross factors can only form disjoint pairs, and all unmatched derivatives strike \(Q\). A cross factor differentiated at two endpoints contributes precisely (9). There are no larger connected cross graphs and no omitted higher Taylor terms.

For example, the three-cluster contraction is proportional to

\[
 (L_1L_2L_3Q)(0)
 +\mathcal B_{12}(L_3Q)(0)
 +\mathcal B_{13}(L_2Q)(0)
 +\mathcal B_{23}(L_1Q)(0).
 \tag{11}
\]

The original Cartan factor multiplies the entire identity without change. Other surviving physical factors, if present, must remain inside the holomorphic insertion \(Q\); they are not discarded. In particular a macroscopic nonneutral residual population can supply extra derivatives through that insertion.

For an actual family of flags, use its own \(Q_\gamma\) and internal cycles on the two sides of (10), then sum with its inherited coefficients. This is an exact reduction of those flags. It does not replace flag-dependent kernels by a common unweighted insertion, and it does not alter the original nested annular representatives.

## Fixed color quotient

The covariance needs only the aggregated marked charges

\[
 \lambda_{A,g}=\sum_{i:g_{Ai}=g}\ell_{Ai},
 \qquad
 \mathcal M_{gh}(z)=-D^2\log W(zg/h),
 \qquad
 \mathcal B_{AB}(z)=\lambda_A^{\mathsf T}\mathcal M(z)\lambda_B.
 \tag{12}
\]

For every \(\nu\in\ker V\), differentiating the neutral orbit identity twice gives

\[
 \boxed{\mathcal M(z)\nu=0.}
 \tag{13}
\]

The statement extends from nonnegative integral neutral occupations to the entire complex nullspace. The matrix \(V\) is integral, its kernel has a rational basis, and adding a sufficiently large uniform neutral vector expresses each integral kernel vector as a difference of two nonnegative integral neutral vectors. Complex linearity finishes the argument.

The [divisor calculation](exact-wall-divisor-occupation-61.md) gives \(\operatorname{rank}V=100\). Hence every covariance factors through the fixed 100-dimensional quotient

\[
 \lambda_A\in\mathbb C^{200}/\ker V.
 \tag{14}
\]

This quotient concerns intercluster physical couplings. It does not discard the unmatched kernel derivatives in (10), which can retain additional marked information.

The quotient also respects a change of internal root. After transporting the same quotient residue cycle, changing the zero of the internal offsets replaces \(\ell_{Ai}\) by \(\ell_{Ai}-c_A\), and thus \(\lambda_A\) by \(\lambda_A-c_A\nu_A\). Equation (13) makes the covariance invariant under that change. The kernel insertion must of course be expressed in the new offsets as well.

As two centers approach the same torsion class, put \(s_A/s_B=e^d\). The complete covariance has the local expansion

\[
 \mathcal M_{gh}(e^d)=\frac{v(g/h)}{d^2}+O(1),
 \qquad
 \mathcal B_{AB}(e^d)
 =\frac{\lambda_A^{\mathsf T}V\lambda_B}{d^2}+O(1).
 \tag{15}
\]

There is no simple pole: the linear regular term in \(\log W((g/h)e^d)\) disappears after two derivatives. Thus the induced homogeneous interaction is an explicit double pole with a bilinear transverse color charge. The finite part in (15) is retained in the full formula (9).

## Quantitative interface

Set \(\Lambda_A=\sum_i|\ell_{Ai}|\). On any specified center contour for which \(|M_{AB,ij}|\le M\), define

\[
 K_*=
 \max_{S\subseteq\{1,\ldots,m\}}
 \max_{i_A\ne r_A\ (A\in S)}
 \left|
 \left(\prod_{A\in S}\partial_{t_{Ai_A}}\right)Q(0;s)
 \right|.
 \tag{16}
\]

The normalized contraction in (10), after removing its displayed physical scalar, satisfies

\[
 \boxed{
 |\mathcal R|\le
 K_*\left(\prod_A\Lambda_A\right)
 \sum_{k=0}^{\lfloor m/2\rfloor}
 \frac{m!}{2^k k!(m-2k)!}\,M^k.
 }
 \tag{17}
\]

Every block's \(\Lambda_A\) occurs once, whether its derivative is paired or unmatched. For fixed \(M\), or even for \(M\) bounded by a fixed power of total rank, the matching factor is \(\exp[O(m\log(m+1))]\). Thus the complete cross-cluster physical interaction does not itself generate an uncontrolled product of \(O(m^2)\) independent factors after the internal neutral residues. Equation (17) leaves the actual marked kernel norm \(K_*\), the internal charges, and the remaining center integrations visible.

The [lifted-kernel theorem](exact-wall-lifted-kernel-norm-62.md) supplies \(\|Q_\gamma\|_{\mathrm{coef},1}\le(16(N-1))^{N-1}\) for every actual flag. On center contours where the kernel values, first kernel derivatives, and covariance entries have at most polynomial growth in \(N\), it bounds \(K_*\) by \(\exp[O(N\log N)]\). For bounded-size internal blocks, the remaining \(\Lambda_A\) range over finite rational residue data. The right-hand side of (17) then has only \(\exp[O(N\log N)]\) growth after its displayed physical scalar is removed. This statement keeps the specified internal cycles and center contours; it does not assert that the original complete cycle decomposes into them.

Those polynomial contour bounds are available concretely when surviving centers remain on their inherited root circles: choose \(\epsilon_i=i/N\) and \(b=ip^2\). Multiplication by a torsion site changes a radial exponent by an integer, whereas two distinct root circles have fractional exponents separated modulo integers by at least \(1/N\). A moving center is also separated from the anchor's integer radial class by at least \(1/N\). On the compact period annulus, kernels have simple poles and the covariance has double poles. Consequently the carried kernel values are \(O(N)\), their first derivatives are \(O(N^2)\), and \(M=O(N^2)\), uniformly on those center circles. The constants depend only on the fixed physical nome and anchor. Normalized integration on those circles preserves the subquadratic bound. Moving centers onto collision or anchor residue cycles is a further operation that must retain its complete incidence.

Every integral neutral occupation of mass \(100L\) can be partitioned into \(L\) neutral occupations of mass 100. Indeed its folded-site characterization is

\[
 \nu_{+,a}+\nu_{-,a+50}=L,
 \qquad \sum_a\nu_{+,a}=50L.
 \tag{18}
\]

Choose an \(L\times100\) zero-one matrix with column sums \(\nu_{+,a}\) and every row sum 50. It can be constructed by induction: select 50 positive columns, including every column whose current sum equals \(L\), and subtract one from each. There are at least 50 positive columns and at most 50 columns equal to \(L\); the remaining column sums are at most \(L-1\) and total \(50(L-1)\). Repeat. A row selects one site from each folded orbit, with 50 of each sign, and is a neutral mass-100 block. For these bounded-size blocks, the possible site assignments and internal rational flag functionals form finite data independent of \(L\).

This combinatorial partition does **not** prove that the inherited full residue cycle factors through its block diagonals. A flag may first form a neutral cluster only at its final contraction, even when its occupation admits the partition (18). Such primitive flags are not covered by a product of the bounded-size internal cycles in (10).

Finally, the covariance is a derivative of an elliptic meromorphic function:

\[
 \mathcal B_{AB}(z)=
 -D\!\left[
 \sum_{g,h}\lambda_{A,g}\lambda_{B,h}
 D\log W(zg/h)
 \right].
 \tag{19}
\]

Its period on a closed circle avoiding its poles is zero. When a nonconstant kernel factor accompanies it, integration by parts transfers the derivative to that factor; it does not make the marked contribution vanish. This is the center-variable counterpart of retaining the unmatched derivatives in (10).

## Complete-collision comparison

There is a simpler identity for a complete unweighted collision sum inside one neutral homogeneous cluster. For fixed other offsets and a common linear insertion \(K_1=\sum_i k_it_i\), every vertex has degree \(-2\), so the residue at infinity in \(t_i\) gives

\[
 \boxed{
 \sum_{\text{all finite collision poles in }t_i}
 \operatorname{Res}_{t_i}
 \left[H(t)K_1(t)\,dt_i\right]
 =\varepsilon_i k_i H_{\widehat i}(t),
 \qquad
 \varepsilon_i=(-1)^{\sum_{j<i}v(g_j/g_i)}.
 }
 \tag{20}
\]

Here \(H_{\widehat i}\) is the product of all physical homogeneous pairs not incident to vertex \(i\), with the same ordering convention as \(H\). The sign \(\varepsilon_i\) records the factors ordered as \(t_j-t_i\); it is one if the eliminated vertex is placed first. Equation (20) includes all higher-order collision residues. The common constant part of the insertion has zero total residue.

The actual neutral occupation sector has flag-dependent lifted kernel polynomials. Its marked coefficients are \(D\Phi_R(g_i/b)\partial_{X_i}Q_\gamma\), with the original integer shifts retained. They are not a common \(K_1\) for all possible next collisions. Consequently (20) cannot be applied to erase the marked full sector. The matching identity (10) avoids this error by retaining \(Q_\gamma\) explicitly on both sides.

The result is an exact finite-color contraction and a quantitative norm interface for all flags admitting specified anchor-free neutral subclusters. It does not establish an index pressure bound. The remaining requirements are control of primitive flags, the actual kernel derivatives, the collision and anchor contributions of the remaining center variables, and the macroscopic nonneutral residual occupation.
