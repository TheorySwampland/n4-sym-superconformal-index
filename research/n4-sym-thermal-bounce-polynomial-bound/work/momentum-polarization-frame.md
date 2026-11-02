# Momentum-dependent polarization frame

An explicit rotationless boost section fixes the spatial polarization derivatives of the first massive NSNS scalar components. In this section the mixed TT background produces zero additional local multiplication term at rest from the spatial boost-frame derivatives, including the momentum dependence of the physical AdS/Sphere reflection. The induced connection and reflection Hessian are nonzero and remain in the differential operator. This calculation does not determine the normal off-shell derivatives or the full canonical RR frame.

## Rotationless section

Let $p=(E,\mathbf p)$ lie on the positive massive shell, $E=\sqrt{m^2+\mathbf p^2}$. A physical vector frame is

\[
e_i^0(p)=\frac{p_i}{m},\qquad
e_i^j(p)=\delta_{ij}+\frac{p_ip_j}{m(E+m)},\qquad i,j=1,\ldots,9.
\tag{1}
\]

It obeys $p\cdot e_i=0$ and $e_i\cdot e_j=\delta_{ij}$. At rest its nonzero jets are

\[
\partial_a e_i^0=\frac{\delta_{ai}}m,\qquad
\partial_a\partial_b e_i^j
=\frac{\delta_{ai}\delta_{bj}+\delta_{bi}\delta_{aj}}{2m^2}.
\tag{2}
\]

The physical vector projector $P^{MN}=\eta^{MN}+p^Mp^N/m^2$ therefore has

\[
\partial_aP^{0i}=\frac{\delta_{ai}}m,\quad
\partial_a\partial_bP^{00}=\frac{2\delta_{ab}}{m^2},\quad
\partial_a\partial_bP^{ij}
=\frac{\delta_{ai}\delta_{bj}+\delta_{bi}\delta_{aj}}{m^2}.
\tag{3}
\]

The $44$ and $84$ projector jets follow by differentiating

\[
\Pi_{44}^{MN;RS}=\frac12(P^{MR}P^{NS}+P^{MS}P^{NR})-\frac19P^{MN}P^{RS},
\qquad
\Pi_{84}=P\wedge P\wedge P.
\]

Thus no momentum-independent transverse projector is being assumed.

The corresponding spin boost is

\[
S(p)=\sqrt{\frac{E+m}{2m}}
\left(1+\frac{\Gamma^0\Gamma^ip_i}{E+m}\right),
\qquad
\partial_aS(0)=\frac{\Gamma^{0a}}{2m},\quad
\partial_a\partial_bS(0)=\frac{\delta_{ab}}{4m^2}\mathbf1.
\tag{4}
\]

Together with (3), this supplies the algebraic jets of the transverse gamma-traceless vector-spinor projector. Converting these raw jets into the RR dual-picture canonical Gram is a separate step; (4) is not a substitute for that conversion.

## Induced connection

The vector-frame connection is

\[
(A_a)_{ij}=e_i\cdot\partial_a e_j
=\frac{\delta_{ia}p_j-p_i\delta_{ja}}{m(E+m)}.
\]

For any physical $SO(9)$ representation $\rho$, it acts as

\[
\boxed{A_a^{(\rho)}
=\frac{\sum_b p_b\rho_*(J^{ab})}{m(E+m)},\qquad
A_a(0)=0,\quad
\partial_bA_a(0)=\frac{\rho_*(J^{ab})}{2m^2}.}
\tag{5}
\]

Its rest curvature is $F_{ab}(0)=-\rho_*(J^{ab})/m^2$. The vanishing of the connection at one point does not mean that the physical polarization bundle is flat.

## Physical reflection

Split the spatial momenta into $p_A=(p_1,\ldots,p_4)$ and $p_S=(p_5,\ldots,p_9)$. The physical untwisting reflects the four AdS directions orthogonal to the AdS projection of the momentum. In spacetime notation it is

\[
\mathcal R_{\rm phys}(p_A)
=1-2\left(\Pi_A+\frac{p_Ap_A^\flat}{M_A^2}\right),
\qquad M_A^2=m^2+|p_S|^2.
\tag{6}
\]

Here $p_A$ in (6) includes the time component. This is the momentum-dependent AdS/Sphere reflection underlying the BMP untwisting, rather than a fixed Euclidean reflection on ambient indices.

Pulling (6) into the boost frame (1) gives

\[
\boxed{R_{\rm little}(p)
=R_0+\frac1{m^2}\sum_{a=1}^4\sum_{s=5}^9
p_ap_s(E_{as}+E_{sa})+O(|p|^4),\qquad
R_0=\operatorname{diag}(-1_4,+1_5).}
\tag{7}
\]

All first derivatives and all same-block second derivatives vanish. The mixed derivative is $(E_{as}+E_{sa})/m^2$. An exact expression checks the jet: put $A=|p_A|^2$, $B=|p_S|^2$, $D=m(E+m)+B$, and $H=(E+m)^2(m^2+B)$. Then

\[
R_{ab}=-\delta_{ab}+\frac{2Bp_ap_b}{H},\quad
R_{st}=\delta_{st}-\frac{2Ap_sp_t}{H},\quad
R_{as}=\frac{2Dp_ap_s}{H}.
\]

The conjugating little-group rotation is generated at this order by $\sum_{a,s}p_ap_sJ^{as}/(2m^2)$. Consequently

\[
\partial_a\partial_s\rho(R_{\rm little})(0)
=\frac{\rho_*(J^{as})\rho(R_0)}{m^2}.
\tag{8}
\]

For the spin lift $R_{0,\rm spin}=\Gamma^{1234}$, this becomes $\Gamma^{as}R_{0,\rm spin}/(2m^2)$.

## NSNS scalar Hessian

Let $u_{44}(p)$ and $u_{84}(p)$ be the normalized closed scalar tensors obtained from (1) and the physical reflection (7). Their ambient tensor pairings use the Lorentz metric. At rest, a first boost derivative inserts one time index. Its norm is negative in that ambient pairing; replacing it by a Euclidean tensor norm would give the wrong sign.

The chiral symmetric-traceless tensor has two vector indices and the three-form has three. Their normalized marginal traces are isotropic. The two chiral sides therefore give

\[
\langle\partial_a u_{44},\partial_bu_{44}\rangle
=-\frac{4}{9m^2}\delta_{ab},\qquad
\langle\partial_a u_{84},\partial_bu_{84}\rangle
=-\frac{2}{3m^2}\delta_{ab}.
\tag{9}
\]

The first scalar overlaps vanish. Differentiating the normalized Lorentz pairing, and using the fact that (8) has zero scalar expectation, gives

\[
\langle u_R,\partial_a\partial_bu_R\rangle
=\frac{g_R}{m^2}\delta_{ab},\qquad
g_{44}=\frac49,\quad g_{84}=\frac23.
\tag{10}
\]

For example, the chiral $44$ trace follows from $\sum_j(\Pi_{44})_{aj;aj}/44=1/9$; there are two possible time-index positions. For the exterior state, the probability that a fixed index occurs in an ordered triple is $3/9$. Left and right first-derivative images are orthogonal because the time index occurs on different chiral tensor factors.

## Mixed TT contraction

Use the actual Hessian $H_{PQMN}$ of [konishi-background-insertion.md](konishi-background-insertion.md). The raw center-of-mass operator, with $x$ to the left of $p$, contains

\[
-\frac12H_{PQMN}x^Px^Qp^Mp^N
+iH_{PQMN}x^Qp^N J_{\rm tot}^{PM},
\tag{11}
\]

in addition to the already separated current and tidal pieces. In spatial momentum coordinates, $x^a=i\partial_{p_a}$. Keep the derivatives of both $p^Mp^N$ and the physical frame when (11) acts on $u_R(p)F(p)$.

At rest, the local multiplication coefficient generated by these spatial derivatives vanishes. The separate contractions are

\[
\begin{aligned}
\text{kinetic frame term}:&\quad
\frac{g_R}{2}\sum_iH_{ii00}=0,\\
\text{momentum-ordering term}:&\quad
\sum_iH_{ii00}+\sum_{i,j}H_{ijij}=0,\\
\text{spin-transport frame term}:&\quad
-g_R\sum_i(H_{0ii0}-H_{ii00})
=-\frac{g_Rk}{10}\sum_iJ_{ii}=0.
\end{aligned}
\tag{12}
\]

Here $H_{ii00}=-kJ_{ii}/35$ and $H_{0ii0}=kJ_{ii}/14$. The physical reflection Hessian (8) also gives zero in the principal term, because it has only AdS/Sphere mixed indices whereas $H_{as00}=0$.

Thus, in this explicit on-shell rotationless section,

\[
\boxed{\delta W^{\rm local}_{\rm spatial\ frame}(0)
\big|_{44,84}=0.}
\tag{13}
\]

This is a finite calculated entry. It does not set the connection (5), the reflection Hessian (8), or the center-of-mass differential operator to zero. It also does not establish the corresponding RR canonical entry: the raw spin jets (4) must be combined with its chosen dual-picture image and Gram. Normal off-shell derivatives, mixed normal/spatial derivatives, and the physical wavefunction domain remain outside the on-shell spatial calculation (12).

## Reproduction

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/momentum-polarization-frame.py` for the exact TT contractions in (12), the reflection-jet algebra, and the connection-curvature sign. The result does not use a known Konishi dimension as an input.
