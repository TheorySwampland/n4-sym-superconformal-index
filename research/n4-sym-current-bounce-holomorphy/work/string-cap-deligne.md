# Deligne identity for the capped Gram quotient

For a smooth capped sphere the all-NS Gram quotient has an exact determinant identity with a favorable orientation: it needs an upper bound for the spin determinant and a lower bound for the scalar determinant. The pointwise conformal factor and all pairwise puncture distances disappear from this identity. The remaining puncture metric term is a fixed constant per cap.

The statement below concerns a compact smooth metric and smooth bundle metrics. It uses the ordinary Deligne–Riemann–Roch isometry, not an unproved half-integer extension of a cusp isometry. Comparing the capped Gram norms with the hyperbolic cusp norms, and obtaining uniform spectral estimates for the capped operators, are separate analytic steps.

## Capped datum

Let \(X=\mathbb P^1\), let \(D=\sum_{i=1}^n p_i\), and choose a smooth metric \(\widehat g\). Write \(K\) for its metrized canonical line and \(S=K^{1/2}\) for the unique spin line. Let

\[
H=\mathcal O(D),\qquad Q_b=K^2\otimes H,
\qquad Q_\beta=K^{3/2}\otimes H.
\tag{1}
\]

The Hermitian metric on \(H\) is part of the datum. Its canonical section \(s_D\), whose divisor is \(D\), has norm one off disjoint coordinate caps. In the coordinate \(\xi_i\) of each cap, the metric and the norm of \(s_D\) are copies of the same fixed rotational datum. The local maps to a global sphere coordinate are \(z=f_i(\xi_i)\), and \(a_i=f_i'(0)\). All punctures may be taken finite.

Write

\[
P(z)=\prod_i(z-z_i),\qquad
q_{b,k}=\frac{z^k(dz)^2}{P(z)},\quad 0\leq k\leq n-4,
\]

\[
q_{\beta,k}=\frac{z^k(dz)^{3/2}}{P(z)},\quad0\leq k\leq n-3.
\tag{2}
\]

These are smooth holomorphic sections of the twisted bundles in (1), despite their meromorphic expression in the physical differential frame. Let \(\widehat G_b,\widehat G_\beta\) denote their Gram matrices for \(\widehat g\) and the induced bundle metrics.

For any metrized holomorphic line \(E\), use

\[
\lambda(E)=\det H^0(E)\otimes\det H^1(E)^{-1},
\qquad
\|\cdot\|_Q^2=
\frac{\|\cdot\|_{L^2}^2}{\det{}'\Delta_E}.
\tag{3}
\]

All Laplacians in this note have the same fixed Dolbeault scale. Let \(\widehat D_b,\widehat D_\beta,\widehat D_{1/2},\widehat D_0\) be the determinants on \(Q_b,Q_\beta,S,\mathcal O\), respectively. The zero spaces removed from the first two have dimensions \(n-3,n-2\), and the constant scalar mode is removed from the last. The compact sphere spin line \(S\cong\mathcal O(-1)\) is acyclic; no spin zero mode is omitted.

## Determinant-line identity

The smooth Deligne–Riemann–Roch isometry takes the form

\[
\lambda(E)^{12}\simeq
\langle E,E K^{-1}\rangle^6\otimes
\langle K,K\rangle\otimes\mathcal C_g,
\tag{4}
\]

where \(\langle\cdot,\cdot\rangle\) is the metrized Deligne pairing and \(\mathcal C_g\) has a genus-only norm. The determinant orientation can be checked directly in [Deligne's original paper, section 1.2, page 97](https://publications.ias.edu/sites/default/files/Number58.pdf): the Hermitian form on \(\det H^*(X,E)\) is the cohomology \(L^2\) form multiplied by \(\det{}'(\bar\partial^*\bar\partial)^{-1}\). His equation (1.4.2) and section 1.5, pages 98–99, give the isometry

\[
\left(\frac{\lambda(E)}{\lambda(\mathcal O)}\right)^2
\simeq\langle E,E K^{-1}\rangle
\tag{4a}
\]

for arbitrary smooth Hermitian metrics on the compact surface and the holomorphic line \(E\). There is no admissibility condition. Taking the sixth power of (4a) and using the scalar isometry \(\lambda(\mathcal O)^{12}\simeq\langle K,K\rangle\mathcal C_g\) gives (4). The scalar isometry and the same inverse-determinant convention are stated together in [Freixas–von Pippich, section 4.2, equation (4.3)](https://perso.pages.math.cnrs.fr/users/gerard.freixas/articles/freixas-pippich-JEMS.pdf). Thus both the general-line isometry and its normalization are fixed from matching primary statements; no singular-metric extension is used.

Apply (4) to the two bundles in (1) and divide. Bilinearity gives

\[
\frac{\langle K^2H,KH\rangle}
{\langle K^{3/2}H,K^{1/2}H\rangle}
=\langle K,K\rangle^{5/4}\langle K,H\rangle.
\tag{5}
\]

In particular, the entire \(\langle H,H\rangle\) factor cancels. On the other hand,

\[
\lambda(K)^{12}\simeq\langle K,K\rangle\mathcal C_g,
\qquad
\lambda(S)^{12}\simeq\langle K,K\rangle^{-1/2}\mathcal C_g.
\tag{6}
\]

Combining (5)–(6) proves the isometry, at the twelfth-power level,

\[
\boxed{
\frac{\lambda(Q_b)}{\lambda(Q_\beta)}
\simeq
\left(\frac{\lambda(K)}{\lambda(S)}\right)^5
\otimes\langle K,H\rangle^{1/2}.}
\tag{7}
\]

There is also a direct square-level proof, which avoids the scalar genus constant entirely. Applying (4a) to \(Q_b,Q_\beta\) gives

\[
\left(\frac{\lambda(Q_b)}{\lambda(Q_\beta)}\right)^2
\simeq\langle K,K\rangle^{5/4}\langle K,H\rangle,
\qquad
\left(\frac{\lambda(K)}{\lambda(S)}\right)^2
\simeq\langle K,K\rangle^{1/4},
\tag{7a}
\]

where the second identity also uses the isometric Serre identification \(\lambda(K)\simeq\lambda(\mathcal O)\). The fifth power of the second identity matches the first after including \(\langle K,H\rangle\). Taking positive norms removes the remaining sign ambiguity. Fixed normalizations of the compact sphere's determinant sections contribute one fixed positive constant. Fixed residue and insertion normalizations may additionally contribute a constant to the power \(n\); they cannot contribute a factorial.

The section identification in (7) retains the exceptional ghost modes. Before adding punctures,

\[
H^1(K^2)^*\cong H^0(T)
=\operatorname{span}\{1,z,z^2\}\partial_z,
\]

\[
H^1(K^{3/2})^*\cong H^0(T^{1/2})
=\operatorname{span}\{1,z\}(\partial_z)^{1/2}.
\tag{8}
\]

Adding one puncture in the exact sequences for the two bundles multiplies their determinant quotient by \(K_{p_i}^{1/2}\): the common \(H|_{p_i}\) factors cancel. The canonical compatibility of these exact sequences with the Deligne pairing identifies this factor with \(\langle K,\mathcal O(p_i)\rangle^{1/2}\).

The scalar cancellation can be checked explicitly. Let \(d=3\) for \(b\) and \(d=2\) for \(\beta\). In the global principal-part frames the cohomology sequence is

\[
0\longrightarrow\mathbb C^{n-d}
\xrightarrow{R_d}\mathbb C^n
\xrightarrow{E_d^T}\mathbb C^d\longrightarrow0,
\qquad
(R_d)_{ik}=\frac{z_i^k}{P'(z_i)},\quad
(E_d)_{ij}=z_i^j,
\tag{8a}
\]

where \(0\leq k\leq n-d-1\) and \(0\leq j\leq d-1\). The last space is framed by the basis Serre-dual to the corresponding compact ghost basis in (8). Define an \(n\times d\) raw lift matrix by

\[
(W_{d,\mathrm{raw}})_{i\ell}
=\frac{z_i^{n-d+\ell}}{P'(z_i)},
\qquad0\leq\ell\leq d-1.
\tag{8b}
\]

Lagrange interpolation, or the residue at infinity of \(z^r/P(z)\), gives

\[
\sum_i\frac{z_i^r}{P'(z_i)}=0\quad(0\leq r<n-1),
\qquad
\sum_i\frac{z_i^{n-1}}{P'(z_i)}=1.
\tag{8c}
\]

It follows that \(A_d:=E_d^TW_{d,\mathrm{raw}}\) is zero when \(j+\ell<d-1\), has ones when \(j+\ell=d-1\), and has unrestricted complete homogeneous symmetric polynomials beyond that antidiagonal. Thus

\[
\det A_d=(-1)^{d(d-1)/2},\qquad
W_d:=W_{d,\mathrm{raw}}A_d^{-1},
\qquad E_d^TW_d=I_d.
\tag{8d}
\]

Put \(\Delta(z)=\prod_{i<j}(z_i-z_j)\). The columns of \([R_d,W_{d,\mathrm{raw}}]\) are all monomials of degrees \(0,\ldots,n-1\), with row \(i\) divided by \(P'(z_i)\). Therefore

\[
\det[R_d,W_d]
=\frac{\det(z_i^k)_{i,\,0\leq k<n}}
{\prod_iP'(z_i)\det A_d}
=\frac{(-1)^{d(d-1)/2}}{\Delta(z)}.
\tag{8e}
\]

For both \(d=3\) and \(d=2\), the sign on the right is minus. The determinants of the two cohomology sequences consequently cancel **exactly** in their quotient. This proves that the ratio of the wedge sections in (2) corresponds to the fixed compact section from (8), tensored with \(\prod_i(dz|_{p_i})^{1/2}\), without an \(n!\), a power of \(n\), or any other valence-dependent scalar. Alternative fixed ordering conventions can change an irrelevant sign. This fixes the scalar section in (7), rather than merely identifying abstract line bundles.

## Local cap contribution

The norm of the Deligne pairing section \(\langle dz,s_D\rangle\) is

\[
\log\|\langle dz,s_D\rangle\|^2
=\sum_i\log\|dz(p_i)\|^2
+\int_X\log\|s_D\|^2\,c_1(K,\widehat g).
\tag{9}
\]

The divisors of \(dz\) and \(s_D\) are disjoint because infinity is unmarked. Formula (9) is the Deligne norm formula; see [Freixas–von Pippich, Lemma 4.5(ii)](https://perso.pages.math.cnrs.fr/users/gerard.freixas/articles/freixas-pippich-JEMS.pdf). Although \(\log\|s_D\|\) has logarithmic singularities at its zeros, the integral against the smooth curvature form is finite.

Put \(\widehat g=\rho_{\rm cap}(\xi)|d\xi|^2\) on a cap. Its fixed center density is \(\rho_{\rm cap}(0)>0\). Since \(dz=a_i d\xi_i\) at \(p_i\),

\[
\|dz(p_i)\|^2=|a_i|^2\rho_{\rm cap}(0)^{-1}.
\tag{10}
\]

The integrand in (9) vanishes off the caps, and its restriction to each cap is the same fixed function and curvature form. Define its one-cap value by

\[
J_{\rm cap}:=
\int_{\rm cap}\log\|s_D\|^2\,c_1(K,\widehat g).
\tag{11}
\]

Taking the half-pairing in (7) therefore yields exactly

\[
\boxed{
\|\langle dz,s_D\rangle^{1/2}\|^2
=C_{\rm cap}^{n}\prod_i|a_i|,
\qquad
C_{\rm cap}=\rho_{\rm cap}(0)^{-1/2}e^{J_{\rm cap}/2}.}
\tag{12}
\]

This step contains all local-coordinate primary factors. It does not estimate a global conformal map derivative separately.

## Scalar identity and orientation

Let \(\widehat A=\operatorname{Area}(X,\widehat g)\). With the scalar zero mode represented by the constant function \(1\),

\[
\|1\|_{L^2}^2=\widehat A.
\]

Serre duality identifies \(\lambda(K)\) with \(\lambda(\mathcal O)\), including the compact nonzero spectra. Thus its fixed determinant section has Quillen norm squared \(\widehat A/\widehat D_0\), up to one fixed convention constant. The acyclic spin line has Quillen norm squared \(\widehat D_{1/2}^{-1}\). Consequently

\[
\left\|\frac{\lambda(K)}{\lambda(S)}\right\|_Q^2
=\frac{\widehat A\widehat D_{1/2}}{\widehat D_0}.
\tag{13}
\]

For the left side of (7), the squared norm of the polynomial determinant section is

\[
\frac{\det\widehat G_b}{\det\widehat G_\beta}
\frac{\widehat D_\beta}{\widehat D_b}.
\tag{14}
\]

Equations (12)–(14) give the scalar identity

\[
\boxed{
\widehat{\mathfrak G}_n
:={\det\widehat G_b\over\det\widehat G_\beta}
\prod_i|a_i|^{-1}
=C_0C_{\rm cap}^{n}
\frac{\widehat D_b}{\widehat D_\beta}
\left(\frac{\widehat A\widehat D_{1/2}}
{\widehat D_0}\right)^5.}
\tag{15}
\]

Here \(C_0>0\) fixes the common compact sphere normalization. Under a fixed alternative convention for each residue or external state, \(C_{\rm cap}\) is changed by another fixed factor. There is no moduli-dependent remainder in (15).

The orientation matters. An exponential upper bound for the capped quotient follows from

\[
\widehat D_b/\widehat D_\beta\leq e^{Cn},
\qquad \widehat D_{1/2}\leq e^{Cn},
\qquad \widehat D_0\geq e^{-Cn},
\qquad \widehat A\leq Cn.
\tag{16}
\]

The polynomial factor \(\widehat A^5\) is harmless. No lower bound on the unshifted spin determinant is required. In particular, a small spin eigenvalue decreases the right side of (15); small nonzero scalar eigenvalues have the opposite effect and require control.

If the cap/cusp Gram comparisons are uniform as Hermitian forms in each weight, then their determinant quotients differ by \(e^{O(n)}\), so (15) applies to the original \(\mathfrak G_n\) at that cost. The capped geometry and the spectral estimates in (16) must be proved for the particular fixed cap construction. Formula (15) supplies the exact scalar determinant-line step, including the three compact \(c\) modes, two compact \(\gamma\) modes, scalar zero-mode area, and puncture primary factors. It does not on its own claim those remaining analytic estimates or a complete string-vertex bound.
