# Local obstruction to a modular orbifold pullback

Date: 2026-10-22. The actual soft projective connection cannot be a finite meromorphic pullback of the modular orbifold's uniformizing projective structure. Its moving puncture has exponent difference one and nonidentity parabolic monodromy, a local combination that such a pullback cannot produce. The usual faithful Fuchsian grafting classification also does not apply to the actual representation.

These observations block the proposed modular uniformization shortcut. They concern an ordinary finite meromorphic pullback of the uniformizing projective structure; they do not exclude more general gauge or branched projective constructions, or more general real-projective decompositions. They do not prove that the remaining contacts lie on the real slit. No new contact count is claimed.

## Actual local developing map

For the canonical soft connection,

$$
(pY')'=\frac{h}{t-m}Y,
\qquad p=t(1-t),\qquad h\ne0.
$$

The scalar gauge \(\psi=\sqrt p\,Y\) gives

$$
\psi''+Q(t)\psi=0,\qquad
Q(t)=\frac1{4t^2(1-t)^2}
-\frac{h}{t(1-t)(t-m)}.
\tag{1}
$$

Its exponent differences are \(0,0,1,1\) at \(0,1,m,\infty\). The ratio of two solutions is unchanged by the scalar gauge.

Put \(w=t-m\), \(p_0=m(1-m)\ne0\). The two local scalar solutions can be normalized as

$$
Y_{\rm reg}=w+O(w^2),\qquad
Y_{\rm log}=1+\frac h{p_0}w\log w+O(w).
$$

Indeed the coefficient of \(w^{-1}\) in the equation for the second solution forces the displayed logarithmic coefficient. Their ratio is

$$
\boxed{
\operatorname{dev}(w)=\frac1w+
\frac h{p_0}\log w+O(1).
}
\tag{2}
$$

The logarithmic coefficient is nonzero. Analytic continuation adds \(2\pi i h/p_0\) to this developing coordinate, so the local projective monodromy is a nonidentity parabolic. Its exponent difference one is therefore not an apparent singularity with identity monodromy.

In a modular real frame, send this parabolic fixed point to infinity by a real fractional-linear transformation. Formula (2) then has a nonzero complex multiple of \(1/w\) as its leading term and a nonzero real translation as its monodromy. On a slit punctured neighborhood, the pole term dominates the logarithm and takes values on both sides of the real axis. Real-curve crossings consequently occur at ordinary points arbitrarily near the puncture. The developing map is locally univalent at such points, since its derivative has leading term \(-1/w^2\).

## Finite pullback cannot reproduce this local type

The modular orbifold has two elliptic points, of orders two and three, and one cusp. Consider a meromorphic map to its compactified underlying sphere, with finite local ramification order \(e\ge1\) at a source point.

* Above an ordinary point, the local developing coordinate is a holomorphic coordinate composed with \(w\mapsto w^e\). The exponent difference is \(e\), and the local projective monodromy is the identity.
* Above an elliptic point of order \(k\in\{2,3\}\), it is locally a holomorphic function of \(w^{e/k}\). The exponent difference is \(e/k\), and the local monodromy is finite. If the exponent difference is one, the monodromy is the identity.
* Above the cusp, it is a nonzero multiple of \(\log(w^e)\), up to a holomorphic term and a fractional-linear change. The exponent difference remains zero, and the local monodromy is parabolic.

These local descriptions prove directly that exponent difference one with nonidentity parabolic monodromy is impossible in a finite meromorphic pullback. Formula (2) therefore obstructs such a pullback at the moving puncture alone. A rational or Belyi-type modular pullback is a special case and is likewise excluded.

The obstruction uses the actual projective structure fixed by (1). An integer exponent shift or a modification of the developing structure would change the problem; the trivial nilpotent canonical bundle does not authorize such a change.

## Why composing with the modular invariant does not repair it

The modular invariant is defined on the upper half-plane and is invariant under the modular group; see [DLMF §23.15](https://dlmf.nist.gov/23.15). This invariance makes a composition single-valued where the developing image stays in that domain. It does not provide a meromorphic extension through a real-curve crossing.

To see the local obstruction, choose an ordinary crossing where the developing map is univalent. Its real preimage arc maps onto an open real interval. Rational modular cusps are dense in that interval. At each rational cusp, the modular transformation taking that cusp to infinity and the cusp Laurent expansion show that the invariant diverges when approached vertically from the upper half-plane. The cusp expansion is recorded in [DLMF §23.17(ii)](https://dlmf.nist.gov/23.17#ii).

If the composition had a meromorphic extension across the arc, every such cusp preimage would have to be a pole. Those preimages form a nondiscrete subset of an ordinary neighborhood, which is impossible for a meromorphic function. Thus the actual real-curve crossings block a global meromorphic composition with the modular invariant. Defining a separate reflected invariant on the lower half-plane does not remove this obstruction across the intervening arc.

## Faithful grafting hypothesis

For the actual target, the projective image of the central-pair word has trace one in the determinant-one lift. Its eigenvalues are \(e^{\pm i\pi/3}\), so its cube is \(-I\) and its projective order is three. The corresponding product of peripheral generators is a nontrivial infinite-order word in the fundamental group of the four-punctured sphere. Its cube is therefore a nontrivial kernel element of the projective representation.

The image group is modular, but the surface-group representation is not faithful. This distinction matters: the standard Goldman grafting classification for Fuchsian holonomy assumes a discrete faithful representation. Those hypotheses and the resulting grafting statement are stated explicitly in [Baba, §1.1, Theorem 1.2](https://msp.org/gt/2015/19-6/gt-v19-n6-p05-s.pdf#page=3). That theorem is formulated for closed surfaces of genus at least two, so the punctured and resonant endpoint setting here is an additional hypothesis mismatch.

This does not assert that every theorem about grafting or real holonomy requires faithfulness. It identifies why the standard classification does not yield a conclusion for this representation. Applying a more general decomposition theorem would require its own hypotheses and a treatment of the pole-plus-log ends in (2).

The canonical trivial bundle and the opposite residue pairs already enter the derivation of (1)–(2); they do not turn these ends into ordinary uniformizing cusps. Consequently neither the finite modular pullback route nor the cited faithful grafting theorem forces the remaining actual soft contacts onto the real slit.
