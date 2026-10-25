# Canonical cone potential lattice

Date: 2026-10-25. Batch 39. Positive three-generator cones admit a complete finite description by one integer potential on a triangular lattice. Existence is equivalent to nonnegativity of every directed cycle weight; shortest paths construct two canonical extremal positive cones. The set of all feasible potentials is a finite distributive lattice, and the resulting extremal cones do not depend on the signed gauge used to initialize the calculation. This is an exact theorem for arbitrary polynomial vectors, hence a uniform constructive criterion for every Macdonald endpoint. It does not prove the required cycle inequalities for all Macdonald shapes.

## Polynomial input

Let \(A,B\in\mathbb Z_{\ge0}[h,u]\) with \(A(1,1)=B(1,1)\), and set
\[
H=\max(\deg_hA,\deg_hB),\qquad
U=\max(\deg_uA,\deg_uB).
\]
We seek
\[
\boxed{
(A,B)=C(1,1)+R(1,h)+S(u,1),
\qquad C,R,S\in\mathbb Z_{\ge0}[h,u].
}
\tag{1}
\]
Every positive solution necessarily satisfies
\[
\begin{aligned}
\operatorname{supp}C&\subseteq[0,H]\times[0,U],\\
\operatorname{supp}R&\subseteq[0,H-1]\times[0,U],\\
\operatorname{supp}S&\subseteq[0,H]\times[0,U-1].
\end{aligned}
\tag{2}
\]
For example, \(hR\) occurs positively in \(B\), so \(R\) cannot have \(h\)-degree \(H\). Empty rectangles mean zero polynomials.

A signed integral solution with the same support bounds always exists. Put
\[
\Delta=A-B,\qquad d(u)=\Delta(1,u),
\]
and define
\[
\boxed{
S_0=-\frac{d(u)}{1-u},\qquad
R_0=\frac{\Delta-d(u)}{1-h},\qquad
C_0=A-R_0-uS_0.
}
\tag{3}
\]
The assumed equality at \((1,1)\) ensures that \(S_0\) is polynomial, and specialization at \(h=1\) ensures the same for \(R_0\). Division by these monic linear factors preserves integrality. Direct substitution proves
\[
A=C_0+R_0+uS_0,
\qquad
B=C_0+hR_0+S_0.
\tag{4}
\]
One can instead start from any exact signed gauge satisfying (2), including the complete HHL gauge in [the vertical-pair reduction](ward-native-hhl-vertical-pair-reduction-37.md).

## Single potential

Every other polynomial solution to (4) has the unique form
\[
\boxed{
C=C_0+(1-hu)f,\quad
R=R_0-(1-u)f,\quad
S=S_0-(1-h)f,
}
\tag{5}
\]
with \(f\in\mathbb Z[h,u]\). To see this, subtract two solutions. Their differences satisfy
\((1-h)\delta R=(1-u)\delta S\). Specializing \(h=1\) shows that \(\delta S\) is divisible by \(1-h\); substitution then gives the displayed common factor and determines \(\delta C\). Uniqueness follows because the polynomial ring is an integral domain.

If both solutions obey (2), then
\[
\operatorname{supp}f\subseteq
\Omega=\{(i,j):0\le i<H,\ 0\le j<U\}.
\tag{6}
\]
Indeed multiplication by \(1-u\) leaves the largest \(h\)-degree unchanged, while multiplication by \(1-h\) leaves the largest \(u\)-degree unchanged. If \(H=0\) or \(U=0\), the only potential is zero.

Write \(f_{ij}=[h^iu^j]f\), and set \(f_{ij}=0\) outside \(\Omega\). Coefficientwise positivity in (5) is exactly the finite system
\[
\boxed{
\begin{aligned}
f_{i-1,j-1}&\le f_{ij}+C^0_{ij},\\
f_{ij}&\le f_{i,j-1}+R^0_{ij},\\
f_{ij}&\le f_{i-1,j}+S^0_{ij},
\end{aligned}
\qquad 0\le i\le H,\ 0\le j\le U.
}
\tag{7}
\]
The potential itself is allowed to have negative coefficients. Requiring \(f\ge0\) would be an additional restriction with no justification from the cone problem.

## Directed graph

Identify every index outside \(\Omega\) with a single boundary vertex \(*\), on which the potential is zero. For each \((i,j)\) in the rectangle \([0,H]\times[0,U]\), introduce the following three directed edges, using the boundary identification whenever necessary:

| Source | Target | Edge weight |
| --- | --- | --- |
| \((i,j)\) | \((i-1,j-1)\) | \(C^0_{ij}\) |
| \((i,j-1)\) | \((i,j)\) | \(R^0_{ij}\) |
| \((i-1,j)\) | \((i,j)\) | \(S^0_{ij}\) |

An edge \(v\to w\) of weight \(a(v,w)\) encodes \(f(w)\le f(v)+a(v,w)\). The graph has \(HU+1\) vertices and at most \(3(H+1)(U+1)\) edges. Every interior vertex is reachable from \(*\) using rightward or upward edges, and can reach \(*\) using southwest edges. All coefficient conditions in (7), including the top and right boundaries, are retained.

**Finite cone theorem.** The following statements are equivalent:

1. The vector \((A,B)\) has a positive integral cone (1).
2. The graph has no directed cycle of negative total weight.
3. The finite difference system (7) has a real solution.

Moreover, whenever these conditions hold, it has integral solutions obtained from shortest paths.

For necessity, summing the inequalities along any directed cycle gives \(0\le\sum a\). Conversely, assume all cycle weights are nonnegative and let \(d(v,w)\) denote shortest-path distance. All required distances are finite. The triangle inequality gives
\[
d(*,w)\le d(*,v)+a(v,w),
\]
so
\[
\boxed{f^{\max}(v)=d(*,v)}
\tag{8}
\]
satisfies every inequality and has value zero at \(*\). All edge weights are integers, hence (8) is integral. Equations (5) then construct a positive integral cone. This also proves that allowing real coefficients in the potential does not enlarge the feasible set of polynomial vectors.

A negative cycle is an exact finite obstruction: its summed inequality is inconsistent, and its weight is an explicit negative integer. No expansion in \(h\) or \(u\) beyond the complete input polynomial support is involved.

## Extremal lattice

Every feasible potential satisfies the path bounds
\[
-d(v,*)\le f(v)\le d(*,v).
\tag{9}
\]
The lower endpoint is feasible as well, because
\(d(v,*)\le a(v,w)+d(w,*)\). Thus
\[
\boxed{
f^{\min}(v)=-d(v,*),\qquad
f^{\max}(v)=d(*,v)
}
\tag{10}
\]
are respectively the least and greatest feasible potentials in coefficientwise order.

The pointwise minimum and maximum of two feasible potentials are feasible. For the maximum, take whichever potential attains the target maximum and apply its edge inequality. For the minimum, take whichever potential attains the source minimum and use that the target minimum is no greater than its target value. Together with the finite integer bounds (9), this proves:

**Lattice theorem.** The feasible integer potentials form a finite distributive lattice, with meet and join given by coefficientwise minimum and maximum. Its two extremal elements are (10).

The interval bounds in (9) do not say that every assignment lying independently between them is feasible; the edge inequalities still couple neighboring coefficients.

## Independence of the initial gauge

Replace the signed starting gauge by another one obtained through a polynomial \(g\) as in (5). Set \(g(*)=0\). The weight of every edge changes by
\[
\boxed{
a'(v,w)=a(v,w)+g(v)-g(w).
}
\tag{11}
\]
Consequently every cycle weight is unchanged. A path from \(*\) to \(v\) changes weight by \(-g(v)\), and a path from \(v\) to \(*\) changes weight by \(g(v)\). Therefore
\[
(f^{\min})'=f^{\min}-g,
\qquad
(f^{\max})'=f^{\max}-g.
\tag{12}
\]
Substituting into (5) shows that the two resulting positive triples \((C,R,S)\) are identical to those computed from the old signed gauge. Thus shortest paths define two canonical extremal cones for the vector \((A,B)\) itself, rather than an arbitrary matching dependent on a starting decomposition.

This is useful after [the physical canonical-gauge obstruction](ward-native-hhl-canonical-gauge-obstruction-38.md). A negative coefficient in one signed HHL gauge is not decisive; a negative cycle is. Conversely, a feasible potential repairs all signed coefficients simultaneously while retaining the exact vector.

## Local cycle limitation

The two elementary triangular cycle weights at \((i,j)\) are
\[
\begin{aligned}
C^0_{ij}+R^0_{ij}+S^0_{i,j-1}&=A_{ij},\\
C^0_{ij}+S^0_{ij}+R^0_{i-1,j}&=B_{ij}.
\end{aligned}
\tag{13}
\]
They are automatically nonnegative for the input considered here. Hence checking only the elementary triangles proves nothing beyond positivity of the individual vector entries. Longer cycles and cycles using the identified boundary carry the additional matching information.

For example, the exact inverse-system obstruction from batch 37 has native vector
\[
A=1+hu+u^2,
\qquad B=h+u+hu^2.
\]
The signed gauge (3) is
\[
C_0=(1+h)u,
\quad R_0=1-u+u^2,
\quad S_0=0.
\]
Here \(H=1,U=2\). The three-edge cycle
\[
*\xrightarrow{\ S^0_{00}=0\ }(0,0)
\xrightarrow{\ R^0_{01}=-1\ }(0,1)
\xrightarrow{\ S^0_{11}=0\ }*
\tag{14}
\]
has weight \(-1\), certifying the nonexistence of a positive cone. This remains an obstruction for that generic alternating inverse system, not for a Macdonald endpoint.

## Exact implementation

The [sparse integer implementation](ward_native_cone_potential_39.py) constructs (3) if needed, builds the complete graph, and applies Bellman--Ford to the graph and its reversal. It returns either both extremal positive cones or an explicit negative directed cycle. It verifies the polynomial identities and every returned nonnegativity claim exactly. Its core uses only the Python standard library.

The [saved demonstration](ward_native_cone_potential_39.json) uses existing exact inputs only:

* The already-established \((2,2,1)\) vector and its signed HHL gauge from batch 38. Both extremal positive cones are recovered, and changing to the independent initial gauge (3) produces the same extremal triples.
* The known inverse-system noncone, for which the solver returns (14).
* A boundary vector with \(U=0\), for which no potential vertex exists and the unique cone is retained.

For the existing \((2,2,1)\) HHL starting gauge, the extremal potentials are
\[
\begin{aligned}
f^{\min}&=u-3hu^2,\\
f^{\max}&=2+h+(6+3h)u+(3+2h)u^2+(1+2h)u^3.
\end{aligned}
\tag{15}
\]
The negative coefficient in \(f^{\min}\) illustrates why the potential should not be assumed positive. Full coefficient lists for both resulting cones are in the artifact. This is verification of a new algorithm on an existing endpoint, not a new isolated-source-order result or a repetition of the filling enumeration.

The demonstration command is
```sh
uv run --with sympy research/n4-sym-index-dressed-entropy/work/ward_native_cone_potential_39.py
```
Here SymPy is used only to read the previously saved polynomial strings. Given the complete coefficient arrays, the solver has \(O((HU+1)(H+1)(U+1))\) arithmetic complexity under the direct Bellman--Ford implementation, reducing to \(O(H^2U^2)\) when both degree bounds are positive. It never expands the integer multiplicities into individual matching vertices.

## Remaining uniform step

For every Macdonald endpoint, the HHL formula supplies an exact signed input and the theorem above supplies a finite necessary-and-sufficient positive-cone criterion. The all-shape problem is now equivalently to show that every directed cycle has nonnegative weight, or to construct one potential satisfying (7) uniformly. Elementary triangle positivity and the fixed total capacities from [batch 38](ward-native-hhl-local-block-obstruction-38.md) are necessary but insufficient.

A family-level proof can propose a closed potential and check only the three local coefficient inequalities in (7), avoiding a new matching construction at every parameter value. The present theorem identifies the canonical extremal choices and gives a diagnostic when such an ansatz fails. It does not establish the cycle inequalities for arbitrary partitions, prove the complete all-source second-thermal coefficient, or settle the entropy proposition.
