# Joint order-three separation and complete packet class

Date: 2026-10-28. Fourteenth analytic batch. Status: a new exact joint spectral theorem and an enlarged complete-current class, awaiting independent review. The exploration entry and fourteenth coordination were read in full. No numerical scan or unchanged-proof review was used.

Distinct order-three character pairs cannot have simultaneous regular moving zeros. On a compact quotient family their complete eigenvalues satisfy a joint polynomial lower bound. Consequently the actual soft set can contain at most one order-three inverse pair. This handles the entire class in which every retained soft character has order three by one complete physical packet; it does not multiply one-pair estimates or discard another soft equation.

The result does not control a mixed soft set containing a higher-order character. The selected isolated standard determinants are already controlled by the earlier regulator theorem; the purpose here is to constrain actual coupled branch geometry and preserve the complete local packet and its physical source.

## Statement

Let $H$ be a standard subgroup of order $N$ with reduced quotient shape in a fixed compact set $K$. Suppose $\chi,\psi$ are order-three characters with $\psi\notin\{\chi,\chi^{-1}\}$. Their common kernel has order $N/9$. Write

\[
E=E_\tau/(\ker\chi\cap\ker\psi)
=\mathbb C/\omega(\mathbb Z+\sigma\mathbb Z),
\qquad \beta=\alpha/\omega.
\tag{1}
\]

The image of $H$ is exactly $E[3]$. The normalized intermediate shape belongs to a compact family depending only on $K$, and $|\omega|\asymp_K N^{-1/2}$.

For every regular flavour point,

\[
\boxed{
\max\{|\Lambda_\chi|,|\Lambda_\psi|\}
\ge c_K\sqrt N\,
\operatorname{dist}_{E}(\beta,E[2])^3.}
\tag{2}
\]

Here $E$ in the distance means the normalized torus with periods $1,\sigma$. At a flavour pole the relevant meromorphic eigenvalue is not evaluated; all physical regulators used below stay away from those poles.

In particular, if the flavour has torsion order dividing $T$ and a prime component excluding $E[2]$, then

\[
\boxed{
\max\{|\Lambda_\chi|,|\Lambda_\psi|\}
\ge c_K\sqrt N\,T^{-3}.}
\tag{3}
\]

The same conclusion holds for any sufficiently small subsequent real flavour perturbation that preserves $\operatorname{dist}(\beta,E[2])\ge c_K/T$. This includes the common tiny phase selected after the rational centre in the regulator theorem.

The intrinsic hard/soft threshold is exponentially smaller than the right side of (3). Thus at most one inverse pair of order-three characters can belong to the actual soft set. If that set contains only order-three characters, it is empty or is precisely one inverse pair.

## Exact nine-point spectrum

Work first on a normalized nonsingular elliptic curve

\[
Y^2=P(X)=4X^3-g_2X-g_3,
\qquad \Delta=g_2^3-27g_3^2\ne0,
\]

with $H=E[3]$. Let $K=\{0,t,-t\}$ be a line in $E[3]$, the kernel of an order-three character. Use the additive logarithmic kernel

\[
\mathcal K_\beta(h)=\partial_h\log R_\beta(h),
\qquad
\lambda_K=\sum_{h\in H}(1-\chi(h)^{-1})\mathcal K_\beta(h).
\tag{4}
\]

This convention omits the fixed $1/(2\pi i)$ in the parent eigenvalue. The original physical normalization is restored below.

The kernel is even. For a pair $h,-h$ outside $K$, the character weights sum to three. Therefore

\[
\lambda_K=\frac32\left(
\sum_{h\in H}\mathcal K_\beta(h)
-\sum_{h\in K}\mathcal K_\beta(h)\right).
\]

For a finite subgroup $G$, the exact theta norm and zeta duplication identity give

\[
\sum_{h\in G}\mathcal K_\beta(h)
=D_G(\beta),\qquad
D_G=\partial_\beta\log\wp'_{E/G}(\beta).
\]

All quotient Weierstrass functions here retain the original differential. Hence

\[
\boxed{\lambda_K=\frac32(D_H-D_K).}
\tag{5}
\]

This is the full spectrum, including every group element and period carry.

## Cyclic quotient formula

Put

\[
e=\wp(t),\qquad M_e=6e^2-g_2/2,
\qquad P_e=P(e).
\]

The nonzero three-torsion condition is

\[
e^4-\frac{g_2}{2}e^2-g_3e-\frac{g_2^2}{48}=0,
\qquad M_e^2=12eP_e.
\tag{6}
\]

The normalized degree-three quotient has the exact coordinate

\[
\boxed{\phi_e(X)=X+\frac{M_e}{X-e}+\frac{P_e}{(X-e)^2}.}
\tag{7}
\]

One may derive (7) directly by summing
$\wp(u)+\wp(u+t)+\wp(u-t)-2\wp(t)$ and using the elliptic addition formula. The standard algebraic addition law is recalled in [Vélu's original seminar account](https://www.numdam.org/item/STNB_1970-1971____A20_0.pdf); the specialization and every normalization used here are derived explicitly in (6)–(9).

The image curve has

\[
g_{2,e}=120e^2-9g_2,
\qquad g_{3,e}=280e^3-42g_2e-27g_3.
\tag{8}
\]

These follow by comparing the Laurent coefficients of (7). The remaining order-three kernel $H/K$ has coordinate $e'=-3e$. Indeed, if $f\ne e$ is any other root of the polynomial in (6), then

\[
(\phi_e(f)+3e)(f-e)^2=0.
\tag{9}
\]

The dual cyclic quotient $\psi_e:E/K\to E/H$ therefore has the same formula (7), with the parameters (8) and kernel coordinate $e'=-3e$.

Since the full quotient coordinate is $\phi_H=\psi_e\circ\phi_e$, differentiating its logarithmic derivative gives

\[
\boxed{\lambda_K
=\frac32Y_K\frac{\psi_e''(X_K)}{\psi_e'(X_K)},
\qquad X_K=\phi_e(X),\quad Y_K=\phi_e'(X)Y.}
\tag{10}
\]

For a cyclic three-isogeny with kernel coordinate $e'$, its second derivative is

\[
\psi''(X)=\frac{2M_{e'}(X-e')+6P(e')}{(X-e')^4}.
\]

When $e\ne0$, the additional moving zero in (10) is consequently

\[
X_K=-\frac{7e}{2}+\frac{3g_2}{8e}.
\tag{11}
\]

The coefficient $M_{e'}=\tfrac32(3g_2-4e^2)$ cannot vanish on a nonsingular curve with $e\ne0$: equations (6) and $3g_2=4e^2$ would give $g_3=8e^3/27$ and $\Delta=0$.

Clearing the denominator in (11) gives the cubic moving-zero polynomial

\[
\boxed{
F_e(X)=8eX^3+(12e^2-3g_2)X^2+2eg_2X
+12e^4-7e^2g_2-8eg_3.}
\tag{12}
\]

More precisely, $F_e=8e(X-e)^2[\phi_e(X)+7e/2-3g_2/(8e)]$. At a regular eigenvalue zero that is not forced by $Y_K=0$ or the quotient origin, (12) must vanish.

## Pairwise elimination

Let $e,f$ be distinct nonzero kernel coordinates. A homothety sets $e=1$, $f=r$, $g_2=w$. Subtracting their equations (6) gives

\[
g_3=(1+r)(1+r^2-w/2),
\]
\[
\boxed{A(r,w):=w^2-24rw+48r(1+r+r^2)=0.}
\tag{13}
\]

Let $R(r,w)=\operatorname{Res}_X(F_1,F_r)$ after this substitution. The exact elimination identity is

\[
\boxed{
\operatorname{Res}_w(R,A)
=2^{26}3^3r^3(r-1)^{12}(r+3)^6(3r+1)^6.}
\tag{14}
\]

The [exact certificate](joint-order-three-certificate.py) verifies this polynomial identity using rational arithmetic only. Reducing $R$ modulo the monic quadratic $A$ before the last resultant does not alter it.

The cases $r=0$ and $r=1$ are excluded by the present assumptions. At the two remaining possibilities,

\[
\begin{array}{c|c|c}
r&A(r,w)&\gcd_w(R,A)\\\hline
-3&(w-12)(w+84)&w-12\\
-1/3&(3w-4)(3w+28)/9&w-4/3
\end{array}
\tag{15}
\]

the common factor forces a singular elliptic curve. Indeed $\Delta$ is divisible by $w-12$ in the first case and by $3w-4$ in the second. The other, nonsingular quadratic branch has no common moving zero. Therefore

\[
\boxed{F_e\text{ and }F_f\text{ have no common root when }
e f(e-f)\Delta\ne0.}
\tag{16}
\]

There is no exceptional nonsingular or CM modulus in (16).

### The zero-coordinate case

If one kernel coordinate is zero, (6) forces $g_2=0$, while $g_3\ne0$. Its quotient has $g_{2,e}=0$, $g_{3,e}=-27g_3$, and the dual kernel coordinate is also zero. Here the second derivative of the dual isogeny has no finite zero. Explicitly, with $X_K=\phi_0(X)$,

\[
\lambda_K=
\frac{243g_3Y_K}{X_K(X_K^3-54g_3)}.
\tag{17}
\]

Its zeros are only the forced quotient half-periods and the quotient origin, the latter with order five. Thus this exceptional coordinate contributes no additional moving-zero intersection. All other kernel coordinates are nonzero and distinct, so (16) applies to their pairs.

## Complete common-zero and pole classification

The forced zero set of $\lambda_K$ is contained in $[2]^{-1}K$: quotient half-periods and the quotient origin. For distinct lines $K,L$,

\[
[2]^{-1}K\cap[2]^{-1}L=E[2].
\tag{18}
\]

A forced zero for one line outside $E[2]$ is a pole for the other line, not a second zero. This follows directly from the full flavour residues. In the additive normalization of (4), the actual pole residues are

\[
\operatorname{Res}_{\beta=h}\lambda_K=-9/2
\quad(h\in H\setminus K),
\]
\[
\operatorname{Res}_{\beta=p}\lambda_K=3/2
\quad(p\notin H,\ 2p\in H\setminus K).
\tag{19}
\]

They are fixed nonzero numbers, including every coincident term of the theta sum. The possible pole set is $E[6]$, and all actual poles are simple.

If a common regular zero outside $E[2]$ existed, neither eigenvalue could vanish by its forced factor, because of (19). Both would therefore have to satisfy their moving polynomials. Equations (16)–(17) rule that out. Thus

\[
\boxed{
Z(\lambda_K)\cap Z(\lambda_L)=E[2]
\quad\text{for every distinct pair of kernel lines}.}
\tag{20}
\]

The equation refers to regular zero loci; a point where either eigenvalue has a pole is not included.

## Uniform joint lower bound

The algebraic separation also controls vanishing order at the remaining common zeros. At the origin, Laurent expansion of (5) gives

\[
\boxed{\lambda_K(\beta)
=9(4e^2-3g_2)\beta^3+O(\beta^5).}
\tag{21}
\]

Its cubic coefficient can vanish on a nonsingular curve only when $e=g_2=0$. There is at most one such kernel line. Hence two distinct lines never have simultaneous vanishing of the cubic coefficient.

At a nonzero half-period $\kappa\in E[2]$, the isogenies are unramified and map $\kappa$ to a nonzero half-period. The linear coefficient of (10) vanishes exactly when the moving factor (11) vanishes there. Equation (16) excludes that for two lines simultaneously; in the exceptional case (17), the linear coefficient is nonzero. Thus at least one member of each pair has a nonzero linear term at each nonzero half-period.

Now let the normalized curve vary in a compact family. Its fixed-order torsion points remain uniformly separated. The finite level-three cover that remembers an ordered pair of kernel lines is also compact. The joint cubic coefficient in (21), and the joint linear coefficients at the three nonzero half-periods, therefore have positive uniform lower bounds. Their Taylor remainders are uniform because the nearest actual poles stay a fixed distance away.

Away from small half-period disks, (20) gives a positive lower bound by compactness. Near any other point of $E[6]$, at least one member of the pair has the nonzero pole residue (19), which supplies a positive lower bound there as well. Combining these regions proves the normalized estimate

\[
\boxed{
\max\{|\lambda_K(\beta)|,|\lambda_L(\beta)|\}
\ge c_K\operatorname{dist}(\beta,E[2])^3.}
\tag{22}
\]

The exponent three is uniform in the modulus and the ordered line pair. This is stronger than qualitative disjointness of the moving zeros.

## Return to every rank

For independent order-three characters of a general standard subgroup, pass to (1). The exact subgroup norm retains every original term and gives

\[
\Lambda_\chi=\frac{\lambda_K(\beta)}{2\pi i\omega},
\qquad
\Lambda_\psi=\frac{\lambda_L(\beta)}{2\pi i\omega}.
\tag{23}
\]

The quotient $E$ is a degree-nine cover of $E_\tau/H$. A fixed-degree cover of a compact family has compact reduced shape, and its differential scale is comparable to $N^{-1/2}$. Thus (22) proves (2).

If the flavour has order dividing $T$ with a surviving prime part greater than three, its distance from $E[2]$ is at least $c_K/T$. This proves (3). At the final selected regulator, the additional physical flavour shift is exponentially smaller than $1/(T\sqrt N)$, so this same clearance persists after normalization by $\omega$.

Consequently two independent order-three inverse pairs cannot both lie below the intrinsic soft threshold $c_K\sqrt N\exp[-C_K\{T^2+T\log(NT+e)\}]$ at sufficiently large rank. The conclusion keeps all four possible inverse pairs of the nine-point quotient; none was dropped in deriving the joint lower bound.

## Complete exponent-three current class

Let $\mathcal C_N^{(3)}$ be the nonbasic compact standard labels whose entire intrinsic soft set consists of characters of order three. The joint theorem proves that each such set is empty or one inverse pair. This is a theorem about the actual coupled spectrum, not an assumption that separate one-pair contours can be multiplied.

For an empty soft set, retain the complete isolated standard residue. For a remaining inverse pair, use the single complete physical packet from [the order-three parity theorem](coupled-order-three-parity.md). That theorem keeps every other mode in the actual hard density, retains the complete gamma source, uses the explicit carry correction

\[
\mathcal Z_{\rm can}
=\mathcal Z\exp\!\left[-\frac12\sum_h\ell_h\log A_h\right],
\]

and restores the original source by its common target-fiber factor. Its transported three-root group includes the limiting branch pieces and target caps. No packet is formed for a discarded character pair.

Let $\mathcal P_H$ denote the resulting complete packet. With

\[
E_N=C_K\{T^2+T\log(NT+e)\},\qquad
\rho_h=c_KT^{-2}N^{-3/2}e^{-E_N},
\qquad r=c_K\min(T^{-70},T^{-6}\rho_h),
\]

the complete bound is

\[
|\mathcal P_H|
\le C_K\max(1,N^{-1}T^{24}r^{-4})
|\mathcal Z_H|e^{C_KNE_N}.
\tag{24}
\]

For polylogarithmic $T$, every factor beyond $|\mathcal Z_H|$ has zero quadratic pressure. The inherited all-label numerator theorem therefore gives the actual grouped-packet statement

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\left(1+\sum_{H\in\mathcal C_N^{(3)}}|\mathcal P_H|\right)=0.}
\tag{25}
\]

Every integer rank is retained. The current at each label is the complete single packet selected by the existing two-regime construction, with all its hard equations, source factors, and transported branch pieces present.

This result removes the proposed simultaneous-order-three soft mechanism on compact quotient geometry. It does not handle a soft character of order six or higher, does not assign a global original-cycle weight to (25), and does not discard the rest of a continuous component or a proper-face current. The mixed-order coupled problem remains open here.
