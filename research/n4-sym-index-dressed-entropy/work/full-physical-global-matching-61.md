# Full physical global matching

A finite lift chart gives a closed boundary matching problem for one positive physical measure while retaining the complete source. The spectral jumps determine the densities. The densities determine the analytic bath backgrounds. An outer Cauchy matching condition fixes the remaining analytic freedom, including period ambiguities that are not fixed by local contact reflections.

This is an exact formulation within a chosen support topology and protected chart. The [finite-network construction](full-physical-finite-network-61.md) supplies the complete regular kernel and the positive contact building block. The matching formulation proves reconstruction from its data, not existence of a solution, uniqueness among all support topologies, or original-cycle incidence.

## Finite lift chart

Fix a logarithm \(a=\log p\). Let \(D\) be a bounded simply connected chart for the logarithmic coordinate \(s\), with no interior difference in \(D-D\) equal to a nonzero \(na+2\pi i m\). Choose a finite set of lift labels \(\mathcal K\subset\mathbb Z\), of size \(r\), and represent the physical support by

\[
z=\exp(s+ka),\qquad s\in\gamma_k\subset\overline D,\quad k\in\mathcal K.
\tag{1}
\]

A label may carry several arcs or zero mass. Artificial chart seams are glued as specified below. Each physical support piece is counted once.

Assume that the full kernel has exactly its Haar residue when \(k=l\), and its uncancelled \(p\)-vector residue when \(k\ne l\), at \(s=t\). Define

\[
M_{kl}=1+\delta_{kl},\qquad
H_{kl}(s,t)=
K\!\left(e^{s-t+(k-l)a}\right)-\frac{M_{kl}}{s-t}.
\tag{2}
\]

Require that \(H_{kl}\) be holomorphic on \(D\times D\), with controlled boundary traces, and that no other physical divisor enter this chart. Every remaining source factor is retained in this exact \(H_{kl}\). At artificial seam endpoints, integrable logarithmic boundary behavior is allowed; it is not a new physical endpoint singularity.

The permutation construction below uses the full physical vector strength one. A bath interpolation with vector strength \(b\) instead has
\(M_b=(2-b)I+b\boldsymbol1\boldsymbol1^T\).
Its reflections are generally not the transpositions used below; the degree-\((r+1)\) spectral structure must not be carried unchanged along that interpolation.

An explicit bounded search class at the strong phase is

\[
a=-\frac1{17}-\frac{i}{10},\qquad
D=\left\{-\frac1{17}<\operatorname{Re}s<0,\
|\operatorname{Im}(s-a/2)|<1\right\},\qquad
\mathcal K=\{-4,\ldots,3\}.
\tag{3}
\]

The physical logarithmic radii then lie in \((-4/17,4/17)\). At \(X=e^{-1}\), every pair ratio obeys the strict chiral bound
\(X|z/w|<e^{-9/17}<1\), also after exchanging \(z,w\). Thus this class has eight active lifts and a degree-nine spectral description. It is a bounded support class, not a global nome-period quotient and not an assertion that a physical saddle in the class exists.

## Unknown and spectral jump

For a chosen finite endpoint/contact/seam graph, the unknowns are its embedded arcs \(\gamma_k\), their endpoint and contact positions, and branches

\[
\lambda_0,\quad \lambda_k\ (k\in\mathcal K),\qquad
\lambda_0+\sum_k\lambda_k=0.
\tag{4}
\]

They are holomorphic on the chart cut along the graph. Across \(\gamma_k\), continuation exchanges \(\lambda_0\) and \(\lambda_k\), leaving the other branches unchanged. Orient each occupied arc and use the carried plus bank to define

\[
\boxed{\quad
d\mu_k(s)=
\frac{\lambda_{0,+}(s)-\lambda_{k,+}(s)}{2\pi i}\,ds.
\quad}
\tag{5}
\]

There is no additional density variable or independently chosen shifted-cut filling. Positivity means that (5) is a positive real measure along its actual arc. Equivalently its primitive has constant imaginary part and strictly increasing real mass.

The prescribed transpositions imply

\[
\lambda_{k,+}-\lambda_{k,-}
=-2\pi i\,\frac{d\mu_k}{ds},
\tag{6}
\]

while \(\lambda_k\) has no physical jump across a different \(\gamma_l\). The symmetric functions of the \(r+1\) branches are holomorphic through regular cuts. With the bounded local endpoint and contact models below, they are also holomorphic at the interior graph vertices. Hence

\[
\prod_{\alpha\in\{0\}\cup\mathcal K}
\bigl(\Lambda-\lambda_\alpha(s)\bigr)=0
\tag{7}
\]

is a finite-sheet analytic spectral relation. Its coefficients are holomorphic functions determined by the complete source matching; they are not assumed to be polynomials of bounded degree in \(s\).

## Complete bath and outer boundary closure

From the jump measures (5), form

\[
R_k(s)=\int_{\gamma_k}\frac{d\mu_k(t)}{s-t},\qquad
A_k(s)=\sum_l\int_{\gamma_l}H_{kl}(s,t)\,d\mu_l(t).
\tag{8}
\]

Since \(M=I+\boldsymbol1\boldsymbol1^T\), its inverse is explicit. Define

\[
h_k(s)=A_k(s)-\frac{\sum_l A_l(s)}{r+1},
\qquad Mh=A.
\tag{9}
\]

The global matching condition is

\[
\boxed{\quad
\lambda_k(\xi)-h_k[\mu](\xi)
=\int_{\gamma_k}\frac{d\mu_k(t)}{\xi-t},
\qquad \xi\in\partial D,\quad k\in\mathcal K.
\quad}
\tag{10}
\]

All measures on the right are already fixed by the spectral jumps. Thus (10) is a closed boundary equation for the spectral fields and their geometry, with the exact physical kernel in its background operator. It fixes the analytic backgrounds rather than treating them as arbitrary local functions.

Substituting (5), (8), and (9) makes the closure explicit, without independent \(\mu\) or \(h\) unknowns:

\[
\boxed{
\begin{aligned}
\lambda_j(\xi)
={}&\sum_{l\in\mathcal K}\int_{\gamma_l}
\left[
\frac{\delta_{jl}}{\xi-t}
+H_{jl}(\xi,t)
-\frac1{r+1}\sum_{m\in\mathcal K}H_{ml}(\xi,t)
\right]\\
&\hspace{20mm}\times
\frac{\lambda_{0,+}(t)-\lambda_{l,+}(t)}{2\pi i}\,dt,
\qquad \xi\in\partial D .
\end{aligned}
}
\tag{10a}
\]

For fixed geometry, (10a), the transposition jumps, and the mass constraints are an explicit bordered linear boundary problem. The kernel is the complete physical one, including its convergent nome and chiral tails.

Here is the reconstruction proof. The residual

\[
E_k(s)=\lambda_k(s)-h_k[\mu](s)-R_k(s)
\]

has zero jump across every interior arc, by (6) and the Cauchy jump formula. The endpoint and contact conditions below make its interior vertex singularities removable. If the arcs are compactly inside \(D\), ordinary boundary uniqueness therefore gives \(E_k=0\). If arcs end on chart seams, require \(E_k\in H^2(D)\) and impose (10) for almost every boundary point. Zero nontangential boundary trace then again implies \(E_k=0\). Finite seam endpoints with logarithmic behavior do not invalidate this \(H^2\) formulation.

Consequently,

\[
\lambda_k=R_k+h_k
\tag{11}
\]

throughout the chart, not only on the outer boundary. Across \(\gamma_k\), the transposition gives
\(\lambda_{k,+}+\lambda_{k,-}=-\sum_{l\ne k}\lambda_l\).
Using \(Mh=A\) in (11) yields

\[
2R_{k,\mathrm{av}}+\sum_{l\ne k}R_l+A_k=0.
\tag{12}
\]

Equation (12) is precisely the complete physical force equation on the corresponding occupied lift. Thus the force equation is a consequence of the spectral jump and outer matching; it is not an additional unresolved choice of analytic background.

For a fixed embedded graph, these are linear jump and boundary equations in the spectral fields and density. Positivity, endpoint/contact location, and the trajectory geometry make the complete matching problem nonlinear. A bordered operator incorporating the mass conditions below can be tested for invertibility in the chosen endpoint/contact function class. Invertibility is not assumed here, and several global matching solutions may exist.

## Intrinsic force and unique current reconstruction

Push (5) forward by (1):

\[
\mu=\sum_{k\in\mathcal K}
\bigl(s\mapsto e^{s+ka}\bigr)_*\mu_k.
\tag{13}
\]

After seam identifications and mass normalization, this is the one physical positive probability measure. The force at every other nome or chiral translate is reconstructed uniquely by

\[
F_\mu(z)=
\sum_l\int_{\gamma_l}
K\!\left(ze^{-t-la}\right)d\mu_l(t).
\tag{14}
\]

There are no additional unknown currents on those translates.

In particular, put \(F_k(s)=F_\mu(e^{s+ka})\). Off the cuts, (2) and (8) give \(F=MR+A\). Hence

\[
\boxed{\quad
\lambda_0=-\frac{\sum_lF_l}{r+1},\qquad
\lambda_k=F_k-\frac{\sum_lF_l}{r+1},\qquad
\lambda_k-\lambda_0=F_k.
\quad}
\tag{15}
\]

The spectral branch difference is the actual physical force. Its occupied-bank value gives the intrinsic mass form

\[
d\mu_k=-\frac{F_{k,+}(s)}{2\pi i}\,ds.
\tag{16}
\]

The complete four-shift identity
\((1-T_p)(1-T_q)F_\mu=0\) and the signed divisor-current identities now follow automatically from (14). The infinitely many outside translates are determined outputs of the finite lift problem. This reduction does not require torsion of \(p\) on the \(q\)-elliptic curve.

The uniqueness asserted here is reconstruction from a matched spectral solution: its jump fixes \(\mu\), and (14) fixes \(F_\mu\). It is not a uniqueness theorem for the nonlinear free-boundary problem.

## Endpoint and contact model

At a regular physical endpoint of \(\gamma_k\), require a simple exchange of branches \(0,k\), with

\[
\lambda_0(e)=\lambda_k(e),\qquad
\lambda_0-\lambda_k
=c_e(s-e)^{1/2}+O(s-e),\qquad c_e\ne0.
\tag{17}
\]

The trajectory selected by (5) must have positive mass. Its inverse mass coordinate has exponent \(2/3\). A hard endpoint requires a separately specified physical constraint; an artificial seam is not such a constraint.

At an isolated physical contact between \(\gamma_i\) and \(\gamma_j\), the three branches \(0,i,j\) coalesce. Their common analytic mean can be subtracted locally. Use a logarithmic coordinate \(\xi\) in which the translated tangents are the real and imaginary axes. The positive regular contact model has

\[
d\mu_i=A|t|^{1/3}dt,\qquad
d\mu_j=A|u|^{1/3}du,\qquad A>0,
\tag{18}
\]

to leading order on all four half-arcs, with the associated three-cycle continuation. Its centered branches have the cubic model

\[
\ell^3-\kappa^3\xi=0,\qquad
\kappa=\frac{2\pi A}{\sqrt3},
\tag{19}
\]

with branch order selected by the two transpositions and the positive banks. Equivalently they are the three cube-root multiples of \(\kappa\xi^{1/3}\). Higher analytic terms and the common analytic mean are retained in the global matching.

This is the local \(A_2\) contact class of the [physical contact equation](full-physical-contact-cubic-60.md). It supplies a bounded removable vertex for the residual in the proof of (10), and the positive mass coordinate has inverse exponent \(3/4\). A nonperpendicular crossing or another leading exponent is outside this particular positive contact class and must not be silently fitted with these local conditions.

The topology of the endpoint/contact graph is an input to the search. The matching problem determines whether its embeddings and positive amplitudes can satisfy the complete source; it does not assert that this graph exhausts possible supports.

## Seam and chart matching

In a fundamental \(p\)-strip, a right-seam point and its left-seam representative satisfy

\[
(s,k)\sim(s+a,k-1),
\qquad e^{s+ka}=e^{(s+a)+(k-1)a}.
\tag{20}
\]

At an artificial seam the carried physical measure germs must agree:

\[
\boxed{\quad
\frac{(\lambda_0-\lambda_k)_+(s)}{2\pi i}\,ds
=
\frac{(\lambda_0-\lambda_{k-1})_+(s+a)}{2\pi i}\,ds.
\quad}
\tag{21}
\]

The bank and orientation in (21) are transported along the same physical arc. No independent sign is chosen. Matching the analytic germs, rather than only their endpoint values, prevents an artificial density singularity at the seam.

Individual component Cauchy transforms \(R_k\) are not periodic. They refer to separate pieces of the physical contour and can have logarithmic singularities at their artificial endpoints. The endpoint logarithms cancel after the adjacent physical pieces are assembled. The boundary condition (10) is imposed away from those finitely many points and in the \(H^2\) sense just described.

The full force is intrinsic:

\[
F_k(s)=F_{k-1}(s+a).
\tag{22}
\]

This follows directly from (14) and the equality of physical arguments in (20). In the spectral description it is the equality of the branch differences in (15), not separate periodicity of every \(\lambda_k\) or \(R_k\).

Multiple charts use the same physical jump measures on overlaps. Whole-chart translations relabel the lifts; logarithmic charts differing by \(2\pi i m\) also identify the same physical measure and force. If different active label sets are used, the trace-free representative \(\lambda_0\) can change by a common analytic gauge on a common regular overlap; the physical differences \(\lambda_k-\lambda_0\) must remain the same. That gauge is fixed by the reconstructed force and (15), not supplied as an extra free matching parameter.

In the inversion-symmetric class (3), \(s\mapsto a-s\) maps \(D\) to itself and the lift label changes by \(k\mapsto-k-1\). The exact additional condition is

\[
\mu_{-k-1}=(s\mapsto a-s)_*\mu_k.
\tag{23}
\]

This is a statement about positive measures, including their carried orientations; it enforces physical \(z\mapsto z^{-1}\) symmetry without assigning signs to coordinate densities independently.

## Mass period and potential period

For every occupied edge,

\[
m_e=
\frac1{2\pi i}\int_e(\lambda_0-\lambda_k)_+\,ds
>0,\qquad
\sum_e m_e=1,
\tag{24}
\]

where artificial seam splits are summed only once. For a two-bank cycle that runs along an edge on branch \(0\) and returns on branch \(k\), this is the corresponding spectral \(A\)-period divided by \(2\pi i\), with that orientation. On a seam-crossing graph the same mass is computed by its carried jump forms. No separate filling is assigned to a nome-translated copy.

These real positive mass conditions are distinct from chemical-potential matching. With the logarithm continued on the prescribed common physical sheet, define

\[
U_\mu(z)=\int\Log W(z/w)\,d\mu(w),\qquad
dU_\mu=F_\mu(z)\frac{dz}{z}.
\tag{25}
\]

The mean boundary value of \(U_\mu\) is constant on each connected occupied component, by (12). Denote these constants by \(L_j\). Their differences are determined by the corresponding continued two-bank integrals of the physical differential in (25); locally this differential is
\((\lambda_k-\lambda_0)\,ds\).

For a fixed occupation sector, the component masses are prescribed and the constants \(L_j\) can be independent Lagrange multipliers. If the sought saddle permits free transfer of mass between specified components, impose

\[
L_j=L_1
\tag{26}
\]

for those allowed transfers, using the same inherited logarithms. Local finite-rank force criticality alone does not impose (26). The original cycle determines which occupation sectors and transfer paths are relevant.

Closed physical-force periods are also fixed by the common current. For a closed loop avoiding the full translated support,

\[
\frac1{2\pi i}\oint F_\mu(z)\frac{dz}{z}
=\int n_{\mathrm{loop}}(w)\,d\mu(w),
\tag{27}
\]

where \(n_{\mathrm{loop}}(w)\) is the integer winding number of the nonzero value \(W(z/w)\) along the loop. When the loop bounds a domain compactly contained in \(\mathbb C^*\), this is its zero-minus-pole count. Thus these periods are prescribed real combinations of the same positive fillings. They are not extra adjustable periods of an arbitrary algebraic curve.

## Closed reconstruction problem

For a selected graph, the exact problem consists of the trace-free transposition jumps (4)–(6), the full-source boundary equation (10), the positive endpoint/contact trajectory conditions (17)–(19), seam and overlap matching (20)–(23), and mass normalization (24). Add the potential conditions (26) only when the intended filling sector permits those variations.

Once these equations are solved, (13) gives one positive physical measure, (8) recovers its component Cauchy transforms, and (14) gives the complete force and every translated current. No arbitrary sheet integer, independent bath current, or undetermined analytic background remains. The resulting force has the full physical nome and chiral source, not a finite-mode substitute.

The unresolved work is solving this nonlinear matching problem in a relevant graph class and establishing original-cycle incidence and signed asymptotics. The formulation and reconstruction do not constitute a numerical solution or an index-pressure comparison.
