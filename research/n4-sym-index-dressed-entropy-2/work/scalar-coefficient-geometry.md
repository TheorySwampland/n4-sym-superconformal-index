# Complete scalar coefficient at a gauge density

Date: 2026-10-28. Fifteenth analytic batch, starting at `e8f2f40`. Status: an exact quadratic-scale asymptotic for the complete positive scalar coefficient at every positive scalar-charge density, uniformly on quantile gauge boxes. It evaluates the scalar cost of the corresponding microcanonical gauge-density block. It does not estimate the signed transverse insertion or the original index entropy. The new derivation awaits independent review.

The full [entry](../ENTRY.md) and [coordination](../tmp/fifteenth-coordination.md) were read. The Markdown style skill is applied. No numerical scan, independent review, source truncation in the final kernel, old-proof rerun, report edit, commit, or delegation was performed. This companion supplies a positive scalar-kernel input to the separately assigned neutral Gram calculation.

## Result

Let \(d\rho(\theta)=\varrho(\theta)d\theta\) be a probability measure on the circle with bounded density. Write

\[
\rho_m=\int e^{im\theta}\,d\rho(\theta),\qquad
\rho_1\ne0,
\]
\[
\mathcal E(\rho)=\sum_{m\ge1}\frac{|\rho_m|^2}{m},
\qquad
\mathcal A_c(\rho)=\sum_{m\ge1}|\rho_m|^2
=\frac{2\pi\int\varrho(\theta)^2d\theta-1}{2}.
\tag{1}
\]

Both series converge. Put \(n=N^2\), choose quantile eigenangles for \(\rho\), and allow each eigenangle to vary in a box of width \(N^{-3}\). For every integer sequence \(A_N\) with \(A_N/n\to a>0\), the complete scalar coefficient obeys, uniformly on that box,

\[
\boxed{
\frac1n\log h_{A_N}[U_N\otimes U_N^{-1}]
\longrightarrow
\Phi_a(\rho)
:=\inf_{0<r\le1}
\left\{-a\log r+
\sum_{m\ge1}\frac{r^m|\rho_m|^2}{m}\right\}.
}
\tag{2}
\]

Every scalar mode is retained in \(h_{A_N}\). This is an asymptotic for its actual integer coefficient through every integer rank, with no scalar-root subsequence or unresolved polynomial term.

The statement is uniform over compact positive scalar-density intervals. For every \(0<a_-<a_+<\infty\),

\[
\boxed{
\sup_{\substack{A/n\in[a_-,a_+]\\U\text{ in the quantile box}}}
\left|\frac1n\log h_A[U\otimes U^{-1}]
-\Phi_{A/n}(\rho)\right|\longrightarrow0.
}
\tag{2a}
\]

The minimizer and its range are explicit. If \(0<a<\mathcal A_c\), there is a unique \(r_a\in(0,1)\) satisfying

\[
\sum_{m\ge1}r_a^m|\rho_m|^2=a,
\qquad
\Phi_a(\rho)
=\sum_{m\ge1}\frac{r_a^m|\rho_m|^2}{m}-a\log r_a.
\tag{3}
\]

If \(a\ge\mathcal A_c\), the minimizer is the scalar boundary and

\[
\boxed{\Phi_a(\rho)=\mathcal E(\rho).}
\tag{4}
\]

The microcanonical scalar measure is

\[
d\nu_{N,A}(U)
=\frac{h_A[U\otimes U^{-1}]}{p_N(A)}\,dU,
\qquad
p_N(A)=\#\{\lambda\vdash A:\ell(\lambda)\le N\}.
\tag{5}
\]

Its actual mass on the quantile box has the rate

\[
\boxed{
\frac1n\log\nu_{N,A_N}(\text{quantile box})
\longrightarrow
\Phi_a(\rho)-\mathcal E(\rho).
}
\tag{6}
\]

In particular, the complete scalar coefficient cancels the quadratic Haar cost when \(a\ge\mathcal A_c\). Below that threshold the residual cost is exactly \(\mathcal E-\Phi_a>0\).

The convergence in (6) is likewise uniform for \(A/n\) in compact positive intervals. Thus one actual quantile gauge neighborhood has zero quadratic \(\nu_{N,A}\) cost simultaneously for every scalar charge whose density lies in a fixed compact subset of \([\mathcal A_c,\infty)\). This is a lower statement for the complete positive kernel on that neighborhood; it assigns no sign to a transverse source insertion.

## Positive scalar kernel

Write \(P_m(U)=\operatorname{Tr}U^m\). The exact complete scalar identity is

\[
\sum_{A\ge0}h_A[U\otimes U^{-1}]x^A
=\exp\left[\sum_{m\ge1}\frac{|P_m(U)|^2}{m}x^m\right]
=\det\bigl(I-x(U\otimes U^{-1})\bigr)^{-1}.
\tag{7}
\]

All coefficients of every exponential factor in the middle expression are nonnegative. Independently, Cauchy's character identity gives

\[
h_A[U\otimes U^{-1}]
=\sum_{\substack{\lambda\vdash A\\\ell(\lambda)\le N}}
|s_\lambda(U)|^2\ge0.
\tag{8}
\]

These are identities for the full scalar kernel before its asymptotic is taken. The lower bound below can select positive terms because the **entire** unused-mode complement in (7) has nonnegative coefficients. No analogous sign is assigned to the physical regular-source polynomial.

Quantile approximation gives

\[
\left|\frac{P_m(U_N)}N-\rho_m\right|
\le C\frac mN
\tag{9}
\]

uniformly on the indicated boxes. One proof integrates the Lipschitz error of \(e^{im\theta}\) on successive quantile intervals; their lengths sum to \(2\pi\). The additional box displacement contributes only \(mN^{-3}\).

## Complete upper bound

For every fixed \(0<r<1\), positivity in (7) gives

\[
h_{A_N}[U_N\otimes U_N^{-1}]r^{A_N}
\le\exp\left[\sum_{m\ge1}\frac{r^m|P_m(U_N)|^2}{m}\right].
\tag{10}
\]

The fixed-mode convergence in (9), together with \(|P_m|/N\le1\), controls the complete geometric tail. Hence

\[
\limsup_N\frac1n\log h_{A_N}
\le-a\log r+
\sum_{m\ge1}\frac{r^m|\rho_m|^2}{m}.
\tag{11}
\]

Take the infimum over \(r<1\), including its \(r\uparrow1\) limit. This proves the upper direction in (2) without selecting a scalar root or replacing the full kernel by its finite head.

For
\(F_\rho(r)=\sum_m r^m|\rho_m|^2/m\),
the logarithmic derivative is
\(rF_\rho'(r)=\sum_m r^m|\rho_m|^2\).
It increases strictly from zero to \(\mathcal A_c\), since \(\rho_1\ne0\). This proves the minimizer statements (3)–(4).

## A finite-rank harmonic with enough scalar weight

Set \(J_N=\lfloor N^{1/3}\rfloor\). Equation (9) and Cauchy–Schwarz imply

\[
\sum_{m=1}^{J_N}\frac{|P_m|^2}{n}
\le\mathcal A_c+o(1),
\tag{12}
\]

uniformly on the quantile box. Indeed the sum of squared errors is
\(O(J_N^3/N^2)=o(1)\), and the cross term is bounded by its square root times \(\sqrt{\mathcal A_c}\).

For every integer \(M\), Fejér positivity gives

\[
n+2\sum_{m=1}^M
\left(1-\frac m{M+1}\right)|P_m|^2
=\sum_{i,j}F_M(\theta_i-\theta_j)
\ge N(M+1).
\tag{13}
\]

Choose a fixed \(C_0>1+2\mathcal A_c\) and take \(M=\lceil C_0N\rceil\). After subtracting the modes at most \(J_N\) using (12), a positive multiple of \(n\) remains in (13). Thus every configuration in the box has an actual mode

\[
\boxed{
J_N<m_N\le C_0N+1,
\qquad |P_{m_N}(U_N)|^2\ge c_0N,
}
\tag{14}
\]

for a fixed \(c_0>0\). The mode may depend on the configuration and rank; the bounds are uniform. Its existence uses the finite-rank eigenangles themselves. No nonanalyticity or nonexponential Fourier-tail assumption on the limiting density is needed.

## Exact scalar-charge filling

Choose a trial \(r\in(0,1]\) such that

\[
\mathcal A(r):=\sum_{m\ge1}r^m|\rho_m|^2<a.
\tag{15}
\]

For \(a\le\mathcal A_c\), take \(r<r_a\), interpreting \(r_a=1\) at equality. Taking the strict inequality before the rank limit also covers finite-Fourier densities and arbitrary sequences \(A_N/n\to a\). For \(a>\mathcal A_c\), \(r=1\) is allowed.

Fix a finite head \(1\le m\le J\), independent of rank, and write

\[
b_{m,N}=\frac{|P_m|^2}{m},
\qquad q_{m,N}=r^m b_{m,N}.
\tag{16}
\]

Eventually \(m_N>J\), so the filling mode (14) is outside this head. For \(2\le m\le J\), choose a nonnegative integer \(k_{m,N}\) within one of \(q_{m,N}\), and put
\(S_{J,N}=\sum_{m=2}^Jmk_{m,N}\).
Choose \(k_N\) nearest to

\[
\frac{A_N-S_{J,N}-q_{1,N}}{m_N},
\qquad
k_{1,N}=A_N-S_{J,N}-m_Nk_N.
\tag{17}
\]

By (15), \(k_N\) is nonnegative for all large ranks. Also

\[
|k_{1,N}-q_{1,N}|\le m_N/2=O(N),
\qquad q_{1,N}\asymp n,
\tag{18}
\]

so \(k_{1,N}\ge0\). These chosen counts have total scalar charge exactly \(A_N\), at every integer rank and for every integer \(A_N\). The mode-one count supplies the residue correction; no divisibility condition is imposed on the filling mode.

For the fixed head, the identity

\[
\frac{b_{m,N}^{k_{m,N}}}{k_{m,N}!}
=e^{q_{m,N}}r^{-mk_{m,N}}
\mathbb P\{\operatorname{Poisson}(q_{m,N})=k_{m,N}\}
\tag{19}
\]

and elementary factorial estimates give

\[
\frac1n\log\prod_{m=1}^J
\frac{b_{m,N}^{k_{m,N}}}{k_{m,N}!}
\longrightarrow
\sum_{m=1}^J\frac{r^m|\rho_m|^2}{m}
-\log r\sum_{m=1}^Jr^m|\rho_m|^2.
\tag{20}
\]

For modes with nonzero limiting moment, the counts at their tilted means have only logarithmic Poisson cost; (18) changes the mode-one count by at most a constant times its standard deviation. A zero limiting moment contributes \(o(n)\) to (20). The head energy differs from its tilted mean by \(O(N)\), which also changes its \(-\log r\) term by only \(O(N)\). These estimates are uniform on the box.

The filling coefficient costs no quadratic rate. From \(k!\le k^k\), (14), and \(m_Nk_N\le A_N\),

\[
\log\frac{(|P_{m_N}|^2/m_N)^{k_N}}{k_N!}
\ge-O\!\left(\frac{n\log N}{m_N}\right)
\ge-O(n^{5/6}\log N)=o(n).
\tag{21}
\]

Choose the constant term in every other factor of (7). The full unused-mode complement is nonnegative, so the product just constructed is a rigorous lower bound for the complete coefficient \(h_{A_N}\). Combining (20)–(21), then sending \(J\to\infty\) after the rank limit, proves

\[
\liminf_N\frac1n\log h_{A_N}
\ge F_\rho(r)-\mathcal A(r)\log r.
\tag{22}
\]

Finally let \(r\uparrow r_a\) when \(a\le\mathcal A_c\), or use \(r=1\) when \(a>\mathcal A_c\). The right side tends to \(\Phi_a\). This proves the lower direction of (2), including the transition \(a=\mathcal A_c\).

The function \(a\mapsto\Phi_a\) is finite and concave on \((0,\infty)\), hence continuous there; this also follows directly from (3)–(4). If (2a) failed, a violating sequence would have a subsequence with \(A_N/n\to a\in[a_-,a_+]\). The just-proved every-sequence theorem, already uniform on the gauge box, and continuity of \(\Phi_a\) contradict that violation. Thus no new estimate is needed to obtain the compact-density uniformity.

The order of limits is explicit: the density and trial \(r\) are fixed; the head length \(J\) is fixed before the rank limit; the actual filling mode grows between \(N^{1/3}\) and \(O(N)\); then \(J\) increases and \(r\) approaches its minimizer. The filling mode's entire factorial cost is controlled in (21). No unestimated high-mode remainder is moved through these limits.

## Microcanonical density cost

For bounded \(\varrho\), adjacent quantile eigenangles are separated by at least a constant times \(N^{-1}\). The logarithmic Vandermonde energy on the quantile box therefore has the uniform limit

\[
\frac1n\log\prod_{i<j}|e^{i\theta_i}-e^{i\theta_j}|^2
\longrightarrow-\mathcal E(\rho).
\tag{23}
\]

To control the diagonal singularity, truncate the logarithm at a fixed angular separation and use quantile convergence for the truncated kernel. The spacing bound controls the discarded near-diagonal sum by \(O(\delta|\log\delta|)\) after normalization, plus \(O(N\log N/n)\). Send the fixed truncation distance \(\delta\) to zero. The box displacement \(N^{-3}\) preserves these bounds. The box volume and the Weyl factorial have logarithms \(O(N\log N)\), so the complete Haar mass is

\[
\frac1n\log\mu_{\rm Haar}(\text{quantile box})
\longrightarrow-\mathcal E(\rho).
\tag{24}
\]

Schur orthogonality gives the normalization in (5). It is subquadratic uniformly for \(A_N=O(n)\). For example, with \(r=e^{-1/N}\),

\[
p_N(A_N)\le r^{-A_N}\prod_{j=1}^N(1-r^j)^{-1},
\qquad
\log\prod_{j=1}^N(1-r^j)^{-1}
\le\frac{\pi^2N}{6},
\tag{25}
\]

where the last inequality follows by expanding the logarithm and using
\(e^y-1\ge y\). Thus \(0\le\log p_N(A_N)=O(N)\).
Combine the uniform coefficient rate (2a), the Haar rate (24), and (25) to obtain (6), including its compact-density uniformity and the complete neighborhood lower bound.

## Scope in the complete original problem

The theorem evaluates the complete positive scalar coefficient and its gauge-density cost. In particular, a bounded density with \(\rho_1\ne0\) and \(\mathcal A_c<1\) has zero quadratic cost under the actual \(A=N^2\) scalar kernel. This can be used inside an already defined positive Gram block, with that block's entire complementary signed current still retained.

The original four-charge coefficient also contains the full signed polynomial insertion
\(\sum_jQ_j(U)h_{A-j}[W](U)\). Its kernels sample different scalar densities \((A-j)/n\), and the signs and gauge correlations of \(Q_j\) remain essential. Neither (2) nor (6) replaces that sum by a positive layer, proves its nonvanishing, or supplies a lower bound for the original signed index. The exact source-weighted hole identity and the remaining conditioned current are recorded in [scalar-charge-thermal.md](scalar-charge-thermal.md).
