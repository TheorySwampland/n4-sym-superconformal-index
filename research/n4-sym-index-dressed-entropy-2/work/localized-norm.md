# The replica norm retains an exponential singlet projection

Date: 2026-10-28. Status: complete analytic derivation of an auxiliary obstruction; the original dressed coefficient-window proposition is unresolved. This note does not give a counterexample in the prescribed domain \(\mathscr D\).

## Result

Squaring the original index and integrating its physical fugacity phases produces a positive semidefinite kernel on the gauge group. The desired squared-coefficient norm is the kernel's matrix element on the constant gauge function. The often simpler integral over equal gauge configurations in the two replicas is its trace. These two quantities can differ by an exponential factor at scale \(N^2\), even on an exact slice of the original SU(\(N\)) index.

On the pure-scalar slice, for every fixed \(1/2<r<1\), the actual scalar coefficient norm \(Z_N^{\mathrm{sc}}(r)\) satisfies

\[
\lim_{N\to\infty}\frac{1}{N^2}\log Z_N^{\mathrm{sc}}(r)=0,
\qquad
\liminf_{N\to\infty}\frac{1}{N^2}\log Q_N^{\mathrm{sc}}(r)
\ge \frac{2r-1}{4}>0,
\tag{1}
\]

where \(Q_N^{\mathrm{sc}}\) is the gauge-diagonal replica trace defined below. The inequality retains the full SU subtraction and holds through all integer ranks. For example, at \(r=3/4\), the fraction of this trace captured by the singlet matrix element is at most \(\exp[-(1/8-o(1))N^2]\).

Thus the replacement of the true replica norm by the gauge-diagonal integral cannot have a universal subquadratic logarithmic cost. This is an obstruction to a prospective lower-bound method, not an entropy discrepancy for the original problem.

## Exact kernel

Use the original four variables \(X=(x_1,x_2,x_3,p)\), with \(q=x_1x_2x_3/p\), and write the unintegrated SU(\(N\)) index as

\[
\mathcal A_N(U;X)
=\exp\!\left[
\sum_{m\ge1}\frac{f(X^m)}{m}
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)
\right]
=\sum_a A_{N,a}(U)X^a.
\tag{2}
\]

Each \(A_{N,a}\) is a finite virtual character. Its singlet multiplicity is the already-signed coefficient

\[
c_N(a)=\int_{SU(N)} A_{N,a}(U)\,dU.
\tag{3}
\]

Let \(w_N(a)\ge0\) be any weights for which

\[
\sum_a w_N(a)\|A_{N,a}\|_{L^2(SU(N))}^2<\infty.
\tag{4}
\]

Finite charge windows always satisfy this condition. Strict physical fugacity weights do as well, and Gaussian localization may be included whenever (4) holds. Define

\[
K_N(U,V)=\sum_a w_N(a)A_{N,a}(U)\overline{A_{N,a}(V)}.
\tag{5}
\]

This is a positive trace-class operator on gauge \(L^2\): for every \(\varphi\),

\[
\langle\varphi,K_N\varphi\rangle
=\sum_a w_N(a)
\left|\int\overline{\varphi(U)}A_{N,a}(U)\,dU\right|^2
\ge0.
\tag{6}
\]

The two relevant quantities are

\[
Z_N[w]=\sum_a w_N(a)|c_N(a)|^2
=\langle1,K_N1\rangle,
\qquad
Q_N[w]=\operatorname{Tr}K_N
=\int K_N(U,U)\,dU.
\tag{7}
\]

For an ordinary strict torus \(X=R e^{i\theta}\), \(w_N(a)=R^{2a}\), phase Parseval gives

\[
K_N(U,V)
=\int_{\mathbb T^4}
\mathcal A_N(U;R e^{i\theta})
\overline{\mathcal A_N(V;R e^{i\theta})}\,
\frac{d^4\theta}{(2\pi)^4}.
\tag{8}
\]

In particular, \(Z_N\) integrates two independent gauge variables before the final positive norm. Setting those variables equal computes \(Q_N\), a different operation.

For the original finite window \(W=W_{N,\epsilon}(\alpha)\), take \(w_N=\mathbf1_W\). Then

\[
\sqrt{1+Z_N[w]}
\le 1+\sum_{a\in W}|c_N(a)|
\le\sqrt{|W|+1}\sqrt{1+Z_N[w]}.
\tag{8a}
\]

Since \(|W|=O(N^8)\) at fixed \(\epsilon\), the original local entropy and \((2N^2)^{-1}\log(1+\langle1,K_N1\rangle)\) have the same lower and upper limits. Thus the singlet matrix element, rather than the trace, is an exact positive-kernel formulation of the requested observable, including its window regularization.

## Gauge representation decomposition

Expand in irreducible SU(\(N\)) characters,

\[
A_{N,a}(U)=\sum_\lambda m_{N,a,\lambda}\chi_\lambda(U).
\tag{9}
\]

The multiplicities in (9) may be signed. Character orthogonality gives the exact positive decomposition

\[
Q_N[w]
=Z_N[w]
+\sum_{\lambda\ne\mathbf1}\sum_a
w_N(a)|m_{N,a,\lambda}|^2.
\tag{10}
\]

Equivalently,

\[
Q_N[w]-Z_N[w]
=\sum_a w_N(a)
\int|A_{N,a}(U)-c_N(a)|^2\,dU.
\tag{11}
\]

These identities locate the remaining projection precisely. Positivity of the replica kernel controls a sum over every gauge representation. The observable in the question uses only the singlet. Equation (1) shows that the non-singlet part can carry an entire positive quadratic pressure.

## Exact scalar slice

Take the transverse vacuum of the original series. Equivalently, approach the balanced scalar limit with \(x_1=x\), \(x_2=x_3=p=t\), \(q=xt\), then let \(t\to0\). The surviving letter index is \(f=x\), and

\[
\mathcal A_N^{\mathrm{sc}}(U;x)
=\exp\!\left[
\sum_{m\ge1}\frac{x^m}{m}
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)
\right]
=\sum_{k\ge0} H_{N,k}(U)x^k,
\tag{12}
\]

where \(H_{N,k}\) is the character of the \(k\)-th symmetric power of the complexified adjoint representation. The exact gauge integral is

\[
C_N(x)=\int\mathcal A_N^{\mathrm{sc}}(U;x)\,dU
=\prod_{j=2}^N(1-x^j)^{-1}.
\tag{13}
\]

For completeness, the integrand is central-phase invariant, so its SU(\(N\)) and U(\(N\)) Haar integrals agree. With U(\(N\)) eigenvalues \(z_i\), the Cauchy identity gives

\[
\mathcal A_N^{\mathrm{sc}}
=(1-x)\prod_{i,j}(1-xz_i/z_j)^{-1}
=(1-x)\sum_{\ell(\lambda)\le N}
x^{|\lambda|}s_\lambda(z)s_\lambda(z^{-1}).
\]

Schur orthogonality and the partition generating function then give (13). The factor \(1-x\) is the original SU subtraction.

At \(0<r<1\), define

\[
Z_N^{\mathrm{sc}}(r)
=\int_{-\pi}^{\pi}|C_N(re^{i\theta})|^2\,
\frac{d\theta}{2\pi}
=\sum_{k\ge0}|[x^k]C_N|^2r^{2k},
\tag{14}
\]

\[
Q_N^{\mathrm{sc}}(r)
=\int_{-\pi}^{\pi}\int_{SU(N)}
|\mathcal A_N^{\mathrm{sc}}(U;re^{i\theta})|^2
\,dU\,\frac{d\theta}{2\pi}
=\sum_{k\ge0}r^{2k}\|H_{N,k}\|_2^2.
\tag{15}
\]

These are respectively the singlet matrix element and the trace of the same scalar replica kernel.

## Uniform singlet bound

Let \(p(k)\) be the unrestricted partition number, and choose any \(r<s<1\). Since \([x^k]C_N\le p(k)\), and

\[
P(s)=\prod_{j\ge1}(1-s^j)^{-1}<\infty,
\qquad p(k)\le P(s)s^{-k},
\]

one has the rank-independent estimate

\[
1\le Z_N^{\mathrm{sc}}(r)
\le\frac{P(s)^2}{1-(r/s)^2}.
\tag{16}
\]

This proves the first assertion of (1). It also makes clear that the bounded norm is a property of the fully assembled singlet series, not a large-rank truncation.

## Exponential diagonal lower bound

The integrand in (15) is positive. At a fixed scalar phase \(\theta\), put

\[
\mathcal Q_N(r,\theta)
=\int_{SU(N)}
\exp\!\left[
\sum_{m\ge1}\frac{2r^m\cos(m\theta)}m
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)
\right]dU.
\tag{17}
\]

Use the positive probability density

\[
d\rho(t)=(1+\cos t)\frac{dt}{2\pi},
\qquad \widehat\rho_1=\frac12,
\quad \widehat\rho_m=0\quad(m\ge2).
\tag{18}
\]

Its relative entropy \(H(\rho)=\int(1+\cos t)\log(1+\cos t)\,dt/(2\pi)\) is finite and at most \(\log2\). Haar's Weyl formula, rewritten against \(\rho^{\otimes N}\), and Jensen's inequality yield

\[
\begin{aligned}
\log\mathcal Q_N(r,\theta)\ge{}&
-\log N!-NH(\rho)
\\
&+\frac{N(N-1)}4\bigl(2r\cos\theta-1\bigr)
-2(N-1)\log|1-re^{i\theta}|.
\end{aligned}
\tag{19}
\]

Every term in (19) is explicit. The Haar pair average is

\[
\iint\log|e^{it}-e^{is}|^2\,d\rho(t)d\rho(s)
=-2\sum_{m\ge1}\frac{|\widehat\rho_m|^2}{m}
=-\frac12.
\]

The source average uses

\[
\mathbb E_{\rho^{\otimes N}}
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)
=N-1+N(N-1)|\widehat\rho_m|^2.
\]

The \(N-1\) term, including the SU subtraction, sums exactly to the last term of (19). Logarithmic pair singularities are integrable against the bounded density (18); its single zero also has finite entropy, so Jensen is legitimate. The displayed Fourier pair integral may alternatively be obtained first with an Abel regulator and then by integrable convergence.

For any \(0<\delta<\pi\), integration of (19) over \(|\theta|\le\delta\) gives the finite-rank bound

\[
\boxed{
Q_N^{\mathrm{sc}}(r)
\ge\frac{\delta}{\pi N!}
\exp\!\left[
\frac{N(N-1)}4\bigl(2r\cos\delta-1\bigr)
-N\log2-2(N-1)\log(1+r)
\right].}
\tag{20}
\]

For \(r>1/2\), choose \(\delta<\arccos(1/(2r))\). The quadratic coefficient is positive. Taking the all-integer-rank lower limit in (20), then letting \(\delta\downarrow0\), proves the second assertion of (1). No numerical saddle search, omitted source mode, or rank subsequence is used.

## Consequence for a lower-bound route

For the scalar kernel, the trace fraction obeys

\[
\limsup_{N\to\infty}\frac1{N^2}
\log\frac{\langle1,K_N^{\mathrm{sc}}1\rangle}
{\operatorname{Tr}K_N^{\mathrm{sc}}}
\le-\frac{2r-1}{4}.
\tag{21}
\]

In particular, a lower estimate for a positive diagonal replica integral does not yield a lower estimate for the original squared-coefficient norm, even after exact phase integration and with all SU factors retained. A useful replica argument must retain the singlet matrix element or separately estimate the non-singlet remainder in (10).

This does not exclude a replica proof adapted to a genuinely dressed region. The scalar slice has vanishing transverse charges and supplies an obstruction to a general comparison lemma, not a failure at a point of \(\mathscr D\). No lower bound for the desired dressed norm, no improvement of the inherited finite benchmark upper bound, and no new equality region follow from this note.

## Source and scope

The problem and its exact integral are taken from [the authoritative local input](../input/81-n4-sym-index-dressed-entropy.md). The [pinned cache entry](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/ATTEMPT.md), its [ninth continuation](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/output/ninth-continuation.md), and its [eleventh continuation](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/output/eleventh-continuation.md) were read to avoid duplicating the Gaussian transfer and charge-stencil criteria. Those results are not assumptions in the proof above.

The kernel decomposition uses elementary Hilbert-space positivity and character orthogonality. The scalar formula is derived here by Cauchy and Schur orthogonality; the exponential gap is derived directly from Weyl integration and Jensen. This is an analytic research result awaiting separately commissioned review; no formal verification or independent review is claimed.
