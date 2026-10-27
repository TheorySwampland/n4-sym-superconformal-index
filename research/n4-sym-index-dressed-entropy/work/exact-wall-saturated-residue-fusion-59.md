# Exact-wall saturated residue fusion

Batch 59. Baseline: `d809b33`.

This note evaluates a nonzero family of ordered residues in the exact original-cycle boundary formula at the canonical wall. The ranks are

\[
 N=4,11,29,76,199,\ldots.
\]

The complete pair interaction is retained. The residue family has a certified raw \(N^2\)-rate of \(12.09146811925\ldots\), exceeding the extracted gravitational scalar by \(2.93689357840\ldots\). This is a rate for actual terms of the inherited signed expansion, **not a lower bound for their sum**. Cancellation with the other terms remains unestimated.

The mechanism is an exact saturated Vandermonde residue. It first kills every direct-star residue with four or more leaves, then gives a two-population fusion recurrence whose pole orders grow with the populations. The recurrence supplies arbitrarily large nonzero inherited terms despite the direct-star cancellation.

## Full pair and original boundary

Use the canonical parameters

\[
 p=\exp\!\left(-\frac{4\pi\sqrt{17}}{1361}
 -\frac{33\pi i}{1361}\right),\qquad
 q=-p^{50},\qquad a=-p^{17},\qquad R=q^2=p^{100}.
 \tag{1}
\]

Here \(a^3=pq\). Let \(W\) and \(C\) be the complete pair and Cartan factor from [the exact-wall original-period formula](exact-wall-original-period-58.md):

\[
 W(z)=\frac{[\Gamma(az;p,q)\Gamma(a/z;p,q)]^3}
 {\Gamma(z;p,q)\Gamma(1/z;p,q)},
 \qquad
 C=(p;p)_\infty(q;q)_\infty\Gamma(a;p,q)^3.
 \tag{2}
\]

Thus \(W(Rz)=W(z)=W(1/z)\). Its only poles modulo \(R\) are the triple poles at \(-p^k\), \(k=17,\ldots,49,51,\ldots,83\), and the double pole at \(-p^{50}\). Every point \(p^k\) is a zero; the zero at \(1\) has order two. These statements include the nonconstant degree-66 interaction.

Fix \(z_N=1\). With \(P=|p|\), choose

\[
 0<\epsilon_1<\cdots<\epsilon_{N-1}<1,
 \quad r_i=P^{\epsilon_i},
 \quad \mathcal B_i=\{|R|r_i<|z_i|<r_i\}.
 \tag{3}
\]

The nested circles \(|z_i|=r_i\) are homologous to the physical unit torus. Choose the explicit fixed common kernel anchor \(b=-p^2\) and write

\[
 \Phi_R(w)=w\partial_w\log\theta(w;R),
 \qquad \chi_+=\Phi_R(R/b),\qquad \chi_-=\Phi_R(a/b).
 \tag{4}
\]

This anchor lies in every \(\mathcal B_i\), independently of rank. The [scalar and kernel certificate](exact-wall-fusion-pressure-59.md) proves

\[
 0<|\chi_+|,|\chi_-|<\infty.
 \tag{5}
\]

More explicitly, \(\chi_+=-0.47352516184\ldots+0.03659684423\ldots i\) and \(\chi_-=0.14967102707\ldots+0.60305985584\ldots i\). Thus no generic-anchor assumption remains in the nonvanishing statement.

The exact original-cycle identity is

\[
 \mathcal I_{SU(N)}
 =\frac{C^{N-1}}{N!}
 \oint_{\prod_i\partial\mathcal B_i}
 \prod_{i<j}W(z_i/z_j)
 \prod_{i=1}^{N-1}\Phi_R(z_i/b)\frac{dz_i}{2\pi iz_i}.
 \tag{6}
\]

Each boundary is outer circle minus inner circle. Formula (6), rather than a new contour or a separately integrated Cauchy factor, is the starting point below. Ellipticity is not reapplied to individual residue terms.

Both selected locations lie strictly inside every annulus:

\[
 |R|r_i<|R|<r_i,
 \qquad |R|r_i<|a|<r_i.
 \tag{7}
\]

## Direct-star cancellation

First consider simultaneous residues of \(m\) variables at arbitrary pole translates of one fixed spectator:

\[
 z_i=-p^{k_i}e^{\eta_i},\qquad k_i\in\{17,\ldots,83\}.
 \tag{8}
\]

Other spectators are held generic. The parent factors have pole orders \(d_i\le3\). Every leaf-to-leaf ratio is \(p^{k_i-k_j}e^{\eta_i-\eta_j}\), so its complete pair factor vanishes when \(\eta_i=\eta_j\). There is no leaf-to-leaf pole at this configuration. Consequently the local form is

\[
 \frac{\Delta(\eta)\,G(\eta)}{\prod_i\eta_i^{d_i}}
 \,d\eta_1\cdots d\eta_m,
 \qquad
 \Delta(\eta)=\prod_{i<j}(\eta_j-\eta_i),
 \tag{9}
\]

with \(G\) holomorphic. The actual kernel factors are included in \(G\).

Every monomial of \(\Delta\) has an exponent \(m-1\) in some variable. If \(m\ge4\), multiplication by a holomorphic power series cannot produce the residue monomial \(\prod_i\eta_i^{d_i-1}\), whose exponents are all at most two. Therefore

\[
 \boxed{\operatorname{Res}_{\text{direct star}}=0
 \quad\text{for }m\ge4.}
 \tag{10}
\]

In particular, every fully localized direct-star term of (6) vanishes for \(N\ge5\). This statement permits distinct pole levels \(k_i\); it is stronger than a bound on repeated occupation of one site. Since the local singularities in (9) are coordinate poles, their product residue is unambiguous. It is not a claim that all overlapping two-cluster residues vanish.

## Saturated residue identity

The needed local identity is elementary. Suppose \(d\) particles approach one point with logarithmic coordinates \(\eta_i\), each one-body factor has a pole of order exactly \(d\), and their mutual pair factor has a double zero. After extracting the leading coefficients, the residue is

\[
 \operatorname{Res}_{\eta=0}
 \frac{\Delta(\eta)^2G(\eta)}{\prod_{i=1}^{d}\eta_i^d}
 \prod_i d\eta_i
 =(-1)^{d(d-1)/2}d!\,G(0).
 \tag{11}
\]

Indeed the degree of \(\Delta^2\) is already the total target degree \(d(d-1)\), so only the constant term of \(G\) contributes. The coefficient of \(\prod_i\eta_i^{d-1}\) in \(\Delta^2\) is \((-1)^{d(d-1)/2}d!\), as follows by multiplying its two determinant expansions.

This is an exact identity, including arbitrary holomorphic spectator factors. No discarded Taylor terms or asymptotic approximation enter the fused residue.

Define the complete local constants in logarithmic coordinates by

\[
 \kappa=\lim_{\eta\to0}\frac{W(e^\eta)}{\eta^2},
 \qquad
 \lambda=\lim_{\eta\to0}\eta^3W(ae^\eta).
 \tag{12}
\]

They are nonzero. Since \(dz/z=d\eta\), these definitions need no additional Jacobian factor.

## Exact two-population closure

After some selected residues, let \(n\) be the population at the positive site, including the fixed eigenvalue at \(1\), and let \(m\) be the population at the negative site \(a\). Every integrated positive variable is represented at \(R\), which is inside (3) and is equivalent to \(1\) only through the exact period of \(W\).

For all remaining variables, the result retains the form

\[
 A_{n,m}
 \prod_{i<j}^{\mathrm{remaining}}W(z_i/z_j)
 \prod_i^{\mathrm{remaining}}
 U_{n,m}(z_i)\Phi_R(z_i/b)\frac{dz_i}{2\pi iz_i},
 \tag{13}
\]
\[
 U_{n,m}(z)=W(z)^nW(z/a)^m,
 \qquad A_{1,0}=1.
 \tag{14}
\]

This is a closure with the full physical \(W\), not a replacement by its local rational approximation. The approximation is needed only to evaluate the exact saturated residue (11).

At the two selected sites,

\[
 U_{n,m}(Re^\eta)
 =(-1)^m\kappa^n\lambda^m
 \eta^{2n-3m}(1+O(\eta)),
 \tag{15}
\]
\[
 U_{n,m}(ae^\eta)
 =\kappa^m\lambda^n
 \eta^{2m-3n}(1+O(\eta)).
 \tag{16}
\]

If \(d=3m-2n>0\), select exactly \(d\) remaining variables at \(R\). Equation (11) gives

\[
 \boxed{
 A_{n+d,m}=A_{n,m}
 (-1)^{d(d-1)/2+md}d!\,
 \kappa^{nd+d(d-1)/2}\lambda^{md}\chi_+^d,
 \quad n+d=3m-n.
 }
 \tag{17}
\]

If \(d=3n-2m>0\), select exactly \(d\) remaining variables at \(a\). Then

\[
 \boxed{
 A_{n,m+d}=A_{n,m}
 (-1)^{d(d-1)/2}d!\,
 \kappa^{md+d(d-1)/2}\lambda^{nd}\chi_-^d,
 \quad m+d=3n-m.
 }
 \tag{18}
\]

Every spectator acquires respectively \(W(z)^d\) or \(W(z/a)^d\), proving the exact closure (13). The pole orders therefore grow; the direct-star capacity three does not bound these later fused pole orders.

Starting from \((n,m)=(1,0)\) and alternating (18), (17), the sequence is

\[
 (1,0)\longrightarrow(1,3)\longrightarrow(8,3)
 \longrightarrow(8,21)\longrightarrow(55,21)
 \longrightarrow(55,144)\longrightarrow\cdots.
 \tag{19}
\]

The saturated batch sizes are \(3,7,18,47,123,\ldots\). Both mutations preserve

\[
 \boxed{n^2+m^2-3nm=1.}
 \tag{20}
\]

In particular, if \(N=n+m\),

\[
 nm=\frac{N^2-1}{5},\qquad
 \binom n2+\binom m2
 =\frac{3(N^2-1)}{10}+\frac{1-N}{2}.
 \tag{21}
\]

The ranks satisfy \(N_0=1\), \(N_1=4\), \(N_{j+1}=3N_j-N_{j-1}\), and tend to infinity. Equivalently \(N_j=L_{2j+1}\) in the usual Lucas sequence.

## Inherited incidence and final term

Fix the variable ordering in (6) so that the successive batches have sizes \(3,7,18,\ldots\). Apply ordinary Cauchy residue integration to their boundaries in that order. In the first batch choose the fixed pole at \(a\); in the second choose the fixed pole at \(R\); continue alternating.

For generic remaining boundary points, each selected pole is isolated from spectator poles. The selected point is strictly inside each relevant annulus by (7). Within a saturated batch, all mutual pair factors have zeros, so no additional internal pole divisor complicates its product residue. Each selected branch consequently has coefficient \(+1\) in this ordered boundary expansion. The meromorphic identity (13) continues the result between steps. This argument does not shift an individual residue term to a new contour or assume that it is separately elliptic.

There are other branches, including kernel-pole residues and poles depending on spectators. They are retained in the full expansion but are not estimated here. The existence of those branches is precisely why the selected nonzero term does not bound the full signed period from below.

Let \(d_1,\ldots,d_j\) be the selected batch sizes and let \(s_j\in\{1,-1\}\) be the product of the explicit signs in (17)--(18). The completed boundary-residue term at rank \(N=n+m\) is

\[
 \boxed{
 A_{n,m}=s_j\left(\prod_{\ell=1}^{j}d_\ell!\right)
 \kappa^{\binom n2+\binom m2}\lambda^{nm}
 \chi_+^{n-1}\chi_-^m\ne0.
 }
 \tag{22}
\]

Its contribution with the complete physical prefactor is

\[
 T_N=\frac{C^{N-1}}{N!}A_{n,m}.
 \tag{23}
\]

No multiplicity from other variable orderings is needed: (23) is already one specified term of the exact expansion. Summing additional orderings or colliding branches could change the result through cancellation and is not silently performed.

## Large-rank rate of the selected term

The factorial factors are subquadratic. Indeed \(\sum_\ell d_\ell=N-1\) and

\[
 1\le\prod_\ell d_\ell!\le(N-1)!,
 \qquad
 -\log N!\le
 \log\!\left(\frac{\prod_\ell d_\ell!}{N!}\right)
 \le-\log N.
 \tag{24}
\]

The logarithms of the Cartan and nonzero fixed kernel factors are \(O(N)\). Consequently, along (19),

\[
 \boxed{
 \lim_{j\to\infty}\frac{\log|T_{N_j}|}{N_j^2}
 =\frac3{10}\log|\kappa|+\frac15\log|\lambda|.
 }
 \tag{25}
\]

For completeness, put \(A=(p;p)_\infty(q;q)_\infty\). Gamma reflection and its two shift equations give the exact constants

\[
 \boxed{\kappa=-C^2,\qquad
 \lambda=\frac{\Gamma(a^4;p,q)}{A^3\Gamma(a;p,q)^4}
 =-\frac{a^{-1}\theta(a;p)\theta(a;q)}{A^2C}.}
 \tag{26}
\]

For the second identity, \(\Gamma(a^2)=\Gamma(a)^{-1}\), \(\Gamma(a^{-1})=\Gamma(a^4)^{-1}\), and \(\Gamma(e^{-\eta})\sim(A\eta)^{-1}\). Also \(\Gamma(pqa)=-a^{-1}\theta(a;p)\theta(a;q)\Gamma(a)\). These give (26) in the exact logarithmic-coordinate convention (12).

The separate [scalar certificate](exact-wall-fusion-scalar-certificate-59.json), produced by [its Arb script](exact-wall-fusion-scalar-certificate-59.py), bounds the complete products and tails at (1). It gives

\[
 \begin{aligned}
 \log|\kappa|&=32.3377002391906469148\ldots,\\
 \log|\lambda|&=11.9507902374851841073\ldots,\\
 \frac3{10}\log|\kappa|+\frac15\log|\lambda|
 &=12.0914681192542308959\ldots.
 \end{aligned}
 \tag{27}
\]

The exact wall scalar is \(\Re\Phi=9.1545745408447594673\ldots\). Therefore the corresponding selected term in the residual period \(\mathcal J_N=e^{-(N^2-1)\Phi}\mathcal I_{SU(N)}\) has rate

\[
 \boxed{2.9368935784094714286\ldots>0.}
 \tag{28}
\]

The certificate's interval uncertainty for this difference is below \(6\times10^{-38}\). The computation evaluates fixed scalar products; there is no rank scan or numerical matrix integration.

## Remaining cancellation problem

Equations (17)--(25) evaluate a growing-rank family of actual ordered residue terms with the full Cartan factor, full pair interaction, fixed original annular incidence, and nonzero kernels. They also show why a fixed-capacity direct-star truncation cannot estimate the whole index: saturated fusion generates pole orders \(3,7,18,47,\ldots\).

A quantitative consequence concerns termwise absolute estimates. Let \(\mathcal V_N\) be the sum of the absolute values in this fixed ordered expansion, with the physical prefactor included. Since the selected branch is one of its terms,

\[
 \mathcal V_{N_j}\ge|T_{N_j}|,
 \qquad
 \liminf_{j\to\infty}\frac{\log\mathcal V_{N_j}}{N_j^2}
 \ge12.09146811925\ldots.
 \tag{29}
\]

Thus this particular residue expansion cannot prove a gravitational-rate upper bound by taking absolute values term by term. After extracting the modular scalar, its absolute sum still has rate at least (28). This is a bound on the residue expansion, not on the absolute value of the original contour integrand.

A full-index pressure at or below the gravitational scalar would require cancellation of this family's excess exponential rate against other inherited terms. The present calculation neither proves nor excludes that cancellation. In particular, (28) is not a canonical overshoot theorem or a lower bound for \(|\mathcal J_N|\). The new object available for a signed comparison is the explicit family (22), rather than a merely formal cluster saddle or a scalar modular factor.

The [two-site packet analysis](exact-wall-two-site-packet-period-defect-59.md) gives a precise limitation on a proposed local cancellation: the folded complete negative-site block has a vanishing real-root rational residue, but the block is not separately periodic. An explicit inner-face period correction remains, so that local zero does not yet determine the net inherited coefficient of (22).
