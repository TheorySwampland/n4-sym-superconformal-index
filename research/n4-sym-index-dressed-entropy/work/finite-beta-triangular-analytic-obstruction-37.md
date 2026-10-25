# Quantitative analytic obstruction at the triangular boundary

Date: 2026-10-25. This note proves that a continuation converging to the full physical triangular boundary saddle cannot retain the fixed analytic space, regular semicircle transport, or divisor neighborhood of the batch-36 conditional core. The obstruction is quantitative: total-variation accuracy \(\varepsilon\) forces an analytic coefficient norm of order at least \(\exp(c/\sqrt\varepsilon)\). The original regulator does not remove it, because the relevant vector zeros and triangular density are independent of that regulator.

This is a conditional obstruction to a uniformly regular continuation. It does not prove that the particular certified branch reaches the triangle, exclude a different smooth outer stationary point, or establish the contribution of any boundary saddle to the original integral.

## Boundary target and coefficient

Set

\[
\beta=\pi/\sqrt{15},\qquad \gamma=\pi/5,\qquad
b_v=\gamma-i\beta,\qquad p=e^{-\beta-i\gamma}.
\tag{1}
\]

The [full boundary-force identity](finite-beta-triangular-boundary-force-26.md) gives the positive-tilt stationary measure

\[
\theta=b_vx,\qquad d\mu_\triangle(x)=T(x)\,dx,
\qquad T(x)=(1-|x|)_+,\quad -1\le x\le1,
\tag{2}
\]

at every \(0\le\delta\le\beta/4\), in particular at every original \(\delta_N=\beta/N^2\), \(N\ge2\). The exact finite-head outer source is supplied by [the triangular source formula](finite-beta-triangular-source-polylog-33.md). Thus (2) is an actual boundary stationary target, rather than a density inferred only from an action value.

In the even second-kind Chebyshev convention of the certified conditional core, write

\[
d\mu(x)=\frac{\sqrt{1-x^2}}\pi A(x)\,dx,
\qquad A(x)=\sum_{j\ge0}a_jU_{2j}(x).
\tag{3}
\]

For (2),

\[
A_\triangle(x)=\frac{\pi(1-|x|)}{\sqrt{1-x^2}},
\qquad
\boxed{\quad
a_j^\triangle=
\begin{cases}
\displaystyle\frac{2}{(2j+1)(j+1)},&j\text{ even},\\[6pt]
\displaystyle-\frac{2}{j(2j+1)},&j\text{ odd}.
\end{cases}\quad}
\tag{4}
\]

The even formula includes \(a_0^\triangle=2\). To prove it, orthogonality gives

\[
a_j^\triangle=2\int_{-1}^1T(x)U_{2j}(x)\,dx
=4\int_0^{\pi/2}(1-\cos t)\sin((2j+1)t)\,dt.
\tag{5}
\]

Integrating the two elementary sine terms gives (4). The resulting expansion is the weighted \(L^2\) expansion of the continuous function \(A_\triangle\); endpoint convergence is not being inferred from absolute summability of the \(U\)-series.

In particular \(a_j^\triangle\sim(-1)^j/j^2\). For every \(\rho>1\),

\[
\sum_{j\ge0}|a_j^\triangle|\rho^{2j}=\infty.
\tag{6}
\]

The algebraic tail encodes both the central corner and the vanishing endpoint factor. It cannot be repaired by increasing the finite block of the batch-36 preconditioner while keeping its exponentially weighted tail space unchanged.

## Accuracy forces analytic norm growth

For a finite complex measure \(\nu\) on \([-1,1]\), define its total-variation discrepancy from (2) by

\[
\varepsilon=\|\nu-\mu_\triangle\|_{\mathrm{TV}}
=\int_{-1}^1|d\nu-d\mu_\triangle|.
\tag{7}
\]

This convention uses the full variation norm, without a factor \(1/2\). Assume \(\nu\) has an expansion (3) with

\[
M_\rho(\nu)=\sum_{k\ge0}|a_k|\rho^{2k}<\infty.
\tag{8}
\]

No positivity assumption is needed for the following inequality. For every integer \(j\ge1\),

\[
\boxed{\quad
\varepsilon\ge
\frac1{2j^2}-\frac14M_\rho(\nu)\rho^{-2j+2}.
\quad}
\tag{9}
\]

To prove this sharper estimate, test with \(T_{2j}\), whose modulus on \([-1,1]\) is at most one. The identity \(2T_{2j}=U_{2j}-U_{2j-2}\) gives

\[
m_j(\nu):=\int T_{2j}\,d\nu=\frac{a_j-a_{j-1}}4,
\qquad
|m_j(\nu)|\le\frac14M_\rho(\nu)\rho^{-2j+2}.
\tag{10}
\]

For the triangle, (4) gives the exact moments

\[
m_j(\mu_\triangle)=
\begin{cases}
\displaystyle\frac{2j^2+1}{(j^2-1)(4j^2-1)},&j\text{ even},\\[6pt]
\displaystyle-\frac{2}{4j^2-1},&j\text{ odd}.
\end{cases}
\tag{11}
\]

The even case starts at \(j=2\). In both cases \(|m_j(\mu_\triangle)|>1/(2j^2)\), whereas \(|m_j(\nu)-m_j(\mu_\triangle)|\le\varepsilon\). This proves (9).

For \(0<\varepsilon\le1/16\), choose

\[
j_\varepsilon=\left\lfloor\frac1{2\sqrt\varepsilon}\right\rfloor\ge2.
\]

Then \(\varepsilon\le1/(4j_\varepsilon^2)\), and (9) yields the explicit necessary condition

\[
\boxed{\quad
M_\rho(\nu)\ge
\frac{\rho^{2j_\varepsilon-2}}{j_\varepsilon^2}.
\quad}
\tag{12}
\]

Thus, at every fixed ellipse parameter \(\rho>1\),

\[
\liminf_{\varepsilon\downarrow0}
\sqrt\varepsilon\log M_\rho(\nu_\varepsilon)
\ge\log\rho.
\tag{13}
\]

The estimate applies in particular to \(\rho=6/5\), the batch-36 coefficient space. If \(\rho=\rho_\varepsilon\) is allowed to shrink while \(M_{\rho_\varepsilon}\le M\) remains bounded, (12) instead requires

\[
\log\rho_\varepsilon
\le\frac{\log M+2\log j_\varepsilon}{2j_\varepsilon-2}
=O\!\left(\sqrt\varepsilon\log\frac1\varepsilon\right).
\tag{14}
\]

Even without a total-variation rate, weak convergence \(\nu_n\Rightarrow\mu_\triangle\) and a uniform bound on \(M_\rho\) are incompatible: the bounded polynomial tests in (10) pass to the limit, contradicting (11) for sufficiently large fixed \(j\). This compactness obstruction also holds for complex measures when the stated polynomial moments converge.

## Semicircle transport singularity

The loss of regularity is intrinsic to the positive-mass transport as well. Let

\[
H(t)=\int_{-1}^t\frac2\pi\sqrt{1-u^2}\,du,
\qquad G(x)=\int_{-1}^xT(u)\,du,
\qquad \chi(t)=G^{-1}(H(t)).
\tag{15}
\]

For \(t\ge0\),

\[
\chi(t)=1-\sqrt{2(1-H(t))},\qquad \chi(-t)=-\chi(t).
\tag{16}
\]

Expanding at the center and right endpoint gives

\[
\boxed{\quad
\chi(t)=\frac2\pi t+\frac2{\pi^2}t|t|+O(t^3),
\quad t\to0,
\quad}
\tag{17}
\]

\[
\boxed{\quad
1-\chi(1-h)
=\left(\frac{8\sqrt2}{3\pi}\right)^{1/2}
h^{3/4}[1+O(h)],\quad h\downarrow0.
\quad}
\tag{18}
\]

Therefore \(\chi\) is not \(C^2\) at the center: its one-sided second derivatives are \(\pm4/\pi^2\). Its derivative diverges as \(h^{-1/4}\) at each endpoint. Multiplication by \(b_v\) gives the physical angular transport. The triangle is outside the uniformly holomorphic injective-transport class used by the regular-core theorem, independently of which coefficient representation is chosen.

## Pair contact is not an endpoint effect

The nearest internal vector zeros lie at angular differences \(\pm b_v\). Their positions are fixed for every original regulator, and the uniform chiral strip in [the boundary-force proof](finite-beta-triangular-boundary-force-26.md) shows that they remain uncancelled double zeros of the complete physical pair product.

The difference density of two independent triangular points is

\[
(T*T)(d)=
\begin{cases}
\displaystyle\frac23-d^2+\frac12|d|^3,&|d|\le1,\\[4pt]
\displaystyle\frac16(2-|d|)^3,&1\le|d|\le2,\\[4pt]
0,&|d|\ge2.
\end{cases}
\tag{19}
\]

For every \(0<h\le1\), direct integration gives

\[
\boxed{\quad
(\mu_\triangle\otimes\mu_\triangle)
\{(x,y):\,\bigl||x-y|-1\bigr|<h\}
=\frac23h+\frac23h^3-\frac13h^4.
\quad}
\tag{20}
\]

Thus a strip of width \(h\) around the internal contact has pair mass \(2h/3+O(h^3)\). The obstruction involves interior pairs, including \((x,y)=(1/2,-1/2)\), rather than only the soft endpoint.

There is also a direct quantitative divisor bound. Suppose angular mass transports \(\Theta_n\) converge uniformly to \(b_v\chi\), with uniform error \(\eta_n\). Choose the two fixed semicircle parameters whose limiting triangular coordinates are \(1/2\) and \(-1/2\). Their difference \(d_n\) satisfies \(|d_n-b_v|\le2\eta_n\). Since \(pe^{ib_v}=1\),

\[
\boxed{\quad
\min_{s,t\in[-1,1]}|1-pe^{i(\Theta_n(s)-\Theta_n(t))}|
\le2\eta_ne^{2\eta_n}.
\quad}
\tag{21}
\]

No fixed positive vector-factor clearance can survive this limit. The original \(\delta_N\) cannot supply such a clearance because the factor in (21) is independent of \(\delta\). The complete logarithmic force retains its residue two at this factor, so a limiting regular kernel cannot be obtained by cancelling it against a chiral factor.

## Consequence and remaining gap

If the conditional branch certified in batch 36 converges to the exact positive-tilt triangular stationary configuration, its continuation must leave at least the following fixed bounds: the \(\ell^1_\rho\) density norm, the holomorphic semicircle transport bound, and the positive divisor clearance. Equations (12), (18), and (21) quantify three separate failures. A regular Banach implicit-function argument can still continue every fixed preboundary segment, but its original uniform constants cannot reach the boundary saddle.

The theorem does not identify the actual limit of that branch. Establishing convergence to (2), or finding another physical outer stationary measure, remains an independent problem. At the triangular target the exact positive-tilt contact prescription must replace the regular analytic pair neighborhood; the physical-cycle contribution and the exact signed coefficient-window entropy remain unproved.
