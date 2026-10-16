# Compact core in a far-wall chamber

Date: 2026-10-17. This note bounds the actual compact one-outlier contribution when its whole core stays strictly beyond the chiral wall. The local heavy branch has pure Chern–Simons level \(N-3\). A bounded-strip product completion, performed before trace projection, has exact zero terms when zero or one coordinate is released. Finite Gauss quadrature controls the remaining sparse terms with their full modular insertion; direct Gaussian estimates control the dense terms and the large Fourier frequency. The later sections extend the same construction to every conditional heavy cell with a fixed wall margin and a sufficiently small external fraction, including the asymmetric cubes produced by the global clump decomposition. These are local compact upper bounds, including every completion boundary.

This construction uses the heavy branch throughout its own chamber. It does not identify that completion with the continued hyperbolic wall integral. It also does not remove the annular region between different compact cutoffs or supply a global contour partition.

## Parameter and domain

Put
\[
\tau=b(-1/\sqrt3+i),\qquad b=\frac{\beta}{2\pi},\qquad
\theta=\frac\pi6,\qquad \sigma=e^{-i\theta},
\]
\[
n=N-1,\qquad K=N-3,\qquad t=\frac13+s,\qquad
c=-\frac tn,\qquad d=\frac{Nt}{n},\qquad r=d-\frac13.
\tag{1}
\]
The outlier \(t\) is marked and real. Write the other coordinates as
\[
u_j=c-i\tau x_j,\qquad \sum_jx_j=0.
\tag{2}
\]
Choose fixed constants
\[
0<\delta<\delta'<\rho<\frac1{12},\qquad
s\in[\rho,1/6-\rho],\qquad
R=\frac\delta{|\tau|}=\frac{\pi\sqrt3\,\delta}{\beta}.
\tag{3}
\]
The actual compact core is \(x_j=\sigma v_j\), \(|v_j|\le R\), \(\sum_jv_j=0\). Since \(-i\tau\sigma=|\tau|\), this is exactly the real physical core \(|u_j-c|\le\delta\).

Let \(L(u)=\operatorname{Re}u+\operatorname{Im}u/\sqrt3\). Then
\[
L(-i\tau x)=\frac{4b}{3}\operatorname{Re}x.
\tag{4}
\]
Thus the larger strip
\[
|\operatorname{Re}x|\le A',\qquad
A'=\frac{3\pi\delta'}{2\beta},
\tag{5}
\]
stays in the same heavy branch. For \(n\ge1/\rho\), one has
\[
\rho\le r\le\frac16-\frac\rho2.
\tag{6}
\]
The relevant reduced chiral brackets on this strip have margins bounded below by
\[
\gamma:=\min\left\{\frac13-2\delta',\ r-\delta',\quad
\frac13-r-\delta'\right\}\ge\rho-\delta'>0.
\tag{7}
\]
The first margin is for core–core pairs; the other two are for the external–core heavy factors. This is the required relation between wall distance and compact width. An arbitrarily small positive gap between the wall and the compact endpoint is insufficient for a uniform estimate.

## Exact scalar

The polynomial difference between the two chiral branches is [wall-action.md, equation (6)](wall-action.md):
\[
\delta E(d_j)=-\frac{3\pi i}{\tau^2}(d_j-1/3)^2
-\frac{2\pi i}{\tau}(d_j-1/3)+\frac{\pi i}{6}.
\tag{8}
\]
Here \(d_j=t-u_j=d+i\tau x_j\). Summing (8), using \(\sum_jx_j=0\), and adding the central-branch quadratic gives
\[
-\pi iK\sum_jx_j^2
+\frac{\pi i}{\tau^2}A_f
-\frac{2\pi inr}{\tau}+\frac{n\pi i}{6},
\qquad
A_f=\frac{N^2t^2}{n}-3nr^2.
\tag{9}
\]
The exact external hyperbolic vector is
\[
\prod_j4\sinh^2\!\left(\frac{\pi i(t-u_j)}\tau\right)
=e^{2\pi iNt/\tau}\prod_j(1-\eta z_j)^2,
\qquad z_j=e^{2\pi x_j},\quad \eta=e^{-2\pi id/\tau}.
\tag{10}
\]
Its omitted factor \(e^{-2\pi\sum_jx_j}\) is one on the trace plane. Since \(Nt-nr=n/3\), the total scalar after retaining the polynomial in (10) is exactly
\[
\boxed{
E_f=\frac{\pi i}{\tau^2}A_f+\frac{2\pi in}{3\tau}
+\frac{n\pi i}{6},\qquad
\operatorname{Re}E_f
=-\frac{3\sqrt3\pi^3}{2\beta^2}A_f+\frac{\pi^2n}{\beta}.
}
\tag{11}
\]
No duality contact or mass-dependent magnetic scalar occurs in this branch.

Explicitly,
\[
A_f=\frac{-2N^2s^2+\frac{2N(N-3)}3s+\frac{N^2-3}{9}}{N-1}.
\tag{12}
\]
This is concave in \(s\). Its endpoint values show that, for \(N\ge6\) and \(0\le s\le1/6\),
\[
A_f\ge\frac N9,\qquad
\operatorname{Re}E_f\le
-\frac{\pi^3N}{2\sqrt3\,\beta^2}+\frac{\pi^2(N-1)}\beta.
\tag{13}
\]
The same scalar is retained in every completion term below. Releasing a core coordinate does not change the polynomial branch or introduce a new core-center saddle.

## Exact insertion

After division by the common all-clumped scalar of [clump-contour.md](clump-contour.md), the compact conditional density is
\[
e^{E_f}\,e^{-\pi iK\sum_jx_j^2}D_n(x)^2 F_{N,t}(x),
\qquad
F_{N,t}=\prod_j(1-\eta z_j)^2
\exp\left[A_N(z)+\sum_jx_jB_j(z)\right].
\tag{14}
\]
This is the exact modular factorization in the cell (7). The periodic scalar and the permutation-equivariant periodic vector have the one-body-plus-pair Fourier form in [contour-tail.md, equations (15)–(19)](contour-tail.md). The diagonal constant is retained in \(A_N\). Choose their canonical holomorphic extension off the trace plane before applying Fourier inversion; no trace identity is imposed on an individual untraced minor.

The exact modular products and their differentiated logarithms have a weighted norm
\[
\epsilon_\beta\le C\beta^{-P}
\exp\left[-\frac{c_0(\rho-\delta')}{\beta}\right],
\qquad 0<c_0<3\pi^2,
\tag{15}
\]
where \(C,P\) depend on the fixed margins and the finite derivative order used in the normal form, but not on \(N,s\). To see the exponential margin directly, put \(H=3\pi^2/\beta\). Core pair coefficients start at \(e^{-Hm/3}\), while the strip weight costs \(e^{2H\delta'm}\). The external heavy coefficients have slow factors \(e^{-Hrm}\) and \(e^{-H(1/3-r)m}\), with one-letter weight \(e^{H\delta'm}\). Equation (7) leaves the stated margin in every series. Factors polynomial in \(m,\beta^{-1}\) and fixed annulus enlargements are absorbed by taking \(c_0<3\pi^2\).

The external vector is especially harmless: on (5),
\[
|\eta z_j|\le e^{-H(d-\delta')},\qquad
\left|\prod_j(1-\eta z_j)^2\right|
\le\exp\left[2n e^{-H(d-\delta')}\right].
\tag{16}
\]
It can be retained as an exact periodic test. Its large scalar has already been included in (11).

The direct electric bound on a bounded real strip is
\[
|F_{N,t}(x)|\le
\exp\left[CN^2\epsilon_\beta+
CN\epsilon_\beta\sum_j|x_j|\right].
\tag{17}
\]
For sparse completed minors a stronger bound is obtained after the periodic normal form and finite quadrature. That distinction is essential: (17) alone would cost \(e^{CN^2\epsilon_\beta}\) even in a sparse term.

## Product contour and trace projection

Set \(A=R\cos\theta\), \(B=R\sin\theta\), and let
\[
\mathcal S_R=\sigma[-R,R].
\]
Complete this segment with the vertical tails
\[
X_\varepsilon(v)=\varepsilon[A-i(B+v)],
\qquad v\ge0,\quad \varepsilon=\pm1.
\tag{18}
\]
The left tail is oriented toward the segment and the right tail away from it. Denote the full contour by \(\mathcal C_R\), and its oriented exterior by \(\mathcal E_R=\mathcal C_R-\mathcal S_R\). All contours stay in (5). There are no remaining chiral divisors in this strip, because the branch margins (7) hold for arbitrary imaginary coordinates.

For \(L=\sigma^{-1}\ell\), define
\[
Z_R(\ell)=\frac1{n!}\int_{\mathcal S_R^n}
e^{-\pi iK\sum_jx_j^2-\pi iL\sum_jx_j}
D_n(x)^2F_{N,t}(x)\,d^nx.
\tag{19}
\]
The induced-measure compact trace core is exactly
\[
J_R=\frac{\sqrt n}{2\sigma}\int_{\mathbb R}Z_R(\ell)\,d\ell.
\tag{20}
\]
One may start with an Abel regulator. The large-frequency estimate below justifies absolute Fourier integration at sufficiently large \(N\).

Fix a sufficiently small constant \(q>0\), and let \(\Lambda=q nR\). For \(|\ell|\le\Lambda\), the exact chain identity gives
\[
Z_R(\ell)=\sum_{j=0}^{n}\frac{(-1)^j}{j!(n-j)!}
\int_{\mathcal E_R^j\times\mathcal C_R^{n-j}}
e^{-\pi iK\sum x^2-\pi iL\sum x}D_n^2F_{N,t}\,d^nx.
\tag{21}
\]
All these integrals converge absolutely. On a tail the Gaussian modulus is \(e^{-2\pi K A(B+v)}\), and the FI modulus is at most \(e^{\pi|\ell|\cos\theta v}\), with no cost at \(v=0\). A small \(q\) and then a small \(\epsilon_\beta\) leave a strict negative tail slope. This proves the chain identity for the actual full insertion on bounded-strip contours; no continuation of its Fourier series to an unbounded real ray is used.

## Vanishing and sparse bound

Freeze \(j\) external coordinates in (21), and put \(m=n-j\). The internal integral has pure level \(K\), a periodic external cross Vandermonde, and the periodic-plus-linear modular insertion. The bounded-strip normal form of [overfilled-core.md](overfilled-core.md) applies. In particular,
\[
\boxed{\text{The terms }j=0\text{ and }j=1\text{ in (21) vanish exactly.}}
\tag{22}
\]
Indeed, their ranks are \(K+2\) and \(K+1\). The normal form converts the full source into a holomorphic periodic test, including its inverse Jacobian and Vandermonde ratio, and the finite quadrature has no subsets with more than \(K\) elements.

For \(2\le j\le\kappa N\), with a fixed sufficiently small \(\kappa>0\), the internal rank is \(m=K-(j-2)\). Complete the FI square with
\[
s_L=-\frac{L}{2K}.
\]
The exact Gaussian scalar has modulus
\[
\left|e^{\pi imL^2/(4K)}\right|
=\exp\left[-\frac{\pi m}{4K}\sin(2\theta)\ell^2\right].
\tag{23}
\]
Choose \(q\) so that \(|\operatorname{Re}s_L|\le A/4\). The original product contour can be deformed to the translated half-width contour \(s_L+\mathcal C_{R/2}\); both lie in (5), with Gaussian-decaying ends throughout the deformation. Thus the shifted finite quadrature is an identity for this specified completion.

There are \(j-2\) omitted quadrature roots and \(j+1\) external sources, counting the marked physical outlier. The hole estimate gives a node field \(O((j+1)\epsilon_\beta)\), an inverse displacement \(O((j+1)\epsilon_\beta/N)\), and a combined periodic scalar, Vandermonde-ratio, and Jacobian cost \(e^{CN(j+1)\epsilon_\beta}\). Any common source term created by the FI translation is retained: its bound \(e^{C(j+1)\epsilon_\beta|\ell|}\) is absorbed by a fraction of (23). It is not discarded by a trace constraint on the minor.

At every displaced quadrature node the cross Vandermonde satisfies the direct estimate
\[
\prod_{i=1}^{m}\prod_{e=1}^{j}
|4\sinh^2\pi(x_i-X_e)|
\le e^{CNj(1+R)}.
\tag{24}
\]
Only real parts enter this bound; the unbounded imaginary tail coordinate does not enlarge it. Terms linear in the external coordinates occur in the periodic test and cost at most
\[
\exp\left[CN(j+1)(1+R)\epsilon_\beta
+C(j+1)\epsilon_\beta\sum_e v_e\right].
\tag{25}
\]
For the second term in (25), the coefficient of each external linear coordinate is a one-body term plus a pair kernel contracted with the internal power sums. At the displaced subset these sums are \(O(j+1)\), including the exponentially small aliases, so that coefficient is \(O((j+1)\epsilon_\beta)\). This is a bound on the sum of the external tail lengths; replacing it by \(N(j+1)\epsilon_\beta\max_ev_e\) would not give a uniform slope bound for growing \(j\). The weighted coefficient norm (15) contains all strip radii, so the constants in (24)–(25) do not conceal an \(e^{CR}\) factor multiplying \(N(j+1)\).

The unnormalized finite quadrature has total variation one. Combining it with (23)–(25), the external Gaussians and Vandermonde, and the exact factorial \(1/j!\), bounds a sparse term after all tail and low-frequency integrations by
\[
\boxed{
C\exp\left[-cNjR^2+CN(j+1)(1+R)
+CN(j+1)(1+R)\epsilon_\beta\right].
}
\tag{26}
\]
Here and below the harmless overall \(\sqrt n\) from (20) is removed by considering \(J_R/\sqrt n\). To obtain (26), first absorb (25) into the tail slope \(cNR\sum_ev_e\); this is uniform for \(j\le\kappa N\). Then integrate the remaining slopes and the Gaussian in \(\ell\). The factors \((C/(NR))^j/j!\) can be discarded. The original FI factors at the external endpoints have unit modulus, so no additional \(NjR^2\) cost appears.

For sufficiently large \(R\), summing (26) over \(j\ge2\), \(j\le\kappa N\), gives \(Ce^{-cNR^2}\). The first nonzero term has two released coordinates, although the weakened final bound does not need the resulting factor of two in its exponent.

## Dense term and large frequency

For \(j\ge\kappa N\), use (17) directly. Define \(g_R(\sigma v)=v^2\) on the compact segment and \(g_R(X_\varepsilon(v))=R^2+Rv\) on a tail. The pure Gaussian, FI slope margin, and elementary Vandermonde bound give
\[
\left|e^{-\pi iK\sum x^2-\pi iL\sum x}D_n^2F_{N,t}\right|
\le\exp\left[CN^2(1+\epsilon_\beta)-cN\sum_i g_R(x_i)\right].
\tag{27}
\]
Keep part of each Gaussian for integration. Since every external coordinate has \(g_R\ge R^2\), the sum of all dense terms, with the finite FI window and Weyl coefficients, is at most \(e^{-cN^2R^2}\) for large \(R\). This is the dense stopping estimate for the exact product expansion.

For \(|\ell|\ge\Lambda\), shift each finite interval in the \(v\)-plane by \(-i\eta_0\operatorname{sgn}\ell\), where \(\eta_0>0\) is fixed. Retain both endpoint curtains. These finite rectangles lie in (5) for sufficiently small \(\beta\). With \(h\) curtains, the FI modulus is exactly
\[
\exp\left[-\pi|\ell|\left(\eta_0(n-h)+\sum_{e=1}^{h}w_e\right)\right],
\qquad 0\le w_e\le\eta_0.
\tag{28}
\]
The Gaussian and (17) give the same estimate as [wall-boundary.md, equations (11)–(18)](wall-boundary.md), now without any hyperbolic gamma factor. Summing all \(3^n\) terms and integrating the frequency gives
\[
\frac1{\sqrt n}\left|
\frac{\sqrt n}{2\sigma}\int_{|\ell|\ge\Lambda}Z_R(\ell)\,d\ell
\right|
\le
e^{CN^2(1+\epsilon_\beta)-cN^2R}
+e^{CN^2(1+\epsilon_\beta)-cN^2R^2}.
\tag{29}
\]
The same estimate holds with absolute values inside the Fourier integral. In particular, no large-frequency part is silently replaced by a completed Gaussian integral.

Together, (22), (26), (27), and (29) prove that, for every fixed sufficiently small \(\beta\) and then sufficiently large \(N\), uniformly on (3),
\[
\boxed{\frac{|J_R|}{\sqrt n}\le C_{\beta,\rho,\delta,\delta'}e^{-cNR^2}.}
\tag{30}
\]
For example, the rank threshold may include \(N\ge C R\) to make the first term of (29) no larger than the right side of (30). No joint limit \(\beta=\beta(N)\) is asserted.

## Physical comparison and limitation

The induced trace measure decomposes as in [wall-scalar.md](wall-scalar.md). One marked-outlier density in the normalized central \(J_N\) convention is
\[
\frac{i}{\tau\sqrt{Nn}}e^{E_f}J_R\,dt.
\tag{31}
\]
Summing its \(N\) labels and dividing by the central pure-sector modulus \(\sqrt N\) leaves \(|\tau|^{-1}|e^{E_f}J_R|/\sqrt n\). Consequently (13) and (30) give
\[
\boxed{
\frac{|\text{summed compact one-outlier density}|}
{|\text{central pure sector}|}
\le\frac{\pi\sqrt3}{\beta}
C_{\beta,\rho,\delta,\delta'}
\exp\left[-\frac{\pi^3N}{2\sqrt3\,\beta^2}
+\frac{\pi^2(N-1)}\beta-cNR^2\right].
}
\tag{32}
\]
In particular it is \(O_\beta(e^{-c'N/\beta^2})\) at each fixed sufficiently small \(\beta\). Replacing the central pure reference by its known analytic finite-\(\tau\) sector changes only a bounded factor. This remains a comparison with that analytic sector, not an assertion that the full index has a lower bound.

The conclusion controls the specified actual compact one-outlier chart, with its exact finite-\(\tau\) insertion and every completion term. Its chamber restriction is substantive. Even a near-wall theorem valid for \(a_{\rm phys}<(1-\eta)A\), together with this theorem requiring \(r>\delta'\), does not automatically cover a common fixed compact region. Choosing a smaller far-wall cutoff can extend its mass range, but the annulus between cutoffs is another part of the original integral. A global decomposition must retain and bound that annulus, usually as additional escaped-coordinate sectors. Neither its omission nor an identification with a different hyperbolic completion is part of this result.

## General heavy cell

Here the external particles can lie on either side of the core and in both the near and far chambers. Every core-dependent chiral argument is treated by its separated heavy expansion. No hyperbolic chiral factor remains.

Use the physical setup of [chamber-action.md, equations (1)–(7)](chamber-action.md): there are \(h_0\) real external coordinates \(t_e\in[-1/2,1/2]\), a trace-fixed core center
\[
c=-\frac1n\sum_{e=1}^{h_0}t_e,\qquad
n=N-h_0,\qquad d_e=t_e-c,
\]
\[
f=\#\{e:|d_e|>1/3\},\qquad K=N-3f.
\tag{33}
\]
Fix constants
\[
0<\kappa_0\le\frac1{20},\qquad h_0\le\kappa_0N,\qquad
\bigl||d_e|-1/3\bigr|\ge\gamma_0>0,
\]
\[
0<\delta<\delta'<\min(\gamma_0/2,1/18),\qquad
R=\frac{\delta}{|\tau|}.
\tag{34}
\]
The compact core is again the exact real region
\[
u_a=c-i\tau x_a,\qquad
x_a=\sigma v_a,\quad |v_a|\le R,\quad \sum_av_a=0.
\tag{35}
\]
One has \(|d_e|\le1/[2(1-\kappa_0)]\le5/9\). A sufficient enlarged-strip margin for all modular series is therefore
\[
\gamma_*=
\min\left\{\gamma_0-\delta',\frac19-\delta',
\frac13-2\delta'\right\}>0.
\tag{36}
\]
This also permits finite horizontal rectangles and the normal-form perturbation. As before, the norm per one-body or pair source satisfies
\[
\epsilon_\beta\le C\beta^{-P}e^{-c_0\gamma_*/\beta},
\qquad 0<c_0<3\pi^2.
\tag{37}
\]
Its constants are independent of \(h_0,N\) and of the allowed external coordinates. In the estimates below define \(\epsilon_{\rm eff}=(1+\beta^{-1})\epsilon_\beta\), which has the same form after increasing \(P\). This includes the bounded physical external coordinates \(i d_e/\tau=O(\beta^{-1})\) in the periodic exponent.

Separate the exact scalar of [chamber-action.md, equation (6)](chamber-action.md) and all external–external factors. Let
\[
\mathcal J_{R;n,K}(t)=
\frac1{n!}\int_{\mathcal S_R^n\cap H_n}
e^{-\pi iK\sum_ax_a^2}D_n(x)^2
\mathcal V_{\rm phys}(x;t)
e^{A(x;t)+\sum_ax_aB_a(x;t)}\,d_{H_n}x,
\tag{38}
\]
where the exact periodic physical cross vector is
\[
\mathcal V_{\rm phys}(x;t)
=\prod_{a=1}^n\prod_{e=1}^{h_0}
4\sinh^2\pi(x_a-\Xi_e),\qquad
\Xi_e=\frac{i d_e}{\tau}.
\tag{39}
\]
Squaring removes the sign from reversing a pair. No core–external vector scalar is extracted in (38), unlike the convenient one-outlier convention in (10)–(11). On the enlarged strip,
\[
|\mathcal V_{\rm phys}|
\le \exp[CNh_0(1+\beta^{-1})].
\tag{40}
\]
This elementary estimate also applies after the normal form at every shifted quadrature node and includes possible vector zeros.

For each fixed sufficiently small \(\beta>0\), all sufficiently large \(N\), and all parameters in (33)–(34), the actual compact integral obeys
\[
\boxed{
\frac{|\mathcal J_{R;n,K}(t)|}{\sqrt n}
\le C
\exp\left[
\frac{CN(h_0+1)}{\beta}
+CN(h_0+1)\epsilon_{\rm eff}
\right].
}
\tag{41}
\]
The constants depend only on the fixed chamber and width parameters. In particular, no factor \(e^{CN^2\epsilon_\beta}\) remains in this signed compact estimate.

To prove (41), use the exact Fourier representation and product expansion (19)–(21), now with the \(n,K\) of (33). Choose the low-frequency window \(|\ell|\le qnR\); since \(K\ge(1-3\kappa_0)N\), the same fixed small \(q\) leaves a uniform electric tail margin and puts the FI center within one quarter of the contour width.

For a term with \(j\) released core coordinates, let
\[
H=h_0+j,\qquad m=N-H,\qquad
d_{\rm hole}=K-m=H-3f.
\tag{42}
\]
If \(d_{\rm hole}<0\), the complete internal semilinear functional is zero. Otherwise its nonnegative hole count is at most \(H\), and there are \(H\) external sources. Apply [overfilled-core.md, equations (21), (27)–(32)](overfilled-core.md). Split the proof at a fixed \(\kappa_1\in(3\kappa_0,1/3)\), with sparse terms \(H\le\kappa_1N\). Then \(m,K\asymp N\), the FI Gaussian retains a fixed coefficient, and the normal-form estimates are uniform.

The physical cross vectors cost (40). The released–internal vectors cost only \(e^{CNj(1+R)}\), by (24), and physical–released vectors cost \(e^{C h_0j/\beta}\). The latter is included in (40) with an enlarged constant. The periodic source, inverse Jacobian, and Vandermonde ratio have cost
\[
\exp[CN(H+1)\epsilon_{\rm eff}].
\tag{43}
\]
The only unbounded normal-coordinate source has coefficient
\[
C(H+1)\epsilon_\beta\sum_{e=1}^j v_e.
\tag{44}
\]
Equation (44) follows by contracting the external linear term with the internal root-subset moments before taking its magnitude. It is uniform at growing \(H\), and its slope is absorbed by \(cNR\sum_ev_e\) because \(H\le\kappa_1N\). The bounded original coordinates \(\Xi_e\), \(e\le h_0\), enter (43), not (44).

After integrating the normal variables and the low-frequency Gaussian, a sparse term is thus at most
\[
C\exp\left[
\frac{CNh_0}{\beta}
+CN(h_0+1)\epsilon_{\rm eff}
-cNjR^2+CNj(1+R)+CNj\epsilon_{\rm eff}
\right].
\tag{45}
\]
This expression uses the exact product coefficient \(1/[j!(n-j)!]\): the internal \(1/m!\) is part of the quadrature, and the remaining \(1/j!\) only improves the upper bound. For \(j=0\), retain the term when \(n\le K\); it is zero otherwise. For \(j\ge1\), the negative quadratic cutoff term absorbs the remaining \(j\)-dependent terms once \(R\) is sufficiently large. This sums the entire sparse range without any rank-dependent combinatorial loss.

In the dense range, \(H>\kappa_1N\) implies \(j>(\kappa_1-\kappa_0)N\). Bound the full insertion directly by (17), multiply by (40), and keep the exterior Gaussian. This gives a bound
\[
\exp[CNh_0/\beta-cN^2R^2].
\tag{46}
\]
The finite Fourier rectangle argument likewise gives the high-frequency bound
\[
\exp[CNh_0/\beta]\left[
e^{CN^2(1+\epsilon_\beta)-cN^2R}
+e^{CN^2(1+\epsilon_\beta)-cN^2R^2}
\right].
\tag{47}
\]
All endpoint curtains remain included. Equations (45)–(47) prove (41), with no replacement of a compact trace minor by an untruncated FI completion.

One can retain the zero of the completed main term. With a harmless enlargement of the constants, the stronger schematic form is
\[
\frac{|\mathcal J_{R;n,K}|}{\sqrt n}
\le
\exp\left[\frac{CNh_0}{\beta}
+CN(h_0+1)\epsilon_{\rm eff}\right]
\left[\mathbf1_{\{n\le K\}}+C_\beta e^{-cNR^2}\right].
\tag{48}
\]
The first possible sparse boundary rank is \(j=\max(0,3f-h_0)\). Equation (48) uses only the distinction between zero and positive release count; it does not claim a uniform lower bound or absence of cancellation among the surviving terms.

## Conditional measure and action

For \(h_0\) marked external coordinates, the induced trace measure decomposes as
\[
d_{H_N}\lambda=
\sqrt{\frac Nn}
\left(\frac i\tau\right)^{h_0}
\prod_{e=1}^{h_0}dt_e\,d_{H_n}x.
\tag{49}
\]
The original Weyl normalization contributes \(n!/N!\) when (38) uses \(1/n!\). Summing the \(\binom N{h_0}\) unordered label choices and dividing by the central pure modulus \(\sqrt N\) therefore leaves exactly
\[
\frac{|\tau|^{-h_0}}{h_0!}\,
\frac{|\mathcal J_{R;n,K}|}{\sqrt n},
\tag{50}
\]
beside the separated conditional scalar and exact external–external factors. There is no additional exponential rank normalization.

If every original external particle also satisfies \(|d_e|\ge d_0>0\), the exact scalar estimate and real external-pair estimate of [chamber-action.md, equations (9)–(14)](chamber-action.md) combine with (41). First choose \(\kappa_0\) sufficiently small compared with \(d_0^2\), and then choose \(\beta\) sufficiently small compared with the fixed parameters. For \(h_0\ge1\), the resulting conditional density has the form
\[
\frac{|\tau|^{-h_0}}{h_0!}\,
\exp\left[-\frac{cNh_0d_0^2}{\beta^2}\right],
\tag{51}
\]
up to a fixed constant and a harmless decrease of \(c>0\). The \(O(N(h_0+1)/\beta)\) core cost is absorbed by the \(O(Nh_0d_0^2/\beta^2)\) scalar gap; the \(O(h_0^2/\beta^2)\) external-pair cost is absorbed by the small exceptional fraction.

Equation (51) is an estimate for the stated exact conditional compact region. A global decomposition must produce this region, or a justified finite combination of such regions, while preserving its fixed center, wall margin, and separation \(d_0\). The raw compact bound (41) does not need \(d_0\); the suppression after restoring the physical scalar does. Being outside a chosen grid interval does not by itself imply separation from the conditional core mean. Any light-wall strip and every annular difference between charts remain separate pieces until that global geometric step is supplied.

## Asymmetric compact interval

The actual conditional cubes in [clump-decomposition.md, equations (18)–(19) and (38)](clump-decomposition.md) need not be symmetric about their trace-fixed mean. The preceding theorem extends to their full asymmetric domains without enlarging a signed integration region.

Let
\[
D=[-\delta_-,\delta_+],\qquad
0<\delta_{\min}\le\delta_\pm\le\delta_{\max},\qquad
M=\frac{\delta_{\max}}{\delta_{\min}}<\infty,
\tag{52}
\]
where \(\delta_{\min},\delta_{\max},M\) are fixed independently of \(N,\beta\). Choose an enlarged physical strip \(\delta'>\delta_{\max}\), with
\[
\gamma_*=
\min\left\{\gamma_0-\delta',\frac19-\delta',
\frac13-2\delta'\right\}>0.
\tag{53}
\]
The stronger convenient restrictions on \(\delta'\) in (34) are unnecessary here; (53) is the actual margin used in the proof. Retain \(h_0\le\kappa_0N\), \(f\le h_0\), \(n=N-h_0\), \(K=N-3f\), and assume directly
\[
|d_e|\le\frac59,\qquad
\bigl||d_e|-1/3\bigr|\ge\gamma_0.
\tag{54}
\]
There is no requirement that every translated external representative itself lie in \([-1/2,1/2]\).

At fixed external coordinates and fixed trace branch, the core variables satisfy
\[
u_a=c+q_a,\qquad
\sum_aq_a=0,\qquad q_a\in D.
\tag{55}
\]
Write \(q_a=-i\tau x_a\). Then the exact interval in the Fourier representation is
\[
\mathcal S_D=\sigma[-R_-,R_+],\qquad
R_\pm=\frac{\delta_\pm}{|\tau|},\quad
R_{\min}=\frac{\delta_{\min}}{|\tau|},\quad
R_{\max}=\frac{\delta_{\max}}{|\tau|}.
\tag{56}
\]
The use of fixed bounds \(R_{\min}\le R_\pm\le R_{\max}\), rather than the actual minimum and maximum of each interval, makes the following estimates uniform when the endpoints depend on the external parameters.

Complete \(\mathcal S_D\) by
\[
X_\varepsilon(v)
=\varepsilon\left[R_\varepsilon\cos\theta
-i(R_\varepsilon\sin\theta+v)\right],
\qquad v\ge0,\quad\varepsilon=\pm1.
\tag{57}
\]
Denote the resulting product-contour line by \(\mathcal C_D\), and its exterior by \(\mathcal E_D\). Both endpoints, every tail, and all required finite rectangles lie in the strip (53) at sufficiently small \(\beta\). The exact product identity (21), with \(\mathcal S_R,\mathcal C_R,\mathcal E_R\) replaced by \(\mathcal S_D,\mathcal C_D,\mathcal E_D\), retains the same coefficients. Its trace Fourier representation has the same factor \(\sqrt n/(2\sigma)\).

The two needed endpoint identities remain exact despite the asymmetry:
\[
\begin{aligned}
\operatorname{Re}[-\pi iK X_\varepsilon(v)^2]
&=-\pi K\sin(2\theta)R_\varepsilon^2
-2\pi K\cos\theta R_\varepsilon v,\\
\operatorname{Im}[L X_\varepsilon(v)]
&=-\varepsilon\ell\cos\theta v,
\qquad L=\sigma^{-1}\ell.
\end{aligned}
\tag{58}
\]
In particular, the FI modulus is one at both unequal endpoints. Choose
\[
\Lambda=q nR_{\min},
\tag{59}
\]
with \(q>0\) sufficiently small depending only on the fixed sparse fraction. Since \(K\asymp N\), every tail retains a uniform Gaussian bound
\[
\exp[-cN(R_\varepsilon^2+R_\varepsilon v)]
\tag{60}
\]
throughout \(|\ell|\le\Lambda\), before allowing the already controlled source slope.

The FI center obeys \(|\operatorname{Re}s_L|\le R_{\min}\cos\theta/4\). Homotope \(\mathcal C_D\) to \(s_L+\mathcal C_{R_{\min}/2}\), where the second contour is the symmetric completion of that halfwidth. Relative to \(s_L\), the real part of every right end remains positive by at least \(R_{\min}\cos\theta/2\), and every left end remains negative by that amount. Both original and target contours stay within the original maximum strip width. Gaussian decay therefore kills the caps of this homotopy, while (53) excludes poles. The same exact normal form, shifted quadrature, and overfilled zero apply. No translation of a full-width asymmetric contour outside its chamber is needed.

For a sparse term with \(j\) released coordinates, the released–internal cross vectors cost \(e^{CNj(1+R_{\max})}\). Equations (43)–(44) retain their stated source costs. The coefficient \(C(H+1)\epsilon_\beta\) of each normal coordinate is absorbed by the slope \(cNR_{\min}\), uniformly for \(H\le\kappa_1N\). The analogue of (45) is consequently
\[
C\exp\left[
\frac{CNh_0}{\beta}
+CN(h_0+1)\epsilon_{\rm eff}
-cNjR_{\min}^2
+CNj(1+R_{\max})+CNj\epsilon_{\rm eff}
\right].
\tag{61}
\]
More precisely, the endpoint loss before weakening is \(-cN\sum_eR_{\varepsilon_e}^2\), and the normal integrations supply \(\prod_e C/(NR_{\varepsilon_e})\). Since \(R_{\max}\le M R_{\min}\), the \(j\)-dependent positive terms are absorbed once \(R_{\min}\) is sufficiently large compared with the fixed \(M\). Thus this proof is uniform for every allowed pair of endpoints. The terms for which \(H<3f\) remain identically zero.

The dense estimate also needs only the minimum width. Define \(g_D(\sigma v)=v^2\) on the finite interval, and
\[
g_D(X_\varepsilon(v))=R_\varepsilon^2+R_\varepsilon v.
\]
Then \(|\operatorname{Re}x|\le C\sqrt{g_D(x)}\) and
\[
|x|\le C\left[\sqrt{g_D(x)}+\frac{g_D(x)}{R_{\min}}\right].
\]
These inequalities absorb the direct Vandermonde and semilinear source bounds into the Gaussian exactly as in (27). Each released coordinate has \(g_D\ge R_{\min}^2\). Therefore the dense part is at most
\[
\exp[CNh_0/\beta-cN^2R_{\min}^2].
\tag{62}
\]

For the high-frequency part, the one-variable finite rectangle is now based on \([-R_-,R_+]\). Its chain identity is
\[
[-R_-,R_+]
=[-R_-+\zeta,R_++\zeta]
+[-R_-,-R_-+\zeta]-[R_+,R_++\zeta],
\qquad
\zeta=-i\eta_0\operatorname{sgn}\ell.
\tag{63}
\]
The curtain variables are \(v_e=\varepsilon_eR_{\varepsilon_e}-iw_e\operatorname{sgn}\ell\), \(0\le w_e\le\eta_0\). Their FI factors are exactly the factors in (28). The shifted-interval Gaussian estimate is independent of its endpoints, and a curtain retains the loss \(-cN R_{\varepsilon_e}^2\le-cN R_{\min}^2\). Hence the prescribed \(h\)-curtain bound has the uniform form
\[
\exp\left[\frac{CNh_0}{\beta}
+CN^2(1+\epsilon_{\rm eff})-cNhR_{\min}^2\right]
e^{-\pi\eta_0(n-h)|\ell|}
\left(\min\{\eta_0,(\pi|\ell|)^{-1}\}\right)^h.
\tag{64}
\]
Here \(\epsilon_{\rm eff}\) includes the harmless factor \(1+R_{\max}=O(\beta^{-1})\) in the direct bound on the finite rectangles. It is still exponentially small at the fixed chamber margin.

Integrating (64) over \(|\ell|\ge\Lambda\), using shifted-interval damping for a sparse curtain set and endpoint damping for a dense curtain set, and summing the exact finite expansion gives
\[
\exp[CNh_0/\beta]\left[
e^{CN^2(1+\epsilon_{\rm eff})-cN^2R_{\min}}
+e^{CN^2(1+\epsilon_{\rm eff})-cN^2R_{\min}^2}
\right].
\tag{65}
\]
All curtains at both unequal endpoints are included. This also proves absolute integrability of the compact Fourier transform for sufficiently large rank.

Let \(\mathcal J_{D;n,K}\) denote (38) integrated on the exact domain (55). Equations (61)–(65) prove
\[
\boxed{
\frac{|\mathcal J_{D;n,K}|}{\sqrt n}
\le C\exp\left[
\frac{CN(h_0+1)}{\beta}
+CN(h_0+1)\epsilon_{\rm eff}
\right].
}
\tag{66}
\]
The stronger form (48) also holds with \(R\) replaced by \(R_{\min}\). The constants and the small-\(\beta\) threshold depend on \(\delta_{\min},\delta_{\max},\delta',\gamma_0\) and the sparse fractions, but not on the actual endpoints, allowed external coordinates, or rank. The rank threshold may include \(N\ge C R_{\min}\). The proof uses the actual asymmetric interval throughout; it never estimates its signed integral by the integral on a larger symmetric cube.

## Relative lift and geometric interface

For a fixed external lift \(y_e\) and an SU trace branch \(\ell_0\), the conditional mean is
\[
c=\frac{\ell_0-\sum_ey_e}{n},\qquad d_e=y_e-c.
\tag{67}
\]
Translate all coordinates by the same constant \(\ell_0/N\). The new full lift has zero trace, its core mean is \(c_0=c-\ell_0/N\), and its external coordinates are \(t_e=y_e-\ell_0/N\). Both \(q_a=u_a-c\) and \(d_e=t_e-c_0\) remain unchanged. Consequently the level, the heavy chamber, \(\Xi_e=i d_e/\tau\), and every pair-dependent scalar and insertion are exactly unchanged. This proves that the direct hypothesis (54) is sufficient; the representative restriction used to derive an initial bound on \(|d_e|\) is not an additional analytic requirement.

Changing an individual external lift by an integer is handled together with the corresponding change of \(\ell_0\). On each fixed lift cell this is a translation with unit Jacobian. The actual choice of representatives and all its inequalities remain part of the external domain. No change of lift is performed silently inside a conditional core integral.

The coarea and Weyl factors (49)–(50) are independent of the interval endpoints. Thus (66) carries the same factor \(|\tau|^{-h_0}/h_0!\) after label summation and comparison with the central pure normalization. If the endpoints depend on the fixed external coordinates, this also introduces no Jacobian: the Fourier and contour identities are performed at those fixed parameters and require no derivative with respect to them. Restoring the scalar and exact external interaction therefore yields (51) under the same additional separation \(|d_e|\ge d_0\).

Here \(d_e\) are invariant parameters in the density, while the outer integration variables remain the chosen external lifts \(y_e\). If instead one changes those outer variables to \(d_e=y_e-c(y)\), then \(\det(\partial d/\partial y)=N/n\), so the corresponding measure is \(d^{h_0}y=(n/N)d^{h_0}d\). No such additional coordinate change is used in (50) or (66).

For the wide cubes in [clump-decomposition.md, equation (19)](clump-decomposition.md), take \(\delta_{\min}=\delta_2/2\), \(\delta_{\max}=2\delta_2\), so \(M=4\). For its refined narrow cubes, (37)–(38) give \(\delta_{\min}=3\delta_1/4\), \(\delta_{\max}=5\delta_1/4\), so \(M=5/3\). These are the exact full cubes produced by that decomposition. Whenever their external parameters satisfy (53)–(54), the present theorem supplies their compact heavy-cell estimate. Parameters for which a light wall enters the enlarged core strip still require the separate chiral analysis.
