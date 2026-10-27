# Full physical finite contact network

Date: 2026-10-27. Batch 61, baseline e96fd06. The exploration entry was reread in full. This note gives a constructive finite-chart formulation of the corrected full-source support problem. It separates the complete kernel into a fixed Cauchy interaction matrix and an analytic remainder, reconstructs a single positive counting measure from spectral jumps, and supplies an explicit positive cubic contact solution for local matching. The accompanying [global matching equation](full-physical-global-matching-61.md) fixes the analytic remainder through exact outer-boundary Cauchy data and physical seam conditions.

The result is a closed nonlinear contour problem, not a solved physical saddle. Its finite number of branches does not turn the complete bath into finitely many constants: the spectral coefficients are holomorphic functions determined by the full boundary matching. No nominal action or signed-pressure claim is made.

## One logarithmic chart

Let \(a=\log p\) on a fixed branch, and choose a simply connected chart \(D\) such that
\[
(D-D)\cap\{na+2\pi im:(n,m)\in\mathbb Z^2\}
=\{0\}.
\tag{1}
\]
For boundary-touching charts, the corresponding nonzero lattice points may occur on the boundary but not in the interior. Choose finitely many distinct integer lift labels \(k_1,\ldots,k_r\). The actual physical support is assembled from
\[
C_j=\{\exp(s+k_ja):s\in\gamma_j\},\qquad
\gamma_j\subset\overline D,
\qquad
\mu=\sum_{j=1}^r(\exp(\,\cdot+k_ja))_*\mu_j.
\tag{2}
\]
Each \(\mu_j\) is a positive measure on the actual arcs assigned to that lift. It may have several connected components; it is not an independently selectable translated copy of the whole measure. The physical pair-divisor copies remain those of this single reconstructed \(\mu\).

Assume that all lift pairs in the chosen chart satisfy the complete chiral annulus guard
\[
X<
\left|\exp(s-t+(k_j-k_l)a)\right|
<X^{-1},
\qquad s,t\in D.
\tag{3}
\]
The full \(g_m\) source is then normally convergent there. Condition (1) means that the only retained vector singularity of a given lift-pair kernel in the interior of \(D\times D\) is at \(s=t\).

Artificial endpoints at chart seams will be matched, not treated as physical soft endpoints. A chart satisfying (1) need not contain an entire physical cut in one lift.

## Exact full-source Cauchy extraction

Use the complete force from the [physical kernel](full-physical-one-cut-equation-58.md),
\[
K(z)=\frac{z+1}{z-1}
+\sum_{n\ge1}
\frac{p^n(z^{-1}-z)}
{(1-p^nz)(1-p^n/z)}
+\sum_{m\ge1}g_m(z^m-z^{-m}).
\tag{4}
\]
At a Haar coincidence the logarithmic residue is \(2\). At a distinct \(p\)-lift coincidence it is \(1\). Therefore define
\[
M_{jl}=1+\delta_{jl},\qquad
H_{jl}(s,t)=
K\!\left(e^{s-t+(k_j-k_l)a}\right)
-\frac{M_{jl}}{s-t}.
\tag{5}
\]
The apparent diagonal singularity of \(H_{jl}\) is removable. Under (1)–(3), this is an analytic kernel on the open chart product. It retains every physical source mode and every vector factor.

For the positive measures in (2), put
\[
R_j(s)=\int_{\gamma_j}\frac{d\mu_j(t)}{s-t},
\qquad
A_j[\mu](s)=\sum_l\int_{\gamma_l}H_{jl}(s,t)\,d\mu_l(t).
\tag{6}
\]
The complete physical probe forces are exactly
\[
\boxed{\quad
F_j(s):=F_\mu(e^{s+k_ja})
=2R_j(s)+\sum_{l\ne j}R_l(s)+A_j[\mu](s).
\quad}
\tag{7}
\]
On an occupied arc, the self term uses its Haar boundary average. No singular residue has been discarded, and no auxiliary sheet label occurs in (7).

The matrix is
\[
M=I+\mathbf1\mathbf1^{\mathsf T},\qquad
M^{-1}=I-\frac{\mathbf1\mathbf1^{\mathsf T}}{r+1}.
\tag{8}
\]
Set
\[
h_j=A_j-\frac1{r+1}\sum_lA_l,\qquad
q_j=R_j+h_j.
\tag{9}
\]
The ordinary force equation becomes
\[
q_{j,+}+q_{j,-}+\sum_{l\ne j}q_l=0
\qquad\hbox{on }\gamma_j.
\tag{10}
\]
Thus the \(r+1\) branches
\[
\boxed{\qquad
\lambda_0=-\sum_{j=1}^r q_j,\qquad
\lambda_j=q_j\quad(1\le j\le r)
\qquad}
\tag{11}
\]
exchange by the transposition \((0\,j)\) across an ordinary point of \(\gamma_j\), while all other branches remain unchanged.

This construction is global on the chosen chart: it applies simultaneously to every projected support component and every contact between distinct lift labels. It does not attach an independent density or winding to each vector factor.

## Spectral coefficient and physical current

The symmetric coefficients of
\[
\boxed{\quad
\mathcal P(s,\lambda)
=\prod_{j=0}^r(\lambda-\lambda_j(s))
=\lambda^{r+1}+c_2(s)\lambda^{r-1}
+\cdots+c_{r+1}(s)
\quad}
\tag{12}
\]
have no jump across the projected support. At regular soft endpoints and bounded contact solutions, their local singularities are removable. They are therefore holomorphic inside the chart. Artificial seam endpoints can have boundary singularities and are handled by the matching conditions.

The \(c_j(s)\) are unknown holomorphic functions. Equation (12) alone would leave an uncontrolled analytic ambiguity. The exact closure in the companion note is essential.

With the plus side on the left of the oriented arc, the positive measure form is reconstructed by
\[
\boxed{\quad
d\mu_j(s)=
\frac{\lambda_{0,+}(s)-\lambda_{j,+}(s)}
{2\pi i}\,ds.
\quad}
\tag{13}
\]
It must be real and positive in the chosen orientation, and its total mass must sum to one. All physical moments and the full bath in (6) are computed from this same measure. Positivity is a trajectory condition on the spectral differential, not a sign choice for a formal density on an unrelated reference line.

There is a useful intrinsic force identity:
\[
\boxed{\qquad
\lambda_j-\lambda_0=F_j.
\qquad}
\tag{14}
\]
Indeed, (7) and (9) give \(F=Mq\). In particular, the local mass form in (13) is \(-F_{j,+}\,ds/(2\pi i)\). The spectral differences are actual complete physical forces. This fixes their meaning across chart overlaps and prevents replacing them by independently continued auxiliary resolvents.

For a proposed network, define \(\mu_j\) by (13), form \(A_j[\mu]\) and \(h_j[\mu]\) from the complete kernel, and require
\[
\boxed{\quad
\lambda_j(\xi)-h_j[\mu](\xi)
=\int_{\gamma_j}\frac{d\mu_j(t)}{\xi-t},
\qquad \xi\in\partial D,\quad 1\le j\le r.
\quad}
\tag{15}
\]
The difference of the two sides has no interior jump. With the endpoint/contact removability and boundary growth conditions specified in the companion note, boundary equality makes that difference vanish throughout \(D\). Equations (12), (13), and (15), together with the seam and mass conditions, therefore recover (7) and its ordinary stationarity equation. They close the analytic current; they do not merely prescribe local permutations.

For fixed arcs the Cauchy and remainder maps in this system are linear in the density. The unknown positive trajectories, branch points, contacts, and mass periods make the global problem nonlinear.

## A concrete protected search domain

At the exact strong phase,
\[
a=-\frac1{17}-\frac i{10},\qquad X=e^{-1},
\]
one may use the symmetric chart and eight labels
\[
D=\left\{
-\frac1{17}<\operatorname{Re}s<0,\quad
\left|\operatorname{Im}(s-a/2)\right|<1
\right\},
\qquad
k\in\{-4,-3,-2,-1,0,1,2,3\}.
\tag{16}
\]
The strict interior of this rectangle is injective modulo \(a\mathbb Z+2\pi i\mathbb Z\). Every resulting physical logarithm obeys
\[
-\frac4{17}<\operatorname{Re}(s+ka)<\frac4{17}.
\]
Consequently every pair ratio in the entire chart-lift class satisfies
\[
e^{-8/17}<|z/w|<e^{8/17},\qquad
X e^{8/17}=e^{-9/17}<1.
\tag{17}
\]
Thus the complete chiral annulus guard is automatic for this class, including all off-support probe points used in (15). The corresponding chart spectral polynomial has degree nine.

This is a concrete admissible search domain, not a claim that it contains every physical saddle. It contains the previously specified strong pure seed as a geometric starting object: the saved bound \(B_0<1.222\) gives the required radial lift range, while \(|d|<0.04\) and
\[
\log z_\pm=\pm2i\arcsin\!\left(\sqrt d\,\cos(u/2)\right)
\]
on the inherited seed branch give \(|\log z_\pm|<0.403\). After the shifts \(ka\), its projected imaginary coordinate lies strictly inside the height chosen in (16). This uses the existing seed enclosures and elementary geometry; no old solve is rerun.

The inversion map is represented exactly by
\[
(s,k)\longmapsto(a-s,-k-1).
\tag{18}
\]
The chart and label set are invariant under it. An inversion-symmetric search can impose
\(\mu_{-k-1}=(s\mapsto a-s)_*\mu_k\), giving equal masses for the four paired labels and inverse-paired physical eigenvalues.

The right and left radial seams are identified by
\[
(s,k)\longleftrightarrow(s+a,k-1).
\tag{19}
\]
The physical point, tangent, and measure form must agree at this identification. A nonzero density reaching this seam continues into the adjacent label; it is not a new physical endpoint. The force difference in (14) supplies the corresponding intrinsic spectral matching. The individual component Cauchy transforms are not required to be periodic.

## Stable complete kernel at a contact

The logarithmic form of (4) is
\[
\begin{split}
K(e^v)
={}&\coth(v/2)\\
&+\frac12\sum_{n\ge1}
\left[
\coth\bigl((v+na)/2\bigr)
+\coth\bigl((v-na)/2\bigr)
\right]\\
&+\sum_{m\ge1}g_m(e^{mv}-e^{-mv}).
\end{split}
\tag{20}
\]
The opposite large-\(n\) constants cancel in each paired term. This identity is exact in the annulus of (3), with the vector product analytically continued as in (4).

At \(s=t\), the pole subtraction in (5) can be evaluated without subtracting large nearly equal numbers. Define
\[
C(v)=\coth(v/2)-\frac2v,\qquad
C(0)=0,\qquad
C(v)=\frac v6-\frac{v^3}{360}+\frac{v^5}{15120}+\cdots.
\tag{21}
\]
For \(k_j=k_l\), replace the Haar term \(\coth((s-t)/2)\) by \(C(s-t)\). For \(k_j-k_l\ne0\), replace the unique singular half-coth term at \(n=|k_j-k_l|\) by \(C(s-t)/2\). Every other term in (20) is regular. This gives the analytic diagonal value and derivatives of \(H_{jl}\) directly.

If \(|z/w|^{\pm1}\le B=e^{8/17}\), the complete omitted force after retaining \(n\le L\), \(m\le M\) has the uniform bound
\[
E_K\le
\frac{2BP^{L+1}}
{(1-P)(1-BP^{L+1})}
+2G_0(B),
\tag{22}
\]
with the complete \(G_0\) from the physical-kernel note. The same bound applies to the omitted part of every \(H_{jl}\), because the extracted Cauchy pole is exact. The derivative bound there applies as well. For example \(L=512\), \(M=96\) have the exact geometric ratios
\[
BP^{L+1}=e^{-505/17},\qquad
(XB)^{M+1}=e^{-873/17}.
\tag{23}
\]
These are full-source tails. They do not bound a finite approximation to the spectral coefficients, boundary matching, or unknown trajectories.

## Explicit positive cubic contact solution

There is an exact local solution for an isolated physical contact of labels \(j,l\). Rotate the common local coordinate so that the two projected arcs are the real and imaginary axes, with orientations to the right and upward. For any \(A>0\), assign the positive leading measures
\[
d\mu_j=A|t|^{1/3}\,dt,\qquad
d\mu_l=A|u|^{1/3}\,du,\qquad s=iu
\quad\hbox{on the second arc}.
\tag{24}
\]
Let
\[
\omega=e^{2\pi i/3},\qquad
\kappa=\frac{2\pi A}{\sqrt3}.
\tag{25}
\]
After removing the analytic background, the three interacting spectral branches solve
\[
\boxed{\qquad \lambda^3-\kappa^3s=0.\qquad}
\tag{26}
\]
Use the principal \(s^{1/3}\) with \(-\pi<\arg s<\pi\). The branch assignments, multiplied by \(\kappa s^{1/3}\), are

| Sector | \(\lambda_0\) | \(\lambda_j\) | \(\lambda_l\) |
| --- | --- | --- | --- |
| \(0<\arg s<\pi/2\) | \(\omega\) | \(\omega^2\) | \(1\) |
| \(\pi/2<\arg s<\pi\) | \(1\) | \(\omega^2\) | \(\omega\) |
| \(-\pi<\arg s<-\pi/2\) | \(1\) | \(\omega\) | \(\omega^2\) |
| \(-\pi/2<\arg s<0\) | \(\omega^2\) | \(\omega\) | \(1\) |

Across the real arc the assignments exchange \((0\,j)\); across the imaginary arc they exchange \((0\,l)\). On the positive real half-axis, for example,
\[
(\lambda_j-\lambda_0)_+
=\kappa(\omega^2-\omega)t^{1/3}
=-2\pi i A t^{1/3}.
\]
On the positive imaginary half-axis the plus side is the western side, and
\[
(\lambda_l-\lambda_0)_+=-2\pi A u^{1/3}.
\]
Substitution in (13), using \(ds=i\,du\) on the latter arc, gives exactly the two positive measures in (24). The negative half-axes give the same positive amplitudes.

These are Cauchy germs modulo analytic cutoff terms. Restricting the positive densities to finite local arcs produces those germs plus holomorphic backgrounds, which must be matched to (6) and (15). The cubic is therefore a usable local contact solution, not by itself a normalized solution of the complete physical problem.

Its inverse mass coordinate is explicit:
\[
t=\operatorname{sgn}(m-m_*)
\left(\frac{4|m-m_*|}{3A}\right)^{3/4},
\tag{27}
\]
to leading order on either oriented arc. It supplies a contact parametrization for a network solve with positive quantiles. Ordinary physical soft endpoints instead use their square-root density and \(2/3\) inverse-mass coordinate.

## Constructive matching target

A network solve can now take the holomorphic spectral coefficients, physical endpoints, contact positions, and independent filling periods as unknowns. The arc equations are the positive trajectories (13). A regular endpoint exchanges two branches with square-root behavior; an isolated positive contact uses the three-branch solution (26), with the remaining branches analytic. Artificial seam ends obey (19).

The boundary equations (15) fix the analytic functions through the complete physical kernel, while normalization and physical filling or chemical-potential conditions fix the periods appropriate to the chosen sector. The companion note distinguishes fixed filling sectors from a freely varying filling saddle and states the required seam data.

The finite transposition structure uses the full vector multiplicity \(1\). A continuation within this structure may vary the analytic remainder or the physical fugacities while retaining that multiplicity and updating the chart. The old path that multiplies the vector bath by \(\lambda\) instead has Cauchy matrix \((2-\lambda)I+\lambda\mathbf1\mathbf1^{\mathsf T}\); its generic contact reflections are not the transpositions in (11). Treating that intermediate path as the same degree-nine polynomial problem would be incorrect. No starting global solution for a new continuation is presumed here.

This formulation incorporates the nonuniform geometry that the small regular continuation of the strong seed cannot supply. It is an exact current closure with an explicit positive local contact model. Solving its boundary and period equations, and then establishing original-cycle incidence and control of signed competing contributions, remains necessary before any action can be used as an index-pressure estimate.
