# Three-form flux image with its superghost descendant

**Completed picture conversion:** [flux-threeform-picture.md](flux-threeform-picture.md) now computes the full PCO image and its explicit on-shell canonical gauge transformation, with the required off-shell correction. [rr-cubic-preimage-source.md](rr-cubic-preimage-source.md) fixes the actual CCY cubic preimage coefficients; the image of its lower $bc$ blocks remains to be combined.

The constant-flux supercharge representative of the first-massive NS three-form has a nonzero first-level $\partial\phi$ companion in Ramond picture $-3/2$. Its coefficient is fixed by the charge OPE. It cancels an explicit $L_1$ defect of the matter part, and its left-right product survives the reflected scalar contraction. Thus the absence of PCOs in the defining cubic correlator does **not** imply that its Ramond preimage can be reconstructed using only matter oscillators and $bc$ ghosts.

This supplies a concrete field representative and constraint cancellation. It does not replace the canonical physical flux map, change any previous four-point result, or determine the second-order mass. The map from this charge representative to the complete CCY bracket in the chosen local-coordinate section still has to retain its ghost descendants.

## Explicit charge residue

Complexify three spatial fermion planes and bosonize them as $\psi_a^+=e^{iH_a}$, $a=1,2,3$. Complete these to five bosons with $H_a(z)H_b(0)\sim-\delta_{ab}\log z$. The timelike pair is understood by analytic continuation; the three selected planes are transverse to the massive rest momentum. A physical three-form component is

\[
V_C=c e^{-\phi}e^{i(H_1+H_2+H_3)}e^{ipX},
\qquad \frac{\alpha'p^2}{4}=-1.
\tag{1}
\]

For $\epsilon_a\in\{\pm1\}$ with the required spin-field GSO parity, define the zero-momentum charge

\[
q_\epsilon=\oint\frac{dz}{2\pi i}\,
e^{-\phi(z)/2}S_{\epsilon/2}(z),
\qquad S_s=e^{i\sum_a s_aH_a}.
\tag{2}
\]

Take $\epsilon_1=\epsilon_2=\epsilon_3=-1$. Write

\[
\tau=\frac\epsilon2+(1,1,1,0,0).
\tag{3}
\]

The superghost OPE contributes $z^{-1/2}$ and the matter spin OPE contributes $z^{-3/2}$. Their product is a double pole. Expanding the charge insertion through first order gives, in one fixed cocycle ordering,

\[
\boxed{
q_\epsilon V_C
=c e^{-3\phi/2}e^{ipX}
\left[\left(\frac{i}{2}\sum_a\epsilon_a\partial H_a
-\frac12\partial\phi\right)S_\tau\right].}
\tag{4}
\]

The bracket denotes normal ordering. The term $-\tfrac12\partial\phi$ comes from the Taylor expansion of $e^{-\phi(z)/2}$; it is not a freely chosen BRST completion. All terms in (4) are at the first massive level. The fixed common cocycle phase multiplies the entire right side and cannot change the relative coefficient.

The integrated current (2) commutes with $Q_B$: its conformal variation is a total derivative, and its supercurrent contribution has no pole at zero spacetime momentum. Consequently the complete residue (4) is BRST closed whenever (1) is. This statement concerns the full residue, not its matter part separately.

## A completed positive-mode constraint

Let

\[
D_\epsilon=\frac{i}{2}\sum_a\epsilon_a\partial H_aS_\tau.
\tag{5}
\]

The current $J_a=i\partial H_a$ obeys $[L_1,J_{a,-1}]=J_{a,0}$. Since

\[
\epsilon\cdot\tau=-\frac12,
\]

the matter contribution is

\[
L_1 D_\epsilon=-\frac14S_\tau.
\tag{6}
\]

For the superghost stress tensor $T_\phi=-\tfrac12(\partial\phi)^2-\partial^2\phi$, the weight of $e^{q\phi}$ is $h_q=-q(q+2)/2$. Using $\partial e^{q\phi}=q\partial\phi e^{q\phi}$ gives

\[
L_1\bigl(\partial\phi e^{q\phi}\bigr)=-(q+2)e^{q\phi}.
\tag{7}
\]

At $q=-3/2$, the second term of (4) therefore contributes $+S_\tau/4$. Equations (6)–(7) prove the exact cancellation

\[
\boxed{L_1\bigl(e^{-3\phi/2}D_\epsilon
-\tfrac12\partial\phi e^{-3\phi/2}S_\tau\bigr)=0.}
\tag{8}
\]

The plane wave is primary and does not alter this positive-mode calculation. The companion has zero superghost number and unchanged picture; it is an allowed first-level superghost excitation. The small-Hilbert condition also holds, since (4) contains no $\xi$ zero mode. Dropping it would leave the nonzero $c_{-1}L_1$ component of the BRST variation. This is a genuine constraint cancellation supplied by the source OPE.

## Survival in the reflected scalar

The elementary example is not removed by the Freund–Rubin scalar contraction. Use the same Clifford and charge-conjugation convention as [the first-order flux calculation](konishi-flux-mixing.md):

\[
F=C^\dagger H,\quad H=i\Gamma^{01234},\quad
P_+=\frac{1+\Gamma_{11}}2,\quad
r_i=(-1_4,+1_5).
\tag{9}
\]

For each increasing spatial triple $I=(i,j,k)$ define

\[
U_I=\Gamma^{ijk}C,\qquad r_I=r_ir_jr_k.
\]

The leading spin OPE into a Ramond ground state is proportional to $U_I$. Direct Clifford multiplication gives the new tensor identity

\[
\boxed{U_I^{\mathsf T}P_+FU_I=r_I P_+F,
\qquad
\sum_{|I|=3}r_I U_I^{\mathsf T}P_+FU_I=84P_+F.}
\tag{10}
\]

Its squared Hilbert–Schmidt norm is $84^2\times16=112896$, so the superghost-superghost component cannot cancel in the reflected scalar sum. In the raw charge normalization where a real three-fermion leading spin OPE has coefficient $2^{-3/2}$, each $\partial\phi$ coefficient contributes a further $-1/2$. Thus the unit reflected three-form tensor gives the double-superghost coefficient

\[
\frac1{\sqrt{84}}\frac1{32}
\sum_I r_IU_I^{\mathsf T}P_+FU_I
=\frac{\sqrt{84}}{32}P_+F.
\tag{11}
\]

Equation (11) is stated in this explicit charge/OPE normalization; the common closed-vertex coupling and conversion to the CCY bracket are not absorbed into it. It is not a kinetic matrix entry. Mixed matter/superghost terms accompany it in the product of (4).

## Interface with the shifted-field reconstruction

The physical map computed previously projects the charge image to the canonical gamma-traceless vector-spinor representative after picture change. The nonzero ghost descendant in (4) can coexist with that unchanged physical result. It demonstrates why a full source reconstruction needs more information than that physical projection.

In particular, [the Ramond Jordan image](rr-picture-relocation.md) describes the constrained pure-matter preimage block and its $c_0$ descendant. Equation (4) supplies a different, explicit superghost-excited block which is already generated by the constant-flux charge. It must either be transported into the same canonical field section with its BRST-exact terms recorded, or retained when evaluating the first-order state inside the quadratic bracket. Assuming that every raw preimage is positive-mode-constrained matter before this transport would miss (6).

The next equality is between the complete cubic source in the chosen CCY coordinates and this charge representative plus its specified field/gauge transformation. The present calculation neither identifies an arbitrary missing mass counterterm nor claims that the second-order shifted field has been reconstructed. It provides the actual nonzero component and one completed constraint cancellation that such a reconstruction must respect.

## Reproduction

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/flux-threeform-ghost.py`. It checks only the new rational positive-mode cancellation and the 84 triple-spin contraction in (10). It does not rerun the physical flux map or earlier Clifford closure tests.
