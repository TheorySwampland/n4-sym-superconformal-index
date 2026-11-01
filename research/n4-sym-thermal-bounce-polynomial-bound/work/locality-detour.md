# Spatial detour and the selected branch

This note tests whether spacelike microcausality and several-variable thermal analyticity turn the endpoint in [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md) into a bounded physical-sheet observable. They do provide a regular spatial detour to the same coordinate point. That detour reaches a different lift of the correlator: the regular periodic branch. The difference can be tracked by winding around the complex lightcone, even though the external dimension is the integer three.

The geometric comparison below is exact within the stated thermal analyticity framework. It does not determine the maximal several-variable envelope of holomorphy of the actual SYM correlator, and it gives no upper or lower growth bound for the selected endpoint.

## What locality glues

Set $\beta=1$ temporarily and write $g_N(\tau,\mathbf x)$ for the full two-point function. Minkowski time is $t=-i\tau$. [Bros–Buchholz, hep-th/9606046v1, section 5, equation (37)](https://arxiv.org/html/hep-th/9606046v1) gives the following standard consequence of KMS and locality: at fixed real spatial separation, the time function extends periodically to the complex $t$ plane cut along

\[
\operatorname{Im}t=\ell\beta,
\qquad |\operatorname{Re}t|\geq|\mathbf x|,
\qquad\ell\in\mathbb Z.
\tag{1}
\]

Its jump across a timelike cut is the retarded commutator, up to the source's convention. In Euclidean-time notation the cuts have $\operatorname{Re}\tau\in\mathbb Z$ and $|\operatorname{Im}\tau|\geq|\mathbf x|$. Locality identifies the two orderings on the spacelike gaps between those cuts, where the commutator vanishes.

The same source's section 6b discusses complex spatial neighborhoods and joins translated relativistic KMS tubes through these spacelike seams. This is more than the single-tube test in [thermal-inversion.md](thermal-inversion.md), but it is not an assertion that timelike discontinuities vanish or that every continuation path ends on the periodic branch.

## An explicit safe detour

Choose a real spatial displacement $R>r_b=1/\sqrt2$ along one axis. Consider the path

\[
\eta:\quad
(r_b,0)\longrightarrow(r_b,R)
\longrightarrow(z_b,R)
\longrightarrow(z_b,0),
\qquad z_b=(-1+i)/2,
\tag{2}
\]

where the middle segment follows $\tau=r_be^{i\theta}$ with $0\leq\theta\leq3\pi/4$. The first segment stays in the original physical strip. The only thermal seam crossed on the middle segment is $\operatorname{Re}\tau=0$, at $\tau=ir_b$. In Minkowski coordinates the corresponding real time is $t=r_b$, and the separation is spacelike because $R>r_b$. Thus locality glues the orderings there. The final segment lies in the adjacent regular time strip.

Consequently, the germ reached by this detour is

\[
g_N^\eta(z_b,0)
=g_N(z_b+1,0)
=g_N(-z_b,0).
\tag{3}
\]

The last equality is the physical-strip reflection $g_N(z)=g_N(1-z)$. It is a legitimate identity for the detour branch; it is not an identity already established for $g_N^\gamma$.

Restoring the normalization in the problem, $z_b^6=(-z_b)^6=i/8$. Physical-strip positivity gives

\[
|H_N^\eta(z_b)|=|H_N(-z_b)|
\leq8H_N(1/2).
\tag{4}
\]

This still needs a uniform bound on the physical value to become a polynomial statement. More fundamentally, it bounds the wrong lift unless the monodromy difference is separately controlled.

The auxiliary detour is not constrained to the original radial OPE ball; its regularity is supplied by the thermal locality domain. One can alternatively pass from $(r_b,0)$ to $(-r_b,0)$ along a real Euclidean semicircle in the $(\tau,x)$ plane and then rotate $\tau$ from argument $\pi$ to $3\pi/4$. The crossing at $\tau=0$, $x=r_b$ is again spacelike. This second detour stays at Euclidean radius $r_b$ on its first segment and selects the same regular branch.

## Lightcone winding

Define the complex quadratic form

\[
q(\tau,\mathbf x)=\tau^2+\mathbf x^2.
\]

It vanishes on the complexified lightcone. Along the prescribed zero-space path $\gamma$,

\[
q(\gamma(s),0)=r_b^2e^{3\pi is/2},
\]

so its continuous argument ends at $3\pi/2$. Along (2), the first segment has positive real $q$; the middle segment has

\[
q=R^2+r_b^2e^{2i\theta}.
\]

Since $R^2>r_b^2$, this circle does not encircle zero. At the final segment $q=x^2-i/2$, so its continuous argument ends at $-\pi/2$. Thus the loop formed by $\gamma$ followed by the reverse detour has

\[
\frac1{2\pi i}\oint\frac{dq}{q}=1.
\tag{5}
\]

This winding is invariant under every homotopy in the complex spacetime region $q\ne0$. Adding complex spatial coordinates therefore does not unwind this loop while remaining in that complement. Complex Lorentz transformations preserve $q$ and cannot alter this conclusion.

Equation (5) is a topological statement about paths, not a proof that every holomorphic function has nontrivial monodromy on them. For example, the vacuum identity contribution $q^{-3}$ is single-valued. To infer equality of the two continued correlators, however, one would need trivial monodromy of the **full thermal function**, not only of its leading vacuum singularity.

There is a further limitation on the scope of (5). It does not prove that every point of the global complex hypersurface $q=0$ is singular for the full thermal correlator, or that no larger Riemann domain could admit a more elaborate continuation. Such a maximal-envelope theorem is not provided by the available sources. The obstruction is precise for homotopies that avoid the complex lightcone, including the standard spacelike-locality construction above.

## Why external dimension three is insufficient

An exchanged primary of dimension $\delta$ and even spin $J$ contributes locally to the thermal OPE in the form

\[
q^{(\delta-6)/2}
C_J^{(1)}\!\left(\frac{\tau}{\sqrt q}\right)
\]

times its OPE/thermal coefficient. The spin is even because the two external scalar operators are identical. Under one positive winding of $q$, the power contributes $e^{i\pi(\delta-6)}$, while $\sqrt q$ changes sign and the Gegenbauer polynomial contributes $(-1)^J=1$. The total factor is therefore

\[
e^{i\pi\delta}.
\tag{6}
\]

Equivalently, after expanding the polynomial, every monomial has power $q^{(\delta-6-J)/2+k}$ and the same monodromy. The integer external dimension removes the external phase but leaves anomalous exchanged dimensions visible. Exact even dimensions are annihilated by the corresponding difference $e^{i\pi\delta}-1$; an anomalous dimension need not be. This matches the [monodromy-weighted criterion](monodromy-bound.md).

Locality requires the commutator to vanish at real spacelike separation. It does not require it to vanish at timelike separation. Thus a nontrivial factor (6) is compatible with microcausality; it measures precisely the branch difference that the safe detour avoids.

## A weak-coupling SYM diagnostic

There is a theory-specific perturbative check that the integer external dimension cannot force trivial monodromy kinematically. It concerns weak coupling at fixed rank, not the trajectory $\lambda_N=\sqrt N$.

The normalized free cubic benchmark in [sym-control.md](sym-control.md) has

\[
H_{N,0}(r)=\left(\frac{\pi r}{\sin\pi r}\right)^6
=1+\pi^2r^2+O(r^4).
\tag{7}
\]

Among gauge-invariant dimension-two scalar bilinears in SU(N), the R-symmetry singlet is the Konishi scalar; the traceless symmetric bilinears have vanishing one-point function in the chosen R-invariant thermal state. Hence the grouped thermal OPE product at this lowest nontrivial dimension is

\[
a_{K,N}(0)=\pi^2.
\tag{8}
\]

The standard weak-coupling anomalous dimension is

\[
\delta_K=2+\gamma_K,
\qquad
\gamma_K=\frac{3\lambda}{4\pi^2}+O(\lambda^2).
\tag{9}
\]

For a direct finite-rank source, [Bianchi–Kovacs–Rossi–Stanev, hep-th/0104016v1, equations (20)–(22)](https://arxiv.org/html/hep-th/0104016v1) gives the coefficient $\gamma_1=3N/(4\pi^2)$ in the expansion in $g_{\rm YM}^2$.

Assuming the ordinary weak-coupling thermal coefficient approaches (8), the Konishi term produces the local logarithm

\[
a_{K,N}(\lambda)r^{2+\gamma_K}
=a_{K,N}(\lambda)r^2
+\frac{3\lambda}{4}r^2\log r+\cdots.
\tag{10}
\]

Thermal screening can give nonanalytic corrections to the coefficient in $\lambda$; it does not change the leading logarithmic coefficient displayed here when $a_{K,N}(\lambda)\to\pi^2$. Before expanding in coupling, the Konishi contribution to the positive-half-turn difference is exactly

\[
J_K(r,\lambda)=a_{K,N}(\lambda)r^{2+\gamma_K}
\left(e^{i\pi\gamma_K}-1\right).
\]

For fixed small positive $r$, the weak-coupling expansion then gives

\[
\frac{3i\pi\lambda}{4}r^2+o(\lambda)r^2
\tag{11}
\]

as $\lambda\to0$. Expanding $r^{\gamma_K}$ is not uniform when $\lambda|\log r|$ becomes large; the unexpanded expression should then be retained. Higher-dimension OPE terms cannot cancel this specific leading small-$r$ logarithm. Equation (11) is a perturbative local diagnostic, not a controlled value at $r=r_b$, and not an estimate uniform along the strong-coupling rank sequence. It supplies an actual SYM mechanism for nontrivial thermal monodromy despite protected external dimension and spacelike locality.

## Envelope boundary and outcome

[Bros–Buchholz, hep-th/9807099, Proposition 5.2 and section 6](https://arxiv.org/html/hep-th/9807099v1) discusses envelopes obtained by convexifying specified flat tubes and calls the resulting several-variable domains primitive tubes. It does not prove a global monodromy cancellation. The vacuum Bargmann–Hall–Wightman argument also cannot be transplanted unchanged: it uses Lorentz invariance of the vacuum correlator, whereas a thermal state carries a preferred inverse-temperature four-vector. A boost changes that state, and a complex boost is not a unitary symmetry preserving its positive norm bounds.

The present route therefore produces a bounded contour representation for the regular detour branch, together with an explicit topological reason it does not automatically represent the requested branch. To turn (4) into a bound for $H_N^\gamma$, one still needs a quantitative estimate on the timelike discontinuity or equivalent monodromy contribution after continuation. The several-variable locality structure identifies that missing term; it does not make it disappear.
