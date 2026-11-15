# Ramond scalar conversion by smooth caps

The mixed NS/R scalar ghost conversion has an exponential upper bound on the fixed-length elementary vertex region. The Ramond beta half-poles, the growing intrinsic \(H^1(V)\) determinant line, and the standard Ramond ground-state pairing can all be retained in the comparison. The physical free-fermion spin block is multiplied afterward in its specified polarization; it is never divided out.

Write \(m=n_{\rm NS}\), \(n_R=2t\), and \(n=m+2t\geq3\), in the stable range \(r=m+t-2\geq0\). Define

\[
A(z)=\prod_{i\in N}(z-z_i),\qquad
R(z)=\prod_{j\in R}(z-r_j),\qquad P(z)=A(z)R(z),
\]

\[
C_{N,R}=\prod_{i\in N,j\in R}(z_i-r_j),\qquad
\Delta_R=\prod_{j<k}(r_j-r_k),
\quad a_i=f_i'(0).
\tag{1}
\]

Empty products have value one. In the polynomial bases specified below the remaining finite-dimensional scalar is

\[
\boxed{
\mathfrak G_{N,R}
=\frac{\det G_b}{\det G_\beta}
|C_{N,R}|\,|\Delta_R|^{3/2}
\prod_{i\in N}|a_i|^{-1}
\prod_{j\in R}|a_j|^{-5/4}
\leq e^{C_Ln}.}
\tag{2}
\]

The complete scalar sphere-to-canonical ghost ratio is

\[
R_{\rm gh}^{N,R}=(D_\gamma/D_c)\mathfrak G_{N,R}.
\tag{3}
\]

The [mixed-spin spectral theorem](string-mixed-spectral-factor.md) already bounds its nonzero determinant ratio in both directions by \(e^{\pm C_Ln}\). Thus (2) proves \(R_{\rm gh}^{N,R}\leq e^{C_Ln}\). This is a scalar normalization result. It does not sum an unrestricted Ramond zero-mode tower or supply the full nonlinear supermoduli measure.

## Physical convention and full zero space

Use the sphere OPE and BPZ conventions of [the critical normalization comparison](string-critical-normalization.md). Incoming NS and R states have pictures \(-1\) and \(-1/2\) in each relevant chirality. A Ramond picture-\(-1/2\) ground state has \(\beta_0\) as annihilator; its BPZ-dual picture-\(-3/2\) ground state has \(\gamma_0\) as annihilator. Their zero-mode pairing is fixed to one. No inverse picture-changing map enters this comparison.

Let

\[
H_N=\mathcal O(D_N),\qquad J_R=\mathcal O(D_R),
\qquad F^2\cong J_R,
\]

\[
V=K^{-1/2}F^{-1},\qquad
E_\gamma=V(-D_N),\qquad
Q_\beta=K V^{-1}(D_N)=K^{3/2}H_NF.
\tag{4}
\]

The root line \(F\) exists because \(n_R\) is even, and on the sphere it is unique up to isomorphism. A choice of the square isomorphism fixes the signs of its local frames. It does not mean that the canonical section of \(J_R\), with simple zeros, has a single-valued square-root section. In a physical multivalued differential frame the full beta basis is

\[
q_{\beta,k}
=\frac{z^k(dz)^{3/2}}{A(z)\sqrt{R(z)}},
\qquad 0\leq k\leq r-1.
\tag{5}
\]

The Gram form is single-valued. The even basis remains

\[
q_{b,k}=\frac{z^k(dz)^2}{P(z)},\qquad0\leq k\leq n-4.
\tag{6}
\]

These bases include every allowed zero mode. In particular, the exact sequence is

\[
0\longrightarrow H^0(V)\longrightarrow
\bigoplus_{i\in N}V_{z_i}\longrightarrow
H^1(V(-D_N))\longrightarrow H^1(V)\longrightarrow0,
\tag{7}
\]

with

\[
h^0(V)=\max(2-t,0),\qquad
h^1(V)=\max(t-2,0),\qquad
\dim H^1(V(-D_N))=r.
\tag{8}
\]

For \(t\geq2\), the missing intrinsic part can be displayed in a basis adapted to (7):

\[
q_{N,i}=\frac{\sqrt{R(z_i)}}{(z-z_i)\sqrt{R(z)}}(dz)^{3/2},
\quad i\in N,
\]

\[
q_{R,h}=\frac{z^h}{\sqrt{R(z)}}(dz)^{3/2},
\quad0\leq h\leq t-3.
\tag{9}
\]

The first group has identity NS residue matrix. The second group spans \(H^0(KV^{-1})\cong H^1(V)^*\) and has \(t-2\) columns. When \(m=0\), these are all the beta columns. The determinant of the change from (5) to (9) is

\[
\pm\Delta_N C_{N,R}^{1/2}.
\tag{10}
\]

Indeed, the NS columns have numerator \(\sqrt{R(z_i)}A(z)/(z-z_i)\); their polynomial coefficient determinant is \(\pm\Delta_N\prod_i\sqrt{R(z_i)}\). The intrinsic columns have numerators \(A(z)z^h\), with unit leading coefficients in the remaining degrees. There is no factorial. For \(t=0,1\), the corresponding two or one compact gamma modes impose the residue relations in (7), and the uniform polynomial basis (5) is used directly.

## Exact sphere scalar

Bosonize the superghost with \(\varphi\varphi\sim-\log\), so

\[
\left\langle\prod_a e^{q_a\varphi}(p_a)\right\rangle
=\prod_{a<b}(p_a-p_b)^{-q_aq_b},
\qquad \sum_aq_a=-2.
\tag{11}
\]

External charges are \(-1\) at NS and \(-1/2\) at R punctures. There are \(r\) beta delta constraints of charge \(+1\). With point constraints at \(y_\alpha\), their zero-mode matrix in (5) has

\[
\det B_\beta
=\frac{\Delta(y)}{\prod_\alpha A(y_\alpha)\sqrt{R(y_\alpha)}}.
\]

Consequently the normalized sphere superghost scalar is

\[
\mathcal A_{\beta\gamma}^{\rm sph}
=\frac{\Delta_N^{-1}C_{N,R}^{-1/2}\Delta_R^{-1/4}}
{\det B_\beta}
\prod_{i\in N}a_i^{1/2}
\prod_{j\in R}a_j^{3/8}.
\tag{12}
\]

The same determinant-line expression holds for smooth linear beta constraints with their full pairing matrix \(B_\beta\). The point calculation fixes its sphere normalization; it does not impose point-PCO covariance on a different smooth slice. In the adapted frame (9), its numerator is simply \(\Delta_R^{-1/4}\), because (10) cancels the other two factors. The denominator still contains all \(m+t-2\) columns.

The even sphere scalar in the basis (6) is

\[
\mathcal A_{bc}^{\rm sph}
=\frac{\Delta_N\Delta_R C_{N,R}}{\prod_i a_i}\det B_b.
\tag{13}
\]

Here the three compact conformal Killing modes are retained exactly as in the all-NS determinant sequence. Dividing the modulus square of (12)–(13) by the canonical scalar

\[
\frac{D_c}{D_\gamma}
\frac{|\det B_b|^2}{\det G_b}
\frac{\det G_\beta}{|\det B_\beta|^2}
\tag{14}
\]

gives precisely (2)–(3). In particular, the Ramond powers in (2) are fixed: the external ghost weight is \(-1+3/8=-5/8\) per chirality. The intrinsic \(H^1(V)\) factor has not been absorbed into an NS evaluation determinant.

## Smooth mixed cap metric

Use the fixed smooth metric \(\widehat g\) and the cap geometry constructed in [the general NS cap bound](string-gram-cap-bound.md#fixed-smooth-compactification). Every cap has the same geometry, independent of whether its puncture is NS or R. If \(\widehat g=\rho_{\rm cap}(\xi)|d\xi|^2\), put \(c_L=(L/2\pi)^2\). The two divisor metrics have canonical section norm one off their respective caps and satisfy

\[
\|1/\xi\|_{H_N}^2=\rho_{\rm cap}/c_L
\quad\text{on an NS cap},\qquad
\|1/\xi\|_{J_R}^2=\rho_{\rm cap}/c_L
\quad\text{on an R cap}.
\tag{15}
\]

Give \(F\) the smooth square-root metric through \(F^2\cong J_R\). Its curvature is half the Ramond divisor curvature. On the punctured complement it is a unitary flat metric with the required sign monodromy. There is no singular fractional metric on the capped sphere.

The even negative bundle is \(T(-D_N-D_R)\), flat on all caps and negative on the core. The odd negative bundle is

\[
E_\gamma=T^{1/2}H_N^{-1}F^{-1}.
\tag{16}
\]

It is nonpositively curved on NS caps, flat on R caps, and has fixed negative curvature on the hyperbolic core. The Bochner identity and the fixed-cap anchoring inequality from the earlier proof therefore give the same valence-independent gap for both negative bundles. Their degrees are \(2-n\) and \(1-m-t\), so both have zero global holomorphic kernel in the stable range. This assertion concerns the puncture-vanishing/twisted complexes, and does not erase the spaces in (8).

The local Ramond beta order is essential in the Gram comparison:

\[
q_\beta(\xi)
=\sum_{j\geq0}b_j\xi^{j-1/2}(d\xi)^{3/2}.
\tag{17}
\]

Its cylinder frequencies are \(j+1\), with minimum one. At an NS end they are \(j+1/2\). Thus every allowed beta zero mode has a strictly positive tail frequency; the local Ramond \(\beta_0,\gamma_0\) Fock pair is not an additional global beta cokernel mode.

On an R cap, (17) has smooth coefficient \(\sum_jb_j\xi^j\) in the frame \((d\xi)^{3/2}e_F\), \(e_F^2=1/\xi\). Its squared-norm density is exactly

\[
c_L^{-1/2}\left|\sum_jb_j\xi^j\right|^2d^2\xi.
\tag{18}
\]

On an NS cap it is the fixed \(\rho_{\rm cap}^{1/2}\)-weighted Bergman density already used in the all-NS proof. Parseval on the inward collars and the hyperbolic cusp bound compare either cap tail to the core with a fixed constant: for beta the hyperbolic tail coefficient is bounded by \(a/\kappa+1/\kappa^2\), while the collar coefficient is \((e^{\kappa\ell}-1)/\kappa\), and \(\kappa\) has the stated positive lower bound. Therefore

\[
c_LG_b\leq\widehat G_b\leq C_LG_b,
\qquad
c_LG_\beta\leq\widehat G_\beta\leq C_LG_\beta,
\tag{19}
\]

as Hermitian forms, uniformly in the NS/R allocation and in valence. Their ranks are at most \(n\), so the original and capped versions of \(\mathfrak G_{N,R}\) differ by \(e^{O_L(n)}\).

## Mixed determinant-line cancellation

The complete algebra and scalar-section audit are given in [the Ramond Deligne comparison](string-ramond-deligne.md). The mixed quotient is not obtained by replacing \(n\) with \(m+t\) in the NS formula. With \(H=H_N\), \(J=J_R=F^2\), the additional pairing line is

\[
\frac{\lambda(K^2HF^2)}{\lambda(K^{3/2}HF)}
\simeq
\left(\frac{\lambda(K)}{\lambda(K^{1/2})}\right)^5
\langle K,H\rangle^{1/2}
\langle K,J\rangle
\langle H,J\rangle^{1/2}
\langle J,J\rangle^{3/8}.
\tag{20}
\]

This identity is used at an integral power and then for positive norms. The cross pairing and the Ramond self-pairing are both necessary. In the polynomial trivializations their norms supply exactly

\[
C_N^mC_R^{2t}
|C_{N,R}|^{-1}|\Delta_R|^{-3/2}
\prod_{i\in N}|a_i|
\prod_{j\in R}|a_j|^{5/4}.
\tag{21}
\]

These are the inverse of the explicit prefactors in (2), up to one fixed factor per puncture. The growing intrinsic cohomology does not introduce an additional degree-dependent normalization: polynomial and Serre-dual Laurent bases are primitive integral determinant frames on \(\mathbb P^1_{\mathbb Z}\), and the canonical integral Deligne isomorphism has unit coefficient. Equivalently, adding the top monomial through the divisor exact sequence has leading coefficient one at every degree. This audit uses monomial coefficients, not derivative-normalized jets with artificial factorials.

The resulting exact smooth-cap scalar identity is

\[
\boxed{
\widehat{\mathfrak G}_{N,R}
=C_0C_N^mC_R^{2t}
\frac{\widehat D_b}{\widehat D_\beta}
\left(\frac{\widehat A\,\widehat D_{1/2}}
{\widehat D_0}\right)^5.}
\tag{22}
\]

The spin determinant on the right is the ordinary **untwisted** \(K^{1/2}\) determinant on the compact sphere. Introducing the Ramond-twisted matter spin bundle instead would require its growing zero-mode Gram; that alternative is not silently used in (22). The Ramond twist has been accounted for by the explicit pairings in (20)–(21).

The estimates needed for (22) are already proved for the fixed cap geometry. The mixed negative ghosts retain a uniform gap, so their nonzero compact determinants are between \(e^{-C_Ln}\) and \(e^{C_Ln}\). The scalar determinant has the lower bound \(\widehat D_0\geq e^{-C_Ln}\), using the bounded-geometry graph eigenvalue comparison rather than a scalar gap. The untwisted spin determinant has the upper bound \(\widehat D_{1/2}\leq e^{C_Ln}\), and \(\widehat A\leq C_Ln\). These give \(\widehat{\mathfrak G}_{N,R}\leq e^{C_Ln}\); (19) then proves (2).

## Matter spin block and scope

Choose the standard bosonized Ramond polarization basis

\[
S_s=:\!e^{i\sum_{A=1}^5s_AH_A}\!:\ ,
\qquad s_A\in\{\tfrac12,-\tfrac12\},
\tag{23}
\]

with unit BPZ pairing between \(S_s\) and \(S_{-s}\). Cocycles change only phases. An NS fermion corresponds to a charge vector with one component \(\pm1\). For neutral combined charges \(Q_i\), the matter primary block is

\[
M_Q(f)=
\prod_i a_i^{|Q_i|^2/2}
\prod_{i<j}(p_i-p_j)^{Q_i\cdot Q_j};
\tag{24}
\]

it vanishes when charge neutrality fails. The R weight is \(5/8\), and the NS fermion weight is \(1/2\). These cancel the respective external ghost primary weights \(-5/8\) and \(-1/2\) in a massless unintegrated vertex.

The full free-matter tensor, including the polarization sum and its coordinate factors, already obeys the exponential estimate in [string background valence](string-background-valence.md). It can be multiplied by the scalar conversion bound (3). No lower bound for (24) is needed; dividing by a possibly vanishing spin block would be incorrect. GSO and chirality restrictions only restrict the allowed polarization space.

The BPZ superghost ground pairing is retained at every R leg; the corresponding dual output has picture \(-3/2\). This result does not extend that unit ground pairing to a finite trace over all \(\beta_0\) or \(\gamma_0\) monomials. The restricted finite zero-mode sewing estimates remain the separate statements of [Ramond sewing](ramond-sewing-kernel.md).

The established result is the mixed scalar determinant-line and puncture conversion, including the complete global beta zero space and the specified physical ground conventions. Nonzero boundary kernels, nonlinear odd-slice transitions, unrestricted Ramond oscillator inputs, and a complete physical background map retain their own requirements. No finite-coupling SYM continuation verdict follows from this normalization theorem alone.
