# RR background on an AdS momentum slice

**Correction:** the scalar tensor calculation below omits the [same-chirality connection mode](same-chirality-connection.md). Its separate current and frame formulas remain components, but the expression labelled the complete raw background is superseded. The added RR scalar term is $4R_{MN}p^Mp^N/(9q)$, equal to $16k/9$ on the product AdS momentum slice; see [the Ramond derivation](rr-connection-mode.md).

The subsequent [product-gauge calculation](rr-product-gauge.md) removes the coordinate anisotropy responsible for the nonconstant scalar expression below by an explicit harmonic, divergence-free cubic diffeomorphism. In that representative the scalar raw metric coefficient is constant on $p_S=0$, but its [off-packet image](rr-offpacket.md) is nonzero. The split-coordinate formulas here remain valid in their stated frame; their momentum dependence is no longer the unresolved obstruction. The remaining dynamical task is the enlarged coupled scalar channel.

The specified raw RR background operator can now be compressed beyond rest on the full timelike slice with vanishing sphere momentum. The intrinsic current part becomes independent of the AdS momentum after the mixed and two self-null backgrounds are added. The frame part retains explicit momentum dependence. This separates an actual cancellation from the remaining scalar-action identification.

Set $p_S=0$, $q=-p^2>0$, and

\[
P_A^{MN}=\eta_A^{MN}+\frac{p^Mp^N}{q},\qquad
P_S^{MN}=\delta_S^{MN},\qquad P_T=P_A+P_S,
\]

\[
\mathcal H^{MN}=\frac{20}{81}P_A^{MN}+\frac{97}{81}P_S^{MN},
\qquad \mathcal R^{MN}=-P_A^{MN}+P_S^{MN}.
\tag{1}
\]

Here $\eta_A$ is the five-dimensional AdS tangent metric, including time. These tensors are momentum tensors, not spacetime metric perturbations.

## Fixed-dual derivative tensor

The residual $SO(4)\times SO(5)$ invariance at massive rest, together with AdS Lorentz covariance, transports the two known boost Hessians throughout this slice. The selected canonical $B\otimes B$ ket is homogeneous of degree one in $p$, while its dual is of degree minus one. Its second derivative therefore has no radial contraction. The exact fixed-dual tensors are

\[
\boxed{v\partial^P\partial^Qu
=\frac{\mathcal H^{PQ}-P_T^{PQ}}q,}
\tag{2}
\]

\[
\boxed{v\mathsf J^{PM}_{\rm tot}\partial^Qu
=-\frac{p^P\mathcal H^{MQ}-p^M\mathcal H^{PQ}}q.}
\tag{3}
\]

At rest, (2) gives $(h_i-1)/m^2$ in the spatial directions and zero normal Hessian, exactly the fixed-energy result in the self-null calculation. Equation (3) gives $-h_i/m$ for $(P,M,Q)=(0,i,i)$ and zero for rotation-boost entries. These rest tensors have no other invariant components. Applying the product-group transformation to both the section and its canonical dual proves (2)–(3) at any $p_A$ on the slice. Derivatives in the sphere directions are included at $p_S=0$; the statement does not require a continuation of the unknown scalar wavefunction away from that slice.

For an arbitrary constant background Hessian $H_{PQMN}$ in the established raw operator, define

\[
A_{PQ}=\frac12H_{PQMN}p^Mp^N,
\qquad
C_H=H_{PQMN}p^Pp^N\mathcal H^{MQ}.
\tag{4}
\]

The local frame multiplication functions follow directly from (2)–(3):

\[
\boxed{Z_{\rm frame}^{\rm can}
=\frac{C_H-A:\mathcal H-A:P_T}{q},
\qquad
Z_{\rm frame}^{\rm eq}=\frac{C_H-A:\mathcal H}{q}.}
\tag{5}
\]

The second expression uses the explicit equation similarity in [rr-equation-frame.md](rr-equation-frame.md). Its shift $A:P_T/q$ is retained, rather than confusing the two action pairings.

## Full current tensor

The spatial-current trace and the newly retained boost trace give

\[
\begin{aligned}
v\mathsf J_L^{PM}\mathsf J_R^{QN}u
={}&\frac12\left(\mathcal R^{PQ}\mathcal R^{MN}
-\mathcal R^{PN}\mathcal R^{MQ}\right)\\
&+\frac{77}{324q}\left[
p^Pp^Q\mathcal R^{MN}-p^Pp^N\mathcal R^{MQ}
-p^Mp^Q\mathcal R^{PN}+p^Mp^N\mathcal R^{PQ}
\right].
\end{aligned}
\tag{6}
\]

The first line is the ordinary reflected $SO(9)$ index ratio $I_{128}/128=1/2$. The second line is fixed by the canonical inverse-picture cross-boost expectation $77r_i/324$. The rest rotation-boost tensor vanishes by the connected product-group symmetry; no additional invariant three-index tensor occurs. Thus (6) transports that complete rest tensor, including the terms omitted in the earlier spatial-only RR intrinsic entry.

The normal-ordered tidal quadratic in bosonic oscillators has zero RR scalar compression in this inverse-picture reduction: the dual selects the fermionic-oscillator $B\otimes B$ sector, and the bosonic operator cannot convert the other image sectors into that dual. Equations (5)–(6) consequently give the complete scalar compression of the stated raw RR metric operator on this slice. They do not compute its image outside the scalar line.

## Exact velocity dependence

The chosen TT representatives preserve rotations among the four spatial AdS directions. Set $p=(E,v,0,\ldots,0)$ without loss of generality on this slice and put

\[
u_v=\frac{v^2}{E^2-v^2}=\frac{|\mathbf p_A|^2}{q}.
\tag{7}
\]

For the two self-null Hessians together, $\mu^2=k/2$ and

\[
H^{\rm null\ sum}_{PQMN}
=-k\Pi^{(8)}_{PQ}(\delta_{M0}\delta_{N0}+\delta_{M9}\delta_{N9}).
\tag{8}
\]

Combining (8) with the mixed TT Hessian, the full frame terms are

\[
\boxed{\frac{Z_{\rm frame}^{\rm eq}}k
=\frac{346}{135}-\frac{341}{567}u_v-\frac{10}{81}u_v^2,}
\tag{9}
\]

\[
\boxed{\frac{Z_{\rm frame}^{\rm can}}k
=\frac{886}{135}+\frac{209}{1134}u_v+\frac{61}{162}u_v^2.}
\tag{10}
\]

Their difference is $-4-11u_v/14-u_v^2/2$, precisely the all-momentum similarity shift $A:P_T/(kq)$. At $u_v=0$ they recover the two local numbers already calculated separately.

The intrinsic current contraction exhibits a simpler cancellation:

| Background | Spatial-current term divided by $k$ | Boost-current term divided by $k$ |
| --- | --- | --- |
| Mixed | $-4-u_v$ | $77(4+u_v)/162$ |
| Two self-null terms | $u_v$ | $-77u_v/162$ |
| Full sum | $-4$ | $154/81$ |

Thus the full intrinsic RR scalar contribution is $-170k/81$ for every momentum on this slice, not just at rest. This result corrects the common intrinsic $-4k$ entry as explained in [rr-intrinsic-boost.md](rr-intrinsic-boost.md).

Adding it to (9) gives the raw background multiplication function in the scalar equation frame:

\[
\boxed{\frac{Z_{\rm raw\ background}^{\rm eq}}k
=\frac{1316}{2835}-\frac{341}{567}u_v-\frac{10}{81}u_v^2.}
\tag{11}
\]

The nonconstant terms in (11) show that this raw scalar compression has not yet become a minimally coupled local scalar with a constant mass. The other RR fluctuation terms, scalar-to-other-polarization image and local field/coordinate dictionary still have to be included before such a conclusion. The calculation does not infer an inconsistency of the physical theory from the nonconstant raw expression.

## Reproduction and scope

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/rr-scalar-slice.py`. The script contracts the exact constant Hessians with (1)–(6), prints the separate mixed/null/full expressions, and verifies the earlier rest frame limits. The first execution exposed a SymPy Boolean-to-Integer conversion issue; replacing it with an explicit Boolean conversion fixed the script. The completed execution exits with code zero and evaluates the non-rest formulas above exactly.

This is an exact tensor and symbolic result within the specified raw full-Lorentz operator and canonical image pairing. The finite all-momentum overlap kernel and the complementary polarization image are recorded in [rr-frame-kernel.md](rr-frame-kernel.md). Their evaluation on the full mixed packet, and the physical scalar action matching, remain the next task. No external mass value is used.
