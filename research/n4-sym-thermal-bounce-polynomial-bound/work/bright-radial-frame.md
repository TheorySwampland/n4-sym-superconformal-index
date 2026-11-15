# Bright radial eigenframe

**Correction:** the normal eigenframe and scalar-similarity terms below are unchanged. The metric subtotal used in (8) omitted the [same-chirality connection mode](same-chirality-connection.md), which adds $8k/9$ to the bright projection. The previous $259567k/20736$ radial accounting value is therefore superseded by $277999k/20736$. The new mode also supplies actual NSNS/RR auxiliary outputs for the still-uncompleted BRST reconstruction; neither number is a physical mass.

Diagonalizing the first-order flux at each invariant energy introduces an additional calculable radial frame term. In the stated canonical rest family it is $-33k/256$. Removing the bright scalar's own first-derivative connection adds $-25k/14$ in the product TT representative. These operations are different from projecting the separately transformed RR equation with a momentum-independent bright vector.

The calculation closes the normal-to-shell eigenframe contribution. The subsequent [charge-congruence result](flux-polar-frame.md) also closes the on-shell sphere-eigenframe difference described below. The remaining task is the full second-order BRST/action reconstruction in this explicit field frame, not another evaluation of that sphere jet.

## Energy-dependent first-order eigenvector

Put $x=E/m$. The canonical scalar cubic matrix has entries $\sqrt{22}/x$ and $\sqrt{42}x$, up to its common coefficient. Its bright NSNS direction is

\[
B(x)=\cos\theta(x)|44\rangle+\sin\theta(x)|84\rangle,
\qquad
\tan\theta(x)=\sqrt{42/22}\,x^2.
\tag{1}
\]

The canonical normalized bright ket is $u_s(x)=[B(x)+sR(x)]/\sqrt2$. At $x=1$,

\[
\theta'(1)=\frac{\sqrt{231}}{16},
\quad
\langle B,B'\rangle=0,
\quad
\langle B,B''\rangle=-\frac{231}{256}.
\tag{2}
\]

The canonical $B\otimes B$ RR image component has radial degree one, so its second rest-energy derivative is zero against the fixed preimage dual. The additional normal Hessian from the NSNS direction is therefore

\[
\langle\widetilde u_s,\partial_E^2u_s\rangle_{\rm additional}
=-\frac{231}{512m^2}.
\tag{3}
\]

The product TT principal symbol has $A^{00}=2km^2/7$. Contracting (3) yields

\[
\boxed{\delta Z_{\rm radial\ eigenvector}=-\frac{33}{256}k.}
\tag{4}
\]

At rest, $A^{0i}=0$ and $B^0=0$, so there is no additional normal/spatial cross term or spin term from (1). The tangent first derivative of the radial coefficient is zero there, while its scalar second tangent overlap is proportional to $\langle B,B'\rangle=0$. This statement concerns the radial extension (1), not the separate physical variation of the flux under a sphere-directed boost.

## Bright scalar connection

The normal variation of $B(x)$ has zero first overlap. The RR component carries one half of the bright norm and has fixed-dual overlap $-p^P/q$, $q=-p^2$. Hence the radial family has

\[
a^P_{\rm bright}=-\frac{p^P}{2q},
\qquad
\mathcal U_{\rm bright}=A\partial^2-\frac{Ap}{q}\partial+Z.
\tag{5}
\]

Use the equation similarity $F=(m^2/q)^{1/4}\varphi$. Its finite change is

\[
\boxed{\Delta Z_{\rm bright}
=\frac{\operatorname{tr}_\eta A}{2q}
+\frac{3A(p,p)}{4q^2}.}
\tag{6}
\]

For the product TT background at rest, $\operatorname{tr}_\eta A/q=-4k$ and $A(p,p)/q^2=2k/7$, giving

\[
\boxed{\Delta Z_{\rm bright}=-\frac{25}{14}k.}
\tag{7}
\]

This is not one half of the separate RR shift $-26k/7$: projection and the connection-removing similarity do not commute. The difference is $k/14$. The scalar equation similarity also changes the action pairing by $(m^2/q)^{1/2}$; its effect cannot be represented as an independent physical curvature interaction.

## Derived radial subtotal

Starting with the canonical bright metric expectation $19231k/9072$, the normal eigenvector and radial scalar reductions give

\[
\frac{19231}{9072}k-\frac{33}{256}k-\frac{25}{14}k
=\frac{4255}{20736}k.
\tag{8}
\]

The known kinematic expectation is $10k$, and the full round four-point expectation is $37k/16$. Thus the completely specified **radial-family** accounting value is

\[
\boxed{\left(10+\frac{37}{16}+\frac{4255}{20736}\right)k
=\frac{259567}{20736}k.}
\tag{9}
\]

Equation (9) is not labelled a physical mass. Its radial continuation is specified, and the subsequent charge-congruence proof identifies the required on-shell sphere transport. The full off-shell BRST and picture-compatible scalar-action reconstruction has not yet been performed.

## Closed sphere jet

At rest, the full product TT symbol contains $A^{ii}=-2km^2/5$ and $B^i=-4kmJ^{0i}_{\rm tot}/5$ for every sphere direction $i=5,\ldots,9$. The possible difference between the true first-order bright section on branch $\sigma=\pm1$ and the radial/boost section would contribute

\[
\boxed{\Delta Z_{\rm sphere\ eigenframe}
=\sum_{i=5}^9\left[
-\frac{2km^2}{5}\langle\widetilde u_\sigma,\partial_{p_i}^2\delta u\rangle
-\frac{4km}{5}\langle\widetilde u_\sigma,J^{0i}_{\rm tot}\partial_{p_i}\delta u\rangle
\right]_{p=p_*},}
\tag{10}
\]

with the corresponding dual/connection change retained if its first overlap is nonzero.

The rest-invariant fifteen-dimensional matrix alone could not determine (10), because sphere momentum need not remain in that invariant subspace. The full massive-supercharge calculation in [flux-polar-frame.md](flux-polar-frame.md) does determine it: both IIB charge factors undergo the same spinor boost, giving $S^{\mathsf T}AS=Ae^{\pm\eta\gamma_i}$ for a sphere boost. Its polar orthogonal factor remains $A$, and its unique extremal Clifford states are unchanged in the transported frame. The physical little-group reflection also remains its rest value for pure sphere boosts. Hence the two on-shell sections agree, including the first and second sphere jets. With their common chosen radial extension, (10) is zero. No value is fitted.

## Exact remaining action check

The pure coordinate/sphere-singlet pullback is completed in [product-scalar-pullback.md](product-scalar-pullback.md); it supplies no arbitrary missing mass constant. The next check is instead the full off-shell second-order fluctuation equation. In the CCY formulation, reconstruct the NSNS and RR fields $Y^{(1)}$ and $Y^{(2)}$ so that their sum with the leading state is the shifted physical scalar vertex required by the source's equation (2.33), while satisfying its full BRST equation (2.32).

Concretely, the quadratic metric insertion must be retained in all ghost and superconformal-descendant components, with the same RR picture-image representative and the same reduced-propagator/modified-four-point convention used here. One must show that eliminating those components and reconstructing the shifted vertex yields the scalar operator obtained from the projected matter coefficients, with its transformed action pairing. The work so far computes the physical projection and selected momentum derivatives; it has not constructed that complete $Y^{(2)}$ or proved this equality.

This is a definite finite-order representative/constraint problem. The physical invariant flux gap does not prove it, because it does not control the BRST auxiliary and descendant components. Nor may an unspecified contact constant be chosen to force (9) to equal a known spectrum. A proof of the reconstruction would establish what physical coefficient the present accounting represents; a failure would identify a particular missing component of the raw-to-physical dictionary.

The normal eigenframe and accounting identities are checked by `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/bright-scalar-matching.py`. The closed sphere jet uses the separate exact `flux-polar-frame.py` calculation and its charge-level proof. Neither script is a verification of the remaining full BRST reconstruction.
