# Canonical regularity of every complementary contact minor

Date: 2026-10-23. Every exterior degree of the actual source-weighted complementary target transport extends regularly on a smooth finite-target resolution when its canonical differential is retained. No restriction to one selected equation index per contact component is needed. The proof combines an exact enlarged Cramer determinant, the collision Vandermonde of its selected evaluation rows, and a new occupancy inequality using finite-target circulation. It supplies the higher-primitive regularity left open in [the supported coefficient bridge](finite-beta-supported-coefficient-bridge-24.md). These deductions await independent review.

The assertion is qualitative and concerns the entire source-weighted Koszul transport. It supplies no bound for a contraction, a source representative, or a proper trace, and does not isolate a selected physical group.

## Canonical setting

Use the full rank-\(N\) construction of [the theta coefficient source](finite-beta-theta-coefficient-source-class.md), with \(d=N-1\) and independent physical equations \(f_i=1-A_i\), \(i<N\). Work first on a smooth ordered common resolution of the physical target graph and the coefficient map. Its finite-target region has every \(A_i\) holomorphic and nonzero. The descended statement follows by the inherited finite canonical trace.

The physical source is

$$
\Omega=\mathcal H_\chi\mathcal V_\theta\,
dt_1\wedge\cdots\wedge dt_d.
\tag{1}
$$

Locally choose coefficient coordinates \(c_1,\ldots,c_d\). Write \(\mathsf C_q\) for the actual complementary target and coordinate transport in exterior degree \(q\), retaining the off-shell coefficients \(h_j\) and the mark. The object whose regularity is proved below is

$$
\boxed{
\mathsf C_q(\Omega e_I)
\quad\text{as a section of }K_Y\otimes\pi^*(\det\mathcal C_*\otimes\Lambda^q\mathcal C_*^*),
\qquad |I|=q.
}
\tag{2}
$$

Thus the canonical differential \(\pi^*(dc_1\wedge\cdots\wedge dc_d)\) is included. Regularity of the coefficient of this formal coefficient-coordinate wedge, without pulling back the wedge, is not claimed in all degrees.

## Exact enlarged Cramer determinant

Retain the notation \(B_i=B_q(z_i)\), \(e_i=e_*(z_i)\), and the local quotient frame \((r_1,\ldots,r_d,e_*)\) from the source construction. In a chart \(e_N\ne0\),

$$
(A_*)_{ij}=B_i\delta_{ij}-\frac{e_i}{e_N}B_Nh_j,
\qquad
(T_*)_{i\alpha}=r_\alpha(z_i)-\frac{e_i}{e_N}r_\alpha(z_N).
\tag{3}
$$

The \(h_j\) are holomorphic units on the finite-target region. An entry of the degree-\(q\) transport is, up to sign and the holomorphic unit factors displayed in the source construction, the generalized Cramer determinant

$$
e_N\det[A_{*,I^c},T_{*,R}],
\qquad I\subset\{1,\ldots,d\},\quad |I|=|R|=q.
\tag{4}
$$

Here \(R\) selects the coefficient-frame columns. Define \(N\)-row columns

$$
P_j=B_j\mathbf e_j+B_Nh_j\mathbf e_N,
\qquad
\mathsf r_\alpha=(r_\alpha(z_i))_{i=1}^N,
\qquad
\mathsf e=(e_i)_{i=1}^N.
\tag{5}
$$

Subtracting \(e_i/e_N\) times the final row from each preceding row gives the exact identity

$$
e_N\det[A_{*,I^c},T_{*,R}]
=\pm\det[P_{I^c},\mathsf r_R,\mathsf e].
\tag{6}
$$

In the multilinear expansion of the right side, at most one \(P_j\) can contribute its final-row term. If none does, the unoccupied evaluation rows are \(J=I\cup\{N\}\). If column \(j_0\) does, those rows are \(J=I\cup\{j_0\}\). Every summand therefore has the form

$$
\boxed{
\pm u_J\left(\prod_{i\notin J}B_i\right)
\det[\mathsf r_R,\mathsf e]_J,
\qquad |J|=q+1,
}
\tag{7}
$$

where \(u_J=1\) or one of the units \(h_{j_0}\). Equation (7) combines the mark denominator with the evaluation determinant before estimating either. It involves no inverse mark, inverse evaluation determinant, or inverse target determinant.

## Valuation and differential

Fix a divisorial valuation \(\nu\) centered in the finite-target region. Unwrap every contact component into levels \(k_i\) and coordinates \(z_i=b_Ca^{k_i}e^{x_i}\) as in [finite-target regularity](finite-beta-finite-target-regularity.md). Put

$$
r_{ij}=\nu(x_i-x_j),\qquad
E_\ell=\sum_{\substack{i<j\\|k_i-k_j|=\ell}}r_{ij}
\quad(\ell=0,1,2),
\qquad b_i=\nu(B_i).
\tag{8}
$$

The sums run within contact components. Write

$$
E_0(J)=\sum_{\substack{i<j,\ i,j\in J\\k_i=k_j}}r_{ij}.
\tag{9}
$$

The finite-target identities give a circulation whose incoming and outgoing weights at vertex \(i\) both equal \(b_i\). Adjacent-level edges have weight \(2r_{ij}\), and distance-two edges have weight \(r_{ij}\). In particular,

$$
E_1=E_2,\qquad \nu(\mathcal H_\chi)=-E_2.
\tag{10}
$$

Let \(M\) be the total weight of a maximum-weight spanning tree in each nontrivial contact component. The collision hierarchy gives

$$
M=\sum_{h\ge1}\sum_{S\in\mathcal P_h}(|S|-1),
\qquad
\nu(dt_1\wedge\cdots\wedge dt_d)\ge M-1.
\tag{11}
$$

Here \(\mathcal P_h\) consists of the classes \(r_{ij}\ge h\) in each contact component. Singleton terms vanish in every threshold sum below. The differential estimate follows by differentiating the tree coordinates: at most one factor \(ds/s\) survives in the top wedge.

The determinant of the root-to-coefficient map has exact collision order \(E_0\). Indeed, the full evaluation determinant has order \(E_0\), the ratio \(\Gamma_*=\kappa_N\det E/\det H_*\) is a holomorphic unit, and the product of all \(\kappa_i\) has order \(2E_0\). The exact root Jacobian in the source construction consequently gives

$$
\nu(dc_1\wedge\cdots\wedge dc_d)\ge E_0+M-1.
\tag{12}
$$

The selected evaluation determinant in (7) is alternating in its selected roots at any equal-level collision. Its entries are evaluations of holomorphic sections in genuine coefficient frames, so the usual local division by each pair difference is holomorphic, including at a simultaneous collision. Hence

$$
\nu\!\left(\det[\mathsf r_R,\mathsf e]_J\right)\ge E_0(J).
\tag{13}
$$

After the exact vector/evaluation cancellation, the remaining factor \(\Gamma_*\) is a unit. Equations (7), (10), (12), and (13) therefore bound every canonical summand of (2) from below by

$$
\boxed{
M-1+E_0+E_0(J)+\sum_{i\notin J}b_i-E_2.
}
\tag{14}
$$

## Occupancy inequality

For every subset \(J\) of particle labels, define

$$
L(J)=M+E_0+E_0(J)+\sum_{i\notin J}b_i-E_1.
\tag{15}
$$

If a nontrivial contact component is present, then

$$
\boxed{L(J)\ge1.}
\tag{16}
$$

To prove this, put \(K=J^c\). Since the circulation is balanced at each vertex, the sum of incoming weights over \(K\) equals half the sum of incoming and outgoing weights there. Thus

$$
\sum_{i\in K}b_i
=\sum_{|k_i-k_j|=1}
r_{ij}\bigl(\mathbf1_K(i)+\mathbf1_K(j)\bigr)
+\frac12\sum_{|k_i-k_j|=2}
r_{ij}\bigl(\mathbf1_K(i)+\mathbf1_K(j)\bigr),
\tag{17}
$$

with unordered pairs in both sums. This use of balance is made before decomposing into thresholds; no balance of an individual threshold class is assumed.

For one threshold class \(S\), let \(n_\ell,j_\ell,k_\ell\) count all, selected, and omitted particles at level \(\ell\), so \(n_\ell=j_\ell+k_\ell\). Its contribution to (15), using (17), is exactly

$$
\begin{aligned}
T(S)={}&Q(j)-1
+\sum_\ell j_\ell k_\ell
+\frac12\sum_\ell k_\ell(k_\ell+1)
+\sum_\ell k_\ell k_{\ell+1}\\
&+\frac12\sum_\ell
\bigl(n_\ell k_{\ell+2}+k_\ell n_{\ell+2}\bigr),
\\
Q(j)={}&\sum_\ell j_\ell^2-\sum_\ell j_\ell j_{\ell+1}
=\frac12\sum_\ell(j_{\ell+1}-j_\ell)^2.
\end{aligned}
\tag{18}
$$

If \(J\cap S\) is nonempty, then \(Q(j)\ge1\). All other displayed terms are nonnegative. If both selected and omitted particles occur in \(S\), the third term is at least one, giving \(T(S)\ge1\). If no selected particle occurs, the third term is at least \(|S|\), so \(T(S)\ge|S|-1\). If no omitted particle occurs, then \(T(S)=Q(n)-1\ge0\). Consequently every threshold contribution is nonnegative.

If any nontrivial contact component has an omitted particle, its threshold-one class is either mixed or entirely omitted and contributes at least one. This proves (16) in that case. Otherwise every nontrivial component is entirely selected, and (15) reduces on those components to

$$
M+2E_0-E_1.
\tag{19}
$$

The finite-target endpoint argument proves this integer is at least one: equality would force every threshold class to contain one particle on each level of a consecutive interval. At the lowest endpoint the multiplier balance gives \(r_{02}=2r_{01}>r_{01}\), producing a higher threshold class containing levels zero and two but not one, a contradiction. The length-two interval is excluded directly by its endpoint balance. This is precisely the strictness argument in the finite-target regularity note, and completes the proof of (16).

## All-degree regularity

By (10), the valuation bound (14) is \(L(J)-1\) and is therefore nonnegative. If every contact component is a singleton, all source factors are already units and all evaluation frames are regular, so regularity is immediate. The argument applies to every divisorial valuation on the chosen smooth finite-target resolution. Every meromorphic canonical coefficient of (2) consequently extends holomorphically, including at intersections of contact and collision divisors.

We obtain

$$
\boxed{
\mathsf C_q(\Omega e_I)\text{ is regular in }K_Y\text{ for all }0\le q\le d\text{ and every }I.
}
\tag{20}
$$

Multiplication by arbitrary smooth coefficients on the resolution preserves this conclusion. The complementary map is a chain map on the dense contact-free region; the resulting identity extends through the divisor because all its source-weighted coefficients are regular. Smooth contraction coefficients and their Dolbeault derivatives may therefore be used without requiring that exterior factors select at most one label in a contact component.

The same statement applies to coherent local overlap primitives and simplex interpolations, since those have only finitely many exterior degrees at each fixed rank. Period-gauge factors are holomorphic units on the finite nonzero target, and all normalizations remain those of the original transported source. The argument adds no Weyl or stabilizer factor.

At \(q=d\), the enlarged determinant is the full evaluation determinant, and the estimate reduces to \(M-1+2E_0-E_2\ge0\), the original canonical physical-source regularity. At low degrees, surviving \(B_i\) factors replace the evaluation Vandermondes absent from a partial minor. The threshold identity (18) is what makes these two mechanisms compatible at every intermediate degree.

This closes the local regularity obstruction for arbitrary higher primitives in the supported coefficient bridge. A coherent supported class still requires the actual contraction and cutoff construction; the [coherent supported transport](finite-beta-coherent-supported-transport-25.md) records that global step separately.
