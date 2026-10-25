# Relative strain of the cell derivative corrector

Date: 2026-10-25. Differentiating the frozen cell family gives a physical optical displacement of order \(N^{-1}\), with endpoint envelope \(1/[N\log^2(N/|a|)]\). Its complete force on a growing seam block is bounded. Exact seam continuation therefore changes it by only \(O_M(R/[N\log^2N])\), whose relative microscopic strain tends to zero. This avoids estimating seam strain from the global maximum displacement.

For a sufficiently small forcing amplitude \(\epsilon\), the exterior optical displacement can also be followed by an exact nonlinear seam solve. The reduced exterior force has a maximum-norm Taylor remainder \(O_M(\epsilon^2)\), uniformly in rank. A unit optical forcing has only bounded bulk strain, not a strain tending to zero with rank. The resulting perturbative assertion requires a small amplitude depending on the fixed cell path. It is not a global Newton theorem for arbitrary residuals.

The input is the selected actual complex cell family from [cell continuation](finite-beta-varying-coupling-cell-continuation-35.md), the physical placement and endpoint geometry in [outer matching](finite-beta-uniform-outer-optical-force-36.md), and the [exact seam transfer theorem](finite-beta-phase-seam-transfer-37.md). The separate [variable-cell optical parametrix](finite-beta-variable-cell-optical-parametrix-38.md) controls which forcing the assembled corrector inverts; the present note establishes its compatible geometric and nonlinear norm estimate. The new deduction awaits separate independent review.

## Frozen normalization

Fix a stage \(M\), including its detoured coarse contour, selected closed cell branches, and original regulator. In a complete cell write

\[
a_c=\Phi_N'(u_c),\qquad
s_c=\frac{a_c}{N},\qquad
\lambda_c=a_c\mathfrak a_c,
\qquad
c_s=x_p-e_s.
\tag{1}
\]

Here \(s_c\) is the complex physical spacing, \(e_s\in\{0,1\}\) is the actual lift color, and \(\mathfrak a_c\) is the full source matching factor. Neither its phase nor the phase of \(a_c\) is discarded. The trace-centered frozen coordinates \(q_s(\lambda)\) obey

\[
G_s(q(\lambda))=-2\pi i\lambda c_s,
\qquad
\sum_s q_s(\lambda)=0,
\tag{2}
\]

where \(G\) is the rational periodic cell force in unit-spacing coordinates. The physical frozen force is \(a_c^{-1}G\). Differentiating (2) gives

\[
D_qG(q(\lambda_c))q'(\lambda_c)=-2\pi i c.
\tag{3}
\]

Consequently the physical cell derivative corrector

\[
\boxed{
\xi_{c,s}
=-\frac{a_c^2}{2\pi iN}
q_s'(\lambda_c)\psi_c
}
\tag{4}
\]

satisfies the exact frozen identity

\[
J_c^{\rm frozen}\xi_c=c\psi_c.
\tag{5}
\]

Indeed, \(J_c^{\rm frozen}=(N/a_c^2)D_qG\). The square in (4) is essential: one factor of \(a_c\) converts reference displacement to physical displacement, while the other converts the desired physical force to the coupling increment.

The finite family of compact regular coupling paths gives

\[
\sup_{c,s}|q_s'(\lambda_c)|\le C_M.
\tag{6}
\]

Near zero coupling this follows from the common analytic branch at the uniform polygon. Only (6), rather than a higher derivative bound or a real-cell coercivity claim, is needed below. A bounded modulation \(\psi_i\), sampled separately at particle positions instead of cell centers, has the same geometric estimates. Equation (5) is used only when its modulation is frozen within the cell. The assembly error for nonconstant modulation belongs to the separate parametrix theorem.

## Endpoint envelope and local chord

Normalize \(\|\psi\|_\infty\le1\). Set \(\xi=0\) at leftover sites if a complete-cell formula is unavailable there. This causes no difficulty for the bounds below. A smooth cutoff multiplying (4) is also allowed.

Let \(j_i\) be the number of mass spacings from the nearest seam. In a fixed endpoint neighborhood put

\[
L_i=1+\log\frac{K}{1+j_i},\qquad K=N/M.
\tag{7}
\]

Away from these neighborhoods use \(L_i=1\), with fixed-stage constants absorbing the transition. The endpoint tangent estimate and (4) give, in the translation gauge of (4),

\[
\boxed{
|\xi_i|\le\frac{C_M}{NL_i^2},
\qquad
\|\xi\|_\infty\le\frac{C_M}{N}.
}
\tag{8}
\]

This also holds for the optical arrays with the joined endpoint correction and the subsequent exact partial seam solve. Their relative gap changes tend to zero on the endpoint region relevant here.

The local geometric input is the established physical chord comparison, including the frozen-cell guard in the compact interior. More explicitly:

* In an endpoint neighborhood, two labels at separation \(m\) whose distances from the seam are comparable have protected nearest-image gap at least \(c_M m/(NL_i)\).
* If their distances are not comparable, the endpoint cone estimate gives a gap at least \(c_M m/(NL_m)\), where \(L_m=1+\log[K/(1+m)]\). This also covers a pair straddling the seam.
* On a compact interior patch, the regular cell family gives the corresponding gap at least \(c_Mm/N\) at short label separation; separated patches have a fixed coarse chord bound.

These statements retain complex chord modulus and integer images. They do not assert positivity of an unrotated Hessian. On the joined endpoint window the base array is a vanishing relative perturbation of the endpoint quantiles, so their cone bound applies there. On the remaining compact interval the finite regular cell family supplies the local guard.

Let

\[
\|v\|_{\rm strain}
=\sup_{i\ne j,\,n\in\mathbb Z}
\frac{|v_i-v_j|}{|r_i-r_j-n|}.
\tag{9}
\]

Combining (8) with the three chord cases gives

\[
\boxed{\|\xi\|_{\rm strain}\le C_M.}
\tag{10}
\]

For example, at comparable endpoint distances the ratio is at most \(C_M/(mL_i)\); at noncomparable distances it is at most \(C_M/(mL_m)\). The compact-interior ratio is at most \(C_M/m\). Nonnearest integer images are easier. In particular, for two particles within any fixed multiple of a growing seam radius \(R\le(\log N)^{1/4}\), the ratio in (9) is at most \(C_M/\log N\).

The endpoint envelope is what cancels the shrinking tangent. The global estimate \(\|\xi\|_\infty=O_M(N^{-1})\) alone would only give a false seam upper bound of order \(\log N\) for the strain. In the compact bulk, (10) is generally the appropriate order for a unit forcing: the derivative displacement and the nearest gap are both of order \(N^{-1}\).

## Seam response of the raw corrector

Write \(\ell=\log N\), and let \(I\) contain the particles with signed seam labels \(|a|\le R\), where

\[
1\le R\le\ell^{1/4}.
\tag{11}
\]

Let \(J\) be the complete Jacobian of the base array, including the original Gaussian and smooth source. The raw derivative corrector obeys

\[
\boxed{\|(J\xi)_I\|_\infty\le C_M.}
\tag{12}
\]

This estimate requires no seam force-matching assertion for \(\xi\). To prove it, use the exact cotangent edge sum

\[
(J^{\rm cot}\xi)_i
=-\frac2N\sum_{j\ne i}\sum_{n\in\mathbb Z}
\frac{\xi_i-\xi_j}{(r_i-r_j-n)^2}.
\tag{13}
\]

For labels within a fixed multiple of \(R\) at the same seam, (8) gives \(|\xi_i-\xi_j|\le C_M/(N\ell^2)\), while the inverse-square weight is at most \(C_MN\ell^2/|a_i-a_j|^2\). Their product is summable with bound \(C_M\). For a farther label \(b\) in the same endpoint neighborhood, \(L_b\le C_M\ell\), and the chord and envelope give

\[
\frac1N
\frac{|\xi_i-\xi_b|}{|r_i-r_b-n_*|^2}
\le\frac{C_M}{1+|b|^2}.
\tag{14}
\]

The two powers of \(L_b\) in the inverse-square kernel are canceled by the endpoint envelope. Other endpoint neighborhoods, compact far interactions, and nonnearest images contribute \(O_M(N^{-1})\). The full smooth-source and Gaussian Jacobians have bounded row sums, so their action on (8) is also \(O_M(N^{-1})\). This proves (12) without truncating any mode.

## Exact linear seam continuation

Assume the base seam equations have already been solved, as in [partial exactness](finite-beta-phase-seam-transfer-37.md). Define

\[
H=-J_{II}^{-1}J_{IE},\qquad
T=J_{EI}J_{II}^{-1},\qquad
\mathcal S=J_{EE}-J_{EI}J_{II}^{-1}J_{IE}.
\tag{15}
\]

Keep the exterior displacement \(\xi_E\), and replace its seam values by the actual linear continuation:

\[
\xi_E^\sharp=\xi_E,
\qquad
\xi_I^\sharp=H\xi_E.
\tag{16}
\]

The useful identity is

\[
\xi_I^\sharp-\xi_I
=-J_{II}^{-1}(J\xi)_I.
\tag{17}
\]

The seam inverse and (12) yield

\[
\boxed{
\|\xi^\sharp-\xi\|_\infty
\le C_M\frac{R}{N\ell^2}.
}
\tag{18}
\]

Since the difference is supported on \(I\), the global minimum guard gives

\[
\|\xi^\sharp-\xi\|_{\rm strain}
\le C_M\frac{R}{\ell}=o_M(1).
\tag{19}
\]

In particular,

\[
\boxed{
\|\xi^\sharp\|_\infty\le\frac{C_M}{N},
\qquad
\|\xi^\sharp\|_{\rm strain}\le C_M,
\qquad
(J\xi^\sharp)_I=0,
\qquad
(J\xi^\sharp)_E=\mathcal S\xi_E.
}
\tag{20}
\]

Near the seam, its strain is at most \(C_MR/\ell\). Using \(\|H\|_\infty\le2\) directly on the global bound in (8) would lose this conclusion; the residual identity (17) is needed.

## Nonlinear seam retraction

There is a fixed \(\epsilon_M>0\), depending on the chosen stage and cell path but independent of rank, such that for all \(|\epsilon|\le\epsilon_M\) and sufficiently large \(N\), one can move the exterior by \(\epsilon\xi_E\) and solve the seam equations exactly. More precisely, there is a displacement

\[
x(\epsilon)=\epsilon\xi+k(\epsilon),
\qquad \operatorname{supp}k(\epsilon)\subset I,
\tag{21}
\]

with

\[
\boxed{
f_I(r+x(\epsilon))=0,
\qquad
\|k(\epsilon)\|_\infty
\le C_M\frac{R|\epsilon|}{N\ell^2}.
}
\tag{22}
\]

Choose \(\epsilon_M\) so that (10) gives strain at most \(1/4\) for the raw displacement. It preserves every vector guard by a relative factor. In the seam window its phase change is only \(O_M(|\epsilon|/\ell)\). Thus the seam inverse at \(r+\epsilon\xi\) has its previous bound \(C_MR/(N\ell^2)\). Equation (12) and the direct force Taylor estimate give \(\|f_I(r+\epsilon\xi)\|_\infty\le C_M|\epsilon|\). Applying the seam Newton argument there has contraction factor at most

\[
C_M\frac{R^2|\epsilon|}{\ell}=o_M(1),
\tag{23}
\]

and proves (22). This argument uses the actual full source and actual complex Jacobian throughout.

The total displacement satisfies

\[
\|x(\epsilon)\|_\infty\le C_M\frac{|\epsilon|}{N},
\qquad
\|x(\epsilon)\|_{\rm strain}
\le C_M|\epsilon|+C_M\frac{R|\epsilon|}{\ell}.
\tag{24}
\]

The solution is locally holomorphic in \(\epsilon\), by the finite-dimensional implicit-function theorem and the established seam invertibility. Its derivative at zero is \(\xi^\sharp\). Subtracting a final common mean restores exact trace zero and does not change any force, strain, or divisor separation. Pointwise endpoint amplitude statements use the representative before that common translation.

## Uniform quadratic remainder after elimination

Let

\[
Q(x)=f(r+x)-f(r)-Jx.
\tag{25}
\]

For a displacement of the form (21)–(22), direct pair estimates give

\[
\boxed{
\|Q(x)\|_\infty\le C_M|\epsilon|^2,
\qquad
\|Q_I(x)\|_\infty
\le C_M\frac{R^2|\epsilon|^2}{\ell}.
}
\tag{26}
\]

Here is the relevant scaling, including why no factor of \(N\) is lost. With relative strain bounded below one, the cotangent Taylor remainder is bounded by a fixed constant times

\[
\frac1N\sum_{j\ne i}\sum_{n\in\mathbb Z}
\frac{|x_i-x_j|^2}{|r_i-r_j-n|^3}.
\tag{27}
\]

For the raw part \(\epsilon\xi\), local endpoint pairs contribute at most

\[
\frac{C_M|\epsilon|^2}{L_i}
\sum_{m\ne0}\frac1{|m|^3};
\tag{28}
\]

far endpoint pairs use the same summation with \(L_m\) instead. Compact-interior pairs give \(C_M|\epsilon|^2\sum m^{-3}\). For \(i\in I\), split farther labels at \(N^{1/2}\): below that threshold their logarithmic factor is comparable to \(\ell\), while the remaining inverse-cube tail is \(O(N^{-1})\). The raw seam remainder is consequently \(O_M(|\epsilon|^2/\ell)\).

For the supported correction \(k\), the global inverse-cube guard and (22) give, at any particle,

\[
\frac1N\sum_{j,n}
\frac{|k_i-k_j|^2}{|r_i-r_j-n|^3}
\le C_M\frac{R^2|\epsilon|^2}{\ell}.
\tag{29}
\]

The elementary square inequality absorbs the cross term. Since \(R^2/\ell\to0\), this proves the cotangent part of (26). The Gaussian has no quadratic remainder. On the fixed source tube the complete \(S_{\delta_N}''\) is bounded, so its contribution is \(O_M(|\epsilon|^2/N^2)\), smaller than both bounds in (26).

Because \(f_I(r)=f_I(r+x)=0\), the exact block equations imply

\[
f_E(r+x)-f_E(r)
=\epsilon\mathcal S\xi_E+Q_E(x)-TQ_I(x).
\tag{30}
\]

The seam transfer theorem gives \(\|T\|_{1\to1}\le2\), and \(|I|\le C_MR\). Therefore

\[
\|TQ_I(x)\|_\infty
\le2\|Q_I(x)\|_1
\le C_M\frac{R^3|\epsilon|^2}{\ell}
=o_M(|\epsilon|^2).
\tag{31}
\]

In particular, the reduced nonlinear force obeys the rank-uniform estimate

\[
\boxed{
\|f_E(r+x(\epsilon))-f_E(r)
-\epsilon\mathcal S\xi_E\|_\infty
\le C_M|\epsilon|^2.
}
\tag{32}
\]

This is the nonlinear norm compatible with the explicit directional corrector. It does not require a maximum-norm bound for the inverse of the entire exterior Schur complement.

## Cutoff specialization

Suppose the raw corrector contains a fixed-stage smooth cutoff supported a positive mass distance \(\eta\) away from every seam. At sufficiently large rank, \(\xi_I=0\), and every interaction between \(I\) and its support has a fixed protected coarse distance. Thus

\[
\|(J\xi)_I\|_\infty\le\frac{C_{M,\eta}}N,
\qquad
\|\xi_I^\sharp\|_\infty
\le C_{M,\eta}\frac{R}{N^2\ell^2}.
\tag{33}
\]

The nonlinear seam retraction of the exterior move likewise has

\[
\|x_I(\epsilon)\|_\infty
\le C_{M,\eta}\frac{R|\epsilon|}{N^2\ell^2}.
\tag{34}
\]

Its local relative seam strain is \(O_{M,\eta}(R|\epsilon|/(N\ell))\). The direct calculation in (27) improves the seam quadratic residual to

\[
\|Q_I(x)\|_\infty
\le C_{M,\eta}\frac{|\epsilon|^2}{N^2}
\left(1+\frac{R^2}{\ell}\right).
\tag{35}
\]

Equations (32) and (35) are therefore compatible with the cutoff parametrix without a separate matching problem for the optical derivative at the seam. Constants may depend on \(\eta\), so the large-rank limit is taken first at each fixed stage and cutoff.

## Newton consequence and limitation

If a retained exterior residual has the particular form \(-\epsilon b_E\), and a corrector satisfies

\[
\|\mathcal S\xi_E-b_E\|_\infty\le\delta_N,
\tag{36}
\]

then the exact seam-preserving step above leaves maximum residual at most

\[
|\epsilon|\delta_N+C_M|\epsilon|^2.
\tag{37}
\]

This is a genuine one-step nonlinear consequence when \(\delta_N\to0\) and \(|\epsilon|\) is sufficiently small at the selected stage. Equation (36) is an additional forcing estimate; it is not inferred from the displacement bound. The cutoff construction may instead control its error in a normalized Euclidean norm, in which case the same norm must be used for that linear error while the quadratic estimate (32) remains available.

Three limitations remain explicit. First, (4) inverts the color direction of a frozen cell, not every vector in its optical complement. Second, a new nonlinear residual need not stay in that direction, so (37) alone does not justify iteration. Third, \(C_M\) and \(\epsilon_M\) depend on the chosen cell path and can deteriorate near its discriminant. A small coarse detour tolerance, chosen before the cell path is fixed, is not automatically smaller than the nonlinear admissible amplitude. These conditions must be handled by a global inverse or a residual-space iteration theorem before exact critical arrays follow.

No change to the regulator, contour incidence, or coefficient prescription is made here. The original-cycle and entropy-asymptotic obligations remain separate.
