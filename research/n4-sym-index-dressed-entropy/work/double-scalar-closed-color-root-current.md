# Closed root current with four radial colors

Date: 2026-10-22. The bare root-only correction, paired with its original undeformed full root torus, is an ordinary finite-color period in all \(N\) physical slots. An exact full-\(N\) mean-margin cover and the finite-color compact theorem give a local norm \(|\mathcal M_N|e^{o(N^2)}\), uniformly in the original-root count, at one fixed temperature and scalar radius. This removes the root-fraction parameter from this closed-family estimate.

The full root pairing is part of the statement. A selected hard original-root chart, or a chart with a surviving face operator, is not replaced by the torus. Its complement must be included before the following theorem applies. The result also does not bound a coupled Abel spectator current.

The exact pointwise family is [central defect resummation](double-scalar-central-defect-resummation.md), equation (11), with the bounded representative of [scalar transport](double-scalar-bounded-base-scalar-transport.md), equation (4). The compact analytic input is the new [finite-color compact core](double-scalar-finite-color-compact-core.md). The actual geometric cover is [conditional-mean clump decomposition](clump-decomposition.md), in its U form. The deduction awaits independent review.

## Original closed pairing

Write
\[
c_{\rm sc}=\frac{1-tu}{(1-t)(1-u)},\qquad
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-uz)(1-t/z)(1-u/z)}.
\tag{1}
\]
Let \(F_N=e^{R_N}B_N\) be the original symmetric physical source and insertion on all \(N\) slots. In particular, \(B_N\) may be the original central collective polynomial. Keep the original abelian factor \(\mathcal A_1=c_{\rm sc}e^{R_1}\) exactly once when passing to the physical SU expression.

For \(r+D=N\), the bare closed seed correction is the following specific current:
\[
\begin{aligned}
\mathscr R_{N,r}[\chi]
={}&\frac{c_{\rm sc}^N}{\mathcal A_1 r!}
\int_{C_0^r}\chi(V)\prod_{i<j\le r}Q(v_i/v_j)\\
&\quad\times
\left\langle\frac{B^D-(b+\rho(V))^D}{D!},
\prod_{a<b}Q(u_a/u_b)\prod_{a,i}Q(u_a/v_i)
F_N(V,U)\,d\mu(U)\right\rangle d\mu(V),
\end{aligned}
\tag{2}
\]
where \(d\mu(z)=dz/(2\pi iz)\), \(C_h\) is the circle of logarithmic radius \(h\), and
\[
b=C_{-\delta/2},\qquad p_{\rm g}=C_{7\delta/8},\qquad
B=C_{9\delta/8}.
\tag{3}
\]
The pointwise resummation identity applies to arbitrary unit roots \(V\). Its source, original-root kernel, and coefficient \(1/r!\) in (2) are the ones being paired. Setting \(\chi=1\) is the original undeformed closed root pairing of this bare correction. It is not a statement that an unrelated retained chart already has this pairing.

The complete primitive has the exact annular representation \(\rho=B-p_{\rm g}\) in every joint product occurring here. Its proof uses only radial separation and is valid for every root phase. Thus
\[
\boxed{
\mathscr R_{N,r}[1]
=\frac{c_{\rm sc}^N}{\mathcal A_1 r!D!}
\int_{C_0^r}
\left\langle B^D-(b+B-p_{\rm g})^D,\Omega_N\right\rangle,
}
\tag{4}
\]
where \(\Omega_N\) contains all physical pair factors and \(F_N\), with no extra root insertion. This is precisely the globally paired bare root-only family to be estimated below.

## Exact chart reconstruction and scope

At positive \(\delta\), every product in (4) is an ordinary compact pole-free integral. Therefore, for any measurable original-root chart indicator \(\chi\),
\[
\boxed{\mathscr R_{N,r}[1]
=\mathscr R_{N,r}[\chi]+\mathscr R_{N,r}[1-\chi].}
\tag{5}
\]
Both coefficients are \(+1\), and both terms retain the same source and physical insertion. A finite signed chart cover gives the corresponding pointwise sum with its actual cover coefficients. No approximation or signed-domain inequality enters this reconstruction.

For example, the common root chart has
\[
v_i=e^{2\pi i(c_0+\xi_i)},\quad
|\xi_i|\le L_0,\quad \sum_i\xi_i=0,
\qquad
d^ry=\sqrt r\,dc_0\,dH_{r-1}(\xi).
\tag{6}
\]
Its integral is exactly the first term of (5), by the injectivity and coarea calculation of common-mean (1)--(3). The second term remains the integral over the complementary original root set. The common closed mean and the real trace in (6) are thus unchanged within that chart; they are not transferred to auxiliary slots.

If a chart has already been deformed, its own exact Stokes identity must include its induced endpoint and polar faces before it can be identified with its original summand in (5). Formula (5) does not assert that a previously computed subset of such faces is complete. The proof below starts from the undeformed closed current (2) with \(\chi=1\). It gives no separate estimate for the two summands of (5), and it retains no surviving hard-root predicate. Extra old marked prefactors or Abel spectators outside (2) are not covered by the theorem.

## Finite-color normalization and guard

Every branch in (4) has four possible radial colors,
\[
\rho_c\in\{0,-\delta/2,7\delta/8,9\delta/8\}.
\tag{7}
\]
Their pairwise radial differences avoid \(\pm\delta\) by at least \(\delta/8\). The whole span is \(13\delta/8<2\delta\), so reciprocal product-wheel factors exposed by a raw determinant also have a \(c\delta\) guard. The source annulus is legal for \(\delta<c_{\rm src}\beta\). These guards hold for all angular coordinates and do not depend on the root count.

Expanding the normalized auxiliary power gives coefficients \((-1)^{n_p}/(n_b!n_p!n_B!)\). The original factor \(1/r!\) is retained. Relative to canonical \(1/N!\), the absolute coefficient mass at fixed \(r\) is at most
\[
\binom Nr(1+3^{N-r}),\qquad
\sum_{r=1}^{N-1}\binom Nr(1+3^{N-r})\le2^N+4^N.
\tag{8}
\]
Thus the color algebra has only linear-rank logarithmic entropy. It does not create a quadratic-rank allowance.

## Full physical mean cover

Apply the same phase-only good-mean cover to all \(N\) labeled angular coordinates before selecting a color branch. The geometric identity is independent of the radial colors and therefore commutes with the finite color polynomial in (4). At a fixed branch, let \(f_c\) be the external count and \(m_c\) the core count of color \(c\), with
\[
f=\sum_cf_c,\qquad m=\sum_cm_c=N-f.
\]
Condition on the actual angular mean \(a\) of these \(m\) core coordinates. The remaining domain is the full asymmetric section
\[
\xi\in(J-a)^m,\qquad \sum_i\xi_i=0,
\qquad [-b_0/2,b_0/2]\subset J-a\subset[-2b_0,2b_0].
\tag{9}
\]
Every occupancy and mean-band flag is external-only at fixed \(a\), and every external angle has distance at least \(b_0/2\) from that mean. The U coarea is exactly
\[
d^m\theta=\sqrt m\,da\,dH_{m-1}(\xi).
\tag{10}
\]
The mean is integrated over its actual finite outer domains. No mean endpoint is removed or completed to infinity.

Choosing the external labels cancels factorials color by color:
\[
\prod_c\frac1{(m_c+f_c)!}\binom{m_c+f_c}{f_c}
=\frac1{\prod_cm_c!\prod_cf_c!}.
\tag{11}
\]
After the external color sum, the cover mass is at most \(C_{\rm grid}^f/f!\) times a fixed color factor. The deviation-core normalization is exactly the coefficient normalization \(1/\prod_cm_c!\) in the finite-color moment pencil. No replacement by a fictitious \(1/m!\) is made.

Subtract the actual weighted radial mean
\[
\bar\rho=\frac1m\sum_cm_c\rho_c,
\tag{12}
\]
as part of a simultaneous complex normalization of every physical slot. In scaled core coordinates, color \(c\) lies on
\[
x=\zeta(u-i a_c),\qquad
a_c=\frac{\rho_c-\bar\rho}{2\pi|s|},\qquad
\sum_cm_ca_c=0,
\quad |a_c|\le C\delta/\beta.
\tag{13}
\]
The real equation \(\sum u=0\) is only the definition of the mean coordinate in (10). The physical complex deviations also have zero sum by (12). Ratio invariance preserves the full source and filter under this simultaneous normalization.

All colors now use one conditional Fourier variable. Their initial radial Fourier factors cancel by (13). The previous sparse original-root Fourier variable is absent because the original root circles have already been restored by (5), not because their marks were reassigned within a hard chart.

## Conditional physical scalar and source

Let \(d_e\) be the actual complex external coordinates relative to the mean in (12), and put \(Q=\sum_e d_e^2\), \(U=\sum_e d_e\). The full physical pair polynomial is exactly
\[
\sum_{a<b}(w_a-w_b)^2
=N\sum_{i=1}^m\xi_i^2+NQ-U^2,
\tag{14}
\]
where the core \(\xi_i\) here include their fixed complex color offsets and sum to zero. After the retained heavy branch changes, its Gaussian level is \(M=N-v\), \(v\le3f\), and
\[
E_{\rm mix}
=\frac{\pi i}{\sigma\tau}(NQ-U^2)
+m\sum_{\mathscr H}j_i(d_e).
\tag{15}
\]
The exact Cartan remainder, external pair factor, and pure Gaussian reference change remain as in light-interface (24)--(33). The reference is the original
\[
\mathcal M_N=\exp[(N^2-1)\mathcal F],\qquad
\mathcal F=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau}.
\tag{16}
\]
In particular, the fixed color offsets are not estimated by a separate \(N^2\delta/\beta^2\) central error. The signed colored core retains their exact Gaussian contour dependence.

Every genuinely external slot has the mean separation in (9). The physical scalar coercivity gives \(-cNQ^{\rm real}/\beta^2\). Light providers near a chiral wall have a fixed larger angular distance, so their tangential compact cost is absorbed by choosing \(b_0\) sufficiently small. The other linear costs are \(O(Nf/\beta)+O(Nf)\), while the complex external offsets cost \(O(Nf\delta/\beta^2)\). The remaining external pair and pure-reference allowances are \(O(f^2/\beta^2)+O(Nf)\). These are the same physical estimates as in the ordinary conditional mean cover, with constants uniform over the four bounded colors.

First expose the potentially scalar-scale first layers, using the exact opposite-period Cauchy identities. This retains at least \(N-Cf\) colored core coordinates with shifted light masses in a fixed strip. The raw determinants and their actual real angular Fourier phases remain outside. Their bound on (7) is
\[
Cf^2\log(C/\delta)+Cf\log(N/\beta).
\tag{17}
\]
The retained color-offset sum after exposure is at most \(Cf\delta/\beta\); its compensated low-Fourier Gaussian costs only \(Cf^2\delta^2/\beta^2\). This fits the quadratic external allowance. Applying an uncleared fixed-gap theorem directly at the tiny distance \(\delta/\beta\) is not used.

The finite-color compact theorem keeps a common analytic bulk, one common \(O(f)\) clearing-row support, and every full-rank endpoint-connector matrix. The latter has exponentially small matrix norm and is summed as a full-rank error, not declared zero. The original source is decoupled on all \(N\) physical slots before these operations. Its low-Fourier field coefficient is \(O(f)\), and its Gaussian source allowance is \(C(1+\epsilon_\beta f^2)\). The original collective filter uses its full \(N^2\) denominator throughout.

## Sparse-clump norm

Combining the physical scalar with the finite-color theorem gives the actual conditional norm
\[
\boxed{
\begin{aligned}
\log\frac{\|\mathcal K_f\|}{|\mathcal M_N|}
\le{}&-\frac{cNf b_0^2}{\beta^2}
+Cf^2\left[\beta^{-2}+\log(C/\delta)\right]\\
&+Cf\log(N/\beta\delta)
+C_{\beta,\delta}N+O(\log N).
\end{aligned}
}
\tag{18}
\]
The norm integrates the exposed raw coordinates on their actual colored paths while the large core stays signed. The linear-rank term includes color coefficient entropy and fixed normalization factors. It is independent of the smallest color occupation. The true conditional endpoint corrections are included in this norm.

Choose a sparse threshold \(f\le\kappa N\) with
\[
C\kappa[1+\beta^2\log(C/\delta)]<c b_0^2.
\tag{19}
\]
For sufficiently large \(N\), the \(f\)-dependent positive terms in (18) are absorbed into half its negative term. Summing the exact external coefficient mass from (11), the finite mean domains, and the color coefficient mass (8) yields
\[
\boxed{
\left|\sum_{r=1}^{N-1}\mathscr R_{N,r}[1]\right|_{\rm sparse\ clump}
\le |\mathcal M_N|\exp[C_{\beta,\delta}N+O(\log N)].
}
\tag{20}
\]
The notation denotes the sum of the actual cover pieces, with their orientations. No absolute integral of the large core occurs. The \(f=0\) term needs only its signed compact bound; an exact cancellation of the full endpoint-corrected central current is unnecessary.

The complement of the full-\(N\) good-mean cover has actual pair variance at least \(c\kappa a_0^2N^2\), where \(a_0\) is its smaller fixed cover width. The fixed-regulator full-density estimate therefore bounds that complement by
\[
|\mathcal M_N|\exp[-c'\kappa a_0^2N^2/\beta^2+o(N^2)]
\tag{21}
\]
when the normalized absolute allowance below is sufficiently small. This variance uses all physical slots and has no original-root fraction. Equations (20)--(21) supply the whole local norm required by the uniform closed filtered assembly.

## Temperature and radius ledger

The old fixed-marked-fraction argument has genuine temperature restrictions in addition to its adjustable sparse threshold. If \(r\ge\eta N\), the physical saddle centers divided by \(M\) are bounded independently of \(\eta\), but the residual two-Fourier widths are \(O(\eta^{-1/2})\). An absolute periodic-corner estimate needs analytic reserve at least \(C/\eta\). Its marked-only tail also requires a cutoff \(\Lambda_\eta\) depending on \(\eta\). The compact proof assumes
\[
R_{\min}\gg r_0+\Lambda_\eta,
\qquad
h_{\rm an}-CR_{\max}\gg1+\Lambda_\eta+\Lambda_\eta^2+r_0^2.
\tag{22}
\]
With \(R_{\min}\asymp b_0/\beta\) and available analytic width \(O(1/\beta)\), these are real upper bounds on \(\beta\). Decreasing the flavor fraction alone does not remove them. Relative-saddle and affine costs can be reduced by choosing that fraction smaller, but this does not establish an overlap with a migration threshold selected only after \(\beta\) is fixed.

For the closed current above, all corresponding constants depend instead on the fixed number \(S\le4\). In the direct high-Fourier product, same-endpoint zeros within each color give
\[
K_{m,S}=\min_{\sum_{j=1}^{2S}k_j=m}\sum_jk_j^2
\ge\frac{m^2}{2S}.
\tag{23}
\]
Since the retained \(m\asymp N\), one fixed cutoff \(\Lambda_S N\) controls all color occupations. Every initial color phase is compensated exactly on its own interval, and every curtain remains. There is no relative Fourier parameter and no \(1/r\) residual width.

A sufficient common hierarchy is consequently:

* Fix the four-color bound, mean-cover geometry, shifted-mass strip, and \(\Lambda_S\); then choose the fixed local radius and clearing length.
* Choose \(\kappa\) small enough for the retained-rank reserve, light fraction, and original collective plateau.
* Choose the temperature so that \(\beta<c b_0^2\), \(b_0/\beta\gg r_0+\Lambda_S\), and the actual unused modular width satisfies \(h_{\rm an}-CR_{\max}\gg1+\Lambda_S+\Lambda_S^2+r_0^2\). Its original small Gaussian-source norm is required as well. Every constant here is independent of \(r/N\).
* Keep \(\delta<c_{\rm src}\beta\), enforce (19), and require
\[
\mathcal L_\beta(\delta)
=C\left[\beta+\delta/\beta+
(1+\Lambda_{\rm cen})\delta+\beta^2\log(C/\delta)\right]
<c\kappa a_0^2.
\tag{24}
\]

The last condition gives (21); the same allowance can be compared with the chemical-complement gap. The balanced nome varies with the scalar radii in the original \((t,u,w,p)\) coordinates, so the \(\delta/\beta\) term is retained. At each fixed admissible \(\beta,\delta\), the coefficient term in (20) is \(o(N^2)\).

For fixed positive dressing \(A=A_1+A_2\), the choice \(\delta=c\beta^5\min(1,A)\) is compatible with this hierarchy and the physical scalar-filter condition at sufficiently small \(\beta\). There is no intermediate root threshold to feed back into a new temperature choice. This simultaneous parameter statement concerns the closed current (4). It neither discards a hard-root insertion in (5) nor changes the scope of the earlier restricted-chart estimates.
