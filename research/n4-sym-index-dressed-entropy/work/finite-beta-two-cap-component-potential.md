# A potential gap for a two-outlier contact component

Date: 2026-10-20. A connected contact component containing two unrestricted outlier angles and at most one frozen triangular-core angle retains at least three quarters of its original cap-potential loss. The bound includes the gain from moving a core height. It holds for arbitrary nonnegative angular-offset costs, including costs that need not arise from a consistent set of angular displacements. A finite exact rational certificate proves the bound. This new derivation awaits independent review.

The conclusion is a continuum full-source potential estimate. It supplies an exponential spectator-product gap whenever at least one outlier stays in a fixed interior cap interval. It does not by itself estimate the remaining pair factors, projected Jacobian, endpoint layer, or signed integral.

## Statement

Use the parameters, complete zero-regulator pair kernel, and triangular potential of [the full-source cap potential](finite-beta-cap-outlier-potential.md):

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\pi}{5},\qquad
L=-\beta-i\gamma,\qquad
\nu=\frac{\sqrt{15}}4,\qquad B=3\beta.
\tag{1}
$$

Write the dimensionless angular coordinate as \(T=\theta/\gamma\), represented in \([-1,9]\), and the dimensionless height as \(H=h/\beta\). The original profile is

$$
H_0(T)=
\begin{cases}
T,&-1\le T\le1,\\
(5-T)/4,&1\le T\le9.
\end{cases}
\tag{2}
$$

The two formulas agree at the strip-to-cap corner, and the endpoint values at \(-1\) and \(9\) agree periodically. Define

$$
G(T,H)=
\frac{V((\beta H+i\gamma T)/L)-B}{2\pi\nu},
\qquad
F(T)=-G(T,H_0(T)).
\tag{3}
$$

Thus \(F=0\) on the strip and

$$
F(T)=f\!\left(\frac58(T-1)\right)
\quad(1\le T\le9),
\tag{4}
$$

where \(f\) is the positive piecewise quadratic cap cost in the linked note.

At zero regulator, a selected directed edge \(i\to j\) has

$$
T_i-T_j\equiv d\pmod {10},
\qquad
c_d=
\begin{cases}
1/2,&d=1,\\
0,&d=2,\\
1/2,&d=3.
\end{cases}
\tag{5}
$$

The \(d=2\) base \(vp\), with cost \(1\), is dominated by the scalar base \(t\), with cost \(0\). Give each available edge an additional arbitrary cost \(q_{ij}\ge0\). Let \(Y_i\) be the shortest-path correction of the original heights \(H_0(T_i)\).

For two outliers and one core angle, assume

$$
T_c=x\in[-1,1],\qquad
T_1\equiv x+a,\quad T_2\equiv x+b\pmod {10},
\qquad a,b\in\{0,\ldots,9\}.
\tag{6}
$$

Then

$$
\boxed{
G(T_c,Y_c)+G(T_1,Y_1)+G(T_2,Y_2)
\le-\frac34\,[F(T_1)+F(T_2)].
}
\tag{7}
$$

For an outlier-only component, the two angles differ by one of the directed steps in (5), and

$$
\boxed{
G(T_1,Y_1)+G(T_2,Y_2)
\le-\frac34\,[F(T_1)+F(T_2)].
}
\tag{8}
$$

An unchanged core has zero contribution in (7). The proof also allows disconnected phase graphs and coincident phase labels. Consequently it covers the closures of active contact regions without a separate treatment of activation boundaries.

In physical units, the right side of either inequality is three quarters of the negative sum of the original one-outlier cap costs. Therefore no such component can erase an interior cap-potential gap.

## Reduction to independent height intervals

Let \(D_{ij}\) be the shortest-path distance in the directed graph (5) with every additional edge cost set to zero. Define

$$
Y_j^{\min}=\min_i\{H_0(T_i)+D_{ij}\}.
\tag{9}
$$

An unreachable vertex contributes no term to the minimum. Increasing any edge cost can only increase a shortest-path height, while the zero-length path from a vertex to itself remains available. Hence

$$
Y_j^{\min}\le Y_j\le H_0(T_j).
\tag{10}
$$

The proof establishes the stronger independent-height bound

$$
\sum_j\max_{Y_j^{\min}\le H\le H_0(T_j)}G(T_j,H)
\le\frac34\sum_jG(T_j,H_0(T_j)).
\tag{11}
$$

There is no remaining compatibility condition between the heights on the left. This relaxation removes the need to classify which directed trees, offset signs, or equal shortest paths are active.

All heights in (10) belong to \([-1,1]\) and satisfy \(H\le H_0(T)\le T\). Thus

$$
s=\frac{T-H}{2}\in[0,5],\qquad
X=\operatorname{Re}\frac{\beta H+i\gamma T}{L}
=-\frac{5H+3T}{8}=-T+\frac54s.
\tag{12}
$$

The full potential formula gives

$$
G(T,H)=s(X+1)+\sum_{j=1}^4d_j(X)(s-j)_+,
\tag{13}
$$

with

$$
d_1(X)=-X-\frac74,\quad
d_2(X)=-2X-3,\quad
d_3(X)=2X+\frac92,\quad
d_4(X)=X+2.
\tag{14}
$$

No gamma source or divisor row is omitted.

## Exact finite verification

For fixed \(T\), formula (13) is quadratic or affine in \(H\) on each row interval \(k\le s\le k+1\). Its second derivative in \(H\) is respectively

$$
\frac58,\quad0,\quad-\frac54,\quad0,\quad\frac58
\qquad(k=0,1,2,3,4).
\tag{15}
$$

The only possible interior maximum of a non-affine branch lies in the middle interval and occurs at

$$
H=\frac T5-1.
\tag{16}
$$

Therefore the maximum on the left of (11) occurs among

$$
H_0(T),\quad Y^{\min},\quad
T-2,\ T-4,\ T-6,\ T-8,\quad \frac T5-1,
\tag{17}
$$

after discarding candidates outside \([Y^{\min},H_0(T)]\). Including the last candidate when it belongs to a different row is harmless.

For (7), exchange of the two outliers reduces the phase data to the 55 pairs \(0\le a\le b\le9\). On a cell between profile corners, every angular representative and original height is affine in \(x\). Every expression in the minimum (9) is affine, so splitting at their pairwise intersections makes \(Y_j^{\min}\) affine as well. Split once more whenever a candidate in (17) enters or leaves its allowed interval or crosses a divisor row. On each resulting cell, every valid candidate potential and the original total potential are quadratic polynomials with rational coefficients.

For each choice of one valid candidate per vertex, the desired inequality is the nonnegativity of

$$
P(x)=\frac34\sum_jG(T_j,H_0(T_j))
-\sum_jG(T_j,H_j^{\rm candidate}).
\tag{18}
$$

A quadratic polynomial on a closed rational interval attains its minimum at an endpoint or, if its quadratic coefficient is positive, at its interior stationary point. These are all rational evaluations. Continuity covers every partition boundary.

The accompanying [exact certificate](finite-beta-two-cap-component-certificate.py) performs precisely this enumeration, using Python's standard-library rational arithmetic. It asserts nonnegativity of every quadratic minimum. The complete counts are:

| Component | Phase case | Profile cell | Shortest-path cell | Potential cell | Quadratic inequality |
|---|---:|---:|---:|---:|---:|
| One core and two outliers | 55 | 74 | 129 | 276 | 482 |
| Two outliers only | 3 | 11 | 15 | 72 | 121 |

For the second row, the first angle ranges over the complete interval \([-1,9]\), and the other differs by \(d=1,2,3\). Relabeling covers the reverse directed ordering. This is a separate direct verification of (8).

The certificate can be reproduced from the repository root:

```sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-two-cap-component-certificate.py
```

Its output is:

```text
One core: 55 phase multisets; cell/inequality counts = [74, 129, 276, 482]
Zero core: 3 directed phase steps; cell/inequality counts = [11, 15, 72, 121]
All 603 exact quadratic inequalities passed.
```

The \(3/4\) coefficient is sharp for this continuum potential statement. At \(x=1\) and phase multiset \([0,0,2]\), the profile angles and heights are

$$
(T_c,T_1,T_2)=(1,1,3),\qquad
(H_{0,c},H_{0,1},H_{0,2})=(1,1,1/2).
\tag{19}
$$

The zero-cost scalar edges lower the first two heights to \(1/2\). Their normalized potentials are

$$
\left(G_c,G_1,G_2\right)
=\left(\frac5{64},\frac5{64},-\frac58\right),
\qquad
\sum_jG_j=-\frac{15}{32}
=-\frac34\,\frac58.
\tag{20}
$$

The core endpoint is approached from within the strip for the finite midpoint grid. Coincidence of two component angles in this limiting example may introduce an additional vector zero in the finite pair factor; the sharpness claim concerns the continuum spectator potential, as stated.

## Actual contact region and regulator

For the triangular midpoint core, distinct core angles modulo \(\gamma\) are separated by \(\gamma/K\). Every useful edge has angular distance \(O(C^{-1})\) from one of the phases in (5): an edge with radial cost exceeding the full height span \(2\beta\) cannot improve a height. A component formed by two outliers cannot connect two distinct core angles when \(C/K\to\infty\), since any connecting path would identify their angular residues modulo \(\gamma\) up to \(O(C^{-1})\). Thus the relevant component has either two vertices or two outliers and one core vertex.

Within such a component, replace the actual angles by exactly phase-compatible centers. Every angle and original height changes by \(O(C^{-1})\). At finite regulator, the three dimensionless base costs are

$$
c_1=\frac12+\frac{\delta}{2\beta},\qquad
c_2=\frac{\delta}{2\beta},\qquad
c_3=\frac12-\frac{\delta}{4\beta}.
\tag{21}
$$

The fourth base still has the same phase as \(c_2\) and remains dominated by it. Treat each actual angular-offset cost \(C\,d_{\mathbb T}/\beta\) as an independent nonnegative cost in the centered graph. Shortest simple paths use at most two edges. Their heights therefore change by \(O(\delta/\beta+C^{-1})\); the constants absorb the fixed parameter units. A minimum of finitely many such path heights has the same stability bound.

Formula (13) is continuous and piecewise polynomial on the compact height-angle domain. Consequently the actual component satisfies

$$
\boxed{
\sum_{j\in\mathcal C}
\left[V\!\left(\frac{\log z_j}{L}\right)-B\right]
\le
-\frac34\sum_{\ell=1}^2
\mathfrak c_{\rm profile}(\theta_\ell)
+O(\delta+C^{-1}),
}
\tag{22}
$$

where \(\mathfrak c_{\rm profile}=0\) on the strip and equals the original cap cost on the cap. The sum on the left includes the core vertex when present, whether or not it moves. The potential in (22) remains the zero-regulator potential \(V\).

Replacing it by the full regulated triangular convolution introduces the separate usual \(O(\delta|\log\delta|)\) error from translating finitely many locally integrable logarithmic singularities. Thus, at \(\delta_N=\beta/N^2\), \(C_N\asymp N^4\), and \(K=N-2\), the potential gap multiplied by \(K\) is stable up to \(o(1)\).

If at least one outlier lies in a fixed interior cap interval, let \(c_\varepsilon>0\) be the minimum original cap cost there. Equation (22) then gives a component potential at most

$$
-\frac34c_\varepsilon+o(1).
\tag{23}
$$

This establishes the needed strict full-source potential gap for every connected component involving both outliers. Passing from this potential statement to an absolute finite-rank fiber bound additionally requires the spectator-grid comparison and bounds for the finitely many component pair factors and the projected Jacobian.
