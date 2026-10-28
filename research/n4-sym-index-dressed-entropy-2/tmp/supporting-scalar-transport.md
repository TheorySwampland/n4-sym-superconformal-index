# Complete scalar transport near the supporting phase

Date: 2026-10-28. Eleventh analytic batch. Status: an evaluated complete family of genuine scalar-contact histories, with an exact complementary current through all integer ranks. New derivations await independent review. No full supporting-phase pressure theorem is claimed.

The unit entry and tenth continuation were read in full. This construction advances beyond the auxiliary cap whose completed weight was zero. It crosses genuine scalar poles of the original current, retains their residues, and includes every partial matching and deformed bulk term.

On the fixed scalar phase interval

\[
\mathcal A_{18}=\left\{\theta:\left|\theta-\frac\pi9\right|\le\frac1{200}\right\},
\tag{1}
\]

a complete family with at most $N/10$ particles outside strings of length eighteen has raw upper pressure less than $49/2000$. The bound is uniform over all three independent transverse phases on the balanced Cauchy radii below. The interval contains both the rational supporting phase and the nearby exact optimizing phase. The corresponding original coefficient error has a gap greater than $1/400$ below the small-charge gravitational target, and its whole four-charge Gaussian gap exceeds $1/1000$ for localization strength at least $1024$.

A smaller family with defect at most $N/18$ has raw cap $13/1000$, which fits inside the earlier $12/625$ error budget. Every omitted history remains in the explicitly defined signed complement.

## Original physical current

Choose any sequence satisfying

\[
\boxed{\delta_N>0,\qquad \delta_N\longrightarrow0,
\qquad \log(1/\delta_N)=o(N).}
\tag{2a}
\]

Put

\[
r_N=e^{-\delta_N},\quad
x=r_Ne^{i\theta},\quad \theta\in\mathcal A_{18},
\]
\[
|u|=|v|=t=\frac14,\qquad |p|=t\sqrt{r_N},\qquad
q=xuv/p,\qquad |q|=t\sqrt{r_N}.
\tag{2}
\]

All four physical phases are independent; neither $u=v$ nor $p=q$ is imposed. The supporting slice is included. Write

\[
f_m=x^m+g_m,
\quad g_m=(1-x^m)h_m,
\quad h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\quad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{3}
\]

For a list of string lengths and center heights $(L_a,h_a)$ with $\sum_aL_a=N$, define

\[
P_m^+=\sum_a z_a^mS_{L_a}(x^m),\qquad
P_m^-=\sum_a z_a^{-m}S_{L_a}(x^{-m}),\quad
S_L(y)=\sum_{j=0}^{L-1}y^j,
\]
\[
\begin{aligned}
\mathcal F_N(\boldsymbol L,\boldsymbol h)
={}&\frac{(1-x)e^{-G}x^{-E_N}}{N!}\\
&\times\int_{|z_a|=r_N^{h_a}}
\det\left[\frac1{1-x^{L_a}z_a/z_b}\right]
\exp\left[\sum_{m\ge1}\frac{g_m}{m}P_m^+P_m^-\right]
\prod_a\frac{dz_a}{2\pi i z_a},
\qquad E_N=\frac{N(N-1)}2.
\end{aligned}
\tag{4}
\]

The singleton list at height zero is exactly the original $SU(N)$ index. The global $N!$, $x^{-E_N}$, and the single SU subtraction $(1-x)e^{-G}$ remain unchanged after every contact. Every spectator interaction and every source mode stays in (4).

The Cauchy determinant contact identity is the one used in [the complete quarter hierarchy](../work/quarter-contact-defect.md). The new construction below gives its actual incidence for a different supporting phase and strings up to eighteen. No exterior string coefficient is substituted for these assigned center contours.

## Oriented matching rule

Suppose a common-length block $B$ moves inward, meaning that its height increases. At a stationary row of length $A$ and height $h$, the forward wall is at moving height $h+A$, imposing

\[
z_{\rm moving}=x^A z_{\rm stationary}.
\]

The contact has unit logarithmic residue, concatenates the strings, and changes the determinant permutation sign. In the identity expressing the pre-move contour by its post-move contour and contacts, each contraction consequently has coefficient $-1$.

For the outward move used below, the moving row has length $B$ and meets a stationary column at

\[
h_{\rm moving}=h_{\rm stationary}-B,
\qquad z_{\rm stationary}=x^Bz_{\rm moving}.
\tag{5}
\]

The logarithmic residue in the moving variable is now $-1$. The outward contour difference has the opposite sign from the inward difference. These two changes cancel: again the pre-move identity has coefficient $-1$ per contraction. The merged string has length $A+B$ and center height $h_{\rm stationary}-B$.

To see the normalization directly, the edge is the entry $1/(1-x^Bz_{\rm moving}/z_{\rm stationary})$. Delete its row and its target column in each determinant permutation. The former stationary row becomes a row of length $A+B$ rooted at the moving center. Its source is evaluated on exactly the concatenated alphabet. Changing the retained center from $z_{\rm stationary}$ to $x^{-B}z_{\rm stationary}$ leaves its logarithmic differential unchanged. Thus no extra power of $x$ or additional singlet factor appears.

If one wall has $q$ moving centers and stationary types of multiplicities $p_1,\ldots,p_j$, retain every vector of matching counts $k_a$ with

\[
0\le k_a\le p_a,\qquad K_*=\sum_a k_a\le q.
\]

Its exact coefficient is

\[
\boxed{(-1)^{K_*}\frac{q!}{(q-K_*)!}
\prod_a\binom{p_a}{k_a}.}
\tag{6}
\]

The unmatched contours retain their post-wall boundary value. Distinct determinant rows and columns force a genuine matching. This gives the confluent continuation as well, so individually divergent coincident residues are never integrated separately.

## Complete finite hierarchy

Write

\[
N=18K+r_0,\qquad 0\le r_0<18.
\]

The following algorithm defines every history, its center list, its integer coefficient, and its contour. At every listed wall use all matching vectors in (6), including zero. Each split of identical centers is a chosen labeled split and introduces no extra multiplicity.

1. **Pair formation.** Keep $9K+r_0$ singleton centers at height zero and move the other $9K$ to height $3/2$. The sole wall is at height one. If it forms $m$ pairs, then $0\le m\le9K$. Choose $\ell=\min(K,m)$ of these height-zero pairs and mark them as reserved. This mark only specifies a later contour move.

2. **Four-string formation.** Of the $m-\ell$ unreserved height-zero pairs, move $\lfloor(m-\ell)/2\rfloor$ to height $9/4$. They meet height-zero singletons at moving height one and height-zero pairs at moving height two. Reserved and unreserved stationary pairs are separate types in (6), and both are eligible. A reserved pair consumed in a contact loses its mark. The new lengths are three and four, at height zero. The singleton wall at height $5/2$ is beyond the endpoint.

3. **Eight-string formation.** Let $n_4$ be the number of length-four centers at height zero. Move $\lfloor n_4/2\rfloor$ of them to height $33/8$. The full wall list is height-zero lengths $1,2,3,4$ at heights $1,2,3,4$, and length-one centers at height $3/2$ at height $5/2$. The height-$9/4$ pair wall is $17/4>33/8$. New lengths are at most eight.

4. **Sixteen-string formation.** Let $n_8$ be the number of length-eight centers at height zero. Move $\lfloor n_8/2\rfloor$ of them to height $129/16$. The full wall list is height-zero lengths $1,\ldots,8$ at heights $1,\ldots,8$; lengths one and five at height $3/2$ at heights $5/2,13/2$; and length-two centers at height $9/4$ at height $17/4$. The height-$33/8$ length-four wall is $65/8>129/16$. New lengths are at most sixteen.

5. **Eighteen-string formation.** Move every still-reserved pair outward from height zero to height $-9/4$. These are precisely the originally reserved pairs that were not consumed earlier. There are exactly two reverse walls: stationary height $3/2$ at moving height $-1/2$, and stationary height zero at moving height $-2$. The merged centers have heights $-1/2$ and $-2$, respectively, with length equal to the stationary length plus two. New lengths are at most eighteen. Unmatched moving pairs remain at height $-9/4$.

The reserved mark is essential bookkeeping: it does not prohibit earlier physical contacts with those centers. Every such contact is retained by (6). It only determines how many actual pairs survive to the final move.

All walls are exhausted. In the inward stages, every stationary height is below the moving length, so no reverse wall is crossed. A newly merged center's next forward wall lies at least one unit beyond the relevant terminal integer. In the final outward stage, all stationary heights other than zero and $3/2$ exceed two, so their reverse walls are positive and are not crossed. A fresh center at $-1/2$ has its next reverse wall at $-5/2$, and one at $-2$ has its next at $-4$; both are beyond the final height $-9/4$. Their forward walls are positive. No moving-moving wall is crossed because those radius ratios stay fixed.

Let $\Gamma_N$ be the finite set of histories generated by this rule, and let $c_\gamma$ be the product of its coefficients (6). The exact original-current identity is

\[
\boxed{I_N=\sum_{\gamma\in\Gamma_N}
 c_\gamma\mathcal F_{\gamma,N}.}
\tag{7}
\]

Every separated bulk, partial matching, full contact, and post-wall boundary value is present in (7).

The construction uses at most $42$ scalar matching counts: one in stage 1, three in stage 2, six in stage 3, twelve in stage 4, and twenty in stage 5, with reserved and ordinary pair counts distinguished where needed. Hence

\[
\#\Gamma_N\le(N+1)^{42},\qquad
\sum_\gamma|c_\gamma|\le(N+1)^{42}N^{2N}.
\tag{8}
\]

Each contact decreases the number of centers by one, so at most $N-1$ contacts occur in one history; (6) costs at most $N^{2K_*}$ at each wall.

The selected family is nonempty through all sufficiently large ranks. Choose the history that forms $9K$ pairs, preserves the $K$ reserved pairs, then forms $4K$ four-strings, $2K$ eight-strings, $K$ sixteen-strings, and finally $K$ eighteen-strings. The remaining $r_0$ particles are singletons. Its coefficient is a nonzero integer fixed by (6).

## Final contour clearance

Every final height belongs to

\[
\left\{0,\frac32,\frac94,\frac{33}8,
\frac{129}{16},-\frac12,-2,-\frac94\right\}.
\tag{9}
\]

At height $-1/2$ the possible new lengths are $3,7,11,15$; at height $-2$ they lie between three and eighteen; at height $-9/4$ the length is two. Every eighteen-string is at height $-2$.

For every final row and column,

\[
e_{ab}=L_a+h_a-h_b\ne0,
\qquad |e_{ab}|\ge\frac1{16},\qquad |e_{ab}|<30.
\tag{10}
\]

The only integer differences between distinct height classes that could give zero are the two-unit differences from $-2$ to zero and from $-1/2$ to $3/2$. Their lower rows have length at least three, so neither vanishes. All other relevant noninteger differences have denominator sixteen.

Thus, for $\delta\le1/100$,

\[
\left|\frac1{1-x^{L_a}z_a/z_b}\right|\le\frac{32}{\delta},
\qquad
|\det K|\le\left(\frac{32\sqrt N}{\delta}\right)^N.
\tag{11}
\]

Every exterior-side denominator is retained on its actual side. No Hardy expansion is substituted.

All actual particle heights $h_a+j$, $0\le j<L_a$, lie in

\[
-\frac94\le h_a+j\le\frac{241}{16}.
\tag{12}
\]

The complete physical source is analytic on the resulting bounded logarithmic gauge strip for every sufficiently large rank. Finite-mode contact identities therefore pass to the full source by normal convergence, using the complete bound below.

## Evaluated complete source on the fixed phase interval

For a history define its defect by the number of original particles outside eighteen-strings:

\[
R_\gamma=N-18k_{18}(\gamma).
\tag{13}
\]

Write $\theta=\pi/9+\eta$, $|\eta|\le\eta_0=1/200$, and set

\[
c=\frac{17}{2},\qquad a=\frac{277}{16},\qquad
\Theta=\frac9{25}.
\]

The complete physical letter obeys

\[
|h_m|\le\frac{4t^m+2t^{2m}}{(1-t^m)^2}\le8t^m,
\qquad
\frac{|g_m|}{m}\le8t^m(\delta+\Theta).
\tag{14}
\]

The second inequality uses $|1-e^{-m\delta+im\theta}|\le m(\delta+|\theta|)$ and $\pi/9+1/200<9/25$.

If $18\nmid m$, the exact eighteenth-root alphabet cancels. Consequently

\[
|S_{18}(x^m)|\le153m(\delta+|\eta|),
\]
\[
|S_{18}(x^{-m})|
\le153m(\delta+|\eta|)e^{17m\delta}.
\]

There are at most $N/18$ such strings, all centered at height $-2$. Combining these estimates with (12) gives

\[
|P_m^+|\le e^{(9/4)m\delta}
\left[R_\gamma+cNm(\delta+\eta_0)\right],
\]
\[
|P_m^-|\le e^{(241/16)m\delta}
\left[R_\gamma+cNm(\delta+\eta_0)\right]
\qquad(18\nmid m).
\tag{15}
\]

For the resonant indices one retains the full bounds

\[
|P_m^+P_m^-|\le N^2 e^{am\delta}.
\tag{16}
\]

No resonant mode is deleted. Its geometric factor $t^{18}$ will be kept explicitly.

Taking the modulus only after the whole source is evaluated at the string alphabet gives

\[
\left|\exp\sum_m\frac{g_m}{m}P_m^+P_m^-\right|
\le\exp\sum_m\frac{|g_m|}{m}|P_m^+P_m^-|.
\]

The tails in (14)–(16) converge uniformly for small $\delta$, since $t e^{a\delta}<1/3$ eventually. Therefore, whenever $R_\gamma\le\rho N+o(N)$ uniformly over a selected family,

\[
\limsup_N\frac1{N^2}
\sum_m\frac{|g_m|}{m}|P_m^+P_m^-|
\le B(\rho),
\tag{17}
\]
\[
\boxed{B(\rho)=\frac{72}{25}
\left[
\frac{\rho^2}{3}
+\frac89\frac{17}{400}\rho
+\frac{20}{27}\left(\frac{17}{400}\right)^2
+\frac{4^{-18}}{1-4^{-18}}
\right].}
\tag{18}
\]

Here $\sum t^m=1/3$, $\sum mt^m=4/9$, and $\sum m^2t^m=20/27$. The final term in (18) is the complete resonant tail bound, not a finite-mode remainder.

All other factors in (4), (8), and (11) cost $o(N^2)$ under (2a), as proved below. In particular $|x^{-E_N}|\le e^{\delta_NN^2/2}$ and $G$ is uniformly bounded. Thus every complete selected family satisfies

\[
\boxed{\limsup_NN^{-2}\log\left(
1+\sup_{X\ {\rm in}\ (1)-(2)}
\left|\sum_{\gamma\ {\rm selected}}
 c_\gamma\mathcal F_{\gamma,N}(X)\right|\right)
\le B(\rho).}
\tag{19}
\]

Two explicit rational choices are

\[
B(1/10)=\frac{73}{3000}+\frac8{190887435375}
<\frac{49}{2000},
\]
\[
B(1/18)=\frac{8681}{675000}+\frac8{190887435375}
<\frac{13}{1000}<\frac{12}{625}.
\tag{20}
\]

At the exact rational scalar phase, or on any shrinking arc $\eta_N\to0$, a uniformly sublinear defect has zero added-one quadratic pressure: the nonresonant eighteen-string contribution in (15) tends to zero, and $1-x^m\to0$ at every resonant mode. This stronger specialization is not asserted uniformly on the fixed interval (1).

## General regulator

Condition (2a) is sufficient for every pressure and original-charge conclusion in this note. No estimate requires the particular sequence $1/\log(N+e)$.

The contour hierarchy has bounded lengths and bounded center heights, independently of rank. Thus $\delta_N\to0$ eventually places every source contour in the same fixed analytic strip and ensures the radial denominator bound (11). The complete source estimate (17) follows by a dominated series with ratio at most $1/3$; it uses only $\delta_N\to0$, not a bound involving $N\delta_N$.

The remaining logarithmic costs are explicit. Equations (8) and (11) give

\[
\begin{aligned}
\log\left[\sum_\gamma|c_\gamma|
\sup|\det K^\gamma|\right]
\le{}&42\log(N+1)+2N\log N\\
&+N\left(\log32+\tfrac12\log N
+\log(1/\delta_N)\right).
\end{aligned}
\tag{20a}
\]

After division by $N^2$, this tends to zero precisely under the stated sufficient logarithmic condition. The scalar factor contributes at most $\delta_N/2$ to the normalized logarithm, and the complete singlet factor is uniformly bounded. These observations prove the $o(N^2)$ allowance used in (19), uniformly over every selected history family.

For coefficient extraction, the actual Cauchy vector is

\[
\lambda_N=(\delta_N,L,L,L+\delta_N/2),\qquad L=\log4.
\tag{20b}
\]

It converges to $(0,L,L,L)$. Thus the local scalar cost vanishes, while the full-lattice Gaussian square completion adds exactly the limiting $3L^2/(4\kappa)$ used below. The polynomial lattice factor is independent of any faster regulator restriction. This proves that (23)–(24) and both Gaussian gaps retain their stated scope under (2a).

Two relevant choices are therefore covered:

* The slow sequence $\delta_N=1/\log(N+e)$ has $\log(1/\delta_N)=O(\log\log N)$.
* The tenth-batch prime sequence
    \[
    \delta_N=\frac{2L}{2Q_N-1},\qquad
    Q_N\asymp\log^2(N+e),\qquad Q_N\nmid N,
    \tag{20c}
    \]
    has $\delta_N\asymp1/\log^2N$ and $\log(1/\delta_N)=2\log\log N+O(1)=o(N)$. The primality and nondivisibility conditions are not needed by the scalar-current proof; they may be retained for the separate standard-grid argument.

Both results can consequently be applied at the same physical supporting fugacities. The scalar history sum here and the Hong–Liu numerator/isolation calculation are still different contributions. Sharing their regulator does not identify their signed sums, remove their complements, or supply an original-cycle incidence for a Bethe root.

If $\log(1/\delta_N)$ is of order $N$, the determinant allowance in (20a) need not be subquadratic. No extension to such exponentially small regulators is asserted by this proof.

## Exact optimizing phase is included

Let

\[
s_L=\frac{-1+\sqrt{4+3\pi^2/L^2}}3,
\qquad L=\log4,
\qquad a_L=\frac{s_L-1}{3s_L-1}.
\]

The exact optimizing scalar phase is $2\pi a_L$. The elementary rational bounds

\[
\frac{333}{106}<\pi<\frac{355}{113},\qquad
\frac{693}{500}<L<\frac{1387}{1000}
\]

give

\[
\frac{17}{15}<s_L<\frac{2271}{2000}.
\]

Since $(s-1)/(3s-1)$ is increasing,

\[
\boxed{0<2\pi\left(a_L-\frac1{18}\right)
<\frac{23075}{4894821}<\frac1{200}.}
\tag{21}
\]

Thus the source theorem applies at both supporting points, without equating the exact optimizing phase to the rational root.

## Exact complement and original coefficient error

For either chosen defect threshold $\rho$, define

\[
I_N^{\le\rho}=\sum_{R_\gamma\le\rho N}
 c_\gamma\mathcal F_{\gamma,N},\qquad
I_N^{>\rho}=\sum_{R_\gamma>\rho N}
 c_\gamma\mathcal F_{\gamma,N}.
\]

Then, on the whole interval (1),

\[
\boxed{I_N=I_N^{\le\rho}+I_N^{>\rho}.}
\tag{22}
\]

Every partial matching, contact intersection, and deformed bulk not bounded by (19) is in $I_N^{>\rho}$. There is no unlisted cap. The auxiliary-pole zero from the preceding batch is not used to delete any term in this scalar hierarchy.

To express an exact global Cauchy decomposition, leave the original phase integral unchanged outside (1), and replace the integrand inside (1) by (22). The discarded array $e_N(a)$ is the original four-phase Fourier integral of $I_N^{\le\rho}$ on that interval. Equation (19) gives, uniformly for every $a\in\mathbb Z^4$,

\[
|e_N(a)|\le
\exp\left[N^2(B(\rho)+o(1))
+\delta_Na_1+L(a_2+a_3+a_4)
+\frac{\delta_N}{2}a_4\right].
\tag{23}
\]

The extra last term is the actual balanced angular radius in (2). It vanishes in the normalized local limit, and is retained in full-lattice Gaussian square completion.

At $\alpha_\star=(1,544/3375,544/3375,0)$, the fixed comparison gives

\[
\widehat s_{\rm dress}(\alpha_\star)
-\frac{1088}{3375}\log4>\frac{27}{1000}.
\]

For $\rho=1/10$, the complete original local error therefore has gap greater than

\[
\boxed{\frac{27}{1000}-\frac{49}{2000}=\frac1{400}.}
\tag{24}
\]

For the full four-charge Gaussian norm, (23) adds $3L^2/(4\kappa)$ in the limit. Using $L^2<2$, its gap is greater than $1/1000$ for every $\kappa\ge1024$. Every charge tail is retained, including negative charges introduced by the phase restriction.

For $\rho=1/18$, the stronger raw cap $13/1000$ gives local gap greater than $7/500$ and Gaussian gap greater than $1/125$ for $\kappa\ge256$. These are alternative threshold choices in the same exact history construction. No hard gauge mask is transported through the contours.

## Remaining physical period

This is a complete genuine-scalar transport with a quantified retained complement, not an auxiliary-pole cancellation or a selected maximal residue. It removes a nonempty family through every integer rank on a fixed interval containing both supporting phases.

The exact $R_\gamma>\rho N$ current still includes macroscopic separated bulk and mixed short strings. Its signed pressure is not evaluated. Neither the zero-defect clock cancellation nor the positive basic Bethe residue determines that remaining sum. Thus no full supporting-index pressure, coefficient lower bound, or entropy counterexample is concluded here.
