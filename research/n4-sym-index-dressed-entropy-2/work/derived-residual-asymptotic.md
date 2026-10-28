# Signed rate of the complete trace-moment incidence sector

Date: 2026-10-28. Twelfth analytic batch. Status: an evaluated growing-rank derived residual and its complete complementary current, using the input-pinned ordinary-core amplitude at its recorded evidence status; new deductions await independent review. The entry and eleventh continuation were reread in full. No numerical study, report edit, commit, or delegation was used.

All \(N-1\) scalar trace moments
\[
H_k=\operatorname{Tr}(X^kY),\qquad 1\le k\le N-1,
\tag{1}
\]
can be imposed simultaneously, with every Koszul homology group retained, without removing the full positive signed entropy on a strict unequal ordinary-core family. The resulting actual derived incidence sector has an original coefficient within bounded distance of its intensive target whose magnitude is at least
\[
\boxed{c_bN^{-3}e^{(N^2-1)S(b)}.}
\tag{2}
\]
Both original local rates equal \(S(b)\). The entire complementary Euler current inside the saved complete \(E=H_2\) divisor has the same evaluated rate and an explicit nonzero multiplier. Neither current is defined by omitting a Tor group.

The theorem applies both to the genuine simultaneous Koszul complex on the original collision/normal kernel and to an actual assembly of the two saved internal residual modules. These have identical completed Euler arrays; no quasi-isomorphism or spectral-sequence degeneration between them is asserted. The charge-preserving transgression transports the result to its actual single-cokernel pullback with zero-rate error.

This is a new rate statement for a growing-rank incidence sector and its completed complement. It uses an original-index region whose amplitude was already known. It does not enlarge that region or evaluate the unresolved benchmark or small-density remainder.

## Intensive target

Use \(x=x_1\), \(u=x_2\), \(v=x_3\), and the original relation \(q=xuv/p\). Fix
\[
J\Subset(0,2/3),\qquad
b=b^{\beta,\eta}
=\beta(\eta,1-\eta/2,1-\eta/2,1),
\quad \eta\in J,\quad b_q=\beta,
\tag{3}
\]
with \(\beta>0\) sufficiently small and fixed before the rank limit. In particular \(|x|=e^{-\eta\beta}<1\) is fixed independently of rank.

The input-pinned [ordinary-core coefficient theorem](../../n4-sym-index-dressed-entropy/work/quantitative-core-coefficient.md), at commit fa83ee2114784bf15feb4deebdc192b9a7d71d37, gives a unique formal maximum in each of two conjugate physical phase charts and a strict complementary phase gap. Its exact finite-dimensional quantities are
\[
w_*(b)=\frac{\theta_*(b)+ib}{2\pi},\quad
P(b)=\operatorname{Re}\mathcal F(w_*(b)),\quad
\alpha(b)=-\nabla_bP(b),\quad
S(b)=P(b)+b\cdot\alpha(b),
\tag{4}
\]
\[
\mathcal F(w)=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau},
\qquad
\tau=\Delta_1+\Delta_2+\Delta_3-\sigma-1.
\tag{5}
\]
Write \(\alpha(b)=(a,B,B,0)\). This is an ordinary maximizing core, and its already established index rate is \(S(b)=\widehat s_{\rm dress}(\alpha(b))\).

For \(L=N^2-1\), the complete gauge-integrated input is
\[
\mathcal I_N(e^{-b+i\theta})
=N e^{L\mathcal F((\theta+ib)/(2\pi))}(1+r_N(\theta)),
\qquad
|r_N|\le\varepsilon_\beta+C_b e^{-c_bN},
\tag{6}
\]
on the two surviving charts, where \(\varepsilon_\beta=O(e^{-\gamma/\beta})\). The negative phase Hessian satisfies
\[
\operatorname{Re}H(b)>0,\qquad
\kappa(b)=
\left(\frac{\det\operatorname{Re}H(b)}{|\det H(b)|}\right)^{1/2}
=\frac34+O(\beta).
\tag{7}
\]
Every physical mode and the original \(SU(N)\) subtraction is already included in this input.

The recorded formal expansion on the compact path, with \(\sigma_\beta=\pi/(\sqrt3\beta)\), gives
\[
\begin{aligned}
D(\alpha(b))=2B&=\sigma_\beta^3+O_J(\sigma_\beta^2),\\
S(b)&=\frac{\pi\sqrt3}{2}\sigma_\beta^2+O_J(\sigma_\beta),\\
a-B&=\frac{\pi\sqrt3}{4\beta}(2/3-\eta)+O_J(1).
\end{aligned}
\tag{8}
\]
The last line is the unequal-charge derivative in the pinned [plateau approach](../../n4-sym-index-dressed-entropy/work/plateau-approach.md), equation (12); its leading action gives the first two lines. Thus sufficiently small fixed \(\beta\) ensures
\[
a-B>1,\qquad S(b)>0
\tag{9}
\]
uniformly for \(\eta\in J\). These formal expansions are not a substitute for the full-contour input (6).

## Actual retained module

Let \(M_N\subset H_Q(C_N)\) be the saved joint collision/normal ideal with small-collision cutoff \(N/14\), allowed Levi dimension \(N^2/24\), and complete normal cutoff \(\lfloor N^2/10\rfloor\). This is the actual ideal of [macroscopic-collision-geometry.md](macroscopic-collision-geometry.md), not a sum of localized Euler factors.

Use the full odd action \(\delta\) and fine-positive sector:
\[
M_N^+=(M_N)_{\nu>0},\quad \nu=n_1+n_3,\quad
K_N=\ker(\delta:M_N^+\to M_N^+),\quad
F_N=\operatorname{sch}M_N^+.
\tag{10}
\]
The complete homotopy gives
\[
\operatorname{sch}K_N=\frac{F_N}{1-u}.
\tag{11}
\]
The inverse has its original positive-charge completion. The omitted fine-zero character \(Z_N=\operatorname{sch}(M_N)_{\nu=0}\) is supported on \(a_1=a_3\).

Every \(H_k\) is a closed even invariant of charge
\[
\mu_k=(k,1,0,0).
\tag{12}
\]
It preserves \(M_N,M_N^+,K_N\), and \(\delta H_k=0\). These multipliers are zero-mode scalar traces, but their coefficient modules remain those of the complete double-jet complex. No derivative or current mode is removed.

## Genuine simultaneous intersection and exact complement

Define the full finite Koszul complex
\[
\mathbb K_N=K_N\otimes\Lambda(\varepsilon_1,\ldots,\varepsilon_{N-1}),
\qquad d\varepsilon_k=H_k,\qquad
\operatorname{wt}\varepsilon_k=X^{\mu_k},
\tag{13}
\]
with odd exterior parity, and let
\[
\mathbb U_N=H_\bullet(\mathbb K_N).
\tag{14}
\]
Every original charge piece is finite. All Koszul degrees \(0,\ldots,N-1\), multiplication annihilators, and higher Tor groups remain.

For \(N\ge3\), the original complete \(E\)-complex is the subcomplex
\[
\mathbb D_{E,N}=K_N\otimes\Lambda(\varepsilon_2),
\qquad d\varepsilon_2=E=H_2.
\tag{15}
\]
Define its entire complementary current by the actual quotient complex
\[
\mathbb W_N
=\Pi H_\bullet(\mathbb K_N/\mathbb D_{E,N}).
\tag{16}
\]
The quotient keeps its full induced differential. The short exact sequence of complexes gives
\[
\boxed{
\operatorname{sch}H_\bullet(\mathbb D_{E,N})
=\operatorname{sch}\mathbb U_N+\operatorname{sch}\mathbb W_N.}
\tag{17}
\]
This is an exact Euler decomposition into two actual homology spaces, not an asserted direct-sum decomposition of \(H_\bullet(\mathbb D_{E,N})\).

Put
\[
P_N(x,u)=\prod_{k=1}^{N-1}(1-x^ku),\qquad
A_N=\frac{P_N}{1-u},\qquad
C_N^{\rm ins}=\frac{1-x^2u-P_N}{1-u}.
\tag{18}
\]
Finite-graded Euler invariance gives exactly
\[
\boxed{
\operatorname{sch}\mathbb U_N=A_NF_N,\qquad
\operatorname{sch}\mathbb W_N=C_N^{\rm ins}F_N.}
\tag{19}
\]
Their sum includes both \(K_N/EK_N\) and its shifted odd multiplication annihilator.

## The saved internal residual

Let
\[
V_N=H_\bullet(\mathbb D_{E,N})
=(K_N/EK_N)\oplus
\Pi\operatorname{Ann}_{K_N}(E)\langle\mu_2\rangle.
\tag{20}
\]
The [derived-component theorem](divisor-derived-component.md) gives actual modules
\[
\mathcal T_N^{\rm int}=\operatorname{Tor}_{gD}V_N,\qquad
\mathcal R_N^{\rm int},\qquad
V_N^{\rm res}=\mathcal T_N^{\rm int}\oplus\mathcal R_N^{\rm int},
\tag{21}
\]
where
\[
g=\operatorname{Tr}X^2,\qquad
D=g(\operatorname{Tr}X^4-g^2/N)-(\operatorname{Tr}X^3)^2.
\]
It proves
\[
\operatorname{sch}V_N^{\rm res}=\operatorname{sch}V_N
\tag{22}
\]
by removing an actual paired subquotient with identically zero signed coefficients. The first residual retains all elementwise \(gD\)-torsion, with no exponent bound. The second retains its first-order annihilator \(g^2H_1D\). Both are annihilated by \(E\).

For \(J_N^{\rm mom}=\{1,\ldots,N-1\}\setminus\{2\}\), form
\[
\mathbb L_N^{\rm res}
=V_N^{\rm res}\otimes
\Lambda(\varepsilon_k:k\in J_N^{\rm mom}),
\qquad d\varepsilon_k=H_k,
\tag{23}
\]
\[
\mathbb U_N^{\rm res}=H_\bullet(\mathbb L_N^{\rm res}),\qquad
\mathbb W_N^{\rm res}
=\Pi H_\bullet(\mathbb L_N^{\rm res}/V_N^{\rm res}).
\tag{24}
\]
Exterior degree zero is the indicated subcomplex. Every \(H_k\) preserves the saved torsion, the \(\delta_2\)-kernel, and the two paired copies: it is even, central, and \(\delta_2H_k=0\). Tensoring with the finite free Koszul complex preserves the exact sequences of that construction. Its paired contribution remains coefficientwise zero. Therefore
\[
\boxed{
\operatorname{sch}\mathbb U_N^{\rm res}
=\operatorname{sch}\mathbb U_N,\qquad
\operatorname{sch}\mathbb W_N^{\rm res}
=\operatorname{sch}\mathbb W_N.}
\tag{25}
\]

There is an essential distinction: applying the remaining Koszul differential to \(V_N=H_\bullet(\mathbb D_{E,N})\) need not give the final homology of (13). Higher spectral-sequence differentials can remain. Equation (25) is a completed Euler identity between actual spaces. The genuine total complex (13) and the residual assembly (23) are both kept; neither a degeneration nor a quasi-isomorphism is claimed.

## Full-rank analytic insertion

On the strict physical contour (3), the entire growing product has the nonzero analytic limit
\[
P_\infty(x,u)=\prod_{k\ge1}(1-x^ku)=(xu;x)_\infty.
\tag{26}
\]
It converges uniformly with every fixed derivative on a fixed neighborhood of that whole torus. Indeed
\[
\log P_\infty
=-\sum_{m\ge1}\frac{u^mx^m}{m(1-x^m)}
\tag{27}
\]
converges absolutely there. Derivatives are controlled by convergent sums with polynomial factors in \(k\). The finite-product tail is \(O_b(e^{-b_1N})\). Hence
\[
A_N\longrightarrow
A_\infty=\frac{P_\infty}{1-u}\ne0
\tag{28}
\]
uniformly, including its Gaussian-scale derivatives. This treats all \(N-1\) constraints directly.

The entire complementary insertion has limit
\[
C_\infty^{\rm ins}
=\frac{1-x^2u-P_\infty}{1-u}.
\tag{29}
\]
Its nonvanishing at the saddle follows from a complete small-temperature estimate. Choose a conjugate branch with \(x_*,u_*\to\zeta\), where \(\zeta^3=1\) and \(\zeta\ne1\), and write
\[
x_*=\zeta e^{-\beta\lambda_\beta},\qquad
u_*=\zeta e^{-\beta\mu_\beta}.
\tag{30}
\]
The pinned phase expansion supplies bounded limits with
\[
\operatorname{Re}\lambda_\beta=\eta,\quad
\operatorname{Re}\mu_\beta=1-\eta/2,\quad
|\operatorname{Im}\lambda_0|=(4/3-\eta)/\sqrt3.
\tag{31}
\]
Splitting the exact series (27) into \(3\mid m\) and \(3\nmid m\) gives
\[
\boxed{
\lim_{\beta\downarrow0}\beta\log|P_\infty(x_*,u_*)|
=-\frac{\pi^2}{54}\operatorname{Re}\frac1{\lambda_0}
=-\frac{\pi^2\eta}
{54[\eta^2+(4/3-\eta)^2/3]}<0.}
\tag{32}
\]
This limit is uniform for \(\eta\in J\).

For completeness, the terms \(m=3\ell\), multiplied by \(\beta\), converge to \(-1/(9\lambda_0\ell^2)\). Their absolute values are bounded by a constant times
\(\ell^{-2}+\beta e^{-c\beta\ell}/\ell\); the second sum tends to zero and the first is summable. For \(3\nmid m\), split at \(m=\epsilon/\beta\), with a small fixed \(\epsilon>0\). Below that threshold the nontrivial root-of-unity factor separates the denominator from zero, giving \(O_J(\log(1/\beta))\). Above it, the modulus bound \(1-e^{-\eta\epsilon}\) and numerator decay give a bounded logarithmic sum. After multiplication by \(\beta\), both parts vanish. Summing \(\ell^{-2}\) proves (32) without truncating any physical mode.

In contrast,
\[
|1-x_*^2u_*|
\ge1-e^{-\beta(1+3\eta/2)}
\ge c_J\beta.
\tag{33}
\]
Thus \(P_\infty\) is exponentially small in \(1/\beta\), whereas the other term is at least linear in \(\beta\). Equation (29) is nonzero for every sufficiently small fixed \(\beta\). Both insertions therefore have nonzero leading amplitudes. The order of limits is fixed: choose \(\beta\), then let \(N\to\infty\).

## Complete signed coefficient amplitude

Let \(a_{N,0}\) be a nearest integer vector to \(L\alpha(b)\), and set
\[
a_{N,q}=a_{N,0}+qe_1,\qquad q=0,1.
\tag{34}
\]
For either \(M_N^{\rm ins}=A_N\) or \(M_N^{\rm ins}=C_N^{\rm ins}\), the uniform derivative estimate gives
\[
M_N^{\rm ins}(X_*e^{iu/\sqrt L})
=M_N^{\rm ins}(X_*)
\left[1+O_b(L^{-1/2}(1+|u|))\right].
\tag{35}
\]
The inherited two-chart calculation then yields
\[
\begin{aligned}
[X^{a_{N,q}}]M_N^{\rm ins}\mathcal I_N
={}&\frac{2NL^{-2}}{(2\pi)^2}
e^{LP(b)+b\cdot a_{N,q}}
\left|M_N^{\rm ins}(X_*)(\det H(b))^{-1/2}\right|\\
&\times\left[
\cos\Phi_{M,N,q}
+O_J(\varepsilon_\beta/\kappa(b))+o_b(1)
\right].
\end{aligned}
\tag{36}
\]
The two candidate phases differ by \(-\theta_{1,*}\), close to \(2\pi/3\) up to sign, so
\[
\max_{q=0,1}|\cos\Phi_{M,N,q}|
\ge\sqrt{\frac{1-|\cos\theta_{1,*}|}{2}}>c_J>0.
\tag{37}
\]

The possibly small value of \(P_\infty\) does not produce a hidden relative-error loss. On the local Gaussian neighborhood, (35) supplies the same nonzero multiplier to the leading integral and the pointwise \(r_N\) error. Their ratio is controlled by (7), with no division of a global multiplier maximum by its small saddle value. Outside that neighborhood the multiplier is bounded independently of rank and the inherited phase gap dominates it. No derivative of \(r_N\) is used.

For sufficiently small fixed \(\beta\), followed by sufficiently large rank,
\[
\boxed{
c_bN^{-3}e^{LS(b)}
\le
\max_{q=0,1}|[X^{a_{N,q}}]M_N^{\rm ins}\mathcal I_N|
\le C_bN^{-3}e^{LS(b)}.}
\tag{38}
\]
The successful offset can differ for the two insertions. Every phase region is included.

## Actual residual error and fine-zero support

Write \(\mathcal I_N=\operatorname{sch}M_N+\mathcal E_N^{\rm quot}\). The [scalar-separated quotient bound](scalar-divisor-quotient-pressure.md), at auxiliary transverse radius \(e^{-1/\sigma_\beta}\) and normal marker \(1/400\), gives
\[
\begin{aligned}
E_{\rm coll}(\alpha(b))
&\le\frac{12}{7}\sigma_\beta^2+O_J(\sigma_\beta),\\
E_{\rm norm}(\alpha(b))
&\le\frac{173}{120}\sigma_\beta^2+O_J(\sigma_\beta)+O(1).
\end{aligned}
\tag{39}
\]
These use the complete \(F_{\rm tr}(e^{-1/\sigma_\beta})\le10\sigma_\beta^2\), the saved cuts, and \(D(\alpha(b))\) from (8), including every zero-transverse off-block scalar. Comparison with \(S(b)\) gives
\[
\max(E_{\rm coll},E_{\rm norm})
\le S(b)-\tfrac12\sigma_\beta^2
\tag{40}
\]
after decreasing the fixed \(\beta\).

At the auxiliary radii \(|x|=r_N\to1\), \(|u|=t=e^{-1/\sigma_\beta}\), the complete absolute coefficient norms satisfy
\[
\|A_N\|_{\rm abs}\le\frac{(1+t)^{N-1}}{1-t},\qquad
\|C_N^{\rm ins}\|_{\rm abs}
\le\frac{1+r_N^2t+(1+t)^{N-1}}{1-t}.
\tag{41}
\]
Their logarithms are \(O_\beta(N)\). Consequently the strict quotient gap (40) persists after either full growing insertion, with the whole charge tail retained.

The fine-zero contribution must be checked separately. A monomial of \(P_N\) shifts \(a_1-a_3\) by
\[
0\le\sum_{k\in S}k\le N(N-1)/2.
\tag{42}
\]
The factor \((1-u)^{-1}\) leaves that difference unchanged, and \(1-x^2u\) adds at most two. Thus the multiplied fine-zero character is supported, after division by \(N^2\), in
\[
0\le(a_1-a_3)/N^2\le\tfrac12+o(1).
\tag{43}
\]
Condition (9) separates a fixed target neighborhood from this entire band. It is therefore exactly absent in those windows for all sufficiently large ranks.

Equations (19), (25), and (38)–(43) prove bounds of the form (2) for each of
\[
\mathbb U_N,\quad\mathbb W_N,\quad
\mathbb U_N^{\rm res},\quad\mathbb W_N^{\rm res}.
\tag{44}
\]
The complete supporting contour, bounded insertion, and strict quotient gap give the matching local upper bound. In the original rank-first, shrinking-window prescription,
\[
\boxed{
s_-^{\mathbb U}(\alpha(b))
=s_+^{\mathbb U}(\alpha(b))
=s_-^{\mathbb W}(\alpha(b))
=s_+^{\mathbb W}(\alpha(b))
=S(b),}
\tag{45}
\]
and the same equalities hold for both residual assemblies in (44).

This evaluates the complete sector and its entire complement. Equation (17) remains a signed Euler identity; the ordinary dimensions of its two terms are not substituted for their signed coefficients.

## Full-family transgression

The [actual two-extension interface](deep-torsion-pressure.md) gives an even original-charge-preserving map
\[
\partial_N:H_Q(x^{-1}\mathscr C_N)\longrightarrow H_Q(C_N)[2]
\tag{46}
\]
whose kernel and cokernel have zero ordinary-dimension local rate uniformly on compact intensive sets, and zero complete Gaussian rate. It commutes with every \(H_k\).

Take the actual pullback \(\widehat M_N=\partial_N^{-1}(M_N)\), pass to its fine-positive \(\delta\)-kernel, and retain the previously controlled kernel obstruction. Apply (13) to the induced map \(\widehat K_N\to K_N\). Every exterior subset produces a translation
\[
\mu_S=\sum_{k\in S}(k,1,0,0),\qquad
0\le\mu_{S,1}/N^2<1/2,\qquad
0\le\mu_{S,2}/N^2\le1/N.
\tag{47}
\]
There are \(2^{N-1}=e^{O(N)}\) terms. The cone spectral sequence bounds the new kernel and cokernel dimensions by the corresponding translated old errors. All translated intensive centers stay in a fixed compact set. Hence
\[
\boxed{\text{The full moment-Koszul transgression error has zero local rate.}}
\tag{48}
\]
The same holds for the quotient-complex complement (16). No exactness of a Tor functor is assumed.

For the complete Gaussian norm, translation changes its intensive center by \(\mu_S/N^2\). The old error bound is uniform on the compact set (47), and summing \(e^{O(N)}\) translated norms preserves zero rate. Every exterior degree is included.

The saved internal cancellation may then be performed on the pulled-back \(E\)-module. Its exact Euler identities give residual assemblies as in (21)–(25). It is unnecessary, and unjustified, to claim that taking \(gD\)-torsion commutes with transgression: compare the full complexes first, then use the exact internal cancellation on each side.

Thus (45) also holds for the corresponding actual single-cokernel pullbacks. This supplies the precise common-density interface with the reflected-plus-torsion presentation. It does not identify an incidence sector with the reflected quotient alone or with canonical scalar-base torsion alone.

## Complete tail and geometric meaning

For the physical grade \(j(a)=2(a_1+a_2+a_3)+3a_4\), one has \(j(\varepsilon_k)=2(k+1)\). For every \(\tau>0\),
\[
\prod_{k=1}^{N-1}(1+e^{-2\tau(k+1)})
\le\prod_{k\ge1}(1+e^{-2\tau(k+1)})<\infty.
\tag{49}
\]
Also \(\dim V_N^{\rm res}\le\dim V_N\) coefficientwise, by its exact torsion/paired/quotient construction. The original cochain dimension bound therefore supplies a complete exponential charge-tail bound for every space in (44), with no growing-rank loss beyond (49).

The four-charge Gaussian recovery theorem consequently applies: their rank-first, strong-localization Gaussian limits equal \(S(b)\). No fixed-strength Gaussian pressure is identified with the unsmoothed entropy.

Every \(H_k\) is null-homotopic on (13), by exterior multiplication by \(\varepsilon_k\). Thus every group in (14), and likewise the complete residual incidence assembly in (24), is annihilated at first order by all moments (1). Cayley–Hamilton and \(\operatorname{Tr}Y=0\) imply the same for every \(\operatorname{Tr}(f(X)Y)\), with \(f\) polynomial.

Over a regular scalar \(X\), the traceless powers \(X,\ldots,(X^{N-1})^0\) span its full centralizer. The equations (1) say
\[
Y\in(\mathfrak g^X)^\perp=[X,\mathfrak g].
\tag{50}
\]
This includes the nonreductive centralizer of a regular nilpotent scalar; no Levi replacement is made. At a nonregular scalar the moment rank can drop, and the higher Koszul groups are retained precisely there. The equations are zero-mode incidence conditions, not a truncation of the coefficient complex's derivative modes.

The underlying coefficient modules still come from the actual macroscopic collision/normal ideal. Equation (45) therefore gives an intensive quadratic-charge witness in a complete collision-supported derived incidence sector, beyond nonemptiness after spectral localization. It does not give a quadratic-charge witness for the earlier paired zero-Euler component or separate the rates of the two internal residuals.

## Remaining density

The decisive condition is the fixed strict radius \(|x|<1\). It makes the full growing insertion converge, with its derivatives, to a nonzero analytic function. No fixed moment-degree cutoff was used.

At a scalar-dressed boundary, the same product has scalar shifts of order \(N^2\), as (42) shows. The strict-contour lower argument does not pass to that boundary. Neither unresolved target, nor the individual reflected and deep-torsion rates, is evaluated here.

The new evaluated statement is (45), together with its complete quotient-complex complement (16), actual residual realization (24), and charge-preserving pullback (48), within the already controlled ordinary-core region. Every Tor, annihilator, and quotient-complex term of these constructions remains.

## Source

* The input-pinned [quantitative-core-coefficient.md](../../n4-sym-index-dressed-entropy/work/quantitative-core-coefficient.md), commit fa83ee2114784bf15feb4deebdc192b9a7d71d37, supplies the full signed two-chart amplitude, phase gap, and adjacent-charge noncancellation. Its recorded evidence status is inherited.
* The pinned [plateau-approach.md](../../n4-sym-index-dressed-entropy/work/plateau-approach.md) supplies the formal phase and unequal-charge expansions.
* [scalar-divisor-spectral-bound.md](scalar-divisor-spectral-bound.md) supplies the full \(\delta\)-homotopy and both endpoints of the original \(E\)-complex.
* [divisor-derived-component.md](divisor-derived-component.md) supplies the actual internal torsion, paired component, and residual used in (21)–(25).
* [scalar-divisor-quotient-pressure.md](scalar-divisor-quotient-pressure.md) supplies the complete actual quotient estimate in (39)–(41).
* [deep-torsion-pressure.md](deep-torsion-pressure.md) supplies the charge-preserving two-extension and its zero-rate errors; (46)–(48) extend it to every exterior degree of the growing family.

The infinite-product limit, complete complementary nonvanishing, growing-rank error transfer, and actual sector rates are analytic deductions. No unsigned observable, reduced incidence variety, or DT invariant replaces the original signed completion.
