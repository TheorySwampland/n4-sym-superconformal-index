# The physical two-outlier cap complement has an exponential gap

Date: 2026-10-20. For \(K=N-2\) frozen triangular-core eigenvalues and two unrestricted outlier angles, the actual coupled cycle has an exponentially small absolute contribution outside the product of the strip and two fixed short cap-endpoint arcs. The estimate retains the complete finite-regulator pair kernel, every moved core height, and the full projected holomorphic Jacobian. It follows from an exact finite component-potential certificate and uniform polynomial control of the remaining finite-rank factors. This new derivation awaits independent review.

The proof estimates the physical complement directly. A globally naive product of two cap contours can meet mutual chiral poles and is not needed. The remaining signed local integral is treated in [the two-outlier signed insertion](finite-beta-two-outlier-signed-insertion.md).

## Statement

Use the complete kernel and physical shortest-path cycle of [the triangular lift cycle](finite-beta-triangular-lift-cycle.md):

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\pi}{5},\qquad
\nu=\frac{\sqrt{15}}4,\qquad
L=-\beta-i\gamma,\qquad p=e^L,
$$
$$
\delta=\frac{\beta}{N^2},\qquad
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

Set \(K=N-2\). The frozen core is

$$
s_j=\frac{j+1/2}{K},\qquad
\epsilon_j=
\left\lfloor\frac{(j+1)^2}{2K}\right\rfloor
-\left\lfloor\frac{j^2}{2K}\right\rfloor,\qquad
r_j=s_j-\epsilon_j,\qquad w_j=p^{r_j}.
\tag{2}
$$

Thus the uncorrected core angle and height are
\(\theta_j=-\gamma r_j\) and \(h_j=-\beta r_j\). Write

$$
\mathcal W_K(\mathbf w)=\prod_{i<j}W_\delta(w_i/w_j),
\qquad F(z)=\prod_{j=0}^{K-1}W_\delta(z/w_j).
\tag{3}
$$

The uncorrected periodic radial profile, represented on \([-\gamma,9\gamma]\), is

$$
h(\theta)=
\begin{cases}
\beta\theta/\gamma,&-\gamma\le\theta\le\gamma,\\
\beta(5-\theta/\gamma)/4,&\gamma\le\theta\le9\gamma.
\end{cases}
\tag{4}
$$

Let \(C=C_0N^4\), and use the shortest-path correction with selected bases \(t,v,tp,vp\). Their \((\lambda,\phi)\) values, with \(\lambda=-\log|a|\), are

$$
(\delta,2\gamma),\quad
(\beta-\delta/2,3\gamma),\quad
(\beta+\delta,\gamma),\quad
(2\beta-\delta/2,2\gamma).
\tag{5}
$$

Denote the corrected heights by \(u_j\), the physical points by
\(z_j=e^{u_j+i\theta_j}\), and the two outlier angles by
\(\vartheta_1,\vartheta_2\). Put \(b=\beta/\gamma\), and let

$$
J_{\ell m}=\partial_{\theta_m}u_\ell+i\delta_{\ell m}.
$$

The physical two-outlier form, after dividing out the original core pair factor and core tangent measure, is

$$
\boxed{
\omega_{\rm phys}^{(2)}
=
\frac{\mathcal W_{K+2}(\mathbf z)}
{\mathcal W_K(\mathbf w)}
\frac{\det J}{(b+i)^K}
\frac{d\vartheta_1\,d\vartheta_2}{(2\pi i)^2}.}
\tag{6}
$$

The ordering is core variables followed by the two outliers. Multiplying (6) by
\(\mathcal W_K(\mathbf w)\prod_j[(b+i)d\theta_j/(2\pi i)]\)
recovers the full pulled-back pair top form. All fugacity-only normalization factors can be restored unchanged.

Choose a sufficiently small fixed \(\alpha>0\), and define the angular set

$$
E_\alpha=[-\gamma,\gamma]\ \cup\
[\gamma,\gamma+\alpha\gamma]\ \cup\
[9\gamma-\alpha\gamma,9\gamma],
\qquad U_\alpha=E_\alpha^2.
\tag{7}
$$

The repeated endpoint values are understood periodically. Let

$$
c_\alpha=\frac{35\pi\nu}{128}\alpha^2.
\tag{8}
$$

For small fixed \(\alpha\), this is the minimum original cap-potential cost outside its two endpoint arcs. The result is

$$
\boxed{
\int_{\mathbb T^2\setminus U_\alpha}
|\omega_{\rm phys}^{(2)}|
\le N^A e^{-gK}|F(1)|^2,
\qquad
0<g<\frac34c_\alpha,}
\tag{9}
$$

for all sufficiently large \(N\), with a fixed exponent \(A\). The absolute value denotes the variation of the complex angular two-form. The estimate is uniform under \(O(N^{-4})\) perturbations of the core angles along their strip segments, with the baseline factors in (3) evaluated at the perturbed core.

On \(U_\alpha\), the physical cycle agrees exactly with the product radial graph, so

$$
\omega_{\rm phys}^{(2)}
=F(z_1)F(z_2)W_\delta(z_1/z_2)
\frac{dz_1}{2\pi iz_1}\frac{dz_2}{2\pi iz_2}.
\tag{10}
$$

Equations (9)--(10) reduce the complete physical two-outlier integral to this admissible local product plus an exponentially small remainder.

## Small contact component

Call an edge useful if its cost is less than \(2\beta\), the full height span. An edge with larger cost cannot improve any target height. Every useful edge has phase within \(O(C^{-1})\) of an integer multiple of \(\gamma\).

Distinct core angles modulo \(\gamma\) have spacing exactly \(\gamma/K\). In particular, every core-to-core edge has cost at least \(C\gamma/K>2\beta\) for large \(N\). If a useful path through the two outliers connected distinct core vertices, its phase relations would put their angles modulo \(\gamma\) within \(O(C^{-1})\) of each other. This contradicts \(\gamma/K\gg C^{-1}\).

Consequently a connected useful component has at most two outliers and one core. The other possibility is two separate components, each with one outlier and at most one core. At most two core heights can change in total. This excludes a longer cascade through the frozen core.

For a component with a core, write its center angle as \(x\gamma\), \(x\in[-1,1]\). The centered outlier angles are \((x+a)\gamma\) and \((x+b)\gamma\) modulo \(10\gamma\), with \(a,b\in\{0,\ldots,9\}\). Actual angles differ from these centers by \(O(C^{-1})\).

At zero regulator the dimensionless base costs for directed phase steps \(1,2,3\) are

$$
c_1=\frac12,\qquad c_2=0,\qquad c_3=\frac12.
\tag{11}
$$

The \(vp\) edge is dominated by the scalar edge at the same phase. Angular distances add nonnegative costs. Thus the exact finite list of centered components is the one treated in [the component-potential certificate](finite-beta-two-cap-component-potential.md).

## Retained potential loss

Let

$$
V(\zeta)=\int_{-1}^1(1-|s|)
\log|W_0(p^{\zeta-s})|\,ds,\qquad B=3\beta.
\tag{12}
$$

The original strip potential equals \(B\). Define the original profile cost

$$
\mathfrak c(\theta)=B-
V\!\left(\frac{h(\theta)+i\theta}{L}\right).
\tag{13}
$$

It is zero on the strip and strictly positive in the open cap. Its explicit formula is in [the full-source cap potential](finite-beta-cap-outlier-potential.md).

The component certificate proves, including the contribution of a moved core,

$$
\sum_{\ell\in\mathcal C}
\left[V(\log z_\ell/L)-B\right]
\le-\frac34\sum_{\text{outlier }\ell\in\mathcal C}
\mathfrak c(\vartheta_\ell)
+O(\delta+C^{-1}).
\tag{14}
$$

It permits arbitrary nonnegative edge-offset costs. Its proof is stronger: set all offset costs to zero, find the resulting lower height at each vertex, and independently maximize each vertex potential over the interval from that lower height to its original profile height. Even the sum of these independent maxima satisfies (14).

The [reproducible exact certificate](finite-beta-two-cap-component-certificate.py) uses rational arithmetic to check 482 quadratic inequalities for the 55 one-core phase multisets and 121 inequalities for outlier-only components. All 603 inequalities passed. The \(3/4\) constant is sharp for the continuum component potential.

A one-outlier component with one core is also covered. Add a duplicate strip vertex at the core angle as the unused second outlier. This does not raise the zero-offset lower heights. The extra vertex has a nonnegative potential maximum, since its original strip height has potential \(B\). Dropping that extra maximum from the certified inequality gives (14) for the original component. An isolated outlier stays on its original profile and satisfies the stronger equality with coefficient one.

For the actual finite-regulator component, shortest simple paths use at most two edges. Moving the phases to their centers and changing the base costs from (11) changes their heights by \(O(\delta+C^{-1})\). The piecewise polynomial potential is uniformly Lipschitz on the compact domain of interest. This gives precisely the error in (14).

Let \(M\) be the set of moved core vertices; \(|M|\le2\). Sum over the disjoint components, omitting unchanged core contributions, to obtain

$$
\Delta(\boldsymbol\vartheta)
:=
\sum_{\ell=1}^2
\left[V(\log z_\ell/L)-B\right]
+\sum_{j\in M}\left[V(\log z_j/L)-B\right]
\le
-\frac34\big[
\mathfrak c(\vartheta_1)+\mathfrak c(\vartheta_2)\big]
+O(\delta+C^{-1}).
\tag{15}
$$

Here \(z_1,z_2\) in the first sum denote the outliers. This notation is separate from the core labels in (2).

If \((\vartheta_1,\vartheta_2)\notin U_\alpha\), one original outlier angle lies in
\([\gamma+\alpha\gamma,9\gamma-\alpha\gamma]\). The explicit cap cost has minimum \(c_\alpha\) there: near an endpoint its parameter is \(\lambda=5\alpha/8\), and its cost is
\(2\pi\nu(7/20)\lambda^2\). Therefore

$$
\Delta\le-\frac34c_\alpha+O(\delta+C^{-1})
\quad\text{on }\mathbb T^2\setminus U_\alpha.
\tag{16}
$$

This controls the core gain as well as both outlier potentials.

## Uniform physical pole bound

The shortest-path inequalities give, for each selected denominator base \(a\),

$$
u_j-u_i\le\lambda/2+C|\varepsilon|,
\qquad
\varepsilon=\arg(a z_j/z_i)\in[-\pi,\pi].
\tag{17}
$$

If \(|\varepsilon|\le\lambda/(4C)\), then

$$
|a z_j/z_i|\le e^{-\lambda/4},
\qquad
|1-a z_j/z_i|\ge1-e^{-\lambda/4}.
$$

Otherwise the angular distance from the positive real axis gives a lower bound of order \(\lambda/C\), uniformly in the modulus. Combining the two regions yields

$$
|1-a z_j/z_i|\ge c\frac{\lambda}{C}
\ge c\frac{\delta}{C}\ge c'N^{-6}.
\tag{18}
$$

For the remaining pole bases, the smallest radial distance is \(2\beta+\delta\). Since all corrected heights belong to \([-\beta,\beta]\), their denominator clearance is at least \(1-e^{-\delta}\ge c\delta\).

The canceled vector factor is \(-x^{-1}\theta(x;p)^2\) and has no poles. On the compact ratio annulus, only finitely many chiral zero and pole factors need to be separated; their multiplicities are fixed. The remaining gamma-product tails converge normally, uniformly as \(\delta\to0\). Hence every single physical pair factor has an upper bound \(N^{A_0}\), for a fixed \(A_0\).

This last pairwise bound is used only for the finitely many pairs internal to moving components. Applying it independently to all spectator pairs would lose the useful exponential estimate.

## Finite-rank spectator comparison

Let \(Y\) contain the two outliers and the moved core vertices, so \(|Y|\le4\). Factor the full pair ratio into interactions of \(Y\) with the unchanged core, internal pairs of \(Y\), and the original core interactions that must be divided out.

The original core empirical measure has cumulative discrepancy \(O(K^{-1})\) from the triangular density. Omitting at most two vertices preserves this order. For a moving point, truncate the finitely many logarithmic singularities of the complete kernel at a fixed scale \(cN^{-A_1}\), chosen below the physical pole clearance (18). Pole truncation then leaves every sampled pole term unchanged. Truncating a negative logarithmic zero singularity upward is valid for an upper bound, including when a moving point coincides with a spectator zero.

The total variation of each truncated logarithm as a function of the core exponent is \(O(\log N)\). Integration by parts against the discrepancy gives an \(O(\log N)\) error in the unnormalized sum. The change in its continuum integral from truncation is negligible after multiplication by \(K\). The smooth tail contributes \(O(1)\). Uniformly for every physical moving point,

$$
\sum_{k\notin M}\log|W_\delta(z/w_k)|
\le K V(\log z/L)+O(\log N)
+O(K\delta|\log\delta|).
\tag{19}
$$

The last term compares the regulated triangular convolution with (12). Translating finitely many locally integrable logarithmic singularities by \(O(\delta)\) gives this uniform error.

The original core interactions in the denominator have two-sided comparisons with potential \(B\): their midpoint clearances are at least \(c/K\). The same holds for \(F(1)\), which is nonzero. Internal pairs among the at most four points of \(Y\) have polynomial upper bounds by (18). The finitely many original internal core factors divided out have polynomial inverses by midpoint clearance. Consequently

$$
\boxed{
\frac{|\mathcal W_{K+2}(\mathbf z)|}
{|\mathcal W_K(\mathbf w)|\,|F(1)|^2}
\le N^{A_2}
\exp\left\{
K\Delta(\boldsymbol\vartheta)
+O(K\delta|\log\delta|)
\right\}.}
\tag{20}
$$

At the current regulator, \(K\delta|\log\delta|=O(N^{-1}\log N)\). The comparison is for the complete physical kernel, including regular chiral factors and the vector zeros.

## Projected Jacobian and integration

Outside the at most four affected vertices, the core height remains its original linear profile, so the corresponding row of \(J\) is diagonal with entry \(b+i\). Each changed height is the minimum of path expressions of length at most two. On a differentiability chamber, its derivatives are bounded by a constant times \(C+1\) and involve only the vertices of its component.

After canceling the unaffected core tangent factors, the determinant is therefore a determinant of size at most four, up to a bounded power of \((b+i)^{-1}\). Thus

$$
\left|\frac{\det J}{(b+i)^K}\right|
\le C_2(C+1)^4\le N^{A_3}.
\tag{21}
$$

This is the full holomorphic Jacobian. In particular it includes derivatives of any moved core heights with respect to both outlier angles. Switching boundaries have zero angular measure and do not affect the pulled-back integral.

Combine (16), (20), and (21). For any fixed \(g<3c_\alpha/4\), all small regulator and centering errors are absorbed for large \(N\). Integrating the resulting upper bound over a region of angular area at most \((2\pi)^2\) proves (9).

No suppression is assigned merely from the angular width of a contact region. Pole layers and their Jacobian amplification are included in the polynomial factor. The strict spectator-potential gap supplies the exponential suppression.

## Product geometry on the retained region

For sufficiently short fixed endpoint arcs, every endpoint-to-strip edge inequality is already satisfied by the original heights, uniformly for an arbitrary strip angle. This is the endpoint incidence calculation in [the signed endpoint resummation](finite-beta-cap-endpoint-resummation.md).

It remains to check the pair of outliers when both lie in endpoint arcs. If they lie in the same endpoint arc, their phase difference stays a fixed distance from each selected negative phase. If they lie in opposite endpoint arcs, write

$$
\vartheta_L=\gamma+\xi,\qquad
\vartheta_R=9\gamma-\xi',\qquad
0\le\xi,\xi'\le\alpha\gamma.
$$

The only nearby selected direction is \(L\to R\), with phase near \(-2\gamma\), and

$$
h(\vartheta_R)-h(\vartheta_L)
=-2\beta+\frac{\beta}{4\gamma}(\xi+\xi')<0.
\tag{22}
$$

The reverse direction stays separated from the selected negative phases. Thus these inequalities are also satisfied. Core-to-core and strip-to-strip inequalities were already valid on the full strip product.

All original heights consequently obey every directed edge inequality on \(U_\alpha\). Summing along paths shows that the empty path realizes the height minimum. The coupled correction vanishes, and the Jacobian is the product tangent Jacobian. This proves (10).

Finally, perturbing each core angle by \(O(N^{-4})\) preserves its \(c/K\) folded separation and the discrepancy estimate. The component argument and the polynomial pole bound remain uniform. The endpoint incidence inequalities have fixed strict margins where a negative phase is possible. Hence (9)--(10) hold uniformly on the corresponding coherent core box.

## Consequence

The full physical two-outlier fiber equals its product expression on \(U_\alpha\), up to
\(N^A e^{-gK}|F(1)|^2\). This is smaller than every fixed inverse power of \(K\), including the \(K^{-4}|F(1)|^2\) scale of the signed two-outlier saddle calculation.

The result controls two unrestricted outliers over the specified frozen core and its coherent box. It does not evaluate the signed integral over all core configurations or establish a pressure theorem for a macroscopic cap population.
