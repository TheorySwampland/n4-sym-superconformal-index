# Quantitative anchor for the genus-two density

Date: 2026-10-28. Sixteenth analytic batch, starting from `5427491`. Status: a new scalar normalization estimate, a conditional bound for the complete leading density constant, and a quantified joint-soft complement, awaiting independent review. The exploration entry, sixteenth coordination, and report completion requirement were read in full. The target path was checked absent before writing. No parameter scan or unchanged certificate was run.

The new bound uses the complete normal product at a small regular node anchor. It does not estimate the $d$ primitive directions by $d$ separate tiny-gap inverses. Under an explicit separation condition, it proves that the normal coefficient is nonzero and

\[
\boxed{\left|C_Z/C_F\right|\le |\mathcal Z_H|e^{o(N^2)}}
\]

at the unchanged selected regulator. The proof also bounds an actual normal inverse on a regular node annulus. When the pair separation fails within the inherited hard threshold, all additional small modes are retained in a joint graph of dimension at most $T$, with a subquadratic hard density. A remaining radius regime is identified explicitly below; its nonstandard constant is not bounded by the standard linear estimate alone.

This concerns the leading quadratic density of the [closed divisor theorem](genus-two-density-divisor.md). The complete first-jet proper packet, its intersections and excess limits remain separate. No genus-two projector or exhaustion of the nonstandard proper trace is assumed.

## Fixed normalization and input

Keep the current selected physical flavour $\widetilde\alpha_N$ and every original source factor. Let

\[
L_H=\omega(\mathbb Z+\sigma\mathbb Z),\quad
Y=\operatorname{Im}\sigma,\quad
T=144Q,\quad
Y\le576Q\log(N+e),
\]
\[
\lambda_\psi=2\pi i\omega\Lambda_\psi(\widetilde\alpha_N),
\qquad
\mathscr D_H=\prod_{\psi\ne1}\Lambda_\psi.
\tag{1}
\]

The complete selected standard product satisfies $\log^+|\mathscr D_H|^{-1}=o(N^2)$ uniformly. Every individual inverse logarithm is at most $O(N(E_N+\log N))$, with $E_N=O(\log^7N)$. These are closed inputs, not new selections of the physical phase.

Fix an actual retained character $\chi$ of order $d>2$, put $K=\ker\chi$ and $M=N/d$, and keep all $N$ roots. Let $\mu=t_{H,\chi}\ne0$ be its already constructed cyclic smoothing parameter at the selected flavour. The raw parameter is $\rho=e^{\kappa\eta}\mu$.

Choose throughout

\[
\boxed{P=C\{Y+\log(NT+e)\},}
\tag{2}
\]

where a sufficiently large fixed $C$ absorbs the finitely many theta, coordinate, and pole-clearance constants below. Enlarging this constant does not change any physical parameter. In the transition regime, $NP=o(N^2)$.

Use the canonical additive base differential

\[
db=\frac{da}{2\pi ia}
\tag{3}
\]

on the primitive elliptic base. Its lattice has periods $1/d,\tau_{\rm eff}$. The centered adjugate is defined in the fixed original orthonormal $u$ frame by

\[
\operatorname{adj}D_uG=F_u\,
\frac{du}{db}\left(\frac{du}{db}\right)^{\mathsf T},
\qquad G_i=\log A_i.
\tag{4}
\]

The constant to be bounded is the actual $\mathcal Z/F_u=C_Z/C_F$ in this normalization. A different base scaling must carry its explicit quadratic-density factor.

## Scalar normalization without a normal inverse

The exact scalar equation, quartic eigenvalue factorization, and nonzero critical coefficient are inputs from [the genus-two completion](second-order-theta-unfolding.md). The following estimate supplies their quantitative normalization.

At the selected flavour, write the reduced distances

\[
\delta_2=\min\{1,\operatorname{dist}(2\beta,\mathbb Z+\sigma\mathbb Z)\},
\qquad
\delta_\eta=\min\{1,\operatorname{dist}(\eta,\mathbb Z+\sigma\mathbb Z)\}.
\]

The selected continuation input gives

\[
\delta_2\ge c/T,\qquad
\delta_\eta\ge c\sqrt{Y/N}.
\tag{5}
\]

The common gauge for an unreduced $\beta$ is removed exactly as in the selected continuation note; the remaining carry is a unit phase. All theta functions, their fixed-order derivatives, and the relevant nonzero exponential factors are then bounded above by $e^{CY}$ on fixed-radius enlargements. Reduced theta values satisfy the corresponding lower bound $e^{-CY}$ times distance to their zero.

First impose an exact scalar root $L_s=0$ at the same reduced $\beta$, treating the finite variable $r$ in the quartic factorization as independent. Put

\[
p=-\beta-\eta/2+e_s,
\qquad
A=\theta_s(\beta-\eta/2),\quad
B=\theta_s(\beta+\eta/2).
\]

At $L_s=0$, $A=\epsilon_s rB$. The two arguments differ by $\eta$, so they cannot both be close to the unique zero of $\theta_s$. Since $r^{\pm1}$ is bounded by $e^{CY}$,

\[
|A|,|B|\ge e^{-CY}\delta_\eta.
\tag{6}
\]

The full degree-two Wronskian has zero divisor $[p]+[p+\beta]$. Its theta product, normalized by $w_\beta(0)=\theta_1(\beta)\theta_1(\eta)$, gives

\[
\boxed{
|w_\beta(p-\beta)|
\ge e^{-CY}\delta_\eta\,
\operatorname{dist}(\beta,\Lambda)^2\delta_2,
\qquad \Lambda=\mathbb Z+\sigma\mathbb Z.}
\tag{7}
\]

Only upper bounds for the two normalization-denominator theta values are used in this lower bound. A small normalization denominator improves it. The half-period exponential in that theta product costs at most $e^{CY}$.

Evaluate the complete degree-six defect at $p$, as in the exact multiplicity match $\lambda=U_sf_{s,0}$. Its nonzero linear coefficient contains $M_s w_\beta(p-\beta)^2$, where $M_s=2A$, divided by theta factors with upper bound $e^{CY}$. Since $\operatorname{dist}(\beta,\Lambda)\ge\delta_2/2$, (6)–(7) prove the explicit lower anchor

\[
\boxed{|U_s|\ge e^{-CY}\delta_2^6\delta_\eta^3.}
\tag{8}
\]

The exact fourth-degree identity for $f_{s,1}$ similarly gives

\[
\boxed{|f_{s,1}|\ge e^{-CY}\delta_2\delta_\eta^3,}
\tag{9}
\]

and hence

\[
\boxed{
|\Gamma_{\rm raw}|=|U_sf_{s,1}|
\ge e^{-CY}\delta_2^7\delta_\eta^6
\ge e^{-P}.}
\tag{10}
\]

All upper bounds have the form $e^P$ as well. In particular no exponent proportional to $d$ appears in (8)–(10).

These bounds persist at the actual small selected factor. If $|f_{s,0}|\le e^{-8P}$, then (6) still holds with changed fixed constants, and replacing the physical $r$ by $r_s=\epsilon_s A/B$ changes it by at most $e^P|f_{s,0}|$. The finite theta formulas for $U_s$ and $f_{s,1}$ and their $r$ derivatives are bounded by $e^P$ using (5). Thus their lower bounds persist at the selected point. The already constructed scalar root obeys, by its derivative bounds and $\Phi_s=f_{s,0}+\rho f_{s,1}+O(\rho^3)$,

\[
\boxed{
e^{-P}|\lambda_\chi|\le|\mu|\le e^P|\lambda_\chi|,
\qquad
e^{-P}\le|\Gamma_{\rm eff}|\le e^P,
\quad \Gamma_{\rm eff}:=-\lambda_\chi/\mu.}
\tag{11}
\]

The factor $\rho=e^{\kappa\eta}\mu$ costs at most $e^{CY}$. The retained selected factors satisfy the required smallness because their exponent $E_H$ dominates $P$. Equation (11) is independent of every other normal eigenvalue. It also gives

\[
\log(1/|\mu|)=O(N(E_N+\log N)+P),
\tag{12}
\]

using the closed selected individual spectral bound.

## Uniform node chart with arbitrary character order

Use the complete cyclic node section

\[
Q(a,b;z)=\sum_{j\in\mathbb Z}
a^{j(j+1)/2}b^{j(j-1)/2}\widehat q_j(z),
\qquad ab=\mu
\tag{13}
\]

on the exact physical curve. The section itself is holomorphic for independent small $a,b$. It includes every original root and the common SU adjustment.

There is no hidden growing-$d$ norm in the cyclic coefficients. The explicit normalization gives

\[
\boxed{
|\widehat q_j(z)|e^{-\pi(\operatorname{Im}z)^2/Y}
=|\theta_1(z+j\eta)|
e^{-\pi(\operatorname{Im}(z+j\eta))^2/Y}.}
\tag{14}
\]

The right side is periodic in its elliptic argument. After reducing $j\eta$, the derivative carry is also bounded: $j\kappa-2\pi i n=2\pi i(ju_0-n)$ with bounded $ju_0-n$. Thus every fixed-order coefficient derivative has upper bound $e^{CY}$ independent of $j$ and $d$.

The local root implicit function at the standard divisor therefore produces a centered map

\[
S(a,b)\in\{z\in\mathbb C^N:\textstyle\sum_i z_i=0\},
\qquad S(0,0)=H/\omega,
\tag{15}
\]

on a bidisk of radius $e^{-P}$. Its fixed-order derivatives have norms at most $e^P$. Its two tangent vectors at zero are nonzero multiples of the complete character vectors $\chi,\chi^{-1}$, with scales between $e^{-P}$ and $e^P$. Their nonzero bilinear pairing will be denoted by $B_0$; it obeys $e^{-P}\le|B_0|\le e^P$ after enlarging $P$.

At this selected flavour, the exact family satisfies all logarithmic rows on $ab=\mu$. Hence there is an exact holomorphic vector quotient

\[
\boxed{G(S(a,b))=(ab-\mu)R(a,b).}
\tag{16}
\]

The quotient has norm and fixed-order derivative bounds $e^P$ on a smaller bidisk. To see uniformity in $\mu$, use its holomorphic divisibility and the distinguished boundary $|a|=|b|=r_0$, with $|\mu|\le r_0^2/2$. There $|ab-\mu|\ge r_0^2/2$, so the maximum principle bounds the quotient by $2\sup|G\circ S|/r_0^2$. No division by a power of $\mu$ is used.

Since $\mu\ne0$ and $G(S(0,0))=0$, $R(0,0)=0$. Differentiating at zero gives the exact linear term

\[
\boxed{DR(0)=\Gamma_{\rm eff}\,DS(0).}
\tag{17}
\]

Here the equality is in the two character input and output directions; all other output components have zero linear term. Equation (11) supplies its quantitative lower anchor.

The inherited original pole clearance and complete gamma product also give, throughout this root chart,

\[
\boxed{
\left|\log\left|\frac{\mathcal Z(S(a,b))}{\mathcal Z_H}\right|\right|
\le CN^2e^P\max(|a|,|b|).}
\tag{18}
\]

This is the complete source, including every pair and the original Cartan factor. The chart is chosen inside the physical and vector pole-free neighborhood of the standard divisor.

## Explicit pair separation and hard radius

Retain every actual outside-pair eigenvalue and set

\[
m_\chi=\min_{\psi\notin\{1,\chi,\chi^{-1}\}}|\lambda_\psi|,
\qquad
\boxed{R_\chi=c e^{-3P}\min(1,m_\chi).}
\tag{19}
\]

For an empty outside set, set $m_\chi=1$. The separated anchor hypothesis is

\[
\boxed{\sqrt{|\mu|}\le e^{-P}R_\chi.}
\tag{20}
\]

This is a genuine condition on the unchanged selected spectrum. It is not inferred merely from nonvanishing of the complete standard determinant.

Extend (15) to coordinates by adding the fixed orthonormal complement of $\chi,\chi^{-1}$. The full Hessian is the pullback of the physical gradient map. Its outside-pair block $D$ differs from its standard value by at most $e^P\max(|a|,|b|)$. On the bidisk of radius $R_\chi$ it therefore has

\[
\boxed{
\|D^{-1}\|\le2/m_\chi,
\qquad
|\det D|^{-1}\le e^{CN}
\prod_{\psi\notin\{1,\chi,\chi^{-1}\}}|\lambda_\psi|^{-1}.}
\tag{21}
\]

The determinant estimate is relative to the entire actual standard product, with distortion at most $e^{CN}$. It does not replace that product by $m_\chi^{-(N-3)}$. The hard implicit graph and its inverse are used only inside this explicitly quantified bidisk.

## Adjugate anchor and the complete constant

At a point of $ab=\mu$, let $p=(b,a)^{\mathsf T}$. Equation (16) gives the exact two soft columns of the full derivative. After the hard Schur complement, symmetry forces the two-by-two soft block to be

\[
\boxed{H_{\rm soft}=\varkappa(a,b)\,p p^{\mathsf T}.}
\tag{22}
\]

The leading term from (17) is $\Gamma_{\rm eff}B_0$. The remaining soft error is $O(e^P\max(|a|,|b|))$. The hard-output part of $R$ starts at quadratic order, so its Schur correction is bounded by

\[
Ce^{2P}\max(|a|,|b|)^4/m_\chi.
\]

Equations (11), (19), and a sufficiently small fixed $c$ consequently imply

\[
\boxed{e^{-P}\le|\varkappa(a,b)|\le e^P}
\tag{23}
\]

on the relevant curve portion. This proves actual corank one there. In particular the alternative $F\equiv0$ is excluded by the separated anchor hypothesis; it was not assumed away.

The curve tangent in these coordinates is $2\pi i(a,-b,0)$. Since

\[
\operatorname{adj}(\varkappa p p^{\mathsf T})
=\varkappa(a,-b)^{\mathsf T}(a,-b),
\]

the adjugate coefficient in node coordinates is exactly $\det D\,\varkappa/(2\pi i)^2$. The $\mu$-sized tangent square has canceled. The node coordinate Jacobian has only two nonorthonormal columns, so its determinant and inverse cost at most $e^P$; there is no $d$fold coordinate penalty.

For clarity, changing from the quotient displacement $z=u/\omega$ back to the original frame gives

\[
F_z=\omega^NF_u.
\tag{24}
\]

This exact factor combines with $\lambda_\psi=2\pi i\omega\Lambda_\psi$ in the full outside-pair product. All remaining logarithmic-normalization factors cost $O(N+P)$.

Evaluate at the balanced regular anchor $a=b=\sqrt\mu$. On the ordinary constant-density stratum of the closed divisor theorem, (18), (21), and (23) prove

\[
\boxed{
\left|\frac{C_Z}{C_F}\right|
\le |\mathcal Z_H|\,
\exp\!\left[C N+C P+CN^2e^P\sqrt{|\mu|}\right]
\prod_{\psi\notin\{1,\chi,\chi^{-1}\}}|\Lambda_\psi|^{-1}.}
\tag{25}
\]

Every actual normal mode is present in (25). Since the retained selected pair has $|\Lambda_\chi|<1$ for large rank,

\[
\prod_{\psi\notin\{1,\chi,\chi^{-1}\}}|\Lambda_\psi|^{-1}
=\frac{|\Lambda_\chi|^2}{|\mathscr D_H|}
\le |\mathscr D_H|^{-1}.
\tag{26}
\]

The closed complete standard-product estimate and the selected smallness of $\mu$ now give

\[
\boxed{\left|C_Z/C_F\right|\le|\mathcal Z_H|e^{o(N^2)}}
\tag{27}
\]

uniformly over all labels and character orders satisfying (20), including macroscopic $d$. The actual constant is evaluated by a controlled normal product, not renamed as an unknown anchor.

## Individual inverse on the two node circles

Condition (20) leaves the regular annulus

\[
|\mu|/R_\chi\le|a|\le R_\chi,
\qquad b=\mu/a.
\tag{28}
\]

Its two boundary circles lie entirely in the quantified hard chart, and one of $|a|,|b|$ equals $R_\chi$ on each. A holomorphic pivot chart for (22) then gives the full normal inverse bound

\[
\boxed{
\|H_\perp^{-1}\|
\le e^P\max\{m_\chi^{-1},R_\chi^{-2}\}.}
\tag{29}
\]

All coordinate transition factors are included in $e^P$. Thus the inverse logarithm on these regular circles is $O(P+\log^+m_\chi^{-1})=o(N^2)$ by the selected individual bound. No $d\log(1/|\mu|)$ term is introduced. This is a local input for a completed first-jet contour; it is not transport of this inverse to every contact or other normal chart on the elliptic family.

## Quantified complement for the joint packet

Let $\gamma_H=c e^{-E_H}$ be the inherited selected lower threshold for the modes outside its intrinsic soft set $\mathcal S_H$, with $|\mathcal S_H|\le T$. After absorbing fixed constants, define

\[
\varepsilon_\chi=e^{4P}\sqrt{|\mu|},
\qquad
J_\chi=\{\psi\ne1:|\lambda_\psi|<2\varepsilon_\chi\}.
\tag{30}
\]

The pair $\chi,\chi^{-1}$ belongs to $J_\chi$. If

\[
\boxed{2\varepsilon_\chi\le\gamma_H,}
\tag{31}
\]

every additional mode failing the pair separation is an actual member of $\mathcal S_H$. Hence $|J_\chi|\le T$. Retaining all these equations, rather than dividing their eigenvalues, gives a joint hard graph containing the balanced node. Its hard radius can be taken proportional to $e^{-3P}\varepsilon_\chi$, which is larger than the anchor displacement by an exponential factor in $P$.

The same relative determinant estimate now uses the complete complement of $J_\chi$. Its full hard residue density satisfies

\[
\boxed{
\sup|\mathcal A_{H,J_\chi}|
\le |\mathcal Z_H|e^{o(N^2)}.}
\tag{32}
\]

The source variation, all original logarithmic/SU units, and the complete hard product are included as in (18), (21), and (26). The retained map has at most $T$ variables. Identically singular genus-two blocks and intersections with other soft families remain in that map. Equation (32) bounds the input density for the joint packet; it does not bound its still-retained residue.

If (31) fails, (11) gives instead

\[
\boxed{
|\lambda_\chi|\ge c e^{-CP}\gamma_H^2,
\qquad
\log^+|\lambda_\chi|^{-1}\le2E_H+CP+C.}
\tag{33}
\]

Across at most $T$ such directions their standard linear inverse cost is $O(T(E_H+P))$, still subquadratic. This estimate does not put their nonstandard family inside the hard chart, and does not bound its $C_Z/C_F$. The radius gap in this regime is a genuine remaining boundary of the anchor mechanism. No inverse is extended beyond its quantified radius to cover it.

## Current scope

The result (27) is a complete normal-constant estimate under the explicit actual spectral separation (20), together with the joint hard-density estimate (32) when (31) holds. It proves nonzero normal rank where used, keeps every kernel character and primitive direction, and is uniform for arbitrary growing $d$. The only tiny-parameter inverse in the local normal estimate has a fixed exponent.

The first normal jet of the dynamically elliptic source, all contact and vector end packets, the target limit, and larger-excess intersections remain in the complete proper trace. The global remainder is the original index minus its completed standard sum and whole three-coset packets; a genus-two family is not assigned an independent summand here. The moderate radius regime (33) and the retained joint residue in (32) must still be estimated before this route yields a complete genus-two packet bound.

## Joint-radius update

The later [uniform joint hard estimate](genus-two-joint-hard-estimate.md) improves the actual outside-mode threshold to \(\exp[-C\{Y+\log(NT+e)\}]\) after retaining at most \(T\) characters. Its joint graph contains every previously constructed genus-two node at the unchanged selected phase. Thus the moderate-radius gap (33) is now covered at the level of the joint hard graph and its density. The pair-only constant estimate (27) remains conditional on its stated separation; the retained joint current and complete proper-packet estimate are not supplied by this update. No infinite-rank realization of the pair-only separation is asserted.
