# Smooth contact bow with endpoint compatibility

Date: 2026-10-20. A finite contact graph with bounded directed path length admits an explicit smooth, endpoint-preserving multivariable contour bow, provided its nearby endpoint identifications introduce no directed cycle. The construction has a polynomial Jacobian cost even though the graph can have quadratically many edges. On a bounded two-orientation inner-level patch, positive physical returns bound the path length independently of the deficit. This reduces a possible regulator-free graph estimate to a finite endpoint compatibility condition. That condition has not been established for the actual shared-cut completed mean current; symmetric auxiliary cuts can violate it. The result below is conditional and does not prove the full mixed-current norm.

The actual physical arrows and their resonant obstruction are in [double-scalar-mixed-endpoint-ladder.md](double-scalar-mixed-endpoint-ladder.md). The Fourier tail available after a valid deformation is [double-scalar-quadratic-endpoint-tail.md](double-scalar-quadratic-endpoint-tail.md). The original source, trace and filter must remain those of [double-scalar-mixed-core-source.md](double-scalar-mixed-core-source.md).

## Contact and endpoint hypothesis

Consider a compact real product chain with \(v\) coordinates. After orienting a pole by its prescribed side, write its local linear denominator as

$$
L_e(z)-i\delta_e=z_{u(e)}-z_{v(e)}-c_e-i\delta_e,
\qquad \delta_e>0.
\tag{1}
$$

An arrow \(u(e)\to v(e)\) therefore asks for an increasing imaginary height. Its order is \(m_e\), and

$$
P=\sum_e m_e,\qquad E=\#\{e\}.
\tag{2}
$$

Analytic nonvanishing conversion factors from the physical exponential denominators are retained in the amplitude on their proved common tube. The amplitude may be coupled in all its variables.

An ordinary coordinate at a fixed interval endpoint has height zero. For a mean coordinate \(q\) and a raw relative coordinate \(u_i\), it is useful instead to use the absolute-root vertex \(r_i=q+u_i\). At either endpoint of \(u_i\), the height of \(r_i\) must equal the mean height. Thus a boundary face can identify two height vertices, rather than grounding both separately. At an endpoint of the mean interval, the mean vertex is grounded. These identifications express the original coordinate faces; they do not change the real trace.

Fix a tangential contact width \(\rho>0\). The quantitative hypothesis is:

* For every point of the real chain, select any collection of pole contacts with \(|L_e|\le2\rho\), and any endpoint identifications whose corresponding real coordinate is within \(2\rho\) of its face.
* After imposing those identifications and identifying every grounded vertex, the selected directed graph has no cycle.
* Every directed path in the resulting graph has at most \(K\) edges.

The hypothesis includes neighborhoods of the faces, not merely the absence of a cycle exactly on a face. A strict endpoint separation margin \(\mu\), together with a path-length bound, can imply it by choosing \(\rho\ll\mu/K\). Verifying that implication for a physical decomposition is a separate geometric step.

## Explicit smooth selection

Choose smooth scalar contact indicators \(\chi_e\), equal to one on \(|L_e|\le\rho\), zero on \(|L_e|\ge2\rho\), and with first derivative bounded by \(C/\rho\). Choose analogous indicators for the endpoint identifications. Let \(J\) be their total number; in the application \(J=O(E+v)\).

For each binary indicator pattern \(\sigma\), use the product weight

$$
w_\sigma(x)=
\prod_{\sigma_j=1}\chi_j(x)
\prod_{\sigma_j=0}(1-\chi_j(x)).
\tag{3}
$$

In (3), the two products are multiplied together:

$$
w_\sigma(x)=
\left(\prod_{\sigma_j=1}\chi_j(x)\right)
\left(\prod_{\sigma_j=0}(1-\chi_j(x))\right).
\tag{4}
$$

Consequently \(w_\sigma\ge0\) and \(\sum_\sigma w_\sigma=1\). Only patterns allowed by the contact hypothesis can have nonzero weight.

For such a pattern, contract its endpoint identifications. Give each vertex the length of a longest directed path ending there, and subtract the value at the grounded vertex. If no grounded vertex was present, append an isolated one first. Call the result \(h^\sigma\). Then

$$
|h^\sigma_a|\le K,\qquad
h^\sigma_{v(e)}-h^\sigma_{u(e)}\ge1
\tag{5}
$$

for every selected edge, and every selected endpoint identification is exact. Define

$$
H_a(x)=\frac{\varepsilon_0}{K+1}
\sum_\sigma w_\sigma(x)h^\sigma_a.
\tag{6}
$$

This is a smooth height field with \(|H_a|\le\varepsilon_0\). Every true pole contact has its indicator equal to one, so it is selected in every nonzero term of (6). Therefore

$$
H_{v(e)}-H_{u(e)}
\ge\frac{\varepsilon_0}{K+1}
\quad\text{when }L_e(x)=0.
\tag{7}
$$

The same statement holds throughout \(|L_e|\le\rho\). Every actual boundary identification is likewise satisfied by every nonzero term, hence by \(H\).

The number \(2^J\) of formal patterns does not enter the first derivative estimate. Differentiating the product weights and summing their absolute values gives

$$
\sum_\sigma |d w_\sigma|
\le C\sum_{j=1}^J |d\chi_j|.
\tag{8}
$$

Thus, for the linear physical contact coordinates,

$$
\|dH\|\le \frac{C\varepsilon_0 J}{\rho}.
\tag{9}
$$

The map \(z=x+i\eta H(x)\), \(0\le\eta\le1\), keeps the real coordinates unchanged. It is a genuine smooth multivariable chain homotopy; separable one-variable contours are not required. At \(L_e(x)=0\), the imaginary part of (1) stays strictly on its original side during the whole homotopy. On its terminal chain,

$$
|L_e(z)-i\delta_e|
\ge c\,\min\left(\rho,\frac{\eta\varepsilon_0}{K+1}\right).
\tag{10}
$$

For \(|L_e|>\rho\), this follows from the unchanged real part. For \(|L_e|\le\rho\), it follows from (7). Hence no divisor crosses the homotopy.

The coordinate-face condition is sufficient for the boundary term in Stokes' theorem to vanish. On a fixed-coordinate face, the corresponding holomorphic coordinate differential is zero on the swept face. On a raw endpoint face, \(dr_i=dq\), so \(dq\wedge dr_i=0\). The result is an exact deformation of the product current with its original endpoints.

A crude Hadamard estimate gives the logarithmic Jacobian allowance

$$
C v\log\left(2+\frac{v\varepsilon_0 J}{\rho}\right).
\tag{11}
$$

For \(v=O(D)\), \(J=O(D^2)\), and \(\rho\) independent of \(N\), this is \(O_\beta(D\log(D+2))\). It is not a quadratic regulator logarithm.

## Positive return and finite endpoint condition

Consider one inner radial level on the top mean arc. Let the vertex types be

$$
\sigma(\mathrm{raw})=0,\qquad
\sigma(+) =1,\qquad
\sigma(-)=-1.
\tag{12}
$$

Use centered phase \(z=\theta-\sigma d_u\), and put

$$
c_u=1-3d_u,\qquad e=d_t-d_u,\qquad
c_{\min}=1-3\max(d_t,d_u)>0.
\tag{13}
$$

A directed contact path with \(n\) outgoing external edges has displacement

$$
z_{\mathrm{start}}-z_{\mathrm{end}}
=n c_u-m e,\qquad
0\le m\le3n+\sigma_{\mathrm{end}}-\sigma_{\mathrm{start}}.
\tag{14}
$$

This is a finite overapproximation; the determinant incidence can remove candidate paths. With no outgoing edge, only the type-increasing paths \(-\to\mathrm{raw}\to+\), \(-\to+\), and their subpaths occur.

To see the length bound without assuming \(d_t=d_u\), center instead by \(d_{\max}=\max(d_t,d_u)\). The resulting coordinate is nonincreasing along every arrow and decreases by at least \(c_{\min}\) at every outgoing edge. If the bounded patch has width \(T\), then

$$
n\le T/c_{\min},\qquad
\text{path length}\le3\lfloor T/c_{\min}\rfloor+2.
\tag{15}
$$

When \(c_{\min}\ge c\beta\), this is independent of \(D\). Equation (14) gives only \(O((T/\beta)^2)\) candidate typed displacements. Denote their sets by \(\mathcal R_{\sigma\tau}\), retaining only nonempty paths of the indicated endpoint types.

The endpoint identification can be stated finitely at the level of this contact graph. Let the raw endpoints be \(q\pm L_0\). Identify them with one mean-height vertex \(M\). Identify every auxiliary arc endpoint with the ground vertex \(G\). If \(a,b\) are auxiliary endpoint coordinates centered according to their types, sufficient exclusions are:

* \(2L_0\notin\mathcal R_{00}\).
* \(a-b\notin\mathcal R_{\sigma\tau}\) for every ordered pair of auxiliary endpoints of types \(\sigma,\tau\).
* \(a-b+(s'-s)L_0\notin\mathcal R_{\sigma0}+\mathcal R_{0\tau}\) for \(s,s'\in\{-1,1\}\).
* At either mean endpoint \(q=\pm W\), exclude \(a-(q+sL_0)\in\mathcal R_{\sigma0}\) and \((q+sL_0)-a\in\mathcal R_{0\sigma}\).

The first exclusion prevents a cycle through \(M\), the second a cycle through \(G\), and the third a cycle through both. The mean coordinate cancels from the third comparison. The last exclusion applies when the mean endpoint also grounds \(M\). Since the uncontracted graph has no directed cycle, a new simple cycle must pass through \(M\), \(G\), or both, so these comparisons suffice at the abstract contact-graph level.

A quantitative margin in these exclusions is needed for the nearby-contact hypothesis preceding (3). The resonant ladder of mixed-endpoint-ladder violates the first exclusion. At equal phases, symmetric positive and negative auxiliary cuts can violate the second through a zero-return product contact. Merely changing \(L_0\) therefore does not verify the actual shared-cut geometry.

Choosing generic staggered cut endpoints and a nonresonant compact width is a possible way to satisfy the finite exclusions. This note does not identify an exact covering and grouping of the complete physical mean current using such choices. It does not discard the transition chain or declare the original hard angular indicator holomorphic.

## Fourier and radial allowance

Suppose the source remains in its proved fixed tube under this deformation, and let \(\Gamma=O(D)\) be the total absolute coefficient of the raw variables in the original real Fourier phase. Choose

$$
\eta(\ell)=\frac1{1+|\ell|/N}.
\tag{16}
$$

The Fourier modulus is at most \(e^{C\Gamma N}\) in the scaled physical coordinates. Equations (10) and (16) give a pole factor

$$
\left[
C\max\left(\rho^{-1},(K+1)/\varepsilon_0\right)
\right]^P
(1+|\ell|/N)^P.
\tag{17}
$$

The first bracket in (17) is raised to \(P\) and multiplied by the second factor. There is no \(N^P\) prefactor. With the physical weighted-amplitude hypothesis of quadratic-endpoint-tail, \(P=O(D^2)\) is then compatible with its degree \(\lceil m^2/2\rceil\) for \(D\le\kappa N\). The inherited external coefficient mass and the signed low-Fourier core hypothesis remain required.

This bow can also respect an already broadened radial staircase. If a block has multiplicity \(n_j\), reserve a normal slab of width \(c\beta n_j/D\), and restrict its bow to that slab. For \(P_j\le Cn_j^2\), the smaller width adds at most

$$
C\sum_j n_j^2\log(D/n_j)\le C D^2,
\qquad \sum_j n_j=D.
\tag{18}
$$

Indeed, with \(p_j=n_j/D\), use \(p_j^2\log(1/p_j)\le C p_j\). Linear raw-pole costs add at most \(C D\log(D+2)\). Thus fitting a conditional equal-level bow inside the staircase need not recreate a \(D^2\log N\) loss.

## Remaining requirement

The smooth selection argument proves a contour homotopy under its nearby-contact and endpoint hypotheses, rather than merely a pointwise feasibility statement. It retains the original Fourier trace and can retain the actual source and collective filter when their common tube is supplied.

The unresolved physical step is to realize those hypotheses on an exact completed mean-current decomposition. Shared auxiliary cuts, captured composite strata, and compatibility between adjoining mean pieces must be handled in that construction. The endpoint ladder and the symmetric-cut product contact show why the condition cannot simply be assumed. No full mixed-current suppression estimate follows from this note alone.
