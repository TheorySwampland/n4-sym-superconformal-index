# Complete source bound for short mixed strings

Date: 2026-10-28. Tenth analytic batch. Status: evaluated complete Gaussian source and mixed-current family, awaiting independent review. The original-cycle incidence is supplied separately by the matching hierarchy. Currents with a macroscopic nonquartet complement remain uncontrolled.

For scalar strings of lengths one through four on the three specified center radii, the full source has quadratic cost at most

\[
\frac{16}{3}R^2+60\delta N^2,
\tag{1}
\]

where \(R\) is the number of particles in strings of length less than four. Quartet particles do not contribute to the leading quadratic term. This estimate retains every Gaussian mode, every regular-source mode, and any bounded original radial Gaussian mask.

The Cauchy determinant and all matching multiplicities have subquadratic logarithmic cost on \(\delta_N=1/\log(N+e)\). Therefore the complete family with \(R\le N/18\) has raw upper pressure at most \(4/243<12/625\), through all integer ranks. Its original local and whole-Gaussian coefficient errors at the small-charge target are strictly below gravity.

## Exact source functional

Keep

\[
x=r e^{i(\pi/2+\eta)},\qquad r=e^{-\delta},
\qquad |\eta|\le\delta/4,\qquad
|u|=|v|=|p|=t\le\frac14,\qquad q=xuv/p,
\]
\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{2}
\]

For a mixed string configuration, write

\[
L_a\in\{1,2,3,4\},\qquad
\sum_aL_a=N,\qquad
z_a=r^{\mathfrak h_a}e^{i\theta_a},
\qquad
\mathfrak h_a\in\{0,3/2,11/4\}.
\tag{3}
\]

The complete string alphabet has moments

\[
P_m^+=\sum_a z_a^mS_{L_a}(x^m),\qquad
P_m^-=\sum_a z_a^{-m}S_{L_a}(x^{-m}),
\qquad
S_L(y)=\sum_{j=0}^{L-1}y^j.
\tag{4}
\]

At these nonunit center radii, \(P_m^-\) is generally not the complex conjugate of \(P_m^+\). Define

\[
k_4=\#\{a:L_a=4\},\qquad
R=N-4k_4=\sum_a(L_a\bmod4).
\tag{5}
\]

Let \(Z_m\) be the original independent standard complex Gaussian variables. For a measurable mask \(\chi\) depending only on their radii, with \(|\chi|\le1\), consider the full signed source

\[
\mathcal A_\chi(P^+,P^-)=
\mathbb E\!\left[
\chi
\exp\left\{
\sum_{m\ge1}\sqrt{\frac{h_m}{m}}
\left((1-x^m)Z_mP_m^+
+\overline{Z_m}P_m^-\right)
\right\}\right].
\tag{6}
\]

The mask may depend on rank and the external fugacities. In particular, it may be the original annulus
\(N/200<W_0<10N\), with
\(W_0=\sum_m\sqrt{|h_m|/m}|Z_m|\).
No new Gaussian field or radial variable is substituted.

## Gaussian angles before the bound

Conditional integration of each original Gaussian angle gives the exact factor

\[
I_0\left(
2|Z_m|\sqrt{\frac{g_mP_m^+P_m^-}{m}}
\right).
\tag{7}
\]

This uses the complex product of the two source coefficients. Applying \(|I_0(z)|\le I_0(|z|)\), then \(|\chi|\le1\), and finally the complete Rayleigh integral yields

\[
\boxed{
|\mathcal A_\chi(P^+,P^-)|
\le
\exp\left[
\sum_{m\ge1}
\frac{|g_m|\,|P_m^+P_m^-|}{m}
\right].}
\tag{8}
\]

The argument is valid without a conjugacy relation between \(P^+\) and \(P^-\). Taking the modulus of the original two linear Gaussian couplings before this angular integration would lose the cancellation used in (8).

All formulas can first be used with finitely many modes. The complete physical envelope is

\[
|h_m|\le
\frac{4t^m+2t^{2m}}{(1-t^m)^2}
\le8t^m,
\qquad
A:=\sum_{m\ge1}\frac{|h_m|}{m}\le\frac83.
\tag{9}
\]

For \(\delta\le1/100\), the absolute linear Gaussian coefficients in (6) are bounded by a fixed-rank multiple of
\(\sqrt{t^m/m}\,e^{(23/4)m\delta}\).
Their sum and squared sum converge. The Gaussian exponential therefore has an integrable majorant at each fixed rank, uniformly over the center phases. Dominated convergence completes (6)–(8). The bounds below also directly sum every mode on the right of (8).

## Quartet cancellation in every nonresonant mode

Put

\[
c=\frac{15}{8},\qquad a=\frac{23}{4}.
\tag{10}
\]

If \(4\nmid m\), the four exact root phases sum to zero. Since
\(|e^{-s+iy}-1|\le s+|y|\) for \(s\ge0\),

\[
|S_4(x^m)|\le\frac{15}{2}m\delta.
\tag{11}
\]

For the inverse powers,

\[
|S_4(x^{-m})|
\le\frac{15}{2}m\delta\,e^{3m\delta}.
\tag{12}
\]

Each nonquartet particle contributes at most one to \(|P_m^+|\). For \(P_m^-\), the largest center height is \(11/4\), and the largest internal string height is three. Thus (11)–(12) give

\[
\boxed{
|P_m^+|\le R+cNm\delta,\qquad
|P_m^-|\le e^{am\delta}(R+cNm\delta)
\quad(4\nmid m).}
\tag{13}
\]

The estimates are valid for every \(m\), without requiring \(m\delta\) small. Their deliberately enlarged large-\(m\) side is summed against the physical geometric source.

If \(4\mid m\), retain instead the small scalar factor in the source:

\[
|1-x^m|\le\frac54m\delta,\qquad
|P_m^+|\le N,\qquad
|P_m^-|\le Ne^{am\delta}.
\tag{14}
\]

This keeps the full resonant bath. No resonant source mode is set to zero.

## Uniform complete-mode estimate

For \(\delta\le1/100\), put \(T=t e^{a\delta}\). Then \(T\le4/15\). For example,
\(e^{23/400}\le(1-23/400)^{-1}<16/15\).
Consequently

\[
S_0:=\sum_{m\ge1}|h_m|e^{am\delta}
\le8\frac{T}{1-T}\le\frac{32}{11},
\]
\[
S_1:=\sum_{m\ge1}m|h_m|e^{am\delta}
\le8\frac{T}{(1-T)^2}\le\frac{480}{121}.
\tag{15}
\]

Also

\[
\sum_m\frac{|h_m|e^{am\delta}}m
\le A+a\delta S_0.
\tag{16}
\]

For nonresonant modes use \(|g_m|\le2|h_m|\) and (13). For resonant modes use (14). Together they give

\[
\begin{aligned}
\sum_m\frac{|g_m|\,|P_m^+P_m^-|}{m}
\le{}&
2AR^2
+(2aR^2+4cRN+\tfrac54N^2)\delta S_0\\
&+2c^2N^2\delta^2S_1.
\end{aligned}
\tag{17}
\]

In this upper bound, extending each positive mode sum to all \(m\) is harmless. Since \(R\le N\), (15) gives

\[
(2a+4c+\tfrac54)S_0\le\frac{648}{11},
\qquad
2c^2S_1\le\frac{3375}{121}.
\]

For \(\delta\le1/100\), their total in units of \(\delta N^2\) is less than \(60\). Equations (8), (9), and (17) prove the finite-rank source theorem

\[
\boxed{
|\mathcal A_\chi(P^+,P^-)|
\le
\exp\left[\frac{16}{3}R^2+60\delta N^2\right].}
\tag{18}
\]

It is uniform in all center phases, every allowed center height, every string configuration in (3), all four external phases in (2), and every bounded original radial mask. In particular, it does not estimate the source by a full \(N^2\) multiple of \(\sum|h_m|/m\).

Replacing the central root \(i\) by \(-i\) gives the same four-term cancellation and leaves every absolute estimate unchanged. This applies to any bounded original radial mask and does not require that mask to transform covariantly under complex conjugation.

## Scalar determinant and normalization

The mixed Cauchy row kernel is

\[
K_{ab}(z)=
\frac1{1-x^{L_a}z_a/z_b}.
\tag{19}
\]

Every radial exponent

\[
e_{ab}=L_a+\mathfrak h_a-\mathfrak h_b
\]

lies between \(-7/4\) and \(27/4\) and has \(|e_{ab}|\ge1/4\). Hence, for \(\delta\le1/100\),

\[
|K_{ab}|\le\frac8\delta.
\]

If there are \(s\le N\) centers, Hadamard's inequality gives

\[
\boxed{
|\det K|\le
\left(\frac{8\sqrt s}{\delta}\right)^s
\le
\left(\frac{8\sqrt N}{\delta}\right)^N.}
\tag{20}
\]

The gap is radial and does not assume any separation of center angles. It also bounds the confluent center configurations.

Retain the original single \(SU(N)\) factor and scalar prefactor:

\[
(1-x)e^{-G}x^{-E_N},
\qquad E_N=N(N-1)/2.
\tag{21}
\]

Their modulus is at most
\(2e^{16/3}e^{\delta E_N}\).
No separate singlet subtraction is assigned to any fused center group.

Thus a current of the specified form

\[
\mathcal J_{\mathfrak c,N}[\chi]
=
c_{\mathfrak c,N}(X)
(1-x)e^{-G}x^{-E_N}
\int
\det K^{\mathfrak c}\,
\mathcal A_\chi(P_{\mathfrak c}^+,P_{\mathfrak c}^-)
\prod_a\frac{dz_a}{2\pi iz_a}
\tag{22}
\]

obeys the complete estimate

\[
\boxed{
|\mathcal J_{\mathfrak c,N}[\chi]|
\le
|c_{\mathfrak c,N}|\,
2e^{16/3}
\left(\frac{8\sqrt N}{\delta}\right)^N
\exp\left[
\frac{16}{3}R_{\mathfrak c}^2
+\frac{121}{2}\delta N^2
\right].}
\tag{23}
\]

The normalized center measures have mass one. The coefficient \(c_{\mathfrak c,N}\) includes the determinant orientation, matching multiplicity, and original Weyl normalization. The estimate makes no positivity assumption about it.

## Complete families and the original matching current

Let \(\mathfrak S_N\) be any finite family of currents (22) whose total coefficient variation satisfies

\[
\sum_{\mathfrak c\in\mathfrak S_N}
\sup_X|c_{\mathfrak c,N}(X)|
\le e^{O(N\log(N+1))}.
\tag{24}
\]

Take \(\delta_N=1/\log(N+e)\), and suppose
\(R_{\mathfrak c}\le\rho N+o(N)\) uniformly in the selected family. Summing (23) after the complete source has been integrated proves

\[
\boxed{
\limsup_NN^{-2}\log
\left(1+
\sup_X\left|
\sum_{\mathfrak c\in\mathfrak S_N}
\mathcal J_{\mathfrak c,N}[\chi]\right|
\right)
\le\frac{16}{3}\rho^2.}
\tag{25}
\]

There is no rank divisibility assumption. All strings have bounded length, and every integer rank is allowed.

The separate matching-hierarchy proof, recorded in [quarter-contact-defect.md](quarter-contact-defect.md), verifies the occurrence of (22) in the original current: a contraction at \(z_b=x^{L_a}z_a\) removes one row and column, joins the two source strings, and has unit logarithmic residue with the determinant sign. Its four matching expansions produce precisely the heights in (3), lengths at most four, and the normalization (21). There is no extra radial power. The grouped current has at most \((N+1)^4\) terms and total coefficient variation at most \((N+1)^4N^{8N}\), so (24) holds.

That incidence statement is not inferred from the source bound. Conversely, once the current formula and (24) are supplied, (18)–(25) evaluate the complete source for every term, including the deformed bulk terms of that form. No unidentified same-rank index appears on the right side.

For the complete grouped family with \(R\le N/18\),

\[
\boxed{
\text{raw upper pressure}\le
\frac{16}{3\cdot18^2}
=\frac4{243}
<\frac{12}{625}.}
\tag{26}
\]

This includes the original Gaussian annulus, any smaller radial sector, or the full source mask \(\chi=1\). It does not estimate the complementary currents with \(R>N/18\).

## Original coefficient and full Gaussian transfer

Let \(\mathcal J_N^{\le}(X)\) be the complete selected sum in (26). Integrate it on the original four-variable Cauchy torus, with the scalar phase restricted to the quarter-root arc in (2), and denote the resulting coefficient array by \(j_N^{\le}(a)\). The exact current is the one supplied by the matching hierarchy; the source estimate alone does not change its incidence.

Put \(\beta=-\log t\). Uniformity of (26) gives, for every \(a\in\mathbb Z^4\),

\[
|j_N^{\le}(a)|
\le
\exp\left[
N^2\left(\frac4{243}+o(1)\right)
+\delta_Na_1+\beta(a_2+a_3+a_4)
\right].
\tag{27}
\]

The error is uniform in the charge. The bounded radial mask and the external arc need not define a holomorphic function; their original Fourier integrals remain exact pieces of the full Cauchy extraction. No support assumption is used.

For the complete four-charge Gaussian norm at fixed \(\kappa>0\),

\[
\|j_N^{\le}\|_{\kappa,\alpha}^2
=\sum_{a\in\mathbb Z^4}|j_N^{\le}(a)|^2
e^{-2\kappa|a-N^2\alpha|^2/N^2},
\]

square completion in (27) gives

\[
\boxed{
\limsup_NN^{-2}\log
\|j_N^{\le}\|_{\kappa,\alpha}
\le
\frac4{243}
+\beta(\alpha_2+\alpha_3+\alpha_4)
+\frac{3\beta^2}{4\kappa}.}
\tag{28}
\]

The scalar terms \(\delta_N\alpha_1+\delta_N^2/(4\kappa)\) vanish. The shifted Gaussian lattice factor is polynomial in \(N\), so every charge tail, including negative charges introduced by restrictions, is covered.

At \(t=1/4\) and

\[
\alpha_\star=
\left(1,\frac{544}{3375},\frac{544}{3375},0\right),
\qquad
S_\star=\frac{8\pi\sqrt2}{75},
\]

the saved gravitational certificate gives

\[
S_\star-\frac{1088}{3375}\log4>\frac{27}{1000}.
\]

Hence the selected family's original local error has gap

\[
\boxed{
S_\star-
\left(\frac{1088}{3375}\log4+\frac4{243}\right)
>\frac{2561}{243000}>0.}
\tag{29}
\]

Using \(\log^2 4<2\), the complete Gaussian gap is greater than \(2561/243000-3/512>1/250\) for every \(\kappa\ge256\). Thus this entire selected family can be removed within the previous raw allowance \(12/625\), without weakening that allowance's already recorded local or Gaussian gap.

The original hard unitary gauge-moment mask is not transported through the contact hierarchy by this argument. Its previously bounded original-cycle contribution must remain a separate error unless a further insertion theorem is supplied. The radial Gaussian masks in (6), in contrast, are exactly the masks retained by the current formula.

## Remaining contribution

The complete short-string family with at most \(N/18\) nonquartet particles is now bounded with an evaluated source cost and full original coefficient tails. This enlarges the previously evaluated all-quartet matching component.

The complementary deformed bulk and contact sum with \(R>N/18\) remains a signed problem. Equation (25) gives a bound for it only at the correspondingly larger defect fraction; it does not make that bound small enough for the gravitational test. No full unstable-family pressure, enlarged equality region, or counterexample follows from the selected-family estimate.
