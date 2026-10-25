# Boundary degree of a truncated ascending disk

Date: 2026-10-25. A representative of the original gauge cycle may contain an oriented local descending Morse disk with coefficient \(+1\), while the original representative is disjoint from the corresponding small ascending disk. The change in their local intersection number is exactly the signed crossing of the ascending disk's boundary by the cycle homotopy. Thus the local coefficient is not an invariant global Lefschetz coefficient.

For the orientation fixed below, a change from local intersection \(0\) to \(+1\) forces boundary-crossing degree \(-1\). With the conventional intersection orientation on the induced boundary, the same number is \((-1)^N\), where the complex dimension is \(N-1\). This is a finite-rank identity and does not require a large-rank limit.

The [entry](../ENTRY.md) was reread in full. This is a new analytic deduction, with no computation or review of the preceding inverse and Morse constructions. Its physical application uses the already constructed local Morse chart; it does not require the whole gauge homotopy to avoid vector zeros. The complete physical integration form need only be holomorphic along that homotopy. Nonvanishing is required locally where its logarithm and Morse chart are used.

## Local orientation

Put \(n=N-1\). In the [local Morse chart](finite-beta-local-morse-period-43.md), write the complex coordinate as \(z=x+iy\), so the complete action is

\[
S(z)=S_* -\frac12\sum_{j=1}^n z_j^2.
\tag{1}
\]

Choose a radius whose closed coordinate ball lies in the protected chart. Let

\[
D_\rho=\{y=0,\ |x|\le\rho\},
\qquad
A_\rho=\{x=0,\ |y|\le\rho\}.
\tag{2}
\]

The first is descending and the second ascending for \(\operatorname{Re}S\). Orient \(D_\rho\) by \(dx_1\wedge\cdots\wedge dx_n\), and coorient \(A_\rho\) by the same ordered normal covectors. Thus

\[
D_\rho\cdot A_\rho=+1.
\tag{3}
\]

Relative to the usual complex orientation
\(dx_1\wedge dy_1\wedge\cdots\wedge dx_n\wedge dy_n\), the corresponding orientation of \(A_\rho\) is
\((-1)^{n(n-1)/2}dy_1\wedge\cdots\wedge dy_n\). Give \(\partial A_\rho\) its induced outward-first boundary orientation.

Define

\[
g(y)=|y|^2-\rho^2.
\tag{4}
\]

The ordered normal coorientation of \(\partial A_\rho\) compatible with its induced orientation is
\(dx_1\wedge\cdots\wedge dx_n\wedge dg\). Reversing the order to \(dg\wedge dx_1\wedge\cdots\wedge dx_n\) introduces the factor \((-1)^n\). Both conventions will be displayed explicitly.

## Boundary-intersection identity

Let \(C\) be a closed oriented real \(n\)-manifold, or an oriented cycle to which the same transverse chain argument applies. Let

\[
H:[0,1]\times C\longrightarrow X
\tag{5}
\]

be a smooth homotopy in the ambient complex configuration manifold, and write \(C_t=H(t,C)\), with its transported orientation. Orient the homotopy domain by \(dt\wedge\operatorname{or}(C)\), so its boundary is \(C_1-C_0\). Assume the endpoint cycles are transverse to \(A_\rho\), avoid \(\partial A_\rho\), and that \(H\) is transverse to \(A_\rho\) and \(\partial A_\rho\). A generic small perturbation relative to the endpoints gives these conditions whenever necessary.

Let

\[
I_t=C_t\cdot A_\rho.
\tag{6}
\]

At every point of \(H^{-1}(\partial A_\rho)\), assign the crossing sign

\[
\epsilon(q)
=\operatorname{sgn}\det D\bigl(g\circ H,x_1\circ H,\ldots,x_n\circ H\bigr)_q,
\tag{7}
\]

where the determinant uses the orientation in (5). Define \(B(H,\partial A_\rho)=\sum_q\epsilon(q)\). Then

\[
\boxed{
I_1-I_0=-B(H,\partial A_\rho)
=(-1)^{n+1}\bigl(H\cdot\partial A_\rho\bigr).
}
\tag{8}
\]

The last intersection uses the conventional orientation of \(\partial A_\rho\) specified above. The relation between the two crossing conventions is

\[
B(H,\partial A_\rho)=(-1)^nH\cdot\partial A_\rho.
\tag{9}
\]

Here \(H\cdot\partial A_\rho\) counts intersections of the parametrized homotopy chain with the boundary sphere; embeddedness of the image of \(H\) is not needed.

A direct current proof fixes the sign. The degree-\(n\) Thom current representing the cooriented disk is

\[
\alpha_\rho
=\mathbf1_{\{g\le0\}}\,
\delta(x_1)\cdots\delta(x_n)
\,dx_1\wedge\cdots\wedge dx_n.
\tag{10}
\]

It is supported on the disk and can be extended by zero outside the chart. Its differential is

\[
\begin{aligned}
d\alpha_\rho
&=-\delta(g)\delta(x_1)\cdots\delta(x_n)
\,dg\wedge dx_1\wedge\cdots\wedge dx_n\\
&=(-1)^{n+1}\operatorname{PD}(\partial A_\rho).
\end{aligned}
\tag{11}
\]

Pullback is well defined under the stated transversality. Stokes on the oriented homotopy domain gives

\[
I_1-I_0
=\int_{[0,1]\times C}H^*d\alpha_\rho
=-B(H,\partial A_\rho),
\tag{12}
\]

which proves (8).

Equivalently, \(H^{-1}(A_\rho)\) is a compact oriented one-manifold. Orient it by placing its tangent before the ordered \(x\)-normal frame in the orientation of \([0,1]\times C\). Its boundary over \(t=1\) counts \(I_1\), its boundary over \(t=0\) counts \(-I_0\), and its remaining boundary counts \(B\). The total signed boundary count is zero. This also proves the identity without distributional notation.

In particular, if the homotopy avoids \(\partial A_\rho\), then \(I_1=I_0\). The converse implication relevant here is exact: if \(I_0=0\) and \(I_1=1\), every connecting homotopy has

\[
\boxed{
B(H,\partial A_\rho)=-1,
\qquad
H\cdot\partial A_\rho=(-1)^{n+1}=(-1)^N.
}
\tag{13}
\]

Extra crossing pairs may occur, but they cannot change this algebraic total.

## Application to the original gauge cycle

Let \(r_*\) be an exact corrected array supplied under the same physical-path Bloch hypothesis as the local Morse theorem, and set \(z_i^*=p^{r_i^*}\). Consider a rank for which the configuration is off the original unit torus:

\[
\max_i\bigl||z_i^*|-1\bigr|>0.
\tag{14}
\]

For the arrays with the nontrivial triangular limit, (14) holds at every sufficiently large rank. The limiting additive distribution is not supported on the closed line \(\operatorname{Re}((\log p)r)=0\), whereas a configuration entirely on the unit torus is supported on that line in its additive lift. This already proves the needed eventual disjointness. At a fixed two-color stage there is a more direct check: a complete interior cell contains both lifts, and their actual additive positions differ by \(1+o_M(1)\), up to sign, because their folded separation tends to zero. The protected Newton move preserves this property. Consequently their logarithmic radial moduli differ by \(\beta+o_M(1)\), up to sign. They cannot both lie on the unit circle. This uses the two-lift geometry of the [cell assembly](finite-beta-acoustic-microcell-assembly-34.md) and the small correction in the [exact-array theorem](finite-beta-conditional-all-rank-critical-array-42.md); a common trace translation does not alter the ratio of their moduli.

The original compact determinant-one torus is closed. Therefore a sufficiently small neighborhood of \(z^*\) is disjoint from it. Shrink the ascending disk within the existing Morse chart so that it lies in this neighborhood. Denote the original oriented cycle by \(\Gamma_0\). Then

\[
\Gamma_0\cdot A_\rho=0.
\tag{15}
\]

Suppose an ambient isotopy of the full physical cycle gives a representative \(\Gamma_1\) which agrees near the entire disk \(A_\rho\) with the descending Morse disk, carrying the orientation fixed in (3), and has no other intersection with \(A_\rho\). This is a statement about that representative, and it gives

\[
\Gamma_1\cdot A_\rho=+1.
\tag{16}
\]

Apply (13) to the full isotopy. Its homotopy chain necessarily crosses \(\partial A_\rho\) with degree \(-1\) in convention (7). Thus the local intersection was created by boundary flux. Avoiding poles of the physical form does not prohibit this crossing: \(\partial A_\rho\) is an artificial sphere inside a protected holomorphic neighborhood, not a physical divisor.

The argument requires only the local nonzero Morse chart and the stated disjointness and graft properties. Outside that chart, vector zeros do not prevent applying the intersection identity or the ordinary Stokes theorem to the complete holomorphic physical form. No global logarithm is assumed along the gauge homotopy.

## What a global coefficient would require

A global Lefschetz coefficient pairs the physical cycle with an appropriate completed ascending chain \(K\), with admissible behavior at its ends. A truncated ascending disk is not such a chain: its sphere \(\partial A_\rho\) remains an actual boundary in the interior of configuration space.

Suppose, conditionally, that one has constructed

\[
K=A_\rho+K_{\mathrm{ext}},
\qquad
\partial K_{\mathrm{ext}}=-\partial A_\rho+B_{\mathrm{end}},
\tag{17}
\]

and justified the relevant intersections. If the gauge homotopy avoids the admissible end boundary \(B_{\mathrm{end}}\), or its end contribution is proved to vanish, the full intersection is invariant:

\[
\Gamma_1\cdot K=\Gamma_0\cdot K.
\tag{18}
\]

Combining (15), (16), and (18) gives the compensating exterior change

\[
\boxed{
\Gamma_1\cdot K_{\mathrm{ext}}
-\Gamma_0\cdot K_{\mathrm{ext}}=-1.
}
\tag{19}
\]

Therefore the inserted local \(+1\) does not determine \(\Gamma_0\cdot K\). The exterior intersection, or equivalently the completed ascending chain and its end terms, is still needed. Equation (19) is conditional on such a completion; it does not assert that the global gradient flow or required relative class has already been constructed.

The same distinction applies directly to periods. A representative decomposition \(\Gamma_1=D+C_{\mathrm{ext}}\) has \(\partial C_{\mathrm{ext}}=-\partial D\). It may contain the nonzero local period proved in batch 43, while its complementary chain has the matching boundary and an uncontrolled signed integral. The existence of this representative and the local disk coefficient do not give a lower bound for the full physical period or its coefficient asymptotics.
