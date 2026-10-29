# Selected-flavour theta continuation

Date: 2026-10-28. Fifteenth analytic batch. Status: a quantitative all-root continuation at the current selected regulator, using the new exact genus-two identity, awaiting independent review. No numerical scan or unchanged-proof review was used.

The [exact genus-two construction](second-order-theta-unfolding.md) has four limiting scalar factors whose product is the actual character eigenvalue. A small actual eigenvalue therefore supplies a small scalar defect at the same physical flavour. An exact theta identity controls the derivative in the smoothing parameter, and a quantitative scalar Rouché argument removes that defect without changing the flavour. Applied to every inherited compact/transition soft character, it constructs a genuine genus-two Bethe family at the current selected regulator.

This is an actual all-root continuation. It is not a bound on the full normal density, a proof that the family contains every nearby generic target root, or an estimate of its original proper-trace contribution. The complete standard determinant pressure is an unchanged input.

## Scalar equation and exact spectrum

Keep the actual quotient and character data

\[
L_H=\omega(\mathbb Z+\sigma\mathbb Z),\quad
Y=\operatorname{Im}\sigma,\quad
\eta=u_0\sigma-v_0,\quad
\kappa=2\pi i u_0,\quad
\beta=\alpha/\omega.
\tag{1}
\]

Choose bounded representatives for \(u_0,v_0\) modulo integers. The actual nontrivial character point \(\eta\) is not a period. The reduced quotient satisfies

\[
\sqrt3/2\le Y\le CN,\qquad
|\omega|\asymp(NY)^{-1/2}.
\tag{2}
\]

For one of the four elliptic half-characteristics \(s\), the exact smoothing equation is

\[
\Phi_s(\beta,\rho)
=\sum_{n\ge0}\rho^{n(n+1)/2}f_{s,n}(\beta)=0,
\tag{3}
\]
\[
f_{s,n}(\beta)
=h^{2n+1}\theta_s\bigl(\beta+(n+1/2)\eta;\sigma\bigr)
+h^{-(2n+1)}\theta_s\bigl(\beta-(n+1/2)\eta;\sigma\bigr),
\qquad
h=e^{\kappa\beta/2+\pi i b_s}.
\tag{4}
\]

Here \(b_s\) is the fixed half-characteristic phase specified in the exact construction. Thus \(\Phi_s=f_{s,0}+\rho f_{s,1}+O(\rho^3)\). The raw smoothing parameter is \(\rho=e^{\kappa\eta}t\), where \(t\) is the cyclic parameter of the [first-order theta family](nearby-theta-unfolding.md).

Put \(r=e^{\kappa\beta}\). With the standard theta functions \(\theta_1,\ldots,\theta_4\), set \(\epsilon_1=-1\) and \(\epsilon_2=\epsilon_3=\epsilon_4=1\), and define

\[
L_s(\beta)=\theta_s(\beta-\eta/2)
-\epsilon_s r\theta_s(\beta+\eta/2).
\]

The exact genus-two construction proves the complete finite-rank identity

\[
\boxed{
\lambda_\chi=2\pi i\omega\Lambda_\chi
=\frac{2\pi}{r^2\theta_1(2\beta)\theta_1(\eta)}
\prod_{s=1}^4L_s(\beta).}
\tag{5}
\]

Each \(f_{s,0}\) differs from \(L_s\) by a nonzero factor. All four factors, the winding data in \(r\), and the physical eigenvalue normalization are retained.

## Normalization on a long quotient

Large unreduced \(\beta\) does not cause an \(e^{CN}\) loss. Write \(\beta=\widetilde\beta+l\), with \(\widetilde\beta\) in a fundamental parallelogram and \(l=a+b\sigma\). In each Fourier term of (3), the theta shift and the exponential factor leave a common nonzero gauge and the phase

\[
\mu^{n+1/2},\qquad
\mu=e^{\kappa(a+b\sigma)-2\pi i b\eta}
=e^{2\pi i(u_0a+v_0b)},\qquad |\mu|=1.
\tag{6}
\]

After removing the common gauge, every estimate can use \(\widetilde\beta\), with this fixed unit phase included in \(h\). The scalar zero set and its solution in \(\rho\) are unchanged. The gauge can be chosen on a fixed-radius disk, keeping the lattice shift constant.

The physical eigenvalue itself has no residual large gauge in this reduction. Its completed Kronecker formula becomes exactly the same formula at \(\widetilde\beta\) with \(r\) replaced by \(\widetilde r=\mu e^{\kappa\widetilde\beta}\): the additive carries in \(2E_1(2\beta)-4E_1(\beta)\) cancel, and each twisted Kronecker term acquires precisely the matching power of \(\mu\). Since (5) is an identity for arbitrary nonzero \(r\), its reduced version is exact. This justifies estimating the normalized scalar factors directly from the unchanged physical \(\lambda_\chi\).

For \(Y\ge\sqrt3/2\), elementary theta-product estimates on a fixed-radius enlargement of the fundamental parallelogram give

\[
|f_{s,n}(\beta)|\le e^{C(n+1)^2Y}.
\]

Consequently, with \(R_0=e^{-C_0Y}\) for a sufficiently large fixed \(C_0\), the series (3) and its derivatives converge uniformly on \(|\rho|\le R_0\), and their analytic supremum on a fixed-radius \(\beta\) disk is at most \(M=e^{CY}\). The same choice guarantees positive definiteness of

\[
\operatorname{Im}
\begin{pmatrix}
\sigma&\eta\\
\eta&\log\rho/(2\pi i)
\end{pmatrix}
\qquad(0<|\rho|\le R_0).
\tag{7}
\]

Changing the logarithm branch changes only the theta trivialization.

The product also gives

\[
|\theta_1(z;\sigma)|\ge
e^{-CY}\min\{1,\operatorname{dist}(z,\mathbb Z+\sigma\mathbb Z)\}
\tag{8}
\]

for reduced \(z\), with bounded Gaussian factors on the fixed enlargement. All four theta functions and \(h^{\pm1}\) have upper bounds \(e^{CY}\) in this normalization. Equation (5) therefore implies

\[
\boxed{\min_s|f_{s,0}(\beta)|
\le e^{CY}|\lambda_\chi(\beta)|^{1/4}.}
\tag{9}
\]

No nearby flavour zero must be located before using (9).

## Current regulator and scalar derivative

The physical point used here is precisely the already selected one from [the complete standard-pressure theorem](../work/soft-regulator-pressure.md):

\[
\alpha_*=\alpha_0+1/Q,\qquad
\widetilde\alpha_N=\alpha_*+t_N,\qquad
T=144Q,\qquad
T\alpha_*=(-68Q+159)+72\tau.
\tag{10}
\]

The final selected \(\widetilde\alpha_N\) need not be torsion. Its common real shift satisfies

\[
|t_N|\le r_N=\frac{e^{-2E_N}}{CN^4T^2},
\qquad E_N=O(\log^7N),
\tag{11}
\]

with the sufficiently large constant used by the inherited selection. No new phase is selected in this note.

The actual character-sample separation from the [hard-spectrum proof](../work/compact-bethe-spectrum.md) is

\[
\operatorname{dist}(\eta,\mathbb Z+\sigma\mathbb Z)
\ge c\sqrt{Y/N}\ge c'N^{-1/2}.
\tag{12}
\]

At the rational centre, \(T\beta_*\) is a quotient period and \(2\beta_*\) is not a period, because the nonzero \(Q\)-primary part survives quotienting by \(H\). Lattice clearance and the much smaller shift (11) give, at the actual \(\widetilde\beta_N=\widetilde\alpha_N/\omega\),

\[
\operatorname{dist}(2\widetilde\beta_N,\mathbb Z+\sigma\mathbb Z)
\ge c/T.
\tag{13}
\]

The scalar derivative stays nonzero when \(f_{s,0}\) is sufficiently small, not only when it vanishes exactly. Write

\[
A=\theta_s(\beta-\eta/2),\quad
B=\theta_s(\beta+\eta/2),\quad
D_\pm=\theta_s(\beta\pm3\eta/2).
\]

The exact degree-four identity

\[
D_-B^3-A^3D_+
=\varepsilon_s\theta_1(2\beta)\theta_1(\eta)^3,
\qquad \varepsilon_s\in\{1,-1\},
\]

implies the useful off-critical form

\[
\boxed{
h^3B^3 f_{s,1}
=\varepsilon_s\theta_1(2\beta)\theta_1(\eta)^3
+h f_{s,0}(h^4B^2-h^2BA+A^2)D_+.}
\tag{14}
\]

Every coefficient of the last term is bounded by \(e^{CY}\). Equations (8), (12), and (13) show that its modulus is at most half the first term if

\[
|f_{s,0}|\le e^{-CY}T^{-1}N^{-3/2}
\]

with a sufficiently large constant. Therefore, at that same actual physical flavour,

\[
\boxed{
|\partial_\rho\Phi_s(\widetilde\beta_N,0)|
=|f_{s,1}(\widetilde\beta_N)|
\ge b_0:=e^{-CY}T^{-1}N^{-3/2}.}
\tag{15}
\]

Only an upper bound on \(|h^3B^3|\) is needed. A small \(B\) causes no lost lower-bound factor.

## Direct scalar solution

Cauchy estimates on the analytic disk above show that, on

\[
|\rho|=r_\rho,\qquad r_\rho=c\,b_0R_0^2/M,
\]

the remainder after \(f_{s,0}+\rho f_{s,1}\) is at most \(b_0r_\rho/4\). If

\[
|f_{s,0}(\beta)|\le c\,b_0^2R_0^2/M,
\tag{16}
\]

the constant term has the same bound. Rouché gives exactly one zero inside this circle, and its derivative remains nonzero. It defines a local holomorphic solution \(\rho_s(\beta)\) and satisfies

\[
\boxed{|\rho_s(\beta)|\le 2|f_{s,0}(\beta)|/b_0.}
\tag{17}
\]

Thus, after enlarging the absolute constant,

\[
\boxed{
|f_{s,0}(\beta)|\le e^{-C\{Y+\log(NT+e)\}}
\quad\Longrightarrow\quad
\Phi_s(\beta,\rho_s(\beta))=0.}
\tag{18}
\]

At an exact critical flavour, the same proof gives a local flavour radius at least \(e^{-C\{Y+\log(NT+e)\}}\), after passing from \(\beta\) to \(\alpha=\omega\beta\). The direct statement (18) is stronger for the present application because it keeps the selected physical flavour fixed.

The cyclic parameter \(t=e^{-\kappa\eta}\rho\) costs at most \(e^{CY}\), already absorbed in these bounds. Reduce the scalar disk and the right-hand side of (18), if necessary, by another factor \(e^{-CY}N^{-C}\). The nonzero leading terms of all ten even genus-two theta constants then dominate their remainders. The four potentially small leading terms are theta values at \(\eta/2\); their distance from the corresponding half-period zero is at least half the distance in (12). Thus every nonzero solution parameter used here lies on a smooth genus-two Jacobian, as required by the exact divisor proof. This reduction preserves the form of (18).

No inverse of a Bethe normal block enters this scalar argument. Additional soft characters do not invalidate the constructed family, though they remain in its normal and current analysis.

## Every retained soft character

Combining (9) and (18) yields a direct sufficient condition at the final selected flavour:

\[
\boxed{
|\lambda_\chi(\widetilde\beta_N)|
\le e^{-C\{Y+\log(NT+e)\}}
\quad\Longrightarrow\quad
\exists\rho_s(\widetilde\beta_N)
\text{ solving the exact genus-two condition}.}
\tag{19}
\]

For the inherited compact/transition soft set, use the actual intrinsic threshold

\[
E_H=C_1\{T^2Y+T\log(NTY+e)\},
\qquad
|\Lambda_\chi(\alpha_*)|<c\sqrt{NY}\,e^{-E_H}.
\tag{20}
\]

There are at most \(T\) such characters. The derivative bound in the existing common-regulator proof and the shift (11) give

\[
|\lambda_\chi(\widetilde\beta_N)|\le Ce^{-E_H}
\qquad(\chi\in\mathcal S_H),
\tag{21}
\]

because \(E_N\) was chosen larger than every transition exponent \(E_H\). This only transports the inherited upper threshold; it does not redo the already proved inverse-determinant estimate.

Throughout the full transition regime,

\[
Y\le576Q\log N,\qquad T=144Q\asymp\log^2N,
\tag{22}
\]

the exponent \(E_H\) dominates \(Y+\log(NT)\). Thus (21) meets (19), and (9), (15), and (17) give

\[
\boxed{
0<|\rho_{H,\chi}|
\le\exp[-E_H/4+C\{Y+\log(NT+e)\}].}
\tag{23}
\]

The strict inequality follows from the established nonvanishing of every selected actual eigenvalue: (5) makes every \(L_s\), hence every \(f_{s,0}\), nonzero there, while \(\Phi_s(\beta,0)=f_{s,0}\).

Consequently every retained actual soft character has a genuine solution parameter at the current selected flavour:

\[
\boxed{
\text{The genus-two theta family at }
(\widetilde\beta_N,\rho_{H,\chi})
\text{ satisfies every cleared physical Bethe row}.}
\tag{24}
\]

Its generic regular members solve the original meromorphic Bethe equations. Its nonzero degree-\(N\) theta section keeps all original roots with their fixed Abel class. Contact and repeated-root members stay in the cleared family; they are not discarded.

Families obtained from different characters or characteristics can coincide or meet. This theorem does not count them as disjoint components or assign an independent original weight to any one of them. The isolated standard point persists at the same selected flavour, and its completed interaction with this continuous family must still include every generic target root at their intersections and ends.

The complete proper-trace interface requires the full gamma numerator, all normal factors and jets, and the coherent treatment of those intersections and ends. Their quantitative rate remains open. Equation (24) resolves the selected-flavour existence problem for the retained compact/transition soft directions; it does not yet bound the complete packet pressure.
