# A contact-local coupled gauge cycle

Date: 2026-10-20. A shortest-path construction extends an arbitrary bounded radial profile to a closed coupled gauge cycle that avoids a prescribed finite set of oriented pair poles. The cycle agrees exactly with the product profile away from small resonant-contact sets. It therefore avoids the shared-gate feature whereby one exterior eigenvalue returns every other eigenvalue to the original circle.

For the physical benchmark, three oriented pole families suffice, with all remaining poles excluded by the same height-span condition as in [finite-beta-coupled-regular-source.md](finite-beta-coupled-regular-source.md). The construction is exact at finite rank and retains the complete physical source. It does not bound the integral of its contact regions or establish a pressure. These new deductions await independent review.

## Finite oriented pole family

Let

$$
a_\ell=e^{-\gamma_\ell+i\phi_\ell},
\qquad \gamma_\ell>0,\qquad 1\le\ell\le L,
\tag{1}
$$

be finitely many denominator bases. The corresponding pair divisors are

$$
1-a_\ell z_j/z_i=0,\qquad i\ne j.
\tag{2}
$$

All ordered pairs are included. Choose a periodic Lipschitz real profile $h$ on the angle circle, and set

$$
h_{\min}=\min h,\qquad h_{\max}=\max h,\qquad
S=h_{\max}-h_{\min}.
\tag{3}
$$

The desired product profile is $z_j=e^{h(\theta_j)+i\theta_j}$. It need not itself be homologous to the original product circle through common contours.

Write $d_{\mathbb T}$ for angular distance in $[0,\pi]$. For a constant $C>0$ and distinct vertices $i,j$, assign the directed edge cost

$$
c_{ij}(\boldsymbol\theta)
=\min_{1\le\ell\le L}
\left\{\frac{\gamma_\ell}{2}
+C\,d_{\mathbb T}(\theta_j-\theta_i,-\phi_\ell)\right\}.
\tag{4}
$$

Every edge has cost at least $\gamma_{\min}/2>0$. Let $d_{ij}$ be the shortest directed path cost from $i$ to $j$, allowing the empty path $d_{ii}=0$. A minimizing nonempty path is simple, since removing a repeated-vertex cycle strictly lowers its cost. Thus only finitely many paths of at most $N-1$ edges are needed.

Define the corrected height by

$$
\boxed{
v_j(\boldsymbol\theta)
=\min_{1\le i\le N}
\{h(\theta_i)+d_{ij}(\boldsymbol\theta)\}.}
\tag{5}
$$

This is a permutation-equivariant, periodic Lipschitz function. Two elementary properties are

$$
h_{\min}\le v_j\le h(\theta_j)\le h_{\max},
\qquad
v_j-v_i\le c_{ij}.
\tag{6}
$$

The first uses nonnegative path costs and the empty path. For the second, append the edge $i\to j$ to any path ending at $i$ and then minimize. A path with a repeated vertex can be shortened, so it remains an admissible upper bound for the shortest distance.

## Exact homotopy and clearance

Use the coupled logarithmic graph

$$
z_j(\tau,\boldsymbol\theta)
=\exp[\tau v_j(\boldsymbol\theta)+i\theta_j],
\qquad 0\le\tau\le1.
\tag{7}
$$

Its angular projection is the identity, so each image is an embedded Lipschitz real torus with its orientation inherited from $\mathbb T^N$. The homotopy begins at the original unit torus.

At a putative pole in (2), the angular equation is

$$
\theta_j-\theta_i=-\phi_\ell\pmod{2\pi}.
$$

Equations (4) and (6) then give $v_j-v_i\le\gamma_\ell/2$. Hence

$$
\tau(v_j-v_i)\le\max\{0,v_j-v_i\}
\le\gamma_\ell/2<\gamma_\ell.
\tag{8}
$$

The radial pole equation $\tau(v_j-v_i)=\gamma_\ell$ is impossible. Thus (7) avoids every divisor in (2), for all configurations and every positive $\gamma_{\min}$.

There is a quantitative bound. Assume $C\ge\max_\ell\gamma_\ell$, and put

$$
\varepsilon=d_{\mathbb T}(\theta_j-\theta_i,-\phi_\ell).
$$

If $\varepsilon\le\gamma_\ell/(4C)$, then

$$
|a_\ell z_j/z_i|
\le \exp[-\gamma_\ell+\gamma_\ell/2+C\varepsilon]
\le e^{-\gamma_\ell/4}.
$$

If $\varepsilon>\gamma_\ell/(4C)$, the elementary angular lower bound for $|1-re^{i\varepsilon}|$ applies, uniformly in $r\ge0$. Consequently

$$
\boxed{
|1-a_\ell z_j/z_i|
\ge
\min\left\{
1-e^{-\gamma_\ell/4},
\sin\frac{\gamma_\ell}{4C}
\right\}.}
\tag{9}
$$

The second sine argument is at most $1/4$ under the stated choice of $C$. In particular, polynomially small $\gamma_{\min}$ and polynomially large $C$ entail only polynomial losses per retained Cauchy entry.

Any additional denominator base with $-\log|a|>S$ is automatically safe, independently of its phase, since (6) gives

$$
|az_j/z_i|\le e^{S+\log|a|}<1.
\tag{10}
$$

## Exact preservation of an arc

Suppose the selected phases have representatives $0<\phi_\ell<2\pi$. Let $J$ be an angular interval of width

$$
W<\min_\ell(2\pi-\phi_\ell),
\tag{11}
$$

and suppose $h$ is nondecreasing on $J$. Set

$$
\eta=\min_\ell\{\phi_\ell,2\pi-\phi_\ell-W\}>0.
\tag{12}
$$

If

$$
C\eta\ge S,
\tag{13}
$$

then the construction leaves the entire product arc unchanged:

$$
\boxed{
\boldsymbol\theta\in J^N
\quad\Longrightarrow\quad
v_j(\boldsymbol\theta)=h(\theta_j)
\quad\text{for every }j.}
\tag{14}
$$

Indeed, if $\theta_j-\theta_i\le0$ in the chosen interval coordinates, monotonicity gives $h(\theta_j)-h(\theta_i)\le0\le c_{ij}$. If the difference is positive, then its distance from $-\phi_\ell$ modulo $2\pi$ is at least $\min\{\phi_\ell,2\pi-\phi_\ell-W\}$ for every $\ell$. Equations (12)--(13) give $c_{ij}\ge S\ge h(\theta_j)-h(\theta_i)$.

Thus the original heights satisfy every edge inequality on $J^N$. Summing them along a path gives $h(\theta_j)\le h(\theta_i)+d_{ij}$. Together with the empty path in (5), this proves (14).

Only the geometry on $J$ is used. Outside $J$, the periodic extension of $h$ may be arbitrary within the fixed range (3).

## Locality in the contact graph

For each angle configuration, define the directed contact graph by retaining exactly those edges for which

$$
c_{ij}<S.
\tag{15}
$$

Any nontrivial path that decreases the value in (5) must use only these edges: one edge of cost at least $S$ already makes its total cost at least $S$, and then

$$
h(\theta_i)+d_{ij}\ge h_{\min}+S=h_{\max}\ge h(\theta_j).
$$

Consequently the height at a vertex depends only on its contact component, with edge directions retained for the shortest-path calculation. In particular,

$$
j\text{ isolated in the underlying contact graph}
\quad\Longrightarrow\quad
v_j=h(\theta_j).
\tag{16}
$$

A component on which the original heights already satisfy every edge inequality is unchanged as well. An exterior angle therefore does not force an unrelated bulk component to return to unit modulus.

Every contact edge lies in one of the explicit thin angular sets

$$
d_{\mathbb T}(\theta_j-\theta_i,-\phi_\ell)
<\frac{S}{C}.
\tag{17}
$$

If $S/C\le\pi$, normalized Lebesgue measure on $\mathbb T^N$ gives, by a union bound,

$$
\operatorname{vol}
\{\boldsymbol\theta:\text{there is a contact edge}\}
\le
\frac{L\,N(N-1)S}{\pi C}.
\tag{18}
$$

Outside this set the coupled cycle is exactly the product graph of $h$.

Equation (18) is a geometric volume estimate, not an estimate for the gauge-integral contribution. The integrand and the Jacobian may concentrate in the same thin sets. Shrinking their unweighted volume does not justify discarding them.

## Jacobian and contour identity

Let $L_h$ be a Lipschitz constant for $h$. Each edge cost is $2C$-Lipschitz in the $\ell^\infty$ metric on angle vectors. The shortest-path formula therefore gives a componentwise bound

$$
\operatorname{Lip}_{\infty}(v_j)
\le L_h+2C(N-1).
\tag{19}
$$

At almost every angle vector the differential exists and the holomorphic volume form pulls back with

$$
\mathcal J_{N,\tau}
=\det(I-i\tau Dv).
\tag{20}
$$

Using the row $\ell^1$ derivative bound from (19) and Hadamard's inequality yields

$$
\boxed{
|\mathcal J_{N,\tau}|
\le [1+L_h+2C(N-1)]^N.}
\tag{21}
$$

For $C=C_N$ growing polynomially in $N$, the logarithm of this upper bound is $O(N\log N)$. No nonzero lower bound for (20) is asserted. The real graph remains embedded even where its holomorphic volume form vanishes.

The usual contour identity applies to this Lipschitz homotopy. For completeness, it can be interpreted by smooth approximation within the strict clearance. A periodic mollification of radius $r$ changes the right side of an edge inequality by at most $2Cr$. Taking $r<\gamma_{\min}/(8C)$ preserves a strict radial gap at every selected pole phase. The smoothed graphs are smooth closed tori avoiding all pole divisors, and the straight interpolation to the Lipschitz graph retains the same strict gaps. Stokes' theorem, or its limit for the resulting Lipschitz currents, gives

$$
\boxed{
\int_{\mathbb T^N}\Omega
=\int_{\mathcal C_{N,1}}\Omega}
\tag{22}
$$

for every holomorphic top form $\Omega$ on a neighborhood of the swept homotopy. Forms meromorphic on a larger domain are allowed when their pole divisors are excluded as above. Zeros of the form introduce no obstruction.

## Complete physical benchmark

Use the benchmark parameters and exact product in [finite-beta-coupled-regular-source.md](finite-beta-coupled-regular-source.md). The selected bases are

$$
\begin{array}{c|c|c}
a_\ell&\gamma_\ell&\phi_\ell\\ \hline
t&\delta&2\pi/5\\
v&\beta-\delta/2&3\pi/5\\
tp&\beta+\delta&\pi/5.
\end{array}
\tag{23}
$$

Every other regular denominator base has logarithmic radial distance at least $2\beta-\delta/2$. Thus, for

$$
0<\delta<\beta,\qquad S<2\beta-\delta/2,
\tag{24}
$$

the cycle (7) avoids every scalar and regular pole of the exact physical conditional integral. The infinite regular pair product converges normally on the swept compact cycle; its tail is controlled by the same geometric series as in the source note. The first-mode subtraction is entire, and the diagonal pair factors are retained.

An increasing desired arc of width $W<7\pi/5$ satisfies (11). Choosing $C$ to satisfy (13) preserves its full product exactly. At the balanced regulator $\delta_N=\beta/N^2$, one may for example choose $C_N=C_0N^4$ with $C_0$ fixed large enough. Then:

* The desired product arc is retained exactly.
* The cycle is pole-free for the complete physical conditional integrand.
* Every selected denominator has polynomial inverse clearance.
* The scalar Cauchy determinant and the Jacobian have upper logarithmic costs $O(N\log N)$.
* The parameter region where the cycle differs from the arbitrary product profile has ordinary volume $O(N^{-2})$.

The scalar statement uses the exact Cauchy determinant, rather than multiplying $N(N-1)$ separate scalar-denominator bounds. Its prefactor has logarithmic modulus $O(N)$ at $\delta_N$, and (9) bounds each matrix entry by a polynomial in $N$.

For the regular factor, a separate estimate is still needed near the contact set. Its nearest denominators occur for many ordered pairs, so the preceding scalar determinant argument does not eliminate a possible order-$N^2$ contact contribution.

## Remaining analytic task

This construction strengthens the available contour geometry. The shared gate in [finite-beta-coupled-gate-cycle.md](finite-beta-coupled-gate-cycle.md) preserves a monotone product patch but moves the whole bulk when one coordinate leaves its support. The present cycle changes only components linked by narrow resonant contacts, while agreeing with a chosen product profile everywhere else.

The resulting exact decomposition makes contact components explicit. A pressure proof would have to estimate their signed integrals, including dense components, and compare the complete physical action on the remaining product region. The thin-set volume estimate (18) and the subquadratic Jacobian bound (21) do not supply those estimates. In a shrinking-contact limit, derivative factors and pole factors can retain residue-sized contributions.

No claim is made that the scalar critical profile is also critical for the complete higher-mode source, that the full cycle has one dominant phase, or that the desired coefficient-window entropy follows from contour legality alone.
