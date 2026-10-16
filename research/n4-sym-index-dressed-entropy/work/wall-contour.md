# Pole-safe trace contour at a chiral wall

Date: 2026-10-17. This note constructs a bounded-strip completion of the actual compact trace core at one chiral wall. The new contour avoids the light pole ladder and is homologous to the usual tilted hyperbolic trace contour for every Laurent-polynomial insertion. Its fixed-rank absolute integrability then extends a polynomial insertion identity to holomorphic periodic insertions by Laurent approximation.

The construction also gives an absolutely convergent exact finite-\(\tau\) completion when the modular remainder contains a sufficiently small linear-times-periodic term. A separate determinant expansion, combined with the inserted minor duality of [wall-minor.md](wall-minor.md), proves a rank-uniform compact-core connection for the **pure hyperbolic wall model**. For the full finite-\(\tau\) insertion, a relative compact-core approximation remains unproved. The geometry explains why the original face recursion cannot simply be reused.

A later argument in [wall-boundary.md](wall-boundary.md) proves an upper bound for the actual compact integral with the full insertion on the one-sided common-mass domain. It uses a finite FI split and product completion, rather than a sparse decomposition of the balanced graph below. The unproved relative approximation and the limitations of this graph remain distinct from that new upper bound. The direct compact Ward hierarchy proposed at the end is derived in [wall-boundary-transport.md](wall-boundary-transport.md), with its remaining functional-norm gap stated there.

## Wall domain

Use the notation of [wall-duality.md](wall-duality.md). There is one external holonomy \(t=1/3+s\), a core of rank \(n=N-1\), its conditional center \(c=-t/n\), and
\[
u_j=c-i\tau\lambda_j,\qquad
\sum_j\lambda_j=0,\qquad
\mu=i\left(\frac23+\frac{c-s}{\tau}\right).
\tag{1}
\]
The light determinant is \(\Gamma_h(\lambda_j+\mu;i,i)^3\), and its extracted Gaussian has bare level
\[
K=N-\frac32=n-\frac12.
\tag{2}
\]
Write \(\Gamma_h(z)=\Gamma_h(z;i,i)\). The argument below also permits three separate masses \(\mu_1,\mu_2,\mu_3\).

Fix \(0<r_0<r_1<1\) and \(M<\infty\). The mass domain used here is
\[
0\le\operatorname{Re}\mu_a\le M,\qquad
r_0\le\operatorname{Im}\mu_a\le r_1,
\qquad a=1,2,3.
\tag{3}
\]
For the physical equal-angular ray, real \(s-c\le0\) sufficiently close to zero gives this domain. Indeed,
\[
\mu=\frac{2i}{3}-\frac{i(s-c)}{\tau};
\]
\(i/\tau\) has positive real part and negative imaginary part. Thus (3) includes the wall itself and a one-sided physical neighborhood of width \(O(|\tau|)\). No rank-uniform two-sided neighborhood is asserted.

Let
\[
H_n=\{y\in\mathbb R^n:\sum_jy_j=0\},\qquad
P_n=H_n\cap[-1,1]^n.
\]
Fix \(0<\delta<1/12\) and put
\[
a=\frac{3\pi\delta}{2\beta},\qquad
b=\frac{\sqrt3\pi\delta}{2\beta},\qquad a/b=\sqrt3.
\tag{4}
\]
The original compact core \(|u_j-c|\le\delta\) maps to
\[
\mathcal C_{\mathrm{cmp}}=(-a+ib)P_n,
\tag{5}
\]
with the orientation transported from its original real coordinates. As a set this is also \((a-ib)P_n\).

## Why the projection contour fails

The projection graph from [clump-contour.md](clump-contour.md),
\[
\lambda=-a\,\operatorname{proj}_{P_n}(y/b)+iy,
\tag{6}
\]
is unsuitable once the light determinant is present. This is an actual pole collision, not merely the absence of a convenient bound.

For \(n\ge3\), take
\[
v=(1,-1,0,\ldots,0),\qquad
w=t\left(e_1-\frac1n\mathbf1\right),\qquad
y=bv+w,\qquad t\ge0.
\tag{7}
\]
Here \(w\) is an outward normal at \(v\), so \(\operatorname{proj}_{P_n}(y/b)=v\). If \(\mu=ir\), then at \(t=n(r+m)\), \(m\ge0\), each coordinate with \(v_j=0\) gives
\[
\lambda_j=-i(r+m).
\tag{8}
\]
This is a pole of \(\Gamma_h(\lambda_j+ir)\). Trace compensation has moved an inactive core coordinate onto the light pole ladder. Consequently the unmodified projection deformation and its pole-free affine face recursion do not apply at this wall.

## A bounded-strip replacement

For \(y\in H_n\), \(y\ne0\), define
\[
t_j=\min(|y_j|/b,1),\qquad
T_\pm=\sum_{\pm y_j>0}t_j,\qquad
T=\max(T_+,T_-),
\]
and
\[
v_j(y)=
\begin{cases}
t_jT_-/T,&y_j>0,\\
-t_jT_+/T,&y_j<0,\\
0,&y_j=0.
\end{cases}
\tag{9}
\]
Set \(v(0)=0\). Both \(T_+\) and \(T_-\) are positive away from zero because \(\sum_jy_j=0\). The map is continuous and piecewise smooth; near zero it is exactly \(y/b\).

The following properties are immediate or follow from one-variable inequalities:
\[
\begin{gathered}
\sum_jv_j=0,\qquad |v_j|\le1,\qquad
\operatorname{sgn}v_j=\operatorname{sgn}y_j\quad(y_j\ne0),\\
v(y)=y/b\quad(y\in bP_n),\\
v(y)\cdot y\ge\frac12\|y\|_1-\frac14bn,\\
|v_j(y)|\ge\frac1n\min(|y_j|/b,1).
\end{gathered}
\tag{10}
\]
For the coercive estimate, one sign group is unscaled in (9), its absolute coordinates sum to \(\|y\|_1/2\), and
\[
q\min(q/b,1)\ge q-b/4.
\]
For the last estimate, write \(S=\sum_{y_j>0}y_j=\sum_{y_j<0}|y_j|\). Each \(T_\pm\) is at least \(\min(S/b,1)\) and at most \(\min(S/b,n)\), so \(T_{\min}/T_{\max}\ge1/n\).

There is also a sharper global bound useful for a stopping remainder:
\[
v(y)\cdot y\ge
\frac14\sum_j\min(y_j^2/b,|y_j|).
\tag{10a}
\]
To prove it, again put \(S=\|y\|_1/2\) and let \(T_{\min}\) be the unscaled sign group's clipping total. If \(T_{\min}\le S/(2b)\), that group's contribution is at least \(S-bT_{\min}\ge S/2\), while the sum on the right without \(1/4\) is at most \(2S\). Otherwise \(T_{\min}/T_{\max}\ge T_{\min}/(S/b)>1/2\), so every contribution loses at most a factor two. In particular, if at least \(r\) coordinates satisfy \(|y_j|\ge b\), then \(v(y)\cdot y\ge rb/4\).

Define the new cycle
\[
\boxed{\quad
\Gamma_{n,a,b}:\ \lambda(y)=-av(y)+iy,\qquad y\in H_n.
\quad}
\tag{11}
\]
It lies in the trace hyperplane, satisfies \(|\operatorname{Re}\lambda_j|\le a\), and contains exactly the compact contour (5) on \(y\in bP_n\). Each nonzero coordinate lies in quadrant II or IV. The light poles are
\[
\lambda_j=-\mu_a-im,\qquad m\ge0.
\tag{12}
\]
Under (3), they lie in the lower-left quadrant or on its imaginary boundary, so the cycle avoids them.

More quantitatively, every coordinate is separated from every pole by at least
\[
d_n=\min\left\{\frac{r_0}{2},
\frac an\min\left(\frac{r_0}{2b},1\right)\right\}>0.
\tag{13}
\]
If \(y_j\ge-r_0/2\), the imaginary separation is at least \(r_0/2\). Otherwise \(\operatorname{Re}\lambda_j\ge (a/n)\min(r_0/(2b),1)\), whereas the pole has nonpositive real part. The bound is allowed to shrink with \(n\); fixed-rank continuity will suffice below.

The same fixed cycle works in an open, rank-dependent complex neighborhood of each wall mass. Perturb each \(\mu_a\) by less than \(d_n/4\) from a compact subinterval of \(i(r_0,r_1)\). The pole gap remains at least \(d_n/2\), after slightly reducing the initial imaginary-margin interval. The convergence proof below is unchanged, with the same \(O(1+\log n)\) loss. Therefore the pure contour integral is holomorphic in the masses on this neighborhood. The exact semilinear integral in (27) is also holomorphic there whenever the strict slope condition (25) persists. This gives local continuation from \(\operatorname{Re}\mu_a>0\) through the physical wall at every fixed rank, without moving the contour or adding residues. Its neighborhood need not be uniform in rank for an identity continued in this way.

## Hyperbolic homology and convergence

Let
\[
\Omega_n(\lambda)
=\frac1{n!}e^{-\pi iK\sum_j\lambda_j^2}
D_n(\lambda)^2
\prod_{j=1}^n\prod_{a=1}^3\Gamma_h(\lambda_j+\mu_a)
\,d_{H_n}\lambda,
\qquad
D_n=\prod_{j<k}2\sinh\pi(\lambda_j-\lambda_k).
\tag{14}
\]
Here \(d_{H_n}\lambda\) means the holomorphic volume form induced by the real Euclidean trace measure and continued along the contour. It is not the positive surface-area measure of a curved cycle.

For \(n\ge3\), sufficiently large \(a\) at fixed \(a/b=\sqrt3\), and masses in (3), the contour (11) is absolutely integrable for \(\Omega_n\). It has the same oriented integral as the standard tilted trace plane for every fixed Laurent-polynomial insertion in \(z_j=e^{2\pi\lambda_j}\):
\[
\boxed{
\int_{\Gamma_{n,a,b}}P(e^{2\pi\lambda})\,\Omega_n
=
\int_{e^{-i\pi/6}H_n}P(e^{2\pi\lambda})\,\Omega_n.
}
\tag{15}
\]
Orientations in (15) are matched through (5). The rank-one trace-duality application uses \(n\ge4\), as in [wall-duality.md, equation (22)](wall-duality.md).

For a direct deformation, use
\[
\lambda_s(y)
=-a\left[(1-s)y/b+s\,v(y)\right]+iy,
\qquad 0\le s\le1.
\tag{16}
\]
At \(s=0\) this is the tilted plane; at \(s=1\) it is (11). Every coordinate retains its quadrant, and (13) remains valid. Therefore no light pole is crossed.

Here is a useful convergence proof that does not assume a rank-uniform electric total-variation bound. Put
\[
q_j=|\operatorname{Re}\lambda_{s,j}|
=a\left[(1-s)|y_j|/b+s|v_j(y)|\right].
\]
The shift relation
\[
\Gamma_h(z+i)=-2i\sinh(\pi z)\Gamma_h(z)
\tag{17}
\]
reduces the imaginary coordinate to a fixed strip. The standard hyperbolic asymptotic on that fixed strip is at most exponential in \(|\operatorname{Re}z|\). Upward shifts cost at most \(\pi|\operatorname{Re}z|+C\) each. For downward shifts the relevant real part is positive, and
\[
|2\sinh(\pi z)|\ge
c\,\min(\operatorname{Re}z,1)e^{\pi\operatorname{Re}z}
\qquad(\operatorname{Re}z>0).
\]
Using (13), the possible reciprocal loss is \(O(1+\log n)\) per shift. Hence, uniformly in \(s\), an upper bound sufficient for convergence is
\[
\log\left|
\prod_{j,a}\Gamma_h(\lambda_{s,j}+\mu_a)
\right|
\le
3\pi\sum_jq_j|y_j|
+C\sum_jq_j
+C(1+\log n)\|y\|_1+Cn.
\tag{18}
\]
The constants depend on the compact mass domain and \(a/b\), but not on \(n\). Zeros of the gamma function only improve this upper bound.

The Gaussian contributes \(-2\pi K\sum_jq_j|y_j|\). Combining with (18) leaves
\[
-2\pi(n-2)a
\left[(1-s)\|y\|_2^2/b+s\,v(y)\cdot y\right].
\tag{19}
\]
This is the effective-level margin \(K-3/2=n-2>0\). The Vandermonde costs at most
\[
2\pi(n-1)\sum_jq_j+Cn^2.
\]
A fixed Laurent polynomial contributes only another constant multiple of \(\sum_jq_j\). Absorb the parts proportional to \((1-s)\|y\|_1\) into half of the quadratic term. Then use (10) and
\[
\|y\|_2^2/b\ge\|y\|_1-bn/4.
\]
The resulting majorant is
\[
C_{n,a,b,P}\exp\left\{
-\bigl[\pi(n-2)a-C(1+\log n)\bigr]\|y\|_1
\right\}.
\tag{20}
\]
Increasing \(a\) makes the bracket positive for every \(n\ge3\). Derivatives of the piecewise smooth graph, including the homotopy-cylinder Jacobian, add only fixed-rank polynomial factors. Thus the caps at infinity vanish, and Cauchy deformation proves (15). Corners may be treated by subdivision or by approximation inside the same pole-free region.

The constant \(C_{n,a,b,P}\) can grow rapidly with rank. That does not weaken (15) or the analytic-extension argument below. It must not be interpreted as a bound on a normalized large-rank index.

## Holomorphic periodic insertion

For \(\eta>0\), let
\[
\mathcal A_{a+\eta}
=\left\{z\in(\mathbb C^\times)^n:
e^{-2\pi(a+\eta)}<|z_j|<e^{2\pi(a+\eta)}
\text{ for all }j\right\}.
\tag{21}
\]
If \(F\) is symmetric and holomorphic on this product annulus, define
\[
\mathcal L_n[F]
=\int_{\Gamma_{n,a,b}}F(e^{2\pi\lambda})\,\Omega_n.
\tag{22}
\]
Only its restriction to \(\prod_jz_j=1\) matters. The integral exists and, for each fixed \(n\),
\[
|\mathcal L_n[F]|
\le C_{n,a,b,\mu}\,
\sup_{|\log|z_j||\le2\pi a}|F(z)|.
\tag{23}
\]
This follows directly from fixed-rank absolute integrability on (11).

Symmetric Laurent polynomials approximate \(F\) uniformly on the closed smaller annulus. For example, truncate its convergent Laurent series and average the truncation over permutations. By (15), every such polynomial has its standard hyperbolic integral and hence its polynomial rank-duality image. By (23), the electric integrals of the truncations converge to (22).

Consequently, any polynomial insertion identity whose magnetic side is continuous in the same annulus norm extends to \(F\). In the present application the magnetic continuity is supplied by the separate root-annulus and symbol estimate. Neither a pointwise interpretation of the magnetic virtual alphabet nor a rank-uniform bound for the electric absolute integral is required for this step. The map (22) is the specified analytic continuation of the polynomial functional on a bounded-strip trace contour.

## Exact finite-\(\tau\) completion

The exact modular identities can be used on (11), before taking a small-\(\beta\) limit. Strip off the explicit wall scalar and the light quadratic factor as in [wall-duality.md, equations (7)–(12)](wall-duality.md). Write the remaining density in the form
\[
e^{R_{\tau,n}(\lambda)}\Omega_n(\lambda),\qquad
R_{\tau,n}=A_{\tau,n}(z)+\sum_j\lambda_jB_{\tau,n,j}(z),
\tag{24}
\]
where the functions are holomorphic and periodic on a slightly larger real strip. On the trace hyperplane the vector \(B\) can be projected to have zero sum without changing (24).

There are two distinct assertions here.

First, any remainder of form (24) with finite strip norm for \(A\) and
\[
\|B\|_\infty<
\frac12\bigl[\pi(n-2)a-C(1+\log n)\bigr]
\tag{25}
\]
has an absolutely convergent integral on (11). Indeed,
\[
\operatorname{Re}R_{\tau,n}
\le \|A\|_\infty+\|B\|_\infty(na+\|y\|_1),
\]
and (20) absorbs its slope. The sufficient criterion is deliberately stronger than necessary.

Second, the exact elliptic remainder in the present wall scaling satisfies this criterion for sufficiently small \(\beta\), independently of \(n\). The heavy core factors stay in the central modular chamber since \(2\delta<1/3\). The other external chiral orientation and the external vector factors stay a fixed distance from their light walls; their leading scalar and linear terms are included in the stripped polynomial normalization. The extracted light correction \(E_\tau(w)\) is given exactly in [wall-duality.md, equations (8)–(10)](wall-duality.md). Its series is holomorphic here because \(|\operatorname{Im}w|\le a+O(1)\), while its transformed nome is \(e^{-3\pi^2/\beta}\). The corresponding Fourier series, with a fixed spare strip, give
\[
\|A_{\tau,n}\|_\infty\le Cn^2\epsilon_\beta,\qquad
\|B_{\tau,n}\|_\infty\le Cn\epsilon_\beta,\qquad
\epsilon_\beta\le C\beta^{-C_0}e^{-c_\delta/\beta},
\tag{26}
\]
after the light hyperbolic determinant has been kept exactly. The estimates include the one-body external terms. Counting the core pair factors gives the powers of \(n\); the exponential margin follows from the heavy chamber gap and from \(3\pi^2/\beta-2\pi a>0\). Thus (25) holds when \(\beta\) is sufficiently small.

This defines an actual convergent elliptic continuation of the compact core, with no crossed light residues:
\[
\mathcal J_{\tau,n}^{\mathrm{comp}}
=\int_{\Gamma_{n,a,b}}e^{R_{\tau,n}}\Omega_n.
\tag{27}
\]
The modular transformation in (24) is exact on the contour. It is not an asymptotic replacement of the light factor. However, (15) only identifies the pure hyperbolic functional with periodic insertions: it does not by itself convert the semilinear insertion \(e^{\lambda\cdot B}\) in (27) to a magnetic insertion. The separate common-mass evolution in [wall-transport.md](wall-transport.md) gives an upper bound with this full insertion on the completed contour. It does not estimate the exterior in (28).

The cycle contains (5), so there is also the exact chain decomposition
\[
\boxed{
\mathcal J_{\tau,n}^{\mathrm{cmp}}
=
\mathcal J_{\tau,n}^{\mathrm{comp}}
-\int_{\Gamma_{n,a,b}\,:\,y\notin bP_n}
e^{R_{\tau,n}}\Omega_n.
}
\tag{28}
\]
The first term is the specified completed contour; the left side is the actual compact piece after the same scalar stripping. All integrals use the inherited orientation. Equation (28) establishes the contour and its exact finite-\(\tau\) insertion, but does not bound the exterior relative to the completed term.

## Boundary obstruction

The replacement graph is deliberately different from the projection graph. Its balancing ratios \(T_{\min}/T_{\max}\) depend on the remaining coordinates. Fixing some external coordinates therefore does not leave the affine conditional core used in [clump-contour.md](clump-contour.md). The old normal-cone recursion is not an identity for (11).

An analogous safe graph can contain a shifted conditional cube
\[
Q_E=\{q\in H_m:-1+A/m\le q_j\le1+A/m\}.
\]
Use clipping heights \(L_+=1+A/m\) and \(L_-=1-A/m\) on the two sign groups. For \(|A|<m\), its support estimate becomes
\[
v(y)\cdot y\ge
\frac12\min(L_+,L_-)\|y\|_1-Cbm.
\tag{29}
\]
The global real strip is retained after adding the conditional center. This geometric observation is insufficient for recursion, because the determinant then has effective mass \(\mu+c_{\mathrm{new}}\). Normal motion can drive that mass through the pole ladder, exactly as (7)–(8) demonstrate for the projection contour. Such crossings require contour detours or explicit residue terms.

The current finite-\(\tau\) result is therefore precise: a pole-safe, bounded-strip trace contour realizes the analytic periodic hyperbolic functional and the exact semilinear completion on a one-sided wall domain. To obtain its rank-uniform compact-core connection from (28), a new exterior estimate must retain cancellation and account for the conditional mass shifts. The pure hyperbolic model admits the different determinant argument below.

## Dense exterior on the bounded graph

The sharper coercivity (10a) already controls the part of the exact finite-\(\tau\) exterior with a positive fraction of coordinates outside the compact box. Let
\[
\mathcal T_r=\{y\in H_n:\#\{j:|y_j|\ge b\}\ge r\}.
\]
Under (26), absolute integration on the graph gives
\[
\int_{\Gamma_{n,a,b}|_{\mathcal T_r}}
\left|e^{R_{\tau,n}}\Omega_n\right|
\le
\exp\left[
-cnrab+Cn^2(a+1)+Cn^2\epsilon_\beta
+Cn^2(b/a)\epsilon_\beta^2+O(n\log n)
\right].
\tag{30}
\]
The constants can be chosen uniformly on the compact mass domain.

For clarity, set \(I(y)=\sum_j\min(y_j^2/b,|y_j|)\). Then
\[
\|y\|_1\le I(y)+\sqrt{nbI(y)}.
\]
Equations (18) and (10a) leave damping \(cn aI(y)\). The linear slope from the modular remainder and the possible pole proximity is \(O(n\epsilon_\beta+\log n)\). Its \(I(y)\) term is absorbed directly; Young's inequality applied to its square-root term costs
\(O((n^2\epsilon_\beta^2+\log^2n)b/a)\).
The Weyl denominator on the real strip costs \(O(n^2a)\), and the bounded graph Jacobian and remaining Gaussian/Laplace integral cost \(O(n\log n)\). Finally, \(I(y)\ge rb\) on \(\mathcal T_r\); retain half the damping for integration and use the other half for the displayed loss.

Thus \(r\ge\kappa n\) gives \(\exp[-c_\kappa n^2ab]\) after \(\delta,\kappa\) are fixed and \(\beta\) is sufficiently small. This is an actual estimate on the bounded graph. What remains missing at finite \(\tau\) is an exact sparse-exterior expansion whose stopping remainder is such a chain. The determinant expansion below provides a different exact expansion for the pure model.

## Compact hyperbolic core

There is a rank-uniform compact connection for the pure hyperbolic integrand (14). The argument uses inclusion-exclusion, or equivalently complementary minors of a Hankel moment matrix, and does not use the pole-unsafe projection graph.

Let \(\sigma=e^{-i\pi/6}\), \(R=\delta/|\tau|=\sqrt{a^2+b^2}\), and
\[
\mathcal H_n=\int_{\sigma H_n}\Omega_n,\qquad
\mathcal H_{n,R}=
\int_{\substack{\lambda=\sigma u,\ u\in H_n\\|u_j|\le R}}
\Omega_n.
\tag{31}
\]
The latter is precisely the compact hyperbolic integral over (5). Assume equal masses \(\mu\) in the one-sided domain (3), with \(M\) chosen small enough to lie in the compact mass neighborhood used in the rank-one asymptotic of [wall-duality.md, equations (22)–(23)](wall-duality.md). That asymptotic gives
\[
e^{-Cn}\le|\mathcal H_n|\le e^{Cn}
\tag{32}
\]
for sufficiently large \(n\). The uniform theorem below is asserted on this one-sided mass domain, including the wall \(\operatorname{Re}\mu=0\). The fixed-rank continuation proved above extends the analytic identities locally through the wall; it does not extend the uniform inequality to a fixed two-sided mass neighborhood.

Using the inserted-minor identity and estimate of [wall-minor.md, equations (10) and (39)](wall-minor.md), there exist \(R_0,c,C>0\), independent of \(n\), such that for \(R\ge R_0\) and all sufficiently large \(n\),
\[
\boxed{
\left|\frac{\mathcal H_{n,R}}{\mathcal H_n}-1\right|
\le C e^{-cnR^2}.
}
\tag{33}
\]
Thus the actual compact pure hyperbolic core has the same eventually nonzero value, up to an exponentially small relative error, as its completed rank-one dual. Since \(R\asymp\delta/\beta\), the error is \(O(e^{-cn\delta^2/\beta^2})\).

### Exact cutoff identity

Write \(\gamma=\sigma\mathbb R\), \(\gamma_R=\{\sigma u:|u|>R\}\), and
\[
w_0(x)=e^{-\pi iKx^2}\Gamma_h(x+\mu)^3.
\]
Define the untraced rank-\(m\) functional, always at the fixed level \(K=n-1/2\),
\[
\mathcal U_{m,K}[P;L]
=\frac1{m!}\int_{\gamma^m}
\prod_{j=1}^m w_0(x_j)e^{-\pi iLx_j}
D_m(x)^2P(e^{2\pi x})\,d^mx.
\tag{34}
\]
For \(r\) selected exterior particles put \(m=n-r\), \(z_\ell=e^{2\pi x_\ell}\), \(X=\sum_{\ell=1}^r x_\ell\), and
\[
P_x(Z_1,\ldots,Z_m)
=\prod_{j=1}^m\prod_{\ell=1}^r(Z_j-z_\ell)^2.
\tag{35}
\]
The cross Vandermonde is exactly
\[
\prod_{j,\ell}
\bigl(2\sinh\pi(x_j-x_\ell)\bigr)^2
=
\left(\prod_{\ell=1}^r z_\ell^{-m}\right)
\left(\prod_{j=1}^m Z_j^{-r}\right)P_x(Z).
\]
The factor \(\prod_jZ_j^{-r}\) shifts the core FI variable to \(L-2ir\). Consequently the \(r\)-particle exterior term is
\[
\begin{aligned}
\mathcal E_r
={}&\frac{\sqrt n}{2r!}
\int_{\sigma^{-1}\mathbb R}dL
\int_{\gamma_R^r}
\prod_{\ell=1}^r
\left[w_0(x_\ell)e^{-\pi iLx_\ell}z_\ell^{-m}\right]
D_r(x)^2\\
&\hspace{30mm}\times
\mathcal U_{m,K}[P_x;L-2ir]\,d^rx .
\end{aligned}
\tag{36}
\]
For \(r=0\), this is \(\mathcal H_n\). The FI formula is initially read with Gaussian Abel regularization; equivalently, one may define every \(\mathcal E_r\) directly on the tilted trace hyperplane with the specified \(r\) coordinates exterior. The latter definition is absolutely convergent. The factor \(\sqrt n\) converts the trace delta measure to the induced measure. The \(1/r!\) and the core's \(1/m!\) retain the original Weyl normalization after choosing the \(r\) labels.

Pointwise inclusion-exclusion on the real parameters \(u_j\) gives the finite exact identity
\[
\boxed{
\mathcal H_{n,R}
=\sum_{r=0}^n(-1)^r\mathcal E_r.
}
\tag{37}
\]
No inverse moment matrix, zero-free FI determinant, or movement of a conditional light pole is required.

For comparison, put
\[
M_{jk}(L)=\int_\gamma
w_0(x)e^{-\pi iLx}z^{j+k-(n-1)}\,dx,
\qquad 0\le j,k<n.
\]
Andreief's identity gives \(\det M(L)=\mathcal U_{n,K}[1;L]\); restricting the one-body integral to \(\gamma\setminus\gamma_R\) gives the compact product-domain determinant before trace projection. Its complementary-minor expansion is the same identity (37).

An order-\(r\) complementary minor is a rank-\(m=n-r\) integral at level \(K=n-1/2\), FI variable \(L-2ir\), and insertion
\[
s_\lambda(Z)s_\nu(Z),\qquad \lambda,\nu\subseteq r^m.
\tag{38}
\]
The minor has magnetic rank \(r+1\), while the flavor count remains three. This differs from a physical configuration with \(r+1\) external chiral walls, whose flavor count would also grow.

### Sparse exterior estimate

Fix a sufficiently small \(\kappa>0\). The inserted-minor result in [wall-minor.md, equation (39)](wall-minor.md), applied to (36), gives
\[
|\mathcal E_r|
\le
\frac{e^{Cn(r+1)}}{r!}
\int_{\{|u_\ell|>R\}}
\exp\left[
-cn\sum_{\ell=1}^r u_\ell^2
+Cn\sum_{\ell=1}^r|u_\ell|
\right]d^ru,
\qquad 1\le r\le\kappa n.
\tag{39}
\]
Polynomial factors in \(n\), including the trace-measure factor, are included in \(e^{Cn(r+1)}\).

The mechanism is important. The exact three-flavor duality sends the completed rank-\(m\) core to magnetic rank \(h=r+1\). After the FI integral, with \(Y\) the magnetic sum and \(X\) the external electric sum, the joint quadratic contains
\[
\pi i\left[
K\sum_{\alpha=1}^{h}y_\alpha^2-(Y-X)^2
-K\sum_{\ell=1}^r x_\ell^2
\right].
\tag{40}
\]
Put \(x_\ell=e^{-i\theta}u_\ell\), \(y_\alpha=e^{i\theta}v_\alpha\), \(\theta=\pi/6\). Then \(XY\) is real, so its contribution is a phase. The magnetic quadratic has a positive margin for \(h\le\kappa n\); the external Gaussian retains \(-cn\sum u_\ell^2\).

The cofactor insertions do not destroy this margin. A partition in \(r^m\) has at most \(r\) columns, so
\[
s_\lambda(1^m)\le2^{rm},\qquad |\lambda|\le rm.
\]
On the magnetic side the appropriate representative is the supersymmetric Schur polynomial \(s_\lambda(A_3-V_h)\), not an arbitrary polynomial with the same values on a single root set. The explicit insertion map and Schur estimate in [wall-minor.md, equations (28)–(31)](wall-minor.md) give coefficient cost \(e^{Cmh}\) and degree at most \(m\) in each magnetic variable. Its linear exponential growth is absorbed into the magnetic Gaussian at cost \(e^{Cnh}\), by that note's equation (34). The external characteristic-polynomial coefficients cost at most \(e^{Cnr+Cn\sum|u_\ell|}\), by its equations (36)–(37). These estimates give (39), retaining the complex core integral until after duality.

For \(R\) sufficiently large, (39) yields
\[
\sum_{1\le r\le\kappa n}|\mathcal E_r|
\le C e^{-cnR^2}.
\tag{41}
\]
Constants in (41) have been adjusted to absorb the terms \(Cn(r+1)\) and the linear tail growth.

### Dense exterior estimate

For \(r\ge\kappa n\), return to the original pure hyperbolic integral on \(\sigma H_n\) and take its absolute value there. The fixed-angle hyperbolic asymptotic contributes only \(C\sum_j u_j^2+Cn\), while the Vandermonde contributes \(Cn\sum_j|u_j|\). The Gaussian has coefficient of order \(n\). Completing the square and retaining half its decay gives
\[
|\mathcal E_r|
\le \binom nr
\exp\left[-cnrR^2+Cn^2+O(n\log n)\right].
\tag{42}
\]
The restriction that \(r\) specified coordinates lie outside gives \(\sum_j u_j^2\ge rR^2\); the trace constraint can only strengthen this loss. The binomial factor accounts for the chosen labels when the original \(1/n!\) normalization is used.

Summing (42) for \(r\ge\kappa n\) gives
\[
\sum_{r\ge\kappa n}|\mathcal E_r|
\le C e^{-c_\kappa n^2R^2}
\tag{43}
\]
once \(R\) is sufficiently large. Equations (37), (41), (43), and the lower bound (32) prove (33), after a further harmless increase of \(R_0\).

### Finite-\(\tau\) limitation

The theorem (33) concerns the pure hyperbolic density. For the exact elliptic remainder, an arbitrary straight tail eventually leaves the Fourier strip; its exact modular correction then cannot be treated as a uniformly small insertion. Uniform approximation by Laurent polynomials only helps after every term in the cutoff identity has a bounded-strip realization with a suitable norm estimate.

For the sparse terms, the joint dual representation suggests a concrete such deformation. Bend each escaped electric ray to
\[
x_\ell=\sigma_\ell[a-i(b+t_\ell)],\qquad t_\ell\ge0,\quad
\sigma_\ell\in\{1,-1\},
\]
and use upward bent magnetic contours with \(|\operatorname{Re}y_\alpha|\le a\). No electric or magnetic light pole is crossed in the one-sided domain (3). For the vertical ends, the quadratic margin is controlled by \(K-h-r>0\), and a slope \(O(n\epsilon_\beta)\) from a semilinear insertion can be absorbed. This describes a usable sparse-term deformation; it is not a completed proof for the full exact insertion.

For dense terms, (30) supplies the needed absolute bound on the balanced trace graph. An exact stopping-chain relation that puts the determinant expansion's dense remainder on that graph has not been supplied. Therefore the pure compact theorem (33), the semilinear completion (27), and the dense graph bound (30) must remain separate results. They do not yet establish a compact elliptic wall lower bound.

One concrete alternative is to derive the semilinear Ward evolution directly on the compact trace polytope. Integration by parts would then produce explicit face-source terms, rather than an unbounded exterior insertion. To make this a proof, one must derive the coupled hierarchy for those face functionals, retain their trace-induced mass shifts and any pole detours, and show that an \(h\)-face source keeps a loss \(e^{-cnh\delta^2/\beta^2}\) under an evolution whose cancellation-preserving growth is at most \(e^{Cn(h+1)\epsilon_\beta}\). A stopping rule must connect the dense-face remainder to an actual compact or bounded-strip chain with an absolute bound such as (30). The pure minor identities provide possible initial data for this hierarchy; they do not yet establish its evolution or boundary estimate.
