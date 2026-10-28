# Analytic gauge filter in the complete signed string current

Date: 2026-10-28. Fourth analytic batch. Status: a common phase, gauge-filter, source-degree, and scalar-string remainder, with explicit original coefficient errors. The entropy proposition remains unresolved. No numerical scan or independent review was performed.

## Result

The original retained phase region can be combined with an analytic first-gauge-moment filter and with the complete scalar-string reduction. The resulting exact signed remainder retains

\[
\mathcal E_1>3/2,
\qquad \operatorname{dist}(\theta_x,\pi+2\pi\mathbb Z)>1/100,
\]
\[
D>\lfloor2N^2/5\rfloor,
\qquad r>\lfloor N^2/10\rfloor,
\qquad \mathfrak c(\nu)>N^2/16+2N,
\tag{1}
\]

with the gauge filter specified below. Here \(D\) is the pair-source degree, \(r\) the complete regular adjoint insertion count, and \(\nu\vdash N\) the scalar-string partition, with

\[
\mathfrak c(\nu)=\sum_{a,b}\min(\ell_a,\ell_b).
\]

The discarded original coefficient rate is strictly below \(145/24\), and the complete Gaussian error is below \(6.065\) for \(\kappa\ge16\). Both are strictly below \(S_*=\pi\sqrt{15}/2\). Thus this one common signed-current remainder has the same benchmark decision equivalence as the original array.

The first-moment restriction is implemented by a holomorphic Laurent polynomial, rather than transporting a hard gauge indicator through a contour-crossing identity. The original scalar-translation matching cut is not inserted in this representation.

## Analytic first-moment filter

Put \(n=N^2\) and define on the gauge torus

\[
Q(U)=1-\frac{p_1(U)p_{-1}(U)}n.
\]

For unitary \(U\), \(Q\in[0,1]\). Choose

\[
M_N=288000n,
\qquad k_N=192000n=2M_N/3,
\]
\[
\boxed{
\Phi_N(Q)=\sum_{j=0}^{k_N}\binom{M_N}{j}
Q^j(1-Q)^{M_N-j}.}
\tag{2}
\]

This is a symmetric, common-scaling-invariant Laurent polynomial in the gauge eigenvalues. On the original unitary cycle, \(0\le\Phi_N\le1\).

If \(|p_1|^2/n>27/80\), then \(Q<53/80\), whereas \(k_N/M_N=2/3\). The binomial Chernoff bound gives

\[
0\le1-\Phi_N(Q)\le
\exp\left[-2M_N\left(\frac23-\frac{53}{80}\right)^2\right]
=e^{-10n}.
\tag{3}
\]

For completeness, exponential Markov applied to a binomial variable gives \(\Pr(B\ge Mp)\le e^{-M\mathsf D(p\Vert q)}\), where \(\mathsf D\) is the two-outcome relative entropy. As a function of \(p\), its second derivative is \(1/[p(1-p)]\ge4\), and its value and first derivative vanish at \(p=q\). Hence \(\mathsf D(p\Vert q)\ge2(p-q)^2\), proving (3) without a sampled estimate.

On the complementary gauge sector \(|p_1|^2/n\le27/80\), the exact [first-moment bound](retained-phase-pressure.md) already gives coefficient upper rate at most

\[
6\log2+\frac32+T_0,
\qquad T_0<\frac38.
\tag{4}
\]

The leakage (3) is also harmless globally. The quotient-domain bound gives \(\mathcal E_1\le40/9\), so the complete modulus coefficient ceiling on the \(t=1/2\) torus is at most

\[
6\log2+\frac{40}{9}+T_0<10.
\tag{5}
\]

The finite-rank Haar prefactor costs only \(O(N\log N)\). Multiplication by (3) therefore makes this leakage have negative raw coefficient rate. Its complete Gaussian rate is still negative for \(\kappa\ge16\).

It follows that replacing the original index integrand, on any retained phase subset of this torus, by \(\Phi_N\) times that integrand has error bounded by (4). Since \(\log2<25/36\), this cap is below \(145/24<S_*\). The filter is not asserted to be a physical observable or an exact spectral projector.

## Insertion naturality of the crossing identity

The pinned [scalar-chain identity at fa83ee2](../../n4-sym-index-dressed-entropy/work/scalar-chain-continuation.md), equation (4), is explicitly proved for every symmetric Laurent polynomial test function and then for analytic test functions on the required gauge annulus. It therefore applies to the polynomial (2) times the complete marked regular source. No new residue theorem or termwise maximal-root prescription is needed.

Use the bivariate source marker from [common-degree-sector.md](common-degree-sector.md):

\[
\mathcal B_N(w,z;U)
=e^{-wG}\exp\left(w\sum_{m\ge1}
\frac{z^m g_m}{m}p_m(U)p_{-m}(U)\right).
\tag{6}
\]

The complete SU singlet is marked in \(w\) and unmarked in the degree variable \(z\). Let \(I_N^\Phi(w,z)\) be the original scalar gauge functional with test function \(\Phi_N(Q)\mathcal B_N(w,z)\). At \(w=z=1\) it is the filtered original index.

For a scalar-string partition \(\nu=(\ell_1,\ldots,\ell_k)\), set

\[
P_m^+=\sum_a \zeta_a^m S_{\ell_a}(x^m),\qquad
P_m^-=\sum_a \zeta_a^{-m}S_{\ell_a}(x^{-m}),
\]
\[
Q_\nu=1-P_1^+P_1^-/n,
\qquad
\mathcal A_\nu(w,z)
=e^{-wG}\exp\left(w\sum_{m\ge1}
\frac{z^m g_m}{m}P_m^+P_m^-\right).
\tag{7}
\]

Here \(\zeta_a\) are the center variables; the auxiliary degree marker is still \(z\). The exact completed exterior current is

\[
\mathscr J_{N,\nu}^{\Phi}(w,z)
=\frac{(-1)^{N-k}}{\prod_jm_j(\nu)!}
(x;x)_N x^{-E_N}
\operatorname{CT}^{\rm out}_{\zeta}
\left[\det K^\nu\,\Phi_N(Q_\nu)\mathcal A_\nu(w,z)\right],
\]
\[
E_N=N(N-1)/2,\qquad
K^\nu_{ab}=\frac1{1-x^{\ell_a}\zeta_a/\zeta_b}.
\tag{8}
\]

Restore each current through the original scalar chamber,

\[
\mathcal C_{N,\nu}^{\Phi}(w,z)
=D_N(x)^{-1}\mathscr J_{N,\nu}^{\Phi}(w,z),
\qquad D_N(x)=\prod_{j=2}^{N}(1-x^j).
\]

The inherited finite crossing identity gives

\[
\boxed{I_N^\Phi(w,z)
=\sum_{\nu\vdash N}\mathcal C_{N,\nu}^{\Phi}(w,z).}
\tag{9}
\]

It holds coefficientwise in the auxiliary markers and the original transverse grading. The norm below supplies the absolute convergence needed at \(w=z=1\). The degree of (2) may depend on rank: at each fixed rank it remains a finite Laurent polynomial, exactly within the imported identity's test-function class.

## Polynomial norm on a string alphabet

On \(|x|=|\zeta_a|=1\), every member of the string alphabet has modulus one. Thus \(P_1^-\) is the complex conjugate of \(P_1^+\), \(|P_1^+|\le N\), and \(Q_\nu\in[0,1]\). In particular,

\[
\sup_{|x|=|\zeta_a|=1}|\Phi_N(Q_\nu)|\le1.
\tag{10}
\]

More generally, the same bound holds for any degree-\(M\) Bernstein polynomial \(\sum_j c_j\binom Mj Q^j(1-Q)^{M-j}\) with \(|c_j|\le1\).

A degree-\(M\) polynomial in \(Q_\nu\) has scalar support inside \([-M(N-1),M(N-1)]\), and each center exponent lies between \(-M\) and \(M\). Its number of possible Laurent monomials is therefore at most

\[
L_{N,M}=[2M(N-1)+1](2M+1)^N.
\]

Parseval on the full scalar-and-center torus, followed by Cauchy–Schwarz over this finite support, gives

\[
\boxed{
\|\Phi_N(Q_\nu)\|_{1,\zeta}
\le W_{N,M}:=L_{N,M}^{1/2}
=\exp[O(N\log(N+1))]\quad(M=O(N^2)).}
\tag{11}
\]

This controls the entire Laurent coefficient norm, not merely a pointwise value on a regulated string. It is uniform over every partition \(\nu\), including all singleton and macroscopic strings.

## Marked endpoint norm and Laurent support

The endpoint identity

\[
\|(1-x)S_A(x)S_B(x^{-1})\|_1=2\min(A,B)
\]

and the separately retained singlet give, after summing all auxiliary marker coefficients absolutely,

\[
\sum_{r,D\ge0}
\|[w^rz^D]\mathcal A_\nu(w,z)\|_{1,t,\zeta}
\le\exp[(2\mathfrak c(\nu)+2)G(t)],
\]
\[
G(t)=\sum_{m\ge1}\frac{4t^m+2t^{2m}}{m(1-t^m)^2}.
\tag{12}
\]

Marking the pair term by \(z^m\) separates it from the SU term but causes no loss: the endpoint estimate already pays their triangle norms separately through \(2\mathfrak c+2\). Likewise, the ordinary insertion marker \(w\) preserves the factorial majorant. Arbitrary selected pairs \((r,D)\) are controlled by the same right side.

Multiplying by (11) and applying the inherited marked determinant norm gives, for any complete partition selection \(\mathcal S_N\) with \(C_N=\max_{\nu\in\mathcal S_N}\mathfrak c(\nu)\),

\[
\sum_{r,D}\|[w^rz^D]\mathscr P_{N,\mathcal S}^{\Phi}\|_{1,t}
\le B_N W_{N,M}\exp[(2C_N+2)G(t)],
\qquad B_N=2^{N-1}N!.
\tag{13}
\]

The scalar depth added by the filter must also be retained. Write \(H\) for the original transverse degree, to distinguish it from the auxiliary pair degree \(D\). Every filter monomial is a linear combination of products containing at most \(M\) factors \(P_1^+P_1^-\). A factor from string \(a\) to string \(b\) has scalar exponent at least \(1-\ell_b\) and endpoint mark mass one. These are the same lower endpoint and mark relation used in the sharp support proof in [signed-contact-assembly.md](signed-contact-assembly.md).

Combining these filter factors with the source monomial gives total endpoint mark mass at most \(H+M\). Repeating that proof with the combined outgoing and incoming marks yields

\[
\boxed{
\operatorname{val}_x
[\mathscr J_{N,\nu}^{\Phi}]_H
\ge-E_N-(N-1)(H+M).}
\tag{14}
\]

The factor \(D_N^{-1}\) is then expanded at zero. Put

\[
r_N=e^{-\tau/n},\qquad t_N'=t r_N^{-(N-1)}.
\]

The complete restored norm, including both scalar Laurent tails, obeys

\[
\boxed{
\sum_{r,D}\|[w^rz^D]\mathcal C_{N,\mathcal S}^{\Phi}\|_{r_N,t}
\le
\frac{r_N^{-E_N-(N-1)M}B_NW_{N,M}}{D_N(r_N)}
\exp[(2C_N+2)G(t_N')].}
\tag{15}
\]

For \(M=M_N=288000n\), the extra scalar logarithm is \(\tau(N-1)M/n=O(N)\); all other displayed prefactors have logarithm \(O(N\log N)\). Thus the large polynomial degree of the filter causes no quadratic-pressure cost.

In particular, for

\[
\mathcal S_N=\{\nu:\mathfrak c(\nu)\le n/16+2N\},
\tag{16}
\]

every complete \((r,D)\) subfamily of the filtered restored array has the same original coefficient and Gaussian caps as the unfiltered endpoint sector:

\[
E_{\rm end}<\frac{451}{80},
\qquad E_{\rm end,\kappa}<\frac{1201}{200}
\quad(\kappa\ge1).
\tag{17}
\]

The entire norm (15), not merely a local coefficient bound, implies the same cap after an arbitrary four-phase restriction on this \(t=1/2\) torus. This statement does not transport a hard original gauge indicator into the current.

## One common signed-current remainder

Let \(\mathcal R\) be the phase region from [phase-cover.md](phase-cover.md), represented on \(t=1/2\), and let \(\mathcal C_{\mathcal R,a}\) be its original four-dimensional restricted Cauchy integral. Define

\[
K_N=\lfloor2n/5\rfloor,\qquad R_N=\lfloor n/10\rfloor,
\]
\[
\boxed{
\mathfrak r_N^{\rm current}(a)
=\mathcal C_{\mathcal R,a}
\left[
\sum_{\nu\notin\mathcal S_N}
\sum_{\substack{D>K_N\\r>R_N}}
[w^rz^D]\mathcal C_{N,\nu}^{\Phi}(w,z)
\right].}
\tag{18}
\]

Every center current, sign, source mode, marker sum, and SU factor in (18) remains completed. In particular, the scalar-string center count is not identified with the component count of an original microscopic contact graph.

Here is the exact error decomposition and its controlled overlap. First remove the original phase complement; its cap is below \(145/24\). On \(\mathcal R\), replace the full integrand by the filtered integrand; (3)–(5) give the same ceiling. Remove the complete filtered endpoint class (16), with cap (17). Finally remove low degree and low insertion from the complementary endpoint class.

For the last two removals, use the exact identities

\[
I_N^\Phi(w,z)-\mathcal C_{N,\mathcal S}^{\Phi}(w,z)
=\sum_{\nu\notin\mathcal S_N}\mathcal C_{N,\nu}^{\Phi}(w,z).
\]

The low-degree part of \(I_N^\Phi\) has cap \(<6.04\) by [common-degree-sector.md](common-degree-sector.md), since \(|\Phi_N|\le1\) on the original unitary cycle. Its low-insertion, high-degree part has cap \(<73/15\) by the same arbitrary-subfamily theorem. The corresponding two small-endpoint overlaps are bounded by (15)–(17), because that norm sums all marker coefficients absolutely. Therefore the complementary-endpoint low-degree and low-insertion errors have ceilings equal to at most the maxima of these already proved bounds.

This proves

\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_N\frac1n
\log\left(1+\sum_{a\in W_{N,\epsilon}(\alpha_*)}
|c_N(a)-\mathfrak r_N^{\rm current}(a)|\right)
<\frac{145}{24}<S_*.}
\tag{19}
\]

Every error term has a complete entire-charge bound. Combining their Gaussian corrections gives an error below \(6.065<S_*\) for \(\kappa\ge16\). The two triangle inequalities therefore give the clipped identities for both original local rates, and the benchmark assertion is equivalent to the same assertion for (18). This is a new common remainder, rather than an unproved intersection of independently small arrays.

## Remaining limitation

The filter (2) carries first-gauge-moment information into the exact signed current, but it is not the hard matching cut of the original gauge torus. The latter still has no justified transport through the crossing formula. Likewise, an individual Hall–Littlewood permutation-dimension cut is not inserted into (18).

The retained current has extensive endpoint mass, extensive regular insertion count, and macroscopic pair-source degree on genuinely nonreal phases. Its signed amplitude and possible cancellation have not been evaluated. The construction supplies no benchmark lower bound, no complete upper bound at gravity, and no counterexample.
