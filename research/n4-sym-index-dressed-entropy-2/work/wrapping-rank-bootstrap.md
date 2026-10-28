# Rank defect and raw wrapping pressure

Date: 2026-10-28. Sixth analytic batch. Status: exact full-source pressure and cancellation-scale calculation on a legal physical ray, awaiting independent review. No full-phase pressure bound or counterexample to the entropy proposition is obtained.

The rank-stable subtraction used for local coefficient windows is not negligible in the full scalar-boundary norm. At every fixed transverse radius \(0<t<1\), a legal full-source physical ray has zero pressure for the complete finite-rank index but pressure \(\pi^2/(6\tau)\) for its stable-rank defect. Multiplying by the finite scalar denominator does not remove that pressure.

The same ray has an exact wrapping cancellation scale. Every complete projected wrapping partial sum through \(K_N=o(N^2)\), and its complementary signed tail, has pressure \(\pi^2/(6\tau)\). The total variation of all projected wrapping terms has pressure \(\pi^2/(4\tau)\), with its largest terms at \(k/N^2\to(\log2)/\tau\). Their complete signed sum has pressure zero. This includes the full physical source and the \(SU(N)\) factor.

These constants depend on the freely chosen fixed regulator \(\tau\). They can be made arbitrarily small by taking \(\tau\) large. The result therefore does not rule out a useful global upper estimate of the form \(C/\tau\); it identifies the necessary scalar cancellation and distinguishes raw boundary pressure from the previously controlled local and Gaussian norms.

## Input and physical ray

The unit [entry](../ENTRY.md) was reread in full. The exact projected expansion and its finite scalar normalization are those of [giant-graviton-assembly.md](giant-graviton-assembly.md). The cardinal rank convolution and the stable-rank subtraction are those of [middle-wrapping-assembly.md](middle-wrapping-assembly.md). The [projected-edge theorem](projected-wrapping-pressure.md) is unchanged.

Fix \(\tau>0\), write \(n=N^2\), and set

\[
\delta=\frac{\tau}{n},\qquad r=e^{-\delta},\qquad
x=r,\quad u=v=p=t,\quad q=rt.
\tag{1}
\]

This point lies on the actual four-phase torus with scalar radius \(r\) and transverse radii \(t\). No species is set to zero. The complete regular source is

\[
h_m=\frac{t^m(1-r^m)}{1-(rt)^m},\qquad
g_m=(1-r^m)h_m
=\frac{t^m(1-r^m)^2}{1-(rt)^m},\qquad
G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{2}
\]

In particular, \(h_m,g_m\ge0\), and

\[
h_m\le \frac{\delta m t^m}{1-t},\qquad
0\le G\le
\frac{\delta^2 t}{(1-t)^3}.
\tag{3}
\]

All sums in this note converge at each fixed \(N\) on (1).

Let

\[
S_r^{\mathrm{sc}}(x)=\frac{1-x}{(x;x)_r}
\quad(r\ge0),\qquad
D_N(x)=\frac{(x;x)_N}{1-x}.
\tag{4}
\]

For \(r\ge2\), \(S_r^{\mathrm{sc}}\) is the original pure-scalar \(SU(r)\) index. The endpoint conventions are \(S_0^{\mathrm{sc}}=1-x\), \(S_1^{\mathrm{sc}}=1\), matching the algebraic rank conventions in the convolution.

## Complete finite-rank pressure

The scalar measure at positive \(x=r\) is positive. Dividing the full physical integral by \(S_N^{\mathrm{sc}}\) therefore gives the expectation of

\[
\exp\!\left[
\sum_{m\ge1}\frac{g_m}{m}
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)
\right].
\]

Since \(0\le|\operatorname{Tr}U^m|^2\le N^2\), equations (2)–(3) imply

\[
e^{-G}\le
J_N:=D_N(r)I_N(r,t,t,t)
\le e^{(N^2-1)G},
\qquad J_N=1+O_{\tau,t}(N^{-2}).
\tag{5}
\]

The same comparison holds uniformly for every physical rank at most \(N\), with the external scalar radius (1) held fixed.

For \(2\le j\le N\), \(1-r^j\) is bounded below by a constant times \(j\delta\), for sufficiently large \(N\). Hence

\[
0\le\log S_N^{\mathrm{sc}}(r)=O_\tau(N\log N).
\]

Thus the actual complete signed index on (1) satisfies

\[
\boxed{
\lim_{N\to\infty}\frac1n\log I_N(r,t,t,t)=0.}
\tag{6}
\]

The index is positive on this ray, so its raw and added-one rates agree.

## Stable defect has positive raw pressure

The complete stable index can be evaluated algebraically before any rank limit:

\[
I_\infty=\operatorname{PE}[-f]\prod_{m\ge1}(1-f_m)^{-1}.
\]

Using
\[
1-f_m=\frac{(1-x^m)(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)}
\]
and then (1) gives

\[
I_\infty(r,t,t,t)
=
\frac{1-r}{(r;r)_\infty}\,
e^{-G}
\prod_{m\ge1}\frac{1-(rt)^m}{1-t^m}
=\frac{1-r}{(r;r)_\infty}\,[1+O_{\tau,t}(N^{-2})].
\tag{7}
\]

The last product has logarithm \(O_t(\delta)\), since its logarithmic derivative is bounded by a convergent sum proportional to \(\sum m t^m/(1-t^m)\).

The elementary Riemann-sum limit

\[
\delta\sum_{m\ge1}-\log(1-e^{-m\delta})
\longrightarrow
\int_0^\infty-\log(1-e^{-s})\,ds
=\sum_{\ell\ge1}\frac1{\ell^2}
=\frac{\pi^2}{6}
\tag{8}
\]

therefore proves

\[
\boxed{
\lim_{N\to\infty}\frac1n\log I_\infty(r,t,t,t)
=\frac{\pi^2}{6\tau}.}
\tag{9}
\]

Equations (6)–(9) imply, for the actual signed finite-rank defect \(\Delta_N=I_N-I_\infty\),

\[
\boxed{
\lim_{N\to\infty}\frac1n\log|\Delta_N(r,t,t,t)|
=\frac{\pi^2}{6\tau}.}
\tag{10}
\]

This is not a lower bound for the original index. The defect is asymptotic to \(-I_\infty\) here. Multiplication by \(D_N(r)\), whose logarithm is \(O_\tau(N\log N)\), preserves (9) and (10). In particular, finite scalar normalization followed by the same stable subtraction still leaves the infinite scalar partition factor.

The zero local and fixed-strength Gaussian pressures of the stable correction in the fourth batch remain consistent with (9). Those norms localize the scalar charge to the quadratic scale. The raw boundary value in (9) samples a much longer scalar tail; its ordinary scalar partition factor has characteristic charge of order \(\delta^{-2}=O(N^4)\).

## Complete source in the wrapping term

Retain the Hall–Littlewood diagonal coefficients

\[
a_\lambda=[P_\lambda]T_hP_\lambda,\qquad
T_hp_m=h_mp_m,\qquad
A_\ell=\sum_{\ell(\lambda)=\ell}a_\lambda.
\]

At the real parameter \(0<r<1\), the Hall–Littlewood inner product is positive, and \(T_h\) is diagonal and nonnegative in its orthogonal power-sum basis. Therefore

\[
a_\lambda\ge0,\qquad A_\ell\ge0,\qquad A_0=1.
\]

Taking the trace degree by degree, followed by its positive convergent sum, gives

\[
\sum_{\ell\ge0}A_\ell
=\prod_{m\ge1}(1-h_m)^{-1}
=1+O_t(\delta).
\tag{11}
\]

Indeed, (3) gives \(\sum_mh_m=O_t(\delta)\) and \(\sup_mh_m=O_t(\delta)\). Define

\[
B_N(s)=\sum_{\ell=0}^{N}s^\ell A_\ell.
\]

For \(s\ge1\),

\[
1\le B_N(s)\le s^N[1+O_t(\delta)].
\tag{12}
\]

The exact projected wrapping contribution on (1) is consequently

\[
\boxed{
\widetilde{\mathcal G}_{N,k}
=(-1)^k b_{N,k},\qquad
b_{N,k}
=e^{-G}\frac{1-r}{(r;r)_\infty}
\frac{r^{kN+k(k+1)/2}}{(r;r)_k}
B_N(r^{-k})>0.}
\tag{13}
\]

This is the complete physical term, not the pure-scalar term alone. The sum over \(k\) is absolutely convergent for each fixed \(N\): (12) cancels at most the factor \(r^{kN}\), while the quadratic factor \(r^{k(k+1)/2}\) remains. Thus its signed sum is the exact original index.

## Quadratic wrapping scale

For \(k/N^2\to c\ge0\), equations (8), (12), and (13) give

\[
\lim_{N\to\infty}\frac1n\log b_{N,k}
=L_\tau(c),
\]
\[
L_\tau(c)
=\frac1\tau\left[
\frac{\pi^2}{6}
-\frac{(\tau c)^2}{2}
-\int_0^{\tau c}\log(1-e^{-s})\,ds
\right].
\tag{14}
\]

The \(kN\) term and \(\log B_N(r^{-k})\) are only \(O(N)\) at fixed \(c\), and hence vanish at this scale. The function in (14) has a unique maximum at

\[
\tau c=\log2,\qquad
\max_{c\ge0}L_\tau(c)=\frac{\pi^2}{4\tau}.
\tag{15}
\]

With respect to \(u=\tau c\), the derivative of the bracket in (14) is \(-\log(e^u-1)\), so its maximum is uniquely at \(u=\log2\). Its value follows from the elementary identity
\[
\int_0^{\log2}-\log(1-e^{-s})\,ds
=\frac{\pi^2}{12}+\frac{(\log2)^2}{2}.
\]
This identity follows by splitting the integral in (8) and substituting \(y=e^{-s}\); equivalently, it is the reflection identity for the two elementary dilogarithm integrals at \(1/2\). The Euler-product argument below evaluates the entire absolute sum directly.

The localization of the largest term also follows directly from (13). Since \(B_N\) has nonnegative coefficients and degree at most \(N\),

\[
1\le\frac{B_N(r^{-k-1})}{B_N(r^{-k})}\le r^{-N}.
\]

Hence

\[
\frac{r^{N+k+1}}{1-r^{k+1}}
\le\frac{b_{N,k+1}}{b_{N,k}}
\le\frac{r^{k+1}}{1-r^{k+1}}.
\tag{16}
\]

Every maximizing index lies between
\(\delta^{-1}\log(1+r^N)-1\) and
\(\delta^{-1}\log2\), up to integer rounding. In particular, its ratio to \(N^2\) tends to \((\log2)/\tau\).

For the entire absolute sum, Euler's identity and (12) give

\[
e^{-G}\frac{1-r}{(r;r)_\infty}
(-r^{N+1};r)_\infty
\le
\sum_{k\ge0}b_{N,k}
\le
e^{-G}\frac{1-r}{(r;r)_\infty}
[1+O_t(\delta)](-r;r)_\infty.
\tag{17}
\]

The two positive products differ by only \(N\) factors, costing \(O(N)\) in the logarithm. Their common quadratic rate is obtained from

\[
\delta\log(-r;r)_\infty
\longrightarrow
\int_0^\infty\log(1+e^{-s})\,ds
=\frac{\pi^2}{12}.
\]

Combining this with (8) proves the full-source total-variation rate

\[
\boxed{
\lim_{N\to\infty}\frac1n
\log\sum_{k\ge0}|\widetilde{\mathcal G}_{N,k}|
=\frac{\pi^2}{4\tau}.}
\tag{18}
\]

Its signed sum has the zero rate (6).

## Every subquadratic cutoff leaves positive pressure

Let \(K_N\ge0\) be any integer sequence with \(K_N=o(N^2)\). For \(1\le k\le K_N\), equation (16) implies

\[
\frac{b_{N,k-1}}{b_{N,k}}
\le (1-r^{K_N})r^{-N-K_N}
=:\eta_N\longrightarrow0.
\tag{19}
\]

Consequently the alternating partial sum is dominated by its last term:

\[
\left|
\sum_{k=0}^{K_N}(-1)^kb_{N,k}
-(-1)^{K_N}b_{N,K_N}
\right|
\le\frac{\eta_N}{1-\eta_N}b_{N,K_N}.
\tag{20}
\]

For \(K_N=0\) this conclusion is immediate. Also

\[
-\frac1n\sum_{j=1}^{K_N}\log(1-r^j)\longrightarrow0,
\]

by the integrability at zero of the function in (8), while the remaining \(K_N\)-dependent factors in (13) have logarithm \(o(n)\). Therefore

\[
\boxed{
\lim_{N\to\infty}\frac1n\log
\left|\sum_{k=0}^{K_N}\widetilde{\mathcal G}_{N,k}\right|
=\frac{\pi^2}{6\tau}.}
\tag{21}
\]

Subtracting this partial sum from the complete index (6) gives the same rate for the complementary signed tail:

\[
\boxed{
\lim_{N\to\infty}\frac1n\log
\left|\sum_{k>K_N}\widetilde{\mathcal G}_{N,k}\right|
=\frac{\pi^2}{6\tau}.}
\tag{22}
\]

Multiplication of either array by \(D_N(r)\) preserves (18), (21), and (22). Thus the exact \(O(N)\) wrapping cutoff on a quadratic scalar coefficient prefix does not provide a cutoff for the complete scalar-boundary supremum. No step in the projected-edge theorem made that substitution.

## Finite scalar reference and its remaining source cancellation

The appropriate scalar baseline for a raw boundary calculation is the finite-rank reference (4), rather than \(I_\infty\). Set

\[
J_r=\frac{I_r}{S_r^{\mathrm{sc}}},\qquad
\varepsilon_r=J_r-1.
\]

For \(r\ge2\), this is the normalized original index. The exact normalized rank kernel is

\[
R_{N;d,k}(x)
=\frac{(x;x)_N}{(x;x)_{N-d}}Q_{d,k}(x).
\tag{23}
\]

Its vacuum is explicitly

\[
V_{N,k}
=\sum_{d=0}^{N}R_{N;d,k}
=\frac{(x;x)_N}{(x;x)_\infty}
\frac{(-1)^kx^{kN+k(k+1)/2}}{(x;x)_k},
\qquad
\sum_{k\ge0}V_{N,k}=1.
\tag{24}
\]

Therefore one can remove the entire scalar vacuum exactly, before any estimate:

\[
D_N\widetilde{\mathcal G}_{N,k}-V_{N,k}
=\sum_{d=0}^{N}R_{N;d,k}\varepsilon_{N-d},
\qquad
J_N-1=\sum_{k\ge0}
\left(D_N\widetilde{\mathcal G}_{N,k}-V_{N,k}\right).
\tag{25}
\]

Unlike the normalized stable object in (9), the corrected vacuum in (24) has raw pressure zero after its full signed assembly.

However, removing the vacuum term by term is still insufficient for a zero-pressure wrapping estimate. On the actual ray (1), the zero-wrapping source correction is

\[
D_N\widetilde{\mathcal G}_{N,0}-V_{N,0}
=V_{N,0}\left[e^{-G}B_N(1)-1\right].
\tag{26}
\]

Here \(B_N(1)\ge1+a_{(1)}=1+h_1\), with
\[
h_1=\frac{t}{1-t}\delta+O_t(\delta^2),
\]
while (3) and (11) give
\[
0<c_t\delta\le e^{-G}B_N(1)-1\le C_t\delta
\]
for sufficiently large \(N\). Thus (26) still has raw rate \(\pi^2/(6\tau)\), although its complete sum in (25) is \(J_N-1=O_{\tau,t}(N^{-2})\).

The constructive order of operations is consequently precise: use the finite scalar reference, assemble each retained complete source packet across all its wrapping terms by the Euler identity, and only then estimate that packet. The scalar vacuum and even the first nonzero source packet cannot be estimated from a prematurely truncated wrapping sum at zero cost. The existing finite Hall–Littlewood assembly performs this resummation exactly; the remaining full-source pressure bound is the signed normalized trace addressed by the parallel operator route.

All obstruction constants here are \(C/\tau\). A global bound with only such a cost would still be useful, because \(\tau\) is an arbitrary positive constant fixed before the rank limit. This note does not prove that global bound: away from (1), the completed source coefficients need not be nonnegative, and (11)–(12) are unavailable. Nor does it produce a noncircular rank bootstrap. It supplies a complete physical diagnostic and an exact finite-reference repair, without promoting local coefficient or Gaussian control to raw boundary control.

No numerical experiment, certificate rerun, independent review, or commit was performed.
