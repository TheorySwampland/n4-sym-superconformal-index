# Signed flux when a physical patch is replaced

Date: 2026-10-25. A single ambient deformation matches the transported particle patch to the actual deformed complement of the physical cycle. Their signed boundary fluxes cancel exactly. The side current from translating or rotating the patch is therefore an explicit difference of complementary chains, modulo a displayed homotopy boundary; it is not an independently discardable remainder.

For the isotropic source patch and Morse disk used below, the final frame-change wall has a nonzero signed period at the same leading \(N^2\) rate as the critical action. This period is determined by its endpoint patches. Concatenating more transport segments cannot change it. The result gives an actual relative-homology matching datum, while retaining the distinction from a global Lefschetz coefficient.

The original regulator \(\delta_N=\beta/N^2\), full physical pair factor, determinant-one constraint, Cartan factor, and Weyl normalization remain fixed throughout. The exact critical array and Morse chart are the conditional results of batches 42–43. The deductions await separate independent review.

## Physical input and ambient domain

Fix an admissible stage large enough for the tube bounds below; \(M\ge8\) suffices. Let \(X_N\) be the determinant-one complex configuration space with the complete physical pole divisor removed. The physical form \(\Omega_N\) is holomorphic and closed on \(X_N\). Vector zeros are allowed in this ambient domain. No logarithm of the density is needed for the chain identities below.

The [physical-patch construction](finite-beta-physical-morse-patch-44.md) supplies a closed oriented cycle \(\mathcal C_0\), homologous to the original gauge cycle, and an affine patch
\[
P_0=\{r_\triangle+c_NE\xi:
\xi\in\mathbb R^d,\ |\xi|\le\rho_N\},
\qquad d=N-1.
\tag{1}
\]
Here \(E\) is the oriented real orthonormal trace embedding,
\[
c_N=\frac{k_N+i}{\log p},\qquad |c_N|\asymp1,
\qquad \rho_N=c_MN^{-7/2}(1+\log N)^{-3}.
\tag{2}
\]
The patch comes from the linear part of the exact determinant-one product-graph representative of [batch 28](finite-beta-triangular-product-cycle-28.md). It is a patch of a known closed physical representative, not merely a chosen disk near a configuration.

The same construction verifies a constant-width pole-free tube about the center segment, and the slightly extended cylinder used below,
\[
r_t=(1-t)r_\triangle+t r_*,\qquad0\le t\le1.
\tag{3}
\]
Indeed the complete chiral poles lie outside the fixed horizontal difference strip, while both endpoints and the segment lie strictly inside it. The vector zeros encountered by a center segment cause no singularity of \(\Omega_N\). The additive trace chart is injective on this tube, so a vector field supported there defines a vector field on \(X_N\). The path length in the orthonormal trace metric is \(O_M(\sqrt N)\).

At the critical point, keep the normalized matrix \(T\) and Morse map \(G\) from [batch 43](finite-beta-local-morse-period-43.md):
\[
T^THT=-I,
\qquad
D=\{r_*+ETG(\xi):\xi\in\mathbb R^d,\ |\xi|\le\rho_N\}.
\tag{4}
\]
All orientations below are pushforwards of the parameter orientation. The form already contains the original \(1/N!\); inserting one labeled patch introduces no further permutation multiplicity.

## One ambient deformation gives matching boundaries

There is a smooth real ambient isotopy \(F_t\), supported in a compact subset of the pole-free tube and a small neighborhood of \(r_*\), which sends \(P_0\) to \(D\). It can be made explicit in three stages.

For translation, let \(\Delta=r_*-r_\triangle\), \(\mathfrak d_N=\|\Delta\|\), and, when \(\mathfrak d_N\ge4\epsilon\), write the real orthogonal decomposition
\(z-r_\triangle=s e+y\), where \(e=\Delta/\mathfrak d_N\) and \(y\perp e\). Here \(\epsilon>0\) is a fixed small cylinder radius. Choose \(\chi=1\) on \([-1/4,5/4]\), supported in \([-1,2]\), and a radial bump \(\psi=1\) on \(|y|\le\epsilon/4\), supported in \(|y|\le\epsilon\). Use the autonomous real vector field
\[
V(z)=\Delta\,\chi(s/\mathfrak d_N)\psi(y).
\tag{5}
\]
The transverse coordinate \(y\) is constant along the flow, and \(q=s/\mathfrak d_N\) solves \(\dot q=\chi(q)\psi(y)\). Its derivatives with respect to \(q(0)\) and \(\psi\) are bounded by absolute constants for \(|t|\le1\). Hence the flow and inverse have differential norm at most \(C_M(1+\mathfrak d_N/\epsilon)=O_M(\sqrt N)\). On the tiny patch, \(\psi=1\) and the trajectory stays where \(\chi=1\), so the flow is exactly \(r_\triangle+c_NE\xi\mapsto r_t+c_NE\xi\). Outside the compact cylinder it is the identity. If \(\mathfrak d_N<4\epsilon\), a fixed-radius bump translation has an \(O_M(1)\) differential bound.

The extended cylinder remains pole-free. For example, at the admitted large-rank stages the two endpoint imaginary parts are at most \(1/16\). Centers with \(-1\le s/\mathfrak d_N\le2\) then have imaginary parts at most \(3/16\); adding transverse radius \(\epsilon=1/64\) leaves them below \(7/32\). The pair differences remain strictly inside the complete-source pole-free strip. The injective additive chart and bounded real-coordinate range are those verified in the physical-patch construction.

For the change of frame, factor
\[
T/c_N=UP
\]
by the unitary-positive polar decomposition, and choose a skew-Hermitian logarithm of \(U\) with norm at most \(\pi\). The explicit path
\[
B_t=c_Ne^{t\log U}e^{t\log P},
\qquad B_0=c_NI,\quad B_1=T,
\tag{6}
\]
has \(\sup_t\|B_t\|\le C_M\) and
\[
\|\dot B_tB_t^{-1}\|
\le\pi+\|\log P\|=O_M(\log N).
\tag{7}
\]
The last estimate uses the established singular-value bounds for \(T\). A bump extension of the linear field
\(\dot B_tB_t^{-1}(z-r_*)\) realizes (6) exactly on the patch, while its global flow has only polynomial differential growth.

Finally, in the normalized coordinate, extend
\(y\mapsto y+t[G(y)-y]\) by a radial smooth bump supported on a fixed multiple of \(B_{\rho_N}^{\mathbb C}\). Its real differential differs from the identity by \(O_M(K_N\rho_N)\), so it is a diffeomorphism and is the identity off that small ellipsoid. On the real parameter ball it gives the affine-to-Morse map exactly. Conjugating by \(ET\) puts this last stage into the physical tube.

These extensions are smooth real maps and are holomorphic on the inner regions where the prescribed patch motion is holomorphic. A nontrivial compactly supported holomorphic ambient map would be impossible by the identity theorem. Smooth ambient isotopy is sufficient for deformation of a real integration chain inside the holomorphy domain of its form.

The composition satisfies
\[
F_1(P_0)=D,
\qquad
\mathcal C_1=F_1(\mathcal C_0),
\qquad [\mathcal C_1]=[\mathcal C_0]\in H_d(X_N).
\tag{8}
\]
Its differential and inverse differential norms are at most \(N^{C_M}\). Accordingly its geometric \(d\)-volume distortion has an upper bound \(\exp(O_M(N\log N))\), which is subquadratic in the logarithm. This is a geometric upper bound, not a lower bound on a complex Jacobian or on a signed period of the complement.

## Exact signed flux identity

For a common ambient isotopy, write
\[
P_t=F_t(P_0),\qquad
R_t=F_t(\mathcal C_0-P_0),\qquad
\Gamma_t=\partial P_t=-\partial R_t.
\tag{9}
\]
Let \(V_t=\dot F_t\circ F_t^{-1}\) be its generating real vector field. Cartan's formula and \(d\Omega_N=0\) give
\[
\boxed{
\frac d{dt}\int_{P_t}\Omega_N
=\int_{\Gamma_t}\iota_{V_t}\Omega_N,
\qquad
\frac d{dt}\int_{R_t}\Omega_N
=-\int_{\Gamma_t}\iota_{V_t}\Omega_N.
}
\tag{10}
\]
Thus the patch flux is matched pointwise in deformation time by the actual physical complement. No estimate of an absolute density along the center path is used.

Equivalently, let \(H_P\) and \(H_R\) be the patch and complement prisms, with induced side orientation \(\Sigma\) specified by
\[
\partial H_P=P_1-P_0+\Sigma.
\tag{11}
\]
Because the initial boundaries are opposite, the other prism obeys
\[
\partial H_R=R_1-R_0-\Sigma.
\tag{12}
\]
Consequently the side current is expressed by known chains as
\[
\boxed{
R_1-R_0=\Sigma+\partial H_R,
\qquad
\int_\Sigma\Omega_N
=\int_{P_0}\Omega_N-\int_{P_1}\Omega_N
=\int_{R_1}\Omega_N-\int_{R_0}\Omega_N.
}
\tag{13}
\]
The first equality is an identity of chains, with every boundary retained. The last two equalities are exact signed identities for the complete physical form.

Apply this to the three stages above. Since \(P_1=D\),
\[
\boxed{
\int_{\mathcal C_{\rm original}}\Omega_N
=\int_D\Omega_N+\int_{R_1}\Omega_N,
\qquad
R_1=F_1(\mathcal C_0-P_0),\quad \partial R_1=-\partial D.
}
\tag{14}
\]
This supplies an actual complementary chain. It does not replace its signed integral by a bound or infer that the first term survives the sum.

## Concatenation and the relative class

For a subdivision of deformation time, sum (11) over its pieces. Every intermediate patch appears twice with opposite signs, so
\[
\partial\Bigl(\sum_j H_{P,j}\Bigr)
=P_{m final}-P_{m initial}+\sum_j\Sigma_j.
\tag{15}
\]
The same cancellation holds for the complement prisms. In particular, adding more intermediate affine patches changes the representation of the wall but not its total signed period.

The matching rule also applies to a partition of the entire physical cycle. If neighboring initial pieces share a face, the same ambient flow transports that face identically from both sides, with opposite orientations. Their wall currents cancel exactly, including all corner subdivisions. Independently chosen patch transports need not agree on the shared face; equal endpoint locations or equal leading action rates do not supply that missing chain equality. The common flow in (9) enforces the required matching.

Let \(\Gamma=\partial D\). The final complement is a concrete relative cycle in \((X_N,\Gamma)\), and
\[
\boxed{
j_*[\mathcal C_{\rm original}]=[D]+[R_1]
\quad\text{in }H_d(X_N,\Gamma),
\qquad
\partial[R_1]=-[\Gamma].
}
\tag{16}
\]
For \(d=1\), interpret the last expression in reduced degree-zero homology. The disk has its literal oriented coefficient \(+1\) in this representative. Equation (16) is the available global-to-local matching datum: the physical absolute class fixes the complementary relative class once the final disk is fixed.

The datum is independent of the chosen admissible transport. If two compact ambient isotopies have the same initial physical cycle and the same final disk, their final complements differ by an absolute boundary, so their signed periods agree. More generally, two patch homotopies with the same endpoint patches have side currents differing by a homotopy boundary. A closed transport circuit therefore has zero net side period. There is no freedom to tune away a nonzero wall period by concatenating additional protected path segments while holding the endpoint patches fixed.

## An explicit nonzero frame-change wall

For the chosen isotropic parameter ball, stop after translating its center and write
\[
P_c=\{r_*+c_NE\xi:|\xi|\le\rho_N,\ \xi\in\mathbb R^d\}.
\tag{17}
\]
Use the exact physical prefactor \(\mu_N\) of the [Morse-period note](finite-beta-local-morse-period-43.md), and put
\[
V_d(\rho)=\frac{\pi^{d/2}\rho^d}{\Gamma(d/2+1)}.
\]
The critical Hessian bound makes the density nearly constant on (17):
\[
\int_{P_c}\Omega_N
=\mu_N e^{A_*}c_N^dV_d(\rho_N)
\bigl[1+O_M(N^2L^2\rho_N^2)\bigr].
\tag{18}
\]
The already proved endpoint formula for \(D\) is
\[
\int_D\Omega_N
=\mu_N e^{A_*}\det T\,Z_d(\rho_N)
[1+O_M(N^{-1})],
\qquad Z_d(\rho_N)/V_d(\rho_N)=1+O(\rho_N^2).
\tag{19}
\]
The sharp complete determinant estimate gives
\[
\left|\frac{\det T}{c_N^d}\right|
=N^{-N+1/2}e^{O_M(N)}\longrightarrow0.
\tag{20}
\]
Let \(\Sigma_{\rm frame}\) include the change of frame and the final small Morse adjustment, with the orientation in (11). Equations (13) and (18)–(20) therefore prove the signed asymptotic
\[
\boxed{
\int_{\Sigma_{\rm frame}}\Omega_N
=\mu_N e^{A_*}c_N^dV_d(\rho_N)[1+o_M(1)]\ne0.
}
\tag{21}
\]
Thus this explicit wall has the same leading \(N^2\) action rate as the critical point. It is larger in modulus than the inserted Morse period by \(N^{N-1/2}e^{O_M(N)}\), a subquadratic exponential factor. The small affine-to-Morse wall from batch 43 is only the last portion of this wall; its \(O(N^{-1})\) relative bound cannot be applied to the preceding physical-frame change.

Equation (21) concerns the stated matching of two equal parameter-radius balls. It is not an invariant lower bound for every possible volume-calibrated source patch. Changing the endpoint patch changes the wall period. Holding both endpoints fixed and changing only the transport does not, by (13) and (15).

For the center-translation wall, (13) also gives the useful exact bound
\[
\left|\int_{\Sigma_{\rm trans}}\Omega_N\right|
\le\left|\int_{P_0}\Omega_N\right|
+\left|\int_{P_c}\Omega_N\right|.
\tag{22}
\]
Both endpoint integrals have their established signed local formulas. This bound does not estimate the absolute wall integral and remains valid if the center path crosses vector zeros. Cancellation between the two endpoint periods is retained exactly.

## Incidence scope

Equation (16) gives an oriented disk and a specified physical complementary relative class. It does not turn the coefficient \(+1\) of an inserted local disk into a global Lefschetz coefficient. The [truncated ascending-boundary calculation](finite-beta-truncated-ascending-boundary-degree-44.md) makes the distinction explicit: inserting that local intersection forces compensating crossing of the truncated ascending disk's boundary during the ambient deformation. A completed ascending relative cycle, whose remaining boundary is forbidden to the homotopy, is needed for an invariant global intersection number.

The signed-gluing problem at the artificial patch boundaries is therefore solved by (10)–(16). The remaining problem is the period or completed-relative-cycle geometry of the actual complement \(R_1\). Its specified boundary degree and the nonzero wall in (21) prevent treating it as absent; neither supplies a bound that excludes cancellation of the local critical period in the original physical integral.
