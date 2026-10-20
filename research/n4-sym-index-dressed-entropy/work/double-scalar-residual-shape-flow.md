# Residual projector shape flow

Continuation: [the base central-inverse identity](double-scalar-base-central-inverse.md) reduces the root-only base at arbitrary order. [The terminal signed estimate](double-scalar-terminal-inverse-signed-bound.md) controls its components with no remaining inner slot at general temperature-scale angular detuning. Nonterminal inner slots and additional postreturn seed providers remain open.

Date: 2026-10-20. The full normalized residual projector has a finite contour-operator reduction at fixed seed coordinates and fixed material primitive. Each nonempty shell term lowers the residual degree, and a guarded endpoint is the pure primitive operator \((-\rho)^r/r!\). A staircase of at most \(r\) guarded inner radii therefore removes every residual projector, with exponentially many compositions and the original factorial denominators. The coupled scalar kernel, negative pole pool, and square branches remain in each operator. The original Fourier phase is literally unchanged by this auxiliary-circle identity.

This is an algebraic and contour-operator closure, not a norm bound for its terms. In particular, a shell is not replaced by a seed-only residue sum or by a cleared full-circle period. An endpoint equal to zero requires an additional realized absorption of the marked primitive. That absorption is distinguished below from the unconditional finite closure.

The polynomial identity is from [annular attached current](double-scalar-annular-current.md). The marked normalization is [marked inner return](double-scalar-marked-inner-return.md), and the full negative-pool and square incidence are [simultaneous inverse transport](double-scalar-simultaneous-inverse-transport.md).

## Common marked derivative

Let \(S\) be the current external physical seed, including every already captured auxiliary slot with its inherited original-root marks. Let \(r\) residual auxiliary labels remain. Before evaluating any positive or negative assignment, write
\[
\mathcal C_r(C;\beta)
=\frac1{r!}P_r(C_1-\beta,\ldots,C_r-\beta),
\qquad
\beta=b+\rho,
\qquad \mathcal C_0=1.
\tag{1}
\]
Here \(\rho\) is the complete positive primitive, not a chosen anchor summand. At color or provider confluence it retains the inherited joint limit from generic contours; no separate residue limit is substituted. All products mean symmetric contour currents paired with the full physical density
\[
\Omega_r(X;S)
=Q_r(X)\prod_{i,a}Q(x_i/s_a)\,
F(S;X)\,d\mu(X),
\tag{2}
\]
with every other inherited regular factor included in \(F\). Extra marked primitive factors already outside (1) remain part of the external seed current and are not differentiated away.

The remaining auxiliary source is symmetric, and the vacuum cancellation below is applied to the complete annular current before phase or attachment assignments. A phase subdivision must retain the full face completion to recover this current.

For a common contour direction \(\Gamma\), the normalized translation identity is
\[
\boxed{
\mathcal C_r(C;\beta+\Gamma)
=\sum_{k=0}^r\frac{(-\Gamma)^k}{k!}
\mathcal C_{r-k}(C;\beta).
}
\tag{3}
\]
The smaller projector uses the first \(r-k\) outer levels. Thus
\[
D_\Gamma\mathcal C_r=-\Gamma\,\mathcal C_{r-1},
\qquad
\partial_b\partial_\rho\mathcal C_r=\mathcal C_{r-2}.
\tag{4}
\]
These are chain identities before residue evaluation. They already include the label choices and introduce no additional factorial.

For a varying common inner current \(\beta_h\), with the outer levels fixed, the exact differentiated period is
\[
\frac d{dh}\langle\mathcal C_r(C;\beta_h),\Omega_h\rangle
=
\langle\mathcal C_r(C;\beta_h),\partial_h\Omega_h\rangle
-
\langle\dot\beta_h\mathcal C_{r-1}(C;\beta_h),\Omega_h\rangle.
\tag{5}
\]
The second term contains both \(\dot b_h\) and \(\dot\rho_h\). The first contains the actual moving seed and source. At a finite crossing, (3), rather than only its \(k=1\) term, retains all simultaneous multiple captures.

## Co-moving original anchor

Move all original anchors inward by the common factor \(e^{-h}\), and move every already attached external seed slot with its original parent. If the marked primitive is transported without clipping, then
\[
S_h=e^{-h}S_0,\qquad \rho_h=e^{-h}\rho_0.
\tag{6}
\]
The residual free variables stay on their original physical contours. Changing every residual coordinate to \(x=e^{-h}y\) gives the exact co-moving representation
\[
\boxed{
\frac1{r!}
P_r\bigl(e^hC_1-e^hb-\rho_0,\ldots,
e^hC_r-e^hb-\rho_0\bigr).
}
\tag{7}
\]
The full scalar ratio kernel is now fixed. The original source is evaluated on the corresponding scaled configuration. All residual variables are changed together, so their mutual ratios are unchanged during this coordinate transformation. A residual positive provider left on a free contour is not silently changed into a captured co-moving seed.

For \(n\) original marks and the convention
\(\Phi_\lambda=\exp(-i\lambda\sum_{i=1}^n x_i)\), the actual inward motion has
\[
x_i\longmapsto x_i+\frac{ih}{2\pi},
\qquad
\Phi_\lambda\longmapsto
e^{\lambda nh/(2\pi)}\Phi_\lambda.
\tag{8}
\]
It damps the \(\lambda<0\) half-line. No whole-\(\lambda\) estimate is inferred. Captured auxiliary coordinates never enter this original trace.

The guarded outer levels may be moved back after the change of variables when they remain outside all seed and inner-slot scalar images and preserve their original ordering. The pre-expansion outer offset by \(a/2\), made before cuts and captures, supplies this room. This is an actual contour deformation of the full density, not a change of the original marks.

## Actual primitive and pair incidence

An alternative shape family clips the primitive to the part not yet absorbed by the moving inner contour. In material coordinates its effective common inner current is
\[
\beta_h=b_h+\rho_h^{\rm mat}.
\tag{9}
\]
If a direct primitive pole enters \(b_h\), the local inner increment \(+\gamma\) and primitive increment \(-\gamma\) cancel in
\[
\Gamma=\Delta b_h+\Delta\rho_h^{\rm mat}.
\tag{10}
\]
This is the exact local moving-primitive correction missing from a frozen winding prescription. Other seed poles give their actual nonzero \(\Gamma\), and their normalized coefficient is the full right side of (3).

Equation (10) alone does not realize the entire absorption. Mixed products in (1) contain both an inner slot and a primitive slot. If a primitive slot is \(x=sv\), an inner slot can cross \(q=x/o\) before the growing inner radius reaches \(x\) itself. On the equal-modulus slice, the respective radial levels are \(0\) and \(+\delta\). Such pair tubes remain even though the direct primitive pole later cancels in (10). Forward images \(tx,ux\), inverse-root providers, and every other provider in the actual negative pool remain as well.

With two positive primitive slots at \(tv,uv\), the coincident outgoing images at \(tu\,v\) retain the nonzero square residue. Neither (3) nor (5) separates them into independent color axes. Provider collisions are evaluated as grouped contour operators; a simple-pole injectivity rule is not imposed on an arbitrary higher-order collision.

Thus a long contour difference \(\Gamma\) is unconditional as a contour operator, but replacing it by a sum of seed residues requires the actual pair tubes and all transition faces. Already captured primitive factors outside (1) retain their own moving support and stopping faces. Clipping the residual \(\rho\) does not erase those factors.

If an actual absorption family is realized with all these faces, and ends with \(\rho_H^{\rm mat}=0\) and every external seed first-layer pole below \(b_H\), then the endpoint is the root-free annular period and vanishes for \(r>0\). This is a conditional endpoint statement. The present argument does not assert that the original marked primitive has already been absorbed in this way.

## Unconditional endpoint with marked primitive

Keep \(\rho\) as its original marked contour operator. Choose a genuine inner circle \(B\) such that all first-layer scalar images of both the external seed and every point of the material \(\rho\)-support lie strictly below \(B\). Keep all outer levels above \(B\), with their original guarded nesting. The source is holomorphic on the required annulus by the inherited source hypothesis.

Then the full endpoint period has the exact value
\[
\boxed{
T_r(B;S,\rho)
:=
\left\langle
\frac{P_r(C_1-B-\rho,\ldots,C_r-B-\rho)}{r!},
\Omega_r(\,\cdot\,;S)
\right\rangle
=
\left\langle\frac{(-\rho)^r}{r!},
\Omega_r(\,\cdot\,;S)\right\rangle.
}
\tag{11}
\]
To prove this, expand the projector in \(-\rho\). In the term with \(k\) primitive slots, hold those slots fixed on their actual support. All their first-layer images and all old seed images lie below \(B\). Therefore their interactions with the \(r-k\) remaining variables form a symmetric holomorphic source on the annulus. The full root-free annular identity gives
\[
\left\langle
\frac{P_{r-k}(C_1-B,\ldots,C_{r-k}-B)}{(r-k)!},
\text{that source}\right\rangle=0
\quad\text{if }r-k>0.
\tag{12}
\]
The mutual factor \(Q_{r-k}\) is retained in (12). Only \(k=r\) survives, giving (11).

This proof does not set individual annular products to zero. It also does not turn the primitive slots into separate holomorphic scalar weights: their full joint kernel and source remain in the finite operator on the right side of (11).

## Finite shell recursion

The endpoint theorem gives a degree-decreasing contour recursion without a seed-only residue replacement. It can be applied directly at fixed seed coordinates and fixed material \(\rho\); no new original-root motion is required. Previously constructed root or tube faces are external parameters paired with the same identity. Let \(B_0=b\). Choose circles \(B_1,\ldots,B_r\) such that:

- \(B_1\) is above the first-layer images of the actual external seed and the full material \(\rho\)-support.
- \(B_{j+1}>e^{2\delta_{\max}}B_j\), with strict guard, so the scalar images of every previous shell point lie below the next inner circle.
- Every \(B_j\) remains below the pre-offset outer levels and inside the accepted source domain.

Write
\[
\Theta_j=B_j-B_{j-1}.
\tag{13}
\]
The common-shift identity gives the exact first recursion
\[
\boxed{
T_r(B_0;S,\rho)
=T_r(B_1;S,\rho)
+\sum_{k=1}^r
\left\langle
\frac{\Theta_1^k}{k!}
\frac{P_{r-k}(C-B_1-\rho)}{(r-k)!},
\Omega_r
\right\rangle.
}
\tag{14}
\]
The first term is the finite primitive operator (11). In every nonempty shell term, the \(k\) shell slots become explicit external physical slots for the remaining projector. Their support is contained in \(B_0\cup B_1\). The next guard places all their scalar images below \(B_2\), so (11) applies to the next endpoint. Iterate (14), retaining the complete kernel at every step.

Every nonempty step consumes at least one residual physical label. Hence the process stops after at most \(r\) steps. Its exact final terms are indexed by
\[
k_1,\ldots,k_\ell\ge1,\qquad m\ge0,
\qquad k_1+\cdots+k_\ell+m=r,
\tag{15}
\]
and have the contour coefficient
\[
\boxed{
\frac{\Theta_1^{k_1}\cdots\Theta_\ell^{k_\ell}
(-\rho)^m}
{k_1!\cdots k_\ell!m!}.
}
\tag{16}
\]
The full original \(r\)-slot density is paired with (16). There is no residual projector and no new original mark. A shell variable is still a contour variable, not an evaluated seed residue.

There are \(2^r\) choices in (15), including the empty shell sequence and the terminal case \(m=0\). The displayed factorial denominators remain unchanged, so the coefficient mass is at most \(2^r\) with each shell and \(\rho\) kept whole. Expanding each \(\Theta_j\) into its two circles gives mass at most \(4^r\), still keeping \(\rho\) whole. No factorial coefficient growth is introduced by this closure.

If the anchored content depth is \(L\le CD\), the first guard costs \(O((L+1)\delta_{\max})\) in logarithmic radius. At most \(r\le D\) subsequent increments of size \(2\delta_{\max}\) cost \(O(D\delta_{\max})\). After the actual outer offset by \(a/2\), the whole staircase fits below every outer level under the original regime \(D\delta_{\max}\ll a\). A strict positive margin can be chosen throughout. All primitive providers remain integrated jointly when applying these guards.

## Scope of the closure

Equations (7), (11), and (14)–(16) give a finite operator mechanism for growing residual degree. It preserves the original full negative pool, mixed free-pair interactions, square residues, marked primitive, source, and Fourier character. The finite degree decrease is unconditional once the stated contour and source guards hold.

It does not bound the shell operators in (16). Their pair tubes can approach polar divisors, and a provider-only mixed product cannot replace their signed periods. The cleared full-circle estimate already available in [annular signed block](double-scalar-annular-signed-block.md) applies to an actual cleared full period; no \(\Theta_j\) in (13) has been identified with that period. In particular, the coefficient count does not establish a regulator-uniform or linearly growing norm for the full residual current.

For the original common-anchor transport, outer root endpoint curtains, height or angular transition pullbacks, and the faces of older marked prefactors remain part of the same current. The algebra above neither discards them nor proves a whole-Fourier-line bound. Its completed output is the finite shell-and-primitive representation, together with the precise distinction between the unconditional marked endpoint (11) and a separately realized zero endpoint.
