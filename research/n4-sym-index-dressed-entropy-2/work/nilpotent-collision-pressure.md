# Nilpotent slice pressure and the remaining gauge descent

Date: 2026-10-28. Seventh analytic batch. Status: exact local Euler factor and evaluated original-cohomology image bound, awaiting independent review. The unit entry, current report, and sixth-batch collision notes were reread. The benchmark entropy and the universal proposition remain unresolved.

The nilpotent calculation gives three concrete results. The full unprojected Slodowy-slice complex has an explicit signed Euler factor, with all derivative modes and nonlinear differentials retained. Its actual restriction image from the original cohomology has zero local and complete Gaussian rate when the nilpotent centralizer dimension is \(o(N^2/\log N)\), including every scalar normal order. Separately, the image of evaluation at nilpotent matrices with centralizer dimension at most \(N^2/10\) has benchmark error below \(6.05\), and full Gaussian error below \(6.073\) for \(\kappa\ge16\).

These statements preserve the original four integer charges. They distinguish a Jordan partition from an eigenvalue multiplicity, and they do not equate the slice image, the whole orbit contribution, or a completed scalar-string term. The exact local Euler factor is that of the unprojected target; it is not the signed character of its image from the original invariant cohomology.

The all-normal kernel can be made flavor invariant at only a polynomial cost. It can therefore be intersected with the sixth-batch collision/flavor remainder without changing that remainder's error caps. This is an evaluated strengthening of the exact retained target, not a new estimate of its benchmark signed entropy.

## Jordan structure and original charge

Use the original relative complex \(C_N=S_N^{SL_N}\), with \(S_N\) the full matrix coefficient superalgebra, and put \(H_N=H(C_N)\). Its exact signed character is the specified \(SU(N)\) index:

\[
c_N(a)=\operatorname{sdim}(H_N)_a.
\tag{1}
\]

Choose the constant scalar \(\Phi=\phi^1(0)\), and a nilpotent matrix \(e_\lambda\) of Jordan type \(\lambda\vdash N\). Its traceless centralizer dimension is

\[
c_\lambda
=\dim\mathfrak{sl}_N^{e_\lambda}
=\sum_j(\lambda'_j)^2-1
=\sum_{a,b}\min(\lambda_a,\lambda_b)-1.
\tag{2}
\]

For the principal partition \((N)\), \(c_\lambda=N-1\); for the zero matrix, of partition \((1^N)\), \(c_\lambda=N^2-1\). Both have one scalar eigenvalue of multiplicity \(N\). Thus eigenvalue multiplicity alone does not distinguish their local deformation size.

All letters except \(\Phi\) have positive transverse degree

\[
D(a)=a_2+a_3+a_4\ge1.
\tag{3}
\]

In a Jordan basis, scalar scaling can be compensated by diagonal color conjugation so that \(e_\lambda\) is fixed. On the original invariant domain this inner conjugation acts trivially. The resulting restriction map therefore preserves the original integer four-charge grading; it does not replace that grading by a different Kazhdan or Rees grading.

The [slice companion](nilpotent-derived-slice.md) gives an integer choice explicitly. Each positive-\(D\) target monomial has scalar charge bounded below by

\[
a_1\ge-(N-1)D.
\tag{4}
\]

The coordinates of a Slodowy slice \(\mathcal S_\lambda=e_\lambda+\mathfrak g^{f_\lambda}\) have positive integer scalar weights between \(1\) and \(N\). At fixed original charge, their total weight is consequently at most \(a_1+(N-1)D\). This makes every charge piece finite, even though a whole physical-grade piece of the unrestricted target need not be finite.

Polynomial and formal scalar slices have the same fixed-charge pieces in this completion. In particular, the proof retains all scalar normal orders without introducing an undefined degree-zero localized Euler series.

## Actual slice restriction

Because \(Q\Phi=0\), substitution \(\Phi=e_\lambda+s\), \(s\in\mathfrak g^{f_\lambda}\), defines an actual dg map

\[
\rho_\lambda^{\mathcal S}:
C_N\longrightarrow B_{N,\lambda},
\tag{5}
\]

where \(B_{N,\lambda}\) leaves every other matrix coefficient letter unprojected and retains the full differential. Substitution \(s=0\) gives the nilpotent-fibre map \(\rho_\lambda^0\).

Leaving the target unprojected is deliberate. The domain already has the exact original gauge invariance, so (5) induces a genuine quotient of its cohomology. A constant nilpotent centralizer is neither assumed reductive nor substituted for the gauge group.

Two finite filtrations give the dimension estimate:

* At the fibre, the number of positive-\(D\) letters is bounded by \(D\). Its linear differential consists of the complete \(\operatorname{ad}_{e_\lambda}\) pairs. Their kernel and cokernel each have dimension \(c_\lambda\); the nonlinear terms act on later pages.
* On the slice, the scalar-coordinate ideal has finite filtration length at every original charge by (4). Its first cohomology page is the polynomial scalar slice times the complete nonlinear fibre cohomology.

No spectral-sequence collapse or formality is asserted. The first pages supply upper dimension bounds, while all subsequent differentials are retained.

Define

\[
F(t)=8\sum_{m\ge1}\frac{t^m}{m(1-t^m)^2},
\qquad
F(e^{-\beta})\le\frac{8\zeta(3)}{\beta^2}.
\tag{6}
\]

For \(0<r<1\) and \(t r^{-(N-1)}<1\), the resulting complete bound is

\[
\boxed{
\sum_a\dim H(B_{N,\lambda})_a\,
r^{a_1}t^{D(a)}
\le
(1-r)^{-c_\lambda}
\exp\!\left[
c_\lambda F\!\left(t r^{-(N-1)}\right)
\right].}
\tag{7}
\]

The scalar factor in (7) contains every normal order. The exponential contains every derivative mode and the full scalar Laurent tail. It follows from an ordinary dimension bound for the actual target, not from replacing the original signed coefficient by a positive saddle.

## Exact completed local Euler factor

Let \(A_\lambda(x)\) be the compensated character of the kernel of \(\operatorname{ad}_{e_\lambda}\), and let \(B_\lambda(x)\) be \(x\) times its cokernel character. The latter is the character of the scalar slice coordinates. Their exact relation is

\[
B_\lambda-A_\lambda
=(x-1)\chi_{\mathrm{adj}}^{\mathrm{comp}}.
\tag{8}
\]

Put

\[
\mathcal C=\frac{(1-u)(1-v)}{(1-p)(1-q)},
\qquad pq=xuv.
\tag{9}
\]

The complete fibre virtual alphabet and full slice virtual alphabet are, respectively,

\[
(B_\lambda-A_\lambda)(\mathcal C-1),
\qquad
A_\lambda+(B_\lambda-A_\lambda)\mathcal C.
\tag{10}
\]

The finite-charge Euler identity therefore gives

\[
\boxed{
\begin{aligned}
\operatorname{sch}H(B_{N,\lambda}^{(0)})
&=\operatorname{PE}\!\left[
(B_\lambda-A_\lambda)(\mathcal C-1)\right],\\
\operatorname{sch}H(B_{N,\lambda})
&=\operatorname{PE}\!\left[
A_\lambda+(B_\lambda-A_\lambda)\mathcal C\right].
\end{aligned}}
\tag{11}
\]

Every coefficient is interpreted in the finite \((a_1,D)\) completion described above. In particular, (11) retains the nonlinear fibre and normal couplings: their differential preserves the exact Euler coefficient.

For the principal nilpotent in \(\mathfrak{sl}_N\),

\[
A_{(N)}=\sum_{r=1}^{N-1}x^{-r},
\qquad
B_{(N)}=\sum_{r=2}^{N}x^r.
\tag{12}
\]

Thus (11) is an explicit nonzero local factor with only a rank-linear surviving alphabet. Formula (7) evaluates its completed coefficient upper rate as zero, and also bounds the actual image from \(H_N\). For this image the proof uses the ordinary dimension bound; the signed cancellation in the entire target alone would not bound an arbitrary signed subspace.

The equality between (2) and the scalar-string endpoint-mass formula is an equality of numerical combinatorial expressions. No map identifies (11) with a selected completed scalar-string current. Such an identification is not used.

## All normal orders at small centralizer

Let \(\Lambda_N\) be any family of Jordan partitions with \(c_\lambda\le m_N\). Define the exact common image

\[
V_N^{\mathcal S}
=\operatorname{im}\left[
H_N\longrightarrow
\bigoplus_{\lambda\in\Lambda_N}H(B_{N,\lambda})
\right],
\qquad
K_N^{\mathcal S}=\bigcap_{\lambda\in\Lambda_N}
\ker H(\rho_\lambda^{\mathcal S}).
\tag{13}
\]

These form a short exact sequence in each original charge. There are at most \(2^{N-1}\) partition types, so (7) bounds the ordinary dimension of their common image by

\[
\boxed{
\sum_a\dim(V_N^{\mathcal S})_a\,r^{a_1}t^{D(a)}
\le
2^{N-1}(1-r)^{-m_N}
\exp\!\left[
m_NF\!\left(t r^{-(N-1)}\right)
\right].}
\tag{14}
\]

The direct sum only bounds the image; it does not define independently counted stratum contributions.

Set \(r_N=e^{-1/N^2}\). If

\[
m_N=o(N^2/\log N),
\tag{15}
\]

then the logarithm of the right side of (14) is \(o(N^2)\) for every fixed \(t<1\). The scalar Cauchy weight at quadratic charge costs only \(O(1)\). The transverse weight costs \((-\log t)D(\alpha)N^2\), which vanishes after letting \(t\uparrow1\). Consequently the complete signed image has both original local rates zero.

For the Gaussian, use
\(w_N=(N^{-2},\beta,\beta,\beta)\), \(\beta=-\log t\), and

\[
\sup_a\left[
w_N\cdot a-\frac{\kappa}{N^2}|a-N^2\alpha|_2^2
\right]
=N^2\left[
w_N\cdot\alpha+\frac{|w_N|_2^2}{4\kappa}
\right].
\tag{16}
\]

Equation (14) bounds the complete weighted \(\ell^1\) norm, hence the weighted \(\ell^2\) norm. First take \(N\to\infty\) at fixed \(\beta\), then \(\beta\downarrow0\). This proves zero error rate at every fixed \(\kappa>0\), with no charge-tail cutoff. The exact quotient sequence in (13) therefore yields

\[
\boxed{
s_\pm(\alpha)=s_\pm^{K^{\mathcal S}}(\alpha),
\qquad
G_{N,\kappa}(\alpha)-G_{N,\kappa}^{K^{\mathcal S}}(\alpha)
\longrightarrow0.}
\tag{17}
\]

This holds through all integer ranks. For example, one can take
\(m_N=\max\{N-1,\lfloor N^2/(\log(N+1))^2\rfloor\}\). The selected family includes the principal nilpotent and many other long-block partitions. No assertion that the common kernel is precisely support on the complementary Jordan types is made.

## Flavor-invariant kernel

The map (5) singles out \(\Phi_1\), so its kernel need not itself be invariant under the full flavor \(GL_3\). This can be remedied with a proved polynomial loss.

Define

\[
\widetilde K_N^{\mathcal S}
=\bigcap_{g\in GL_3}gK_N^{\mathcal S}.
\tag{18}
\]

This is the largest flavor-invariant subspace contained in \(K_N^{\mathcal S}\). It is also invariant under spin difference, and is homogeneous in the original four-charge grading.

Here is the required finite-dimensional lemma. At fixed physical grade \(j\) and spin difference \(v\), let \(V\) be a polynomial \(GL_3\)-representation, and let \(\rho:V\to W\) have image dimension \(d\). Put \(U=\operatorname{im}\rho^*\subset V^*\). The dual of
\(V/\bigcap_g\ker(\rho\circ g)\) is the span of the translates of \(U\). Writing
\(V=\bigoplus_\mu V_\mu\otimes M_\mu\), the algebra generated by the flavor action has dimension at most \(\sum_\mu(\dim V_\mu)^2\). Therefore

\[
\dim V/\bigcap_g\ker(\rho\circ g)
\le d\sum_\mu(\dim V_\mu)^2.
\tag{19}
\]

For the physical complex, all flavor representations are polynomial: the derivative \(z_-\) transforms by \(\det V\) after \(q=x_1x_2x_3/p\), and all scalar exterior powers are polynomial. Each representation occurring at physical grade \(j\) has total flavor degree at most \(j\). At fixed \(j,v\), this degree is fixed. The elementary bounds
\(\#\{\mu\}\le(j+1)^2\) and \(\dim V_\mu\le(j+2)^3\) imply

\[
\boxed{
\dim(H_N/\widetilde K_N^{\mathcal S})_{j,v}
\le(j+2)^8\dim(V_N^{\mathcal S})_{j,v}.}
\tag{20}
\]

Summing over spin difference preserves the same polynomial factor.

To transfer (20) to complete tails, observe that every original coefficient letter obeys
\(0\le a_1\le j/2\) and \(0\le D\le j/2\). For a fixed \(t=e^{-\eta}<1\), (14) therefore gives

\[
\sum_{j\le L}\dim(V_N^{\mathcal S})_j
\le C_{N,\eta}
\exp\!\left[\frac{\eta+N^{-2}}2L\right],
\qquad
\log C_{N,\eta}=o(N^2)
\tag{21}
\]

under (15). The left side concerns the original image, so these support inequalities are valid even though the unrestricted target has negative scalar weights. Combining (20) and (21), then summing against \(e^{-\eta j}\), gives

\[
\boxed{
\log\sum_a
\dim(H_N/\widetilde K_N^{\mathcal S})_a
e^{-\eta j(a)}
=o(N^2)}
\tag{22}
\]

for every fixed \(\eta>0\). The convergent polynomially weighted geometric sum contributes only a constant depending on \(\eta\).

The local rate is at most \(\eta j(\alpha)\). Completing the square for \(j\), whose coefficient vector has squared norm \(21\), bounds the full Gaussian rate by
\(\eta j(\alpha)+21\eta^2/(4\kappa)\). Letting \(\eta\downarrow0\) proves that the quotient in (22) has zero local and complete Gaussian rate. Thus (17) also holds with \(K_N^{\mathcal S}\) replaced by its flavor-invariant core (18).

The flavor saturation proof was coordinated with the representation-theory route. It uses only the finite representation algebra estimate (19), not a positivity or parity theorem.

## A fixed-fraction fibre estimate

The [local-algebra companion](nilpotent-local-algebra.md) additionally evaluates the actual common image of the maps \(\rho_\lambda^0\) for

\[
c_\lambda\le N^2/10.
\tag{23}
\]

The companion denotes the full matrix centralizer dimension by \(c_\lambda+1\). Its generator count is twice the traceless dimension used here, so its complete norm proof applies directly to (23).

This fibre estimate omits the scalar normal variables, but retains the complete nonlinear fibre complex and all derivative modes. At \(t=1/2\), put

\[
H(t)=4\sum_{m\ge1}\frac{t^m}{m(1-t^m)^2}
=\frac12F(t).
\tag{24}
\]

The first three terms and a geometric tail bound give

\[
H(1/2)
\le8+\frac89+\frac{32}{147}+\frac{32}{225}
=\frac{101968}{11025}<\frac{37}{4}.
\tag{25}
\]

The fibre common image \(V_N^0\) has a complete weighted norm bounded by
\(2^{N-1}\exp[2(N^2/10)H(1/2)]\) at scalar modulus one. This is a convergent transverse series in finite scalar Laurent polynomials at each \(D\). Hence

\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_N
L^{V^0}_{N,\epsilon}(\alpha_*)
<6\log2+\frac{37}{20}
<\frac{121}{20}=6.05.}
\tag{26}
\]

Its full Gaussian cap is

\[
\boxed{
\limsup_NG^{V^0}_{N,\kappa}(\alpha_*)
<
\frac{121}{20}+\frac{147}{400\kappa}
<6.073<S_*,
\qquad\kappa\ge16.}
\tag{27}
\]

The constants use \(\log2<7/10\) and the squared norm \(3\) of the transverse functional \(D\). The exact bound in (26) is stronger than its convenient rational cap.

Equations (26)–(27) concern an actual quotient of the original cohomology. They do not say that cohomology supported on these Jordan types is exhausted by fibre evaluation. The full normal-order statement is (14)–(17), with the stricter centralizer scale (15).

## Compatibility with the retained target

Let \(\mathcal J_N^{(6)}\) be the sixth-batch common subspace with joint-collision support, high normal complexity, and the high effective flavor-depth projection. Its quotient has benchmark local error below \(6.071\), and full Gaussian error below \(6.082\) for \(\kappa\ge16\), as recorded in [macroscopic-collision-geometry.md](macroscopic-collision-geometry.md) and [signed-character-lower.md](signed-character-lower.md).

Let \(K_N^0\) be the common kernel of the fibre maps selected in (23). Define

\[
\mathcal J_N^{(7)}
=
\mathcal J_N^{(6)}
\cap K_N^0
\cap\widetilde K_N^{\mathcal S}.
\tag{28}
\]

There is an exact injection

\[
H_N/\mathcal J_N^{(7)}
\hookrightarrow
H_N/\mathcal J_N^{(6)}
\oplus H_N/K_N^0
\oplus H_N/\widetilde K_N^{\mathcal S}.
\tag{29}
\]

Thus the actual combined signed error still has

\[
\boxed{
\text{local benchmark cap}<6.071,
\qquad
\text{complete Gaussian cap}<6.082
\quad(\kappa\ge16).}
\tag{30}
\]

The new remainder retains all the sixth-batch conditions and, in addition, vanishes under every selected small-centralizer nilpotent-fibre restriction and under every flavor translate of every selected full normal slice restriction. This is a statement about exact cohomology maps, not a decomposition into positive orbit contributions.

The fixed-fraction fibre kernel need not be flavor invariant. Intersecting it after the high-depth projection nevertheless leaves the resulting subspace inside that projection, so no high-depth condition is lost. The all-normal kernel (18) is flavor invariant by construction.

It has not been established that the new quotient is nonzero on the sixth-batch torsion remainder. In particular, a free all-mode model over the principal Kostant base could make that restriction vanish already on all discriminant torsion; no such model is proved here. The new evaluated image theorems and exact maps remain valid without assuming their nontriviality on that remainder.

## Why the local Euler factor is not yet the answer

A full signed Jordan-stratum contribution requires gauge descent and extension across orbit boundaries. These are not supplied by (11).

The failure of a constant-centralizer substitution is explicit already in rank two. For

\[
\Phi=e+c f=
\begin{pmatrix}0&1\\c&0\end{pmatrix},
\tag{31}
\]

the centralizer of \(e\) does not preserve the slice. The actual regular stabilizer family is

\[
J_c=\{a\mathbf1+b\Phi:a^2-cb^2=1\},
\tag{32}
\]

whose connected fibre changes from additive at \(c=0\) to multiplicative at \(c\ne0\). The formal logarithm

\[
\frac{\operatorname{arsinh}(\sqrt c\,b)}{\sqrt c}
=b-\frac{cb^3}{6}+\cdots
\tag{33}
\]

contains infinitely many terms of the same compensated scalar weight when \(c\) has weight two and \(b\) weight minus one. Thus the finite-charge matter-slice argument does not automatically justify the analogous gauge-descent completion.

The maps (5) avoid that problem for the image upper bound: they retain the original gauge-invariant domain and forget projection only in the target. But forgetting projection can make an original class exact in the target, and the whole target's Euler character can cancel differently from its image. Neither the explicit factor (11) nor its small-centralizer pressure is an original-index lower bound.

The required next step is therefore specific: construct the correct varying-stabilizer descent with a controlled original-charge completion and orbit-boundary extension, or bound the signed kernel left by (28) directly. No finite-\(W\), ordinary DT, framed DT, or fixed-centralizer invariant has been substituted for that task.

## Source and scope

* [nilpotent-derived-slice.md](nilpotent-derived-slice.md) proves the charge-preserving polynomial/formal slice map, finite normal filtration, exact target Euler factor, complete norm bound, and all-normal rate transfer. It records the precise limited use of the primary Gan–Ginzburg slice theorem.
* [nilpotent-local-algebra.md](nilpotent-local-algebra.md) proves the full nilpotent fibre contraction and fixed-fraction original-cohomology image bound.
* [macroscopic-collision-geometry.md](macroscopic-collision-geometry.md) and [signed-character-lower.md](signed-character-lower.md) supply the previously controlled common subspace.
* Equations (18)–(22) give the new flavor-invariant saturation and its full-tail bound. Equations (28)–(30) combine the exact maps without an overlap assumption.

No unchanged proof was rerun and no numerical search was used. The strongest evaluated upper bound for the complete benchmark coefficient array remains \(8.133312\), with no matching benchmark lower bound. The signed entropy of the retained macroscopic collision kernel remains unevaluated.
