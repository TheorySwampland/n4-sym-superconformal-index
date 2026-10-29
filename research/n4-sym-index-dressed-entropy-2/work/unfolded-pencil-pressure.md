# Unfolded theta-pencil pressure

Date: 2026-10-28. Fifteenth analytic batch, starting from `e8f2f40`. Status: an exact genus-two completion of every regular critical theta polygon, a nonzero coupled smoothing coefficient, and a quantitative all-root family at the current selected regulator for every retained compact/transition soft character, and an exact leading source/normal divisor cancellation on the stated ordinary family. The complete nearby proper-trace pressure remains unresolved. New derivations await independent review.

The nearby-parameter existence gap is now closed for the stated soft directions. The complete cyclic theta series is a genus-two theta function. One scalar odd-theta condition makes its full balanced Hirota defect vanish, and an exact four-factor formula relates that condition to the actual standard eigenvalue. A quantitative scalar argument solves the condition at the unchanged selected physical flavour. The result keeps all original roots, the complete translated cycle, and its contact and repeated-root members.

This does not estimate the complete normal residue density or prove that the constructed families exhaust the nearby generic target fiber. The original index is now a complete proper trace by the parallel [coherent-complement theorem](coherent-bethe-complement.md); assigning one family an independent contribution still requires the entire cluster at its intersections and ends. No pressure improvement for that trace or for the four-charge coefficient envelope is claimed here.

A further divisor calculation shows why the large kernel multiplicity is not itself the obstruction. On the stated ordinary stratum, after exact finite translation descent, the full gamma divisor and the full normal adjugate divisor agree when the character order exceeds two and the family has generic corank one. Their ratio is constant on the primitive elliptic base. This is the leading quadratic density, not the entire first-normal-jet residue form; the constant and that jet still require quantitative bounds.

## Actual normalization and input

Keep the already selected common regulator from [the complete standard theorem](soft-regulator-pressure.md):

\[
\tau=-\frac5{24}+\frac{iQ\delta}{2\pi},\qquad
\alpha_0=-\frac{17}{36}+\frac{i\delta}{4\pi},\qquad
\delta=\frac{2\log4}{2Q-1},
\]
\[
\alpha_* =\alpha_0+1/Q,\qquad
\widetilde\alpha_N=\alpha_*+t_N,\qquad
T=144Q,\qquad Q\asymp\log^2N,\quad Q\nmid N.
\tag{1}
\]

The final real shift satisfies \(|t_N|\le e^{-2E_N}/(CN^4T^2)\), with \(E_N=O(\log^7N)\) and the fixed sufficiently large constant from that theorem. The selected phase need not be torsion. No new phase is chosen. The complete isolated standard determinant and source estimates remain inputs.

For a standard subgroup \(H\) of order \(N\), write

\[
L_H=\omega(\mathbb Z+\sigma\mathbb Z),\qquad
Y=\operatorname{Im}\sigma,\qquad
|\omega|\asymp(NY)^{-1/2}.
\]

For an actual nontrivial character use its exact dual data

\[
\eta=u_0\sigma-v_0,\qquad \kappa=2\pi i u_0,
\qquad z=u/\omega,\quad \beta=\alpha/\omega,
\qquad \lambda_\chi=2\pi i\omega\Lambda_\chi.
\tag{2}
\]

The complete \(\Lambda_\chi\) includes every winding and alias term. The original grouped standard residue normalization remains \(\mathcal B_H=(-1)^{N-1}\mathcal Z_H/\prod_{\chi\ne1}\Lambda_\chi\), with the full gamma numerator \(\mathcal Z_H\).

## Exact all-root genus-two family

Define

\[
q_j(z)=e^{j\kappa z}\theta_1(z+j\eta;\sigma),
\]
\[
\boxed{Q(a,\rho;z)=\sum_{j\in\mathbb Z}
a^j\rho^{j(j-1)/2}q_j(z).}
\tag{3}
\]

Every \(q_j\), with the common original Gaussian restored, is a section of the same original degree-\(N\) line bundle. For small \(|\rho|\), the series converges and is never the zero section. Its full Abel class is fixed, so the original SU representative is obtained by the usual common translation. All \(N\) roots are retained.

With \(a=e^{2\pi iW}\), \(\rho=e^{2\pi i\tau_2}\), set

\[
\Omega=\begin{pmatrix}\sigma&\eta\\\eta&\tau_2\end{pmatrix},\qquad
Z=\binom{z}{W-\tau_2/2+u_0z},\qquad
V=\binom{\beta}{u_0\beta}.
\tag{4}
\]

The [exact completion proof](../tmp/second-order-theta-unfolding.md) identifies (3) with one odd genus-two theta function \(\theta(Z\mid\Omega)\). The physical flavour shifts are exactly \(Z\mapsto Z\pm V\). For small nonzero \(\rho\), all ten even theta constants are nonzero, so this principally polarized surface is a smooth genus-two Jacobian.

If one odd theta function vanishes at \(V\), then \(V=i(P)-i(W_0)\) for a point \(P\) on the genus-two curve and a Weierstrass point \(W_0\). On its theta divisor the translated factors have full divisors

\[
D_V=[W_0]+[\iota P],\qquad D_{-V}=[W_0]+[P],
\qquad D_{2V}=2[\iota P],\qquad D_{-2V}=2[P].
\tag{5}
\]

Their balanced ratio has zero divisor and trivial automorphy; evaluation at another Weierstrass point makes it \(-1\). Thus

\[
\boxed{Q(z+2\beta)Q(z-\beta)^2
+Q(z-2\beta)Q(z+\beta)^2=0\quad\text{whenever }Q(z)=0.}
\tag{6}
\]

Equation (6) is the entire cleared physical Bethe row, including its self-factor. The equality holds on the full theta divisor and hence on the finite-flat original root divisor, with multiplicities. At every regular member it gives the original meromorphic equations \(A_i=1\). Contact and multiple-root members stay in the cleared family; no isolated residue is assigned to them by (6).

## Exact scalar and coupled coefficient

There are four regular scalar conditions at the degeneration. With standard Jacobi functions \(\theta_s\), \(s=1,2,3,4\), let

\[
h=e^{\kappa\beta/2+\pi i b_s^*},\qquad
b_1^*=0,\quad b_2^*=b_3^*=b_4^*=1/2,
\]
\[
\boxed{\Phi_s(\beta,\rho)=
\sum_{n\ge0}\rho^{n(n+1)/2}
\left[h^{2n+1}\theta_s(\beta+(n+1/2)\eta)
+h^{-(2n+1)}\theta_s(\beta-(n+1/2)\eta)\right].}
\tag{7}
\]

This is the corresponding odd genus-two theta function after removing its nonzero \(\rho^{1/8}\) factor. Write \(\Phi_s=f_{s,0}+\rho f_{s,1}+\rho^3f_{s,2}+\cdots\); in particular there is no \(\rho^2\) coefficient. The exact sufficient condition for (6) is \(\Phi_s=0\), independent of the family parameter \(a\).

Put \(r=e^{\kappa\beta}\), \(\epsilon_1=-1\), and \(\epsilon_2=\epsilon_3=\epsilon_4=1\). The new exact spectral factorization is

\[
L_s=\theta_s(\beta-\eta/2)-\epsilon_s r\theta_s(\beta+\eta/2),
\]
\[
\boxed{\lambda_\chi=
\frac{2\pi}{r^2\theta_1(2\beta)\theta_1(\eta)}
\prod_{s=1}^4L_s.}
\tag{8}
\]

It follows by comparing the four roots and leading coefficient of the quartic \(r^2\lambda\), using the exact degree-six pencil identity. At every regular critical flavour exactly one factor vanishes. Since \(f_{s,0}=h^{-1}L_s\), there is an explicit nonzero holomorphic unit

\[
\lambda_\chi=U_sf_{s,0},\qquad
U_s=\frac{2\pi h\prod_{j\ne s}L_j}
{r^2\theta_1(2\beta)\theta_1(\eta)}.
\tag{9}
\]

The equality retains the full multiplicity of the spectral zero.

At \(f_{s,0}=0\), an exact degree-four theta identity gives

\[
\boxed{f_{s,1}=
\frac{\varsigma_s\theta_1(2\beta)\theta_1(\eta)^3}
{h^3\theta_s(\beta+\eta/2)^3}\ne0,
\qquad (\varsigma_1,\varsigma_2,\varsigma_3,\varsigma_4)=(-1,1,-1,1).}
\tag{10}
\]

Thus \(\Phi_s=0\) defines an actual analytic \(\rho=\rho_s(\beta)\) through every regular critical point, even if the eigenvalue has a multiple zero. The complete critical polygon has an exact nearby smoothing.

The [first-order all-root calculation](../tmp/nearby-theta-unfolding.md) wrote its raw row response as \(F_\rho=\Gamma_{\rm raw}J\). Equations (9)–(10) now determine

\[
\boxed{\Gamma_{\rm raw}=U_sf_{s,1}\ne0.}
\tag{11}
\]

When the character order is at least five, the primitive inverse pair is the only zero pair, and the actual hard block has been eliminated, its reduced mixed coefficient obeys

\[
\boxed{\gamma=-\Gamma_{\rm raw}/C_\eta^2\ne0,
\qquad C_\eta=\theta_1(\eta)/\theta_1'(0).}
\tag{12}
\]

The pair-only hypothesis is necessary for that interpretation of \(\gamma\). The scalar family itself does not eliminate any other zero character or its equation.

## Continuation at the selected physical flavour

The [quantitative companion](../tmp/selected-theta-continuation.md) proves the following direct statement. Throughout the compact and transition regimes, if an actual selected character satisfies

\[
|\lambda_\chi(\widetilde\alpha_N)|
\le e^{-C\{Y+\log(NT+e)\}},
\tag{13}
\]

then one equation \(\Phi_s(\widetilde\alpha_N/\omega,\rho)=0\) has a unique small solution in its stated scalar disk. No physical flavour is changed.

The proof reduces \(\beta\) to a quotient parallelogram while retaining the exact unit character phase. Hence all scalar analytic norms cost only \(e^{CY}\), even when the original \(\beta\) is large. The actual sample spacing and inherited torsion-centre clearance give

\[
\operatorname{dist}(\eta,\mathbb Z+\sigma\mathbb Z)\ge c\sqrt{Y/N},
\qquad
\operatorname{dist}(2\widetilde\alpha_N/\omega,\mathbb Z+\sigma\mathbb Z)\ge c/T.
\tag{14}
\]

The four-factor formula makes one \(f_{s,0}\) at most \(e^{CY}|\lambda_\chi|^{1/4}\). The off-critical form of (10) then gives

\[
|f_{s,1}|\ge e^{-CY}T^{-1}N^{-3/2}.
\tag{15}
\]

Rouché applied to the complete scalar series on \(|\rho|\le e^{-CY}\) proves (13). This argument uses no inverse normal Bethe determinant.

For every actual character in the inherited intrinsic soft set, put

\[
E_H=C_1\{T^2Y+T\log(NTY+e)\}.
\]

Its centre value is below \(c\sqrt{NY}e^{-E_H}\). The existing phase-shift bound transports this upper threshold to \(|\lambda_\chi(\widetilde\alpha_N)|\le Ce^{-E_H}\). Since \(E_H\) dominates the exponent in (13), every one of the at most \(T\) retained soft characters has a genuine selected-flavour solution parameter with

\[
\boxed{0<|\rho_{H,\chi}|
\le\exp[-E_H/4+C\{Y+\log(NT+e)\}],
\qquad Y\le576Q\log N.}
\tag{16}
\]

The strict positivity follows from the already established nonvanishing of the selected actual eigenvalue. The resulting degree-\(N\) family satisfies (6) at exactly the current regulator. Families obtained from different characters or characteristics may meet or coincide; (16) does not count them as disjoint components.

## Full cycle and second-order contact trace

The cyclic normalization satisfies \(\widehat q_{j+d}=\widehat q_j\), where \(d=\operatorname{ord}\chi\), and

\[
\mathcal Q(a,t)=\sum_{j\in\mathbb Z}
a^jt^{j(j-1)/2}\widehat q_j,
\qquad \rho=e^{\kappa\eta}t.
\]

Its exact projective return is \(a\mapsto t^da\), so the parameter curve is \(\mathbb C^*/t^{d\mathbb Z}\). In a node chart \(t=ab\), the series has only nonnegative powers of \(a,b\). Its central fiber is the entire translated \(d\)-cycle, of arithmetic genus one. Thus the exact scalar equation glues the whole cycle, rather than solving its projective-line edges independently.

At a simple critical zero, the inverse flavour path has explicit coefficients

\[
\beta(\rho)=\beta_c+\beta_1\rho+\beta_2\rho^2+\cdots,
\qquad
\beta_1=-\frac{f_1}{f_0'},\quad
\beta_2=-\frac{f_0''\beta_1^2/2+f_1'\beta_1}{f_0'}.
\tag{17}
\]

For the complete theta series with only the first flavour correction retained, every actual row has second-order residual

\[
A_i-1=-\lambda_\beta'(\beta_c)\beta_2J_i\rho^2+O(\rho^3).
\tag{18}
\]

The same scalar \(\beta_2\) cancels all these rows. For multiple spectral zeros the direct function \(\rho_s(\beta)\) remains analytic; no inverse flavour series is assumed.

A separate [complete second-order trace proof](../tmp/second-order-pencil-trace.md) retains the original contact product

\[
\mathcal P(u;\alpha)=\prod_{i<j}
\frac{\theta_1(u_{ij}+2\alpha;\tau)\theta_1(u_{ij}-2\alpha;\tau)}
{\theta_1(u_{ij}+\alpha;\tau)\theta_1(u_{ij}-\alpha;\tau)}.
\tag{19}
\]

Under its stated quotient-flavour order-greater-than-four hypothesis, every critical contact belongs to a complete triple with integer site labels \(0,1,2\). The exact local product \((\prod_iA_i^{k_i})\mathcal P^2\) is holomorphic and nonzero, including repeated-root groups. The first-order equations therefore remove every possible pole of \(W=\partial_t\log\mathcal P|_0\). Branch and endpoint poles also cancel, so \(W\) is constant on each full pencil, with the same constant on every translated edge. Gradient symmetry gives

\[
\boxed{\sum_i z_i'(a)R_i^{(2)}(a)\,da=s\,dW=0.}
\tag{20}
\]

The proof retains the full original rank and every contact multiplicity. Its auxiliary product \(\mathcal P\) is not substituted for the physical gamma source. Equation (20) supplies a direct contact interpretation of the exact second-order cancellation, including the zero scalar period around the full cycle.

## Primitive elliptic base and density divisor

Let \(d=\operatorname{ord}\chi\), \(K=\ker\chi\), and \(M=|K|=N/d\). Write \(\tau_{\rm eff}=\tau_2-u_0\eta\). The [projection calculation](../tmp/genus-two-contact-projection.md) identifies the primitive elliptic base and the explicit theta-parameter cover as

\[
B=\mathbb C/(d^{-1}\mathbb Z+\tau_{\rm eff}\mathbb Z),\qquad
E_a=\mathbb C/(\mathbb Z+d\tau_{\rm eff}\mathbb Z),\qquad
\deg(E_a\to B)=d^2.
\tag{20a}
\]

The genus-two theta curve maps to \(B\) with degree \(d\). Its ramification divisor has total degree two, by Riemann–Hurwitz. Because \(V=i(P)-i(W_0)\) lies in the physical elliptic subtorus, the three contact points \(W_0,P,\iota P\) have the same image \(b_c\in B\).

The two degree-\(d\) deck actions are the exact character-phase action \(a\mapsto\zeta_da\) and the cyclic action \(a\mapsto ta\). Their section identities include the full theta and Gaussian units; their root divisors differ by common original translations. The \(d\)th returns include actual \(K\) permutations and original-period carries. The complete physical source and normal map descend under both actions. A full first-normal-jet density requires the dynamically elliptic proper source and the complete Weyl/reference grouping as well; on-shell \(A_i=1\) alone does not remove its off-shell carry.

Thus the degree \(d^2\) is retained as a finite cover multiplicity, rather than multiplied into an artificial primitive divisor degree. Its logarithmic counting cost is \(O(\log N)\). The original kernel lift still has \(M\) copies and cannot be omitted.

On the ordinary stratum with two simple vector-ramification values \(R_1,R_2\) and a separate generic contact triple, the [full density calculation](../tmp/genus-two-density-divisor.md) gives

\[
\boxed{\operatorname{div}_B\mathcal Z_N
=M\{[R_1]+[R_2]-2[b_c]\}.}
\tag{20b}
\]

Each kernel copy supplies a vector zero of order one at either ramification value. Its long contact gap opens quadratically in \(b-b_c\), supplying a source pole of order two. All \(M\) copies and their period carries are included in (20b).

Choose an elliptic function \(f_B\) with divisor \([R_1]+[R_2]-2[b_c]\). Each nontrivial \(K\)-Fourier normal block has at most a double contact pole and at least a simple zero at both ramification values. It is therefore either identically singular or satisfies

\[
\boxed{\det L_\psi=C_\psi f_B,\qquad C_\psi\ne0
\quad(\psi\in\widehat K\setminus\{1\}).}
\tag{20c}
\]

When none of these blocks is identically singular, their whole source quotient has the fixed divisor

\[
\boxed{\frac{\mathcal Z_N}{\prod_{\psi\ne1}\det L_\psi}
=\frac{C_Z}{\prod_{\psi\ne1}C_\psi}\,f_B.}
\tag{20d}
\]

The primitive zero-character normal problem is still present in (20d).

There is also a full adjugate statement for \(d>2\). In the fixed centered input/output frame, let \(L=D\log A\), let \(v=du/db\) be the centered root velocity, and write

\[
\operatorname{adj}L=F(b)\,v(b)v(b)^{\mathsf T}
\tag{20e}
\]

where the generic corank is one. The centered velocity never vanishes on a regular fiber: otherwise a holomorphic differential on the genus-two curve would vanish at all \(d>2\) points of that fiber, exceeding its degree-two zero divisor. Contact opening gives a pole bound \(2M\) for \(F\), while the complete vector quotient gives a zero of order at least \(M\) at each ramification value. Hence either the generic corank is larger and \(F\equiv0\), or

\[
\boxed{\operatorname{div}_B F=\operatorname{div}_B\mathcal Z_N,\qquad
\mathcal Z_N/F\text{ is constant on }B.}
\tag{20f}
\]

The coordinate-invariant leading object is \((\mathcal Z_N/F)\,db^2\): under \(b\mapsto cb\), the scalar ratio changes by \(c^{-2}\). It is a quadratic density, not the full first-normal-jet residue one-form.

The companion states the ordinary-stratum hypotheses and the retained exceptional cases. Identically singular blocks, larger excess, colliding ramification/contact values, and their complete transported limits are not discarded. Equations (20c)–(20f) do not bound \(C_\psi\), \(C_Z\), or \(F/\mathcal Z_N\); they do not estimate the first normal jet or prove a complete proper-packet pressure bound. The exact cancellation removes a spatial divisor-growth mechanism while preserving those quantitative and current obligations.

## Source and original-current boundary

On each regular member of the exact nearby family, the physical gamma carry is now exactly

\[
\mathcal Z(u+\tau k)=\mathcal Z(u)\prod_iA_i^{k_i}=\mathcal Z(u).
\tag{21}
\]

The [complete cycle calculation](../tmp/nearby-pencil-trace.md) also proves unit full-cycle gamma and hard-density holonomy on closed ordinary target fibers supported in \(\langle\chi\rangle\), including several powers of \(\chi\). An independent soft target character \(\psi\) retains its explicit carry

\[
\sum_h k_h\psi(h)=
\bigl(1-\psi(-h_0)\bigr)\sum_h b_h\psi(h),
\qquad h_0=-d\omega\eta\in\ker\chi.
\tag{22}
\]

No target outside that cyclic sector is silently made periodic.

The parallel proper-trace theorem now assembles the original side, deleted-corner, physical-base, proper-face, and transport currents into the full generic Bethe trace. This removes an earlier global assignment gap for the entire index, but does not turn a selected irreducible theta family into an independently holomorphic summand. It must be combined with every generic root at its intersections, contact ends, and other normal degeneracies before such an assignment is made.

The outstanding rate problem is therefore concrete: estimate the complete nearby cluster in that proper trace, including the isolated standard branch, all relevant continuous and excess components, the full elliptic-gamma numerator, every normal determinant and jet, and their coherent target limit. The exact theta identity supplies its actual selected-parameter geometry; it supplies no bound for these amplitudes. The previously evaluated positive-pressure basic cap is not declared small or removed by this construction.

The universal entropy equality remains unresolved. The new endpoint of this route is exact nearby and selected-regulator existence with all roots retained, a nonzero coupled smoothing coefficient, full second-order contact cancellation, and the stated exact leading source/normal divisor cancellation after finite descent. Complete mixed-packet and nonstandard proper-trace pressure remain open.
