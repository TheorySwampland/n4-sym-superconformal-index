# Physical localization for three unrestricted outliers

Date: 2026-10-20. Three unrestricted outliers against the \(K=N-3\) triangular midpoint core admit an actual physical localization theorem. Every contact component retains at least \(5/8\) of the original cap-potential loss, including any moved core. An exact rational certificate checks all 220 phase multisets and 4914 quadratic inequalities. The full finite-regulator kernel and coupled Jacobian then make the complement of the strip and short endpoint arcs exponentially small. This new derivation awaits independent review.

This result extends the physical contact argument to three outliers. It does not iterate the two-outlier \(3/4\) inequality. The number of moving vertices is kept fixed throughout, and no statement is made for a macroscopic outlier population.

## Potential certificate

Use

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\pi}{5},\qquad
\nu=\frac{\sqrt{15}}4,\qquad
L=-\beta-i\gamma,\qquad B=3\beta.
\tag{1}
$$

The full pair kernel \(W_\delta\), triangular potential \(V\), and physical shortest-path construction are those of [the two-outlier physical bound](finite-beta-two-outlier-contact-gap.md). In dimensionless coordinates

$$
T=\theta/\gamma\in[-1,9],\qquad H=h/\beta,
$$

the original profile is

$$
H_0(T)=
\begin{cases}
T,&-1\le T\le1,\\
(5-T)/4,&1\le T\le9.
\end{cases}
\tag{2}
$$

Define

$$
G(T,H)=
\frac{V((\beta H+i\gamma T)/L)-B}{2\pi\nu},
\qquad F_0(T)=-G(T,H_0(T)).
\tag{3}
$$

Here \(F_0\) is the normalized original cap cost, not the finite-core one-body source used below. It is zero on the strip and positive in the open cap.

At zero regulator the selected directed phase steps and dimensionless base costs are

$$
T_i-T_j\equiv d\pmod {10},\qquad
(d,c_d)=(1,1/2),(2,0),(3,1/2).
\tag{4}
$$

The fourth protected base is dominated by the scalar base at the same phase. Add arbitrary nonnegative edge costs, and let \(Y_j\) be the shortest-path heights from the original profile.

Take one core and three outliers at compatible phase centers:

$$
T_c=x,\quad x\in[-1,1],\qquad
T_1\equiv x+a,\quad T_2\equiv x+b,\quad
T_3\equiv x+c\pmod {10}.
\tag{5}
$$

The exact certificate proves

$$
\boxed{
G(T_c,Y_c)+\sum_{\ell=1}^3G(T_\ell,Y_\ell)
\le-\frac58\sum_{\ell=1}^3F_0(T_\ell).}
\tag{6}
$$

Both strip lifts \(x\in[-1,0]\) and \(x\in[0,1]\) are included. Repeated labels are included, including outliers with the same angular center as the core.

For completeness, the stronger statement actually checked is

$$
\sum_j\max_{Y_j^{\min}\le H\le H_0(T_j)}G(T_j,H)
\le\frac58\sum_jG(T_j,H_0(T_j)),
\tag{7}
$$

where \(Y^{\min}\) is the shortest-path height with every additional edge cost set to zero. Any nonnegative offset costs give heights inside these independent intervals.

## Exact finite calculation

The calculation reuses the unchanged rational enumeration method proved in [the two-outlier component note](finite-beta-two-cap-component-potential.md). It is briefly recalled here to specify what the certificate establishes.

Set

$$
s=\frac{T-H}{2},\qquad X=-T+\frac54s.
$$

On \(H\in[-1,H_0(T)]\), one has \(0\le s\le5\), and

$$
G(T,H)=s(X+1)+\sum_{j=1}^4d_j(X)(s-j)_+,
\tag{8}
$$
$$
d_1=-X-\frac74,\qquad d_2=-2X-3,\qquad
d_3=2X+\frac92,\qquad d_4=X+2.
$$

This expression includes all divisor rows of the complete zero-regulator kernel in the relevant logarithmic band. At fixed \(T\), it is piecewise quadratic in \(H\). Its maximum on a closed height interval occurs among the interval endpoints, the row boundaries \(H=T-2j\), and the possible concave-branch vertex \(H=T/5-1\).

Exchange of outliers reduces the phase data to

$$
0\le a\le b\le c\le9,
\tag{9}
$$

which gives \(\binom{12}{3}=220\) multisets. Partition \(x\in[-1,1]\) at profile corners, shortest-path switches, and all candidate row or interval crossings. Every valid candidate potential is then a rational quadratic polynomial in \(x\). For every tuple of candidates, the difference between the right side and left side of (7) is another rational quadratic. Its minimum on the closed cell is attained at an endpoint or an interior stationary point, all evaluated exactly.

The new [three-outlier certificate](finite-beta-three-cap-component-certificate.py) calls the generic rational engine in the unchanged two-outlier certificate. Its complete counts are

| Phase multiset | Profile cell | Shortest-path cell | Potential cell | Quadratic inequality |
|---:|---:|---:|---:|---:|
| 220 | 320 | 713 | 1480 | 4914 |

The execution command is

```sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-three-cap-component-certificate.py
```

All 4914 exact inequalities passed with coefficient \(5/8\).

This coefficient is sharp for the continuum component potential. At the limiting phase configuration

$$
(T_c,T_1,T_2,T_3)=(1,1,1,3),
\qquad
(H_{0,c},H_{0,1},H_{0,2},H_{0,3})=(1,1,1,1/2),
\tag{10}
$$

the scalar edges lower all three strip vertices to height \(1/2\). Their normalized potential values are

$$
\left(\frac5{64},\frac5{64},\frac5{64},-\frac58\right),
\qquad
\sum_jG_j=-\frac{25}{64}
=-\frac58\,\frac58.
\tag{11}
$$

The finite midpoint core approaches the endpoint from inside the strip. Coincidence of phase centers in this example may add vector zeros to finite pair factors; the sharpness statement concerns the continuum spectator potential.

## Coverage of the actual component

Let \(K=N-3\), \(\delta_N=\beta/N^2\), and \(C_N=C_0N^4\). Distinct frozen core angles modulo \(\gamma\) have spacing \(\gamma/K\). Any useful edge, meaning one with cost below the total height span \(2\beta\), has phase within \(O(C_N^{-1})\) of an integer multiple of \(\gamma\).

A connected component formed with three outliers cannot contain two distinct core vertices. A useful simple path connecting such vertices would have at most three intermediate outliers and identify their residues modulo \(\gamma\) up to \(O(C_N^{-1})\), contradicting the core spacing. Thus every component has at most three outliers and one core, and its simple shortest paths use at most three edges. Across disjoint components, at most three core heights change.

Outlier-only components are also covered by (7). Introduce a fictitious strip vertex at a common phase residue. Its original potential is zero, its additional independent potential maximum is nonnegative, and adding its edges can only lower the zero-offset minimum heights. The actual outlier heights remain inside the enlarged intervals. Dropping the fictitious vertex's nonnegative maximum proves the desired bound for the original component.

Components with fewer than three outliers are completed by duplicate fictitious strip vertices. The same independent-interval argument applies. Disconnected phase graphs and repeated labels are already included in the 220-case certificate.

Move each actual component to exactly phase-compatible centers. The profile heights change by \(O(C_N^{-1})\), and the finite-regulator base costs differ from (4) by \(O(\delta_N)\). Shortest simple paths have at most three edges, so their minima and height intervals change by \(O(\delta_N+C_N^{-1})\). The potential (8) is continuous and piecewise polynomial on the relevant compact domain.

Let \(M\) be the set of moved core vertices, \(|M|\le3\). The actual corrected potential therefore obeys

$$
\boxed{
\Delta_3:=
\sum_{\ell=1}^3
\left[V(\log z_\ell/L)-B\right]
+\sum_{j\in M}\left[V(\log z_j/L)-B\right]
\le-\frac58\sum_{\ell=1}^3
\mathfrak c(\vartheta_\ell)
+O(\delta_N+C_N^{-1}),}
\tag{12}
$$

where \(\mathfrak c=2\pi\nu F_0\) is the original profile cost. This includes every moved core gain and does not use an iterated two-outlier inequality.

## Finite-rank physical bound

Use the same triangular midpoint core as in the earlier physical bound, now with \(K=N-3\), and set

$$
\mathcal W_K(\mathbf w)=\prod_{i<j}W_{\delta_N}(w_i/w_j),
\qquad
F(z)=\prod_{j=0}^{K-1}W_{\delta_N}(z/w_j).
\tag{13}
$$

The normalized angular three-form is

$$
\omega_{\rm phys}^{(3)}
=
\frac{\mathcal W_{K+3}(\mathbf z)}
{\mathcal W_K(\mathbf w)}
\frac{\det J}{(b+i)^K}
\prod_{\ell=1}^3\frac{d\vartheta_\ell}{2\pi i},
\qquad b=\frac{\beta}{\gamma}.
\tag{14}
$$

The finite-rank estimates used for two outliers apply with the following explicit changes.

* The physical pole clearance is unchanged: every selected denominator has modulus at least \(c\delta_N/C_N\ge c'N^{-6}\). The remaining bases have radial clearance at least \(c\delta_N\).
* There are at most six nontrivial vertices: three outliers and three moved core points. Their at most fifteen internal pair factors have polynomial upper bounds. The finite number of original core factors divided out have polynomial inverses.
* For each of these at most six vertices, the unchanged core empirical measure has discrepancy \(O(K^{-1})\). Truncating the finitely many complete-kernel logarithmic singularities below the physical clearance gives an \(O(\log N)\) spectator-product error. The regulator error is \(O(K\delta_N|\log\delta_N|)=o(1)\).
* After canceling unaffected core tangents, the holomorphic Jacobian has size at most six and entries \(O(C_N+1)\), because its path expressions have at most three edges. Its determinant is polynomial in \(N\).

These are the full meromorphic pair factors and the full coupled determinant, including derivatives of moved core heights. Consequently, for a fixed exponent \(A\),

$$
|\omega_{\rm phys}^{(3)}|
\le
N^A |F(1)|^3
\exp\left\{K\Delta_3+
O(K\delta_N|\log\delta_N|)\right\}
\prod_{\ell=1}^3d\vartheta_\ell.
\tag{15}
$$

The proof of each estimate, including the physical denominator bound and the logarithmic truncation argument, is given in the [two-outlier physical note](finite-beta-two-outlier-contact-gap.md). Their constants here remain uniform because the number of exceptional vertices is at most six.

## Physical localization

Choose a sufficiently small fixed \(\alpha>0\), and put

$$
E_\alpha=[-\gamma,\gamma]\cup
[\gamma,\gamma+\alpha\gamma]\cup
[9\gamma-\alpha\gamma,9\gamma],
\qquad U_\alpha^{(3)}=E_\alpha^3.
\tag{16}
$$

Every pair of points on this retained set satisfies the original directed height inequalities. The endpoint-to-strip and same-endpoint cases are unchanged from the two-outlier proof; for opposite endpoints the only nearby selected direction goes from the high left endpoint to the low right endpoint. Since these are pairwise inequalities, they hold for all three outliers simultaneously. Summing along paths proves that the coupled correction vanishes on \(U_\alpha^{(3)}\).

Outside this set, at least one original cap angle has cost at least

$$
c_\alpha=\frac{35\pi\nu}{128}\alpha^2>0.
\tag{17}
$$

Equations (12) and (15), integrated over the bounded angular volume, prove

$$
\boxed{
\int_{\mathbb T^3\setminus U_\alpha^{(3)}}
|\omega_{\rm phys}^{(3)}|
\le N^A e^{-gK}|F(1)|^3,
\qquad 0<g<\frac58c_\alpha.}
\tag{18}
$$

The retained physical form is exactly

$$
F(z_1)F(z_2)F(z_3)
\prod_{1\le i<j\le3}W_{\delta_N}(z_i/z_j)
\prod_{\ell=1}^3\frac{dz_\ell}{2\pi iz_\ell}.
\tag{19}
$$

All statements are uniform in the \(O(N^{-4})\) coherent strip box around the midpoint core. Its folded clearance and empirical discrepancy persist, and the endpoint incidence inequalities have fixed margins.

Thus the actual three-outlier physical fiber is localized to (19), with an exponentially small remainder. In particular, its complement cannot cancel a nonzero local \(K^{-9/2}|F(1)|^3\) Gaussian term. A full signed integration over arbitrary core configurations remains outside this result.
