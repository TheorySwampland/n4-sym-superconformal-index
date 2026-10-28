# Completed Macdonald pressure on a conjugate-flavor tube

Date: 2026-10-28. Sixth analytic batch. Status: actual complete-trace estimate on a fixed four-phase tube and complete one-row control, awaiting independent review. The full-transverse product pressure remains unresolved.

At transverse radius \(t=2/9\), the original signed index has upper pressure below \(21/10000\) on

\[
|\arg u+\arg v|_{\mathbb T}\le\frac1{50},
\tag{1}
\]

with the scalar phase, one electric flavor phase, and the angular phase unrestricted. This is a fixed four-dimensional phase tube of normalized volume \(1/(50\pi)\). Its pressure lies below the improved \(191/62500\) gravity-minus-Cauchy allowance at an explicit interior dressed charge. The proof controls the completed physical index, including all modes and the SU factor; it does not multiply the separate spectra of the Macdonald rank and source operators.

The complete one-row sector of the actual complex Macdonald reference is also bounded uniformly on the whole phase torus, after summing all symmetric degrees. The complementary multirow product trace and the transverse complement of (1) are still unbounded at the required pressure. Neither a uniform-pressure theorem nor a counterexample to the entropy proposition follows.

## Input and exact product

The [entry](../ENTRY.md) was reread in full. The current task uses the [actual-angular-nome reference](scalar-uniform-projection.md), [global scalar convergence target](global-scalar-convergence.md), and [scalar phase-completion theorem](scalar-phase-uniformity.md), with the original [four-charge SU observable](../input/81-n4-sym-index-dressed-entropy.md) unchanged.

Write

\[
q=xuv/p,\qquad
f_m=1-(1-x^m)K_m,\qquad
K_m=\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{2}
\]

The actual-\(p\) Macdonald reference is

\[
b_m=\frac{x^m-p^m}{1-p^m},\qquad
a_m=\frac{1-x^m}{1-p^m},\qquad
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m},
\qquad f_m=b_m+a_mH_m.
\tag{3}
\]

Its exact completed trace obeys

\[
D_N(x)I_N
=R_N(p,x)e^{-G}\mathcal T_N,\qquad
\mathcal T_N=\operatorname{Tr}^{\rm comp}(C_N(p,x)T_H),
\tag{4}
\]
\[
D_N(x)=\prod_{j=2}^N(1-x^j),\qquad
R_N(p,x)=\frac{(px;p)_\infty}{(px^N;p)_\infty},\qquad
G=\sum_{m\ge1}\frac{a_mH_m}{m}.
\]

At \(|u|=|v|=|p|=t=2/9\) and \(|x|<1\),

\[
|H_m|\le\left(\frac{58}{63}\right)^m.
\tag{5}
\]

The rank multipliers satisfy \(|d_{N,\lambda}|\le K_t^N\), with fixed finite \(K_t\), while the other factors in (4) have subquadratic logarithmic cost on the prescribed scalar regulator. These are established inputs. They do not constitute a bound for the completed product, because the rank and source operators have different diagonalizing bases.

The new completed-product bound below follows instead from an exact physical sign identity and a controlled perturbation of it. The full derivation is [macdonald-product-resummation.md](macdonald-product-resummation.md).

## Physical family and all-mode sign

Put \(n=N^2\) and allow

\[
x=r_Ne^{i\theta},\qquad
r_N=e^{-\tau_N/n},\qquad
\tau_N\ge\tau_0>0,\qquad \tau_N=o(N).
\tag{6}
\]

This includes the original fixed positive \(\tau\). Parametrize the tube by

\[
u=t e^{i\phi},\qquad
v=t e^{-i\phi+i\eta},\qquad
p=t e^{i\psi},\qquad
|\eta|\le\delta,\qquad \theta,\phi,\psi\in\mathbb T.
\tag{7}
\]

Then \(q=r_Nt e^{i(\theta-\psi+\eta)}\). The phase coordinate change has Jacobian of modulus one. Its normalized volume is \(\delta/\pi\), independent of rank. Every angle in (7), including the independent deviation \(\eta\), remains an original physical phase.

At \(\eta=0\), the balance relation gives \(q=x\overline p\). For each mode set \(z=x^m\), \(P=p^m\), and \(B_m=|1-t^me^{im\phi}|^2\). The complete mode is

\[
f_m^0-1=-B_m\frac{1-z}{(1-P)(1-\overline Pz)}.
\tag{8}
\]

The exact positive-real identity is

\[
\boxed{
\operatorname{Re}\frac{1-z}{(1-P)(1-\overline Pz)}
=\frac{(1-|P|^2)|1-z|^2+|1-P|^2(1-|z|^2)}
{2|1-P|^2|1-\overline Pz|^2}.}
\tag{9}
\]

For \(|z|\le1\) it implies, uniformly in all the free phases and every mode,

\[
\operatorname{Re}(f_m^0-1)
\le-c(t)|1-x^m|^2,\qquad
c(t)=\frac{(1-t)^3}{2(1+t)^3}.
\tag{10}
\]

No scalar root or moving resonance is removed. The central family therefore has zero added-one upper pressure on the entire scalar phase circle.

It includes the family maximizing the first residual activity: take \(\phi=\pi\), \(\eta=0\), and \(\psi=\theta\). Then \(u=v=-t\), \(q=r_Nt\), \(p=(t/r_N)x\), and \(H_1\) approaches \(-58/63\). Thus maximal residual modulus can coexist with the exact stable sign in (10).

## Fixed-width perturbation and actual trace estimate

Only \(v^m\) and \(q^m\) change when \(\eta\) varies in (7), and each changes by at most \(mt^m\delta\). The complete physical ratio in (2) consequently obeys

\[
|K_m-K_m^0|\le L(t)mt^m\delta,\qquad
L(t)=\frac{1+t}{(1-t)^2}+
\frac{(1+t)^3}{(1-t)^4}.
\tag{11}
\]

Combining (10)–(11) and maximizing \(-c s^2+Lmt^m\delta s\) over \(s\ge0\) yields

\[
\boxed{
\sum_{m\ge1}\frac{[\operatorname{Re}(f_m-1)]_+}{m}
\le A(t)\delta^2,\qquad
A(t)=\frac{L(t)^2t^2}{4c(t)(1-t^2)^2}.}
\tag{12}
\]

This summation is over the entire physical source. It is not a finite-mode or fixed-degree estimate.

The passage to the finite-rank signed integral keeps its Haar and SU factors. Weyl integration, with the scalar radius used to regularize the Vandermonde, gives

\[
\begin{aligned}
\log|I_N|\le{}&
n\sum_m\frac{[\operatorname{Re}f_m-r_N^m]_+}{m}
-\frac{N(N-1)}2\log r_N\\
&-N\log(1-r_N)-\operatorname{Re}\sum_m\frac{f_m}{m}
-\log N!.
\end{aligned}
\tag{13}
\]

Using \(f_m=x^m+g_m\) and \(|g_m|\le12t^m/(1-t)^2\) bounds the difference between the mode sum in (13) and that in (12) by

\[
\sum_m\frac{\min\{1-r_N^m,12t^m/(1-t)^2\}}m.
\]

After multiplication by \(n\), it is at most \(\tau_N M_N+O_t(1)\) for \(M_N=\lceil\log n/|\log t|\rceil\). Every remaining normalization in (13) is \(o(n)\) under (6). The result is the actual completed-index estimate

\[
\boxed{
\limsup_N\frac1n\log\left(1+
\sup_{(7)}|I_N|\right)\le A(t)\delta^2.}
\tag{14}
\]

The two-sided normalization bounds in (4) give the same upper pressure for the completed Macdonald product \(\mathcal T_N\) on this tube.

At the explicit radius and width,

\[
t=\frac29,\qquad \delta=\frac1{50},
\]
\[
c=\frac{343}{2662},\qquad L=\frac{16830}{2401},\qquad
A=\frac{504749539800}{96889010407}<\frac{21}{4}.
\]

Therefore

\[
\boxed{
\limsup_N\frac1n\log\left(1+
\sup_{|\arg u+\arg v|\le1/50}|I_N|\right)
<\frac{21}{10000}.}
\tag{15}
\]

All the other three phases are free in this supremum, and the normalized tube volume is exactly \(1/(50\pi)\). The constants were checked with exact rational arithmetic in the companion derivation.

## Original coefficient and Gaussian consequence

The improved fixed target in [scalar-pressure-tolerance.md](scalar-pressure-tolerance.md) is

\[
\alpha_\dagger=
\left(1,\frac{1035}{21296},\frac{1035}{21296},0\right),
\qquad
S_\dagger=\widehat s_{\rm dress}(\alpha_\dagger)
=\frac{\pi\sqrt{2115}}{968}.
\tag{16}
\]

It is strictly inside the prescribed scalar-dressed domain. That proof supplies

\[
S_\dagger-H(\alpha_\dagger)\log\frac92
>\frac{191}{62500},\qquad
H(\alpha_\dagger)=\frac{1035}{10648}.
\tag{17}
\]

Let \(d_N^{\rm tube}(a)\) be the original four-variable Cauchy integral restricted to (7), after completing the signed gauge integral. The inverse monomial is

\[
r_N^{-a_1}t^{-H(a)}
=\exp\left(\frac{\tau_Na_1}{n}+H(a)\log\frac92\right).
\]

Its scalar logarithmic cost is \(o(n)\) on a fixed intensive window. Equations (15)–(17) give

\[
\boxed{
s_+^{\rm tube}(\alpha_\dagger)
\le H(\alpha_\dagger)\log\frac92+\frac{21}{10000}
<S_\dagger-\frac{239}{250000}.}
\tag{18}
\]

Here \(s_+^{\rm tube}\) uses the original added-one local-window definition on the restricted coefficient array. Its coefficients may be complex; no separate physical index is assigned to the tube.

The exact complementary array is \(c_N-d_N^{\rm tube}\). The usual clipped-rate triangle identity shows that the entropy equality at (16) holds for the original array if and only if it holds for this complement. No positive original lower bound is assumed in this transfer.

For the complete four-charge Gaussian norm, the same Cauchy estimate adds \(3\log^2(9/2)/(4\kappa)\) to the upper rate in (18). Since \(\log(9/2)<151/100\), every \(\kappa\ge2048\) keeps this additional cost below \(239/250000\). Thus the full localized tube contribution, including its entire charge tail, also remains below \(S_\dagger\) at those strengths.

The bound is uniform through all sufficiently large integer ranks. It is stronger than a parity-subsequence statement on this region, but it does not supply a full-transverse bound on any rank subsequence.

## Complete one-row product sector

The [operator calculation](macdonald-product-operator.md) gives a second actual estimate, now on the entire phase torus but for one complete shape sector. Put

\[
M_t=\prod_{j\ge1}\frac{1+t^j}{1-t^j},\qquad
\rho=\frac{58}{63}.
\]

For the one-row shape \((D)\), the ratio of the exact rank and stable norm factors is

\[
\frac{d_{N,(D)}}{b_{(D)}}
=\frac{(x^N;p)_D(p;p)_D}
{(p x^{N-1};p)_D(x;p)_D}.
\]

Its first potentially singular factor cancels as

\[
\frac{1-x^N}{1-x}=1+x+\cdots+x^{N-1}.
\]

All remaining denominator factors contain a positive power of \(p\), giving \(|d_{N,(D)}/b_{(D)}|\le NM_t^2\). The full one-row source generating function then proves

\[
\boxed{
\sum_{D\ge0}|d_{N,(D)}[P_{(D)}]T_HP_{(D)}|
\le1+NM_t^2\left((1-\rho)^{-2/(1-t)}-1\right).}
\tag{19}
\]

Every symmetric degree and physical source order is included. Restoring the exact factors in (4) makes the corresponding index contribution uniformly subquadratic over the whole four-phase torus. Hence this complete one-row sector can be removed from the full-pressure target without changing its lower or upper limiting added-one pressure. The remaining physical product has at least two rows, with no uniform bound established here.

The same operator note bounds the entire trace for a monomial activity \(H_m=z^m\), because the source is then scalar on each homogeneous degree and commutes with the rank operator. This is an exactly solvable specialization, not a bound for arbitrary physical \(H_m\) merely satisfying (5).

## Why the remaining product is still open

The operator investigation did not prove the sufficient Hall-block norm bound of [global-scalar-convergence.md](global-scalar-convergence.md), or any other full product estimate below the gravity gap. Its degree-two diagnostic has a particularly useful physical realization:

\[
x=ir_N,\qquad u=v=-t,\qquad p=it,\qquad q=r_Nt.
\tag{20}
\]

Along \(N\equiv2\pmod4\), the rank and source operators have distinct degree-two spectra, but a simultaneous positive normal metric would require a positive squared-norm ratio tending to

\[
\frac{2t+i(1-t^2)}{1+t^2}.
\]

At \(t=2/9\) its imaginary part is \(77/85\), a contradiction. This excludes that metric construction on an actual physical family. The same family lies in the central set of (8), where the complete index has zero upper pressure. Thus the metric obstruction is explicitly not a physical deconfinement obstruction.

The larger regulator from [giant-small-source-pressure.md](giant-small-source-pressure.md) is compatible with (14)–(19). It preserves the full limiting pressure when \(\tau_N\to\infty\) and \(\tau_N=o(N)\), and makes the complete wrapping transport and stable normalization subquadratic. These improvements remove auxiliary amplification costs. They have not been converted into a bound for the surviving multirow Macdonald product. The fixed-\(c/N\) radial variant carries a nonzero analytic-transfer debit; no estimate obtained here benefits from paying that debit.

There is also an available alternative physical radius choice. At \(|u|=|v|=1/4\), \(|p|=4/5\), and \(|q|=r_N\,5/64\), the actual-\(p\) residual has the stronger bound \(|H_m|\le(41/59)^m\). The [angular-radius result](angular-radius-convexity.md) explains why an actual pressure estimate there would still imply a coefficient comparison at zero spin difference. It also distinguishes stronger source contraction from a smaller actual index supremum. The nonnormal product estimate is still missing on that torus as well.

Finally, the complement of (1) has fixed positive transverse measure for every scalar phase. The tube bound therefore does not meet the full-transverse good-scalar-set hypothesis of the phase-completion theorem. No finite collection of the families proved here covers that complement at the required pressure. Allowing an infinite rank subsequence weakens the desired conclusion, but no such full-phase subsequence estimate has been obtained.

## Remaining target

The completed physical trace still requires control outside the conjugate-flavor tube, after the harmless one-row sector is removed. A bound below \(191/62500\) on the full four-phase supremum at \(t=2/9\), even along one infinite rank subsequence, would settle the fixed comparison negatively at a suitable target. Equation (15) reaches that scale only on its stated tube.

The strongest new conclusion of this batch is therefore the actual open-region bound (15), its exact coefficient and Gaussian transfer (18), and the all-degree one-row estimate (19). The full pressure, the low-pressure good scalar set with a sufficiently small exception, and the original universal entropy proposition remain unresolved.

No finite-rank sampling or numerical optimization was performed. Only exact fixed-constant arithmetic was checked. No shared report or inherited proof was edited in this note.
