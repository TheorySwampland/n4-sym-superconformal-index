# Localized odd frame and matter coefficient

The global \(\beta\)-zero-mode space on a thick hyperbolic genus-zero string vertex admits a uniformly conditioned finite sampling frame with \(O(n)\) disjoint smooth supports. Its canonical dual gives a normalized linear odd slice supported away from every external coordinate disk. Cauchy–Binet expands its alternating matter-supercurrent coefficient into at most exponentially many disjoint insertion configurations, with an exponential coefficient bound. Each localized matter insertion is an extra fixed finite NS state, so the established all-valence tensor theorem proves an exponential bound for this odd-matter coefficient.

This is a result for the specified localized **linear odd-matter coefficient**. It is not an identification with the complete harmonic-slice top coefficient off shell. The full ghost supercurrent, the finite nonlinear supermoduli slice, normalization of the boundary ghost state, and sewing corrections remain separate.

The subsequent [full linear supercurrent estimate](string-ghost-insertion.md) adds the ghost supercurrent in this same frame. It retains the nonlinear-slice and normalization boundaries stated here.

## Geometric and spin setting

Use a genus-zero bordered hyperbolic elementary vertex with \(n=n_{\rm NS}+n_{\rm R}\) boundaries of fixed length \(L\), internal systole at least \(L\), and even \(n_{\rm R}\). Let \(X\) be its grafted punctured surface with complete hyperbolic metric \(g_*\). All constants below depend on \(L\) and fixed collar choices, not on \(n\), moduli, or the assignment of NS/R punctures.

In one chirality, let

\[
\mathcal Q_\beta
=H^0_{L^2}(X,K^{3/2}\otimes\mathcal F),
\qquad
r=\dim\mathcal Q_\beta
=n_{\rm NS}+\tfrac12n_{\rm R}-2.
\tag{1}
\]

The flat unitary spin twist \(\mathcal F\) implements the Ramond monodromy. The local \(L^2\) pole orders are simple poles at NS punctures and half-poles at R punctures, understood in the spin/parabolic frame. The stable cases have \(0\leq r\leq n\); \(r=0\) requires no construction.

These are global antighost zero modes for odd moduli, not the local Ramond Fock zero modes at an external string puncture. The construction performs no inverse picture-changing operation on zero-momentum RR states.

## Bochner and cusp control

For the positive bundle \(K^{3/2}\otimes\mathcal F\), the identity used in [the ghost-measure calculation](string-ghost-measure.md#uniform-negative-weight-inverse), with the sign reversed, gives for holomorphic \(q\)

\[
\|\nabla q\|_{L^2(g_*)}^2
=\tfrac32\|q\|_{L^2(g_*)}^2
\tag{2}
\]

in that Kähler normalization. The unitary flat twist does not change the curvature term. The allowed cusp expansions below make the cutoff boundary terms vanish, so (2) applies to the \(L^2\) zero modes rather than only compactly supported tests.

Use the fixed inward conformal collar \(-\ell<s<0\) and cylinder \(s\geq0\), with \(y\sim y+L\), from [the metric comparison](grafted-metric-comparison.md). The metric barrier there gives \(g_*\geq(a+s)^{-2}|dw|^2\) on the cylinder, \(w=s+iy\), and \(a^{-2}g_0\leq g_*\leq g_0\) on the core.

Write a spin-\(3/2\) differential as \(q(w)(dw)^{3/2}\). Its cusp expansion has

\[
q(w)=\sum_{k\in\mathcal K}c_k e^{-2\pi kw/L},
\quad
\mathcal K=
\begin{cases}
\{\tfrac12,\tfrac32,\ldots\},&{\rm NS},\\
\{1,2,\ldots\},&{\rm R}.
\end{cases}
\tag{3}
\]

For NS, the simple-pole condition in \(\zeta=e^{-2\pi w/L}\) gives the lowest exponent \(1/2\). For R, the allowed half-pole gives exponent 1. A constant R cylinder coefficient would have infinite \(L^2\) norm and is excluded. Thus the common lower decay rate is \(\kappa_{\min}=2\pi/L\), where \(\kappa_k=4\pi k/L\).

The \(K^{3/2}\) norm in a conformal metric \(g=\rho|dw|^2\) is \(\int|q(w)|^2\rho^{-1/2}d^2w\). Parseval and the barrier give

\[
\|q\|_{\rm cusp}^2
\leq L\sum_k|c_k|^2
\left(\frac a{\kappa_k}+\frac1{\kappa_k^2}\right).
\tag{4}
\]

Let \(Y\) be the bordered core with the outer half of every conformal collar removed. Its retained inner collar bands are \(-\ell<s<-\ell/2\). On the removed outer bands, the norm density is bounded above by \(a\) times the flat density; on the retained bands it is bounded below by \(\operatorname{sech}\delta_0\) times that density, where \(\delta_0\) is the fixed proper collar width. Therefore

\[
\frac{\|q\|_{\rm removed\ band+cusp}^2}
{\|q\|_{\rm retained\ band}^2}
\leq
\cosh\delta_0\,
\frac{a+e^{-\kappa_{\min}\ell/2}/\kappa_{\min}}
{e^{\kappa_{\min}\ell/2}-1}
=:C_{\rm tail}(L).
\tag{5}
\]

This is a termwise Fourier estimate; its ratio decreases with \(\kappa_k\). Disjoint collars allow summation without a factor of \(n\). In particular,

\[
\boxed{
\|q\|_{L^2(X)}^2
\leq A_L\|q\|_{L^2(Y)}^2,
\qquad A_L=1+C_{\rm tail}(L).
}
\tag{6}
\]

The core \(Y\) has a fixed positive distance from the external coordinate disks. Its \(g_*\)-injectivity radius has a lower bound \(\epsilon_L>0\). Indeed, a sufficiently short loop based there cannot leave the core because \(g_*\geq a^{-2}g_0\) on the intervening collar; if it stays in the core, its \(g_0\) length is at least the prescribed systole \(L\). There are no conjugate points for curvature \(-1\). These facts give a uniform lower bound for the radius of embedded sampling balls.

## Disjoint smooth sampling frame

Choose a small \(\delta>0\), depending only on \(L\), and a maximal \(\delta\)-separated net \(x_1,\ldots,x_M\) in \(Y\). The radius-\(\delta\) balls cover \(Y\), their fixed enlargements have bounded overlap, and the radius-\(\delta/3\) balls are disjoint. The hyperbolic area \(2\pi(n-2)\) gives

\[
M\leq C_L n.
\tag{7}
\]

Take \(\delta\ll\epsilon_L\) and the core-to-coordinate-disk distance. In a normalized hyperbolic holomorphic coordinate around each \(x_j\), choose the same nonnegative radial smooth bump supported in the radius-\(\delta/16\) ball. Regard it as a dual spin functional \(\ell_j\), and normalize its \(L^2\) Riesz representative \(\chi_j\) to have norm one. The flat spin twist is trivialized on the contractible ball. All coefficients and finitely many derivatives of these representatives have uniform bounds.

Their supports are disjoint, so Bessel's inequality gives

\[
\sum_{j=1}^M|\ell_j(q)|^2\leq\|q\|_{L^2(X)}^2.
\tag{8}
\]

For clarity, the lower frame estimate follows from an elementary local inequality rather than a point-sampling assumption for arbitrary Sobolev functions. In the fixed coordinate disk, the ordinary Poincaré inequality and comparison of its mean with a nonnegative bump mean imply

\[
\int_{B(x_j,\delta)}|q|^2
\leq C|\ell_j(q)|^2
+C\delta^2\int_{B(x_j,\delta)}
\bigl(|\nabla q|^2+\delta^2|q|^2\bigr).
\tag{9}
\]

The connection term in the normalized holomorphic frame is \(O(\delta)\). All comparison constants are uniform after rescaling the disk. The factor multiplying \(|\ell_j|^2\) is bounded because both the ball area and the squared normalized bump mean scale as \(\delta^2\).

Sum (9), use bounded overlap, then apply (6) and (2). Choose the fixed \(\delta\) so that the resulting multiple of \(A_L\delta^2(3/2+\delta^2)\) is at most \(1/2\). Absorbing this term proves

\[
\boxed{
c_L\|q\|^2\leq\sum_j|\ell_j(q)|^2\leq\|q\|^2,
\qquad c_L>0,
\qquad M\leq C_Ln.
}
\tag{10}
\]

The constants are independent of valence and the NS/R pattern. The zero-mode cusp domain and the Bochner energy identity are essential to the lower bound.

## Dual frame and normalized odd slice

Choose an orthonormal basis \(q_\alpha\), \(1\leq\alpha\leq r\), of \(\mathcal Q_\beta\), and define

\[
T_{j\alpha}=\ell_j(q_\alpha),\qquad
H=T^\dagger T,\qquad
\Lambda=H^{-1}T^\dagger.
\tag{11}
\]

Equation (10) gives \(c_LI\leq H\leq I\), \(\Lambda T=I\), and \(\|\Lambda\|\leq c_L^{-1/2}\). The smooth dual representatives

\[
\widetilde\chi_\alpha=\sum_j\Lambda_{\alpha j}\chi_j
\tag{12}
\]

pair to \(\delta_{\alpha\beta}\) with \(q_\beta\). They are supported in the union of the small core disks, hence vanish in every external coordinate neighborhood. This is a normalized linear odd slice. It is not the harmonic slice: it has the same odd tangent classes with different representatives.

Let \(A\) be the analysis map from the full antighost \(L^2\) space to \(\mathbb C^M\), defined by the \(\chi_j\). Disjoint unit supports give \(\|A\|\leq1\). With \(Q:\mathbb C^r\to\mathcal Q_\beta\) the orthonormal inclusion, the full constraint map

\[
\mathscr L=\Lambda A,\qquad
\mathscr LQ=I,\qquad
\|\mathscr L\|\leq c_L^{-1/2}
\tag{13}
\]

is uniformly bounded, including its action on nonzero modes.

The constraint \(\mathscr L\beta=0\) sets the zero coefficient to minus \(\mathscr L\beta_\perp\). Its zero-mode Jacobian is one. The free nonzero ghost action is unchanged because the zero modes annihilate its kinetic range. If \(K_0\) is the orthogonally constrained free \(\beta\gamma\) covariance, the localized constraint changes its \(\beta\)-side by

\[
K_{\rm loc}=(I-Q\mathscr L)K_0,
\qquad
\boxed{\|K_{\rm loc}\|\leq
(1+c_L^{-1/2})\sqrt2.}
\tag{14}
\]

The last inequality uses the negative-weight Green bound from the preceding note. It is an \(L^2\) covariance bound, not yet a positive oscillator-Gaussian contraction theorem. It does show that localization need not reintroduce the valence-growing zero-mode conditioning of an arbitrary point-PCO prescription.

## Cauchy–Binet coefficient bound

Write \(\mathcal G_{\rm m}(\chi)=\int\chi\,G_{\rm m}\) for the linear matter-supercurrent insertion. Its top odd coefficient is the alternating product of the \(r\) insertions. From (12),

\[
\bigwedge_{\alpha=1}^r\mathcal G_{\rm m}(\widetilde\chi_\alpha)
=\sum_{\substack{I\subset\{1,\ldots,M\}\\|I|=r}}
\det(\Lambda_I)
\bigwedge_{j\in I}\mathcal G_{\rm m}(\chi_j).
\tag{15}
\]

Every term on the right uses disjoint supports. Cauchy–Binet gives

\[
\sum_{|I|=r}|\det\Lambda_I|^2
=\det(\Lambda\Lambda^\dagger)
=\det(H^{-1})\leq c_L^{-r}.
\]

Therefore

\[
\boxed{
\sum_{|I|=r}|\det\Lambda_I|
\leq\binom Mr^{1/2}c_L^{-r/2}
\leq 2^{M/2}c_L^{-r/2}
\leq e^{C_L'n}.
}
\tag{16}
\]

No \(r!\) is omitted. The coefficient of the Berezin exponential already divides by \(r!\), while its permutations are precisely the wedge/determinant antisymmetrization in (15).

## Each localized matter insertion is a finite state

The representative \(\chi_j\) was chosen radial in a holomorphic coordinate. With every other insertion outside its disk, the matter supercurrent is a holomorphic weight-\(3/2\) primary there. The mean-value identity gives

\[
\mathcal G_{\rm m}(\chi_j)=\kappa_jG_{\rm m}(x_j)
\tag{17}
\]

inside the linearized separated matter functional. The coordinate Jacobians are included in \(\kappa_j\). The fixed sampling radius and metric normalization give \(|\kappa_j|\leq C_L\).

Choose an added local-coordinate disk of radius \(\delta/4\) at each selected center, with analytic extension to radius \(\delta/3\). These disks are disjoint by separation of the net, and lie away from the original external disks. The added coordinates therefore have a uniform strict radius margin. The original external coordinates retain a smaller fixed part of their boundary collars. All disks can be written with one common effective stub parameter \(q_L'<1\).

The matter state at an added puncture is

\[
|G_{\rm m}\rangle=G_{-3/2}|0\rangle,
\qquad
\||G_{\rm m}\rangle\|^2=\frac{2c_{\rm m}}3=10.
\tag{18}
\]

It has zero target momentum and finite NS matter grade. Thus each term of (15) is a contraction of an \((n+r)\)-leg free-matter tensor with \(r\) fixed states of uniformly bounded norm, rather than \(r\) unbounded operators acting on one output with shared level slack.

The conclusion does not depend on exact radial symmetry. For a general smearing supported in \(|w|\leq\kappa<q<1\), the corresponding state in a \(q\)-stubbed disk is

\[
v_\chi=q^{-3/2}\int\chi(w)
e^{(w/q)L_{-1}}|G_{\rm m}\rangle\,d^2w,
\]

and the positive primary norm identity gives

\[
\|v_\chi\|\leq
\sqrt{10}\,q^{-3/2}
[1-(\kappa/q)^2]^{-3/2}
\int|\chi(w)|\,d^2w.
\tag{19}
\]

All factors are fixed by the local support geometry. Radial averaging makes this state finite directly, as in (17).

## Exponential odd-matter theorem

Apply the all-valence free-matter estimate from [string background valence](string-background-valence.md) to the added disks, then contract the fixed states. For real Euclidean external target momenta and a sufficiently small fixed positive oscillator weight \(t\), every summand in (15) has norm at most

\[
C_{\rm mat}^{\,n+r}C_{\rm ins}^{\,r}
e^{-a_L\alpha'\sum_i|p_i|^2}.
\]

Combine this with (16), \(M\leq C_Ln\), and \(r\leq n\):

\[
\boxed{
\|\mathcal A_{\rm odd,m}^{(1)}\|_t
\leq A_L^n
e^{-a_L\alpha'\sum_i|p_i|^2}.
}
\tag{20}
\]

Here \(\mathcal A_{\rm odd,m}^{(1)}\) is the top coefficient generated by the **linear matter coupling** in the localized normalized odd slice, in one chirality. The constant \(A_L\) can change between displayed bounds but is independent of valence.

For the closed Type-II matter factor, use the same net for both chiralities. The left and right subset selections may overlap; at an overlapping center the fixed state is \(G_{\rm m}\bar G_{\rm m}\), while a center selected on only one side has the identity on the other side. The unrestricted matter tensor norm includes these states before level-matching projection. There are at most \(n+2r\leq3n\) punctures. Applying Cauchy–Binet in each chirality again gives an \(A_L^n\) bound.

The construction uses finite NS supercurrent insertions even when some original punctures are R. It does not raise the pictures of the external RR states. For the two distinguished complex current momenta \(\pm i\eta\), the same Gaussian calculation in [the complex-source bound](string-complex-source.md) adds at most

\[
\exp(B_Ln\alpha'|\eta|^2).
\tag{21}
\]

The added punctures carry zero target charge, so the prescribed opposite-charge energy remains that of the original ports. The smaller common coordinate margin changes only \(B_L\).

Multiplying this proved matter coefficient by the already controlled canonical scalar antighost factor and integrating over the punctured image of the elementary vertex therefore preserves an \(n!A_L^n\) bound for that displayed product. This still does not include the complete superghost determinant or the full odd supercurrent.

## Representative change and the unresolved finite slice

Let \(F\) map the orthonormal zero-mode basis to the representatives (12). Then

\[
\Pi_{\mathcal Q_\beta}F=I,\qquad
\|F\|_{L^2}\leq c_L^{-1/2}.
\]

The difference from harmonic representatives has a primitive under the reduced negative-weight inverse:

\[
v=K_\gamma(F-I),\qquad
\boxed{\|v\|\leq\sqrt2(c_L^{-1/2}+1).}
\tag{22}
\]

This collective operator estimate has no automatic \(\sqrt r\) loss. It is useful data for a future finite-slice comparison, not a proof of that comparison.

In particular, cohomological agreement alone does not identify (20) with the harmonic-slice coefficient off shell. [Witten, arXiv:1209.5461, section 3.5](https://arxiv.org/html/1209.5461#S3.SS5) explains that changing \(\chi_\alpha\) by \(\bar\partial v_\alpha\) also induces a quadratic shift of the even Beltrami field, schematically

\[
\delta h=\sum_{\alpha,\beta}
\theta^\alpha\theta^\beta v_\alpha\chi_\beta.
\tag{23}
\]

The associated stress-tensor terms, matter \(GG\) contact terms, and off-shell puncture jets are not part of the alternating linear coefficient bounded here. The full ghost supercurrent likewise supplies additional insertions. A smoothly varying choice of net and its compatibility with sewing boundaries has not been constructed; changing between local frames requires the corresponding finite supermoduli and gluing corrections.

The concrete advances are the uniformly conditioned localized frame, the bounded conditional \(L^2\) covariance, and the exponential separated odd-matter coefficient. They remove a factorial loss from the previous finite-insertion method and avoid an external zero-momentum Ramond picture map. They do not yet prove a full all-valence Type-II measure or the thermal-current holomorphy proposition.

## Small boundary length

The lower frame constant in (10), and hence the collective dual-frame \(L^2\) norm, can remain uniform as \(L\to0\). For \(0<L\leq1\), choose the fixed proper collar width \(\delta_0=1\), barrier constants \(b=2\), \(a=5/2\), and \(\ell=\arctan(\sinh1)\). In (5), \(\kappa_{\min}=2\pi/L\), so \(C_{\rm tail}(L)\) decreases to zero and \(1\leq A_L\leq A_1\).

The core injectivity lower bound is at least \(\epsilon_0L\) for a fixed \(\epsilon_0>0\). Choose \(\delta(L)=c_*L\), with a fixed \(c_*>0\) small enough for both embedding and absorption at \(A_1\). The local Poincaré and overlap constants are uniform after rescaling. There is no inverse-\(\delta\) factor in the sampling term: the normalized bump satisfies \(\ell_j(q)\sim\delta q(x_j)\), while cell mass scales as \(\delta^2|q(x_j)|^2\). Its error is \(C\delta^2\|\nabla q\|^2\), which improves as \(L\) decreases. Therefore

\[
\boxed{
c_0I\leq T^\dagger T\leq I,\qquad
M\leq C_0nL^{-2},\qquad 0<L\leq1,
}
\tag{24}
\]

with constants independent of \(n,L\), moduli, and the NS/R pattern. For the Riesz map \(F=\mathscr L^\dagger\),

\[
\boxed{Q^\dagger F=I,\qquad \|F\|\leq c_0^{-1/2}.}
\tag{25}
\]

This is the exact normalized frame used in [the compatible ghost-boundary estimate](string-ghost-boundary.md). In particular its Green correction has no hidden inverse power of a vanishing frame singular value.

Only the \(L^2\) bound is uniform. Representative derivatives cost powers of \(L^{-1}\), the cell count in (16) can cost \(\exp(Cn/L^2)\), and insertion normalizations also depend on the shrinking disks. Fixing any one sufficiently small \(L\) preserves exponential valence growth; a background Taylor radius uniform as \(L\to0\) is not asserted.
