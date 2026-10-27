# Full-cycle confined limit and local uniformity

Date: 2026-10-27. The complete actual center cycle is now covered. The completed batch-55 middle support certificate closes \([3/5,3/4]\), including the entire last phase join. Combining it with the signed inner result and the completed outer bound proves the physical confined limit with \(O(N^{-1})\) relative error. The strict certificate margins also give locally uniform convergence in an open neighborhood of all four independent complex fugacities. This note supplies the analytic integration and normalization; it performs no new numerical calculation. All factors retain their complex phases. The new deductions and numerical error model await separate review.

## Normalization

Fix

\[
 p=e^{-13/170-5\pi i/102},\qquad q=p^{50},\qquad
 \xi=ie^{-13/10},\qquad pq=\xi^3,
 \qquad
 f_m=1-\frac{(1-\xi^m)^3}{(1-p^m)(1-q^m)}.
\tag{1}
\]

The [exact physical source identity](one-nome-spectral-period-40.md), equation (3), gives

\[
 \mathcal C=(p;p)_\infty(q;q)_\infty\Gamma_e(\xi;p,q)^3
 =\exp\left(\sum_{m\ge1}\frac{f_m}{m}\right).
\tag{2}
\]

Use three distinct quantities:

\[
 Z_N=\mathbb E_{\mu_N}
     \exp\left(\sum_{m\ge1}\frac{f_m}{m}|P_m|^2\right),
 \qquad
 C_{\mathrm{st}}=\prod_{m\ge1}(1-f_m),
 \qquad
 R_N=C_{\mathrm{st}}Z_N.
\tag{3}
\]

Here \(\mu_N\) is probability CUE measure. The physical traceless-adjoint \(SU(N)\) index is exactly

\[
 \boxed{\mathcal I_N=\mathcal C^{-1}Z_N
                =(\mathcal C C_{\mathrm{st}})^{-1}R_N.}
\tag{4}
\]

This is the convention in [the normalization theorem](one-nome-connected-annulus-theorem-54.md), equations (2) and (33)–(37). In particular, the symbol \(\mathcal I_N^{\mathrm{origin}}\) used for the normalized origin period in batch 49 denotes a contribution to \(R_N\); it is not already the physical quantity in (4). No factor \(\mathcal C^{-1}\) or \(C_{\mathrm{st}}^{-1}\) is absorbed into the limiting value one.

## One oriented actual cycle

Use the single smooth profile \(\psi_{54}\) from [the earlier-plateau construction](one-nome-earlier-plateau-profile-54.md). It is the constant phase \(\phi=\arctan(2/3)\) through \(0.36\), follows the first smooth join through \(0.37\), agrees with \(\psi_{45}\) from there through \(0.71\), joins to the fixed-height phase on \([0.71,0.75]\), and follows that phase to the boundary. The new middle certificate includes the entire last phase join.

Write

\[
 c(r)=re^{i\psi_{54}(r)},\qquad
 a=c(r)e^{i\varphi},\qquad b=c(r)e^{-i\varphi},
 \qquad 0\le\varphi<2\pi.
\tag{5}
\]

The original center two-form and its actual pullback are

\[
 \boxed{
 \Omega=-\frac{da\wedge db}{2i},\qquad
 \Omega\big|_{\psi_{54}}
 =r e^{2i\psi_{54}(r)}(1+ir\psi_{54}'(r))\,dr\wedge d\varphi.
 }
\tag{6}
\]

At zero phase this is \(r\,dr\wedge d\varphi\), which fixes the positive original orientation. The complex factor in (6) remains in the signed integral. Its modulus is used only for total variation. The factor \(2\pi\) from the common angle is retained; there is no additional \(1/\pi\), \(1/(2\pi)\), sign, or symmetry multiplicity.

Let

\[
 d\sigma_N(w)=(N^2-|P_2(w)|^2)\delta^{(2)}(P_1(w))\,d\mu_N(w),
\]

with ordinary two-dimensional delta normalization, and let \(\Phi_{G_{\mathrm{full}}}\) be the complete insertion defined in the normalization theorem. The [global transport identity](one-nome-global-center-transport-45.md), equation (22), gives at every fixed \(N\ge3\)

\[
 Z_N=\int_0^1\!\int_0^{2\pi}
 r e^{2i\psi_{54}(r)}(1+ir\psi_{54}'(r))
 \int\Phi_{G_{\mathrm{full}}}(a,b;w)\,d\sigma_N(w)
 \,d\varphi\,dr.
\tag{7}
\]

The complete homotopy preserves height below \(49/100\), which is inside both the pole-free physical domain and the strict vector-nesting domain. The changes from \(\psi_{47}\) to \(\psi_{53}\) and then \(\psi_{54}\) are smooth compact radial deformations; in particular \(\psi_{54}=\psi_{53}\) for \(r\ge4/5\). Thus the completed estimates belong to the same integral (7).

At \(r=0\) the angular circle collapses, so there is no inner boundary component. At \(r=1\), the phase obeys \(\psi_{54}(r)=Y_0(1-r)+O((1-r)^2)\). The global transport proof bounds the homotopy cap by a fixed-rank constant times \(\rho^2|\psi_{54}(\rho)|F_N(\rho)\), where \(\int_0^1rF_N(r)\,dr=1\). A boundary exhaustion makes this cap vanish after the positive shape integral, and absolute domination gives the ordinary complete disk integrals. This proves exact transport without assuming a pointwise-in-shape boundary limit or a rank-uniform Gaussian estimate at the boundary.

Subdividing (7) at \(3/5\) and \(3/4\) introduces no new contour deformation. The artificial interfaces have opposite induced orientations and cancel; their endpoints have zero radial measure. The separate actual Haar boundary estimate remains part of the outer result, rather than an extrapolation of its compact Gaussian comparison.

## The completed cover and its signed consequence

The completed [middle covariance cover](one-nome-middle-covariance-cover-55.md), together with its inner predecessor, proves

\[
 R_N^{\le3/5}=1+O(N^{-1}).
\tag{8}
\]

The completed [earlier-plateau outer theorem](one-nome-earlier-plateau-positive-moment-cover-54.md) proves, in the complete trace-form normalization of (7),

\[
 \operatorname{TV}_{\psi_{54}}(3/4\le r<1)
 \le C_{\mathrm{out}}N^6e^{-N^2/64},\qquad N\ge64.
\tag{9}
\]

That theorem uses the compact support cover through \(1-2^{-74}\) and the separate complete physical Haar bound on the remaining boundary annulus.

The completed [middle support theorem](one-nome-complete-middle-positive-moment-cover-55.md) and its [exact cover summary](one-nome-reference-middle-cover-summary-55.json) prove on exactly the unchanged \(\psi_{54}\) interval \([3/5,3/4]\)

\[
 \boxed{
 \operatorname{TV}_{\psi_{54}}(3/5\le r\le3/4)
 \le C_{\mathrm{rem}}N^6 e^{-N^2/64},
 \qquad N\ge3.
 }
\tag{9a}
\]

The nine exactly adjoining patches have union \([3/5,3/4]\). Their largest complete vertex upper bound is \(-0.14158591886486377<-9/64\); after the auxiliary-cell cost \(1/8\), the largest final rate is \(-0.016585918864863766<-1/64\). The actual profile and the complete first-harmonic constraint are retained through both halves of the join. The successful cover contains 1,008 accepted half-circle arcs and 1,728 interval evaluations; its saved runs total approximately 205.3 seconds on one computation thread.

The bound includes the full source and moment tails, the original positive coarea measure, the complete auxiliary domain and its localization factor, the true center Jacobian, and the full common angle. It is a complete finite-rank comparison, with a certified reference gap and positive localization clearance throughout the compact middle interval.

The exact partition of (7) therefore gives

\[
 \begin{aligned}
 R_N
 &=R_N^{\le3/5}
    +C_{\mathrm{st}}Z_N^{[3/5,3/4]}
    +C_{\mathrm{st}}Z_N^{[3/4,1)}\\
 &=1+O(N^{-1})+
 O\!\left(N^6e^{-N^2/64}\right)
 =1+O(N^{-1}).
 \end{aligned}
\tag{10}
\]

The factor \(|C_{\mathrm{st}}|\) multiplies the two total-variation bounds and is fixed independently of rank. Their common rank threshold is \(N\ge64\), supplied by the actual outer boundary theorem. The only algebraic error in (10) comes from the signed origin analysis; every added fixed middle or outer piece has exponentially small actual total variation.

## The physical confined product and nonvanishing

From the exact factorization in (1),

\[
 C_{\mathrm{st}}
 =\frac{(\xi;\xi)_\infty^3}{(p;p)_\infty(q;q)_\infty}.
\tag{11}
\]

Combining (2), (4), and (11) identifies the physical limit as

\[
\boxed{
 \begin{aligned}
 \mathcal I_{\mathrm{conf}}
 &=(\mathcal C C_{\mathrm{st}})^{-1}\\
 &=\exp\left(-\sum_{m\ge1}\frac{f_m}{m}\right)
   \prod_{m\ge1}\frac{(1-p^m)(1-q^m)}{(1-\xi^m)^3}\\
 &=\bigl[\Gamma_e(\xi;p,q)(\xi;\xi)_\infty\bigr]^{-3}.
 \end{aligned}}
\tag{12}
\]

This is precisely the conventional confined \(SU(N)\) product displayed in [the earlier confined calculation](one-nome-bethe-cancellation-30.md), equation (14). Its algebraic identification here does not transfer that calculation's stability assumption or its control-point asymptotic to the present source. The asymptotic at (1) follows from the completed actual-cycle estimates above.

Nonvanishing follows directly from the product. Since \(|p|,|q|,|\xi|<1\) and \(pq=\xi^3\),

\[
 \Gamma_e(\xi;p,q)
 =\prod_{j,k\ge0}
   \frac{1-\xi^2p^jq^k}{1-\xi p^jq^k}.
\tag{13}
\]

Every factor in the numerator, denominator, and \((\xi;\xi)_\infty\) is nonzero. Their deviations from one are summable, so all three products converge to finite nonzero values. Thus \(\mathcal C\), \(C_{\mathrm{st}}\), and \(\mathcal I_{\mathrm{conf}}\) are finite and nonzero with their actual complex phases.

Consequently the physical source (1) satisfies

\[
\boxed{
 R_N=1+O(N^{-1}),\qquad
 Z_N=C_{\mathrm{st}}^{-1}+O(N^{-1}),\qquad
 \mathcal I_N=\mathcal I_{\mathrm{conf}}\,[1+O(N^{-1})].
}
\tag{14}
\]

In particular the physical index is eventually nonzero and
\(N^{-2}\log|\mathcal I_N|\to0\). The following local-uniform extension uses the complete certificates' strict margins. It concerns the canonical index and does not establish the original coefficient-window target.

## Local uniformity for four fugacities

The completed cover has finitely many compact radial and auxiliary cells, strictly positive operator gaps and localization clearance, strictly negative final rates, and complete analytic tails bounded on protected larger domains. These strict properties give the following open-neighborhood theorem without a new numerical run.

Use the original four independent complex fugacities

\[
 \lambda=(p,x_1,x_2,x_3),\qquad
 q=q(\lambda)=\frac{x_1x_2x_3}{p},\qquad
 \lambda_*=(p_*,\xi_*,\xi_*,\xi_*),
\tag{15}
\]

where \(p_*,\xi_*\) are the values in (1). Work in the open physical domain \(\mathscr D\subset\mathbb C^4\) where \(p,x_1,x_2,x_3\ne0\) and \(|p|,|q(\lambda)|,|x_j|<1\). The equal-chiral and one-nome relations are no longer imposed on this neighborhood. The exact general source and normalization are

\[
 \begin{aligned}
 f_m(\lambda)
 &=1-\frac{\prod_{j=1}^3(1-x_j^m)}{(1-p^m)(1-q^m)},\\
 \mathcal C(\lambda)
 &=(p;p)_\infty(q;q)_\infty\prod_{j=1}^3\Gamma_e(x_j;p,q)
   =\exp\left(\sum_{m\ge1}\frac{f_m(\lambda)}m\right),\\
 C_{\mathrm{st}}(\lambda)
 &=\frac{\prod_{j=1}^3(x_j;x_j)_\infty}{(p;p)_\infty(q;q)_\infty},\\
 \mathcal I_{\mathrm{conf}}(\lambda)
 &=\bigl[\mathcal C(\lambda)C_{\mathrm{st}}(\lambda)\bigr]^{-1}
   =\prod_{j=1}^3
      \bigl[\Gamma_e(x_j;p,q)(x_j;x_j)_\infty\bigr]^{-1}.
 \end{aligned}
\tag{16}
\]

These identities follow directly from balancing \(pq=x_1x_2x_3\): in the elliptic gamma numerator, \(pq/x_j\) is the product of the other two chiral fugacities. The trace-form action remains \(\sum_m f_mP_mP_{-m}/m\), and subtracting its scalar \(\sum_mf_m/m\) gives the traceless-adjoint physical index. Thus (3)–(4) hold with this general source.

Freeze the entire geometric profile \(\psi_{54}\), its reference points and heights, the rational Gram matrices, the auxiliary domains, and the finite trial witnesses at their values for (1). There is no need to choose a new contour continuously with the parameters.

### Source remainder and a common analytic domain

The positive \(p\)-vector part of the certificate is unchanged in form. Its nonvector source becomes

\[
 \begin{aligned}
 f_m&=-\frac{p^m}{1-p^m}+g_m,\\
 g_m&=-\frac{q^m}{1-q^m}
 +\frac{\sum_{j=1}^3x_j^m-\sum_{1\le i<j\le3}(x_ix_j)^m}
 {(1-p^m)(1-q^m)}.
 \end{aligned}
\tag{17}
\]

Thus equal chirals only supplied the coefficients \(3\xi^m-3\xi^{2m}\) in the previous source construction. No estimate requires the three summands to be equal. To make the uniform tail explicit, choose upper moduli \(\bar P,\bar Q,\bar X_j<1\) on a small parameter neighborhood. For a retained cutoff \(K\), put \(T_\ell(z)=\sum_{m>K}m^\ell z^m\). Whenever all displayed geometric ratios are below one,

\[
 \begin{aligned}
 \sum_{m>K}m^\ell|g_m|B^m
 \le{}&
 \frac{\sum_jT_\ell(\bar X_jB)
       +\sum_{i<j}T_\ell(\bar X_i\bar X_jB)}
 {(1-\bar P^{K+1})(1-\bar Q^{K+1})}
 +\frac{T_\ell(\bar QB)}{1-\bar Q^{K+1}},
 \qquad \ell=0,1,2.
 \end{aligned}
\tag{18}
\]

At the base point these are precisely the six chiral terms grouped into the old factors of three. Each of the finitely many coefficient contours and derivative bounds has strict geometric clearance; the upper moduli can therefore be chosen so that all its required ratios remain below one. The \(p\)-vector operator continues to use its nested positive-vector product and full factor tail. Where a scalar or linear physical-source tail uses \(f_m\), the existing strict \(Pr^2\) or \(Prb\) condition also persists. This argument does not require absolute convergence of the original full Fourier series on every transported image circle.

For the physical products themselves, keep the fixed height bound \(Y=49/100\) and \(A=e^{2\operatorname{arsinh}Y}\). At \(\lambda_*\), the pole inequalities \(A|x_j|<1\) and the analogous nested numerator inequalities \(A|x_ix_j|<1\) have strict clearance. They persist on a small neighborhood. The first-translate vector nesting inequalities for \(p\) and \(q\) are also strict. Their higher translates follow from the sine/sinh inequalities in the global transport theorem, independently for the two nomes. Hence the full products, logarithmic kernels on compact center sets, and coefficient contours have common protected domains. The scalar products in (16) converge locally uniformly there.

### Coarea, comparison, and reflection

The coarea identity, its positive measure, and the real Möbius transport are geometric. They do not involve equality of the chiral fugacities. The physical action continues to be invariant under shape inversion because

\[
 M_c(w^{-1})=M_c(w)^{-1}
\tag{19}
\]

for every complex center \(c\). Inversion exchanges positive and negative traces, preserving each \(P_mP_{-m}\), the two center-denominator factors, and the original Haar/coarea measure.

Equivalently, the general source gives the same complex symmetric coefficient matrix

\[
 K_{k\ell}=\sum_{m\ge1}\frac{f_m C_{mk}C_{m\ell}}m,
 \qquad
 H_{k\ell}=\sqrt{k\ell}\operatorname{Re}K_{k\ell}\in\mathbb R,
 \qquad \tau_k=\sqrt{k}\operatorname{Re}L_k\in\mathbb R.
\tag{20}
\]

Here the complete coefficients are identified by the protected analytic product continuation, as in the global transport theorem. Thus the real symmetric operator and real source used in the positive comparison exist for arbitrary complex \(f_m\). The real orthogonal transport preserves this reality. The rank-one and covariance witnesses are fixed real rational vectors; their positivity and the Jensen/support inequalities are independent of the source. Their spectral gaps persist by continuity from the completed strict tests at \(\lambda_*\).

This also justifies the two reflection steps used in the support certificates. Each physical analytic basis with real coefficients satisfies \(F(e^{-i\theta})=\overline{F(e^{i\theta})}\); its \(j\)-th angular derivative gains \((-1)^j\). A complex trial residual is handled by reflecting its physical bases before contraction with its complex trial coefficients, exactly as in [the circle-jet construction](one-nome-imaginary-reference-circle-jet-55.md). For auxiliary-plane reflection, conjugate the trial and slope together with the auxiliary variable; the real operator, positive Haar/coarea measure, and real Möbius centering constraint give the same bound, as in equation (25) of [the outer support theorem](one-nome-actual-outer-positive-moment-band-52.md). The pure-imaginary reference coefficient phase \(i^{m-k}\) in [the reference-data formula](one-nome-imaginary-reference-data-55.md) depends only on its geometric center. Neither reflection uses equal chirals or the special argument of \(\xi_*\).

### Persistence of the complete estimate

The relevant uniformity follows from the following strict margins.

* The common source and geometric domain described above keeps the same complete contour and its homotopy admissible throughout a sufficiently small open subset of \(\mathscr D\).
* On each compact center interval, every retained coefficient, finite inverse with a positive gap, and finite support expression varies continuously with the source. The strict source-radius and moment-contour inequalities give common geometric tail majorants. Hence the complete operator and support expressions are continuous in the norms used by their certificates. Finitely many fixed witnesses preserve weakened but still positive gaps, negative rates, and auxiliary clearance on one common neighborhood. This applies also to the compact outer interval ending at \(1-2^{-74}\); that endpoint remains fixed below one.
* At the origin, the stable-bath theorem is explicitly uniform under common bounds \(|f_m|\le C_0r_0^m\) and \(\operatorname{Re}f_m\le b_0<1\) for \(m\ge2\). Such bounds persist: common exponential decay treats the infinite tail, and continuity treats the remaining finite list. The first-mode direction \(\operatorname{Re}[(1-f_1)e^{2i\phi}]>26/5\) has strict slack. The complete origin operator gap and the negative bound for the rate divided by \(r^2\) also persist; this normalized rate extends continuously to \(r=0\) by the analytic small-center expansion. The weighted coarea perturbation constants can be chosen uniformly on the same protected source and center domains. Thus the actual signed-origin proof gives one uniform \(O(N^{-1})\) error.
* The terminal annulus has its own open estimate. The [complete pair-boundary theorem](one-nome-complete-pair-boundary-bound-54.md) supplies a comparison constant below \(12.598749<63/5\), \(\log|\mathcal C|<2.282264<3\), and a quadratic exponent below \(-0.299936<-1/4\) at the fixed width \(2^{-74}\). The complete pair product is uniformly continuous in the source on its compact protected pair annulus. These strict inequalities therefore persist after shrinking the neighborhood. Its Haar/coarea bound controls the actual boundary contribution uniformly in rank, without extending a compact Gaussian prefactor to \(r=1\).

Intersect these finitely many neighborhoods and choose a smaller relatively compact open neighborhood \(U\subset\mathscr D\) of \(\lambda_*\). This is open in all four independent complex fugacities. All constants above can be common on \(\overline U\). The homotopy-cap comparison is also uniform in the parameter at each fixed rank, since its positive Haar function \(F_N\) is parameter independent. Moreover

\[
 \Gamma_e(x_j;p,q)
 =\prod_{a,b\ge0}
 \frac{1-(\prod_{i\ne j}x_i)p^aq^b}{1-x_jp^aq^b}
\tag{21}
\]

has nonzero factors with summable deviations on \(\overline U\). The general confined product (16) is therefore holomorphic, finite, nonzero, and bounded above and away from zero there.

After shrinking \(U\), the complete contribution outside \(r=3/5\) can, for example, use the common weaker rate \(1/128\), with bound \(C N^6e^{-N^2/128}\). The signed inner error is uniformly \(O(N^{-1})\) by the same origin and compact-annulus argument. Consequently there is an open neighborhood \(U\) in all four physical fugacities such that

\[
 \boxed{
 \sup_{\lambda\in U}
 \left|\frac{\mathcal I_N(\lambda)}
 {\mathcal I_{\mathrm{conf}}(\lambda)}-1\right|
 =O(N^{-1}).
 }
\tag{22}
\]

In particular the physical index is uniformly nonzero there for sufficiently large rank, and its \(N^2\)-scaled logarithmic modulus tends uniformly to zero. No size for \(U\) is computed. This four-fugacity statement concerns the canonical index as a function of its fugacities. It supplies no coefficient-window or microcanonical asymptotic statement.
