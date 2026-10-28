# Scalar-localized Green resummation

Date: 2026-10-28. Fourth analytic batch. Status: exact signed resummation and controlled complete-charge truncation, awaiting independent review. No new benchmark entropy bound is claimed.

The complete Green/Kostka trace can be resummed before taking the scalar coefficient. Its scalar coefficient kernel is a positive Gram operator built from ordinary Schur multiplication and the actual finite-rank projector. At original scalar charge $a_1\le A$, the exact resummation uses only scalar partitions of size at most $A$, even when the separate Kostka polynomials have degree $O(N^3)$. The character signs remain inside the complete projected product, and the physical source is still signed.

A uniform weighted coefficient bound controls every selection of these scalar/source packets. Consequently scalar and source cutoffs of order $N^2$ also give arbitrarily small exponential errors in the complete four-charge Gaussian norm. This supplies a finite signed target for the high-degree remainder; it does not estimate that target at the gravitational entropy.

## Input and notation

The [entry](../ENTRY.md) and [current report](../output/report.md) were reread in full. The original problem is the [specified SU index](../input/81-n4-sym-index-dressed-entropy.md). The previous [complete shape bound](fifth-root-shape-bound.md) and [combined fifth-root remainder](fifth-root-nonresonant.md) are retained at their stated scope. This note works at the coefficient level and does not automatically intersect its scalar truncation with a sharp scalar-phase cut.

Use $(x,u,v,p)$ as the original independent fugacities, $q=xuv/p$, and

\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,
\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{1}
\]

Every source monomial has nonnegative scalar exponent. In the positive transverse grading $H=b+c+d$, every monomial of $g_m$ has degree at least $m$. The exact SU integral is

\[
I_N=(1-x)e^{-G}
\int_{U(N)}
\exp\left(\sum_{m\ge1}\frac{x^m}{m}|\operatorname{Tr}U^m|^2\right)
\exp\left(\sum_{m\ge1}\frac{g_m}{m}|\operatorname{Tr}U^m|^2\right)dU.
\tag{2}
\]

The two external factors in (2) are the complete SU subtraction. No absolute value or five-charge refinement changes the observable.

Let $\Lambda_D$ be the degree-$D$ symmetric-function space with its ordinary positive Hall inner product. Schur functions form an orthonormal basis, as do the normalized power sums

\[
e_\nu=p_\nu/\sqrt{z_\nu},\qquad
z_\nu=\prod_m m^{\nu_m}\nu_m!.
\]

Let $\Pi_N$ be the orthogonal projection onto Schur functions with at most $N$ rows. For a partition $\kappa$, let $M_\kappa$ denote multiplication by $s_\kappa$. It maps $\Lambda_D$ into $\Lambda_{D+|\kappa|}$; its adjoint is taken in the ordinary Hall inner product. Finally,

\[
\mathcal T_g e_\nu=g_\nu e_\nu,
\qquad g_\nu=\prod_mg_m^{\nu_m}.
\tag{3}
\]

The operator $\mathcal T_g$ is generally complex and its original charge coefficients have signs.

## Complete Green kernel

Define the formal scalar operator

\[
\boxed{
\mathcal A_N(x)=\sum_\kappa x^{|\kappa|}
M_\kappa^*\Pi_NM_\kappa.}
\tag{4}
\]

At any fixed scalar power and symmetric degree the sum is finite. The identity with the complete Green/Kostka kernel is

\[
\boxed{
\langle s_\mu,\mathcal A_N(x)s_\nu\rangle
=\sum_{\substack{\lambda\vdash D\\\ell(\lambda)\le N}}
\frac{K_{\mu\lambda}(x)K_{\nu\lambda}(x)}
{b_\lambda(x)(x;x)_{N-\ell(\lambda)}},
\quad |\mu|=|\nu|=D.}
\tag{5}
\]

Here $b_\lambda(x)=\prod_j(x;x)_{m_j(\lambda)}$, with the same Hall–Littlewood normalization as the preceding shape note.

There is a direct proof of (5). In the scalar Haar pairing, expand $s_\mu=\sum_\lambda K_{\mu\lambda}(x)P_\lambda$ and use finite-rank Hall–Littlewood orthogonality. This gives the right side. Alternatively, expand the complete scalar Cauchy kernel as

\[
\exp\left(\sum_{m\ge1}\frac{x^m}{m}
p_m(U)p_m(U^{-1})\right)
=\sum_\kappa x^{|\kappa|}s_\kappa(U)s_\kappa(U^{-1}),
\]

and apply ordinary Schur orthogonality after multiplying by $s_\mu$ and $s_\nu$. This gives (4). These standard identities are stated with compatible normalizations in [Huang, Section 2.2–2.3](https://arxiv.org/html/2610.18452v1#S2.SS2); the equality of the two complete kernels is the resummation used here.

Thus all the potentially long scalar polynomials and all their scalar denominators in (5) have been combined before scalar extraction. No individual Kostka coefficient or Hall–Littlewood diagonal term is replaced by an unsigned lower estimate.

Taking the graded trace against (3) gives the exact original index

\[
\boxed{
I_N=(1-x)e^{-G}\sum_{D\ge0}
\operatorname{Tr}_{\Lambda_D}(\mathcal A_N(x)\mathcal T_g).}
\tag{6}
\]

The identity can also be proved directly from (2) by its scalar Cauchy expansion and the regular-source power-sum expansion. It therefore does not require analytic convergence of a Hall–Littlewood shape sum at large source activities.

## Explicit signed packet

Set

\[
w_{N,\kappa}(\nu)
=\|\Pi_NM_\kappa e_\nu\|_{\rm H}^2\ge0.
\tag{7}
\]

Then (6) becomes

\[
\boxed{
I_N=(1-x)e^{-G}
\sum_{\kappa,\nu}x^{|\kappa|}w_{N,\kappa}(\nu)g_\nu.}
\tag{8}
\]

The weights are explicit finite representation-theoretic numbers:

\[
\boxed{
w_{N,\kappa}(\nu)
=\frac1{z_\nu}
\sum_{\substack{\rho\vdash |\kappa|+|\nu|\\\ell(\rho)\le N}}
\left(\sum_{\mu\vdash|\nu|}
\chi^\mu(\nu)c_{\kappa\mu}^{\rho}\right)^2.}
\tag{9}
\]

Here $c_{\kappa\mu}^{\rho}$ is the Littlewood–Richardson coefficient. The symmetric-group character signs in the inner sum are retained before squaring. Estimating the individual characters in that sum separately would define a different, larger kernel.

The scalar partition $\kappa$ records actual scalar-reference degree, while $\nu$ records regular-source symmetric degree. Neither is a new physical charge or an independently tuned fugacity. The four original charge variables remain in $x^{|\kappa|}g_\nu$ and in the full singlet factor.

Since all other scalar powers are nonnegative, every original coefficient with $0\le a_1\le A$ uses only $|\kappa|\le A$. Since $H(g_\nu)\ge|\nu|$ and the singlet has nonnegative $H$, every coefficient with $H\le B$ uses only $|\nu|\le B$. Thus

\[
\boxed{
\mathsf P_{a_1\le A,\,H\le B}I_N
=\mathsf P_{a_1\le A,\,H\le B}
(1-x)e^{-G}
\sum_{\substack{|\kappa|\le A\\|\nu|\le B}}
x^{|\kappa|}w_{N,\kappa}(\nu)g_\nu.}
\tag{10}
\]

This is exact, including at $A,B=O(N^2)$. The number of partition labels in (9)–(10) is $\exp[O_{A/n,B/n}(N)]$ when $A,B=O(n)$; every degree is at most $A+B$. There is no remaining $O(N^3)$ scalar degree in a Green polynomial. The coefficient projection still sits outside the complete source and SU convolution.

Equation (10) also respects a complete regular-source degree selection, such as $|\nu|>73n/100$. Indeed (5) is an identity separately on each $\Lambda_D$, so the entire Hall–Littlewood degree block resums without changing that selection. A restriction on individual Hall–Littlewood shapes, such as $M_\lambda>e^{3n}$, is not the same as an ordinary Schur projector; its already-controlled subtraction must be retained separately.

## Exact unrestricted operator

Put $\Pi_\infty=1$ and $u_\kappa(\nu)=\|M_\kappa e_\nu\|^2$. Then

\[
0\le M_\kappa^*\Pi_NM_\kappa\le M_\kappa^*M_\kappa
\tag{11}
\]

as positive operators, coefficient by coefficient in the scalar partition expansion. The unrestricted operator is diagonal in the power-sum basis:

\[
\boxed{
\mathcal A_\infty(x)e_\nu
=\prod_{m\ge1}(1-x^m)^{-\nu_m-1}e_\nu.}
\tag{12}
\]

To verify (12), change the orthonormal scalar multiplier basis at each degree from Schur functions to normalized power sums. The diagonal contribution of a scalar occupation $\sigma$ is

\[
\frac{\|p_\sigma e_\nu\|^2}{z_\sigma}
=\prod_m\binom{\nu_m+\sigma_m}{\sigma_m}.
\]

Summing all occupations gives the product in (12). In particular,

\[
\sum_\kappa r^{|\kappa|}u_\kappa(\nu)
=Z_{\rm sc}(r)\prod_m(1-r^m)^{-\nu_m},
\qquad Z_{\rm sc}(r)=\prod_{j\ge1}(1-r^j)^{-1}.
\tag{13}
\]

This exact comparison controls packet tails; it does not replace the finite-rank projector in the retained signed trace.

For example, on degree $D$,

\[
\|[x^k]\mathcal A_N(x)\|
\le[x^k]Z_{\rm sc}(x)(1-x)^{-D}.
\tag{14}
\]

The right side is attained by the degree-$D$ occupation $(1^D)$ for the unrestricted operator. At $k,D=O(n)$ its logarithm can have order $n$. Thus scalar localization supplies a finite exact packet, not a subquadratic operator norm for free.

## Uniform weighted coefficient bound

For original-charge series use

\[
\|F\|_{r,t}
=\sum_{a,b,c,d}|[x^au^bv^cp^d]F|r^a t^{b+c+d}.
\]

The preceding [physical source calculation](fifth-root-shape-bound.md) gives

\[
\mathcal G(t)=\|g\|_{1,t}
=\frac{8t-2t^2}{(1-t)^2},
\qquad
\|g_m\|_{r,t}\le\mathcal G(t^m)\le\mathcal G(t)^m.
\tag{15}
\]

Let $\Omega_N$ be any selection of pairs $(\kappa,\nu)$, possibly depending on rank, and define its complete packet

\[
F_{N,\Omega}
=(1-x)e^{-G}
\sum_{(\kappa,\nu)\in\Omega_N}
x^{|\kappa|}w_{N,\kappa}(\nu)g_\nu.
\]

If $0<r,t<1$ and $\mathcal G(t)<1-r$, then

\[
\boxed{
\|F_{N,\Omega}\|_{r,t}
\le C_{r,t}:=(1+r)
\exp\left(\sum_m\frac{\mathcal G(t^m)}m\right)
Z_{\rm sc}(r)
\prod_{m\ge1}
\left(1-\frac{\mathcal G(t^m)}{1-r^m}\right)^{-1}<\infty.}
\tag{16}
\]

The constant is independent of $N$ and of the selection. To prove (16), use (11) on each power-sum diagonal, take the physical source coefficient norm, and then sum the unrestricted expression (13). The remaining sum over $\nu$ is a product of geometric series. The condition makes every ratio less than one and their sum finite. The singlet exponential is bounded as a whole before source extraction.

An explicit common choice is $r=1/2$, $t=1/100$: here $\mathcal G(t)=798/9801<1/10<1-r$. The same bound applies with $w_{N,\kappa}(\nu)$ replaced by

\[
\overline w_{N,\kappa}(\nu)
=\|(1-\Pi_N)M_\kappa e_\nu\|^2,
\tag{17}
\]

or by any selection of complete allowed or forbidden output Schur channels in (9). The inner signed character sum remains complete. No bound for a separately absolutized character summand is used.

## Complete Gaussian tail

The uniform estimate (16) upgrades (10) to the actual four-charge norm, including all tails. Fix the explicit small torus above and put

\[
\Lambda=(\log2,\log100,\log100,\log100),\qquad
v=(0,1,1,1).
\tag{18}
\]

Every selected packet coefficient obeys $|f_N(a)|\le C e^{\Lambda\cdot a}$. The tail with $|\kappa|>An$ is supported in $a_1>An$; the tail with $|\nu|>Bn$ is supported in $v\cdot a>Bn$. These support statements survive the full singlet factor.

For the localized norm

\[
\|f\|_{N,\kappa,\alpha}^2
=\sum_a|f(a)|^2e^{-2\kappa|a-n\alpha|^2/n},
\]

Gaussian square completion gives the respective upper rates

\[
\begin{aligned}
R_{\rm sc}(A)
={}&\Lambda\cdot\alpha+\frac{|\Lambda|^2}{4\kappa}
-\kappa\left(A-\alpha_1-\frac{\Lambda_1}{2\kappa}\right)_+^2,\\
R_{\rm src}(B)
={}&\Lambda\cdot\alpha+\frac{|\Lambda|^2}{4\kappa}
-\frac\kappa3
\left(B-H(\alpha)-\frac{3\log100}{2\kappa}\right)_+^2.
\end{aligned}
\tag{19}
\]

The Gaussian lattice prefactors have logarithm $o(n)$. On any fixed compact set of targets and for $\kappa\ge\kappa_0>0$, choosing fixed $A,B$ sufficiently large makes both rates smaller than any prescribed negative constant. This follows directly by replacing the positive prefactor terms by their compact upper bounds, the shifts by their values at $\kappa_0$, and the negative quadratic coefficient by $\kappa_0$.

Therefore the finite packet on the right side of (10), with $A$ and $B$ proportional to $n$, differs from the original index by an arbitrarily exponentially small complete Gaussian error. The statement also holds after any complete source-degree selection. For a fixed local coefficient window, once its scalar and transverse charges lie below the cutoffs, the packet is exact there rather than merely close.

This gives a controlled finite high-degree representation compatible with the previous degree exclusion: retain $73n/100<D\le Bn$ and $|\kappa|\le An$, together with the full physical source factors in (8). The low-degree error remains the earlier strict benchmark error, and the scalar/source upper tails can be made arbitrarily smaller. No new value for the retained pressure is asserted.

## Forbidden-product form

There is a second exact form that subtracts the stable gas before estimating the finite-rank effect. Taking the unrestricted trace in (12) gives

\[
\operatorname{Tr}(\mathcal A_\infty(x)\mathcal T_g)
=Z_{\rm sc}(x)\prod_m(1-h_m)^{-1}.
\]

Hence the same rank-independent stable SU series used in [character-singlet-lower.md](character-singlet-lower.md) is

\[
\mathcal S=(1-x)e^{-G}Z_{\rm sc}(x)
\prod_m\frac{(1-p^m)(1-q^m)}{(1-u^m)(1-v^m)}.
\]

The exact physical finite-rank defect is

\[
\boxed{
\mathcal S-I_N
=(1-x)e^{-G}
\sum_{\kappa,\nu}x^{|\kappa|}
\overline w_{N,\kappa}(\nu)g_\nu.}
\tag{20}
\]

Formula (9) for this kernel has $\ell(\rho)>N$ in place of $\ell(\rho)\le N$. Thus it is a complete forbidden-product Gram sum, with all character signs retained inside the tensor-product channel.

The stable series has subquadratic coefficient growth on every quadratic prefix and in the complete Gaussian norm, as proved in the linked note. Consequently the full defect (20) has the same original local rates and positive Gaussian pressure envelopes as the index. Equations (16)–(19) apply to this defect as well, so its scalar/source finite packet is an equivalent target.

A source-degree truncation of the stable series is not automatically negligible merely because the complete stable series is. The original high-$D$ form preceding (20) and the complete forbidden-product form (20) are therefore kept as two explicit alternatives. Any further mixing of their source-degree cuts must retain the stable overlap.

## Scalar support and remaining limitation

The companion [Kostka support proof](scalar-kostka-support.md) retains a different piece of scalar-localized information before resummation. For $k=\lambda_1$, define

\[
E_k(\mu)=\sum_i\sum_{j\ge1}(\mu_i-jk)_+.
\]

It proves $\operatorname{val}_xK_{\mu\lambda}\ge E_k(\mu)$, with a stronger transportation-cost form involving the conjugate content $\lambda'$. Hence a paired Green contribution at original scalar charge at most $A$ requires $E_k(\mu)+E_k(\omega)\le A$. For rectangular $\lambda=(k^N)$, the coupled condition is

\[
N\left(\frac1{\ell(\mu)}+\frac1{\ell(\omega)}\right)
\le2+\frac{2A}{D}.
\tag{21}
\]

Each retained channel has at least $ND/(D+2A)$ rows, and a diagonal channel has the stronger bound $\ell(\mu)\ge ND/(D+A)$. At quadratic $D,A$, these are macroscopic row counts. This supports retaining the actual finite-rank projector in (4), rather than replacing its source channels by a small-rank approximation.

The independent [low-charge asymptotic analysis](kostka-scalar-localization.md) also finds positive quadratic lower growth for explicit scalar-truncated Kostka Grams in the remaining macroscopic regime. In particular, its rectangle $\lambda=(5(N-1))^N$ has both $D\sim5n$ and a scalar cutoff $A\sim5n$, with Gram lower rate at least $\log(144/11)-3/2>0$. This shape has full Newton length and contributes to the regular scalar part, so a root-pole cutoff would not remove the issue. The Gram statement does not give an index lower bound, because the complete source is signed. It does rule out a blanket argument that the low scalar charge makes every relevant Gram subquadratic. The same analysis distinguishes a truncated Gram from the stronger absolute Green coefficient norm; they are not interchangeable without a proved comparison.

The new resummation avoids that replacement. It gives (8)–(10) with the exact character cancellations, the full finite-rank singlet projection, and a rigorous whole-Gaussian tail estimate. The unresolved quantity is the completed signed source trace of its finite macroscopic packet. Positivity of its scalar Gram kernel is not positivity of its original four-charge coefficients.

Finally, a sharp scalar-phase restriction mixes scalar Fourier degrees. The exact implication $a_1\le A\Rightarrow|\kappa|\le A$ applies to the unrestricted scalar coefficient extraction in (10), and to its coefficient-defined localized norm. It is not a truncation rule for an arbitrary phase-restricted integral. The earlier phase-box remainders retain their scalar series unless a separate overlap or Fourier-tail estimate is supplied.

No finite-rank experiment or entropy optimization was performed. The inherited convergence, stable-gas, and shape bounds are used at their recorded evidence status. The complete benchmark upper bound and the missing lower bound remain unchanged.
