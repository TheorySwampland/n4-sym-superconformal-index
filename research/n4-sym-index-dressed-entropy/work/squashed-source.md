# Compact squashed source

Date: 2026-10-17. The full unequal-period modular source admits a rank-uniform upper bound on the actual compact central trace contour. The proof estimates a finite-contour one-body determinant, sums the physical quadratic source by Gaussian decoupling, and removes the confluent small divisors by maximum modulus on a fixed parameter circle. It never completes an infinite Fourier source on an unbounded Chern–Simons contour.

The resulting theorem concerns the central compact region. It does not estimate the complementary gauge-holonomy region at unequal periods. In particular it is not yet a whole-index or whole-fugacity-torus upper bound.

## Statement and normalized functional

Fix an angular interval \(\Theta\Subset(0,\pi/2)\), and write

\[
s=i\rho e^{i\theta},\qquad
\zeta=e^{-i\theta},\qquad
\beta=2\pi\operatorname{Im}s,\qquad
\sigma=se^d,\quad \tau=se^{-d},\quad
\mathfrak b=e^d,\quad
\Delta=\frac{1+\sigma+\tau}{3}.
\tag{1}
\]

The square-root branches satisfy \(s=\sqrt{\sigma\tau}\) and \(\mathfrak b=\sqrt{\sigma/\tau}\). The parameter \(s\) is fixed while \(d\) varies. Take a fixed small complex disk in \(d\), so both angular periods stay in a compact upper-half-plane sector. Take a sufficiently small physical central width \(D>0\), and let

\[
\mathcal S=\zeta[-R_-,R_+],\qquad
R_0\le R_\pm\le B R_0,\qquad
R_0\asymp D/\rho,
\tag{2}
\]

where \(B\) is fixed. Thus \(u=-isx\) maps \(\mathcal S\) to an actual real physical interval. The compact trace contour is exactly \(\mathcal S^N\cap\{\sum_i x_i=0\}\), with its induced, directly transported complex measure.

Put

\[
\Delta_c(x)=\prod_{i<j}2\sinh\pi c(x_i-x_j),
\qquad
J_{N,d}^{\mathcal S}[F]
=\frac1{N!}\int_{\mathcal S^N\cap H_N}
e^{-\pi iN\sum_i x_i^2}
\Delta_{\mathfrak b}(x)\Delta_{1/\mathfrak b}(x)F(x)\,d_Hx.
\tag{3}
\]

The nonzero completed pure normalization is known exactly:

\[
Z_{SU,N,d}^{\infty}[1]
=\sqrt N\,
\exp\left[-\frac{\pi i(N^2-1)}{12}
\left(\mathfrak b^2+3+\mathfrak b^{-2}\right)\right].
\tag{4}
\]

This is the Gaussian determinant in [squashed-core.md](squashed-core.md), with the phase fixed in [optimized-boundary.md](optimized-boundary.md). Its reciprocal is always defined. On a fixed \(d\)-disk its modulus and reciprocal are bounded by \(\sqrt N\) times \(\exp(C|d|^2N^2)\) and its reciprocal counterpart; the proof below retains the exact factor instead of replacing it by either bound in the low-FI region.

Let \(\mathcal R_{N,d}\) be the exact physical modular remainder after extracting the polynomial and the two squashed Weyl denominators. Define

\[
\mathcal C_N(s,d)
:=\frac{J_{N,d}^{\mathcal S}[e^{\mathcal R_{N,d}}]}
{Z_{SU,N,d}^{\infty}[1]}.
\tag{5}
\]

There are \(D_0,r>0\) such that, for each fixed \(0<D<D_0\), one can choose \(\beta_0(D)>0\) so that \(0<\beta<\beta_0(D)\) and the fixed endpoint ratios in (2) imply

\[
\boxed{
\sup_{N\ge2}\ \sup_{|d|\le r}
|\mathcal C_N(s,d)|\le C_{\beta,D,r}.
}
\tag{6}
\]

The constants are uniform on the fixed angular interval and on compact sets of the allowed physical central parameters. They may depend on the fixed temperature. No limit relating \(d\), \(\beta\), and \(N\) is assumed.

The physical modular scalar in squashed-core.md cancels (4) exactly. Hence the actual compact chart satisfies

\[
I_{N,\mathrm{cmp}}(s,d)
=\exp\left[-\frac{\pi i(N^2-1)\Delta^3}{\sigma\tau}\right]
\mathcal C_N(s,d),
\tag{7}
\]

and therefore

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log|I_{N,\mathrm{cmp}}(s,d)|
\le
\operatorname{Re}\left(-\frac{\pi i\Delta^3}{\sigma\tau}\right).
}
\tag{8}
\]

At \(d=0\), the previously proved equal-period compact theorem makes this bound sharp. Equation (6) is an upper bound; it does not assert nonvanishing or an asymptotic equality away from \(d=0\).

## Finite one-body determinant

We first prove a bound that contains no modular small divisor. Write

\[
z_i=e^{2\pi\mathfrak b x_i},\qquad
w_i=e^{2\pi x_i/\mathfrak b},\qquad
f(z)=\sum_{m\ne0}t_mz^m,\qquad
k(w)=\sum_{m\ne0}u_mw^m,
\tag{9}
\]

and use the Wiener norms

\[
F=\sum_{m\ne0}|t_m|e^{h|m|},\qquad
G=\sum_{m\ne0}|u_m|e^{h|m|}.
\tag{10}
\]

There are fixed constants such that, when \(R_0\) and \(h\) are sufficiently large and \(h\) exceeds a sufficiently large fixed multiple of \(R_++R_-\),

\[
\boxed{
\left|
\frac{J_{N,d}^{\mathcal S}
\left[e^{\sum_i(f(z_i)+k(w_i))}\right]}
{Z_{SU,N,d}^{\infty}[1]}
\right|
\le \exp\{C(1+F^2+G^2)\}.
}
\tag{11}
\]

The estimate holds for all complex field amplitudes, uniformly in rank and in the fixed small \(d\)-disk. The norm width can be chosen \(h\asymp\beta^{-1}\), while \(R_\pm\asymp D/\beta\); choosing \(D\) small leaves the necessary slack. In particular the constant \(C\) in (11) can be fixed before taking \(\beta\) smaller.

Here is a finite-matrix proof. Let \(\varrho_j=(N+1-2j)/2\), and let \(A\) be the completed zero-FI Gaussian moment matrix

\[
A_{jk}
=c_N\exp\left[-\frac{\pi i}{N}
\left(\mathfrak b\varrho_j+\mathfrak b^{-1}\varrho_k\right)^2\right],
\qquad c_N=\frac{e^{-\pi i/4}}{\sqrt N}.
\tag{12}
\]

Its row and column Gaussian factors leave a unitary discrete Fourier matrix. In particular

\[
\|A^{-1}\|\le e^{C\delta_{\mathfrak b}N},\qquad
\delta_{\mathfrak b}
=|\operatorname{Im}\mathfrak b^2|
+|\operatorname{Im}\mathfrak b^{-2}|.
\tag{13}
\]

Only this smallest-singular-value bound is used; no rank-uniform lower bound on individual entries or on a compact determinant is assumed.

For a completed single \(z^m\) insertion, let \(R_m=A_mA^{-1}\). If \(0<|m|<N\), the row index is shifted by \(m\). It agrees with the fixed unitary cyclic shift \(U^m\) except in \(|m|\) rows at the corresponding end. Choose \(U\) to be the actual completed row shift at \(\mathfrak b=1\), so \(U^N=(-1)^N I\). A different unit-modulus wrap convention changes only these same endpoint rows and leaves the estimates below unchanged. For example, for positive \(m\), the wrapped row multiplier relative to \(U^m\) is

\[
\exp\left[-\pi i(\mathfrak b^2-1)
(2\varrho_j+N)\right],
\tag{14}
\]

with the wrapped index chosen so \(|2\varrho_j+N|\le2m\). Thus its norm is at most \(e^{C\delta_{\mathfrak b}m}\). Negative modes use the opposite end. All modes with \(|m|\le q\) together occupy at most \(2q\) rows, rather than \(O(q^2)\) rows.

Set \(g=e^f\), \(v=e^k\), and retain only their Fourier coefficients with \(|m|<N\). The completed retained matrix factorizes exactly as

\[
A[g_{<N}v_{<N}]
=B_{\mathfrak b}(g)\,A\,B_{1/\mathfrak b}(v)^T,
\qquad
B_{\mathfrak b}(g)=\sum_{|m|<N}g_mR_m.
\tag{15}
\]

Integer row and column windings make this identity exact for the retained finite polynomials. It is not a factorization asserted for a completed infinite exponential source.

Since \(|g_m|\le e^Fe^{-h|m|}\), the difference \(B_{\mathfrak b}(g)-g(U)\) has rank-\(2q\) approximants with error at most

\[
C\exp[F-h_0q],\qquad
h_0=h-C\delta_{\mathfrak b}>0.
\tag{16}
\]

The omitted \(g(U)\) modes obey the same estimate. Also \(\|g(U)^{-1}\|\le e^F\), and root aliasing, using \(f_0=0\), gives \(|\log\det g(U)|\le CF\). Consequently, for every \(0\le j\le N\),

\[
\left\|\bigwedge^{N-j}B_{\mathfrak b}(g)\right\|
\le \exp[C(1+F^2)+jF].
\tag{17}
\]

Indeed the singular values of \(g(U)^{-1}B_{\mathfrak b}(g)-I\) are bounded by \(e^{CF-ch_0q}\) at indices proportional to \(q\). The bound

\[
\sum_{q\ge0}\log(1+e^{T-ch_0q})
\le C(1+T+T^2/h_0)
\tag{18}
\]

controls their determinant product. For the exterior power of \(g(U)\), use \(|\det g(U)|\|g(U)^{-1}\|^j\). This proves (17), uniformly for \(h_0\ge1\). The same estimate holds for the other alphabet.

The remaining error is estimated on the actual finite segment. Fourier modes omitted from \(g\) or \(v\) cost at most

\[
\exp[F+G-(h-CR_{\max})N+CN].
\tag{19}
\]

Completing only the retained polynomial moments costs at most

\[
\exp[F+G-cNR_0^2+CNR_{\max}+CN].
\tag{20}
\]

Both finite tails are included. These estimates follow by completing the one-body Gaussian square, exactly as in [squashed-contour.md, equations (10)–(12)](squashed-contour.md). By the hierarchy on \(h,R_0\), the actual compact moment matrix is

\[
A_{\mathcal S}[gv]
=B_{\mathfrak b}(g)A B_{1/\mathfrak b}(v)^T+E,
\qquad
\|E\|\le \exp[C(F+G)-c_0N],
\tag{21}
\]

where \(c_0\) exceeds the conditioning constant in (13).

The exterior-power determinant expansion now gives

\[
\begin{aligned}
\frac{|\det A_{\mathcal S}[gv]|}{|\det A|}
&\le
\sum_{j=0}^N\binom Nj
\frac{\|\bigwedge^{N-j}A\|}{|\det A|}
\left\|\bigwedge^{N-j}B_{\mathfrak b}(g)\right\|
\left\|\bigwedge^{N-j}B_{1/\mathfrak b}(v)\right\|
\|E\|^j\\
&\le
e^{C(1+F^2+G^2)}
\left(1+e^{C(F+G)-c_1N}\right)^N\\
&\le e^{C'(1+F^2+G^2)}.
\end{aligned}
\tag{22}
\]

The key inequality is \(\|\bigwedge^{N-j}A\|/|\det A|\le\|A^{-1}\|^j\). Thus Gaussian conditioning is paid only on error columns. Conjugating an entire corner operator by \(A\) would introduce an unnecessary \(O(\delta_{\mathfrak b}^2N^2)\) allowance. Finally, \(N\log(1+e^{CX-c_1N})\le C'(1+X^2)\) for all \(X\ge0\), so (22) has no field-amplitude restriction.

## FI projection and endpoint curtain

For the exact compact trace section, put \(L=\zeta^{-1}\ell\). Fourier inversion gives

\[
J_{N,d}^{\mathcal S}[F]
=\frac{\sqrt N}{2\zeta}
\int_{\mathbb R} Z_{\mathcal S,d}^{\zeta^{-1}\ell}[F]\,d\ell,
\tag{23}
\]

where \(Z_{\mathcal S,d}^{L}\) is the product-contour \(U(N)\) integral with the additional factor \(e^{-\pi iL\sum_i x_i}\). This is the actual cube section; its center is not discarded.

Fix a sufficiently large constant \(\lambda\). For \(|L|\le\lambda N\), Gaussian completion in every retained moment gives the exact factor \(e^{\pi iL^2/(4N)}\), diagonal row and column matrices of determinant one, and rescaled fields

\[
g_L(z)=g(e^{-\pi\mathfrak b L/N}z),\qquad
v_L(w)=v(e^{-\pi L/(\mathfrak b N)}w).
\tag{24}
\]

Reserve the annular width

\[
h_*=h-\pi\lambda\max(|\mathfrak b|,|\mathfrak b^{-1}|).
\tag{25}
\]

Then the norms of the rescaled logarithmic fields at width \(h_*\) are bounded by \(F,G\). Apply (15)–(22) to the rescaled fields. Stripping the row, column, and scalar factors in the finite-contour error adds only \(C(1+\lambda+\lambda^2)N\) and \(C(1+\lambda)NR_{\max}\) to (19)–(20). Choose \(R_0\gg1+\lambda\) and \(h-CR_{\max}\gg1+\lambda+\lambda^2\). This proves

\[
\left|
\frac{Z_{\mathcal S,d}^{L}
[e^{\sum_i(f(z_i)+k(w_i))}]}
{Z_{\infty,d}^{0}[1]}
\right|
\le
\left|e^{\pi iL^2/4}\right|
e^{C(1+F^2+G^2)},
\qquad |L|\le\lambda N.
\tag{26}
\]

For \(L=\zeta^{-1}\ell\), the exact factor is
\(\exp[-\pi\sin(2\theta)\ell^2/4]\). Thus the low-FI integral has a rank-independent bound; no window-length factor is introduced.

For \(|\ell|\ge\lambda N\), shift the actual finite intervals \(x=\zeta u\) by a fixed small imaginary amount in \(u\), retaining both endpoint curtains. On every resulting rectangle the fields are bounded by \(F+G\), using the reserved annular width. A term with \(j\) curtains has a majorant of the form

\[
\begin{aligned}
\exp[CN^2+N(F+G)-cNjR_0^2]\,
e^{-\pi\eta(N-j)|\ell|}
\min\{\eta,(\pi|\ell|)^{-1}\}^{j},
\end{aligned}
\tag{27}
\]

up to exponential-in-\(N\) combinatorial and measure constants. For \(j\le N/2\), the FI integral gives \(e^{-c\lambda N^2}\). For \(j>N/2\), the endpoint loss gives \(e^{-cN^2R_0^2}\); the exact \(|\ell|^{-j}\) integral also includes the all-curtain case \(j=N\). Choose \(\lambda\) large first and then \(R_0\) large. The pure framing and its inverse are absorbed by these losses. Summing all curtains and completing \(N(F+G)-cN^2\) gives

\[
\frac{\sqrt N}{2|Z_{SU,N,d}^{\infty}[1]|}
\int_{|\ell|\ge\lambda N}
\left|Z_{\mathcal S,d}^{\zeta^{-1}\ell}
[e^{\sum_i(f(z_i)+k(w_i))}]\right|\,d\ell
\le e^{C(F^2+G^2)-c'N^2}.
\tag{28}
\]

This is the finite-curtain argument of squashed-contour.md with an explicit bounded one-body field. It uses no noncompact source completion. Equations (23), (26), and (28), together with \(Z_{SU}^{\infty}=Z_U^\infty/c_N\), prove (11).

## Parameter circle and modular coefficient

Choose a fixed sufficiently small radius \(r>0\) for which

\[
\alpha=e^{2r}
\quad\hbox{is a quadratic irrational}.
\tag{29}
\]

Such radii are arbitrarily small, for example \(\alpha=1+\sqrt2/M\) with a sufficiently large fixed integer \(M\). Both \(\alpha\) and \(\alpha^{-1}\) satisfy

\[
\operatorname{dist}(m\alpha^{\pm1},\mathbb Z)
\ge\frac{\kappa_r}{m},\qquad m\ge1.
\tag{30}
\]

For \(a\in\mathbb C\), define the normalized small divisor

\[
D_m(a)=
\frac{|1-e^{2\pi ima}|}
{\max\{1,|e^{2\pi ima}|\}}.
\tag{31}
\]

Then

\[
\boxed{
\inf_{|d|=r}D_m(e^{\pm2d})\ge\frac{c_r}{m}.
}
\tag{32}
\]

To prove this, write \(d=x+iy\). Since \(r<\pi/4\),
\(|\operatorname{Im}e^{\pm2d}|\asymp_r|y|\).
Near either endpoint \(\varepsilon r\), \(\varepsilon=\pm1\), the circle geometry gives

\[
\left|\operatorname{Re}e^{\pm2d}-e^{\pm2\varepsilon r}\right|
\le C_r y^2.
\tag{33}
\]

Choose a fixed small \(\delta>0\). If \(m|y|\le\delta\), (30) and (33) give
\(\operatorname{dist}(m\operatorname{Re}a,\mathbb Z)\ge\kappa_r/(2m)\).
Writing \(v=2\pi m|\operatorname{Im}a|\), use

\[
D_m(a)^2=(1-e^{-v})^2+
4e^{-v}\sin^2(\pi m\operatorname{Re}a).
\tag{34}
\]

Here \(v\) is bounded, so this gives (32). If \(m|y|>\delta\), the first term in (34) is bounded below by a positive constant. This proves (32) on the entire circle, including both real endpoints.

On \(|d|=r\), the two modular ladders are those of squashed-core.md:

\[
\mathcal R_{N,d}
=\sum_{\omega=\sigma,\tau}\sum_{m\ge1}
a_{\omega,m}(P_{\omega,m}-1),
\tag{35}
\]

where \(P_{\tau,m}=p_m(z)p_{-m}(z)\), \(P_{\sigma,m}=p_m(w)p_{-m}(w)\), and

\[
a_{\omega,m}
=
\frac{
3(R_\omega^m-A_\omega^mT_\omega^m)/(1-A_\omega^m)-H_\omega^m}
{m(1-H_\omega^m)}.
\tag{36}
\]

Here \(H_\omega=e^{-2\pi i/\omega}\), \(T_\omega=e^{-2\pi i\Delta/\omega}\), \(R_\omega=H_\omega/T_\omega\), \(A_\sigma=e^{2\pi i e^{-2d}}\), and \(A_\tau=e^{2\pi i e^{2d}}\). On the fixed small parameter circle, the central physical branch has uniform gaps

\[
|H_\omega|,\ |T_\omega|,\ |R_\omega|
\le e^{-\gamma/\beta}.
\tag{37}
\]

Normalize the numerator and denominator of the ratio in (36) by \(\max(1,|A_\omega|^m)\). Its numerator is at most \(2e^{-\gamma m/\beta}\), while (32) bounds its denominator below by \(c_r/m\). Therefore

\[
\boxed{
\sup_{|d|=r}|a_{\omega,m}(d)|
\le C_r e^{-\gamma m/\beta}.
}
\tag{38}
\]

In particular there is no \(1/|\operatorname{Im}d|\) loss on this parameter contour. At the real irrational endpoints, (35)–(36) follow by uniform convergence from the nonreal portions. No rational ratio is crossed on the circle.

Choose \(h<\gamma/(4\beta)\), still with all the geometric slack required by (11). This is possible by choosing the physical width \(D\) small first. Then

\[
s_{\rm HS}:=
2\sum_{\omega,m}e^{hm}\sqrt{|a_{\omega,m}|}
\le C_r e^{-c/\beta},
\qquad
a_*:=\sum_{\omega,m}|a_{\omega,m}|
\le C_r e^{-c/\beta}.
\tag{39}
\]

All field-norm constants are uniform around the circle.

## Full compact source

For a finite mode set, independent standard complex Gaussians \(Z_{\omega,m}\) give the exact identity

\[
e^{\mathcal R_{N,d}}
=e^{-\sum_{\omega,m}a_{\omega,m}}\,
\mathbb E\exp\left[
\sum_{\omega,m}\sqrt{a_{\omega,m}}
\left(Z_{\omega,m}p_{\omega,m}
+\overline Z_{\omega,m}p_{\omega,-m}\right)\right].
\tag{40}
\]

Both powers use the same chosen square root. The power sums need not be complex conjugates on the contour. Thus (40) is an identity for the physical complex source, not a positive-source replacement; all diagonal and scalar terms are retained.

For the two random one-body fields, (10) gives \(F+G\le Y=\sum_j c_j|Z_j|\), with \(\sum_jc_j=s_{\rm HS}\). Weighted Cauchy–Schwarz and convexity give

\[
\mathbb E e^{tY^2}
\le\frac1{1-t s_{\rm HS}^2},
\qquad t s_{\rm HS}^2<1.
\tag{41}
\]

Apply (11), then (41). The quantitative argument, including arbitrary complex coefficients, is [compact-source-hs.md](compact-source-hs.md). For sufficiently small fixed \(\beta\), it yields

\[
\boxed{
\sup_{N\ge2}\sup_{|d|=r}|\mathcal C_N(s,d)|
\le \frac{e^{C+a_*}}{1-C s_{\rm HS}^2}.
}
\tag{42}
\]

The random one-body fields have zero constant Fourier mode, exactly as required in (9). The bound is independent of the mode cutoff. Infinite modes follow by uniform convergence on the actual compact trace contour and the common Gaussian majorant (41). At no stage is an infinite exponential insertion integrated on a completed noncompact contour.

## Holomorphy through equal periods

The physical compact quotient in (5) is holomorphic in the entire \(d\)-disk, including \(d=0\) and all commensurate periods. One can see this before introducing the two ladders. Choose a fixed physical complex tube with

\[
|\operatorname{Re}u_{ij}|\le\frac13-2g,\qquad
|\operatorname{Im}u_{ij}|
\le\frac{g}{4(1+C_{\rm sec})},
\tag{43}
\]

where \(g>0\) is fixed and \(C_{\rm sec}\) bounds
\(|\operatorname{Re}\omega|/\operatorname{Im}\omega\) on the parameter disk. Reserve a slightly larger tube. For sufficiently small \(\beta\), the chiral elliptic-gamma divisors stay outside it. The vector zeros at \(u=k\sigma\) and \(u=k\tau\) cancel the extracted sine factors exactly; their remaining integer translates stay outside the tube. Equivalently, the original compact elliptic integral and its exact scalar normalization are holomorphic there. The pure normalization (4) is an explicitly nonzero entire exponential.

The compact domain in the physical \(u\) coordinate is fixed as \(d\) varies, since \(s\) is fixed. Thus ordinary parameter holomorphy applies without a parameter-dependent contour selector. The maximum-modulus principle applied to \(\mathcal C_N(s,\cdot)\), separately for each rank, transfers the common bound (42) to \(|d|\le r\). This proves (6).

The affine-eigenvalue term at equal periods is included automatically: it is the exact confluent limit of (35), not a discarded remainder. The circle proof needs no uniform separation of the two ladders in the interior.

## Why direct conjugacy is insufficient

There is a useful equal-period estimate that does not by itself replace the circle argument. For
\(R_0=A+x\cdot B\), the periodic normal form
\(\mu=x-B(x)/(2\pi iN)\) leaves a periodic weight \(W_0(\mu)\). With sufficiently decaying Fourier coefficients, its vector divided differences and diagonal-plus-low-rank Jacobian give

\[
|\log W_0(\mu)|
\le C\epsilon\left[1+
\sum_{m\ge1}q^m(|p_m|^2+|p_{-m}|^2)\right].
\tag{44}
\]

For precision, on an enlarged annulus \(R^{-1}\le|z_i|\le R\), sufficient hypotheses are \(qR^2<1\) and \(|a_m|+m|b_m|\le\epsilon q^{2m}\). Put
\[
V_i=\frac1{2\pi N}\sum_{m\ge1}b_m
(z_i^mp_{-m}-z_i^{-m}p_m),\qquad \mu=x-V(x).
\]
The inverse preserves the weighted moment energy up to \(1+O(\epsilon)\), because its weighted moment displacement is at most \(C\epsilon\sqrt E\). The exact transformed weight is
\[
W_0=e^{A(x)+\pi iN\sum_iV_i^2}
\frac{\Delta_1(x)^2}{\Delta_1(\mu)^2}
\det_{\mathbf1^\perp}(I-DV(x))^{-1}.
\]
The source and Gaussian correction are bounded by \(C\epsilon(1+E)\) and \(C\epsilon^2E\). For the vector ratio, its first logarithmic variation is
\[
\frac1N\sum_{m\ge1}b_m\left[
2(N-m)p_mp_{-m}
+p_{-m}\sum_{a=1}^{m-1}p_ap_{m-a}
+p_m\sum_{a=1}^{m-1}p_{-a}p_{-(m-a)}
\right].
\]
Bounding one factor in each cubic term by \(NR^a\), followed by weighted Young's inequality, gives \(C\epsilon E\); the divided-difference remainder is \(C\epsilon^2E\). Finally, \(DV\) is a diagonal matrix plus the rank-one sum
\(-N^{-1}\sum_m mb_m(u_mu_{-m}^T+u_{-m}u_m^T)\), \(u_m=(z_i^m)_i\). Its nuclear norm is at most \(C\epsilon(1+\sqrt E)\), while its operator norm is \(C\epsilon\). The convergent logarithmic determinant series proves (44), including at the equal-period collision divisors.

On the unit-circle Haar ensemble, Schur orthogonality gives
\(\mathbb E\prod_m|p_m|^{2k_m}\le\prod_m m^{k_m}k_m!\).
Thus
\(\mathbb E e^{tE}\le\prod_m(1-2tmq^m)^{-1}\) for sufficiently small fixed \(t\), uniformly in rank. This controls \(W_0\) at the folded Haar endpoint.

However, transforming a squashed density also leaves the quotient
\(q_d(T\mu)/q_d(\mu)\), where
\[
q_d(u)=
\frac{\sinh(\pi e^du)\sinh(\pi e^{-d}u)}
{\sinh^2(\pi u)}.
\]
Its zeros move with \(d\), while the equal-period map preserves only the old integer-period collision divisors. For the explicit periodic map
\(\Phi(u)=u+(\epsilon/2\pi)\sinh(2\pi u)\), the removable quotient at \(u=ik\ne0\) is \((1+\epsilon)^{-2}\) for generic \(d\ne0\), whereas it is identically one at \(d=0\). Hence a uniform pointwise \(O(\epsilon d^2)\) logarithmic ratio fails near those walls.

The finite determinant and parameter-circle proof avoids that ratio. It also avoids the unbounded two-alphabet analytic-functional obstruction proved in squashed-core.md.

## Flavor variation

The same theorem holds for small independent electric-potential differences. Fix \(\lambda_1+\lambda_2+\lambda_3=0\), and use
\(\Delta_a=(1+\sigma+\tau)/3+\lambda_a\), with each \(\Delta_a\pm u_{ij}\) retaining a common strict central bracket margin throughout the parameter disk. In (36), replace \(3(R_\omega^m-A_\omega^mT_\omega^m)\) by
\(\sum_a(R_{\omega,a}^m-A_\omega^mT_{\omega,a}^m)\).
Every coefficient, determinant, Gaussian-decoupling, and holomorphy estimate is unchanged, uniformly on a compact set of such \(\lambda_a\).

Balancing keeps the Gaussian level equal to \(N\). The exact scalar becomes \(-\pi i\Delta_1\Delta_2\Delta_3/(\sigma\tau)\), with the same pure framing cancellation as in (7). For the cubic reduction one uses
\(2\sum_a\Delta_a^3-3S\sum_a\Delta_a^2=-S^3+6\Delta_1\Delta_2\Delta_3\), where \(S=1+\sigma+\tau\). Consequently,

\[
\limsup_{N\to\infty}\frac1{N^2}
\log|I_{N,\mathrm{cmp}}(\Delta,\sigma,\tau)|
\le
\operatorname{Re}\left(-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau}\right)
\tag{45}
\]

on this local four-complex-parameter central domain. This extends the central compact bound, not the estimate for the complementary holonomy region.

## Global extension

The proof covers the actual central compact chart and its trace, its complete modular source, and all endpoint curtains used in Fourier projection. It does not cover a conditional core with physical external light flavors or the complete original gauge contour. The equal-period global proof uses selected-root wall estimates that have not been extended here to unequal periods.

Applying maximum modulus directly to the whole index requires a whole-index bound on the parameter circle; (42) supplies only the central compact one. That additional bound is now proved by the actual light-core theorem in [squashed-geronimus.md](squashed-geronimus.md), its physical application in [squashed-light-interface.md](squashed-light-interface.md), and the exact summation in [squashed-closure.md](squashed-closure.md). They retain the original light-flavor count in the quadratic mass allowance. The matching whole-torus and four-charge conclusions use those additional results, rather than the central estimate (8) alone.
