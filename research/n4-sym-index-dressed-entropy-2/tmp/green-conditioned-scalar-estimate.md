# Quantitative test of scalar conditioning at the Green endpoint

Date: 2026-10-28. Sixteenth exploration, baseline \(\texttt{5427491}\). Status: the proposed positive scalar-conditioning mechanism does not give the requested signed Green estimate. The actual adjoint Green weight is exponentially close to one on a gauge neighborhood that has zero quadratic scalar-conditioning cost simultaneously for every layer in the original target window. This is a quantitative failure of that proposed localization gain. It is not a lower bound for the signed current, and no improvement of the \(733/1000\) ceiling or bound at \(7/10\) is established.

The full unit entry, sixteenth coordination, report completion requirement, and [actual Green reduction](../work/neutral-gram-pressure.md) were read. The complete [scalar conditioning](../work/fourth-charge-extraction.md) and [positive coefficient geometry](../work/scalar-coefficient-geometry.md) are inputs. The helper path was checked absent before writing. The Markdown style skill is used. No numerical scan, unchanged-proof review, report edit, commit, or delegation was performed.

## Named estimate under test

The requested current is
\[
J_{N,K}(a)=\int_{SU(N)}
w_{K_N^\star}(Q_N)\,
\Gamma_N(Q_N,\mathscr C_N^\dagger F_{N,a})\,dU,
\qquad F_{N,a}(U)=[X^a]e^{S_N(X,U)},
\]
\[
Q_N=\sum_{m\ge1}\frac{a_m}{m}|p_m|^2,\qquad
a_m=\Lambda\mathfrak q^m,\qquad
K_N^\star=\lfloor\kappa_B^\star N^2\rfloor.
\tag{1}
\]
Every physical mode, original SU subtraction, and the physical balance \(q=xuv/p\) remain in \(F_{N,a}\). The parent target is the complete fixed-strength Gaussian upper rate at \(\alpha_\star=(1,544/3375,544/3375,0)\) at most \(7/10\), improving the inherited ceiling below \(733/1000\).

The mechanism tested here was whether the nonlocal Green insertion supplies an additional exponential cost under the complete scalar-conditioned measure. It does not obtain such a cost on the common family below.

## Exact adjoint test weight

Let
\[
\Psi_N(q)=\sum_{k>K_N^\star}e^{-q}\frac{q^k}{k!},
\qquad
g_N^\infty=\int_{SU(N)}\Psi_N(Q_N)\,dU.
\tag{2}
\]
This is the complete infinite upper Poisson tail; no neutral degree is omitted in this definition. Its derivative is \(\Psi_N'(q)=w_{K_N^\star}(q)\).

Self-adjointness of the positive Haar Casimir \(\mathscr C_N=-\mathscr L_N\), with constants annihilated by \(\mathscr C_N^\dagger\), gives exactly
\[
\boxed{
J_{N,K}(a)
=\int_{SU(N)}\psi_N(U)F_{N,a}(U)\,dU,
\qquad
\psi_N=\Psi_N(Q_N)-g_N^\infty.}
\tag{3}
\]
Indeed
\[
J_{N,K}
=\langle\Psi_N(Q_N),\mathscr C_N\mathscr C_N^\dagger F_{N,a}\rangle
=\langle\Psi_N(Q_N),F_{N,a}-c_N(a)\rangle.
\]
The coefficient is extracted before this operation. Equation (3) retains the complete constant projection, rather than dropping it from the Green inverse. It is used only to test an estimate; it is not itself counted as one.

The multiplier satisfies \(|\psi_N|\le1\), is independent of the physical fugacities, and is invariant under common gauge rotation. Consequently the existing complete scalar convolution applies:
\[
\boxed{
J_{N,K}(A,\beta)
=\int_{U(N)}\psi_N(U)
\sum_{j=0}^{M+1}
Q_{N;\beta,j}(U)h_{A-j}[U\otimes U^{-1}]\,dU.}
\tag{4}
\]
Here \(M=H(\beta)+\min(\beta_1,\beta_2)\), and the entire polynomial \(Q_{N;\beta}\), including its original scalar SU factor, is precisely that of the conditioning input. Neither its signs nor any layer \(A-j\) are removed.

## The actual Green weight on the common scalar family

Use the bounded Poisson-kernel density
\[
d\rho(\theta)
=\frac{1-\tau^2}{2\pi(1-2\tau\cos\theta+\tau^2)}\,d\theta,
\qquad \tau=3^{-1/2}.
\tag{5}
\]
It has \(\rho_m=3^{-m/2}\),
\[
\mathcal A_c(\rho)=1/2,\qquad
\mathcal E(\rho)=\log(3/2).
\]
Let \(\mathcal B_N\) be its actual quantile box from the scalar coefficient theorem. Uniformly on this box,
\[
|p_1(U)/N|^2\longrightarrow1/3.
\]
Thus, for every sufficiently large integer rank,
\[
Q_N(U)\ge(a_1/4)N^2\qquad(U\in\mathcal B_N).
\tag{6}
\]
Every higher mode is present in \(Q_N\); discarding its nonnegative contribution only proves this lower estimate.

The fixed parameters give
\[
\kappa_B^\star/a_1<3/10240<1/8.
\]
The complete Poisson lower-tail bound therefore yields
\[
\boxed{
0\le1-\Psi_N(Q_N(U))
\le e^{-a_1N^2/32}
\qquad(U\in\mathcal B_N)}
\tag{7}
\]
for large rank. One may use the lower-tail exponent at a threshold no greater than half the mean; \((1-\log2)/2>1/8\).

The centering constant in (3) is also controlled with the entire Haar cycle. Set
\[
s=1+\frac1{2a_1}>1.
\]
The complete positive double-trace Schur bound gives
\[
\int_{SU(N)}e^{(s-1)Q_N}\,dU
\le\prod_{m\ge1}
\left(1-\frac{a_m}{2a_1}\right)^{-1}
=:C_s<\infty.
\]
The product converges and is independent of rank. Hence
\[
g_N^\infty\le C_s\,s^{-K_N^\star-1}
\le e^{-\kappa_B^\star N^2/(8a_1)}
\tag{8}
\]
for all sufficiently large ranks. The last inequality uses \(a_1\ge1\) and absorbs the fixed prefactor after the rank limit.

Combining (7) and (8), with
\[
c_B=\frac{\kappa_B^\star}{8a_1}>0,
\]
proves the new quantitative statement
\[
\boxed{
\sup_{U\in\mathcal B_N}|\psi_N(U)-1|
\le2e^{-c_BN^2}.}
\tag{9}
\]
In particular \(\psi_N>0\) on this whole box eventually. The apparent localization of the bare endpoint \(w_{K_N^\star}\) is not a localization of the actual adjoint Green test: (9) is the effect after the complete inverse and constant projection are retained.

## No scalar-conditioning gain on the whole window

At the original window of radius \(1/1000\) about \(\alpha_\star\), the conditioning input proves that every scalar layer in the full convolution (4) has
\[
(A-j)/N^2\in[51/100,1001/1000]
\]
for all sufficiently large ranks. This complete interval lies above \(\mathcal A_c(\rho)=1/2\). For the actual normalized scalar measures
\[
d\nu_{N,A-j}
=\frac{h_{A-j}[U\otimes U^{-1}]}{p_N(A-j)}\,dU,
\]
the common box obeys
\[
N^{-2}\log\nu_{N,A-j}(\mathcal B_N)\longrightarrow0
\tag{10}
\]
uniformly over every required charge and every layer.

Equation (9) therefore gives, for those same complete layers,
\[
\boxed{
\int_{\mathcal B_N}\psi_N\,d\nu_{N,A-j}
=\nu_{N,A-j}(\mathcal B_N)
\{1+O(e^{-c_BN^2})\},}
\tag{11}
\]
and its ordinary logarithmic rate is zero. The same holds with \(|\psi_N|\). This estimate concerns the actual Green test weight, not an arbitrary bounded multiplier or a selected fixed scalar charge.

Thus the proposed gain from positive scalar conditioning and Green localization is absent on a single family that survives every scalar layer in the target window. It cannot supply a uniform extra quadratic cost merely from scalar conditioning, the bound \(|\psi_N|\le1\), or the original neutral endpoint size.

## Failure of the named estimate and reassessment

No bound at \(7/10\) follows from (9)–(11). The full signed insertion
\[
\sum_j Q_{N;\beta,j}(U)\,h_{A-j}[U\otimes U^{-1}]
\]
can still cancel on the box and across its complete gauge complement. Equations (10)–(11) neither assert that it is large there nor supply a lower bound for \(J_{N,K}\).

The mechanism has therefore been stopped at its quantitative viability test. Continuing it would require a new estimate of the complete signed \(Q\)-correlation in (4), which is exactly the missing condition; relabeling (4) as a Doob transform does not provide it. No scalar root, polynomial forcing, heat end, fourth charge, or exterior phase has been discarded.

The requested signed Green upper bound and the original entropy comparison remain unresolved by this helper.
