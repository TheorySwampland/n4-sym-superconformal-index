# Removing the dimension-four and higher even sectors

The rank estimate in [the branch application](residue.md) can be weakened substantially. In particular an arbitrarily large coefficient of a dimension-four term on the transfer axis need not be bounded separately. The key point is a scale comparison for the local spectral density of a spatial vector in three Euclidean dimensions. It applies to the unexpanded thermal correlator.

## The sufficient estimate

Use the component, lift and fixed-rank conventions of [the branch application](residue.md), including its real angular expansion (3). Assume the usual positive spectral decomposition of a local spatial vector under quantization along a noncompact axis, with three-dimensional Euclidean rotation covariance. This is the spin decomposition used in the [earlier screening calculation](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/spatial-screening-tensor.md). We give the density argument below, since the comparison of two scales is essential.

Fix \(R=5/6\). The following is sufficient at each coupling, with all suprema along the same unbounded sequence of ranks at that coupling.
\[
 \sup_N\sum_{\Delta,m} R^\Delta
   |\sin(\pi\Delta/2)|\,|t_{A,N}(\Delta,m)|<\infty ,
 \qquad A=1,2 ,
 \tag{1}
\]
\[
 \sup_N\left|\sum_{1\le\Delta<3,\ m}
                 i^m t_{2,N}(\Delta,m)\right|<\infty .
 \tag{2}
\]
The interval in (2) implements nearest-even rounding with ties rounded up. It can be reduced to any fixed neighborhood of 2 in that interval using (1). The identity coefficient is fixed by vacuum normalization. In writing the theorem we use the unitary four-dimensional lower bound \(\Delta\ge1\) for nonidentity local operators. If the low singlet spectrum has a uniform gap about 2, (2) follows from (1). No such all-rank gap is assumed silently.

As a consequence, no matter how many modes occur at \(\Delta=4,6,\ldots\), their coefficients do not appear in either estimate. There is **no spin dependence in the weight**. At a cluster split by small anomalous dimensions it is the distance to even dimension that matters. The conclusion is a positive common width if these bounds hold on the tail. With (1) available for every \(R<1\), one gets the entire allowed \(1/8\).

## Reduction to one unknown pole

A single logarithmic turn in \(Z\) or \(W\) multiplies the monomial in (3) of [the branch application](residue.md) by \(e^{i\pi\Delta}\), since \(m\) is even. Thus (1) bounds each branch difference in the lifted bidisc of radius \(R\). The same holds for its derivatives by compact margins. In particular it holds for the two \(f_{A,N}\) in that application.

For the spatial-transfer bound start instead with the **undifferentiated** transverse function
\[
 F_N(r)=g_{2,N}(0,r),\qquad Z=ir,\quad W=-ir,\quad \Re r>0 .
\]
A mode is \(i^m t_{2,N}(\Delta,m) r^{\Delta-6}\). Round \(\Delta\) to its nearest even integer on this line only. The error in the exponent is bounded by \(|\sin(\pi\Delta/2)|\), since \(\sin(\pi x/2)\ge x\) for \(0\le x\le1\). The sum of errors and its first derivative are polynomially bounded as \(r\to0\) on the right half-disc, uniformly in rank. Indeed integrate the dimension derivative, use \(|\arg r|\le\pi/2\), and absorb any polynomial in \(\Delta\) by a strict radius margin in (1). The possible loss of one real power from rounding is harmless. At each fixed rank, the rounded series converges with any strict margin by ordinary radial sewing.

The identity contributes \(r^{-6}\), the rounded dimension-two coefficient is bounded by (2), and all rounded dimensions at least six give even nonnegative powers. Therefore for some \(b>0\) we have
\[
 F_N(r)=H_N(r)+c_N r^{-2}+B_N(r),\qquad
 |B_N'(r)|\le C |r|^{-k}\quad(\Re r>0,\ |r|<b),
 \tag{3}
\]
where \(H_N\) is even and holomorphic in the full small disc. Both \(H_N\) and the scalar \(c_N\) may be uncontrolled across ranks. The letter \(c_N\) here denotes a Laurent coefficient, not the central charge. The reasoning below uses only (3) and the locally bounded turn differences. In particular the absolute sum (1) is sufficient and can be replaced by estimates preserving more cancellations.

## Two densities

Use the \(x_1\) transfer direction, transverse momentum \(\mathbf p=(p_2,p_3)\), Matsubara label \(n\) and screening mass \(M\). In the reconstructed \(2+1\)-dimensional vacuum the massive vector and scalar contributions at this label have nonnegative measures \(d\sigma_n(M^2)\), \(d\rho_n(M^2)\), respectively. At spatial momentum \(\mathbf k\), their Euclidean tensors, up to contact terms, have numerators
\[
 \delta_{ij}+k_i k_j/M^2,\qquad k_i k_j
\]
over \(\mathbf k^2+M^2\). Indeed the little group at rest splits the temporal component and the spatial rotation plane. Boosting the corresponding positive polarization sums gives the two displayed structures. Parity-odd polarization asymmetry does not enter a diagonal component. Contact terms make no contribution at \(\Re r>0\).

For \(E=\sqrt{|\mathbf p|^2+M^2}\), the integral over \(d^2\mathbf p/((2\pi)^2 2E)\) with normalized angular average is \(dE/(4\pi)\). At the pole \(k_1=iE\), the tangential numerator uses the average \(p_2^2=(E^2-M^2)/2\), and the normal component has the opposite reflection sign. Hence the densities at \(E>0\) for \(G_{22}\) and \(-G_{11}\), respectively, are
\[
\begin{aligned}
 w_{T,n}(E)&=\frac1{8\pi}\int_{0<M\le E}
 \left[(1+E^2/M^2)d\sigma_n+(E^2-M^2)d\rho_n\right],\\
 w_{L,n}(E)&=\frac1{4\pi}\int_{0<M\le E}
 \left[(E^2/M^2-1)d\sigma_n+E^2 d\rho_n\right].
\end{aligned}
\tag{4}
\]
For \(n\ne0\) the gap \(M\ge|\omega_n|\) applies. At \(n=0\) a null orbit can add a massless gradient, with densities proportional to \(E^2\) in ratio \(w_L/w_T=2\). To see the null restriction, the positive covariant vector form at a null momentum is invariant under the unipotent null little group. On its positive range the induced unipotent is unitary and hence the identity. The fixed vectors of the three-vector null rotation are precisely the multiples of the null momentum. Thus only the gradient polarization remains. Any spectral weight supported exactly at zero momentum drops out after a transfer derivative. These statements do not require a uniform static screening mass.

In particular, with \(w_T=\sum_n w_{T,n}\), for every \(a\ge1\)
\[
 w_T(aE)\ge \frac{a^2}{2}\,w_T(E),\qquad
 w_{L,n}(E)\le C\,w_{T,n}(2E).
 \tag{5}
\]
For the first inequality keep just the old masses and use \(E^2/M^2\ge1\) on their support. For the second compare the two integrands at the indicated energies, for example \(C=2\) suffices. Comparing the scalar weights at the **same** energy would fail at threshold. Equations (4)–(5) are statements about positive measures before any vacuum subtraction.

## Eliminating the unknown pole

Use the compactly supported \(a(t)=\varphi*\varphi(t)\) of [the transfer test](residue.md#transfer-bound-from-1), with support well inside \((-b,b)\) and \(\widehat a\ge0\), strictly positive on \([-1,1]\). Here \(a\) is a test function, not the dilation in (5). Put
\[
 M_N(L)=\int_0^\infty E\,\widehat a(E/L)w_T(E)\,dE .
\]
This is the boundary pairing of \(-F'_N\) with \(L a(Lt)\), by spectral positivity. The \(H_N\) term vanishes by oddness. The estimate of the remainder by Taylor subtraction and a right semicircle in [the transfer test](residue.md#transfer-bound-from-1) gives \(O((1+L)^{k+2})\) for \(L\ge1\), uniformly in \(N\). For \(r^{-2}=\int_0^\infty E e^{-Er}dE\), its pairing is exactly \(L^3\int_0^\infty x^2\widehat a(x)\,dx\). Therefore
\[
 M_N(4L)-64 M_N(L)=O((1+L)^{k+2}) .
\]
But a change of variables and (5) give \(M_N(4L)\ge128 M_N(L)\). Both moments are finite by the fixed-rank calculation. It follows that
\[
 64 M_N(L)\le M_N(4L)-64 M_N(L)\le C'(1+L)^{k+2}.
 \tag{6}
\]
This removes the dimension-four pole without estimating its coefficient.

The differentiated transfer densities for the two components are \(\sum_n\omega_n^2 w_{T,n}\) and \(\sum_n\omega_n^2 w_{L,n}\). Their cumulative masses below \(L\) are bounded by a constant times \(L(M_N(L)+M_N(2L))\) using \(|\omega_n|\le E\), (5) and the lower bound on \(\widehat a\). Thus both have common polynomial growth. Their Laplace transforms give exactly the alternative in item 2 of [the branch application](residue.md#main-implication). That proof and [the branch theorem](branch.md) apply, rescaling the bidisc to any fixed radius below \(R\). The choice \(0.83\) suffices by [the corridor calculation at smaller radius](rank.md#one-real-radius-and-averaged-dimension-cutoffs).

**Boundary of the result.** An \(r^{-4}\) pole gives \(L^5\) in the same test and cannot be removed by (5)–(6). Only the signed aggregate (2) is needed at that order. The principal unanswered question is the high-dimensional estimate (1), or directly its two consequences used here, in the actual plasma at arbitrarily large finite coupling. The comparison is internal to the proof. No term is subtracted from the target response.
