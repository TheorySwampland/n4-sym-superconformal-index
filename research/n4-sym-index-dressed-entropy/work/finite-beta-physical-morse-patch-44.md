# A physical cycle representative containing the exact Morse disk

Date: 2026-10-25. Conditional on the exact-path Bloch hypothesis, the local Morse disk at the exact all-rank critical array can be inserted into a closed representative of the original determinant-one integration cycle by a pole-free ambient isotopy. Its coefficient as a literal oriented patch is \(+1\). The construction starts from an already proved physical cycle through the tilted triangular quantiles, rather than from an assumed local cycle at the optical array.

All regulators and physical pair factors remain unchanged. The deformation may cross vector zeros: they are zeros of the full density and do not obstruct this integral homotopy. Every side current is retained in the resulting exact period decomposition. The conclusion is not a global Lefschetz intersection number. The [boundary-degree calculation](finite-beta-truncated-ascending-boundary-degree-44.md) explains precisely how a local intersection \(+1\) can be created by crossing the boundary of a truncated ascending disk. The new deductions await independent review.

## An established physical anchor

Set \(\beta=\pi/\sqrt{15}\), \(\gamma=\pi/5\), \(p=e^{-\beta-i\gamma}\), and retain \(\delta_N=\beta/N^2\). Let \(s_i\) be the triangular midpoint quantiles and put

\[
\eta_N=\frac{\gamma}{2\beta\sqrt N},
\qquad r_i^0=e^{i\eta_N}s_i,
\qquad z_i^0=p^{r_i^0}.
\tag{1}
\]

Their trace is exactly zero at every integer rank. The [physical product-cycle theorem](finite-beta-triangular-product-cycle-28.md) supplies a fifth-periodic radial graph \(h_N\), with

\[
h_N(\theta)=k_N\theta
\quad\text{on an arc containing every }\theta_i^0=\arg z_i^0,
\qquad
k_N=\frac{\beta\cos\eta_N-\gamma\sin\eta_N}
{\gamma\cos\eta_N+\beta\sin\eta_N}.
\tag{2}
\]

Each node has angular distance at least \(\gamma/(8\sqrt N)\) from the end of that linear arc. Its complete chiral half-period clearance is

\[
\beta-\delta_N/2-
\sup_\theta|h_N(\theta+\gamma)-h_N(\theta)|
\ge\frac\beta{5\sqrt N}>0.
\tag{3}
\]

The corresponding determinant-one torus is

\[
\mathcal C_N^0:
\quad
Z_i=\exp\{h_N(\theta_i)-\overline h_N(\boldsymbol\theta)+i\theta_i\},
\qquad
\sum_i\theta_i=0\pmod{2\pi},
\tag{4}
\]

where \(\overline h_N=N^{-1}\sum_i h_N(\theta_i)\). Scaling \(h_N\) from zero to its full value is a homotopy of closed embedded cycles avoiding every pole of the full gamma product. In particular, for the original physical top form \(\Omega_N\),

\[
\boxed{
\int_{\mathbb T_{SU}}\Omega_N
=\int_{\mathcal C_N^0}\Omega_N.
}
\tag{5}
\]

This is the full finite-rank physical identity with the original \(SU(N)\), Cartan, and Weyl normalization. It holds before any local critical-point hypothesis is used. The graph's remaining arcs, rotated copies, and all mixed populations are present in \(\mathcal C_N^0\).

Let \(E:\mathbb C^{N-1}\to\{\sum r_i=0\}\) be the oriented real orthonormal trace embedding of the [Morse-period construction](finite-beta-local-morse-period-43.md). For real \(\xi\) in the indicated angular patch, equation (4) is exactly

\[
\boxed{
r=r^0+c_NE\xi,
\qquad
c_N=\frac{k_N+i}{\log p}
=-\frac{e^{i\eta_N}}
{\gamma\cos\eta_N+\beta\sin\eta_N}.
}
\tag{6}
\]

Indeed the trace average of the linear heights vanishes. Thus \(|c_N|\) is bounded above and below by fixed positive constants, and (6) is an affine, positively oriented local patch of a known Haar-homologous cycle. It has an explicit holomorphic affine extension. Any ball of angular radius \(o(N^{-1/2})\), in particular the radius \(\rho_N\) below, lies inside this patch.

## A uniform pole-free corridor to the exact array

Let \(r_*=r_{M,N}^*\) be the [exact critical array](finite-beta-conditional-all-rank-critical-array-42.md), at a fixed stage \(M\ge8\) satisfying the full physical-path Bloch hypothesis. Its optical placement and Newton correction give, for all sufficiently large ranks,

\[
\max_i|\operatorname{Im}r_i^*|\le\frac1{16},
\qquad
\max_i|\operatorname{Re}r_i^*|\le2.
\tag{7}
\]

The same bounds hold for \(r^0\), after increasing the rank threshold. The height bound follows from \(2/M^2+o_N(1)\); the real bound follows from the bounded coarse placement and its vanishing microscopic correction.

The uniform strip result in [the complete boundary-force theorem](finite-beta-triangular-boundary-force-26.md) identifies every chiral zero or pole in the additive pair coordinate: its imaginary part has modulus at least \(\sqrt{15}/4\), uniformly over \(0\le\delta\le\beta/4\). The vector factor has zeros at the integer pair differences and has no pole. In particular the complete pair density is holomorphic across those zeros on the narrower strip

\[
|\operatorname{Im}(r_i-r_j)|<\sqrt{15}/8.
\tag{8}
\]

Consider the trace-zero chart

\[
\mathscr U_N=
\left\{r:\sum_i r_i=0,\quad
\max_i|\operatorname{Im}r_i|<\frac7{32},\quad
\max_i|\operatorname{Re}r_i|<7\right\}.
\tag{9}
\]

Its pair imaginary parts are below \(7/16<\sqrt{15}/8\), so the full physical form is holomorphic on it. The map \(r\mapsto(p^{r_i})_i\) is injective on (9): a nontrivial exponential period is an integer multiple of \(1/\tau\), whose imaginary part has modulus at least \(5\sqrt{15}/4\), much larger than the total height of (9). Thus (9) is an actual chart in the determinant-one configuration space, not a formal covering sheet with unresolved overlaps.

Put \(\Delta=r_*-r^0\), \(D=\|\Delta\|_2\le C\sqrt N\), and fix \(\epsilon=1/64\). The extended center segment

\[
r^0+s\Delta,\qquad -1\le s\le2,
\tag{10}
\]

has coordinate imaginary parts at most \(3/16\) and real parts at most \(6\). Its Euclidean \(\epsilon\)-tube is compactly contained in (9), since \(3/16+1/64=13/64<7/32\). It is therefore a uniform-width pole-free corridor from the known physical patch to the exact critical point.

No ordering or reflected phase alignment is needed during this movement. Collisions and internal vector zeros are permitted in the corridor. A coherent logarithm need not exist along every intermediate center; the single-valued full physical form is the object integrated during this global deformation.

## Quantitative ambient transport

The [signed patch-gluing theorem](finite-beta-signed-patch-flux-gluing-44.md) constructs the required compactly supported smooth real ambient isotopies and records their currents. The useful translation can be made polynomially conditioned.

For \(D\ge4\epsilon\), view the trace space as a real Euclidean space, set \(e=\Delta/D\), and decompose \(r-r^0=s e+y\), \(y\perp_{\mathbb R}e\). Choose smooth cutoffs \(\chi=1\) on \([-1/4,5/4]\), supported on \([-1,2]\), and \(\psi=1\) on \(\|y\|\le\epsilon/4\), supported on \(\|y\|<\epsilon\). The autonomous vector field

\[
V(r)=\Delta\,\chi(s/D)\psi(y)
\tag{11}
\]

is supported in the protected cylinder from (10). Its flow fixes \(y\), and its longitudinal equation is
\(\dot s=D\chi(s/D)\psi(y)\). The longitudinal derivative is bounded by \(e^C\), while the transverse derivative is at most \(CD/\epsilon\). Thus the flow and its inverse have derivative norm at most

\[
C(1+D/\epsilon)=O(\sqrt N).
\tag{12}
\]

On the entire complex Euclidean ball of radius \(\epsilon/4\) about \(r^0\), it is exactly the translation \(r\mapsto r+t\Delta\). The case \(D<4\epsilon\) uses a fixed-radius bump and has a uniform bound. The ambient map is smooth real away from its central core; it is not claimed to be a nontrivial compactly supported holomorphic map.

After translation, align the local complex frame \(c_N I\) with the Takagi frame \(T_N\) from the Morse theorem. A polar path for \(T_N/c_N\) has norm bounded by a fixed-stage constant, inverse bounded polynomially, and logarithmic velocity \(O_M(\log N)\). Cutting off its linear velocity in a fixed small protected ball gives an ambient flow with polynomial derivative bounds and the exact prescribed linear action on the tiny patch. Finally use the small affine-to-Morse isotopy from [the local-chain theorem](finite-beta-local-morse-chain-isotopy-43.md).

The complete deformation therefore has geometric volume distortion at most \(\exp[O_M(N\log N)]\). This is a bound on geometric conditioning, not a bound on the action or on cancellation of its side periods.

## An actual representative with the Morse patch

Set \(d=N-1\), \(L=1+\log N\), and use

\[
\rho_N=\rho_MN^{-7/2}L^{-3}
\tag{13}
\]

from the local Morse theorem. The initial patch is

\[
P_N^0=\{r^0+c_NE\xi:\xi\in\mathbb R^d,\ \|\xi\|\le\rho_N\}
\subset\mathcal C_N^0.
\tag{14}
\]

The successive ambient maps above carry it to the exact oriented Morse disk

\[
D_N^{\rm Mor}
=\{r_*+ET_NG_N(x):x\in\mathbb R^d,\ \|x\|\le\rho_N\}.
\tag{15}
\]

Both disks use the standard parameter orientation; the transport does not replace a complex determinant by its absolute value. The entire physical representative is carried along with the patch. Consequently there exists a closed embedded cycle \(\widetilde{\mathcal C}_{M,N}\), isotopic to \(\mathcal C_N^0\) in the full pole complement, such that

\[
\boxed{
D_N^{\rm Mor}\subset\widetilde{\mathcal C}_{M,N}
\text{ with oriented patch coefficient }+1,
\qquad
\int_{\mathbb T_{SU}}\Omega_N
=\int_{\widetilde{\mathcal C}_{M,N}}\Omega_N.
}
\tag{16}
\]

The image agrees with the Morse disk on a slightly larger neighborhood of its center. Thus sufficiently small local intersection tests see exactly that descending patch, with no other portion of the representative through the critical point.

Equation (16) is a finite-rank physical-chain statement at every sufficiently large integer rank. The only spectral condition is the one already used to obtain \(r_*\) and its Morse chart. No further graph interpolation criterion is imposed on the exact critical coordinates.

## Exact period decomposition with every side current

Write \(\mathcal C_N^0=P_N^0+R_N^0\). Let \(\mathcal H_N\) be the concatenated patch homotopy and orient its side current \(\Sigma_N\) by

\[
\partial\mathcal H_N
=D_N^{\rm Mor}-P_N^0+\Sigma_N.
\tag{17}
\]

Since the complete physical form is holomorphic throughout the deformation, Stokes' theorem gives the exact identity

\[
\boxed{
\int_{\mathbb T_{SU}}\Omega_N
=\int_{D_N^{\rm Mor}}\Omega_N
+\int_{R_N^0+\Sigma_N}\Omega_N,
\qquad
\partial(R_N^0+\Sigma_N)=-\partial D_N^{\rm Mor}.
}
\tag{18}
\]

The companion gluing theorem identifies this current with the actual transported complement up to its explicit homotopy boundary. Intermediate caps cancel under concatenation. Equation (18) retains the original graph complement, the translation wall, the frame-change wall, and the final small Morse-isotopy wall.

The first term is the proved nonzero signed local period, with its complete normalization:

\[
\int_{D_N^{\rm Mor}}\Omega_N
=\frac{[\tau I_1(\delta_N)]^d}{N!\sqrt N}
 e^{A_N(r_*)}\det T_N Z_d(\rho_N)
[1+O_M(N^{-1})].
\tag{19}
\]

The main [critical-action theorem](finite-beta-complete-critical-action-43.md) supplies its leading quadratic action. It does not estimate the second term in (18).

There is a concrete reason the larger walls cannot be discarded. For the equal-parameter-radius patch chosen in (14), the translated physical tangent disk at \(r_*\) has period

\[
\frac{[\tau I_1(\delta_N)]^d}{N!\sqrt N}
 e^{A_N(r_*)}c_N^d\operatorname{Vol}(B_{\rho_N}^{\mathbb R})
[1+o_M(1)].
\tag{20}
\]

The ratio of (19) to (20) has modulus
\(N^{-N+1/2}e^{O_M(N)}\), by the full Hessian determinant estimate. Its frame-change side current is their exact signed difference and therefore carries the leading period of (20). It has the same \(N^2\) action rate, although its geometric normalization is only \(O_M(N\log N)\). This statement concerns this explicit surgery; it is not an invariant obstruction to every differently scaled choice of patch.

## Local degree versus global incidence

The [truncated ascending-disk theorem](finite-beta-truncated-ascending-boundary-degree-44.md) sharpens the distinction in (16). The original unitary cycle is disjoint from a sufficiently small ascending disk at \(r_*\): the exact array has nontrivial radial moduli. The representative in (16) has local descending/ascending intersection \(+1\). Any homotopy producing this change must cross the boundary of the truncated ascending disk with the explicitly computed algebraic count. The local intersection is therefore not invariant under the very deformation used to insert the patch.

A completed ascending chain would need its exterior intersection or end contribution included. The forced boundary crossing is precisely where that missing data enter. Thus literal containment with coefficient \(+1\), the nonzero local period, and the original-cycle period identity (18) are all established, while the global Lefschetz coefficient and cancellation against the retained complement remain undetermined.
