# RR directional polarization frame

The canonical dual-picture RR scalar has an anisotropic directional boost Hessian. In the explicit image frame of [projected-state-shift.md](projected-state-shift.md), its diagonal coefficients at rest are

\[
h_i:=m^2\langle\widetilde R,\partial_{p_i}^2R\rangle
=\begin{cases}20/81,&i=1,\ldots,4,\\97/81,&i=5,\ldots,9.\end{cases}
\tag{1}
\]

The dual is held at the rest momentum in this expression. The pairing is the canonical inverse-picture pairing, normalized to one, and the derivatives follow the rotationless on-shell section. It is not the raw norm of a differentiated Ramond ket.

For the raw mixed TT differential operator in [konishi-covariant-background.md](konishi-covariant-background.md), the directional-frame contribution to the rest local multiplication term is

\[
\boxed{\delta U^{\times}_{R,\mathrm{directional}}=-\frac{44}{135}k,
\qquad k=\frac{f^2}{16}.}
\tag{2}
\]

This is a contribution in the specified field frame and background representative. It is not a covariant mass or a completed scalar kinetic equation. The new nonzero term arises from a cross-chiral spin correlation that is absent in the NSNS tensor calculation.

## Inverse-picture reduction

For each chiral sector, use the image ket and its preimage

\[
U(p)=G_0(p)B=A-cB\slashed p,\qquad c=\frac{\sqrt{\alpha'}}2.
\tag{3}
\]

The closed dual is the corresponding $B\otimes B$ preimage. Lorentz-current zero modes preserve the distinction between the $A$ bosonic-oscillator sector and the $B$ fermionic-oscillator sector. Thus, when one or two Lorentz boosts act on the ket before it is paired with the dual, only its $B\otimes B$ component contributes. This selection is made before taking derivatives; replacing the full image pairing by $\langle U,U\rangle$ would not make this reduction.

More explicitly, hold the dual $B(v)$ at the rest momentum and boost only the ket. The surviving chiral matrix element is

\[
\langle B(v),\rho(\Lambda)G_0(p_0)B(w)\rangle
=-c\langle B(v),\rho_B(\Lambda)B(\slashed p_0w)\rangle.
\tag{3a}
\]

At $p_0=(m,\mathbf0)$, $\slashed p_0=-m\Gamma^0$. Strip the common rest factor $cm$ and use the invariant Dirac pairing to identify the opposite-chirality ket with the original coefficient space. If $S(\Lambda)$ denotes the spin boost and $\Lambda_V$ its vector action, (3a) becomes

\[
v^\dagger\eta_V\left[\Lambda_V\otimes
(\Gamma^0)^{-1}S(\Lambda)\Gamma^0\right]w.
\tag{3b}
\]

The vector metric $\eta_V$ is retained; on the spatial rest coefficients it is the identity. Its timelike component must still be retained when two boosts return a temporal vector index to the spatial subspace. The induced positive pairing at zero boost identifies the physical transverse coefficient space with the Euclidean $128$-dimensional gamma-traceless vector-spinor space. The analytic BPZ bra is chosen to realize this Hermitian pairing at real rest momentum and is subsequently continued analytically, as in the earlier cubic calculation. It is held fixed throughout (3a)–(3b).

A boost of the ket is transported in its Lorentz vector-spinor representation, including the momentum dependence of $G_0$. The Dirac intertwiner in the rest dual changes the sign of a spin boost when it is moved onto this transverse coefficient space:

\[
(\Gamma^0)^{-1}\Gamma^{0i}\Gamma^0=-\Gamma^{0i}.
\tag{4}
\]

Thus the infinitesimal generator in the reduced fixed-dual matrix element is the vector boost together with $-\Gamma^{0i}/2$ on the spin coefficient. Both chiral spin factors acquire this sign. Their product is positive. Equation (4), together with the $B\otimes B$ selection, is why the cross-spin coefficient below can be evaluated by a Euclidean coefficient trace of the rest reflected scalar $P\rho(R)$. The trace is a reduced kinetic pairing, not an assumption that the raw RR norm equals a Frobenius norm away from the shell. The second derivative acts on both left and right ket factors, producing the two self terms and twice their cross term; it never differentiates the rest bra.

## Gamma-traceless trace

Let $\gamma_i$ be the nine Euclidean Clifford matrices on the real $16$-component $SO(9)$ spinor, and define the orthogonal vector-spinor projector

\[
P_{ij}=\delta_{ij}-\frac19\gamma_i\gamma_j,
\qquad \operatorname{Tr}P=128.
\tag{5}
\]

The physical reflected scalar uses the reflection $r_i=-1$ on the four AdS spatial directions and $r_i=+1$ on the five sphere directions. Its spin lift $A=\gamma_1\gamma_2\gamma_3\gamma_4$ obeys

\[
A\gamma_iA^{-1}=r_i\gamma_i.
\tag{6}
\]

The combined vector and spin reflection commutes with $P$. A unit chiral spin boost has generator $\gamma_i/2$ after the rest identification, up to the common sign in (4). Its cross-chiral scalar expectation is therefore

\[
\langle K_{i,L}^{\rm spin}K_{i,R}^{\rm spin}\rangle
=\frac{r_i}{4\cdot128}\operatorname{Tr}(P\gamma_iP\gamma_i).
\tag{7}
\]

This trace can be evaluated without a choice of gamma matrices. Writing $P=1-Q$, the full vector-spinor dimension is $144$ and $\operatorname{Tr}Q=16$. The Clifford identity

\[
\sum_{j=1}^9\gamma_j\gamma_i\gamma_j=-7\gamma_i
\]

gives

\[
\begin{aligned}
\operatorname{Tr}(P\gamma_iP\gamma_i)
&=144-32+\frac{16\cdot49}{81}\\
&=128\frac{77}{81}.
\end{aligned}
\tag{8}
\]

Consequently the cross-spin expectation is $r_i77/324$.

Each chiral vector index contributes $1/9$ to a second boost overlap; the marginal vector projector is isotropic. Each chiral spin boost squares to $1/4$. Terms containing one vector boost and one spin boost have one temporal vector index and vanish against the rest dual. The two-vector cross term has a temporal index on each chiral factor and also vanishes against that dual. Combining the two self-vector terms, two self-spin terms and two cross-spin terms yields

\[
\boxed{h_i=\frac29+\frac12+\frac{77}{162}r_i
=\frac{13}{18}+\frac{77}{162}r_i.}
\tag{9}
\]

All first scalar overlaps vanish. The residual $SO(4)\times SO(5)$ symmetry makes the second scalar overlap diagonal within the two blocks. The momentum dependence of the physical reflection has only mixed AdS/sphere second jets at rest, as computed in [momentum-polarization-frame.md](momentum-polarization-frame.md). Those jets do not alter (9), and their contraction with the diagonal mixed TT principal symbol vanishes.

## Current and ket sign

The sign of the spin-transport term must be fixed before using (9). Use the current convention already fixed by

\[
P:Y^P\partial X^M:P=-\frac{\alpha'}2J_B^{PM}.
\]

Its Lorentz extension has

\[
[J^{0i},\alpha_{-1}^j]=\delta_{ij}\alpha_{-1}^0,
\qquad [J^{0i},\alpha_{-1}^0]=\alpha_{-1}^i.
\tag{10}
\]

A polarized ket is $e_M(p)\alpha_{-1}^M$, whereas the rotationless frame formula gives contravariant $e_i^0(p)=p_i/m$. Lowering that time index gives $\partial_{p_i}e_{i,0}=-1/m$. Hence the ket derivative, with the convention (10), is

\[
\boxed{\partial_{p_i}|R(p)\rangle_{p=0}
=-\frac1mJ^{0i}_{\rm tot}|R\rangle,}
\tag{11}
\]

apart from the scalar radial factor, which is constant along the shell. The spinor and image-map transport obey the same relation by Lorentz covariance. The sign can also be checked from
$e^{-\eta J^{0i}}G_0(p_{\rm rest})e^{\eta J^{0i}}=G_0(p(\eta))$ at $p_i=m\eta+O(\eta^3)$.

In particular,

\[
\langle\widetilde R,J^{0i}_{\rm tot}\partial_{p_i}R\rangle=-\frac{h_i}{m}.
\tag{12}
\]

The previous NSNS spatial-frame note displayed the opposite sign for this intermediate trace. Its final zero remains unchanged because that trace was proportional to $\sum_iJ_{ii}=0$. That zero cannot distinguish the two signs. Equations (10)–(12) fix the sign for the anisotropic RR calculation.

## Mixed TT contraction

Write $j_i=(+1,+1,+1,+1,-1,-1,-1,-1,0)$. At rest the raw mixed TT operator has

\[
A^{ii}=-\frac{km^2}{70}j_i,
\qquad
B^i=-m(H_{0ii0}-H_{ii00})J^{0i}_{\rm tot}
=-\frac{km}{10}j_iJ^{0i}_{\rm tot}.
\tag{13}
\]

The scalar RR Gram-conjugation term at this point is already known to vanish. The new directional local term is

\[
\begin{aligned}
\langle\widetilde R,A^{ij}\partial_i\partial_jR+B^i\partial_iR\rangle
&=k\left(-\frac1{70}+\frac1{10}\right)\sum_i j_ih_i\\
&=\frac{3k}{35}\left(-\frac{308}{81}\right)
=-\frac{44k}{135}.
\end{aligned}
\tag{14}
\]

The principal and spin-transport pieces are respectively $22k/405$ and $-154k/405$. There is no added multiplication term from first frame overlaps, since these vanish. The raw operator has already been put in its TT normal ordering; its momentum-ordering terms must not be added a second time.

The [normal-extension calculation](mixed-shell-normal.md) treats the distinction between spatial partial derivatives at fixed energy and the on-shell Hessian used in (1). It establishes that, for this mixed rest symbol, an on-shell-identical extension has the same local image. Thus an unspecified normal extension does not alter (14) within the fixed raw operator. This local statement leaves the nonlocal differential matching, the full-flux/self-null dictionary and the final scalar kinetic extraction open.

In particular, the self-null symbol has a nonzero spatial trace, so its conversion cannot use the mixed argument. The on-shell Hessian differs from the fixed-energy Hessian by $\delta_{ij}\partial_E/m$ at rest. In the stated image frame the raw $B\otimes B$ ket component scales as $E^3$ and its canonical factor as $E^{-2}$, leaving a nonzero radial derivative. No self-null correction is inferred from (14).

## Reproduction and scope

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/rr-boost-jet.py`. It evaluates the cross-spin traces using the existing BMP Clifford and polarization convention with Gaussian-integer arithmetic, verifies every first overlap and the two values in (1), and retains the covariant vector-ket sign in (11). The analytic trace evaluation (8) is independent of that representation.

Equations (1) and (14) are new entries of the specified field-frame transformation. Adding them to a rest-frame intrinsic subtotal does not identify a physical mass: the full differential operator must still be compared with the covariant scalar kinetic operator in the same quadratic action and background scheme. No known dimension or desired mass value enters this calculation.
