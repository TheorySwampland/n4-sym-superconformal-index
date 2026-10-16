# Compact central clump and its analytic sector

Date: 2026-10-16. This note constructs a contour completion of the **central compact clump** on the equal-angular slice. It retains the trace constraint throughout a recursive completion of its boundary. The finite quadratures of [contour-tail.md](contour-tail.md) and the analytic normal form of [cardy-lower.md](cardy-lower.md) control the completed core.

The compact contribution agrees with that analytic sector with an error exponentially small in rank, at a fixed sufficiently small chemical potential. This is an actual compact piece of the original gauge contour. It is **not** a lower bound for the whole index: cancellation with the rest of the original torus remains uncontrolled. This new argument has not undergone an independent review.

The later [clump-decomposition.md](clump-decomposition.md) applies the compact comparison uniformly to the asymmetric central cubes of an exact mean-conditioned cover and restores all \(N\) center copies with the same phase. The selected-scale reduction in [clump-scale.md](clump-scale.md) bounds the covered sparse terms and explicitly retains the remaining signed multiwall collection. Thus the local theorem here is now part of a global identity, but that remaining collection still prevents a complete-index lower estimate.

## Statement and order of choice

Fix
\[
\tau=\frac{\beta}{2\pi}\left(-\frac1{\sqrt3}+i\right),
\qquad
\Delta_1=\Delta_2=\Delta_3=\frac{1+2\tau}{3}.
\tag{1}
\]
Choose \(0<\delta<1/12\), then \(0<\kappa<1/3\), both independently of \(N\). Finally choose \(\beta>0\) sufficiently small depending on \(\delta,\kappa\), again independently of \(N\).

Let \(H_N=\{x\in\mathbb R^N:\sum_i x_i=0\}\), with induced Euclidean measure, and consider the original compact chart
\[
\mathcal P_{N,\delta}=\{u\in H_N:|u_i|\le\delta\}.
\tag{2}
\]
Set \(\lambda=iu/\tau\). Strip off the exact scalar modular prefactor, common to the compact integral and its analytic completion. The remaining density is
\[
\frac1{N!}e^{-\pi iN\sum_i\lambda_i^2}
D_N(\lambda)^2e^{R_N(\lambda)}\,d_{H_N}\lambda,
\qquad
D_N(\lambda)=\prod_{i<j}2\sinh\pi(\lambda_i-\lambda_j).
\tag{3}
\]
The exact remainder, including its linear-eigenvalue terms, is that of [cardy-lower.md](cardy-lower.md), equations (11)–(19). Denote the integral over the image of (2) by \(J_{N,\delta}\), and its full analytic sector by \(J_{N,\mathrm{an}}\). Orient the full contour to agree with the compact piece.

There are constants \(c,C,\beta_0>0\), depending on \(\delta,\kappa\), such that, for \(0<\beta<\beta_0\) and all sufficiently large \(N\),
\[
\boxed{
|J_{N,\delta}-J_{N,\mathrm{an}}|
\le C\sqrt N\,e^{-cN\delta^2/\beta^2}.
}
\tag{4}
\]
With the induced trace-hyperplane measure, the pure Chern–Simons integral has modulus \(\sqrt N\). The rank-uniform nonvanishing result of [cardy-lower.md](cardy-lower.md) gives \(|J_{N,\mathrm{an}}|\ge\sqrt N/2\), after decreasing \(\beta_0\). Thus
\[
\boxed{
\frac{J_{N,\delta}}{J_{N,\mathrm{an}}}
=1+O(e^{-cN\delta^2/\beta^2}).
}
\tag{5}
\]
The exact modular prefactor and physical measure conversion multiply both terms equally. Therefore (5) also compares the actual compact elliptic-index contribution with its analytic sector, but not with the full index.

## Analytic strip

Write
\[
a=\frac{\operatorname{Im}\tau}{|\tau|^2}\delta
=\frac{3\pi\delta}{2\beta},
\qquad
b=-\frac{\operatorname{Re}\tau}{|\tau|^2}\delta
=\frac{\sqrt3\pi\delta}{2\beta}.
\tag{6}
\]
Thus \(a/b=\sqrt3\), \(ab\asymp\delta^2/\beta^2\). Put \(P_N=H_N\cap[-1,1]^N\). The compact contour is \((a-ib)P_N=(-a+ib)P_N\), with the corresponding orientation.

For \(u=-i\tau\lambda\),
\[
\operatorname{Re}u-\frac{\operatorname{Re}\tau}{\operatorname{Im}\tau}
\operatorname{Im}u
=\frac{|\tau|^2}{\operatorname{Im}\tau}\operatorname{Re}\lambda.
\tag{7}
\]
Hence \(|\operatorname{Re}\lambda_i|\le a\) keeps every pair bracket within \(2\delta<1/3\). All contours below remain in this strip. The slightly larger strip \(a+1\) is still central for small \(\beta\). The paired vector factor is holomorphic there; its zeros are represented by \(D_N^2\).

Call the Fourier coefficients of the exact remainder \(\alpha_m,\gamma_m\), to distinguish them from (6), and set
\[
\varepsilon_\beta=
\sum_{m\ge1}(1+m)^4(|\alpha_m|+|\gamma_m|)
e^{4\pi(a+1)m}.
\tag{8}
\]
The exact formulas in [cardy-lower.md](cardy-lower.md) give
\[
\varepsilon_\beta\le C\beta^{-C_0}e^{-c_\delta/\beta}.
\tag{9}
\]
The spare strip margin and four Fourier-degree factors control the derivatives used below. Writing \(R_N=A+\lambda\cdot B\), one has
\[
\|B\|_\infty\le CN\varepsilon_\beta,
\qquad
\|DB/N\|_{\infty\to\infty}\le C\varepsilon_\beta,
\qquad \sum_iB_i=0.
\tag{10}
\]
Thus the periodic normal-form change is uniformly small in rank.

## A contour containing the compact polytope

Let \(v(y)=\operatorname{proj}_{P_N}(y/b)\), the Euclidean projection, and define the piecewise smooth cycle
\[
\Gamma_N:\quad \lambda(y)=-a\,v(y)+iy,\qquad y\in H_N.
\tag{11}
\]
For \(y\in bP_N\), this is exactly \((-a+ib)P_N\). Outside, its real part stays bounded by \(a\). Projection gives \(y=bv+w\), where \(w\) is in the normal cone at \(v\), and
\[
\operatorname{Re}\left(-\pi iN\sum_i\lambda_i^2\right)
=-2\pi Na\bigl(b|v|^2+v\cdot w\bigr).
\tag{12}
\]
Both terms in parentheses are nonnegative since \(0\in P_N\).

The cycle is absolutely convergent. In fact
\[
v(y)\cdot y\ge\tfrac12\|y\|_1-\tfrac b2N.
\tag{13}
\]
The support function of \(P_N\) is at least \(\|y\|_1/2\), as is seen using
\(\frac12(\operatorname{sgn}y-\overline{\operatorname{sgn}y}\mathbf1)\in P_N\).
The variational definition of projection loses at most \(bN/2\). The linear growth of \(R_N\) has coefficient \(CN\varepsilon_\beta\) in \(\|y\|_1\), and is absorbed when \(\varepsilon_\beta\ll a\). The Weyl denominator is bounded on the strip for each rank.

One can homotope (11) to a usual bounded-strip Gaussian contour by interpolating its bounded real graph with a sufficiently narrow projected hyperbolic-tangent graph. Both have the coercivity just used, up to finite constants. The strip remains pole-free and the Gaussian kills the boundary at infinity. Thus the integral on (11) is \(J_{N,\mathrm{an}}\). Corners are immaterial: they have measure zero, or can be smoothed within the same strip.

## Face and conditional core

On a proper face, let \(E\) be the active coordinate set, \(v_e=\sigma_e\in\{-1,1\}\), \(|E|=h\). Put \(n=N-h\), \(A=\sum_{e\in E}\sigma_e\). Away from lower-dimensional faces,
\[
w=\sum_{e\in E}t_e\sigma_e\left(e_e-\frac1N\mathbf1\right),
\qquad t_e\ge0.
\tag{14}
\]
For \(h<N\) the independent normal Gram determinant is \(n/N\). Tangential vectors are orthogonal to those normals. Hence the holomorphic volume, relative to the remaining core measure and \(dt_e\), has a factor of modulus
\[
\sqrt{n/N}\le1.
\tag{15}
\]
The tangential factor \((-a+ib)^{n-1}\) is already part of the compact core contour measure; it is not an extra absolute-value cost.

At fixed \(t_e\), the external \(\lambda_e\) are fixed. If \(T=\sum_e\lambda_e\), the core center and its relative polytope are
\[
c=-T/n,\qquad \operatorname{Re}c=aA/n,
\qquad
Q_E=\{q\in H_n:-1+A/n\le q_i\le1+A/n\}.
\tag{16}
\]
The relative coordinate \(\xi_i=\lambda_i-c\) lies on \((-a+ib)Q_E\), and
\[
\sum_i\lambda_i^2
=D_E+\sum_{\rm core}\xi_i^2,
\qquad
D_E=\sum_e\lambda_e^2+\frac{T^2}{n}.
\tag{17}
\]
The plus sign in \(T^2/n\) is essential. It retains the trace constraint that the naive independent-tail argument lost.

For \(h<\kappa N\), the polytope contains zero with a fixed margin:
\[
1-|A|/n\ge m_\kappa:=\frac{1-2\kappa}{1-\kappa}>0.
\tag{18}
\]
The same projection construction therefore completes it on \(H_n\), at fixed center \(c\), with every total core real part still in \([-a,a]\). The completed core has level \(N\), not level \(n\).

## Exact cost of a further release

Suppose the next face fixes \(\ell\) coordinates, leaving \(n'=n-\ell>0\). Write
\[
c_j=\sigma_j+A/n,\qquad C=\sum_jc_j,\qquad S=\sum_j\sigma_jt_j.
\]
The new external relative coordinates are
\[
\xi_j=(-a+ib)c_j+i\left(\sigma_jt_j-\frac Sn\right).
\tag{19}
\]
Old external coordinates remain fixed. The exact Schur increment is
\[
D_{E\cup J}-D_E
=\sum_j\xi_j^2+\frac1{n'}\left(\sum_j\xi_j\right)^2.
\tag{20}
\]
Direct expansion gives
\[
\begin{aligned}
\operatorname{Re}\bigl[-\pi iN(D_{E\cup J}-D_E)\bigr]
=-2\pi Na\left[
b\left(\sum_jc_j^2+\frac{C^2}{n'}\right)
+\sum_j\left(1+\frac{\sigma_jA}{n}\right)t_j
\right].
\end{aligned}
\tag{21}
\]
No magnitude has been taken before completing this center square. By (18), \(|c_j|\ge m_\kappa\) and \(1+\sigma_jA/n\ge m_\kappa\). Every release therefore adds a negative real exponent of at least
\[
2\pi Na\left(bm_\kappa^2\ell+m_\kappa\sum_jt_j\right).
\tag{22}
\]
Along any recursive history whose preceding stages have fewer than \(\kappa N\) external coordinates,
\[
\operatorname{Re}(-\pi iND_E)
\le-c_\kappa Nab\,h-c_\kappa Na\sum t.
\tag{23}
\]
This also covers the last step that passes the stopping threshold. Its preceding polytope still has margin (18).

Thus coherent motion does not erase the loss inside this chart: the core center is fixed by (16), and its contribution is the positive \(T^2/n\) term in (17).

For a zero-dimensional face, use the Gaussian before taking a Schur complement; formulas (20)–(23) are only used when \(n'>0\). Let its fixed relative coordinate be \(q_*\in Q_E\). Triangulate its normal cone and, in each simplicial cone, write \(w=\sum_jt_j\sigma_j(e_j-\mathbf1/n)\) using \(n-1\) independent active normals. Then
\[
\xi=(-a+ib)q_*+iw,\qquad
\operatorname{Re}\!\left(-\pi iN\sum_i\xi_i^2\right)
=-2\pi Na\left[b|q_*|^2+\sum_jt_j\sigma_jq_{*,j}\right].
\tag{23a}
\]
Every selected active coordinate satisfies \(\sigma_jq_{*,j}=1+\sigma_jA/n\ge m_\kappa\). At least \(n-1\) coordinates are active, so \(|q_*|^2\ge(n-1)m_\kappa^2\); if all \(n\) coordinates are saturated, as at a balanced cube-section vertex, the stronger bound is \(nm_\kappa^2\). Thus this piece has a loss of at least \(2\pi Na[b(n-1)m_\kappa^2+m_\kappa\sum_jt_j]\). Its normal Gram factor is \(1/\sqrt n\), and there is no remaining core integral or division by \(n'\). Such a piece is immediately assigned to the stopping remainder: the old external coordinates together with these \(n-1\) independent active coordinates number \(N-1\ge\kappa N\). The possible additional saturated coordinate strengthens the Gaussian bound without adding an integration variable. This covers every vertex in the finite face decomposition.

## Conditional core estimate

The completed \(n=N-h\) core is traceless and has level \(N\). Its finite quadrature has unnormalized total absolute weight \(\sqrt n\). A node is a subset of \(n\) points of a commonly rotated \(N\)-root set; the common radius is \(e^{2\pi\operatorname{Re}c}\). The quadrature itself is proved in [contour-tail.md](contour-tail.md); no additional positivity assumption is made here.

Nonalias power sums are controlled by the \(h\) holes. Including the \(h\) external particles and using (8), one obtains at these nodes
\[
\|B_{\rm core}^{\,0}\|_\infty\le Ch\varepsilon_\beta,
\qquad
|B_e|\le Ch\varepsilon_\beta.
\tag{24}
\]
The superscript is projection onto the core trace hyperplane. Fourier multiples of \(N\) cancel internally in the first estimate. Their remaining scalar and external terms are bounded using the Fourier-degree factors in (8), which absorb possible powers of \(N\).

The inverse normal-form map moves a node by \(O(h\varepsilon_\beta/N)\), and the same power-sum estimates persist there. In the Weyl-denominator ratio, equivariance removes apparent collision denominators. At root subsets, numerator differences contain the same \(z_i-z_j\) factor as the denominator. The logarithm of this ratio is \(O(hN\varepsilon_\beta)\); the inverse Jacobian costs \(O(N\varepsilon_\beta)\), included for \(h\ge1\). This uses the derivative bound in (10), rather than a bound that grows with the number of close root pairs.

The external linear term requires particular care. Since \(\sum_iB_i=0\),
\[
c\sum_{\rm core}B_i+\sum_e\lambda_eB_e
=\sum_e(\lambda_e-c)B_e.
\tag{25}
\]
Its node bound is consequently
\[
Ch\varepsilon_\beta\sum_e|\lambda_e-c|,
\tag{26}
\]
rather than \(ChN\varepsilon_\beta\max_e|\lambda_e|\). The periodic scalar remainder costs \(O(h^2\varepsilon_\beta+\varepsilon_\beta)\). The completed-square correction fits the same estimates. Vector factors involving at least one external particle cost at most \(\exp[ChN(a+1)]\), since all real parts remain in the common strip.

The completed conditional integral, with its \(1/n!\) normalization, is therefore bounded by
\[
\sqrt n\exp\left[
ChN(a+1)+ChN\varepsilon_\beta
+Ch\varepsilon_\beta\sum_e|\lambda_e-c|
\right].
\tag{27}
\]
The finite quadrature is applied before taking the modulus of the core integral.

Each added normal vector, including its compensating shift of the remaining core, has \(\ell^1\) norm at most two. Thus, along a history with \(h<\kappa N\),
\[
\sum_e|\lambda_e-c|
\le C_\kappa\left[h(a+b)+\sum t\right].
\tag{28}
\]
The slope from the last term of (27) is at most \(C_\kappa h\varepsilon_\beta\). As \(h\le\kappa N\), the \(c_\kappa Na\) slope in (23) absorbs it uniformly in rank. Combining the bounds gives
\[
\sqrt N\exp\left[
-c_\kappa Nab\,h+ChN(a+1)-c'_\kappa Na\sum t
\right].
\tag{29}
\]
This is a loss of order \(hN/\beta^2\), with a cost of order \(hN/\beta\).

## Exact recursion and factorial count

A projection contour is the disjoint union, up to measure-zero boundaries, of its compact interior and its face-normal pieces. Thus
\[
\text{compact core}
=\text{completed core}
-\sum_{\text{proper face}}\text{face with normal cone}
\tag{30}
\]
is an identity of convergent contour integrals. Apply it to each core with fewer than \(\kappa N\) fixed coordinates; stop the branch once that threshold is reached. The core dimension strictly decreases, so this expansion is finite.

A step releasing \(\ell<n\) coordinates has normal Jacobian modulus \(\sqrt{(n-\ell)/n}\). Products are at most one. The Weyl normalization contributes \((n-\ell)!/n!\), which cancels the rank dependence of the label choices.

Explicitly, a history of batches \(\ell_1,\ldots,\ell_r\), with sum \(h\), has at most
\[
\frac{N!}{(N-h)!}\frac{2^h}{\ell_1!\cdots\ell_r!}
\]
choices and signs. Multiplying by \((N-h)!/N!\) leaves the second factor. The sum over compositions of \(h\) is at most \(C^h\); its generating series before sign choices is \(1/(2-e^x)\). Thus no \(\exp[O(N\log N)]\) factor is attached to an individual small-\(h\) boundary term.

Each normal integration in (29) costs at most \(C/(Na)\). Summing completed-core terms before stopping gives
\[
\sqrt N\sum_{h=1}^{\lceil\kappa N\rceil-1}
\left(\frac C{Na}\right)^h
\exp[-c_\kappa Nab\,h+ChN(a+1)]
\le C\sqrt N e^{-cN\delta^2/\beta^2},
\tag{31}
\]
when \(\beta\) is sufficiently small after \(\delta,\kappa\) are fixed.

## Stopping remainder

A stopping branch has \(h\ge\kappa N\) and Gaussian loss \(c_\kappa N^2ab\). At this stage the remaining compact face can be bounded in absolute value.

All real parts still lie in \([-a,a]\), so the entire Weyl denominator costs at most \(\exp[CN^2(a+1)]\). The modular remainder has baseline \(CN^2\varepsilon_\beta(a+b+1)\). Its slope in any normal parameter is at most \(CN\varepsilon_\beta\), because the full field is \(O(N\varepsilon_\beta)\) and each normal vector has \(\ell^1\) norm at most two. This is absorbed by the slope \(c_\kappa Na\).

The compact face volume and constant Jacobian cost at most \(\exp[O(N\log(N/\beta))]\). A cube section has at most \(N\) active coordinate inequalities at a vertex; a normal cone with one dependent generator can be triangulated into at most \(N\) simplicial cones. These factors and the finite history count fit the same coarse bound. Hence the total stopping remainder is at most
\[
\exp\left[
-c_\kappa N^2ab+CN^2(a+1)
+CN^2\varepsilon_\beta(a+b+1)
+O(N\log(N/\beta))
\right].
\tag{32}
\]
For fixed sufficiently small \(\beta\) and large \(N\), this is \(\exp[-cN^2\delta^2/\beta^2]\). Together with (31), it proves (4).

## Scope

This argument handles a compact tracefree polytope wholly inside the central modular chamber. It identifies that actual compact contribution with the evaluated analytic sector and controls its own completion boundary uniformly in rank. The trace constraint, face normal cone, and factorial normalization are retained.

It does not estimate the complement of this compact chart in the original torus. An external eigenvalue at circular separation \(1/3\) produces the pole ladder described in [contour-tail.md](contour-tail.md); those poles lie outside this deformation. Distinct compact contributions may also cancel after the full contour is assembled. A canonical lower bound still requires control of those complementary contributions; a four-charge local coefficient lower bound has additional inversion and localization requirements.

## Scalar normalization and exact action

Let \(D=N^2-1\), \(\Delta=(1+2\tau)/3\), \(p=e^{2\pi i\tau}\), and \(\widehat p=e^{-2\pi i/\tau}\). Use the additive elliptic gamma \(\Gamma_{\mathrm e}(x;\tau,\tau)\), abbreviated to \(\Gamma_{\mathrm e}(x)\), and the standard theta product
\[
\theta_0(x;\tau)=\prod_{m\ge0}
(1-e^{2\pi ix}p^m)(1-e^{-2\pi ix}p^{m+1}).
\]
With \(u_N=-\sum_{i<N}u_i\), the actual contribution from the single compact chart (2) is
\[
\mathcal I_{N,\delta}
=\frac{(p;p)_\infty^{2(N-1)}
\Gamma_{\mathrm e}(\Delta)^{3(N-1)}}{N!}
\int_{\mathcal P_{N,\delta}}
\prod_{i<j}
\frac{\Gamma_{\mathrm e}(\Delta+u_{ij})^3
\Gamma_{\mathrm e}(\Delta-u_{ij})^3}
{\Gamma_{\mathrm e}(u_{ij})\Gamma_{\mathrm e}(-u_{ij})}
\,du_1\cdots du_{N-1}.
\tag{33}
\]
No sum over center-related charts is included in this definition.

The polynomial in the exact equal-angular modular gamma identity is
\[
Q_\tau(x)
=-\frac{B_3(x)}{6\tau^2}
+\frac{B_2(x)}{2\tau}
-\frac5{12}B_1(x)+\frac{\tau}{12},
\]
where \(B_j\) are the Bernoulli polynomials. Each chiral factor contributes \(e^{2\pi iQ_\tau(x)}\) times its exact transformed theta and \(\psi\) products. The gamma identity, the theta transformation, and the Pochhammer transformation used below are recorded in [González Lezcano–Hong–Liu–Pando Zayas, Appendix A.2, equations (143)–(145)](https://arxiv.org/html/2007.12604v3#A1.SS2). In the present central chamber no bracket shift is required for \(\Delta\pm u_{ij}\).

Direct polynomial expansion gives
\[
\begin{aligned}
6\pi iQ_\tau(\Delta)
&=-\frac{\pi i\Delta^3}{\tau^2}
+\frac{\pi i}{6\tau}+\frac{5\pi i}{12}
+\frac{\pi i\tau}{6},\\
6\pi i\bigl[
Q_\tau(\Delta+u)+Q_\tau(\Delta-u)-2Q_\tau(\Delta)
\bigr]
&=\frac{\pi i(1+2\tau)}{\tau^2}u^2.
\end{aligned}
\tag{34}
\]
There are \(D\) adjoint weights, counting the \(N-1\) Cartan weights. Consequently the first line supplies \(D\) times its displayed scalar exponent, while the second supplies the quadratic term for each unordered pair.

The paired vector factor is exactly
\[
\frac1{\Gamma_{\mathrm e}(u)\Gamma_{\mathrm e}(-u)}
=\theta_0(u;\tau)\theta_0(-u;\tau).
\]
For \(u=-i\tau\lambda\), its modular transformation is
\[
\theta_0(u;\tau)\theta_0(-u;\tau)
=
\exp\left[-\frac{2\pi iu^2}{\tau}
-\frac{\pi i}{3\tau}-\frac{\pi i\tau}{3}\right]
(2\sinh\pi\lambda)^2\,V(\lambda;\widehat p),
\tag{35}
\]
where \(V\) consists of the remaining transformed theta products. The modular phase \(e^{\pi i}=-1\) cancels the sign in
\((1-e^{2\pi\lambda})(1-e^{-2\pi\lambda})
=-(2\sinh\pi\lambda)^2\).
Combining (34) and (35), the pair quadratic is
\(\pi iu^2/\tau^2=-\pi i\lambda^2\).
On the trace hyperplane,
\(\sum_{i<j}(\lambda_i-\lambda_j)^2=N\sum_i\lambda_i^2\),
which gives exactly the Gaussian in (3).

The remaining scalar cancellation uses
\[
(p;p)_\infty^{2(N-1)}
=(-i\tau)^{-(N-1)}
\exp\left[-\frac{\pi i(N-1)}6
\left(\tau+\frac1\tau\right)\right]
(\widehat p;\widehat p)_\infty^{2(N-1)}.
\tag{36}
\]
Both the \(1/\tau\) and the \(\tau\) scalar coefficients cancel, since
\[
D-N(N-1)-(N-1)=0.
\]
The powers \((-i\tau)^{\pm(N-1)}\) also cancel: the positive power comes from \(du_1\cdots du_{N-1}=(-i\tau)^{N-1}d\lambda_1\cdots d\lambda_{N-1}\).
Finally, the induced trace-hyperplane measure in (3) satisfies
\[
d_{H_N}\lambda=\sqrt N\,d\lambda_1\cdots d\lambda_{N-1}.
\]
All residual transformed products, including \((\widehat p;\widehat p)_\infty^{2(N-1)}\), are retained in the exact \(e^{R_N}\) of [cardy-lower.md](cardy-lower.md), equations (11)–(19). None is absorbed into an asymptotic scalar error. Thus
\[
\boxed{
\mathcal I_{N,\delta}
=\frac{\chi_N}{\sqrt N}
\exp\left[-\frac{\pi iD\Delta^3}{\tau^2}
+\frac{5\pi iD}{12}\right]J_{N,\delta},
\qquad |\chi_N|=1.
}
\tag{37}
\]
Here \(\chi_N=1\) when the complex trace measure and the compact-contour orientation are transported directly from (33). Retaining \(\chi_N\) allows for the harmless orientation and Vandermonde phase conventions used in different Chern–Simons formulas. It has no effect on the modulus; no rank-dependent positive factor is hidden in it.

Write \(J_{N,\mathrm{an}}=\mathcal Z_{SU(N),N}^{-}[1]F_N\), with the induced trace measure. The center Gaussian in the full \(U(N)\) integral has modulus \(N^{-1/2}\), while the full level-\(N\) integral has modulus one. Therefore
\(|\mathcal Z_{SU(N),N}^{-}[1]|=\sqrt N\).
Equations (5) and (37) give
\[
\log|\mathcal I_{N,\delta}|
=D\,\operatorname{Re}\left(-\frac{\pi i\Delta^3}{\tau^2}\right)
+\log|F_N|
+O(e^{-cN\delta^2/\beta^2}).
\tag{38}
\]
The explicit \(N^{-1/2}\) in (37) cancels the pure-sector \(\sqrt N\). In particular there is no \(N\log N\) normalization loss.

For the ray (1), the real polynomial action is exactly
\[
\boxed{
\operatorname{Re}\left(-\frac{\pi i\Delta^3}{\tau^2}\right)
=\frac{\pi^3}{6\sqrt3\,\beta^2}
-\frac{\pi^2}{3\beta}
+\frac{4\beta}{27}.
}
\tag{39}
\]
The estimate \(F_N=1+O(\beta^{-1}e^{-c/\beta})\) from [cardy-lower.md](cardy-lower.md), equation (26), is uniform in \(N\ge2\). In the order of choice stated above, (38) therefore yields
\[
\log|\mathcal I_{N,\delta}|
=(N^2-1)\left(
\frac{\pi^3}{6\sqrt3\,\beta^2}
-\frac{\pi^2}{3\beta}
+\frac{4\beta}{27}\right)
+O(\beta^{-1}e^{-c/\beta})
+O(e^{-cN\delta^2/\beta^2}).
\tag{40}
\]
In particular this implies the compact-piece lower bound
\[
\log|\mathcal I_{N,\delta}|
\ge \frac{\pi^3(N^2-1)}{6\sqrt3\,\beta^2}
-\frac{CN^2}{\beta}-O_\beta(1).
\]
This is a normalization and growth statement for the single contribution (33). The unestimated complementary contour can still cancel it, so (40) is not a canonical lower bound for the full index.
