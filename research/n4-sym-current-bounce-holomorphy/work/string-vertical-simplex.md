# A quantitative vertical simplex in a common sampling family

An actual interpolation superdensity can be bounded, including its vertical antighost factors, when the endpoint frames are expressed in one common disjoint sampling family. The interpolation is a family of finite Wess–Zumino supergeometries with fixed even metric along the simplex. Its vertical tangent insertion is exactly a smeared beta field multiplied by an odd modulus. There is no additional hidden \(b\)-ghost insertion at fixed metric.

The new estimate concerns simplex dimensions \(p\) as large as the total odd dimension \(R=O(n)\). A mixed fermion-boson creation identity bounds \(p\) vertical insertions by \((C_L\sqrt n)^p\). The actual simplex integration supplies \(1/p!\), so every interpolated coefficient remains bounded by \(A_L^n\). This is a bound for the genuine pulled-back form, not an arithmetic average of endpoint coefficients.

Two global requirements are not supplied by this local theorem: a compatible common sampling description on the required intersections, and a bound on the total weighted size of the resulting Čech chain. A concrete coordinate example below shows why bounded frame values or bounded transition primitives alone cannot replace the second requirement.

## An actual interpolation family

Use the fixed \(L\), external oscillator weight, and canonical free-field scheme of [the finite local odd-slice theorem](string-finite-odd-slice.md). Write \(R=r_++r_-\le 2n\). At one body surface, fix the same disjoint bumps

\[
\chi_j^\pm,\qquad 1\le j\le M,\qquad M\le C_Ln
\tag{1}
\]

in both chiralities. Let \(F_0,\ldots,F_p\) be normalized dual frames expressed in these bumps. In one chirality, write

\[
\widetilde\chi^{(a)}_\alpha
=\sum_j(\Lambda_a)_{\alpha j}\chi_j,\qquad
\Lambda_a T=I,\qquad
\|\Lambda_a\|\le C_L.
\tag{2}
\]

Here \(T_{j\alpha}\) is the common sampling analysis matrix. The notation includes the corresponding two chiral matrices when needed. The redundant family \(M>r\) permits different normalized duals with different actual spans of representatives; (2) is not merely a change of basis of one \(r\)-dimensional span.

On the ordinary simplex

\[
\Delta^p=\{t^u\ge0,\ \sum_{u=1}^p t^u\le1\},
\qquad t^0=1-\sum_{u=1}^pt^u,
\]

set

\[
\Lambda(t)=\sum_{a=0}^pt^a\Lambda_a,\qquad
\chi(t,\eta)=\sum_{\alpha,j}\eta^\alpha
\Lambda(t)_{\alpha j}\chi_j.
\tag{3}
\]

Then

\[
\Lambda(t)T=I,\quad
\|\Lambda(t)\|\le C_L,\quad
A_u:=\partial_{t^u}\Lambda=\Lambda_u-\Lambda_0,\quad
\|A_u\|\le2C_L.
\tag{4}
\]

The chosen bump components and the matrices \(\Lambda_a\) can be frozen in one Wess–Zumino component trivialization on a sufficiently small ordinary moduli neighborhood \(U\), just as for a frozen local slice. This makes their ordinary moduli derivatives zero in that chart. The normalization in (2) is exact at its center. Shrink \(U\) until the zero-mode pairing matrices of every endpoint, and hence of every convex combination, are within operator norm \(1/2\) of the identity. Their inverse norms are then at most two and their determinant factors at most \(2^R\). The canonical normalized contraction at nearby points uses the corresponding inverse pairing matrix; it does not replace the actual constraints in the integrand. Thus the same bounds hold on \(U\) after changing fixed constants. No uniform lower bound on the radius of \(U\) is needed for this local assertion.

The resulting map

\[
\Phi:U\times\Delta^p
\longrightarrow\{\text{rigged finite supergeometries}\}
\tag{5}
\]

keeps the even metric fixed as \(t\) varies, uses both chiral gravitini in (3), and keeps their support away from every puncture collar. The finite action and its mixed left-right contact term are exactly those already bounded in the preceding note. At every \(t\), there is still just one odd linear form per disk in each chirality. There are still four local Grassmann coefficients per disk, independently of \(p\).

This family need not stay at the same full supermoduli point. A cohomologically exact change of gravitino produces nilpotent even-moduli motion. That is allowed in a homotopy of sections; it is precisely the motion a transgression records. Constructing an equivalent gauge-orbit path at a fixed supermoduli point would require the compensating even shift and external-coordinate transport.

## Exact vertical factor

The exact Wess–Zumino formula is

\[
H_-{}^z
=\bar\theta\left(e_{\bar z}{}^m\delta e_m{}^z
-\theta\,\delta\chi_{\bar z}{}^+\right).
\tag{6}
\]

At fixed \(e\), its tangent pairing is therefore

\[
\boxed{
\langle H_{\partial_{t^u}},B\rangle
=-\sum_\alpha\eta^\alpha
\langle\partial_{t^u}\widetilde\chi_\alpha(t),\beta\rangle.}
\tag{7}
\]

There is no \(\chi\,\partial_t\chi\,b\) term in (7). This follows directly from [D'Hoker–Phong, Appendix B, equations (B.19)–(B.21)](https://arxiv.org/html/hep-th/0110283). The finite superdensity, rather than a projected top coefficient, is pulled back along (5).

For an explicit sign convention, put \(dt\) to the left and write the beta part of the extended action as

\[
I_{\mathrm{ext},\beta}
=\sum_\alpha d\eta^\alpha B_\alpha(t)
+\sum_{u=1}^pdt^u Z_u(t),
\tag{8}
\]

\[
B_\alpha(t)=\frac1{2\pi}
\langle\widetilde\chi_\alpha(t),\beta\rangle,
\qquad
Z_u=\frac1{2\pi}\sum_{\alpha,j}
\eta^\alpha(A_u)_{\alpha j}
\langle\chi_j,\beta\rangle.
\tag{9}
\]

Changing the overall pairing convention changes the fixed orientation signs, not the estimates. The graded differentiation is

\[
d\chi=\sum_\alpha \widetilde\chi_\alpha\,d\eta^\alpha
+\sum_u dt^u\sum_\alpha
\eta^\alpha\partial_{t^u}\widetilde\chi_\alpha.
\]

The commuting \(d\eta\) integrals produce the actual constraints at the current interpolation point:

\[
\prod_\alpha\delta(B_\alpha(t)).
\tag{10}
\]

The coefficient of \(dt^1\cdots dt^p\) from the vertical exponential is

\[
\boxed{
(-1)^{p(p+1)/2}Z_1\cdots Z_p
\prod_\alpha\delta(B_\alpha(t)).}
\tag{11}
\]

For Type II, \(Z_u\) includes the analogous barred term. Each \(Z_u\) consumes one of the \(R\) odd variables, so (11) vanishes for \(p>R\). There is no additional insertion factorial: the exponential's \(1/p!\) has already canceled the permutations producing its ordered differential coefficient.

This is the extended-action prescription of [Witten, sections 3.1 and 3.6](https://arxiv.org/html/1209.5461), applied to the actual family (5). In particular, if \(\partial_tF=F A\) is only a change inside the same actual representative span, \(Z\) is a linear combination of the constrained \(B_\alpha\) and \(Z\prod\delta(B)=0\). By contrast, \(\partial_tF=Dv\) is only cohomologically trivial and need not vanish against the constrained nonzero beta modes.

## Additional smeared beta slot

The vertical insertions introduce the \(M\) linear functionals

\[
\beta_j=\frac1{2\pi}\langle\chi_j,\beta\rangle
\tag{12}
\]

per chirality. They must be added to the ghost Wick generating function. The fact that they are smooth smeared fields is useful: their covariance with a gamma insertion on the same sampling disk includes the integrated local Cauchy pole, and that pole must not be set to zero.

Let \(\mathcal B:\ell^2_M\to C^\infty_c(\mathrm{core})\) synthesize the bump sources. For every fixed spatial Sobolev order \(s\),

\[
\|\mathcal Bv\|_{H^s}\le C_{L,s}\|v\|_{\ell^2},
\tag{13}
\]

because the bumps have disjoint supports and fixed geometry. The constrained Green operator \(G_{F(t)}\) has a uniform global \(L^2\) norm. Applied to these smooth sources, its local equation and the collective projector estimates give

\[
\|G_{F(t)}\mathcal Bv\|_{H^s(\mathrm{core})}
\le C_{L,s}\|v\|_{\ell^2}
\tag{14}
\]

on nested core disks, with the corresponding adjoint statement if the kernel convention reverses its variables. The source is differentiated before applying interior regularity; no point evaluation of arbitrary \(L^2\) data is used.

Equations (13)–(14), the bounded collective point-jet map at \(s>2\), and the existing external collar trace estimate bound all new smeared-beta/core and smeared-beta/external covariance blocks. The local Cauchy singularity has been integrated against a smooth source in this argument. Beta-beta covariance vanishes. The number of new slots is \(O(n)\), so the enlarged covariance still has bounded operator norm and Hilbert–Schmidt square \(O(n)\).

Consequently one more fixed auxiliary rescaling makes the full commuting Gaussian strictly contracting while leaving the external oscillator weight unchanged. Its norm remains \(e^{C_Ln}\). Each factor (12) costs a fixed inverse rescaling constant. This establishes the additional slot estimate needed for (11); it is stronger than simply reusing a core matrix with its same-disk blocks deleted.

## Missing even antighost insertion

A \(p\)-vertical component has fewer horizontal \(b\)-insertions than a top horizontal component. It would be incorrect to evaluate it in a scalar expectation that has already saturated every \(b\) zero mode.

Instead, retain those \(k=n-3\) zero modes in each chirality as explicit Grassmann variables. Decompose

\[
b=b^\perp+\sum_{\ell=1}^{k}q_\ell\,b^0_\ell
\tag{15}
\]

using the same normalized body constraint and reduced kernel. For the dual body tangent representatives, \(\langle\mu_a,b^\perp\rangle=0\), and a horizontal antighost insertion is the corresponding linear combination of \(b^0_\ell\). Missing zero modes may be supplied by the \(b\gamma\) term of the total supercurrent. They are saturated only after the whole action and vertical factor have been expanded.

The inclusion \(q_\ell\) has collectively bounded core jets and collar traces, by the same zero-mode interior and cusp estimates used in the ghost boundary construction. Thus these \(O(n)\) extra fermionic slots cost \(e^{C_Ln}\). Exterior multiplication by a horizontal tangent of unit WP norm has norm at most one in the orthonormal body zero-mode basis. The Gram determinant is retained when converting that basis back to coordinates. Summing over horizontal coefficient choices costs at most \(2^{2k}\), rather than an extra \((2k)!\).

This gives an estimate of the actual lower horizontal degree form required for a vertical correction. It does not insert the missing \(b\)'s by hand.

## A mixed creation identity

Let \(c_\alpha^\dagger\) denote exterior creation by the odd variable \(\eta^\alpha\), and let \(a_j^\dagger\) denote normalized bosonic creation in the smeared-beta slots. The vertical polynomial associated with a matrix \(A\) is

\[
\mathsf T(A)=\sum_{\alpha,j}A_{\alpha j}
c_\alpha^\dagger a_j^\dagger.
\tag{16}
\]

Its norm estimate does not require an entrywise sum. Unitary singular-value decomposition reduces it to \(\sum_i\lambda_i c_i^\dagger a_i^\dagger\). The canonical relations give

\[
\{\mathsf T^\dagger,\mathsf T\}
=\sum_i\lambda_i^2
(a_i^\dagger a_i+1-c_i^\dagger c_i).
\tag{17}
\]

Since \(\mathsf T\mathsf T^\dagger\ge0\),

\[
\boxed{
\mathsf T^\dagger\mathsf T
\le \|A\|^2N_\beta+\|A\|_{\rm HS}^2
\le \|A\|^2(N_\beta+R).}
\tag{18}
\]

The finite-action test polynomial has bosonic degree at most \(D_Ln\) and norm at most \(A_L^n\) in the enlarged auxiliary space. This is the polynomial before contraction with the Gaussian: the four disk slots have fixed degree, and the exterior pullback by \(\Lambda(t)\) costs at most \(\max(1,\|\Lambda(t)\|)^R\). The smeared matter states and the mixed contact retain the same fixed norm margins as in the finite-slice theorem.

Each application of (16) raises \(N_\beta\) by one. Equations (4) and (18), including the fixed auxiliary rescaling, therefore give

\[
\|\mathsf T(A_p)\cdots\mathsf T(A_1)P_{\rm action}\|
\le
A_L^n C_L^p
\prod_{u=0}^{p-1}(D_Ln+R+u)^{1/2}.
\tag{19}
\]

For \(p\le R\le2n\), this is at most

\[
A_L^n(C_L\sqrt n)^p.
\tag{20}
\]

Pairing with the uniformly bounded ghost Gaussian, keeping the matter bound and horizontal zero-mode extraction, proves the pointwise form estimate

\[
\boxed{
\bigl\|[\Phi^*\omega]_{dt^1\cdots dt^p}\bigr\|_t
\le
A_L^n(C_L\sqrt n)^p
\exp\!\left[-a_L\alpha'\sum_i|p_i|^2
+B_Ln\alpha'|\xi|^2\right].}
\tag{21}
\]

The norm refers to the canonical normalized form evaluated on the remaining horizontal unit WP tangent vectors, with scalar determinants and puncture conversion treated as in the earlier notes. There is no implicit closure assumption on the external states.

## Simplex integration and descent

The coordinate volume of \(\Delta^p\) is \(1/p!\), uniformly in the integrand point \(t\). Hence

\[
\boxed{
\left\|\int_{\Delta^p}\Phi^*\omega\right\|_t
\le
A_L^n\frac{(C_L\sqrt n)^p}{p!}
\exp\!\left[-a_L\alpha'\sum_i|p_i|^2
+B_Ln\alpha'|\xi|^2\right].}
\tag{22}
\]

The sum over \(0\le p\le R\) is bounded by

\[
\sum_{p=0}^{R}\frac{(C_L\sqrt n)^p}{p!}
\le e^{C_L\sqrt n}.
\tag{23}
\]

It can be absorbed into a fixed exponential in \(n\). Summing the at most \(2^{p+1}\) faces of one simplex changes only that exponential. Thus neither high odd degree nor the local simplex face count forces a new factorial beyond the established valence normalization.

These are the actual vertical forms. With vertical differentials first, put

\[
T_p\omega=\int_{\Delta^p}\Phi^*\omega.
\]

Fiberwise Stokes gives

\[
dT_p\omega
=(-1)^pT_p(d\omega)
+(-1)^{p-1}\sum_{i=0}^p(-1)^i
T_{p-1}^{\widehat i}\omega.
\tag{24}
\]

For a closed form, the rephasing \(K_p=(-1)^{p(p-1)/2}T_p\) gives \(dK_p=\sum_i(-1)^iK_{p-1}^{\widehat i}\), including the endpoint difference \(dK_1=\omega_1-\omega_0\). This is the same fiber-integration identity used in [Sen–Witten, equation (4.12)](https://arxiv.org/html/1504.00609).

For off-shell string-field inputs, \(d\omega\) is the BRST descent term and is generally nonzero. The first term in (24) must be kept. The construction provides a quantitative homotopy form, not a proof that every BRST-exact external state decouples before its boundary/contact terms are included.

For all-NS punctures, multiplying (22) by the canonical \(D_c/D_\gamma=e^{O_L(n)}\) factor from [the spectral estimate](string-spectral-factor.md) preserves the bound relative to the remaining WP tangent density. No mixed-Ramond spectral determinant statement is added.

## Exact scope of the remaining transition problem

The common disjoint family in (1) is a substantive geometric restriction. For \(p+1\) unrelated sampling nets, their union can contain \(O(n(p+1))\) disks, with collisions between different nets. Convex interpolation still preserves the normalized dual, the \(L^2\) bound, and the external ghost contraction, but its action is no longer the four-slot action on \(O(n)\) disjoint supports. Applying the present slot estimate to that union would give \(e^{C_Ln(p+1)}\), and \(1/p!\) does not reduce this to \(e^{C_Ln}\) when \(p\) is proportional to \(n\).

The vanishing total central charge cancels the cubic pole of the total-supercurrent OPE. It does not remove its stress-tensor simple pole or prove a positive auxiliary norm bound for arbitrary colliding smeared insertions. No cancellation of that kind was needed, or assumed, in (21). A common-net interpolation construction, a controlled replacement homotopy, or a new collision estimate remains necessary on unrelated chart intersections.

There is a second issue even if the common-net construction is solved. Bounds on each simplex correction do not bound the absolute sum over an arbitrarily refined Čech chain. The punctured WP volume controls a top-dimensional body integral; it does not control the sum of codimension-face volumes. On a mesh of size \(h\), the latter may grow as \(h^{-p}\). Compensating smallness of the transitions, or a suitably bounded geometric chain, is additional information.

The distinction already appears in one even dimension. Take a Berezinian density \(dx\,d\theta^1d\theta^2\) with lower coefficient \(f_0=1\) and top coefficient \(f_{12}=0\). Under

\[
x'=x+a_N(x)\theta^1\theta^2,
\qquad a_N(x)=\sin(Nx),
\tag{25}
\]

the shift has uniformly bounded coefficients, but the new top coefficient is

\[
f'_{12}=-a_N'(x)=-N\cos(Nx).
\tag{26}
\]

Its absolute integral on a fixed interval grows with \(N\), although the full Berezinian is unchanged and signed transgression cancels correctly. Replacing the derivative by an interval decomposition and vertical endpoint corrections gives \(O(N)\) bounded corrections instead. This does not obstruct a well-chosen physical cycle; it proves that bounded endpoint frames/primitives and the local estimate (22) alone cannot supply an absolute global gluing majorant.

The [smooth frame and sewing construction](string-frame-sewing.md) supplies bounded affine frames and local collar repair, while Ramond sewing has its additional odd gluing direction. The present result adds genuine finite vertical simplex forms, with their beta insertions, zero-mode bookkeeping, and exponential valence bound in a common family. The remaining global work is now a specific compatible interpolation and chain-size construction, rather than an unspecified nonlinear action or an unexplained factorial loss from vertical degree.
