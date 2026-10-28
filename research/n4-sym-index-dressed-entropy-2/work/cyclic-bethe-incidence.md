# Original incidence and the cyclic period

Date: 2026-10-28. Status: precise remaining contour obligation; no incidence bound is claimed. This continuation does not recheck the completed normal spectrum.

The exact cubical-current count and generic ordinary-root count do not yet provide a bound for the integer winding coefficients of the cyclic continuous component. They bound different objects. The missing step is a controlled relative-cycle map for the actual original gauge torus, including its caps and the cleared Bethe base locus.

## What the exact cube bounds

Write $d=N-1$. The pinned complete current identity is

\[
\mathcal I_N=
\frac{\mathcal I_1^d}{N!}
\sum_{S\subseteq[d]}
\left(\prod_{i\in S}\kappa_i\right)
\left(\prod_{j\notin S}(1-\kappa_j)\right)
\int_{\mathcal C_S}\Psi_{\boldsymbol\kappa},
\]
\[
\mathcal C_S=
\sum_{T\subseteq S}(-1)^{|T|}(T_T)_*\mathcal A.
\tag{1}
\]

Here $\mathcal A$ is the original primitive product of gauge circles, not an arbitrary replacement contour. Before any localization, the sum of the absolute coefficients of the displayed translated corner tori is bounded by

\[
\boxed{
\prod_{i=1}^d
\bigl(2|\kappa_i|+|1-\kappa_i|\bigr).
}
\tag{2}
\]

For twists in a fixed compact neighborhood of one, its logarithm is $O(N)$. Thus the initial cubical assembly itself has no quadratic combinatorial cost.

The pinned mixed-intersection calculation also gives

\[
\#\{\text{generic ordinary twisted roots}\}
\le 3^{N-1}N^{N-2}.
\tag{3}
\]

This counts the ordinary fibers of the meromorphic Bethe map away from its indeterminacy. It does not assign the original current's coefficient to those points or to a continuous component.

## The physical base locus is still present

The gap in applying (3) is visible in the actual rank-three germ used by the cyclic construction. Its cleared equations are

\[
f_1=u-\kappa_1a_0(u,w)(u-w)^2,\qquad
f_2=(u-w)^2-\kappa_2b_0(u,w)w^2.
\tag{4}
\]

The point $u=w=0$ is a common cleared zero for every twist. Ordinary twisting therefore does not replace this physical base locus by a globally proper finite map.

The complete nearby group computed in [residue-group.md](residue-group.md) gives

\[
\mathscr R=
\frac{\mathcal A(\kappa_1,\lambda)}{1-\kappa_1},
\qquad
\lambda=\frac{1-\kappa_2}{1-\kappa_1},
\qquad
\mathcal A(\kappa_1,0)\ne0,
\tag{5}
\]

on an open cone of directions. Along diagonal twists, the corresponding sufficiently small local group is zero because its moving root has left the neighborhood. This is not a new counterexample: it is the already evaluated physical group, now applied to the incidence question.

The example does not prove that the original global winding coefficients are large. It does prove that a root-counting argument cannot silently omit the base-locus and cap transport, even when all local roots in one neighborhood have been grouped. The missing current is an actual feature of the original physical denominators.

## The unbounded step in the proposed estimate

After a completed localization, the cyclic contribution would pair its residual meromorphic form with a class on the normalized continuous curve, with the physical punctures and caps retained. Schematically, its integer data are coefficients of

\[
\gamma_N=\sum_\ell k_{\ell,N}\gamma_\ell.
\tag{6}
\]

The fixed genus and the finite list of residual poles bound the number of required generators. They do not determine the integers $k_{\ell,N}$.

To obtain these integers from (1), one must construct the relative transport from every original corner torus through the resolved Bethe divisors, then project its tube boundary onto the cyclic curve. Equivalently, one must bound the intersection of the original current with the corresponding dual relative chains. Neither (2) nor (3) bounds that transport map. Multiplying the number of original faces by the number of ordinary roots is therefore not yet a bound for the coefficient norm of (6).

This issue remains even though the original torus is primitive. The initial homology class is fixed; what is missing is a bound for its coordinates after the specific physical localization and cap completion. No arbitrary high-winding input contour is being substituted, and no claim that the desired bound is false is made.

## A concrete geometric route

At the exact benchmark nome,

\[
p=e^{-\beta-i\pi/5},\qquad p^{10}=e^{-10\beta}>0.
\tag{7}
\]

The isogeny

\[
\mathbb C^*/(p^{10})^{\mathbb Z}
\longrightarrow
\mathbb C^*/p^{\mathbb Z}
\]

has degree ten. On the covering elliptic curve, the unit circle is a real oval for the involution $z\mapsto1/\overline z$. Its finitely many $p$-translates are translates of that oval. Thus the actual corner tori in (1) admit a real-algebraic realization on a product cover of degree $10^d=e^{O(N)}$.

The pulled-back physical elliptic multipliers have divisor degree thirty per pair, so the row divisors still have degree $O(N)$. This gives a concrete setting in which one could try to construct a resolved relative chain of controlled complexity while retaining the original primitive contour.

That construction has not been supplied. A bound on algebraic intersection numbers or on the dimension of a homology group is not automatically a bound on the coefficients of the required relative chain. In particular, the exceptional locus represented by (4) and the physical cap attachment must be included in such a construction. No singly exponential chain bound is asserted here.

## Consequence

The [normal-spectrum theorem](cyclic-bethe-spectrum.md) and a bound for every completed residual period may be combined once the original winding coefficients are controlled. Equations (2)–(3) alone do not close that last step. The required missing input is a quantitative incidence or relative-chain theorem for the current (1), rather than another estimate of its number of summands.

The full physical current, local group, and generic root bound are read from the pinned Bethe-current closure and the current residue notes. The cover observation (7) follows from the exact benchmark phase. No new numerical calculation, spectrum verification, report edit, or independent review was performed.
