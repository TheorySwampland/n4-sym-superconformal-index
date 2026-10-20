# Cubic contour norm for the full scalar kernel

Date: 2026-10-20. In a scalar phase window of the same size as the positive regulator, the full uncollapsed rational kernel has a useful contour estimate. Three rectangular Cauchy–Vandermonde determinants control its three-color interaction. On contours separated from the two scalar divisors by the regulator scale, its absolute norm costs only one regulator power per physical slot, even for arbitrary inherited clipping and a completely coupled source.

This is a bound for the actual full \(Q\)-kernel on the stated contours. It does not replace a polar residue or endpoint curtain by those contours. In particular, a punctured curtain whose clearance is sent to zero does not meet the hypothesis. The estimate supplies a direct norm for the free horizontal strata described below; the remaining affine residues and endpoint strata still require their own completion.

The source and Fourier sign are those of [damping-side exceptional prism](double-scalar-damping-prism.md). The different broad grouped-packet mechanism is developed in [four-cluster normal packet](double-scalar-four-cluster-normal-packet.md). Unlike an estimate for fused axis anchors, the present argument keeps every physical slot and every same-color vector zero before any residue.

## Physical chart and clearance

Let \(\omega\) be a primitive cube root. Write

$$
t=\omega e^\alpha,\qquad
u=\omega e^\gamma,\qquad
|\alpha|+|\gamma|\le C_0\delta,\qquad \delta>0.
\tag{1}
$$

The local logarithms are fixed. Let the physical alphabet have \(n_c\) slots in color \(c=0,1,2\), with

$$
z_{c,i}=v\omega^c e^{x_{c,i}},\qquad
M=n_0+n_1+n_2.
\tag{2}
$$

For each color, let \(\Gamma_c\) be a finite rectifiable contour union in \(|x|\le R\), where \(R\) is a sufficiently small fixed multiple of the available physical source width. Use its positive arc-length measure \(d\mu_c\), and write \(\ell_c=\mu_c(\Gamma_c)\). Orientation will be retained in the actual current; only the upper bound uses arc length.

Assume that for every cyclic pair \(c,c+1\), and every \(x\in\Gamma_c\), \(y\in\Gamma_{c+1}\),

$$
|y-x-\alpha|\ge g,\qquad
|y-x-\gamma|\ge g,\qquad
g\ge c_0\delta.
\tag{3}
$$

Indices are taken modulo three. These are conditions on the complete contour unions, not merely on a chosen configuration. Let \(\mathcal U\) be any measurable subset of \(\prod_c\Gamma_c^{n_c}\), including the actual inherited clipping, and let \(H\) be any bounded coupled function on that set.

The full scalar pair factor is

$$
Q_{t,u}(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)}.
\tag{4}
$$

For same-color slots, uniform local factorization gives

$$
|Q_{t,u}(e^{x-y})|\le C|x-y|^2.
\tag{5}
$$

For a cyclic pair, put \(d=y-x\). Substitution into (4) gives a bounded analytic unit times

$$
\frac{d+\alpha+\gamma}{(d-\alpha)(d-\gamma)}.
\tag{6}
$$

The unit bounds are uniform on the fixed small chart. The identity

$$
d+\alpha+\gamma=(d-\gamma)+(\alpha+2\gamma)
$$

and (1), (3) therefore imply

$$
|Q_{t,u}(\omega e^d)|
\le \frac{C}{|d-\alpha|}.
\tag{7}
$$

No division by \(\alpha-\gamma\) has occurred. In particular, (7) is uniform at color confluence. The regulator-sized phase window and the clearance are essential: if \(|\alpha+2\gamma|/g\) grows with \(M\), applying (7) independently to every pair would reintroduce an unwanted quadratic logarithm.

Combining all pair factors before estimating yields

$$
\left|\prod_{i<j}Q_{t,u}(z_i/z_j)\right|
\le e^{CM^2}
\prod_{c=0}^2
\left|
\frac{\Delta(x_c)\Delta(x_{c+1})}
{\prod_{i=1}^{n_c}\prod_{j=1}^{n_{c+1}}
(x_{c+1,j}-x_{c,i}-\alpha)}
\right|.
\tag{8}
$$

Every same-color Vandermonde occurs twice on the right. This is why the factorization is available for the uncollapsed physical alphabet.

## Rectangular determinant norm

For a pair of color contours with populations \(a,b\), denote its rational factor in (8) by \(D_{a,b}(x,y)\). If \(a\ge b\), put \(k=a-b\). The rectangular Cauchy–Vandermonde identity writes \(D_{a,b}\), up to a sign and a harmless interchange of the two contours, as the determinant with \(k\) polynomial columns

$$
1,x,\ldots,x^{k-1}
$$

and \(b\) Cauchy columns \((y_j-x-\alpha)^{-1}\). This identity remains valid on complex contours.

Put \(d\nu_a=d\mu^{\otimes a}/a!\) and \(d\nu_b=d\mu'^{\otimes b}/b!\). Let \(G_k\) be the Gram matrix of the \(k\) polynomial columns in \(L^2(\mu)\), and let \(T\) be the Cauchy integral operator between the two one-variable contour spaces. Andréief and the Gram Schur complement give

$$
\int |D_{a,b}|^2\,d\nu_a\,d\nu_b
=\det G_k\,
e_b(T^*\Pi_k^\perp T).
\tag{9}
$$

Here \(\Pi_k^\perp\) projects off the polynomial columns. If their Gram matrix is singular, (9) follows by a limiting argument; the bound below is unaffected. For \(a<b\), exchange the roles of the two contours.

Hadamard's inequality and the Cauchy clearance give

$$
\det G_k\le \ell_{\rm large}^{\,k}R^{k(k-1)},
\qquad
\|T\|_{\rm HS}^2\le \frac{\ell_0\ell_1}{g^2}.
\tag{10}
$$

Since \(e_b(A)\le(\operatorname{Tr}A)^b/b!\) for a positive trace-class operator,

$$
\boxed{
\|D_{a,b}\|_{L^2(\nu_a\otimes\nu_b)}
\le
\frac{
\ell_{\rm large}^{\,|a-b|/2}
R^{|a-b|(|a-b|-1)/2}
(\ell_0\ell_1)^{\min(a,b)/2}}
{g^{\min(a,b)}\sqrt{\min(a,b)!}}.
}
\tag{11}
$$

The size of the determinant can be quadratic in the total pair count, but its regulator exponent is only \(\min(a,b)\).

## Three-color estimate

Let \(X_c=\Gamma_c^{n_c}\) with measure \(d\nu_c=d\mu_c^{\otimes n_c}/n_c!\). View \(|D_{n_c,n_{c+1}}|\) as the kernel of an operator between the corresponding \(L^2(X_c)\) spaces. The cyclic integral is the trace of the product of these three nonnegative kernels. The Hilbert–Schmidt inequality gives

$$
\int
|D_{01}D_{12}D_{20}|\,
d\nu_0\,d\nu_1\,d\nu_2
\le
\|D_{01}\|_{\rm HS}
\|D_{12}\|_{\rm HS}
\|D_{20}\|_{\rm HS}.
\tag{12}
$$

One may prove this directly by two applications of Cauchy–Schwarz, or by using that the product of two Hilbert–Schmidt operators is trace class and that the third operator's norm is at most its Hilbert–Schmidt norm. Positivity permits Tonelli without any cancellation assumption.

For a concise bound, put

$$
\ell=\max(1,\ell_0,\ell_1,\ell_2),\qquad
R_+=\max(1,R),\qquad
B=\sum_{c=0}^2\min(n_c,n_{c+1}).
$$

The three powers of \(\ell\) in (11) sum to \(M\). Also

$$
B\le M,\qquad
\frac12\sum_c
|n_c-n_{c+1}|\bigl(|n_c-n_{c+1}|-1\bigr)
\le CM^2.
\tag{13}
$$

Equations (8), (11), and (12) prove, for \(0<g\le1\),

$$
\boxed{
\frac1{\prod_c n_c!}
\int_{\mathcal U}
|H|
\left|\prod_{i<j}Q_{t,u}(z_i/z_j)\right|
\prod_i |dx_i|
\le
\|H\|_\infty\,
e^{CM^2}R_+^{CM^2}\ell^M g^{-B}
\le
\|H\|_\infty\,
e^{CM^2}R_+^{CM^2}\ell^M g^{-M}.
}
\tag{14}
$$

Restricting to \(\mathcal U\) only decreases the positive integral. Thus no clipping face has been removed as an identity, and no factorization of \(H\) is needed. Constants from logarithmic measure and the bounded physical Cartan factor can be included in \(e^{CM^2}\).

For \(M=O(D)\), \(g\asymp N^{-A}\), \(\ell\le C(D+1)\), and fixed \(R\), the logarithm of the additional norm allowance is

$$
O(D^2)+O(D\log N)+O(D\log(D+1)).
\tag{15}
$$

There is no \(D^2\log N\) loss. Restoring labeled conventions instead of the displayed factorial normalization changes the allowance by at most \(O(D\log(D+1))\).

The same proof has a broader clearance formulation. The separate scale \(\delta\) was used only to bound \((|\alpha|+|\gamma|)/g\). Thus (14) also holds whenever

$$
|\alpha|+|\gamma|\le C_1 g
\tag{16}
$$

and both actual scalar clearances are at least \(g\). In particular, \(g\asymp\beta\) gives a direct \(e^{CM^2}\beta^{-M}\) norm on suitable separated color contours throughout an \(O(\beta)\) cubic phase neighborhood. The existence of those contours as a free stratum is distinct from an identity replacing the remaining relative current by them.

## A physical free-stratum realization

All heights in this section use logarithmic radial units. The corresponding additive original-root height differs by the fixed factor \(2\pi\); this factor is included when implementing the damping direction.

For the standard exterior radii

$$
\operatorname{Re}\alpha=\delta,\qquad
\operatorname{Re}\gamma=2\delta,
\tag{17}
$$

one explicit contour union is a collection of horizontal logarithmic segments with real parts

$$
b+3j\delta,\qquad 0\le j\le J_0.
\tag{18}
$$

The imaginary parts range in the small color arcs. For any two segments in the same block, their real-part difference is \(3k\delta\). Its distances from \(\delta\) and \(2\delta\) are at least \(\delta\), so (3) holds with \(g=\delta\). A fixed number of blocks separated by more than \(C J_0\delta\) also satisfies the same condition. The total logarithmic width is \(O(J_0\delta)\), and the total contour length is \(O((J_0+1)R)\).

For \(J_0=O(D)\), these contours fit the already available physical tube when \(D\delta\ll\beta\). They can describe the free horizontal pieces of a one-sided label-dependent translation: its terminal heights may be selected on these separated levels, with fixed block shifts for the different starting horizontal paths. When the original-root coordinates retain their damping sign, the original Fourier exponential has modulus at most one and can be included in \(H\) without additional Fourier cost.

There is also a broad geometric example for (16). Take color-zero horizontal levels \(b\) and \(b+3a\), color-one level \(b+a\), and color-two level \(b+2a\), where \(a\asymp\beta\) and \(2\delta<a/4\). Every heterocolor real-part difference has magnitude at least \(a\). Its distances from the two radial shifts in (17) are at least \(3a/4\). The entire union has width \(3a=O(\beta)\), independent of \(M\). Thus (14) applies with \(g\asymp\beta\) when the scalar phase offset is \(O(\beta)\). A common reversal of the level order gives the same clearance for the opposite Fourier sign. This describes a cleared free contour class; it does not remove the pole and endpoint terms incurred in reaching it.

These broad levels admit a concrete choice of the actual translation. Take disjoint plateau neighborhoods of the three light arcs, containing the relevant angular patches. Choose one smooth periodic nonnegative height function which has values \(b,b+a,b+2a\) on those neighborhoods. Use this same function on both sides of every inherited angular cut. Set the retained original-root \(B_\sigma\) roof height to \(3a\), and translate each exposed original root by \(b\) in its damping direction. Its free \(A\) and \(B_\sigma\) horizontal pieces then have heights \(b\) and \(b+3a\). Translate a free auxiliary according to the global angular height function. Its known initial radial offset may either remain as an \(O(D\delta)\) error in the target levels, or be subtracted from its increment to reach the exact levels. In the latter case choose \(b\) above every adverse initial offset, so all increments are positive. This prescription is tied to the physical initial circle and is identical in adjacent sector descriptions.

The construction is a choice of transport, with the same complete punctured-prism identity as before. Define the periodic function using the physical angle relative to the held-fixed mean, so the mean identification uses the same map. Radial motion preserves each physical angle. Therefore it does not move an angular indicator or an inherited clipping inequality through the contour, and adjacent cut-face prisms still cancel with their inherited opposite orientations. At a merger, all constituent slots move with their surviving representative's positive increment; they are not reassigned separate color heights. A component anchored at a retained root stops on its inherited \(B_\sigma\) path. Thus the previously proved Fourier sign remains valid. All actual endpoint curtains, transition-arc terminal pieces, and crossed pole or corner terms remain in the current.

Choose the constants with \(b+5a+O(D\delta)\) smaller than the spare physical source width. The source-width proof then applies unchanged: every constituent differs from its representative by only \(O(D\delta)\), and each representative follows one initial path with one bounded positive translation or the stopped \(B_\sigma\) path. On the all-plateau, unmerged free terminal subdomain, the level errors reduce the clearance only to \(g\ge a-O(D\delta)\). For \(D\delta\ll a\), equation (14) therefore bounds this actual subdomain by \(e^{CM^2}\beta^{-M}\) times its original source norm and normalization allowances. This statement includes its inherited clipping and its original damping Fourier phase.

These examples do not claim that every term of the damping prism is free or horizontal. A captured component retains its scalar relations, and an endpoint curtain has a continuous height coordinate. Neither may be replaced by (18), or by the broad color levels, without the corresponding pole and boundary terms. Thus (14) controls the actual free horizontal strata satisfying the stated clearance. It does not bound an infinitesimal polar tube, a fused residue coefficient, or the full relative current.

The distinction gives a concrete division of the remaining work. The dense full-\(Q\) interaction is controlled on free strata whose actual clearance is at least a constant multiple of the scalar cubic offset, with arbitrary original source and clipping. The obstruction is concentrated in the actual polar and endpoint completion, and in strata whose clearance is much smaller than that offset. Those require a coherent affine grouping or another full-kernel argument before this norm can be used.
