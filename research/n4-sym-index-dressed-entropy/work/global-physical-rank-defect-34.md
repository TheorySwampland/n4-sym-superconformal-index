# Physical rank defect and the limit of analytic continuation

Date: 2026-10-23. The entry was reread in full. This batch sought a growing-rank zero theorem for the outer part of the exact scalar disk. No such theorem was obtained. It does establish an exact physical Taylor defect at every rank and a matching lower bound on the rate of convergence to the stable analytic function. A construction then shows why those full-rank jets and the existing confined region cannot by themselves propagate zero-freeness into the outer region.

This is a record of the concrete calculation and a failed continuation route. It does not replace the physical integral by the auxiliary construction or claim that the original entropy proposition has been decided.

## Physical scalar disk

Keep the rational disk used in [the certified rank-two and rank-three winding](global-exact-graph-flow-winding-33.md):

\[
R=2/7,\qquad p=9/10-i/4,\qquad
g_N(w)=\mathcal I_N(Rw,Rw,Rw,p),\qquad q=(Rw)^3/p.
\tag{1}
\]

The same deductions below hold for any fixed nonzero \(|p|<1\) and \(R>0\) with \(R<1\) and \(R^3<|p|\). They keep the physical balancing relation throughout.

Write the pure-vector source as

\[
h_m(w)=\frac{3(Rw)^m-3(Rw)^{2m}-q^m(1-p^m)}{1-q^m},
\qquad
C(w)=\exp\left[-\sum_{m\ge1}\frac{h_m(w)}{m(1-p^m)}\right].
\tag{2}
\]

The stable expression is

\[
g_\infty(w)=C(w)\prod_{m\ge1}(1-h_m(w))^{-1}.
\tag{3}
\]

It is holomorphic and nonzero throughout the physical disk, independently of whether the rank limit has been established there. Indeed,

\[
1-h_m(w)=\frac{(1-(Rw)^m)^3}{1-q^m}\ne0,
\]

and all mode tails decay exponentially on compact sets. The stable value at the center is one. In the known confined region, the exact signed moment theorem proves \(g_N\to g_\infty\) locally uniformly.

## Exact physical jet

The [finite Whittaker trace](one-nome-whittaker-trace-31.md) has \(D_N=I\) in source degree below \(N\). Every mode \(h_m(w)\) starts at physical degree \(w^m\). Consequently

\[
\boxed{g_N(w)-g_\infty(w)=O(w^N).}
\tag{4}
\]

This is an exact coefficient identity, not merely convergence of a fixed finite collection of charges.

In source degree \(N\), only the column \((1^N)\) changes. Its finite-to-stable norm correction gives

\[
[w^N](g_N-g_\infty)
=\frac{pR^N}{(1-p)^2}[z^N]
\left(\frac{1-pz}{1-z}\right)^3.
\tag{5}
\]

To obtain (5) from the complete source, only its leading terms \(h_m(w)=3R^mw^m+O(w^{2m})\) can contribute at this first defect degree. The exact column contraction is \([z^N]\exp\sum_m(1-p^m)h_m(w)z^m/m\), and the Cartan factor has constant term one. No other physical source mode is discarded at that degree.

Expanding the rational function gives the closed expression

\[
\boxed{
\Delta_N:=[w^N](g_N-g_\infty)
=R^N\frac p{1-p}
\left[
\frac{(N+1)(N+2)}2-(N^2-1)p
+\frac{(N-1)(N-2)}2p^2
\right].
}
\tag{6}
\]

The bracket has no zero in \(|p|<1\). For \(N=2\), it is \(6-3p\). For \(N>2\), its two roots are

\[
\frac{N^2-1\pm\sqrt{3(N^2-1)}}{(N-1)(N-2)},
\]

and both exceed one: for the smaller root this is equivalent to \(3(N-1)>\sqrt{3(N^2-1)}\), which holds exactly for \(N>2\). Hence \(\Delta_N\ne0\) at every rank for the specified nonzero strict nome. The order in (4) is exactly \(N\).

In particular,

\[
\Delta_N=\frac{p(1-p)}2N^2R^N\,[1+O_p(N^{-1})].
\tag{7}
\]

This is an all-rank asymptotic for an actual physical coefficient of the exact index difference. It is not an asymptotic for the full value \(g_N(w)\) at fixed nonzero \(w\).

## A convergence-rate obstruction

For any fixed \(0<r<1\), Cauchy's inequality applied to the coefficient in (6) gives

\[
\max_{|w|=r}|g_N(w)-g_\infty(w)|\geq|\Delta_N|r^N.
\]

Therefore

\[
\boxed{
\liminf_{N\to\infty}\frac1N
\log\max_{|w|=r}|g_N(w)-g_\infty(w)|
\geq\log(Rr).
}
\tag{8}
\]

Any future uniform convergence theorem on this disk must retain a rank-exponential correction. Uniform errors of order \(e^{-cN^2}\), or a superexponential estimate on the rank scale, are incompatible with the exact first defect. Equation (8) is consistent with zero quadratic pressure and supplies no positive \(N^2\)-scale lower bound.

The low-degree identity is substantially stronger than fixed-charge stabilization, but it only reaches degrees of order \(N\). It cannot be silently extended to the order-\(N^2\) Taylor degrees relevant to the microcanonical question.

## Why the available normal-family input does not decide the outer disk

The following explicit construction isolates the remaining logical gap. Define the holomorphic function

\[
F(w)=\frac{(1-Rw)^3}{(1-p)(1-R^3w^3/p)}=1-f_1(w).
\tag{9}
\]

Its real part is positive at the origin and negative in an open part of the upper outer disk for the parameters (1). For example, at \(w=(99/100)i\), direct substitution gives a negative real part; this is an exact rational-complex sign test.

Consider the two auxiliary holomorphic families

\[
A_N(w)=g_\infty(w)(1+\Delta_Nw^N),
\]

\[
B_N(w)=g_\infty(w)
\left[1+\Delta_Nw^N+w^{N+1}e^{-N^2F(w)}\right].
\tag{10}
\]

These are not claimed to be index integrals. Both have the same vacuum, the same exact stable Taylor coefficients below degree \(N\), and the same physical first defect (6). Both satisfy rank-uniform local growth bounds of the form \(e^{O(N^2)}\). Both converge locally uniformly to \(g_\infty\) on \(\{\Re F>0\}\), a region at least as large as the ordinary all-mode confined set.

The first family is eventually zero-free on every compact subdisk, because \(|\Delta_N|=O(N^2R^N)\to0\). The second can have a quadratic zero density. Near a nonzero regular point of \(\Re F=0\), take analytic logarithms and solve

\[
-N^2F(w)+(N+1)\log w
-\log(1+\Delta_Nw^N)=(2j+1)\pi i.
\tag{11}
\]

On a small patch where \(F'\ne0\), division by \(N^2\) makes the last two terms a uniform \(O(N^{-1})\) perturbation of the local coordinate \(-F\). A fixed interval of imaginary coordinate therefore contains \(N^2\) times its length divided by \(2\pi\), up to an \(O(N)\) error, simple zeros. This follows from the inverse function theorem and Rouché's theorem on small coordinate rectangles. Such regular separating arcs exist between the two sign regions in (9).

Thus even the newly established all-rank physical jet, the stable analytic expression, the open confined limit, and the global quadratic growth bound admit both eventual zero-freeness and quadratic zero condensation at the level of complex analysis. A purely normal-family or topological propagation argument using only those inputs cannot decide which behavior the exact index has. It needs an additional signed moment, source trace, or graph-flow estimate.

The auxiliary families do not reproduce all exact-index identities, coefficient integrality, or the graph-flow kernel. The construction identifies the missing input; it is not evidence that the physical index follows the second family.

## Remaining direction

No actual outer-region zero-density bound was obtained in this batch. The exact graph-flow sum still has quadratically many independent cycles at large rank, and taking absolute values there loses precisely the cancellation needed for confinement. The core-reference norm controls the reference alone, not the full growing source.

A potentially sufficient additional estimate would be a rank-uniform subexponential bound in source degree for the full finite Whittaker operator, such as \(\exp(C\sqrt d\log(d+2))\). It would combine with a strictly contracting complete source to give convergence. Neither that estimate nor its failure is established; balanced sectors with \(d\asymp N^2\) could obstruct it. Related coherent probes and the signed low-Durfee source trace are being pursued separately. The original universal coefficient-window equality remains unresolved.
