# Mixed auxiliary cycle through zero strength

Date: 2026-10-28. Twelfth analytic batch. Status: an exact all-mode auxiliary cycle crosses every zero of \(b_m=s\mathfrak q^m-f_m\), including their accumulation at zero strength. Its normalized wall endpoints match, and its complete finite-rank end current vanishes. The entire coherent return \(I_N-G_0\) is exponentially small in \(N\) on an open physical neighborhood crossing \(\operatorname{Re}f_1=1\), under the general reference criterion (32a), with an explicit strict rational example. The unchanged centered filter also has its complete amplitude uniformly on a small complex strength disk, including zero, with holomorphic error control. The first Gaussian field and entire higher bath are included. A separate theorem evaluates the return on every compact stable patch with \(\operatorname{Re}f_m<1\) for all modes. These amplitude neighborhoods alone do not complete the original four-torus or give a four-charge coefficient bound. The original complementary current remains exact. New derivations await independent review.

The unit entry and [eleventh continuation](../output/eleventh-continuation.md) were read in full. The strength family and coherent return of [filter-strength-continuation.md](filter-strength-continuation.md) are retained. The Markdown style skill is applied. No scan, report edit, commit, child assignment, or unchanged-proof review was performed.

## Exact source and current

Keep the physical balancing relation \(q=xuv/p\) and every source mode:

\[
f_m(X)=1-\frac{(1-x^m)(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad
\Gamma(X)=\sum_{m\ge1}\frac{f_m(X)}m.
\tag{1}
\]

Fix the actual analytic center sequence \(z_m\) and decay radius \(\mathfrak q\) of the saved strength family. Thus \(z_m\) is real and decays geometrically. Put

\[
a_m(s)=s\mathfrak q^m,
\qquad
c_m(s,X)=f_m(X)-a_m(s)=-b_m(s,X),
\qquad
w_m(s)=a_m(s)z_m.
\tag{2}
\]

After the original common-rotation average, the SU integral is exactly the normalized U integral

\[
\mathcal I_{N,s}(X)
=e^{-\Gamma-N^2\sum_m a_mz_m^2/m}
\int_{U(N)}
\exp\left[
\sum_{m\ge1}\frac{c_mp_mp_{-m}+Nw_m(p_m+p_{-m})}{m}
\right]dU.
\tag{3}
\]

Here \(p_m=\operatorname{Tr}U^m\). Equation (3) retains the original \(-1\) SU subtraction through \(e^{-\Gamma}\). It is an identity for the rotation-averaged original filter, rather than for an unaveraged conditional SU source.

The exact endpoint is \(\mathcal I_{N,0}=I_N\). The saved explicit branch is

\[
\mathcal H_{N,s}(X)=G_s(X)e^{N^2\mathcal P_s(X)},
\]
\[
G_s=e^{-\Gamma}\prod_m(1+a_m-f_m)^{-1},
\qquad
\mathcal P_s=-\sum_m\frac{a_mz_m^2(1-f_m)}{m(1+a_m-f_m)}.
\tag{4}
\]

On any physical neighborhood where (4) has no denominator zero, set \(\mathcal R_{N,s}=\mathcal I_{N,s}-\mathcal H_{N,s}\). Its complete coherent strength current is still

\[
\boxed{
\mathcal C_N(X):=
\mathcal R_{N,s_0}(X)-\int_0^{s_0}\partial_s\mathcal R_{N,s}(X)\,ds
=I_N(X)-G_0(X).}
\tag{5}
\]

No term of (5) is redefined by choosing the auxiliary cycle below.

## A cycle without a singular normalization

Let \(Z_m\) be independent standard complex Gaussians, normalized by
\(\pi^{-1}e^{-|Z_m|^2}d^2Z_m\). For independent linear-source slots, define

\[
T_N(t^+,t^-)
=\int_{U(N)}
\exp\left[\sum_{m\ge1}(t_m^+p_m+t_m^-p_{-m})\right]dU.
\tag{6}
\]

Choose either square root of each \(c_m\). The elementary Gaussian identity

\[
\mathbb E\exp\left[\sqrt{c/m}\,(Zp+\overline Zp_-)\right]
=e^{cpp_-/m}
\tag{7}
\]

holds for every complex \(c,p,p_-\). Consequently the entire actual strength family is

\[
\boxed{
\mathcal I_{N,s}(X)
=e^{-\Gamma-N^2\sum_m a_mz_m^2/m}
\mathbb E\,T_N\left(
\frac{Nw_m}{m}+\sqrt{\frac{c_m}{m}}Z_m,
\frac{Nw_m}{m}+\sqrt{\frac{c_m}{m}}\overline Z_m
\right).}
\tag{8}
\]

Both slots use the **same** square root. They are independent holomorphic slots after the displayed real coordinates have been complexified. Replacing one square root by its complex conjugate would change (7).

For a mode with \(c_m<0\), (8) is the imaginary linear-source, or Fourier, representation. For \(c_m>0\), it is the real linear-source representation. Thus a real strength path naturally has both types of mode at once. A complex \(c_m\) uses the corresponding complex plane. No sign choice affects the value, since changing a square root is exactly \(Z_m\mapsto-Z_m\).

For a fixed strict physical compact set and bounded strength set, there are \(C<\infty\) and \(R<1\) such that

\[
|c_m|+|w_m|\le CR^m.
\tag{9}
\]

In particular,

\[
\sum_m\sqrt{\frac{|c_m|}{m}}\,\mathbb E|Z_m|<\infty.
\tag{10}
\]

The random linear source therefore converges absolutely almost surely, uniformly in the original gauge matrix. For every fixed rank, its exponential has a uniform \(L^p\) majorant for each fixed \(p<\infty\): use \(|p_m|\le N\), the Gaussian exponential moment, and the summability of both \(\sum_m\sqrt{|c_m|/m}\) and \(\sum_m|c_m|/m\). The deterministic linear slots and center constant converge uniformly as well. Finite-section Gaussian identities hence pass to (8) by uniform integrability. No physical mode is truncated in this passage.

## Wall endpoint and complete end term

In a single mode, the old Fourier coordinate is the pushforward of the fixed Gaussian plane under

\[
(\xi,\xi^-)=\sqrt{b/m}\,(Z,\overline Z).
\tag{11}
\]

The Jacobian cancels the factor \(m/(\pi b)\) in the old normalized Gaussian. At \(b=0\), the pushforward tends to a point mass at \((0,0)\). Its action on the entire Toeplitz source is exactly evaluation with that mode's random linear slots zero. The two sides of the wall have the same limit. Thus the normalized wall kernel is retained, and its **net crossing current is zero**.

A circuit around \(b=0\) reverses both real coordinates. Its orientation determinant is \(+1\), and Gaussian symmetry makes its monodromy zero. This removes the apparent square-root branching of the integrated period. It does not remove the genuine divisors \(1+b_m=0\) of the separately chosen branch (4).

For a finite section, the fixed Gaussian coordinates have, on a large boundary of radius \(L\), a modulus bounded by

\[
\exp[-L^2+C_{N,K}L+C_{N,K}]
\tag{12}
\]

uniformly along a compact strength path. This bound follows directly from the compact unitary integration in (6), whose entire linear-source growth is at most exponential in \(L\). Every connecting end cap at infinity therefore vanishes. Unlike an attempted continuation of the unrotated \(b^{-1}\) Gaussian, the completed pullback in (8) never loses its fixed Gaussian decay.

The all-mode statement is obtained **at fixed rank**, using (9)–(10), before any rank asymptotic. It remains valid when infinitely many walls accumulate at \(s=0\). At a positive physical point the walls \(s_m=f_m/\mathfrak q^m\) described in the saved record are indeed present; no uniform finite head is asserted. The all-mode endpoint is supplied by uniform integrability of (8), rather than by stopping that head before zero strength.

There is also a derivative formula with no square-root singularity. For finite sections, differentiation of the Gaussian average with respect to a quadratic coefficient gives the heat identity

\[
\partial_{c_m}\mathbb E\,T_N
=\frac1m\mathbb E\,\partial_{t_m^+}\partial_{t_m^-}T_N.
\tag{13}
\]

Including the deterministic slots and center constant in (8) gives precisely

\[
\partial_s\mathcal I_{N,s}
=-N^2\int dU\,\frac{d\psi}{2\pi}\,
\mathcal D_N(U,\psi)e^{-N^2s\mathcal D_N(U,\psi)}F_N(X,U).
\tag{14}
\]

Here \(\mathcal D_N\) is the unchanged complete filter distance. Geometric summability and \(|p_m|\le N\) justify the all-mode limit. There is no delta term at any auxiliary wall. Equations (8), (13), and (14) complete the exact crossing and end accounting; they do not estimate the large-rank signed expectation on an arbitrary physical patch.

## Full return on a stable open physical region

Let \(\mathcal K\) be a compact subset of the strict physical chamber, with

\[
|f_m(X)|\le C_fR_f^m,
\qquad
\operatorname{Re}f_m(X)\le1-\delta,
\qquad X\in\mathcal K,\ m\ge1,
\tag{15}
\]

for fixed \(R_f<1\) and \(\delta>0\). Then there are \(C,c>0\), independent of rank, such that

\[
\boxed{
I_N(X)=G_0(X)+O_{\mathcal K}(e^{-cN}),
\qquad
G_0(X)=e^{-\Gamma(X)}\prod_{m\ge1}(1-f_m(X))^{-1}.}
\tag{16}
\]

The product is holomorphic and nonzero. Thus the same statement is relative to \(G_0\) after restricting to any such compact set, and

\[
\boxed{
\sup_{X\in\mathcal K}|\mathcal C_N(X)|\le Ce^{-cN}.}
\tag{17}
\]

This is a signed estimate for the **complete** current (5), including every strength crossing and the whole unfiltered gauge endpoint. It is not a central auxiliary-field approximation or an estimate for a newly inserted gauge packet.

### Complete moment bound

For a finite nonnegative integer sequence \(k=(k_m)\), put

\[
\lambda=(1^{k_1}2^{k_2}\cdots),
\quad d=\sum_mmk_m,
\quad z_\lambda=\prod_m m^{k_m}k_m!.
\]

The power-sum character expansion and unitary character orthogonality give

\[
\int_{U(N)}\prod_m|p_m|^{2k_m}\,dU
=\sum_{\substack{\nu\vdash d\\\ell(\nu)\le N}}
|\chi^\nu(\lambda)|^2
\le z_\lambda,
\tag{18}
\]

with equality whenever \(d\le N\). These exact moment identities, including the precise range, are recorded in [Diaconis–Evans, Theorem 2.1 and its character proof](https://statistics.berkeley.edu/sites/default/files/tech-reports/577.pdf). The inequality in (18) follows by restoring the omitted nonnegative character squares and using symmetric-group column orthogonality.

Consequently, for every sequence \(0\le h_m<1\) with summable entries,

\[
\int_{U(N)}\exp\left[\sum_m\frac{h_m}{m}|p_m|^2\right]dU
\le\prod_m(1-h_m)^{-1}.
\tag{19}
\]

All terms of the exponential series are nonnegative, so monotone convergence gives (19) with its complete infinite tail.

### Exponential start and analytic propagation

For a complex scalar \(t\), define

\[
J_N(t,X)=\int_{U(N)}\exp\left[t\sum_m\frac{f_m(X)}m|p_m|^2\right]dU,
\quad
H(t,X)=\prod_m(1-tf_m(X))^{-1}.
\tag{20}
\]

There is a fixed complex tube \(\Omega\) about \([0,1]\), independent of \(X\in\mathcal K\), in which

\[
\operatorname{Re}(tf_m(X))\le1-\delta_1
\tag{21}
\]

for some \(\delta_1>0\). Indeed, (15) gives this margin on the real segment, and \(\sup_{X,m}|f_m(X)|<\infty\) permits one common tube. Apply (19) with \(h_m=(\operatorname{Re}(tf_m))_+\). Geometric decay and (21) give a fixed \(B<\infty\) such that

\[
|J_N(t,X)|+|H(t,X)|\le B,
\qquad t\in\Omega,
\tag{22}
\]

through every rank. The bound for \(H\) uses \(|1-tf_m|\ge1-h_m\). This is the rank-independent bound needed for quantitative analytic continuation.

Choose \(v>1\) with \(vR_f<1\), and then \(r>0\) small enough that
\(r v^m|f_m(X)|\le1/2\) for all \(m,X\). On \(|t|\le r\), expand (20) in its complete moment series. Equation (18) cancels every term with \(d\le N\), while the absolute value of each remaining difference is bounded by its Gaussian moment. Hence

\[
\begin{aligned}
|J_N(t,X)-H(t,X)|
&\le\sum_{\sum_mmk_m>N}\prod_m|tf_m(X)|^{k_m}\\
&\le v^{-N}\prod_{m\ge1}(1-v^m|tf_m(X)|)^{-1}
\le C_0v^{-N}.
\end{aligned}
\tag{23}
\]

Every mode is present in the last product. This is an exponential rank estimate on a fixed disk, rather than only momentwise convergence.

For completeness, cover \([0,1]\) by finitely many overlapping disks whose quadrupled radii stay inside \(\Omega\), starting inside the disk of (23). Apply the three-circle inequality to \(J_N-H\), using radii \(r_*,2r_*,4r_*\). An \(e^{-\gamma N}\) bound on the smallest disk and the fixed bound (22) on the largest give an \(e^{-\gamma N/2}\) bound on the middle disk. Move the center by at most \(r_*\) and repeat. Only finitely many steps are required, uniformly in \(X\); therefore the final exponent remains a fixed positive constant. At \(t=1\), this proves

\[
|J_N(1,X)-H(1,X)|\le Ce^{-cN}.
\tag{24}
\]

Multiplication by the bounded exact factor \(e^{-\Gamma}\) gives (16). No continuation of a large-\(N\) asymptotic across an unbounded family is used: the difference is holomorphic at every finite rank, (22) is uniform in rank, and the small initial error has been proved explicitly.

## Location relative to the existing physical torus

Every all-positive strict physical point satisfies (15) on a sufficiently small neighborhood. At that point,

\[
1-f_m=\frac{(1-x^m)(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}>0.
\tag{25}
\]

The positive numbers in (25) tend to one as \(m\to\infty\), so their infimum is positive. Continuity controls a finite head, and geometric decay controls the full tail. This supplies a genuine open holomorphic physical neighborhood, including a fixed open phase patch on the same strict radii used by the existing witness.

On this patch the denominator \(1+a_m-f_m\) stays in the right half-plane for every real \(s\ge0\), so the current (5) is well defined along the entire finite positive strength interval. Equations (5) and (17) complete its signed return even though the auxiliary planes undergo the infinitely many changes described above. In particular the unchanged original complement satisfies

\[
\boxed{
I_N^{\,1-\Phi_{s_0}}(X)
=G_0(X)-\mathcal I_{N,s_0}(X)+O(e^{-cN})}
\tag{26}
\]

on this patch. The complete strong filtered amplitude may be substituted for \(\mathcal I_{N,s_0}\) only within its previously proved domain.

The moderate rational reference has

\[
f_1(X_0)=\frac{297-240i}{169},
\qquad
\operatorname{Re}f_1(X_0)-1=\frac{128}{169}>0.
\tag{27}
\]

Nearby strict physical points retain this positive gap. They lie outside (15). Therefore (16)–(17) do **not** control that phase, its outside-center current, or the full witness torus. The theorem supplies no original four-charge coefficient bound by itself: the other external phases are still part of the exact coefficient period.

## Sharp boundary of the planar Gaussian comparison

There is a useful exact test for the simplest complete auxiliary estimate. In one zero-center mode write \(c=f-a\). Rotate both real Gaussian coordinates by the common phase \(e^{i\theta}\), so that the Gaussian is \(e^{-e^{2i\theta}|Z|^2}\) and the two linear coefficients carry \(e^{i\theta}\sqrt{c/m}\). The full finite-rank real-source Schur bound gives

\[
|T_N|\le
\exp\left[(\operatorname{Re}(e^{i\theta}\sqrt c))^2|Z|^2\right].
\tag{28}
\]

The net quadratic decay coefficient is

\[
g_c(\theta)
=\cos(2\theta)-(\operatorname{Re}(e^{i\theta}\sqrt c))^2
=\operatorname{Re}\left[(1-c/2)e^{2i\theta}\right]-\frac{|c|}{2}.
\tag{29}
\]

Its unrestricted maximum is

\[
\boxed{
\max_\theta g_c(\theta)=\frac{|2-c|-|c|}{2},}
\tag{30}
\]

which is positive exactly when \(\operatorname{Re}c<1\). In that case the maximizing phase has \(\cos(2\theta)>0\), so the rotated Gaussian contour itself has decaying ends and is admissible. If \(\operatorname{Re}c\ge1\), no common planar rotation yields positive quadratic decay under (28). A fixed translation changes only the linear and constant terms and cannot repair that sign at infinity.

At the rational reference the first-mode criterion for the actual strength family is

\[
s\mathfrak q>\frac{128}{169}.
\tag{31}
\]

Thus the auxiliary **zero wall** \(b_1=0\) and this **comparison boundary** \(\operatorname{Re}(f_1-a_1)=1\) are different. The former is completed exactly by (8); the latter remains a real limitation of the global quadratic comparison. Neither (30) nor failure of (31) proves a Stokes transition or positive signed pressure. A nonlinear contour, a sharper Toeplitz asymptotic, or a different signed mechanism could still estimate the rational endpoint.

The estimate (30) is a boundary of that quadratic comparison. The next theorem completes the full integral across it by keeping a signed debit on the entire bounded first-field annulus.

## Full return across the first-mode comparison boundary

The following general statement is the form needed for the near-unit physical torus in [weak-strength-pressure.md](weak-strength-pressure.md). Let \(X_*\) be any strict physical point with a geometric all-mode source bound and

\[
f_1(X_*)=1-i b,\qquad b\in\mathbb R\setminus\{0\},
\]
\[
\kappa(f_m(X_*)):=\frac{|f_m(X_*)|+\operatorname{Re}f_m(X_*)}{2}
\le1-\eta_*,\qquad m\ge2,
\tag{32a}
\]

for a fixed \(\eta_*>0\). Then there is an open strict physical neighborhood \(\mathcal U_*\) of \(X_*\) on which

\[
\boxed{
I_N(X)=G_0(X)\{1+O(e^{-cN})\},
\qquad I_N(X)-G_0(X)=O(e^{-cN}),}
\tag{32b}
\]

locally uniformly through all ranks. Thus the hypothesis for the higher bath is \(\kappa(f_m)<1\), rather than the stronger condition \(|f_m|<1\).

To see the first-plane geometry in general, fix its rotation using the reference value only:

\[
g_*:=\frac{\overline{2-f_1(X_*)}}{|2-f_1(X_*)|}
=\frac{1-i b}{\sqrt{1+b^2}},
\qquad
\alpha_*(X)=\sqrt{g_*}\sqrt{f_1(X)}.
\tag{32c}
\]

At \(X_*\),

\[
(\operatorname{Re}\alpha_*)^2=\operatorname{Re}g_*
=\frac1{\sqrt{1+b^2}},
\]
\[
(\operatorname{Im}\alpha_*)^2
=\operatorname{Re}\{g_*(1-f_1(X_*))\}
=\frac{b^2}{\sqrt{1+b^2}}>0.
\tag{32d}
\]

The proof below is written with one explicit \(b=1\) reference so that every physical bound is concrete. For (32a), use \(g_*\) and \(\alpha_*\) in that proof, replace the bath margin \(1/16\) by a fixed smaller margin than \(\eta_*\), and take any fixed \(L>4\sup|\operatorname{Re}\alpha_*|/\operatorname{Re}g_*\). These are the only changes. In particular \(\kappa(f_m)\le1-\eta_*\) implies both \(\operatorname{Re}(1-f_m)\ge\eta_*\) for the completed central Gaussian and \(1-\kappa(f_m)\ge\eta_*\) for the actual higher-field comparison. Geometric decay supplies the same infinite-product and analytic-norm bounds. The fixed rotation from the original Gaussian has positive real quadratic coefficient along its whole path, because \(\operatorname{Re}g_*>0\).

Use the following strict rational physical point, supplied by [outside-center-current.md](outside-center-current.md):

\[
u_\dagger=v_\dagger=-\frac{1+4i}{15},
\qquad
p_\dagger=\frac{47+52i}{255},
\]
\[
x_\dagger=\frac{52673-43628i}{108001},
\qquad
q_\dagger=\frac{2389}{31765}+\frac{2992}{19059}i
=\frac{x_\dagger u_\dagger v_\dagger}{p_\dagger}.
\tag{32}
\]

At this point,

\[
\boxed{f_1(X_\dagger)=1-i,\qquad
|x_\dagger|^2=\frac{43313}{108001}<\frac{41}{100}.}
\tag{33}
\]

Put \(t_\dagger=\sqrt{17}/15\). The three magnitudes \(|u_\dagger|,|v_\dagger|,|p_\dagger|\) equal \(t_\dagger\), while \(|q_\dagger|<t_\dagger\). For all \(m\ge2\),

\[
\left|1-\frac{(1-u_\dagger^m)(1-v_\dagger^m)}{(1-p_\dagger^m)(1-q_\dagger^m)}\right|
\le h(t_\dagger^m),
\qquad h(t)=\frac{4t+2t^2}{(1-t)^2}.
\]

The exact value \(h(t_\dagger^2)=7939/21632<37/100\), together with (33), gives the complete bound

\[
\boxed{
|f_m(X_\dagger)|
\le |x_\dagger|^m+(1+|x_\dagger|^m)h(t_\dagger^m)
<\frac{9317}{10000}<\frac{15}{16},\qquad m\ge2.}
\tag{34}
\]

The same strict inequality holds on a fixed physical neighborhood after shrinking once. On its closure, keep a common geometric bound \(|f_m|\le C_fR_f^m\), \(R_f<1\). Every higher physical mode remains in the following construction.

There is an open strict physical neighborhood \(\mathcal U\) of \(X_\dagger\) such that, locally uniformly there,

\[
\boxed{
I_N(X)=G_0(X)\{1+O(e^{-cN})\},
\qquad
\mathcal C_N(X)=I_N(X)-G_0(X)=O(e^{-cN}).}
\tag{35}
\]

The neighborhood contains points with \(\operatorname{Re}f_1>1\). It therefore extends beyond (15), and evaluates the whole unfiltered gauge amplitude and the entire coherent strength return, without introducing a new gauge filter.

### Complete annulus input

The proof uses the generalized complete linear-source debit in [toeplitz-critical-debit.md, theorem (3)](toeplitz-critical-debit.md). Its needed statement is as follows. Let \(V,W\) vary in a compact family of real analytic circle potentials, with one common strip of analyticity, zero constant terms, and \(W\) separated from constants. Set

\[
P_{\rm quad}(V)=\sum_{m\ge1}m|v_m|^2.
\]

Then, for some fixed \(d>0\),

\[
\left|\int_{U(N)}e^{N\sum_j(V+iW)(\theta_j)}dU\right|
\le e^{N^2(P_{\rm quad}(V)-d)+C N\log(N+1)}.
\tag{36}
\]

No strict positivity of the formal density of \(V\) is required. The exact real-energy deficit from \(P_{\rm quad}\) is the square distance of the actual moments from the formal moments. If that deficit can vanish, the formal density is an admissible nonnegative analytic density and is positive almost everywhere. Its integral against \(|W'|^2\) is then positive. Compactness gives the joint energy/force gap used by the complete pole-free gauge graph. The cited theorem supplies that proof; (36) is applied below to one compact full-field family.

### Exact rotated first plane

Fix

\[
\vartheta=-\frac\pi8,
\qquad
g=e^{2i\vartheta}=\frac{1-i}{\sqrt2},
\qquad
\alpha(X)=e^{i\vartheta}\sqrt{f_1(X)}.
\tag{37}
\]

Choose the local square root with

\[
\alpha(X_\dagger)=2^{-1/4}(1-i).
\]

Write \(A=\operatorname{Re}\alpha\) and \(B=\operatorname{Im}\alpha\). Thus at the reference

\[
A^2=\operatorname{Re}g=\frac1{\sqrt2},
\qquad
B=-2^{-1/4},
\qquad
\operatorname{Re}\{g(1-f_1)\}=\frac1{\sqrt2}>0.
\tag{38}
\]

At strength zero, rotate the two real coordinates of the first standard Gaussian by \(e^{i\vartheta}\). The exact full integral is

\[
\begin{aligned}
I_N(X)=e^{-\Gamma(X)}\frac g\pi
\int_{\mathbb C}e^{-g|Z_1|^2}
\mathbb E_{Z_{\ge2}}
T_N\left(
\alpha Z_1,\alpha\overline Z_1;
\sqrt{\frac{f_m}{m}}Z_m,
\sqrt{\frac{f_m}{m}}\overline Z_m\ (m\ge2)
\right)d^2Z_1.
\end{aligned}
\tag{39}
\]

The semicolon separates the first pair of slots from all higher pairs. The higher variables are independent standard complex Gaussians. In the first pair, the notation \(\overline Z_1\) refers to the original two real coordinates; the common complex rotation has already been included in \(\alpha\).

During the rotation from zero to \(\vartheta\), \(\operatorname{Re}e^{2i\theta}\ge1/\sqrt2\). At fixed rank the Gaussian therefore dominates the entire linear growth of the Toeplitz source on every end cap, as in (12). The rotation is exact, with no pole or end contribution. The fixed-rank all-mode limit follows from (9)–(10).

Shrink an initial compact neighborhood \(\mathcal K_0\) so that (34) holds throughout it, and also

\[
|A|\le1,\qquad |B|\ge\frac12,
\qquad
\operatorname{Re}\{g(1-f_1)\}\ge\frac12.
\tag{40}
\]

Only a later, final shrinking will be used to control

\[
\varepsilon(X)=\left(A(X)^2-\operatorname{Re}g\right)_+,
\qquad \varepsilon(X_\dagger)=0.
\tag{41}
\]

### Central mass and the entire higher bath

Choose \(\sigma>0\) with \(R_fe^{2\sigma}<1\). Let \(r_m=C_fR_f^m e^{2\sigma m}\) for \(m\ge2\), increasing \(C_f\) if necessary, and define the common higher-field norm

\[
\mathcal B(Z)^2=\sum_{m\ge2}r_m|Z_m|^2.
\tag{42}
\]

It bounds the analytic Fourier norm squared of the entire higher linear source. Choose \(k_1\) with \(k_1\ge e^{2\sigma}|\alpha(X)|^2\) on \(\mathcal K_0\). The central region is

\[
\mathcal A_N=
\{k_1|Z_1|^2+\mathcal B(Z)^2\le\rho^2N^2\},
\tag{43}
\]

where \(\rho>0\) is sufficiently small and fixed. The complete central Toeplitz estimate, by the same exact Borodin–Okounkov formula used in the saved gauge theorem near the uniform density, is

\[
T_N=
\exp\left[g f_1|Z_1|^2+\sum_{m\ge2}f_m|Z_m|^2\right]
\{1+O(e^{-c_0N})\}
\tag{44}
\]

uniformly on (43). Indeed, dividing the linear slots by \(N\) gives a small analytic perturbation of the zero potential; fixed nested circles then have the strict separation required for the exact Hankel-tail estimate. Every higher Fourier coefficient is included in that analytic norm.

The completed central Gaussian has first precision \(g(1-f_1)\) and higher precisions \(1-f_m\). By (34) and (40), all their real parts are uniformly positive. Its total complex mass is exactly

\[
\frac g{g(1-f_1)}\prod_{m\ge2}(1-f_m)^{-1}
=\prod_{m\ge1}(1-f_m)^{-1}.
\tag{45}
\]

Its absolute mass is uniformly finite. Its complement of (43) is \(O(e^{-c_1N^2})\), by a Gaussian exponential moment in the norm \(k_1|Z_1|^2+\mathcal B^2\). The coefficients \(r_m\) are summable and bounded, so the complete product of these exponential moments is finite for a sufficiently small fixed parameter. Thus the integral of (44) over the central region differs from (45) by \(O(e^{-c_2N})\).

It remains to estimate the integral of the **actual** Toeplitz source outside (43), not merely the completed central Gaussian. The following three sets exhaust that complement.

### Far first field

Put \(L=8\). The full finite-rank real-source Schur bound, first bounding the first-mode potential pointwise, gives

\[
|T_N|
\le
\exp\left[2N|A||Z_1|+\sum_{m\ge2}\chi_m|Z_m|^2\right],
\qquad
\chi_m=(\operatorname{Re}\sqrt{f_m})^2
=\frac{|f_m|+\operatorname{Re}f_m}{2}.
\tag{46}
\]

Here \(0\le\chi_m\le|f_m|<15/16\), and \(\sum_{m\ge2}\chi_m<\infty\). Hence the whole higher bath has finite absolute mass \(\prod_{m\ge2}(1-\chi_m)^{-1}\), uniformly on \(\mathcal K_0\).

For \(|Z_1|>LN\), \(|A|\le1\) and \(\operatorname{Re}g=1/\sqrt2\) imply

\[
-\operatorname{Re}g\,|Z_1|^2+2N|A||Z_1|
\le-\frac{\operatorname{Re}g}{2}|Z_1|^2.
\tag{47}
\]

Integrating (46) therefore bounds the **entire** far-first-field contribution by \(Ce^{-c_3N^2}\). Every higher Gaussian field is unrestricted in this bound.

### Large higher field with bounded first field

The full quadratic real-source bound instead gives

\[
|T_N|\le
\exp\left[A^2|Z_1|^2+\sum_{m\ge2}\chi_m|Z_m|^2\right].
\tag{48}
\]

Choose \(\eta=\rho/2\). There is a fixed \(\tau>0\) for which the tilted higher-field exponential moment is uniformly finite:

\[
\mathbb E\exp\left[\sum_{m\ge2}\chi_m|Z_m|^2+\tau\mathcal B(Z)^2\right]
=\prod_{m\ge2}(1-\chi_m-\tau r_m)^{-1}\le C_4.
\tag{49}
\]

For example, first ensure \(\tau\sup_mr_m<1/32\); (34) keeps every denominator positive, and geometric decay makes the product converge. On

\[
|Z_1|\le LN,\qquad \mathcal B(Z)>\eta N,
\]

equations (48)–(49) bound the actual integral by

\[
C_5N^2\exp\left[N^2\{\varepsilon(X)L^2-\tau\eta^2\}\right].
\tag{50}
\]

This controls the whole high-field event, including every mode and arbitrarily large higher-field excursions. It does not rely on a fixed mode cutoff.

### Complete bounded annulus

The remaining part of the complement of (43) satisfies

\[
r_*N\le|Z_1|\le LN,
\qquad
\mathcal B(Z)\le\eta N,
\qquad
r_*:=\frac{\sqrt3\,\rho}{2\sqrt{k_1}}>0.
\tag{51}
\]

Put \(y=Z_1/N\) and divide every linear slot in (39) by \(N\). The resulting real and imaginary circle potentials \(V,W\) lie in a fixed compact family on a narrower analytic strip: (51) bounds their strong analytic norm, whose embedding into the weaker strip is compact. Their first-mode pieces are

\[
V_1(\theta)=2A\operatorname{Re}(y e^{i\theta}),
\qquad
W_1(\theta)=2B\operatorname{Re}(y e^{i\theta}).
\tag{52}
\]

Higher modes cannot cancel this first Fourier coefficient. Therefore

\[
\int|W'|^2\frac{d\theta}{2\pi}
\ge2B^2|y|^2\ge\frac{r_*^2}{2}>0.
\tag{53}
\]

Apply (36) to this whole compact family. Its quadratic comparison pressure is exactly

\[
N^2P_{\rm quad}(V)
=A^2|Z_1|^2+\sum_{m\ge2}\chi_m|Z_m|^2.
\tag{54}
\]

Combining (36), (39), and (54), and retaining the complete Gaussian bath, bounds the actual annular contribution by

\[
C_6N^2\exp\left[
N^2\{\varepsilon(X)L^2-d\}+C N\log(N+1)
\right].
\tag{55}
\]

There is no omitted gauge neighborhood or first-field angle in (55). The annulus is estimated only after the complete gauge cycle has received the signed bound (36).

### Open neighborhood and completed original current

All constants \(\rho,\eta,\tau,r_*,d,L\) above were fixed on the initial neighborhood \(\mathcal K_0\), before the final physical shrinking. Since \(\varepsilon(X_\dagger)=0\), choose an open neighborhood \(\mathcal U\) with compact closure inside \(\mathcal K_0\) such that

\[
\boxed{
\varepsilon(X)L^2<\frac14\min\{\tau\eta^2,d\},
\qquad X\in\overline{\mathcal U}.}
\tag{56}
\]

Equations (47), (50), and (55) then make the entire noncentral auxiliary current \(O(e^{-c_7N^2+C N\log N})\). Equations (44)–(45) supply its completed central mass with \(O(e^{-c_2N})\) error. Multiplying by the original \(e^{-\Gamma}\) proves (35). The error is uniform on \(\overline{\mathcal U}\), and \(G_0\) is bounded away from zero there.

The map \(X\mapsto f_1(X)\) is nonconstant and has a nonzero derivative at the point (32). For example, with \(u,v,p\) fixed, writing \(k=uv/p\) gives

\[
f_1(x)=1-\frac{(1-u)(1-v)}{1-p}\frac{1-x}{1-kx},
\qquad
\frac{df_1}{dx}=\frac{(1-u)(1-v)}{1-p}\frac{1-k}{(1-kx)^2}\ne0.
\tag{57}
\]

Thus every sufficiently small physical neighborhood in (56) contains points on both sides of \(\operatorname{Re}f_1=1\). The bound is genuinely open beyond the quadratic comparison boundary, rather than an estimate confined to that boundary.

Along the strength path at (32), \(1+a_1-f_1=a_1+i\), while all higher \(1+a_m-f_m\) have positive real part by (34). A fixed physical neighborhood preserves nonvanishing of these denominators for every \(s\in[0,s_0]\). Consequently the coherent return (5) is defined on the same open patch, and (35) estimates it with **all** crossing, end, and strength terms retained. In particular,

\[
I_N^{\,1-\Phi_{s_0}}
=G_0-\mathcal I_{N,s_0}+O(e^{-cN})
\tag{58}
\]

there, with the exact original complement on the left. This is a completed weak-strength return estimate for the unchanged filter family.

The physical source at (32) has moved to a strict scalar radius smaller than the old near-boundary witness radius. No complete external four-torus estimate is asserted. The old above-gravity coefficient witness and its unresolved external complement are unchanged. The new result evaluates an open full-gauge amplitude region and the full coherent return on it; it does not by itself determine any original four-charge entropy.

## Uniform weak strength for the unchanged center

The same completion evaluates a whole weak-strength neighborhood of the **original fixed analytic center**, rather than only its endpoint. Under the general reference hypotheses (32a), there are a physical neighborhood \(\mathcal V\) of \(X_*\), \(s_*>0\), and \(c>0\) such that

\[
\boxed{
\mathcal I_{N,s}(X)
=G_s(X)e^{N^2\mathcal P_s(X)}
\{1+O(e^{-cN})\},
\qquad X\in\mathcal V,\quad |s|\le s_*.}
\tag{59}
\]

The estimate is uniform on a fixed compact closure of a smaller physical neighborhood and on the displayed **complex** strength disk. The functions \(G_s,\mathcal P_s\), the center \(z_m\), and every \(a_m=s\mathfrak q^m\) are exactly those in (2)–(4). This is a weak-strength theorem obtained from a new completed cycle, not a continuation of the saved large-strength relative error estimate.

### Exact translated cycle

Keep \(g_1=g_*\) from (32c), and put \(g_m=1\) for \(m\ge2\). Define

\[
\lambda_m=\sqrt{\frac{g_mc_m}{m}},
\qquad
D_m=1-c_m,
\qquad
d_m=\frac{w_m}{D_m},
\qquad
\delta_m=\frac{Nd_m\lambda_m}{g_m}.
\tag{60}
\]

At \((X_*,s=0)\), the first completed precision \(g_1D_1\) has positive real part by (32d). For all higher modes, (32a) gives positive real part of \(D_m\). Shrink a preliminary physical neighborhood and a preliminary complex strength disk so that both margins remain uniform. The source coefficients, the \(d_m\), and their relevant analytic norms have common geometric bounds; in particular

\[
\left(\sum_m\frac{e^{2\sigma m}}m|d_m|^2\right)^{1/2}
\le C_d|s|
\tag{61}
\]

for a fixed sufficiently small \(\sigma>0\). The actual decay radius \(\mathfrak q<1\), which may exceed the physical source radius, is used in choosing this norm.

After the same first-plane rotation, translate both analytic coordinates of mode \(m\) by \(\delta_m\). Their resulting Toeplitz slots are

\[
t_m^+=\frac{Nd_m}{m}+\lambda_mY_m,
\qquad
t_m^-=\frac{Nd_m}{m}+\lambda_m\overline Y_m.
\tag{62}
\]

Indeed, \(Nw_m/m+\lambda_m\delta_m=Nd_m/m\), since \(\lambda_m^2=g_mc_m/m\). The translation has no pole. Its finite-section end terms vanish by the Gaussian estimate (12). The shift square norm is finite at every fixed rank, and the geometric bounds make the translated finite sections uniformly integrable. Modes with \(c_m=0\) have \(\lambda_m=\delta_m=0\); no division by \(c_m\) occurs.

Define the exact normalized Toeplitz factor

\[
\begin{aligned}
\mathscr R_N(d,Y)
:={}&T_N(t^+,t^-)
\exp\left[
-N^2\sum_m\frac{d_m^2}{m}
-N\sum_m d_m\lambda_m(Y_m+\overline Y_m)
-\sum_m g_mc_m|Y_m|^2
\right].
\end{aligned}
\tag{63}
\]

The full translated identity is

\[
\boxed{
\mathcal I_{N,s}
=G_s e^{N^2\mathcal P_s}
\int\mathscr R_N(d,Y)\,d\nu_{gD}(Y),}
\tag{64}
\]
\[
d\nu_{gD}=
\prod_m\frac{g_mD_m}{\pi}e^{-g_mD_m|Y_m|^2}\,d^2Y_m,
\qquad
\int d\nu_{gD}=1.
\tag{65}
\]

As before, the infinite product in (65) means the limit of its finite-section Gaussian integrals, or its normally convergent density correction to a real Gaussian reference, rather than an infinite-dimensional Lebesgue measure. To verify the constant in (64), use

\[
\frac{d_m^2}{m}-g_m(\delta_m/N)^2
=\frac{w_m^2}{mD_m},
\]

and combine this with the unchanged center constant \(-a_mz_m^2/m\). The resulting exponent is exactly \(\mathcal P_s\) in (4). All linear Gaussian terms cancel against their central Toeplitz counterparts.

### Actual modulus comparison after translation

Write

\[
h_m=\operatorname{Im}d_m,
\quad A_m=\operatorname{Re}\lambda_m,
\quad B_m=\operatorname{Im}\lambda_m,
\quad Q_m=1-mA_m^2\quad(m\ge2).
\tag{66}
\]

For the higher modes, \(Q_m=1-\kappa(c_m)\) is uniformly positive after the preliminary shrinking. This also holds for complex strength: \(\kappa\) is Lipschitz with constant one, so \(\kappa(f_m-s\mathfrak q^m)\le\kappa(f_m)+|s|\mathfrak q^m\). The \(Q_m\) tend to one geometrically.

Apply the complete quadratic Schur bound to the real part of (62). Combining it with (63)–(65) gives the following exact exponent in its absolute comparison:

\[
-\sum_m\{\operatorname{Re}g_m-mA_m^2\}|Y_m|^2
+2N\sum_mh_mB_m\operatorname{Re}Y_m
+N^2\sum_m\frac{h_m^2}{m}.
\tag{67}
\]

For example, the linear term follows from
\(\operatorname{Re}d_m\operatorname{Re}\lambda_m-\operatorname{Re}(d_m\lambda_m)=h_mB_m\). Thus no complex source shift is discarded in this comparison.

Complete the real squares only in modes \(m\ge2\). Their positive Gaussian reference has precisions \(Q_m\) and means

\[
Nu_m,\qquad u_m=\frac{h_mB_m}{Q_m}.
\tag{68}
\]

Its total comparison constant is finite, and its exponential shift cost is

\[
L_s:=\sum_m\frac{h_m^2}{m}
+\sum_{m\ge2}\frac{h_m^2B_m^2}{Q_m}
\le C_L|s|^2.
\tag{69}
\]

Choose a common summable analytic-norm envelope \(r_m\ge e^{2\sigma m}|c_m|\) for the higher fields. Then

\[
\sum_{m\ge2}r_m|u_m|^2\le C_u|s|^2.
\tag{70}
\]

Both inequalities follow from (61), the positive margin in \(Q_m\), and the geometric bounds. The infinite normalization comparison is
\(\prod_{m\ge2}|D_m|/Q_m<\infty\), uniformly on the preliminary parameter set.

On \(|Y_1|\le LN\), (67) is therefore bounded by a positive higher Gaussian of mean (68), a fixed normalization factor, and

\[
\exp[N^2E(s,X)],
\]
\[
E(s,X):=
L_s+2L|h_1B_1|
+L^2\left((\operatorname{Re}\lambda_1)^2-\operatorname{Re}g_1\right)_+.
\tag{71}
\]

At the reference endpoint, \(E(0,X_*)=0\). The first two terms are \(O(|s|^2)\) and \(O(|s|)\), respectively. This is the complete translated comparison cost that the signed annulus and the higher-field tail must absorb.

### Exhaustion of the translated field

Fix a small central fluctuation radius as in (43). By (61), a sufficiently small preliminary strength disk keeps the deterministic source \(d_m/m\) in a smaller central Toeplitz ball. Thus (63) obeys

\[
\mathscr R_N(d,Y)=1+O(e^{-c_0N})
\tag{72}
\]

uniformly on that central region. The complete normalized Gaussian (65) has uniformly positive real precision, finite absolute mass, and an exponentially small complement of the central region. Its contribution is therefore \(1+O(e^{-c_1N})\).

For the actual complement, take a fixed \(L\) large enough for the first-field exterior, and a fixed small \(\eta\) for the higher-field split. These constants are chosen on the preliminary parameter set. The same three regions as above suffice:

* On \(|Y_1|>LN\), bound the first real Toeplitz potential pointwise before applying the higher-mode Schur bound. In (67)'s unsimplified form, its Gaussian exponent is bounded by
    \[
    -\operatorname{Re}g_1|Y_1|^2
    +2N\{|A_1|+|d_1\lambda_1|\}|Y_1|
    +N^2O(|s|+|s|^2).
    \]
    The higher modes have the complete shifted Gaussian reference (68). Choosing \(L>4\sup(|A_1|+|d_1\lambda_1|)/\operatorname{Re}g_1\), and then making the strength disk smaller if necessary, gives an \(O(e^{-c_2N^2})\) bound for the entire far-first-field current, with the higher bath unrestricted.
* On \(|Y_1|\le LN\) and \(\mathcal B(Y)>\eta N\), (70) puts the higher Gaussian mean inside \(\eta N/2\) when the strength disk is small. The centered higher Gaussian then has \(\mathcal B\)-norm greater than \(\eta N/2\). The complete Chernoff product used in (49) gives a fixed loss \(\tau\eta^2/4\). Including (71), the actual contribution is bounded by
    \[
    C N^2 e^{N^2(E(s,X)-\tau\eta^2/4)}.
    \]
* On the remaining noncentral region, \(|Y_1|/N\) is bounded above by \(L\) and below by a fixed \(r_*>0\), while \(\mathcal B(Y)\le\eta N\). The first Fourier coefficient of the imaginary potential is now \(h_1+B_1Y_1/N\). At the reference, \(B_1\ne0\). A preliminary shrinking with \(|h_1|\le|B_1|r_*/2\) keeps this coefficient uniformly away from zero. The full family of potentials is compact on a weaker analytic strip. The complete debit theorem (36) therefore gives a fixed \(d_*>0\), uniformly on this entire annulus, and the actual contribution is bounded by
    \[
    C N^2e^{N^2(E(s,X)-d_*)+C'N\log(N+1)}.
    \]

All three estimates concern the same translated full cycle. The higher-field event uses every higher mode, and the annular estimate integrates every gauge configuration and first-field angle. No neutral-insertion or center packet has been substituted.

The debit \(d_*\) and the Gaussian tail constants are fixed on the preliminary compact parameter family. Since \(E(0,X_*)=0\), make a final product-neighborhood choice \(X\in\overline{\mathcal V}\), \(|s|\le s_*\) such that

\[
\sup E(s,X)<\frac14\min\{\tau\eta^2/4,d_*\}.
\tag{73}
\]

The entire actual noncentral current is then exponentially small at quadratic speed. Equations (64), (65), and (72) prove (59), with the central \(e^{-cN}\) error determining its stated relative rate.

### Holomorphic error and coherent return

Every finite-rank function in (59) is holomorphic in \(s\) on the chosen complex disk, including at the auxiliary zeros \(c_m=0\). The branch \(G_se^{N^2\mathcal P_s}\) is nonzero there. Thus

\[
E_N(s,X):=\frac{\mathcal I_{N,s}(X)}{G_s(X)e^{N^2\mathcal P_s(X)}}-1
\]

is holomorphic and satisfies \(\sup|E_N|\le Ce^{-cN}\). On any smaller fixed strength disk, Cauchy's inequality gives

\[
\boxed{
\sup|\partial_s^kE_N(s,X)|\le C_k e^{-cN}
\quad\text{for every fixed }k.}
\tag{74}
\]

In particular, \(\partial_s\log(G_se^{N^2\mathcal P_s})=O(N^2)\) on the same compact set, so the exact remainder derivative is also bounded relative to the explicit branch by \(O(N^2e^{-cN})\). This justifies strength differentiation of the completed weak theorem, not just formal differentiation of its leading exponent.

At \(s=0\), (59) gives the exponentially small full current (5). For any \(0<s_1\le s_*\), the entire actual weak band obeys the exact signed identity

\[
\mathcal I_{N,0}-\mathcal I_{N,s_1}
=G_0-\mathcal H_{N,s_1}
-\int_0^{s_1}\partial_s\mathcal R_{N,s}\,ds,
\tag{75}
\]

with the last integral controlled by the holomorphic remainder theorem above and with its exact endpoint relation retained. For a larger original strength \(s_0\), (5) still completes the whole coherent return through the intermediate interval; no separate bound on the absolute integral of that intermediate return is inferred. The original complement remains the one in (26) or (58), and the external four-charge period remains uncompleted outside the stated physical neighborhood.
