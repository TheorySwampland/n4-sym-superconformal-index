# Smooth frame patching and the odd sewing direction

Ordinary smooth patching of the normalized localized odd constraint frame has no factorial or cover-count cost. The normalized dual maps form an affine bundle, so a nonnegative partition of unity preserves their uniform operator and worldsheet Sobolev bounds. It also preserves the already established external ghost contraction. There is no need to choose a globally labeled disjoint net.

A fixed-length sewing face admits a complementary geometric construction: component sampling families can be retained away from the sewn collars and repaired with only a bounded number of samples per seam. Redualizing once on the sewn surface preserves the valence-uniform frame bound. This repairs a sampling frame; it does not prove physical factorization of the resulting odd coordinates.

Ramond sewing has a concrete additional requirement. Its odd dimension exceeds the sum of the component odd dimensions by one per Ramond seam. A component block frame is therefore rank deficient. A Schur formula isolates the missing collar residue, and a long-cylinder estimate shows that its fixed geometric normalization cannot be uniformly conditioned against the canonical \(L^2\) norm as the neck length diverges.

These results distinguish smooth linear constraints from the superdensity and BV sewing problem. The subsequent [finite odd-slice theorem](string-finite-odd-slice.md) bounds the local finite Wess–Zumino superdensity, including mixed seagull terms and all odd coefficients, in adapted frozen charts. Thus the remaining issue here is quantitative transition, Berezinian transport, and BV sewing, rather than existence of a controlled local nonlinear action. No full vertical correction or inverse Ramond picture map is supplied.

[The finite local odd-slice theorem](string-finite-odd-slice.md) bounds the actual local Wess–Zumino action and all its odd coefficients, including the mixed contact term. The remaining issue here is its quantitative Berezinian transition and physical sewing, rather than the existence of a controlled local finite action.

## Local smooth families

Fix one sufficiently small intrinsic hyperbolic length \(L\), as in [the ghost boundary theorem](string-ghost-boundary.md). Let \(\mathcal E\) be the bundle of global \(L^2\) \(\beta\) zero modes over the labeled spin-moduli region, and let \(\mathcal H\) be the Hilbert bundle of Dolbeault sources under the Riesz/Serre identification. The orthogonal inclusion is denoted \(Q:\mathcal E\hookrightarrow\mathcal H\).

At each surface, [the sampling construction](string-odd-frame.md) gives a normalized dual map \(F:\mathcal E\to\mathcal H\), supported away from the external coordinate disks, satisfying

\[
Q^\dagger F=I,\qquad
\|F\|_{L^2}\leq C_L,
\qquad
\|F\|_{H^s(\mathrm{core})}\leq C_{L,s}
\tag{1}
\]

for each fixed worldsheet derivative order. The sampling disks have strict separation and collar margins. Transport their centers and smooth bumps in a local marked family of surfaces. On a sufficiently small moduli neighborhood those margins persist; the frame Gram remains invertible, and its inverse varies smoothly. Thus the dual map varies smoothly there.

The size of this moduli neighborhood is not claimed uniform in valence. The pointwise bounds in (1) are uniform because the transported configuration still meets the same geometric separation, covering, and normalization estimates. The zero-mode bundle is used intrinsically; choosing an orthonormal basis is only a local representation of its maps.

## An affine patching theorem

Let \(F_a\) be such maps on a locally finite cover, and choose an ordinary smooth nonnegative partition of unity \(\phi_a\) subordinate to it. Define

\[
\boxed{F=\sum_a\phi_aF_a.}
\tag{2}
\]

The normalization and all pointwise worldsheet bounds survive:

\[
Q^\dagger F=\sum_a\phi_a I=I,
\qquad
\|F\|_{H^s}\leq\sum_a\phi_a\|F_a\|_{H^s}
\leq C_{L,s}.
\tag{3}
\]

The functions \(\phi_a\) depend on moduli and are constant on each worldsheet, so they introduce no worldsheet derivatives into (3). This is independent of the number of charts or their overlap multiplicity. On an orbifold chart, finite stabilizer averaging preserves the same affine normalization and bounds. No enumeration of all possible nets is involved.

The constrained Green operator is

\[
G_F=G(1-FQ^\dagger).
\]

At a fixed surface the operators \(G,Q\), external Poisson lift \(E_t\), and trace \(T_t\) are common to all choices of sampling frame. Hence the external covariance satisfies the exact convex relation

\[
W(F)=-T_tG_FE_t
=\sum_a\phi_aW(F_a).
\tag{4}
\]

If each local frame has \(\|W(F_a)\|\leq\kappa<1\) and \(\|W(F_a)\|_{\rm HS}^2\leq C_Ln\), then

\[
\boxed{
\|W(F)\|\leq\kappa,
\qquad
\|W(F)\|_{\rm HS}^2\leq C_Ln.}
\tag{5}
\]

Thus the normalized external commuting-ghost Gaussian has a global smooth linear-frame realization with the same exponential valence estimate. The nonlinearity of the Gaussian does not invalidate (5): its norm is estimated from the covariance after taking the convex sum.

## Bounded transition primitives

Two normalized maps obey \(Q^\dagger(F_b-F_a)=0\). Therefore

\[
v_{ab}=G(F_b-F_a),
\qquad Dv_{ab}=F_b-F_a,
\]

\[
\boxed{\|v_{ab}\|\leq2C_L/\sqrt a,}
\qquad a=\tfrac12\text{ for }\gamma.
\tag{6}
\]

The same local elliptic estimates as in [the ghost insertion theorem](string-ghost-insertion.md) control fixed worldsheet derivatives on the core. These are collective operator bounds on \(\mathcal E\), not separate estimates summed over its basis. The primitives satisfy

\[
v_{ab}+v_{bc}=v_{ac}
\tag{7}
\]

on triple overlaps. Affine interpolation \(F_t=(1-t)F_a+tF_b\) remains normalized and obeys (1); an affine simplex of several frames obeys the same bound. A single transition derivative has norm \(\|F_b-F_a\|\leq2C_L\). The associated Green change has rank at most \(r\leq n\), norm \(O_L(1)\), and Hilbert–Schmidt square \(O_L(n)\).

Equations (6)–(7) provide explicit linear gauge-homotopy data. They do not estimate derivatives with respect to the moduli coordinates of the cover, or the nonlinear even-field shifts induced by those homotopies.

## Sewing a redundant sampling family

Consider a specified genus-zero tree of fixed-length hyperbolic sewings, without a long propagator cylinder. The original bordered metric on each component is unchanged away from the sewn cuffs. The punctured metrics of a component and of the sewn surface are both uniformly comparable there to that same bordered metric, by [the grafted metric comparison](grafted-metric-comparison.md). Thus the old smooth bump functionals can be transported and renormalized on the sewn surface at a fixed cost depending only on \(L\).

For one seam, remove old sampling centers in a fixed-width collar around that cuff. Only \(O_L(1)\) centers are removed: their separation balls are disjoint and the collar has bounded area. Keep all samples farther from the seam. Complete the resulting separated set inside the enlarged seam collar by a maximal separated net, with the same fixed separation scale. Again only \(O_L(1)\) centers are added. Enlarging the collar by a fixed buffer makes the retained and new centers a covering of the sewn core with the same uniform separation and covering constants.

This construction preserves every untouched external coordinate band. Its bump supports remain disjoint after choosing the support radius smaller than the new separation. The parent holomorphic-zero-mode Bochner and cusp estimates then apply directly to the complete repaired family. Its analysis map \(A_{\rm sew}\) satisfies

\[
\boxed{
c_L I\leq Q_{\rm sew}^\dagger
A_{\rm sew}^\dagger A_{\rm sew}Q_{\rm sew}
\leq C_L I.}
\tag{8}
\]

For a tree with \(k\) seams and \(n\) remaining external punctures,

\[
M_{\rm sew}\leq\sum_v M_v+C_Lk
\leq C_L(n+2k)\leq C_L'n,
\tag{9}
\]

using stability of the genus-zero vertices, which gives \(k\leq n-3\). Redualize using the single parent Gram matrix in (8). Its conditioning is obtained once from the parent surface; no product of component condition numbers accumulates along the tree. On a small neighborhood of a fixed sewing configuration the centers can be transported smoothly while keeping the strict margins, including under a small twist change.

This proves a valence-uniform local repair of the sampling geometry at every specified finite collar sewing. It does not say that the normalized parent dual frame is the direct sum of the normalized component dual frames. Global zero-mode normalization and the new Ramond direction can mix them. Exact physical factorization requires the relevant transition and odd gluing maps, not just (8).

## The Ramond rank cannot be omitted

For a genus-zero component with \(n_{\rm NS}\) NS and \(n_{\rm R}\) R punctures, one chiral odd dimension is

\[
r=n_{\rm NS}+\tfrac12n_{\rm R}-2.
\tag{10}
\]

Sewing two NS punctures removes two NS punctures from the sum of the component counts, so

\[
r_{\rm parent}^{\rm NS}=r_1+r_2.
\]

Sewing two R punctures removes only one from the weighted count, so

\[
\boxed{r_{\rm parent}^{\rm R}=r_1+r_2+1.}
\tag{11}
\]

The extra direction is the fermionic gluing parameter, which shifts the Ramond identification by an odd translation. The degeneration divisor has a \(0|1\) fiber over the product of the two component moduli spaces, as described in [Witten, section 6.4.5](https://arxiv.org/html/1209.5461#S6.SS4.SSS5). Thus a pure component block frame has deficient rank in a Ramond channel, regardless of how well conditioned its component blocks are. A collar/gluing representative is required. This is a worldsheet odd modulus, not a spacetime inverse-picture-changing map.

## Exact Gram augmentation

The necessary analytic datum can be isolated without a determinant overestimate. Suppose an orthogonal decomposition of the relevant zero-mode space has a component block and one new normalized direction. Assume the old samples have Gram \(\operatorname{diag}(A,0)\), with \(A\geq cI\). Add a collar functional whose row in this decomposition is \((v^\dagger,\beta)\). The completed Gram is

\[
H=
\begin{pmatrix}
A+vv^\dagger&v\beta\\
\overline\beta v^\dagger&|\beta|^2
\end{pmatrix}.
\]

Its Schur complement and determinant are exactly

\[
\boxed{
S=\frac{|\beta|^2}{1+v^\dagger A^{-1}v},
\qquad \det H=\det A\,|\beta|^2.}
\tag{12}
\]

Hence a bounded cross coupling \(\|v\|\leq C\) and a lower residue bound \(|\beta|\geq\beta_0>0\) give uniform dual-frame control independently of component valence. The lower bound is real extra information; it is not a consequence of matching dimensions.

For \(k_R\) new Ramond directions, write the collar rows as \((V^\dagger,B)\). The corresponding formula is

\[
\boxed{
S=B^\dagger(I+V^\dagger A^{-1}V)^{-1}B,
\qquad \det H=\det A\,|\det B|^2.}
\tag{13}
\]

Uniform \(\|V\|\) and a uniform lower singular value of \(B\) suffice. If these are proved and \(k_R\leq n\), the determinant cost is exponential in \(n\); there is no additional \(k_R!\). The repaired redundant frame in (8) is bounded without assuming such a component-normalized decomposition, but identifying it with factorized sewing data requires precisely this sort of overlap/residue control.

## A long-neck normalization obstruction

The fixed geometric Ramond gluing parameter cannot be assigned a neck-length-independent canonical norm without further rescaling. On a Ramond plumbing cylinder \(0<s<T\), \(y\sim y+L\), write a dual \(\beta\) field as

\[
q(w)(dw)^{3/2}
=\left(a_0+\sum_{m\ne0}a_m e^{-2\pi mw/L}\right)(dw)^{3/2}.
\tag{14}
\]

The canonical punctured hyperbolic metric is bounded above by the grafted flat cylinder metric. Since the \(K^{3/2}\) norm density is inverse to its conformal length scale, Parseval gives

\[
\boxed{\|q\|^2\geq LT|a_0|^2.}
\tag{15}
\]

A cutoff of the constant Ramond supertranslation pairs with this zero Fourier coefficient. In the convention where the gluing functional is \(\ell_R(q)=a_0\),

\[
\|\ell_R\|\leq(LT)^{-1/2}.
\tag{16}
\]

Fixed factors of \(L\) in another geometric convention do not change the \(T^{-1/2}\) behavior. Any square analysis matrix containing this unrescaled row has its least singular value at most that row norm. Its inverse norm must therefore grow at least as \(\sqrt{LT}\). Equivalently, the new-direction Schur complement cannot stay uniformly bounded below in that normalization.

This is not a claim that Ramond factorization fails. It says that the canonical \(L^2\) normalization and the fixed geometric odd gluing coordinate have a nonuniform conversion on arbitrarily long necks; its Berezinian/propagator factor must be retained. A collar-normalized sampling frame can remain bounded by rescaling or spreading its representative, but then it is not the unrescaled geometric coordinate. Equations (15)–(16) do not obstruct the finite collar repair at a zero-length elementary sewing face.

The subsequent [Ramond sewing-kernel calculation](ramond-sewing-kernel.md) carries out that normalization step: the rescaled supercurrent and beta delta function cancel exactly, including the length-dependent pseudoform term. It also supplies a weighted fixed-face kernel and a massive long-cylinder bound in the specified restricted formulation. The component-frame conditioning statement remains true, but no residual cylinder power follows for the complete odd sewing insertion.

## Why convex patching is not yet BV patching

There are two distinct ordinary convex constructions. Equation (2) gives a global normalized frame and the actual ghost Gaussian bound (5). Separately, if the local full coefficients obey \(\|\mathcal A_a\|\leq A_L^n\), then

\[
\mathcal A_{\rm av}=\sum_a\phi_a\mathcal A_a,
\qquad \|\mathcal A_{\rm av}\|\leq A_L^n
\tag{17}
\]

independently of the cover. The associated positive integral bound still costs at most the punctured moduli volume \(n!C^n\). Thus merely counting nets or partition charts creates no factorial obstruction.

However, \(\mathcal A_{\rm av}\) is not the coefficient evaluated in the averaged frame \(F\). Different local nets can overlap or collide after averaging; the separated-insertion proof does not transfer by linearity to a coefficient of degree \(r\) in the representatives. A new collision or full-superdensity argument would be needed to identify those constructions.

More decisively, the physical object is a Berezinian form on a finite supermoduli slice, not an isolated highest odd coefficient. Even the elementary change

\[
x'=x+a(x)\theta^1\theta^2,
\qquad \theta'=\theta
\]

changes the top coefficient of a density \(f_0(x)+\theta^1\theta^2f_{12}(x)\) to

\[
\boxed{f'_{12}=f_{12}-\partial_x(a f_0).}
\tag{18}
\]

Both the shift of its argument and the Berezinian are needed for this formula. A partition of unity on the ordinary moduli body produces additional terms involving \(d\phi_a\) when such representatives are compared. For example,

\[
d\left(\sum_a\phi_a\mathcal A_a\right)
=\sum_a d\phi_a\wedge\mathcal A_a
+\sum_a\phi_a\,d\mathcal A_a.
\tag{19}
\]

The operator bounds (3) and (6) control worldsheet profiles; they do not bound these moduli derivatives or provide the vertical forms whose boundaries cancel (19). Nor do they replace the missing Ramond gluing coordinate in (11). Ordinary affine patching must therefore be distinguished from a BV-compatible chain with the correct finite superdensity and factorized boundary.

## Result for the continuation program

The global smooth linear constraint frame and its external ghost norm can be constructed with no cover-count loss. Finite collar sewings admit a local sampling repair using only \(O(n)\) samples and a single uniformly conditioned parent Gram. The exact Ramond rank and Schur formulas identify an unavoidable additional gluing direction, while the long-cylinder estimate proves a genuine normalization nonuniformity for that geometric direction.

The remaining task is consequently not selection of a globally smooth labeled net. It is the quantitative finite-superdensity transition and vertical sewing correction, including the new Ramond coordinate and its measure. Those data are not supplied by convexity or by the existence of bounded affine transition primitives, and no full Type-II vertex or current-continuation theorem is claimed here.
