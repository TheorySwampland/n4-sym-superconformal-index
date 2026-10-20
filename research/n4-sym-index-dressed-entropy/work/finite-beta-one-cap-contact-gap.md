# Exponential gap on the physical one-cap contact fiber

Date: 2026-10-20. Against the explicit triangular midpoint core, the one-cap shortest-path correction changes at most one core height or the outlier height at a time. Only the scalar family can cross a pole. Every active correction path has a strict full-source potential gap, including the change in core interactions when a core height moves. The exact coupled Jacobian and the integrable scalar pole layer then give an exponentially small absolute bound for the complete contact contribution when the core rank is proportional to the physical rank. These deductions have a complete argument below and await independent review.

This concerns the angularly projected one-outlier fiber of the full coupled top form. It supplies the interior contact estimate needed to combine the endpoint theorem with a complete cap integral. It does not control several simultaneous cap variables or perform the remaining signed core integral.

## Setup

Use the complete pair kernel and physical cycle of [the triangular lift cycle](finite-beta-triangular-lift-cycle.md):

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\pi}{5},\qquad
\nu=\frac{\sqrt{15}}4,\qquad
L=-\beta-i\gamma,\qquad p=e^L,
$$
$$
\delta=\delta_N=\frac{\beta}{N^2},\qquad
t=e^{-\delta+2i\gamma},\qquad
v=p e^{4i\gamma+\delta/2},
$$
$$
W_\delta(x)=
\frac{\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)
\Gamma_e(vx;p,p)^2\Gamma_e(v/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)}.
\tag{1}
$$

Let \(c_0N\le K\le N-1\), where \(c_0>0\) is fixed, and freeze the core angles at

$$
s_j=\frac{j+1/2}{K},\qquad
\epsilon_j=
\left\lfloor\frac{(j+1)^2}{2K}\right\rfloor
-\left\lfloor\frac{j^2}{2K}\right\rfloor,\qquad
r_j=s_j-\epsilon_j,\qquad
w_j=p^{r_j}.
\tag{2}
$$

Thus

$$
\theta_j=-\gamma r_j,\qquad
h_j=-\beta r_j,\qquad
x_j=\frac{\theta_j}{\gamma}=-r_j\in(-1,1).
\tag{3}
$$

The moving cap angle is \(\gamma\le\theta_o\le9\gamma\), with naive height

$$
h_D(\theta_o)=\beta\frac{5-\theta_o/\gamma}{4}.
\tag{4}
$$

Write

$$
b=h_J'=\frac{\beta}{\gamma},\qquad
a=h_D'=-\frac{\beta}{4\gamma}.
\tag{5}
$$

Take \(C=C_N=C_0N^4\) in the shortest-path construction. Its selected bases and edge offsets are

$$
\begin{array}{c|c|c}
\text{base}&\lambda=-\log|\text{base}|&\phi\\ \hline
t&\delta&2\gamma\\
v&\beta-\delta/2&3\gamma\\
tp&\beta+\delta&\gamma\\
vp&2\beta-\delta/2&2\gamma .
\end{array}
\tag{6}
$$

The edge \(i\to j\) has cost

$$
c_{ij}=\min_\ell\left\{\lambda_\ell/2+
C\,d_{\mathbb T}(\theta_j-\theta_i,-\phi_\ell)\right\}.
\tag{7}
$$

Let \(u_j\) be the resulting shortest-path heights and \(z_j=e^{u_j+i\theta_j}\). Set

$$
\mathcal W_K(\mathbf w)=\prod_{i<j\le K}W_\delta(w_i/w_j),
\qquad
F(z)=\prod_{j\le K}W_\delta(z/w_j).
\tag{8}
$$

The index \(j\le K\) in products denotes the \(K\) core variables of (2), independently of their zero-based labels there.

## Isolated edge geometry

The core angles are pairwise distinct modulo \(\gamma\), with exact spacing \(\gamma/K\). Consequently every core-to-core edge has cost at least \(C\gamma/K>2\beta\) for large \(N\). A path containing such an edge cannot improve any height.

A cheap edge involving the outlier must lie within angular distance \(2\beta/C\) of a selected phase. Its possible centers are

$$
\begin{array}{c|c|c}
\text{direction}&\text{center}&\text{cap range}\\ \hline
o\to j&\theta_o=\theta_j+m\gamma&[\gamma,4\gamma]\\
j\to o&\theta_o=\theta_j-m\gamma+10\gamma&[6\gamma,9\gamma],
\end{array}
\qquad m=1,2,3.
\tag{9}
$$

Centers outside the cap interval are omitted. Distinct centers within either range differ by at least \(\gamma/K\). The two direction ranges are disjoint. The two bases at \(m=2\) have the same phase, and the \(t\) cost is strictly smaller than the \(vp\) cost.

Since \(C/K\to\infty\), the neighborhoods in (9) are disjoint for large \(N\). There is therefore at most one cheap directed edge at each cap angle. No two-edge propagation through the outlier is possible. In a band with edge \(i\to j\), the shortest-path formula reduces exactly to

$$
u_j=\min\{h_j,h_i+\lambda/2+C|\varepsilon|\},
\qquad u_l=h_l\quad(l\ne j),
\tag{10}
$$

where \(\varepsilon=\theta_j-\theta_i+\phi\), using the local angular representative.

At a center with \(o\to j\), write \(x=x_j\). The height difference to be corrected is

$$
D_m=h_j-h_D(\theta_j+m\gamma)
=\frac{\beta}{4}(5x+m-5).
\tag{11}
$$

At the reflected center with \(j\to o\), write \(q=-x_j\); the same formula holds with \(x\) replaced by \(q\). Put \(\eta=\delta/\beta=N^{-2}\). The complete classification is

$$
\begin{array}{c|c|c}
\text{base}&\text{active center, in }x\text{ or }q&\text{crossed selected pole}\\ \hline
tp&\text{none}&\text{none}\\
t&(3+2\eta)/5<x<1&(3+4\eta)/5<x<1\\
v&(4-\eta)/5<x<1&\text{none}\\
vp&\text{dominated by }t&\text{none}.
\end{array}
\tag{12}
$$

The word “crossed” means \(D_m>\lambda\), as distinct from the geometric activation condition \(D_m>\lambda/2\). For \(tp\), the maximum possible \(D_1\) is \(\beta/4<\lambda_{tp}/2\). For \(v\), the maximum \(D_3\) is \(3\beta/4<\lambda_v\). The scalar radial range is also far below the \(vp\) pole.

The half-grid arithmetic separates every center from the limiting activation boundaries by a multiple of \(1/K\). Indeed, each positive \(x\) or \(q\) equals an odd integer divided by \(2K\), so

$$
\min\left\{\left|x-\frac35\right|,
\left|x-\frac45\right|\right\}\ge\frac1{10K}.
\tag{13}
$$

For \(K\le N-1\) and large \(N\), the \(O(N^{-2})\) shift in (12) is smaller than this distance. In particular the naive cap does not meet a scalar pole at a contact center. Band endpoints and threshold changes caused by their \(O(C^{-1})\) width do not affect the classification for large \(N\).

## Projected holomorphic Jacobian

The relevant one-dimensional density is the coefficient of the frozen angular core measure in the pulled-back full top form. It need not equal a one-variable integral with all complex core values fixed.

More precisely, let

$$
J_{\ell m}=\partial_{\theta_m}u_\ell+i\delta_{\ell m}.
$$

After dividing out the original core factor and its tangent measure, the conditional one-form is

$$
\boxed{
\omega_{\rm phys}(\theta_o)=
\frac{\mathcal W_{K+1}(\mathbf z)}{\mathcal W_K(\mathbf w)}
\frac{\det J}{(b+i)^K}
\frac{d\theta_o}{2\pi i}.}
\tag{14}
$$

Equivalently, its product with
\(\mathcal W_K(\mathbf w)\prod_j[(b+i)d\theta_j/(2\pi i)]\)
is the full pulled-back pair top form. Fugacity-only normalization factors can be restored unchanged.

Outside contact bands, (14) is the naive form

$$
\omega_D=F(e^{h_D+i\theta_o})(a+i)\frac{d\theta_o}{2\pi i}
=F(z_o)\frac{dz_o}{2\pi iz_o}.
\tag{15}
$$

For a left band \(o\to j\), put \(\varepsilon=\theta_j-\theta_o+m\gamma\). On its active part, the two-variable block, in core-then-outlier order, is

$$
\begin{pmatrix}
C\operatorname{sgn}\varepsilon+i&
a-C\operatorname{sgn}\varepsilon\\
0&a+i
\end{pmatrix}.
$$

Therefore

$$
\boxed{\frac{\det J}{(b+i)^K}
=\frac{a+i}{b+i}(C\operatorname{sgn}\varepsilon+i).}
\tag{16}
$$

For a right band \(j\to o\), with \(\varepsilon=\theta_o-\theta_j+m\gamma-10\gamma\), the core diagonal stays \(b+i\), and

$$
\boxed{\frac{\det J}{(b+i)^K}
=C\operatorname{sgn}\varepsilon+i.}
\tag{17}
$$

All other diagonal factors cancel against the core measure. These formulas hold almost everywhere; switching boundaries have zero angular measure.

In particular, a left scalar pole is a pole in the moving core variable at \(z_j=z_o/t\). Its complete residue would change every core interaction involving \(j\). Evaluating only the frozen-core outlier factor at \(z_o=t w_j\) would omit those changes. The bounds below retain them directly and do not require taking a residue limit.

## Full-source potential on the active path

Use the zero-regulator triangular potential

$$
V(u)=\int_{-1}^1(1-|s|)\log|W_0(p^{u-s})|\,ds,
\qquad V(x)=B=3\beta\quad(x\in\mathbb R),
\tag{18}
$$

whose exact piecewise expression is derived in [the full-source cap potential](finite-beta-cap-outlier-potential.md). In the central strip,

$$
V(X+iY)-B=-2\pi XY+2\pi|Y|,
\qquad |Y|<\nu.
\tag{19}
$$

For a core angle \(x\gamma\) whose dimensionless height falls from \(x\) to \(x-d\), its logarithmic coordinate and potential gain are

$$
u_c=-x+\frac58d-\frac{i\nu}{2}d,\qquad
V(u_c)-B=\pi\nu d\left(1-x+\frac58d\right).
\tag{20}
$$

On all left active paths below, \(0\le d\le1/2+o(1)\). The expression in (20) increases with \(d\). This is the core gain that must be included.

First consider the left scalar band. At its center,

$$
\theta_o=(x+2)\gamma,\qquad
V(u_o)-B=-\frac{\pi\nu}{8}(11x-1),\qquad
0\le d\le\frac{5x-3}{4}-\frac\eta2.
\tag{21}
$$

Replacing the last upper endpoint by \((5x-3)/4\) only increases the core gain. Adding (20) and (21) gives the exact upper bound

$$
\boxed{
[V(u_c)-B]+[V(u_o)-B]
\le-\frac{35\pi\nu}{128}(x+1)^2
\le-\frac{7\pi\nu}{10}.}
\tag{22}
$$

Thus the radial core displacement does not overcome the cap loss.

For a right scalar band write \(q=-x_j>3/5\), and let
\(e=u_o^{\rm height}/\beta+q\), where \(u_o^{\rm height}\) denotes the real logarithmic height, not the coordinate \(\log z_o/L\). At the center, the full correction path has

$$
\frac\eta2\le e\le\frac{5q-3}{4},\qquad
\frac{\log z_o}{L}
=q+\frac34-\frac58e+i\nu\left(1+\frac e2\right),
\tag{23}
$$

with a harmless choice of logarithmic period. The first chiral-row formula gives

$$
\boxed{
V(\log z_o/L)-B
=\pi\nu\left(\frac12-2q+\frac e2\right)
\le-\frac{\pi\nu}{8}(11q-1)
\le-\frac{7\pi\nu}{10}.}
\tag{24}
$$

The core remains unchanged in this case.

For a left \(v\) band, set \(\eta=0\) temporarily. The center and maximal displacement satisfy

$$
\theta_o=(x+3)\gamma,\qquad
V(u_o)-B=-\frac{\pi\nu}{8}(11x+10),\qquad
0\le d\le\frac{5x-4}{4},\qquad \frac45\le x\le1.
$$

Adding the maximal gain from (20) gives

$$
[V(u_c)-B]+[V(u_o)-B]
\le-\frac{\pi\nu}{128}(35x^2+88x+208)
\le-\frac{47\pi\nu}{20}.
\tag{25}
$$

For a right \(v\) band, write \(q=-x_j\), and parameterize the outlier height by \(h_o/\beta=-q+1/2+e\). At zero regulator,

$$
0\le e\le\frac{5q-4}{4},\qquad
\frac{\log z_o}{L}
=q+\frac{13}{16}-\frac58e+
i\nu\left(\frac74+\frac e2\right).
$$

The same first-row expression gives

$$
V(\log z_o/L)-B
=\pi\nu\left(-2q-\frac34+\frac e2\right)
\le-\frac{\pi\nu}{8}(11q+10)
\le-\frac{47\pi\nu}{20}.
\tag{26}
$$

The finite regulator changes the \(v\)-band thresholds and displacement endpoints by \(O(\eta)\). The zero-regulator potential is continuous and piecewise polynomial on the compact paths in question, so (25)--(26) retain an \(O(\eta)\) error. Moving across any contact band changes the center values and path endpoints by \(O(C^{-1})\). The potential errors in (22)--(26) are therefore uniformly \(O(\eta+C^{-1})\).

In particular, every active scalar or regular contact has normalized continuum action at most

$$
-g_*+O(N^{-2}+C^{-1}),\qquad
g_*=\frac{7\pi\nu}{10}>0.
\tag{27}
$$

## Finite-rank comparison

Separate the pair belonging to the unique active edge. Every interaction of either moving point with any other core point has angular distance at least \(c/K\) from all relevant gamma zero and pole phases. Indeed, at a contact center all these phases are integer multiples of \(\gamma\), while distinct core residues modulo \(\gamma\) differ by at least \(\gamma/K\); the band width is \(O(C^{-1})=o(K^{-1})\). Core-to-core interactions involving the moved core have the same fixed angular separation throughout its radial displacement.

The cumulative discrepancy of the empirical core (2) from the triangular density is \(O(K^{-1})\), also after omitting one point. On the fixed compact ratio range, factor out the finitely many nearby full-kernel zero and pole factors. Truncate their logarithms at distance \(c/K\); integration by parts against the discrepancy costs \(O(\log K)\). The remaining logarithmic modulus is uniformly smooth. This proves the required comparison for each spectator product, uniformly along the whole correction path.

For example, in a left band the full ratio has the exact factorization

$$
\frac{\mathcal W_{K+1}(\mathbf z)}{\mathcal W_K(\mathbf w)}
=W_\delta(z_j/z_o)
\prod_{k\ne j}
\frac{W_\delta(z_j/w_k)W_\delta(z_o/w_k)}
{W_\delta(w_j/w_k)}.
\tag{28}
$$

Together with \(\log|F(1)|=KB+O(\log K)\), the comparison gives

$$
\frac1{|F(1)|}
\left|
\prod_{k\ne j}
\frac{W_\delta(z_j/w_k)W_\delta(z_o/w_k)}
{W_\delta(w_j/w_k)}
\right|
\le K^A
\exp\left\{
K\big[V(\log z_j/L)+V(\log z_o/L)-2B\big]
+O(K\delta|\log\delta|)
\right\}.
\tag{29}
$$

Here and below \(A\) is a fixed constant that can increase between estimates. For a right band the analogous bound has only \(V(\log z_o/L)-B\), since the core does not move. The regulator comparison is uniform: translating each locally integrable logarithmic singularity by \(O(\delta)\) changes its triangular convolution by \(O(\delta|\log\delta|)\). Because \(K\le N\), its exponent in (29) is \(O(N^{-1}\log N)\).

Thus, for every fixed \(0<g<g_*\) and all sufficiently large \(N\), the spectator part of each active band is at most

$$
K^A e^{-gK}|F(1)|.
\tag{30}
$$

The active scalar pair must still be integrated, rather than replaced by its worst pointwise clearance. Write \(Q=C|\varepsilon|\). In either orientation its pole denominator is

$$
1-\exp\left(Q-\frac\delta2\pm iQ/C\right).
\tag{31}
$$

The other factors in this pair are uniformly bounded after this one simple pole is removed. No other pair divisor enters this compact radial segment. There is a constant independent of \(K,N\) such that

$$
\int_0^{2\beta}
\frac{dQ}
{\left|1-\exp\left(Q-\frac\delta2\pm iQ/C\right)\right|}
\le C_1\left[1+\log\frac C\delta\right].
\tag{32}
$$

To see this, near \(Q=\delta/2\) the denominator is comparable to
\(\sqrt{(Q-\delta/2)^2+(Q/C)^2}\); away from that point it has a uniform lower bound proportional to the radial distance. Equation (32) is the elementary integral of this simple-pole profile. It is \(O(\log N)\) at the present scales.

The factor \(C+1\) in the exact Jacobians (16)--(17) cancels the \(C^{-1}\) in \(d\theta_o=dQ/C\). In a \(v\) band the active pair stays a fixed distance from its pole: the original directed radial difference is at most \(3\beta/4<\beta-\delta/2\). Its corresponding integral is \(O(1)\).

There are at most \(4K\) active bands. Combining (27)--(32), and choosing the intermediate gap in (30) strictly between \(g\) and \(g_*\) if needed, gives

$$
\boxed{
\int_{\mathcal B_N}|\omega_{\rm phys}|
\le N^A e^{-gK}|F(1)|,
\qquad 0<g<\frac{7\pi\nu}{10},}
\tag{33}
$$

where \(\mathcal B_N\) is the union of active angular bands. Absolute value here means the variation of the complex one-form (14) on the frozen-angle fiber.

The naive cap form on the same bands obeys the same estimate. Its potential has the corresponding strict gap, and its active pair is at polynomial clearance. For the scalar pair, (13) gives \(|D_2-\delta|\ge c/K\) at the center and throughout the \(O(C^{-1})\) band. The other pair factors have the separation already used above. Consequently

$$
\boxed{
\left|
\int_\gamma^{9\gamma}\omega_{\rm phys}
-\int_D F(z)\frac{dz}{2\pi iz}
\right|
\le N^A e^{-gK}|F(1)|.}
\tag{34}
$$

This is a finite-\(N\) estimate for the actual coupled cycle with the complete kernel (1). It uses neither an interchange of a singular residue limit nor a claim that contact volume controls contact mass. The shrinking strip alone would not suffice; the decisive input is the full-source action gap, including the moved core.

The same estimate is uniform when every core angle is perturbed by \(O(N^{-4})\) within its strip segment and its uncorrected height remains \(h_J(\theta_j)\). The separation and threshold margins are \(c/K\), so these perturbations preserve them. The empirical discrepancy remains \(O(K^{-1})\), and the compact potential bounds change by \(O(N^{-4})\). In that statement the baseline \(\mathcal W_K\) and \(F(1)\) are evaluated at the perturbed core.

## Scope

For \(K\ge c_0N\), the right side of (34) is exponentially smaller than the \(K^{-1/2}|F(1)|\) endpoint scale. Thus physical one-cap contact corrections do not alter the leading signed cap asymptotic whenever the naive interior cap has been estimated with the same frozen core. The complete projected fiber statement is developed in [the full cap resummation](finite-beta-full-cap-resummation.md).

This result does not replace the full coupled cycle by a product cycle for arbitrary configurations. The isolation and the action gap use the explicit midpoint triangular core and a single cap variable. Several cap variables can form different directed components and interact with one another, and a signed integral over the remaining core variables is still required for an index or pressure theorem.
