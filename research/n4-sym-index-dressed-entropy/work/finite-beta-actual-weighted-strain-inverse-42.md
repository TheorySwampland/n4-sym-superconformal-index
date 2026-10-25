# Actual weighted strain inverse on the joined array

Date: 2026-10-25. At a fixed coarse stage, the complete particle Jacobian has a rank-independent inverse from the weighted square-sum force norm to the square-sum adjacent-strain norm, provided the full frozen Bloch symbol is nonsingular along the exact physical cell path. This includes every sufficiently large integer rank and the finite catalog of remainder patterns. The proof treats the logarithmic endpoint mesh directly, joins it to compact-bulk localization, and removes the resulting lower-order term by native weak injectivity. No microscopic parameter detour is inserted. The new deduction awaits separate independent review.

The geometric input is the [growing optical match](finite-beta-growing-seam-optical-matching-36.md), on the exact coarse contour. The corresponding [weighted nonlinear and residual estimate](finite-beta-weighted-strain-residual-42.md) supplies the Newton application. The [native weighted inverse](finite-beta-native-weighted-strain-inverse-42.md) identifies the natural continuum norm, although only the previously established native weak injectivity is needed for the compactness step below.

## Statement

Fix a stage and one of its guarded optical-only arrays \(r_N\). Let \(g_i\) be its short adjacent folded gap, including the wrapped edge, and put \(a_i=Ng_i\). All norms below are unnormalized square sums. On trace-zero displacements and zero-sum forces put

\[
 X_N(u)=\left\|\frac{u_{i+1}-u_i}{g_i}\right\|_{\ell^2},
 \qquad
 Y_N(f)=\|a_i f_i\|_{\ell^2}.
\tag{1}
\]

The actual gaps are comparable to \(N^{-1}b_i\), where \(b_i\) is the logarithmic weight in the nonlinear note. Thus (1) and that note's norms are uniformly equivalent at the fixed stage.

Assume that on every compact part of the exact physical coupling path, the frozen cell symbol has no kernel at nonzero Bloch frequency, its zero-frequency optical block is invertible, and its acoustic eigenvalue has the established nonzero linear coefficient at zero. Equivalently, the translation-canceled frozen strain inverse is uniformly bounded along each compact part of the path. Compactness makes this bound uniform over the finite stage catalog. Then there are \(N_M,C_M<\infty\) such that

\[
 \boxed{X_N(u)\le C_MY_N(J_Nu),\qquad N\ge N_M,\quad \sum_i u_i=0.}
\tag{2}
\]

Here \(J_N\) is the complete actual Jacobian, with the original regulator and every source mode. Its pair representation is symmetric and translation-invariant, so (2), in finite dimension, also gives surjectivity onto the zero-sum forces. In particular

\[
 \boxed{X_N(J_N^{-1}f)\le C_MY_N(f),\qquad \sum_i f_i=0.}
\tag{3}
\]

The spectral hypothesis concerns the exact physical path. A fixed cell-only detour need not satisfy the small-residual condition and cannot be substituted in the Newton consequence.

## Endpoint strain kernel

First consider a bi-infinite dimensionless mesh \(Z_i\), with gaps \(c_i=Z_{i+1}-Z_i\) in a common acute complex cone. The physical mesh is \(Z_i/N\). For a finitely supported displacement \(u\), write

\[
 e_k=\frac{N(u_{k+1}-u_k)}{c_k},
 \qquad
 (J^{\rm rat}u)_i=-2N\sum_{j\ne i}\frac{u_i-u_j}{(Z_i-Z_j)^2}.
\tag{4}
\]

Interchanging the absolutely convergent tails after expressing each displacement difference as an edge sum gives

\[
 c_i(J^{\rm rat}u)_i=\sum_k B_{ik}e_k,
\]

\[
 B_{ik}=
 \begin{cases}
 2c_ic_k\displaystyle\sum_{j\ge k+1}(Z_i-Z_j)^{-2},&k\ge i,\\
 -2c_ic_k\displaystyle\sum_{j\le k}(Z_i-Z_j)^{-2},&k<i.
 \end{cases}
\tag{5}
\]

For the unit mesh this is a convolution operator \(B^0\). Its Fourier multiplier is, up to an irrelevant sign,

\[
 \frac{2\pi|\theta|-\theta^2}{e^{i\theta}-1},
 \qquad -\pi\le\theta\le\pi.
\tag{6}
\]

Since \(2\pi|\theta|-\theta^2\ge\pi|\theta|\) and \(|e^{i\theta}-1|\le|\theta|\),

\[
 \|B^0e\|_2\ge\pi\|e\|_2.
\tag{7}
\]

The two one-sided limits at zero cause no problem for the \(L^2\) multiplier. Uniform rescaling or rotation of the mesh cancels from (5).

We need an elementary stability statement allowing the gap amplitude to change by an arbitrarily large logarithmic factor. Put \(r_i=1+|i|\). Suppose, with a sufficiently small \(\epsilon>0\), that the two radial gap profiles obey the following bounds; a bounded shift of the center gives equivalent bounds:

\[
 \left|\frac{c_{i+h}}{c_i}-1\right|
 \le C\epsilon\frac{|h|}{r_i}
 \quad\left(|h|\le r_i/2,\ i,i+h\text{ on the same side}\right),
\tag{8}
\]

\[
 \left|\frac{c_i}{c_j}-1\right|
 \le C\epsilon\left(1+\left|\log\frac{r_i}{r_j}\right|\right)
 \left(\frac{\max(r_i,r_j)}{\min(r_i,r_j)}\right)^{C\epsilon}.
\tag{9}
\]

At equal radii the two side profiles differ by \(O(\epsilon)\); their relative radial derivatives are bounded by \(C\epsilon/r\). These conditions imply (8)–(9), and are the form used below. The profiles may be made constant after an arbitrary radius, with the same constants. There is no assumption that \(\sup|c_i|/\inf|c_i|\) is bounded independently of that radius.

Under these assumptions,

\[
 \boxed{\|B-B^0\|_{\ell^2\to\ell^2}\le C\epsilon.}
\tag{10}
\]

Here and below \(C\) depends on the fixed cone and the constants in (8)–(9), while \(\epsilon\) can be decreased so that every exponent \(C\epsilon<1/4\). The proof follows directly from (5), as follows.

For an interval of \(n\) edges whose length is at least a fixed fraction of its maximum radius \(R\), average (9) over that interval, comparing its gaps with the gap at radius \(R\). The sum is bounded by the integral of
\(\epsilon(1+|\log x|)x^{-C\epsilon}\) on \((0,1)\). Consequently its chord is \(n c_R[1+O(\epsilon)]\). The statement is also valid for an interval crossing the center: the two profiles differ by \(O(\epsilon)\), and each half has the same integrable estimate. The common cone controls all inverse denominators.

Consider \(k\ge i\); the other tail follows by reflection. If \(m=1+|i-k|\le r_i/2\), use (8) for tail lengths \(n\le r_i/2\). The error in an individual summand of (5), compared with \(2/n^2\), is at most \(C\epsilon/(r_i n)\). Summing from \(m\) to \(r_i/2\), and then using the interval-average estimate and (9) on the remaining tail, gives

\[
 |(B-B^0)_{ik}|
 \le\frac{C\epsilon}{r_i}
 \left[1+\log\frac{r_i}{m}\right].
\tag{11}
\]

For example, on the remaining tail of length \(n\ge r_i/2\), the error is bounded by
\(C\epsilon n^{-2}[1+\log(1+n/r_i)](1+n/r_i)^{C\epsilon}\), whose sum is \(O(\epsilon/r_i)\). Formula (11) has ordinary Schur row and column sums \(O(\epsilon)\), because \(r_i\) and \(r_k\) are comparable in this range and \(\sum_{m\le r}(1+\log(r/m))\le Cr\).

In the complementary range, set \(R=\max(r_i,r_k)\) and \(r=\min(r_i,r_k)\). The separation is comparable to \(R\), unless the indices belong to the preceding near range with a changed fixed constant. Every tail interval has length comparable to or greater than its maximum endpoint radius. The same average estimate and (9), followed by summation of \(n^{-2}\), yield

\[
 |(B-B^0)_{ik}|
 \le\frac{C\epsilon}{R}
 \left[1+\log\frac Rr\right]
 \left(\frac Rr\right)^{C\epsilon}.
\tag{12}
\]

Use the Schur weight \(w_i=r_i^{-1/2}\) in (12). For radii \(r_k\le r_i\), the weighted row sum is bounded by

\[
 \frac{C\epsilon}{r_i}
 \sum_{1\le r\le r_i}
 \left(\frac{r_i}{r}\right)^{1/2+C\epsilon}
 \left[1+\log\frac{r_i}{r}\right]
 \le C\epsilon.
\tag{13}
\]

For \(r_k\ge r_i\), it is bounded by the convergent integral of
\(C\epsilon R^{-1}(r_i/R)^{1/2-C\epsilon}[1+\log(R/r_i)]\). The majorant is symmetric, so the weighted column estimate is identical. There are at most two indices at each radius. Equations (11)–(13) prove (10).

This is where the logarithmic mesh must be retained. Comparing every distant gap to the smallest endpoint gap by an absolute row sum would lose a power of \(\log N\). The weighted Schur estimate does not make that comparison.

## Bounded optical position perturbation

The preceding statement is stable under a small perturbation of *positions* measured in local gaps. Let

\[
 \widehat Z_i=Z_i+\eta_i,
 \qquad |\eta_i|\le\kappa|c_i|,
 \qquad \kappa\ll1,
\tag{14}
\]

and let \(\widehat B\) use the actual gaps \(\widehat c_i\) and chords of \(\widehat Z\). Neighboring gaps in (8)–(9) are comparable, so
\(\widehat c_i/c_i=1+O(\kappa)\). The two gap factors in (5) therefore change its bounded operator by \(O(\kappa)\). For the denominator change, the guard gives

\[
 \left|\frac1{(\widehat Z_i-\widehat Z_j)^2}
       -\frac1{(Z_i-Z_j)^2}\right|
 \le C\kappa\frac{|c_i|+|c_j|}{|Z_i-Z_j|^3}.
\tag{15}
\]

For comparable nearby radii, summing (15) over the tail in (5) gives \(C\kappa/(1+|i-k|)^2\), plus \(C\kappa/r_i^2\) from its remote part. For separated radii the bound is

\[
 \frac{C\kappa}{R^2}\left(\frac Rr\right)^{C\epsilon}.
\tag{16}
\]

The first kernel has ordinary summable rows and columns; the second passes the same weighted Schur test as (12), with an extra factor \(R^{-1}\). Thus

\[
 \boxed{\|\widehat B-B\|_{2\to2}\le C\kappa.}
\tag{17}
\]

In particular, (7), (10), and (17) give the uniform endpoint strain estimate whenever \(C(\epsilon+\kappa)<\pi/2\). Merely postulating a small arbitrary perturbation of *gaps* would not justify the inverse-cube estimate (15); the bounded position primitive in (14) is used explicitly.

## Actual optical endpoint mesh

The common logarithmic displacement in the optical join is too large to satisfy (14). It belongs in the slowly varying background mesh. With the notation of the growing optical match, put

\[
 h_a=\alpha_a\chi(a/J_K)
       [\Gamma\log(1+|a|)+C],
 \qquad
 \widetilde X_a=X_a+h_a.
\tag{18}
\]

The constant \(C\) and logarithmic coefficient \(\Gamma\) are common to both tails. Since
\(W_a-\Gamma\log(1+|a|)-C\) is bounded, the actual optical displacement \(d_a\) satisfies, in a fixed endpoint collar of mass radius \(\delta\),

\[
 |d_a-h_a|\le\frac{C_M|s_a|}{L_a}.
\tag{19}
\]

This also includes the exact weak cell term \(Q(\lambda)=O(\lambda)\), the finite central pattern, and the cell-centering term. The quantile gap is comparable to \(s_a\). Differentiating the endpoint inverse expansion, or taking its discrete differences at the first few labels, gives

\[
 \frac{|\Delta h_a|}{|s_a|}
 +(1+|a|)\frac{|\Delta^2h_a|}{|s_a|}
 \le C_M\omega_N,
 \qquad \omega_N\longrightarrow0.
\tag{20}
\]

One may take
\(\omega_N=C_M[(\log N)^{-1}+(\log N)^{B+1}/(N\log\log N)]\) for the cutoff exponent \(B\). On each side, the original quantile gaps have relative first difference bounded by \(C_M/[(1+|a|)L_a]\). Reflected gaps of equal radius agree up to the same central discretization error. Equations (18)–(20) therefore put the background gaps
\(c_a=N\Delta\widetilde X_a\) in (8)–(9), with

\[
 \epsilon\le \frac{C_M}{1+\log(1/\delta)}+C_M\omega_N.
\tag{21}
\]

Equation (19) gives (14), after dimensionless rescaling, with
\(\kappa\le C_M/[1+\log(1/\delta)]+o_N(1)\). A mass-grid offset, including a particle at the seam, changes only the bounded central discrete estimates: the inverse cumulative expansion is uniform for offsets in \([0,1]\). The detailed discrete split is recorded in the [endpoint background note](finite-beta-slow-background-optical-split-42.md).

Choose \(\delta\) sufficiently small, then \(N\) sufficiently large. Continue the background gap profiles constantly outside a slightly larger collar, using a smooth transition with the same relative radial derivative bound; continue the bounded position perturbation by zero beyond it. This gives a bi-infinite auxiliary mesh satisfying (10) and (17), which agrees with every actual position used in a smaller collar. Hence its rational Jacobian has

\[
 X_N(v)\le C_M\|a_iJ_N^{\rm aux}v\|_2
\tag{22}
\]

for displacements supported there. No endpoint Bloch hypothesis is needed: the mesh itself tends to the uniform weak-cell model in the relative estimates used above.

## Localization and lower-order estimate

Let \(v\) be supported in an endpoint collar strictly smaller than the auxiliary agreement collar. Actual and auxiliary rational kernels agree when both indices lie in the agreement collar. In every remaining term with a nonzero \(v\), either the two labels have a fixed positive mass separation or the auxiliary target lies outside the agreement collar. Their weighted row and column sums are bounded by a fixed-stage constant. For example, the auxiliary tail is bounded by
\(C_MN\sum_{m\ge c\delta N}m^{-2}\), with the fixed collar gap factors retained in the constant. The rational-to-cotangent correction is analytic in the collar; other images, distant interactions, and the complete physical source have the same order-zero bound. Thus (22) implies

\[
 X_N(v)\le C_M\bigl[Y_N(J_Nv)+\|v\|_2\bigr].
\tag{23}
\]

For a fixed smooth mass cutoff \(\chi\) supported in this collar, its transition lies away from the seam. The weighted commutator obeys

\[
 \|a_i[J_N,\chi]u_i\|_2\le C_{M,\chi}\|u\|_2.
\tag{24}
\]

To check (24), pairs near the transition have
\(\chi_i-\chi_j=\chi'(t_i)(i-j)/N+O((i-j)^2/N^2)\). The local inverse-square kernel therefore becomes a bounded row multiplier times the discrete Hilbert kernel \((i-j)^{-1}\). Smooth curvature gives an \(O(1/N)\) error in a fixed local window. Bounded cell position offsets give an \(O((i-j)^{-2})\) error after the first finitely many offsets are included separately. Both error kernels have bounded Schur sums. Pairs outside that local transition neighborhood have a fixed mass separation whenever the cutoff values differ, and hence have bounded Schur sums as well. The complete analytic source is order zero. This proves (24), including the actual microscopic cell positions.

Apply (23) to \(v=\chi u\), use (24), and cover the endpoint region with finitely many such cutoffs. The [compact-bulk localization](finite-beta-bulk-weighted-garding-42.md), under the full Bloch hypothesis, gives the same estimate on the complementary compact region. A finite smooth partition of unity then gives

\[
 \boxed{X_N(u)\le C_M\bigl[Y_N(J_Nu)+\|u\|_2\bigr].}
\tag{25}
\]

All cutoffs are fixed after choosing the stage and the small endpoint collars. Their constants may depend on that choice but not on rank. In particular no rank-dependent annular partition or logarithmically growing number of localization errors enters (25).

## Native compactness removes the lower-order term

Suppose (2) fails. After normalization there are trace-zero vectors with

\[
 X_N(u_N)=1,\qquad Y_N(J_Nu_N)\longrightarrow0.
\tag{26}
\]

Let \(V_N\) be the piecewise-linear mass interpolation of \(\sqrt N\,u_{N,i}\). Since \(\max_i|a_i|\le C_M\),

\[
 \|V_N'\|_{L^2(dt)}^2
 =N^2\sum_i|u_{N,i+1}-u_{N,i}|^2
 \le C_M X_N(u_N)^2.
\tag{27}
\]

Periodic Poincaré and exact trace zero bound \(V_N\) in mass \(H^1\). Passing to a subsequence, \(V_N\to V\) strongly in \(L^2\) and uniformly, and weakly in \(H^1\), with \(\int Vdt=0\). Its norm is equivalent, up to an error tending to zero, to the unnormalized \(\ell^2\) norm of \(u_N\).

We pass to the weak equation by pair symmetry, avoiding any pointwise consistency claim at the first endpoint rows. Write the full derivative kernel as \(K_{N,ij}=K_{N,ji}\), so

\[
 (J_Nu)_i=\frac1N\sum_{j\ne i}K_{N,ij}(u_i-u_j).
\]

For a fixed Lipschitz mass test \(\phi\),

\[
 \frac1{\sqrt N}\sum_i(J_Nu_N)_i\phi_i
 =\frac1{2N^2}\sum_{i\ne j}K_{N,ij}
 (V_{N,i}-V_{N,j})(\phi_i-\phi_j).
\tag{28}
\]

The left side tends to zero. Indeed, Cauchy–Schwarz bounds it by

\[
 Y_N(J_Nu_N)
 \left(\frac1N\sum_i\left|\frac{\phi_i}{a_i}\right|^2\right)^{1/2},
\tag{29}
\]

and the second factor is uniformly bounded by the integrable endpoint logarithm squared.

For circular separation \(m\), the physical guard gives
\(|N^{-2}K_{N,ij}|\le C_M[1+\log(N/m)]^2/m^2\), with a smaller analytic-source contribution. The mass Sobolev bound and test regularity give

\[
 |V_{N,i}-V_{N,j}|\le C_M\sqrt{m/N},
 \qquad |\phi_i-\phi_j|\le C_\phi m/N.
\tag{30}
\]

There are at most \(2N\) ordered pairs at each separation. Thus the part of (28) with \(m\le\delta N\) is at most

\[
 \frac{C_{M,\phi}}{\sqrt N}
 \sum_{m\le\delta N}\frac{[1+\log(N/m)]^2}{\sqrt m}
 \le C_{M,\phi}\sqrt\delta[1+\log(1/\delta)]^2.
\tag{31}
\]

The same bound holds for the limiting double integral. On the complement, all kernels are bounded and uniformly continuous after a smooth separation cutoff. Folded positions converge uniformly to coarse quantiles, with integer lift colors retained separately; complete-cell color averages have the prescribed stage mean; the exceptional and joining labels have vanishing mass; and the complete source converges normally with its original regulator. Strong convergence of \(V_N\) therefore gives ordinary far-pair quadrature. Letting \(N\to\infty\), then \(\delta\to0\), proves

\[
 \frac12\iint K_M(t,s)
 [V(t)-V(s)][\phi(t)-\phi(s)]\,dt\,ds=0.
\tag{32}
\]

In particular (32) holds for every folded Laurent test, whose composition with the coarse mass map is Lipschitz. The symmetric weak form is the native weak equation \(\mathcal L_MV=0\) used in [native weak Green injectivity](finite-beta-coarse-weak-green-injectivity-39.md). That theorem gives \(V=0\). Consequently \(\|u_N\|_2\to0\), contradicting (25)–(26). This proves (2), and finite-dimensional translation symmetry proves (3).

## Newton consequence and scope

The [actual weighted residual](finite-beta-weighted-strain-residual-42.md) obeys \(Y_N(F_N(r_N))\to0\), and its complete nonlinear remainder satisfies a rank-uniform quadratic and polarized bound in (1). Combining those estimates with (3) gives, for every sufficiently large integer rank, a trace-zero correction \(w_N\) such that

\[
 F_N(r_N+w_N)=0,\qquad
 X_N(w_N)\le C_MY_N(F_N(r_N))\longrightarrow0.
\tag{33}
\]

The actual pair guard persists, and the empirical coarse law is unchanged. A slow diagonal choice of stages gives the earlier triangular limiting law if the full frozen Bloch hypothesis holds at each chosen exact physical stage. The conclusion is conditional only on that spectral input and the established fixed-stage construction; it is an algebraic critical-array statement. Original-cycle incidence remains separate.
