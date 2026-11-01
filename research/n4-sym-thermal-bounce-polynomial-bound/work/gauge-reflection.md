# Gauge projection and spatial reflection

This note proves a compact-gauge lemma for the spatial reflection route in [reflection-local-moment.md](reflection-local-moment.md). A crossing link can be split into two half-links without changing the original physical Hamiltonian or thermal trace. The new midpoint Gauss projector is an integral of reflected squares. Consequently Gauss projection preserves an already established reflection-positive extended Gibbs functional. Scalar covariant gradients and positive Wilson magnetic terms have explicit reflected-square decompositions in this extension.

The lemma removes a gauge-projection obstacle. Reflection positivity of the complete extended gauge–Yukawa Hamiltonian still requires the appropriate fermion crossing and onsite reflection algebra. It does not follow from the gauge lemma alone.

## One crossing link

Let $G$ be compact with normalized Haar measure. Orient a crossing link from a minus-side vertex to a plus-side vertex, and write its group element as

\[
U=U_-U_+.
\tag{1}
\]

The half-link $U_-$ runs from the minus vertex to a new midpoint, and $U_+$ runs from that midpoint to the plus vertex. Define

\[
(Wf)(u_-,u_+)=f(u_-u_+),
\qquad
W:L^2(G)\longrightarrow L^2(G)\otimes L^2(G).
\tag{2}
\]

Haar invariance makes $W$ an isometry. A midpoint gauge transformation $h\in G$ acts on coordinates by

\[
(u_-,u_+)\longmapsto(u_-h^{-1},hu_+),
\]

and on wavefunctions by

\[
(R_{\mathrm{mid}}(h)\Psi)(u_-,u_+)
=\Psi(u_-h,h^{-1}u_+).
\tag{3}
\]

The image of $W$ is exactly the midpoint-invariant subspace, since the fibers of $(u_-,u_+)\mapsto u_-u_+$ are the orbits of this action. Thus

\[
P_{\mathrm{mid}}=WW^*=\int_Gdh\,R_{\mathrm{mid}}(h).
\tag{4}
\]

Let $C=-\Delta_G$ be the bi-invariant positive Casimir. Both half-link Casimirs restrict to the original one:

\[
C_-W=WC,
\qquad C_+W=WC.
\]

Therefore the electric Hamiltonian is preserved exactly by

\[
\frac\kappa2(C_-+C_+)W=W\kappa C.
\tag{5}
\]

Replacing a link by two half-links with coefficient $\kappa/2$ is not an approximation or a gauge fixing of the electric kinetic term.

## The midpoint projector is a reflected square

On the plus half define the left-regular representation

\[
(R_+(h)f)(u)=f(h^{-1}u).
\]

The antiunitary map from plus to minus half-link wavefunctions is

\[
(Jf)(u)=\overline{f(u^{-1})}.
\tag{6}
\]

For plus-side operators write $\Theta(A)=JAJ^{-1}$. Direct substitution gives

\[
(\Theta(R_+(h))f)(u)=f(uh).
\tag{7}
\]

Combining (3) and (7),

\[
\boxed{
P_{\mathrm{mid}}
=\int_Gdh\,\Theta(R_+(h))R_+(h).
}
\tag{8}
\]

Every gauge operator here is even in fermion parity. Thus no graded sign changes (8) when the model also has fermions. For several crossing links, take a product of these independent midpoint averages.

This formula also fixes a possible orientation ambiguity: both the inversion of the reflected half-link and complex conjugation in (6) are required. An arbitrary pairing of two left-regular representations would not give the midpoint gauge action.

## Original Gauss projection and physical trace

Split every crossing link for one chosen between-site reflection. Original gauge transformations at a plus vertex now act entirely on plus-half variables: the matter at that vertex, its ordinary adjacent links, and the endpoint of each attached half-link. The corresponding minus transformations are reflected copies. Let $P_+$ be the product of the original plus-vertex gauge averages. The original-vertex projector in the extended space is

\[
P_{\mathrm{vertex}}=\Theta(P_+)P_+.
\tag{9}
\]

It commutes with every midpoint projector, because left and right endpoint gauge actions on the same half-link commute. The total projector is

\[
P=P_{\mathrm{mid,all}}P_{\mathrm{vertex}}.
\tag{10}
\]

Define $H_{\mathrm{ext}}$ by substituting (1) into every original interaction and by replacing each crossing-link Casimir as in (5). This Hamiltonian commutes with the midpoint gauge actions. It also commutes with the original vertex gauge actions whenever the original Hamiltonian is gauge invariant. The product of the maps (2), together with identity maps on the untouched factors, intertwines the original physical Hamiltonian with $H_{\mathrm{ext}}$ on $P\mathcal H_{\mathrm{ext}}$.

For any original gauge-invariant observable $A$, let $A_{\mathrm{ext}}$ be its corresponding substitution. At finite volume and positive inverse temperature,

\[
\boxed{
\operatorname{Tr}_{\mathrm{phys}}(e^{-\beta H}A)
=\operatorname{Tr}_{\mathrm{ext}}
(P e^{-\beta H_{\mathrm{ext}}}A_{\mathrm{ext}}).
}
\tag{11}
\]

The identity follows from unitary equivalence of the physical subspaces; no comparison between physical and unconstrained partition functions is used.

Suppose the unprojected extended functional

\[
\omega_{\mathrm{ext}}(A)=\operatorname{Tr}_{\mathrm{ext}}(e^{-\beta H_{\mathrm{ext}}}A)
\]

is reflection positive on the chosen even plus-side algebra. Equations (8)–(10) then imply

\[
\begin{aligned}
\omega_{\mathrm{ext}}\bigl(P\,\Theta(F)F\bigr)
&=\int d\boldsymbol h\,
\omega_{\mathrm{ext}}\left(
\Theta\bigl(R_+(\boldsymbol h)P_+F\bigr)
\bigl(R_+(\boldsymbol h)P_+F\bigr)\right)\\
&\geq0.
\end{aligned}
\tag{12}
\]

The equality uses commutativity of even operators in opposite halves, not commutativity between $P_+$ and $F$ within one half. Normalizing by the positive physical partition function preserves the inequality. Thus the physical state inherits reflection positivity from this extended construction.

The half-link construction may be performed separately for each reflection plane. Every construction returns the same original physical trace by (11). A simultaneous choice of new midpoint variables for all possible chessboard reflections is unnecessary.

## Scalar crossing term

Let $D$ be a real orthogonal representation of $G$, as for real adjoint scalar components. Define midpoint-dressed scalar coordinates

\[
\widetilde q_+=D(U_+)q_+,
\qquad
\widetilde q_-=D(U_-^{-1})q_-.
\tag{13}
\]

Under reflection of the scalar as an even field and reversal of half-link orientation,

\[
\Theta(\widetilde q_+^a)=\widetilde q_-^a.
\]

The original crossing gradient term becomes

\[
\frac c2|q_--D(U)q_+|^2
=\frac c2(|q_-|^2+|q_+|^2)
-c\sum_a\Theta(\widetilde q_+^a)\widetilde q_+^a,
\qquad c\geq0.
\tag{14}
\]

The first two terms belong to the separate halves. The negative crossing term has the standard positive reflected coefficient $c$. Dressing adjoint Majorana fields by the same $D(U_+)$ gives the analogous separation of color transport in a fermion hopping term; the remaining spin matrix and graded signs must be checked separately.

## Magnetic crossing term

A nearest-neighbor plaquette cut by the reflection plane crosses it in two links. After splitting, let $L_+$ be its plus-half path between the two new midpoints, and let $L_-$ be the reflected minus-half path with the same endpoint orientation. The loop holonomy is $L_+L_-^\dagger$ up to a cyclic permutation. If $B_{ij}=(L_+)_{ij}$, then

\[
\operatorname{ReTr}(L_+L_-^\dagger)
=\frac12\sum_{ij}\left[
\Theta(B_{ij})B_{ij}
+\Theta(\overline{B_{ij}})\overline{B_{ij}}
\right].
\tag{15}
\]

Here $\Theta(B_{ij})=\overline{(L_-)_{ij}}$. Consequently a Wilson magnetic energy $c[N-\operatorname{ReTr}U_p]$ with $c\geq0$ has a reflected-square crossing decomposition. Positive sums of such terms preserve it. This statement does not extend automatically to improved actions with arbitrary loop coefficients.

The half-link electric terms in (5) belong separately to the two halves and are interchanged by reflection. Therefore the gauge kinetic term itself produces no additional crossing interaction in the extended Hamiltonian.

## Unbounded scalar and scope

The algebraic gauge lemma is exact independently of scalar unboundedness. To apply a finite-dimensional reflected-cone proof to the full Hamiltonian, first restrict each scalar coordinate vector to a ball $|q_x|\leq M$ with Dirichlet boundary conditions. This domain is invariant under gauge rotations and spatial reflections; the multiplication factors in (14) and the local Yukawa terms are then bounded. The compact gauge factors remain infinite dimensional, but their positive heat operators supply trace-class factors, and the reflected Trotter argument applies with the bounded crossing interactions. The usual expanding-domain limit removes the balls. A common massive quadratic lower bound supplies trace domination for bounded insertions at fixed volume. An unbounded observable is then approached through its positive bounded truncations.

[Osterwalder and Seiler, *Gauge field theories on a lattice*](https://doi.org/10.1016/0003-4916(78)90039-8) establish the foundational gauge–fermion positivity and physical transfer framework. Half-gauge variables also appear explicitly in [Zenkin, *Reflection positive formulation of chiral gauge theories on a lattice*](https://arxiv.org/abs/hep-lat/9205012), building on Brydges–Fröhlich–Seiler. Those references provide background; equations (2)–(15) above are the direct canonical derivation used here. They do not import a chiral-regulator continuum claim.

The remaining model-dependent requirements are reflection positivity of the extended onsite and fermion hopping algebra, a consistent family of spatial reflections and boundary conditions, and identification of the regulated continuum theory. The lemma establishes that compact gauge variables and exact Gauss projection need not be left as an additional formal gap once those requirements are met.
