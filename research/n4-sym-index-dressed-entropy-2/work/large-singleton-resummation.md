# A complete electrostatic bound for the mixed contact determinant

Date: 2026-10-28. Fourteenth analytic batch. Status: a weighted scalar integral bound is proved on the complete mixed prefix domains. It retains the full two-charge Dirichlet energy, including its annular part, with only a subquadratic contact cost. In particular it retains every fixed finite head of the negative moment energies. These energies absorb the complete higher physical bath and give zero upper pressure for the entire reflected endpoint on all transverse phases, including every occupation subfamily and every Poisson degree. Applying the same theorem to the saddle gives an explicit whole-current variational upper bound. The fixed-graph physical variational maximum is not evaluated here. The new derivation awaits independent review.

The unit entry and fourteenth coordination record were read in full. This argument uses the accepted finite prefix-domain contact identity, but does not import a pointwise scalar bound across a pole. The original canonical coefficient, every length occupation, and every contact endpoint are retained. No Poisson cutoff or additional Gaussian endpoint is introduced.

## Domain and result

Let

\[
x=e^{-\delta+i\alpha},\qquad
\alpha=\sigma\frac{\pi}{2}+\eta,\qquad
\sigma\in\{1,-1\},\qquad |\eta|\le\delta/4,
\]
\[
100\delta<\varepsilon\le\frac1{10},\qquad
z(\theta)=e^{i\theta+\sigma\varepsilon\sin\theta}.
\tag{1}
\]

Write \(\Gamma=\{z(\theta):\theta\in\mathbb T\}\). The root domains are the complete internal-prefix domains

\[
A_L=
\left\{\theta:
\sigma\varepsilon\{\sin\theta-\sin(\theta+j\alpha)\}
>j\delta,\quad 1\le j<L\right\},
\qquad A_1=\mathbb T.
\tag{2}
\]

Only \(L\in\{1,2,3,4\}\) occur. The fourth-prefix exclusion remains valid throughout (1), since its possible graph-height change is at most \(\varepsilon\delta<4\delta\). For the physical regular source at \(t\le1/4\), \(te^{2\varepsilon}<1\), so this larger graph remains in the normal-convergence annulus. These are the two range conditions needed by the unchanged finite contact incidence.

For an ordered length list with \(\sum_{a=1}^{\ell}L_a=N\), set

\[
b_a=z(\theta_a),\qquad a_a=x^{L_a}b_a,\qquad
K_{ab}=\frac1{1-a_a/b_b},
\]
\[
\mathcal P=\{x^jb_a:1\le a\le\ell,\ 0\le j<L_a\},
\qquad
P_m=\sum_{z\in\mathcal P}z^m.
\tag{3}
\]

The row endpoints and roots carry the neutral signed charge

\[
\mu_{\mathrm{at}}=\sum_{a=1}^{\ell}(\delta_{a_a}-\delta_{b_a}),
\qquad
\mu_m=(x^m-1)P_m
\quad(m\in\mathbb Z\setminus\{0\}).
\tag{4}
\]

Put

\[
R_+=e^{\varepsilon+\delta},\qquad
R_-=e^{-\varepsilon-2\delta},
\]
\[
Q_M(\mathcal P)=\frac14\sum_{m=1}^M
\frac{R_+^{-2m}|1-x^m|^2|P_m|^2
+R_-^{2m}|1-x^{-m}|^2|P_{-m}|^2}{m}.
\tag{5}
\]

There is a constant \(C\), independent of \(\ell,N,\delta,\varepsilon\) and of the length list, such that

\[
\boxed{
\int_{\prod_a A_{L_a}}
|\det K|\,e^{Q_M(\mathcal P)}
\prod_a\frac{|db_a|}{2\pi|b_a|}
\le \left(\frac C\delta\right)^\ell
}
\tag{6}
\]

for every positive integer \(M\), with the same \(C\). Thus \(M\) may increase after the inequality is proved. More strongly, (6) holds with \(Q_M\) replaced by one half of the full Dirichlet energy of explicitly smeared charges, defined below.

At the exact quarter-root boundary, the first two terms retained in (5) are

\[
\boxed{
Q_2=
\frac{e^{-2\varepsilon}}2
\left(|P_1|^2+|P_{-1}|^2\right)
+\frac{e^{-4\varepsilon}}2
\left(|P_2|^2+|P_{-2}|^2\right).
}
\tag{7}
\]

At unit radius this becomes \(|P_1|^2+|P_2|^2\), the first two original scalar repulsions. No source mode is deleted by retaining only this lower bound for the scalar energy.

## Exact two-charge factorization

The Cauchy determinant identity gives, in modulus,

\[
|\det K|
=\left(\prod_a|b_a|\right)
\frac{\prod_{a<c}|a_a-a_c|\,
      \prod_{a<c}|b_a-b_c|}
{\prod_{a,b}|a_a-b_b|}.
\tag{8}
\]

It is enough initially to work away from coincidences and then use the integrable bound below. Coincident same-sign charges make the appropriate numerator vanish; no divergent separate residue is assigned there.

Choose a small fixed constant \(c_0>0\), and define the two radii at a center of length \(L\) by

\[
r_L^+(\theta)=
\min\left\{c_0\delta,\,
\frac14\operatorname{dist}(x^Lz(\theta),\Gamma)\right\},
\]
\[
r_L^-(\theta)=
\min\left\{c_0\delta,\,
\frac14\operatorname{dist}
\left(z(\theta),\bigcup_{A=1}^4x^A\Gamma\right)\right\}.
\tag{9}
\]

For example \(c_0=1/100\) suffices for the support bounds below. These radii depend only on the center angle and its length, not on any other integration variable. They vanish only at finitely many curve-crossing angles. Those sets have zero measure.

Replace each positive charge at \(a_a\) by uniform probability measure on its circle of radius \(r_{L_a}^+(\theta_a)\), and each negative charge at \(b_a\) by the analogous circle of radius \(r_{L_a}^-(\theta_a)\). Denote the resulting neutral signed measure by \(\widetilde\mu\).

Every opposite-sign pair of smear disks is disjoint. Indeed each of their radii is at most one quarter of the actual distance \(|a_a-b_b|\). Therefore averaging \(\log|z-w|\) over that pair gives exactly its original value, by the mean-value property. Averaging over a same-sign pair can only increase \(\log|z-w|\), because that function is subharmonic. The self-interaction of a uniform circle of radius \(r\) is \(\log r\).

Define

\[
\mathcal E(\widetilde\mu)
:=-\iint\log|z-w|\,
d\widetilde\mu(z)d\widetilde\mu(w)\ge0.
\tag{10}
\]

The comparison just described gives the pointwise Onsager bound

\[
\boxed{
|\det K|
\le
\left(\prod_a|b_a|\right)
\left(\prod_a
[r_{L_a}^+(\theta_a)r_{L_a}^-(\theta_a)]^{-1/2}\right)
e^{-\mathcal E(\widetilde\mu)/2}.
}
\tag{11}
\]

The sign of the smearing comparison is essential: opposite-sign interactions were kept exactly, rather than bounded by an unsigned smoothed kernel.

For completeness, if

\[
\phi(z)=\int\log|z-w|\,d\widetilde\mu(w),
\]

then neutrality gives decay at infinity, and Green's identity yields

\[
\mathcal E(\widetilde\mu)
=\frac1{2\pi}\int_{\mathbb C}|\nabla\phi|^2\,d^2z.
\tag{12}
\]

This also proves nonnegativity. The circle measures have finite logarithmic energy. The relation follows by regularization if two same-sign smear circles intersect.

## Complete contact cost

The radii in (9) cannot both become much smaller than \(\delta\) at one center:

\[
\boxed{
\max\{r_L^+(\theta),r_L^-(\theta)\}\ge c_1\delta
}
\tag{13}
\]

for a fixed \(c_1>0\) and all sufficiently small \(\delta\), uniformly in (1). This is a geometric statement about the full curves, so no unproved restriction on another center is needed.

Here is the finite contact argument. Two very small distances in (9) would give an incoming thermal contact of some length \(A\), followed by an outgoing contact of length \(L\), at the same center. Length four has a radial gap at least a fixed multiple of \(\delta\), since \(4\alpha\) differs from a full turn by at most \(\delta\) and the graph slope is at most \(\varepsilon\). Thus only \(A,L\in\{1,2,3\}\) need be considered.

If \(A+L=4\), multiplying the approximate contacts requires a radial displacement \(4\delta\). The graph can supply at most \(\varepsilon\delta\), plus the two arbitrarily small contact errors. This is impossible.

For the other six pairs, let \(c=\delta/\varepsilon<1/100\), and first set \(\eta=0\) and the contact errors to zero. The two sine equations force the initial angle to have the following sine and cosine:

\[
\begin{array}{c|c}
(A,L)&(\sin\theta,\cos\theta)\\ \hline
(1,1)&c(1,0)\\
(1,2)&c(2,1)\\
(2,1)&c(1,2)\\
(2,3)&c(1,-4)\\
(3,2)&c(4,-1)\\
(3,3)&c(3,0).
\end{array}
\tag{14}
\]

None has unit norm. The angular errors from \(|\eta|\le\delta/4\) and from the small Euclidean curve distances are uniformly bounded perturbations of these equations, and are smaller than the fixed gap to unit norm once the contact threshold \(c_1\) is chosen sufficiently small. This proves (13). Reflection of the angle proves the negative-root case.

It remains to integrate the one-dimensional radii. In logarithmic polar coordinates, outgoing distance to \(\Gamma\) is uniformly comparable, near a zero, to

\[
\left|-A\delta+
\sigma\varepsilon\{\sin\theta-\sin(\theta+A\alpha)\}\right|.
\tag{15}
\]

For \(A=1,2,3\), the sine amplitude is bounded below by a fixed multiple of \(\varepsilon\); since \(A\delta<3\varepsilon/100\), each zero is transverse with derivative at least \(c\varepsilon\). Incoming distances have the same property after an angular translation. The length-four distance has no zero.

Consequently

\[
\int_{\mathbb T}(r_L^\pm(\theta))^{-1/2}\,d\theta
\le C\delta^{-1/2}.
\tag{16}
\]

For example, the portion where the distance is below \(c_0\delta\) contributes at most \(C\sqrt\delta/\varepsilon\), and the remaining circle contributes at most \(C\delta^{-1/2}\). The union in \(r_L^-\) has only four components, so it changes only the constant.

Equation (13) now implies

\[
[r_L^+r_L^-]^{-1/2}
\le(c_1\delta)^{-1/2}
\left((r_L^+)^{-1/2}+(r_L^-)^{-1/2}\right),
\]
\[
\boxed{
\int_{A_L}[r_L^+r_L^-]^{-1/2}
\frac{|db|}{2\pi|b|}
\le\frac C\delta.
}
\tag{17}
\]

The graph Jacobian is uniformly bounded. This proves that the entire contact correction in (11) factorizes into integrable one-center weights. The exact determinant has not been replaced by a product of individually divergent scalar edges.

In particular, (11) and (17) give the stronger weighted estimate

\[
\boxed{
\int_{\prod A_{L_a}}
|\det K|\,e^{\mathcal E(\widetilde\mu)/2}
\prod_a\frac{|db_a|}{2\pi|b_a|}
\le\left(\frac C\delta\right)^\ell.
}
\tag{18}
\]

The finite prefactor \(\prod|b_a|\le e^{\varepsilon\ell}\) is absorbed in \(C^\ell\). At curve-crossing angles the bound is interpreted almost everywhere. Equations (16)–(17) provide its integrable completion, including the terminal contact intersections.

This also supplies the endpoint limit in the larger graph range (1). For any fixed \(1<p<2\), the same one-center argument bounds the \(p\)th power of the correction weight uniformly under sufficiently small generic endpoint regularizations: its only possible zero-distance exponent at a center is \(p/2<1\), by (13). The regularized determinants are therefore uniformly integrable. Their domains and analytic source factors converge almost everywhere at fixed rank. The grouped relative-chain values converge to the ordinary terminal integrals in (18), with the original residue faces retained.

## Retained moment and annular energy

Every actual source particle lies in \(e^{-\varepsilon}\le|z|\le e^\varepsilon\). A row endpoint is one further thermal step after its final source particle, so it lies in

\[
e^{-\varepsilon-\delta}\le|a_a|\le e^\varepsilon.
\]

The chosen smear radii are at most \(\delta/100\). Thus all smeared charges lie inside the annulus

\[
R_-\le|z|\le R_+.
\tag{19}
\]

Their positive and negative Laurent moments equal those of the atomic charges. This follows from the mean-value property, since every smear disk avoids the origin:

\[
\int z^{\pm m}\,d\widetilde\mu(z)
=(x^{\pm m}-1)P_{\pm m}.
\tag{20}
\]

Outside the annulus,

\[
\phi(z)=-\operatorname{Re}
\sum_{m\ge1}\frac{\mu_m}{m z^m},
\qquad |z|>R_+.
\]

Inside it,

\[
\phi(z)=\mathrm{constant}
-\operatorname{Re}\sum_{m\ge1}\frac{\mu_{-m}z^m}{m},
\qquad |z|<R_-.
\]

Orthogonality of angular harmonics and (12) give the exact decomposition

\[
\boxed{
\frac{\mathcal E(\widetilde\mu)}2
=
\frac14\sum_{m\ge1}
\frac{R_+^{-2m}|\mu_m|^2+R_-^{2m}|\mu_{-m}|^2}{m}
+\mathcal D_{\mathrm{ann}}(\widetilde\mu),
}
\tag{21}
\]
\[
\mathcal D_{\mathrm{ann}}(\widetilde\mu)
=\frac1{4\pi}
\int_{R_-<|z|<R_+}|\nabla\phi(z)|^2\,d^2z
\ge0.
\tag{22}
\]

Dropping only nonnegative terms in (21) proves (6). The complete annular term in (22) is available in (18); it is not an unaccounted contact error.

This distinction matters for a fixed graph. Evenness under \(\varepsilon\mapsto-\varepsilon\) does not exclude an \(|\varepsilon|\) contribution from separating coincident endpoint and root curves. Such a contribution belongs to the actual Dirichlet energy, including (22). A strict-radius Taylor derivative cannot be transported through the singular contact layer without proving its limiting energy. No scalar linear-debit formula is assumed here.

There is an explicit additional bound for (22), without fixing a charge density. Put \(L=\log(R_+/R_-)\). The harmonic function on the annulus with the same two boundary values as \(\phi\) minimizes Dirichlet energy among all functions with those boundary values. For each nonzero Fourier mode this gives

\[
\boxed{
\begin{aligned}
\mathcal D_{\mathrm{ann}}(\widetilde\mu)
\ge\sum_{m\ge1}\frac1{4m}\Big[
&\coth(mL)
\{R_+^{-2m}|\mu_m|^2+R_-^{2m}|\mu_{-m}|^2\}\\
&-2\,\operatorname{csch}(mL)
(R_-/R_+)^m
\operatorname{Re}(\mu_m\mu_{-m})
\Big].
\end{aligned}
}
\tag{22a}
\]

The omitted constant Fourier mode is nonnegative. To verify the coefficient, use logarithmic radius \(s\in[0,L]\). A real harmonic mode with complex boundary amplitudes \(a,b\) has minimum \(\int_0^L(|f'|^2+m^2|f|^2)ds=m\{\coth(mL)(|a|^2+|b|^2)-2\operatorname{csch}(mL)\operatorname{Re}(a\overline b)\}\). In the present potential those amplitudes are \(-\overline{\mu_m}R_+^{-m}/m\) and \(-\mu_{-m}R_-^m/m\), and the factor in (22) is \(1/4\).

For the exact-root limiting geometry, write

\[
A_m=\frac{P_m+\overline{P_{-m}}}{2},
\qquad
B_m=\frac{P_m-\overline{P_{-m}}}{2}.
\]

Combining (21) and (22a), the retained first-mode energy is at least

\[
\boxed{
(1-\tanh\varepsilon)|A_1|^2
+(\coth\varepsilon-1)|B_1|^2.
}
\tag{22b}
\]

The corresponding second-mode energy is at least

\[
\boxed{
(1-\tanh(2\varepsilon))|A_2|^2
+(\coth(2\varepsilon)-1)|B_2|^2.
}
\tag{22c}
\]

For example, before the two-slot change of variables the first expression is
\(\eta(|P_1|^2+|P_{-1}|^2)/(1+\eta)+\eta^2|P_1-\overline{P_{-1}}|^2/(1-\eta^2)\), with \(\eta=e^{-2\varepsilon}\). Since \(B_m\) is a radial mismatch of order \(\varepsilon N\), its coefficient can retain an energy of order \(\varepsilon N^2\). This is a lower bound for the actual boundary-value energy, not a scalar debit assigned from one frozen density. Formula (22a), with the strict-radius parameters in (5), is the finite-rank inequality used before taking a root limit.

## Canonical sum and the complete physical source

The canonical contact functional has coefficient \((-1)^{N-\ell}/\ell!\), original prefactor

\[
(1-x)e^{-G}x^{-N(N-1)/2},
\]

and all ordered length lists with \(\sum_aL_a=N\). Equation (18) bounds its complete scalar variation, after multiplication by the retained energy, by

\[
\exp\left[
\frac{\delta N^2}{2}
+O(N\log(\delta^{-1})+N)\right].
\tag{23}
\]

This is subquadratic whenever \(\delta\to0\) and \(\log(\delta^{-1})=o(N)\), including the actual slow scalar radius. The canonical rank is never replaced by a grand-canonical limit.

After the already proved unmasked Gaussian completion, the high-singleton saddle has

\[
w=\sqrt{g_1}(P_1+P_{-1}),\qquad
\mathcal H(\mathcal P)
=\frac{g_1}{4}(P_1+P_{-1})^2
+\sum_{m\ge2}\frac{g_m}{m}P_mP_{-m},
\tag{24}
\]

with factor \(\mathbf1_{\{\operatorname{Re}w>0\}}\sqrt\pi\,w\), all prefix domains, and every occupation satisfying \(n_1>\rho N\). Its prefactor \(|w|=O(N)\) is subquadratic.

For any nonnegative bound \(V_N\) on the real source action, (18) yields a complete source-weighted inequality. In particular, with no Poisson insertion,

\[
\boxed{
|\mathcal S_N^{\mathrm{rad},>\rho}[1]|
\le
\exp[o(N^2)]\,
\sup_{\substack{\mathcal P\ \mathrm{in\ the\ actual\ prefix\ domains}\\
n_1>\rho N,\ \operatorname{Re}w>0}}
\exp\left[
\operatorname{Re}\mathcal H(\mathcal P)
-\frac12\mathcal E(\widetilde\mu)
\right].
}
\tag{25}
\]

The supremum includes every physical source mode and every remaining occupation. It may instead retain the explicit \(Q_M\) from (5), giving a weaker but finite-moment certificate. This is a bound on the complete mixed integral, including all endpoint singularities; no divergent edge norm remains.

For the full original radial function \(R(w)=E(w)+S(w)\), \(|E|\le1\), the same bound applies separately to its endpoint with real action \(\operatorname{Re}\sum_{m\ge2}g_mP_mP_{-m}/m\). Thus (18) supports a whole unmasked original-index estimate on a fixed graph, not only an auxiliary determinant reference.

The complete Poisson packet must be reassembled before using a fixed graph with \(F=1\). The original degree identity and all its error currents remain the legal bridge. Equation (25) does not declare that a hard radial, trace, or degree mask can be transported, nor does it drop the entire middle packet inside an already selected current without that bridge.

## Complete endpoint on the full transverse torus

On the actual shrinking graph \(\varepsilon_N\to0\), every fixed finite head in (5) retains exactly the original scalar moment coefficient. Write the unit-radius particle moments as \(M_m=\sum_j e^{im\theta_j}\). For each fixed \(M\), uniformly over every occupation and every angle,

\[
\frac{Q_M(\mathcal P)}{N^2}
=
\sum_{m=1}^M\frac{1-\operatorname{Re}\omega^m}{m}
\left|\frac{M_m}{N}\right|^2+o_M(1),
\qquad \omega=\sigma i.
\tag{25a}
\]

Indeed \(P_m/N-M_m/N=O_M(\varepsilon_N)\), \(P_{-m}/N-\overline{M_m}/N=O_M(\varepsilon_N)\), and \(x\to\omega\). The two terms of (5) then sum to \(|1-\omega^m|^2|M_m|^2/(2m)\).

The complete higher physical bath is strictly weaker than this scalar coefficient at every nonresonant mode. Uniformly over the full transverse torus,

\[
\begin{array}{c|c|c}
m&1-\operatorname{Re}\omega^m&\text{regular-source bound}\\ \hline
m\ge3\text{ odd}&1&|g_m^0|\le16t^m\le1/4\\
m\equiv2\pmod4&2&
|g_m^0|\le\dfrac{12t^m}{(1-t^m)^2}\le64/75\\
4\mid m&0&g_m^0=0.
\end{array}
\tag{25b}
\]

The even bound uses \(|1-\omega^m|=2\) and \(|h_m|\le6t^m/(1-t^m)^2\). There is no omitted resonant source.

Retain the complete signed bath

\[
\mathcal B_{\ge2}
=\sum_{m\ge2}\frac{g_m}{m}P_mP_{-m}.
\]

For every fixed \(M\), (25a)–(25b) and the full geometric source envelope give

\[
\sup_{\mathcal P,X}
\frac{\operatorname{Re}\mathcal B_{\ge2}-Q_M}{N^2}
\le
16\sum_{m>M}\frac{t^m}{m}+o_M(1).
\tag{25c}
\]

The finite-head error includes the exact \(g_m-g_m^0\) and particle-height corrections. For the remaining full tail one first uses \(16(te^{2\varepsilon_N})^m/m\); its limit gives the displayed series. No mode is removed from the current. The order is: fix \(M\), apply the complete integral estimate, take the all-rank limit, and only then let \(M\to\infty\).

The reflected first-radial endpoint obeys \(|E(w)|\le1\) for every complex \(w\). On the shrinking graph, the entire Poisson variation is also retained:

\[
\sum_{k\ge0}|\Phi_k(P_1P_{-1})|
\le e^{128N^2\sinh^2\varepsilon_N}
=e^{o(N^2)}.
\tag{25d}
\]

Combining (6), (23), and (25c)–(25d) proves the completed all-phase result

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\left(
1+\sum_{k\ge0}
\sum_{\boldsymbol L\in\mathfrak A_N}
\left|\mathcal E_{N,\boldsymbol L}^{\mathrm{end}}[\Phi_k]\right|
\right)=0.
}
\tag{25e}
\]

Here each term has its original canonical coefficient and normalization, and \(\mathfrak A_N\) is any occupation subfamily, including all occupations or \(n_1>N/12\). The estimate is uniform on both complete quarter-root arcs and on the entire transverse phase torus at \(t\le1/4\). It covers the inherited full middle packet as a special case.

Thus the endpoint phase sublevel \(B_{\mathrm{end}}\le12/625\) from the previous batch is no longer needed to bound this entire signed component. This is not an arbitrary-radial-mask theorem: every Gaussian mode was completed with its sign before (25c). The complete old masked carrier is related to it only by the already established exact error reassembly.

For the saddle, the same limiting argument absorbs all modes \(m\ge3\), while retaining the first and second activities. Its remaining finite-moment real action is bounded by

\[
\gamma\,(\operatorname{Re}M_1)^2
-(\operatorname{Im}M_1)^2
-\beta|M_2|^2+o(N^2),
\qquad
\gamma=\operatorname{Re}g_1^0-1,\quad
\beta=1-\tfrac12\operatorname{Re}g_2^0>0.
\tag{25f}
\]

The mixed-current specialist owns the evaluated whole-saddle optimization of (25f), including its all-phase and outside-current scope. The full bath is absorbed rather than replaced by an additional positive tail constant.

## Precise remaining physical term

The remaining estimate in (25) is

\[
\operatorname{Re}\left[
\frac{g_1}{4}(P_1+P_{-1})^2
+\sum_{m\ge2}\frac{g_m}{m}P_mP_{-m}
\right]
-Q_\infty(\mathcal P)
-\mathcal D_{\mathrm{ann}}(\widetilde\mu).
\tag{26}
\]

All contact singularities and normalization costs have been controlled at subquadratic speed. The unresolved term is therefore a physical energy/source competition, including the annular energy, rather than an unspecified scalar \(L^1\) remainder.

The first two exterior/interior energies alone need not make (26) small. At zero graph height, an admissible first-harmonic density with moment \(P_1/N=b\), \(P_m/N=0\) for \(m\ge2\), has first source-minus-scalar contribution

\[
(\operatorname{Re}g_1^0-1)b^2N^2.
\tag{27}
\]

It is positive at the native \(t=1/4\) and \(t=2/9\) phases. Thus a proof below the gravitational allowance must retain a genuine fixed-graph improvement, the annular term, or additional signed cancellation. Repeating the zero-height finite-head scalar identity does not complete that step.

The fixed-graph physical optimization is coordinated separately with the parent and the mixed-current specialist. No sufficient numerical or analytic maximum for (26), no signed large-singleton amplitude, and no full outside-phase coefficient cap is claimed in this companion.

## Limitation of the complete middle Poisson packet

The complete retained degree sum does not provide macroscopic damping on a large part of the actual shrinking-graph alphabet. This statement concerns the sum of every retained degree, including its complex phase.

Write

\[
F_N^{\mathrm{mid}}(Y)
=e^{-64Y}
\sum_{\lfloor N^2/4\rfloor<k\le128N^2}
\frac{(64Y)^k}{k!}.
\tag{28}
\]

Fix

\[
\frac1{256}<v_-<v_+<2,
\qquad
\frac{|Y|}{N^2}\in[v_-,v_+].
\tag{29}
\]

Define the strictly positive number

\[
J_*=\min\left\{
64v_--\frac14-\frac14\log(256v_-),\,
128\log(2/v_+)-128+64v_+
\right\}>0.
\tag{30}
\]

The exact full-degree identity and the ordinary Poisson Chernoff bounds give

\[
\boxed{
|1-F_N^{\mathrm{mid}}(Y)|
\le
2\exp\left[
64(|Y|-\operatorname{Re}Y)-J_*N^2
\right].
}
\tag{31}
\]

Indeed, for each degree,

\[
\left|e^{-64Y}\frac{(64Y)^k}{k!}\right|
=e^{64(|Y|-\operatorname{Re}Y)}
\mathbb P\{\operatorname{Pois}(64|Y|)=k\}.
\]

The omitted prefix has threshold at most \(N^2/4\), giving the first rate in (30). The complete omitted upper tail starts above \(128N^2\), giving the second. The rates are monotone toward the respective endpoints \(v_-\) and \(v_+\), so no omitted degree is unestimated.

Thus on the explicit complex sector

\[
64(|Y|-\operatorname{Re}Y)\le\frac{J_*}{2}N^2,
\tag{32}
\]

one has

\[
\boxed{
F_N^{\mathrm{mid}}(Y)
=1+O(e^{-J_*N^2/2}).
}
\tag{33}
\]

The bound is uniform and is an actual complex-amplitude estimate, not only an upper bound on its modulus.

On the actual shrinking graph, every particle lies in a strip of width \(\varepsilon_N\), and

\[
|Y|-\operatorname{Re}Y
\le2N^2\sinh^2\varepsilon_N=o(N^2).
\tag{34}
\]

Hence (32) holds eventually on every fixed compact interval (29). For a concrete interval, take

\[
\frac{|Y|}{N^2}\in\left[\frac1{16},\frac14\right].
\]

Then the lower-tail rate is at least \(15/4-\log2>3\), and the upper-tail rate is larger still. Equation (31) gives \(F_N^{\mathrm{mid}}=1+O(e^{-5N^2/2})\) there for all sufficiently large ranks.

This sector includes actual macroscopic alphabets: a first-harmonic unit density with first moment \(1/3\), approximated by singleton angles on the shrinking graph, has \(Y/N^2\to1/9\). The pointwise ratio between the saddle integrand with the complete packet and the same integrand without it therefore tends to one at quadratic exponential speed wherever the saddle prefactor is nonzero. The scalar determinant is identical in this comparison.

Accordingly the apparent factor \(e^{-64Y}\) cannot be counted as a surviving damping term while retaining the full middle sum: the retained degrees cancel it on (29)–(32). This is a limitation of that proposed damping mechanism, not a new cutoff or a pressure lower bound. The determinant may vanish, and signed integration over the complete contact sum can still cancel. Equations (31)–(34) do not evaluate the whole saddle, its complete outside-phase current, or any original coefficient rate.
