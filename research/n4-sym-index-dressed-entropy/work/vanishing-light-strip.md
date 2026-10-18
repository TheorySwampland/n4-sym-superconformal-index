# Compact light core with a vanishing strip

Date: 2026-10-18. The finite triangular factorization in [squashed-geronimus.md](squashed-geronimus.md) remains useful when a first-flavor pole approaches the physical contour. With the period margins fixed, its pole-cleared symbol has a fixed analytic neighborhood. Only the finitely many boundary rows retain the singular unshifted weight. Applying the same identity at high FI gives a bound with an additional cost $Cff_0\log(C/\eta)$, where $f_0\le f$ counts the flavors whose lower strip can vanish. In particular the additional cost is at most $Cf^2\log(C/\eta)$.

This estimate does not establish the scalar onset at fixed temperature. Its constants are uniform as $\eta\downarrow0$, but its displayed logarithmic loss is not uniformly negligible when the number of light flavors is a fixed positive fraction of rank. The actual two-flavor pinch in [light-pinch-obstruction.md](light-pinch-obstruction.md) also rules out a generally $\eta$-independent conditional bound.

## Parameter

Retain the notation of squashed-geronimus.md. Thus $\zeta=e^{-i\theta}$, $\theta\in\Theta\Subset(0,\pi/2)$, the actual segment is $\mathcal S=\zeta[-R_-,R_+]$, and

$$
\nu M\le n\le2M,\qquad n\ge2,\qquad
\mu_e=m_e^0-\varepsilon_e\zeta a_e,
\quad \varepsilon_e\in\{1,-1\},\quad a_e\in\mathbb R.
\tag{1}
$$

The periods range over a fixed sufficiently small complex neighborhood of $b=1$. For $\ell_\theta(u)=\operatorname{Im}(e^{i\theta}u)$, assume fixed positive constants $c_{\rm per},c_{\rm up},c_{\rm reg}$ such that

$$
\ell_\theta(ib),\ell_\theta(i/b)\ge c_{\rm per},
\qquad
2\ell_\theta(\omega)-\ell_\theta(m_e^0)\ge c_{\rm up},
\qquad \omega=\frac i2(b+b^{-1}).
\tag{2}
$$

All $m_e^0$ range over a fixed compact set. A specified set of $f_0$ flavors satisfies

$$
\ell_\theta(m_e^0)\ge\eta,
\qquad 0<\eta\le\eta_*\le1,
\tag{3}
$$

and every remaining flavor satisfies $\ell_\theta(m_e^0)\ge c_{\rm reg}$. No separation between tangential mass displacements or between different flavor poles is assumed. There are $f$ flavors in total, with $p$ positive and $r$ negative signs.

Let $F,G$ be the weighted source norms in squashed-geronimus.md, equation (5), and put $X=F+G$. The source has zero constant term. The fixed annular width reserves, endpoint ratio, and large compact radii satisfy that note's hypotheses. The lower margin in (3) is the only parameter allowed to vanish.

Choose a fixed contour height $h_c>0$ first. Choose the high-FI threshold $\lambda$ large enough, then the local saddle radius $r_0$ and pole-clearing degree $L_0$ large enough, and finally the flavor fraction small enough that

$$
f\le\kappa M,
\qquad
\kappa\le\frac{\nu}{4L_0},
\qquad
d=L_0f\le\frac n4.
\tag{4}
$$

The endpoint radius and analytic source width must contain the fixed height $h_c$ as well as the low-FI saddle domain. All these choices are independent of $\eta$, rank, and the real displacements $a_e$. The case $f=0$ is treated by the original pure compact theorem and needs no parameter $\eta$.

## Uniform pole clearing

Set

$$
\Psi_b(y)=e^{\pi i(b^2+b^{-2})/24}
e^{\pi i(y-\omega)^2/2}\Gamma_h(y;ib,i/b),
\qquad
W(x)=\prod_{e=1}^f\Psi_b(\mu_e+\varepsilon_ex).
\tag{5}
$$

Use the same polynomials as in squashed-geronimus.md:

$$
\begin{aligned}
P_+(z)&=\prod_{\varepsilon_e=1}\prod_{j=0}^{L_0-1}
\left(1-e^{2\pi b\mu_e+2\pi ijb^2}z\right),\\
P_-(z^{-1})&=\prod_{\varepsilon_e=-1}\prod_{j=0}^{L_0-1}
\left(1-e^{2\pi b\mu_e+2\pi ijb^2}z^{-1}\right),\\
H(x)&=P_+(e^{2\pi bx})P_-(e^{-2\pi bx})W(x).
\end{aligned}
\tag{6}
$$

The required $L_0$ stays fixed. Indeed, the normal component of every period step is bounded below by $c_{\rm per}$, whereas the normal component of $m_e^0$ stays nonnegative. A pole meeting the fixed enlarged saddle box therefore has a uniformly bounded total lattice level. Equivalently, the exact gamma shift identity rewrites each cleared gamma as a scalar exponential times $\Gamma_h(y+iL_0b;ib,i/b)$. Taking $L_0c_{\rm per}$ larger than the normal extent of the box and $h_c$ moves all its poles away from both the box and the full rectangles $x=\zeta(u+it)$, $|t|\le h_c$. The tangential displacement $a_e$ does not enter this normal estimate.

Consequently the bounds for the cleared symbol and the polynomial coefficient norms are uniform in $\eta$. There is

$$
B=C\sum_e(1+a_e^2)
\tag{7}
$$

such that $|H|\le e^B$ on the enlarged saddle box and

$$
|H(\zeta(u+it))|
\le \exp\left[B+Cf u^2+Cd|u|\right],
\qquad |t|\le h_c.
\tag{8}
$$

As throughout the compact theorem, increasing the fixed constant in $B$ absorbs the polynomial coefficient norms and fixed rectangle heights. The gamma asymptotics needed for (8) are exactly those used in squashed-geronimus.md after the finite shift; no asymptotic with a shrinking pole margin is used.

The unshifted weight is needed only on the original real parameter line. The pole at zero of $\Gamma_h(y;ib,i/b)$ is simple, uniformly through $b=1$, and $y\Gamma_h(y;ib,i/b)$ is bounded on a fixed neighborhood of zero. All other poles have a fixed negative normal separation. Combining this local fact with the same sectorial estimate gives

$$
|W(\zeta u)|
\le \left(\frac C\eta\right)^{f_0}
\exp\left[B+Cf u^2\right].
\tag{9}
$$

The constant in (9) is independent of tangential collisions. Only the $f_0$ approaching first poles incur the displayed factor. No deformation of $W$ will be used below.

## Exact row identity

Let $\mathsf X(L)$ be the actual moment matrix of the unshifted weight $W e^{g+k}$ and $\mathsf Y(L)$ the same matrix with $W$ replaced by $H$. The exact identity in squashed-geronimus.md, equation (15), is valid for every complex $L$:

$$
T_-T_+\mathsf X(L)=\mathsf Y(L)+\mathsf E(L),
\qquad
\det\mathsf X(L)=\det(\mathsf Y(L)+\mathsf E(L)).
\tag{10}
$$

The matrices $T_\pm$ are triangular with diagonal one. The correction $\mathsf E$ has support in at most $d=L_0f$ rows: the first $L_0p$ and last $L_0r$ rows. This statement does not require an inverse moment matrix or distinct polynomial roots.

For physical FI $L=\zeta^{-1}\ell$, $\ell\in\mathbb R$, its factor on the original contour has modulus one. Equation (9), the Gaussian, the extended row-index range in (10), and $f/M$ small give

$$
\|\mathsf E_{j\bullet}(\zeta^{-1}\ell)\|_2
\le \left(\frac C\eta\right)^{f_0}
e^{B+CM+X}
\quad\text{for every nonzero correction row},
\tag{11}
$$

uniformly in $\ell$. The moment integral contributes $M^{-1/2}$, which cancels the $\sqrt n$ in its row norm. Polynomial coefficient sums are included in the common $B$. Any fixed remaining rank factors can instead be absorbed in $e^{CM}$.

The important count is now exact: the singular factor in (11) can be selected at most $d$ times in a determinant. Its total cost is at most

$$
d f_0\log(C/\eta)=L_0ff_0\log(C/\eta).
\tag{12}
$$

## Low FI

For $|\ell|\le\lambda M$, all analytic-symbol and periodic-source estimates of squashed-geronimus.md apply to $H$ with constants independent of $\eta$. The only change in its boundary determinant expansion is the factor from (11). Stripping the low-FI Gaussian and diagonal factors costs $e^{CM}$ per correction row, as before, and does not change (12).

Writing $q=|n-M|$ and $\delta_b=|\operatorname{Im}b^2|+|\operatorname{Im}b^{-2}|$, the product-contour estimate becomes

$$
\begin{aligned}
\frac{|U_{n,M,\mathcal S}^{\zeta^{-1}\ell}[W e^{\sum(g+k)}]|}
{|Z_{U,M,b}^{\infty}|}
\le{}&
e^{-\pi(n/M)\sin(2\theta)\ell^2/4}\\
&\times\exp\left[
nB+CMd+C\delta_bMq+Cq
+C(1+F^2+G^2)+CdX
+df_0\log(C/\eta)
\right].
\end{aligned}
\tag{13}
$$

The affine trace formula remains

$$
J_{n,M,\mathcal S}^T
=\frac{\sqrt n}{2\zeta}\int_{\mathbb R}
e^{\pi i\zeta^{-1}\ell T}
U_{n,M,\mathcal S}^{\zeta^{-1}\ell}\,d\ell.
\tag{14}
$$

For $T\in\zeta\mathbb R$, its extra factor has modulus one. Normalization by $|Z_{SU,M,b}^{\infty}|=\sqrt M|Z_{U,M,b}^{\infty}|$ and integration of the Gaussian in (13) have bounded combined prefactor, independent of $M/n$. Thus no FI window-length factor or new $\eta$ loss occurs at low FI.

## High FI

Apply (10) directly, without stripping its low-FI factors. Only the cleared matrix $\mathsf Y$ is deformed. Shift its actual parameter interval by $-ih_c\operatorname{sgn}\ell$, retaining both endpoint curtains. Equation (8) and the source width give, for a common

$$
A=\exp[B+CM+X],
\qquad
a_\ell=e^{-\pi h_c|\ell|},
\qquad
b_\ell=e^{-cMR_{\min}^2}
\min\left(h_c,\frac1{\pi|\ell|}\right),
\tag{15}
$$

the row bound

$$
\|\mathsf Y_{j\bullet}(\zeta^{-1}\ell)\|_2
\le A(a_\ell+b_\ell).
\tag{16}
$$

The horizontal contour supplies $a_\ell$; the two finite curtains supply $b_\ell$. The endpoint Gaussian remains after absorbing the linear row exponents, since $R_{\min}$ is large. Factors such as $\sqrt n$ in the curtain row norm are included in $CM$. The contour is pole-free because it carries $H$. In particular a pole of $W$ approaching an endpoint creates no exception: $W$ is never moved and appears only in (11).

Set $s=n-d\ge3n/4$ and $\Lambda=\lambda M$. Since $s$ is an integer and $n\ge2$, one has $s\ge2$. Increase fixed constants so that $a_\ell+b_\ell\le1$ for $|\ell|\ge\Lambda$. Expand (10) in its at most $d$ correction rows and apply Hadamard's inequality to each selected-row term. Equations (11) and (16) give

$$
|\det\mathsf X(\zeta^{-1}\ell)|
\le 2^d A^n
\left(\frac C\eta\right)^{df_0}
(a_\ell+b_\ell)^s.
\tag{17}
$$

The common factor $e^B$ is charged on exactly $n$ rows, including every selected correction row. In particular neither $nB$ nor the source factor is repeated at each boundary choice.

The remaining FI integral is elementary. From $(a+b)^s\le2^{s-1}(a^s+b^s)$,

$$
\begin{aligned}
\int_{|\ell|\ge\Lambda}(a_\ell+b_\ell)^s\,d\ell
\le 2^s\left[
\frac{e^{-\pi h_cs\Lambda}}{\pi h_cs}
+e^{-cMsR_{\min}^2}
\frac{\pi^{-s}\Lambda^{1-s}}{s-1}
\right].
\end{aligned}
\tag{18}
$$

This includes the term with all remaining analytic rows on curtains. Its integrability uses $s\ge2$; no FI decay is required from a correction row. Both FI signs have exactly the same bound.

Normalization by the pure rank-$M$ determinant costs at most $e^{CM^2}\le e^{C_\nu Mn}$ in this direct estimate. Choose $\lambda$ and $R_{\min}$ large enough that the two losses in (18) dominate this cost, the $CMn$ in $A^n$, and all polynomial and subset factors. Reserve part of the resulting loss to complete

$$
nX-cMn\le C_\nu X^2-c'Mn.
\tag{19}
$$

The high-FI part of the normalized trace integral is therefore bounded by

$$
\exp\left[
nB+df_0\log(C/\eta)
+C(1+F^2+G^2)-c''Mn
\right].
\tag{20}
$$

The logarithmic loss is counted by $df_0$ and receives no additional factor from all $n$ rows. The quadratic source bound follows from the reserved high-FI loss, and the linear $CfX$ term remains the one already present in the low-FI estimate.

## Conditional theorem

Combining (13), (14), and (20), and absorbing $CMd$ into the original flavor allowance, gives

$$
\boxed{
\begin{aligned}
\log\left|
\frac{J_{n,M,\mathcal S}^T[W e^{\sum(g+k)}]}
{Z_{SU,M,b}^{\infty}}
\right|
\le{}&
CM\sum_e(1+a_e^2)
+C\delta_bMq+Cq\\
&+C(1+F^2+G^2)+CfX
+Cff_0\log(C/\eta).
\end{aligned}}
\tag{21}
$$

All constants in (21) are independent of $\eta$, rank, and tangential flavor separation under (1)–(4). The estimate covers both signs of the rank deficit and both signs of the light flavors. It keeps the actual compact contour and its original affine trace. No inverse cycle projection, reciprocal pole polynomial, completed infinite source, or individual-pole residue denominator occurs.

When $f_0=0$, the added logarithmic term vanishes and this is the original compact theorem with fixed mass margins. When $f=0$, $H=1$, $T_\pm=I$, and $\mathsf E=0$; the pure compact theorem applies directly. In particular $s=n\ge2$ in the high-FI calculation, and no expression involving a vanishing margin is needed.

An additional analytic numerator $V$, with the same fixed-domain bound $|V|\le e^{B_V}$ as in squashed-geronimus.md, adds only $nB_V$ to (21). The clearing polynomial and correction-row count are unchanged. This extension requires that bound on the whole fixed rectangle as well as on the saddle box and actual segment.

## Scope

The proof repairs the shrinking-height step in squashed-geronimus.md, equation (26), while preserving a cost proportional to the original flavor count. At the moment-matrix level, the finite row correction retains all residue information that would otherwise appear when the first poles are crossed. The fixed-height analytic rows supply the missing FI decay even if every correction row is estimated without oscillatory cancellation.

For a rank-dependent margin $\eta_N$, the new term is negligible at scale $N^2$ when $f_Nf_{0,N}\log(C/\eta_N)=o(N^2)$. It is therefore harmless for a fixed number of approaching flavors and polynomially small $\eta_N$. It is not uniformly harmless throughout a sparse cover allowing $f_N\asymp\kappa N$ with fixed $\kappa>0$: the bound then contains $C\kappa^2N^2\log(C/\eta_N)$. Shrinking the sparse fraction to absorb this term would require revisiting the diffuse-gap hierarchy, whose existing condition has the form $\beta\le c\kappa D^2$. At fixed positive $\beta$, that condition prevents simply sending $\kappa$ to zero. Thus (21) alone proves neither a fixed-temperature scalar-boundary pressure theorem nor a dressed coefficient plateau.

The derivation above is a new extension of the compact finite-matrix estimate and awaits independent review.
