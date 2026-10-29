# Coherent contact saddle

Date: 2026-10-28. Fifteenth analytic batch, baseline e8f2f40. **The complete nonneutral common-center family is evaluated with zero quadratic pressure, leaving an explicit neutral error-function current that has exactly the unknown native pressure. A strict-regulator Pfaffian replacement fails by an evaluated source-dependent contact correction. No new upper bound below the native entropy allowance is proved.** The entire outside-phase current remains present.

The full unit entry and fifteenth coordination record were read on starting and resuming. Two existing children were used without further delegation. The proofs are [coherent-prefix-cycle.md](coherent-prefix-cycle.md) and [coherent-source-resummation.md](coherent-source-resummation.md). The exact whole-transverse-period compatibility is [contact-transverse-period.md](contact-transverse-period.md). One bounded fixed-step calculation is [fixed-prefix-boundary-gap.md](fixed-prefix-boundary-gap.md). The earlier weighted scalar theorem, global zero endpoint, Poisson completion, and native modulus floor are unchanged inputs. No old proof, shared report, or commit was changed. New derivations await independent review.

## Exact scope

Use the complete quarter arcs

\[
x=e^{-\delta_N+i(\sigma\pi/2+\eta)},\qquad
\sigma=\pm1,\qquad |\eta|\le\delta_N/4,
\]
\[
|u|=|v|=|p|=t\le1/4,\qquad q=xuv/p,\qquad
\delta_N=\frac1{\log(N+e)}.
\tag{1}
\]

All transverse phases and all integer ranks are retained. Write

\[
g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad
G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{2}
\]

The complete non-clock graph and prefix domains are

\[
z_a=e^{i\theta_a+\sigma\varepsilon_N\sin\theta_a},
\qquad
\varepsilon_N=\min\{1/200,\sqrt{\delta_N}\},
\]
\[
A_L=\left\{\theta:
\sigma\varepsilon_N[\sin\theta-\sin(\theta+j\alpha)]>j\delta_N
\quad(1\le j<L)\right\},
\qquad \alpha=\sigma\pi/2+\eta.
\tag{3}
\]

Every ordered length list has \(L_a\in\{1,2,3,4\}\) and \(\sum_aL_a=N\). Its moments are those of the complete original-particle alphabet

\[
\mathcal P=\{x^jz_a:0\le j<L_a\},\qquad
P_m=\sum_{z\in\mathcal P}z^m.
\tag{4}
\]

The accepted contact functional is

\[
\begin{split}
\mathfrak C_N[H]
={}&(1-x)e^{-G}x^{-N(N-1)/2}
\sum_{\ell=1}^N\frac{(-1)^{N-\ell}}{\ell!}
\sum_{\substack{L_a\in\{1,2,3,4\}\\\sum_aL_a=N}}\\
&\quad\times
\int_{\prod_a A_{L_a}}
\det\left[\frac1{1-x^{L_a}z_a/z_b}\right]
H(\mathcal P)\prod_a\frac{dz_a}{2\pi iz_a}.
\end{split}
\tag{5}
\]

Every internal prefix, birth face, crossing, and terminal face is retained. There is no extra SU subtraction for a fused group. All Gaussian fields have already been completed without a mask. The identities below do not transport an old hard gauge, trace, field, or energy restriction.

Set

\[
\mathcal B_{\ge2}=\sum_{m\ge2}\frac{g_m}{m}P_mP_{-m},
\qquad
R(w)=\int_0^\infty2s\,e^{-s^2+ws}\,ds,
\]
\[
R(w)=E(w)+S(w),\qquad
S(w)=\mathbf1_{\{\operatorname{Re}w>0\}}\sqrt\pi\,w e^{w^2/4},
\qquad |E(w)|\le1.
\tag{6}
\]

The value \(S=0\) is assigned on \(\operatorname{Re}w=0\). The global endpoint theorem in [large-singleton-resummation.md](large-singleton-resummation.md) gives

\[
I_N=\mathfrak C_N[e^{\mathcal B_{\ge2}}R(w)],
\qquad
w=\sqrt{g_1}(P_1+P_{-1}),
\]
\[
I_N=\mathcal S_N^{\mathrm{all}}+\mathcal E_N^{\mathrm{end}},
\qquad
\log(1+\sup|\mathcal E_N^{\mathrm{end}}|)=o(N^2).
\tag{7}
\]

The supremum in (7) is over (1). This is the zero-error bridge for the whole unfiltered, all-occupation saddle. The selected \(n_1>N/12\) current with its middle Poisson packet still has its previously stated positive deletion errors.

## Evaluated coherent center family

At each completed alphabet put

\[
A=\sqrt{g_1}P_1,\qquad B=\sqrt{g_1}P_{-1},
\qquad w_\gamma=Ae^{i\gamma}+Be^{-i\gamma}.
\]
\[
\mathcal S_N(\gamma)=
\mathfrak C_N[e^{\mathcal B_{\ge2}}S(w_\gamma)],
\qquad
\mathcal E_N(\gamma)=
\mathfrak C_N[e^{\mathcal B_{\ge2}}E(w_\gamma)].
\tag{8}
\]

The common-center rotation is performed on the original unitary cycle before the complete contact deformation. Therefore the exact full period satisfies

\[
I_N=\mathcal S_N(\gamma)+\mathcal E_N(\gamma)
\quad\hbox{for every }\gamma,
\qquad
\sup_\gamma|\mathcal E_N(\gamma)|\le e^{o(N^2)}.
\tag{9}
\]

This does not assume that an individual restricted prefix arc is rotation invariant.

Let \(\nu_N\) be any finite complex measure on the orientation circle, independent of the gauge configuration, with zero total mass and subquadratic logarithmic total variation. Then the complete coherent family has the evaluated rate

\[
\boxed{
\int\mathcal S_N(\gamma)\,d\nu_N(\gamma)
=-\int\mathcal E_N(\gamma)\,d\nu_N(\gamma),
\qquad
\log\left(1+\left|
\int\mathcal S_N\,d\nu_N\right|\right)=o(N^2).
}
\tag{10}
\]

In particular, with \(P_0\) the uniform orientation average,

\[
\boxed{
\mathcal S_N(0)-P_0\mathcal S_N
=P_0\mathcal E_N-\mathcal E_N(0),
\qquad
\log(1+|\mathcal S_N(0)-P_0\mathcal S_N|)=o(N^2).
}
\tag{11}
\]

This includes the entire Abel-completed nonzero-character family with a uniform total-variation bound. The orientation character is auxiliary; it is not an external electric charge, a Poisson degree, a contact length, or a separate rank.

The cancellation in (11) is nontrivial at quadratic scale: the absolute gauge integral of its genuine all-singleton term has rate greater than \(1/25\) at the native \(t=1/4\) phase, while the complete signed family has zero rate. All occupations and contact faces participate in the exact identity. This is an evaluated cancellation of that family, not an evaluation of the neutral current left below.

## Explicit neutral current

Let

\[
V=A+\overline B,\qquad
z_*=\frac{|A|^2+|B|^2+2AB}{2|V|},
\qquad
d_*^2=\frac{(|A|^2-|B|^2)^2}{4|V|^2}
\quad(V\ne0).
\tag{12}
\]

Then \(\operatorname{Re}z_*=|V|/2>0\) and \(z_*^2=AB+d_*^2\). If \(V=0\), assign \(z_*=0\) and \(d_*^2=|A|^2\). The complete angular integrals are

\[
\frac1{2\pi}\int S(w_\gamma)\,d\gamma
=e^{AB}\operatorname{erf}(z_*),
\]
\[
\frac1{2\pi}\int E(w_\gamma)\,d\gamma
=e^{AB}\operatorname{erfc}(z_*),
\qquad
|e^{AB}\operatorname{erfc}(z_*)|\le e^{-d_*^2}\le1.
\tag{13}
\]

The explicit residual is therefore

\[
\boxed{
\mathcal N_N=
\mathfrak C_N\left[
e^{\mathcal B_{\ge2}+g_1P_1P_{-1}}
\operatorname{erf}(z_*)\right],
}
\]
\[
\boxed{
I_N=\mathcal N_N+\overline{\mathcal E}_N,\qquad
\mathcal S_N^{\mathrm{all}}=\mathcal N_N+\mathcal Q_N,
\qquad
\log(1+\sup|\overline{\mathcal E}_N|)
=\log(1+\sup|\mathcal Q_N|)=o(N^2).
}
\tag{14}
\]

Thus \(I_N\), the unfiltered all-occupation saddle, and \(\mathcal N_N\) have the same lower and upper added-one native pressures. Their common value remains unknown.

The neutral current contains the original one-rank factor \(e^{g_1P_1P_{-1}}\). Adding its bounded endpoint restores exactly that factor before the separate one-rank Laguerre wall expansion. No auxiliary fourth-power rank or positive correlated norm is inserted.

There is a sharp limitation to this center resummation. With \(q=\operatorname{Re}(AB)>0\) and \(D=|A|^2-|B|^2\), its exact angular debit is

\[
\Delta_{\mathrm{ang}}
=\frac{\sqrt{4q^2+D^2}-2q}{4}.
\tag{15}
\]

On every actual shrinking-graph alphabet,

\[
0\le\Delta_{\mathrm{ang}}
\le\frac{|g_1|}{2}N^2\sinh(2\varepsilon_N)
=o(N^2).
\tag{16}
\]

Moreover, paired quantiles of the native even density
\((1+(4/5)\cos\theta)d\theta/(2\pi)\) obey \(P_1=P_{-1}\), so their angular debit is exactly zero. Their complete neutral gauge modulus retains rate greater than \(1/25>27/1000\). This is a modulus obstruction; it is not a lower bound for the signed neutral current or any original coefficient.

The same conclusion holds for every completed winding-one center contour with subquadratic logarithmic variation. Pointwise,

\[
\frac1{2\pi i}\int_{\mathcal C}
R(A\zeta+B/\zeta)\,\frac{d\zeta}{\zeta}
=\operatorname{wind}(\mathcal C,0)e^{AB}.
\tag{17}
\]

Its endpoint is bounded by the logarithmic contour variation. Such a contour can change only the controlled endpoint, not the neutral factor. All connecting arcs and ends must remain. Further gain must integrate the gauge-invariant neutral variable and scalar contacts coherently.

## Strict Pfaffian correction

The second route tested a genuinely different signed factorization at \(x=ir\). For

\[
c=i(r^{-1}-r),\qquad
A(z,w)=\frac{z-w}{z+w},\qquad
B_c(z,w)=\frac{z^2-w^2}{z^2+w^2+czw},
\]

the strict scalar pair is exactly \(x^{-1}A(z,w)B_c(z,w)\). The principal-value convolution \(A\) is bounded, and the strict thermal convolution \(B_c\) is trace class with operator norm \(r\). At the bare root their Schur Pfaffian products factor; at strict radius the second factorization fails.

The companion constructs the all-rank identity

\[
V_N[w]=\mathsf P_N[w]+\mathsf R_N[w],
\tag{18}
\]

where \(\mathsf P_N\) is the double-Pfaffian reference and \(\mathsf R_N\) is its complete source-dependent correction. Both use the same principal-value prescription for their introduced antipodal poles; those poles cancel in their sum. Odd ranks use bordered Pfaffians. The original index is

\[
I_N=(1-x)^{1-N}e^{-G}x^{-N(N-1)/2}
\mathbb E_Z V_N[w(\,\cdot\,;Z)],
\tag{19}
\]

with every original source field retained. Canonical extraction precedes the Gaussian average.

The correction is already essential at fixed rank four:

\[
V_4[1]=\frac{x^6(1-x)^4}{(x;x)_4},
\qquad
\mathsf P_4[1]=-\frac{x^3}{(1+x)(1-x^2)},
\]
\[
(1-r^4)V_4[1]\longrightarrow1,
\qquad
\mathsf P_4[1]\longrightarrow\frac{1+i}{4}.
\tag{20}
\]

A multiplicative scalar normalization still gives the wrong first-mode response: the normalized original response tends to zero, while the normalized reference response tends to two. An additive source-independent quartet correction fixes neither the full source nor the higher contact response. For \(w=e^{az^2+bz^{-2}}\),

\[
\boxed{
[ab]\mathsf R_4[w]=2+O(\delta).
}
\tag{21}
\]

The native physical \(g_2\) is nonzero. Consequently the correction after subtracting its scalar value is not \(o(1)\) on any fixed source bidisc. The full signed correction has been retained, not discarded on the strength of a factor \(c=O(\delta)\) in the four-point Wick defect.

Equations (20)–(21) rule out the bounded free reference and its source-independent quartet repair as replacements for the actual conditional current. They do not prove a physical quadratic-pressure lower bound, nor exclude a future coherent source-dependent resummation of \(\mathsf R_N\).

## Complete transverse extraction on the contact cycle

The independent route [poisson-hook-period.md](poisson-hook-period.md) eliminates the whole original \((u,v,p)\) coefficient period before gauge modulus. Its finite polynomial has a legal exact lift to the contact cycle. This compatibility concerns the whole unweighted period; it does not move a partial transverse phase region.

For \(B,C\ge0\), \(D\ge-\min(B,C)\), put \(H=B+C+D\). Define

\[
\zeta_m(\mathcal P,x)
=-\frac{1-x^m}{m}(P_mP_{-m}-1),\qquad 1\le m\le H.
\]

Let \(\mathfrak P_{\boldsymbol\zeta}\) be the finite falling-factorial functional, and let \(h_j,e_j\) be the complete and signed reciprocal-series polynomials from that source. The full insertion is

\[
\mathcal Q_{B,C,D}(\mathcal P;x)=
\mathfrak P_{\boldsymbol\zeta(\mathcal P,x)}
\sum_{k=\max(0,-D)}^{\min(B,C)}
x^k h_{k+D}h_k e_{B-k}e_{C-k}.
\tag{21a}
\]

The exact complete three-charge period is

\[
\begin{split}
C_{N;B,C,D}(x)
={}&(1-x)x^{-N(N-1)/2}
\sum_{\ell=1}^N\frac{(-1)^{N-\ell}}{\ell!}
\sum_{\substack{L_a\in\{1,2,3,4\}\\\sum_aL_a=N}}\\
&\quad\times\int_{\prod_a A_{L_a}}
\det\left[\frac1{1-x^{L_a}z_a/z_b}\right]
\mathcal Q_{B,C,D}(\mathcal P;x)
\prod_a\frac{dz_a}{2\pi iz_a}.
\end{split}
\tag{21b}
\]

There is no \(e^{-G}\) outside (21b): the original SU subtraction remains inside \(P_mP_{-m}-1\), and the entire regular-source extraction has already been performed. At each fixed canonical rank and physical grade, (21a) is a finite symmetric Laurent polynomial on the particle annulus. Its substitution on every fused alphabet preserves the complete residue-Stokes incidence and all terminal integrals. No Gaussian interchange is used.

The formula holds for arbitrary neighboring transverse charges, not only the diagonal hook sector, and remains an exact finite identity when \(H\asymp N^2\). It supplies no uniform bound on the polynomial at that scale. The fourth extraction is still

\[
c_N(A,B,C,D)=[x^A]\,C_{N;B,C,D}(x).
\tag{21c}
\]

On the remainder of the scalar circle, retain the entire original scalar/gauge representation from the transverse source. An individual prefix term is not a separate holomorphic scalar coefficient function across moving faces. No original hard gauge or radial mask is inherited by (21b).

This is an alternative exact order for the whole original period. It is not an extraction theorem for a separately phase-restricted neutral or endpoint term in (14), (22), or (23). In particular, those nonholomorphic boundary functions and external phase indicators are not inserted into the finite polynomial theorem.

## Fixed-step boundary-energy limitation

A bounded continuation kept the true saddle \(S(w)\), all source modes, and the complete scalar boundary-mode lower bound at the legal fixed graph size \(\varepsilon=1/10\). It did not assign the earlier frozen cusp to the occupation sum.

The companion constructs one explicit strictly positive even density with \(p_1=3/5\), \(p_2=7/100\), and an exact four-periodic background. It is an admissible all-singleton profile in the complete occupation domain, and its actual saddle indicator is active. Let \(T_m=\int z(\theta)^m\,d\rho(\theta)=\int z(\theta)^{-m}\,d\rho(\theta)\). The complete boundary-energy relaxation is

\[
\begin{split}
\mathcal F_{\mathrm{bdry}}(\rho)
={}&\operatorname{Re}\sum_{m\ge1}\frac{g_mT_m^2}{m}\\
&-\sum_{m\ge1}\frac{1-\cos(m\pi/2)}m
\left[
(1-\tanh(m\varepsilon))(\operatorname{Re}T_m)^2
+(\coth(m\varepsilon)-1)(\operatorname{Im}T_m)^2
\right].
\end{split}
\tag{21d}
\]

This includes both the exterior/interior energy and the harmonic minimum on the annulus, with every boundary mode retained. A new exact rational interval certificate, with complete source and energy tails, proves at the native \(t=1/4\) phase

\[
\boxed{\mathcal F_{\mathrm{bdry}}(\rho)>\frac{299}{10000}>
\frac{27}{1000}.}
\tag{21e}
\]

Thus this boundary-energy relaxation alone cannot establish the requested cap at that fixed step. The true annular charge energy is larger than its harmonic minimum and may supply the missing amount, which exceeds \(29/10000\) on this profile. The calculation gives no upper bound on that excess energy, no lower bound for the actual contour integrand, and no signed-current lower bound. It does not rule out the complete fixed contour or other step sizes.

The certificate in [fixed-prefix-certificate.py](../tmp/fixed-prefix-certificate.py) treats one profile and one step, using rational outward intervals and analytic infinite tails. It is a new bounded calculation rather than a parameter scan or a rerun of an old proof.

## Entire outside current

Let \(\mathfrak Q_N\) denote the union of the two complete quarter arcs in (1). On the same original four-fugacity torus, the exact full decomposition is

\[
\boxed{
I_N=
\mathbf1_{\mathfrak Q_N}\mathcal N_N
+\mathbf1_{\mathfrak Q_N^c}I_N
+\mathbf1_{\mathfrak Q_N}\overline{\mathcal E}_N.
}
\tag{22}
\]

All transverse phases in \(\mathfrak Q_N\), and the entire scalar-phase complement, remain. If an already proved whole-index phase region is removed, use its original contribution directly; do not push its external indicator through a new contour. For example, let \(\mathfrak T(c)\subset\mathfrak Q_N\) be the saved whole-current phase sublevel with cap \(c\). Then

\[
I_N=
\mathbf1_{\mathfrak Q_N\setminus\mathfrak T(c)}\mathcal N_N
+\mathbf1_{\mathfrak Q_N^c}I_N+\mathcal A_N,
\]
\[
\mathcal A_N=
\mathbf1_{\mathfrak T(c)}I_N+
\mathbf1_{\mathfrak Q_N\setminus\mathfrak T(c)}
\overline{\mathcal E}_N,
\qquad
\limsup_NN^{-2}\log(1+\sup|\mathcal A_N|)\le c.
\tag{23}
\]

This is an exact phase partition on the original torus. It is not an analytic continuation of the nonholomorphic error-function factor.

Zero raw pressure still pays the original four-charge Cauchy cost. At
\(\alpha_*=(1,544/3375,544/3375,0)\), that cost is
\((1088/3375)\log4\). The saved allowance above it exceeds \(27/1000\). The complete zero-pressure families (10) and (14) therefore remain below gravity after the same full charge Gaussian completion; for \(\kappa\ge64\), the bound \(3\log^24/(4\kappa)<3/(2\kappa)\) leaves a gap greater than \(57/16000\). This is a statement about these error families, not an evaluated entropy rate for the retained neutral current.

## Remaining target

The completed new signed result is the entire nonneutral center-family cancellation, with its explicit neutral residual and exact all-phase scope on both quarter arcs. The strict Pfaffian calculation identifies a source-dependent thermal contact that any proposed free resummation must retain. The finite whole-transverse-period lift provides an exact coefficient-first interface for future coherent occupation sums; its macroscopic polynomial and fourth extraction remain unevaluated. The bounded fixed-step check shows that the full annular charge energy, or further signed cancellation, is needed beyond its boundary-mode relaxation at \(\varepsilon=1/10\).

The native neutral current in (14), equivalently the original native index and the full one-rank wall current, is still unbounded below the required \(27/1000\) allowance. The full outside-phase current in (22)–(23) is unchanged. No conclusion about the universal entropy equality follows from this batch.
