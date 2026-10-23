# Positive Gram transfer and coherent lower probe

Date: 2026-10-23. This exploration replaces the all-degree Gram recurrence by fixed-degree polynomial multiplication, with exact integer arithmetic and a rigorous comparison to the target positive metric. A coherent evaluation vector then gives an actual Whittaker-operator lower bound without constructing either Gram matrix. An affine determinant makes this probe practical at rank four: the certified weighted lower bound exceeds \(4.2577\times10^{11}\) in degree \(140\). These are lower bounds on the constant needed by a degree-weighted estimate; they do not exclude such an estimate or prove confinement of the index.

## Exact row transfer

Write

\[
\alpha_m=|1-p^m|^{-1},\qquad
A(t)=\exp\sum_{m\ge1}\frac{\alpha_mt^m}{m}
=\sum_{n\ge0}a_nt^n,
\]

at \(p=\exp(-3.9/51-5\pi i/102)\). The positive finite-variable reproducing kernel is

\[
\prod_{i,j=1}^N A(tX_iY_j).
\]

For each \(n\), define the homogeneous polynomial

\[
F_n(Y)=\sum_{k_1+\cdots+k_N=n}
\left(\prod_{j=1}^Na_{k_j}\right)Y_1^{k_1}\cdots Y_N^{k_N}.
\]

If \(\lambda,\mu\vdash d\) are padded to length \(N\), the monomial feature Gram satisfies

\[
\boxed{G_{\lambda\mu}=[Y^\mu]\prod_{i=1}^NF_{\lambda_i}(Y).}
\tag{1}
\]

This follows by extracting the power of each \(X_i\) separately. A coefficient of a fixed ordered monomial equals its coefficient in the monomial-symmetric basis; no orbit factor belongs in (1).

Set \(Y_N=1\), choose radix \(R=d+1\), and replace \(Y_i\) by \(u^{R^{i-1}}\) for \(i<N\). All products in (1) have total degree \(d\), so every retained exponent is at most \(d<R\); hence there is no carry or alias. Each row of \(G\) is obtained by multiplying \(N\) ordinary polynomials and extracting its partition-labeled entries. The full degree-\(d\) matrix is computed directly; lower-degree Gram matrices are unnecessary.

With fast polynomial multiplication this costs approximately one multiplication of length \(O(d^{N-1})\) per partition label, up to the fixed rank and coefficient bit width. An ordinary floating FFT also implements (1), but its cancellation can destroy small entries. Exact integer multiplication avoids that problem.

For comparison, the exact all-degree recurrence is

\[
dG_d=\sum_{m=1}^d\alpha_mT_mG_{d-m}T_m^T,
\]

where \(T_m\) multiplies by \(p_m\) in the finite monomial basis. For each distinct part \(a\) of padded \(\lambda\), replace one \(a\) by \(a+m\) and sort to obtain \(\mu\). Its coefficient is the multiplicity of \(a+m\) in \(\mu\). Thus every column has at most \(N\) nonzero entries. This recurrence is useful conceptually, but retaining all earlier matrices loses two powers of degree relative to direct row transfer at fixed rank.

## Exact integer representation

Choose a power of two \(S\) and positive integers \(b_n\), with \(b_0=S\), approximating \(Sa_n\). Put \(A'(t)=\sum b_nt^n/S\) through the maximum required degree. Every coefficient of its \(F_n\) is an integer divided by \(S^N\); every Gram entry is an integer divided by \(S^{N^2}\).

The [implementation](whittaker-positive-gram-transfer-33.py) uses FLINT integer polynomials and exposes the drop-in API

```python
G, quantization_bits = positive_gram_integer(rank, degree, basis, a, digits)
```

Here `basis` consists of padded partitions, `a` contains arbitrary-precision scalar coefficients, and `G` is an `mpmath` matrix. The returned bit count describes the dyadic quantization; it is not an interval-accuracy certificate. The independent logarithmic comparison below provides that certificate.

The [saved benchmark](whittaker-positive-gram-transfer-33.json) uses \(S=2^{160}\):

| Rank | Degree | Full matrix dimension | Row count computed | Time in seconds |
| --- | --- | --- | --- | --- |
| 2 | 16 | 9 | 9 | 0.0041 |
| 3 | 20 | 44 | 44 | 0.0275 |
| 3 | 40 | 154 | 154 | 0.3682 |
| 4 | 20 | 108 | 108 | 2.7831 |
| 3 | 100 | 884 | 3 | 0.1488 |
| 4 | 40 | 632 | 3 | 0.5396 |

Every full matrix is exactly symmetric before conversion. The rank-two matrix agrees exactly with the independently available four-factor sum. The largest process peak in this run was about \(555\) MB. These times measure Gram construction only.

## Rigorous metric comparison

The initially rounded \(b_n\) need not be trusted as approximations. Their exact logarithmic coefficients can instead be recovered and compared directly to the specified target. Define integers

\[
c_n=nb_nS^{n-1}
-\sum_{m=1}^{n-1}c_mb_{n-m}S^{n-m-1}.
\tag{2}
\]

Then \(\alpha'_n=c_n/S^n\) is exactly the coefficient satisfying

\[
A'(t)=\exp\sum_{n\ge1}\frac{\alpha'_nt^n}{n}
\]

through the selected degree. All \(c_n\) through degree \(100\) are positive in the saved run. A 400-bit Arb evaluation at the exact specified nome proves

\[
\max_{1\le m\le100}
\frac1m\left|\log\frac{\alpha'_m}{\alpha_m}\right|
<2.491\times10^{-47}=:\varepsilon.
\tag{3}
\]

For a power-sum partition \(\nu\vdash d\), its feature weight is multiplied by \(\alpha'_\nu/\alpha_\nu\), lying between \(e^{-\varepsilon d}\) and \(e^{\varepsilon d}\). Therefore, at every rank and every \(d\le100\),

\[
e^{-\varepsilon d}G_d\preceq G'_d\preceq e^{\varepsilon d}G_d.
\tag{4}
\]

This comparison is unaffected by a large condition number of \(G_d\). In the stable power-sum feature basis, write \(\mathsf A=E^TBE\) and \(E'=ES_0\), where \(S_0\) is positive diagonal with \((S_0)_{\nu\nu}^2=\alpha'_\nu/\alpha_\nu\). The fixed finite Whittaker form gives

\[
\mathsf A'=S_0\mathsf A S_0,
\qquad
\|\mathsf A'\|\le e^{\varepsilon d}\|\mathsf A\|.
\tag{5}
\]

The target operator norm equals \(\|\mathsf A\|\), because the diagonal phase relating its bilinear form to the specified positive metric is unitary. Equation (5) does not identify \(\mathsf A'\) with the actual operator in an altered metric; only its fixed-form congruence is used. A norm computed from the approximate Gram therefore differs from the target fixed-form norm by at most the factor \(e^{\varepsilon d}\), which is less than \(1+2.491\times10^{-45}\) through degree \(100\).

## Coherent evaluation vector

The full Gram can be avoided for a lower bound. Take the coherent feature vector associated with \(X=(1,\ldots,1)\). In the target metric its squared norm is

\[
h_d=[t^d]A(t)^{N^2}.
\]

Its evaluation as a finite symmetric polynomial is

\[
P_d(U)=[t^d]\prod_{i=1}^NA(tU_i)^N.
\tag{6}
\]

Writing \(B_n=[t^n]A(t)^N\), every ordered degree-\(d\) monomial \(U^k\) has coefficient \(\prod_iB_{k_i}\). Let \(\mathcal T_{N,p}\) be the normalized finite Whittaker functional of [whittaker-affine-fourier-33.md](whittaker-affine-fourier-33.md), including the bottom-part correction. The bilinear Cauchy–Schwarz inequality then gives

\[
\boxed{\|D_N|_{\Lambda_d}\|_+
\ge\frac{|\mathcal T_{N,p}(P_d(U)P_d(U^{-1}))|}{h_d}.}
\tag{7}
\]

For the dyadic kernel, form \(P'_d,h'_d\) exactly and multiply the right side by \(e^{-\varepsilon d}\). Equation (5) proves that this is a lower bound for the target operator. This avoids an inverse Gram or a condition-number estimate. At rank one, (7) is exactly the optimal norm \(a_d\); at larger ranks it remains only a lower bound.

## Autocorrelation algorithm

Use the dyadic scalar numerator \(b(t)=\sum b_nt^n\). Define the exact integers

\[
B'_n=[t^n]b(t)^N,\qquad H'_d=[t^d]b(t)^{N^2}.
\]

The finite polynomial numerator in (6) has coefficients \(\prod_iB'_{k_i}\), with common denominator \(S^{N^2}\). Encode its first \(N-1\) exponents with radix \(2d+1\), and multiply the encoded polynomial by its reversed polynomial. The resulting integer autocorrelation gives all coefficients at differences \(m\), where \(\sum m_i=0\) and \(\sum_i(m_i)_+\le d\). The larger radix prevents alias between differences in \([-d,d]\).

It is enough to contract one ordered representative from each permutation orbit, multiplied by its orbit size. The exact affine Fourier polynomial \(w_m^{(N)}(p)\) from the linked note has at most \(N!\) terms. Collect all powers of \(p\) using integer arithmetic before evaluating with Arb. The final normalization is

\[
N!\,H'_d S^{N^2},
\]

because the autocorrelation contributes \(S^{-2N^2}\), the coherent norm contributes \(S^{-N^2}\), and the Fourier formula contributes \(1/N!\). The [coherent implementation](whittaker-coherent-evaluation-33.py) applies its own logarithmic-metric certificate at each degree and uses 768-bit Arb evaluation.

The [rank-two output](whittaker-coherent-evaluation-rank-two-33.json) gives a certified degree-40 norm lower bound above \(7{,}607{,}945\), compared with the approximately \(10{,}447{,}140\) full norm previously computed. Thus the one-vector test captures a substantial part of the nonnormal growth.

The [rank-three output](whittaker-coherent-evaluation-rank-three-33.json) includes:

| Degree | Certified lower bound on \(\|D_3\|_+\) | Certified lower bound after multiplying by \((6/7)^d\) |
| --- | --- | --- |
| 40 | \(725{,}681\) | \(1{,}523\) |
| 60 | \(5.88536\times10^9\) | \(566{,}195\) |
| 80 | \(3.97284\times10^{12}\) | \(17{,}512{,}915\) |
| 100 | \(2.89436\times10^{14}\) | \(58{,}462{,}087\) |
| 120 | \(4.23163\times10^{15}\) | \(39{,}164{,}577\) |

The displayed values have been rounded downward. The saved interval results are sharper. Degree \(120\) took about \(0.31\) seconds in this implementation, with process peak about \(403\) MB up to that point. The dense autocorrelation polynomial grows as \(2d(2d+1)^{N-2}\); pushing rank four to degree \(200\) with this representation would consume excessive memory and is not justified by these rank-three timings.

## Affine determinant reduction

The same coherent moment has an exact reduction with only \(N\) determinant rows and two formal variables. This identity was obtained independently by the affine-Fourier branch and this branch. Retain \(B_n=[t^n]A(t)^N\), and put

\[
H_h(\tau)=\sum_{n\ge0}B_{n+h}B_n\tau^n,\qquad h\ge0.
\]

For \(0\le a,b<N\), define

\[
M_{ab}(u,\tau)=\sum_{k\in\mathbb Z}
u^k p^{Nk(k-1)/2+bk}
\tau^{(a-b-Nk)_+}H_{|a-b-Nk|}(\tau).
\tag{8}
\]

Then

\[
\boxed{\mathcal T_{N,p}(P_d(U)P_d(U^{-1}))
=[\tau^d u^0]\det M(u,\tau).}
\tag{9}
\]

To derive this, insert the affine denominator expansion of [whittaker-affine-fourier-33.md](whittaker-affine-fourier-33.md), equations (3)–(4), in the generating finite integral with source \(\prod_i A(tU_i)^NA(s/U_i)^N\). For the two alternating permutation labels \(a,b\), the \(i\)-th constant term imposes source-exponent difference \(a_i-b_i-Nk_i\). The affine constraint \(\sum_i k_i=0\) makes the sum of these differences zero, so its total source cost is \((ts)^{\sum_i(a_i-b_i-Nk_i)_+}\). The permutation sum over \(a\) cancels the density's \(1/N!\) by relabeling the symmetric source. The remaining alternating sum over \(b\) is exactly the determinant. Enforcing \(\sum k_i=0\) by \(\operatorname{CT}_u\), and writing \(\tau=ts\), proves (9).

The integer exponent in (8) differs from the symmetric convention \(Nk^2/2+bk\) by \(-Nk/2\); its sum vanishes under \(\operatorname{CT}_u\). Every individual exponent in the integer convention is nonnegative, so odd rank requires no square-root choice for \(p\).

For a fixed target degree \(d\), (9) is exactly finite. Terms with \(|a-b-Nk|>d\) cannot contribute: balance of the full exponent differences forces the total positive part to be at least the absolute value of any one difference. Therefore it suffices to keep

\[
|k|\le K=\left\lceil\frac dN\right\rceil,
\qquad
0\le n\le d-|a-b-Nk|.
\tag{10}
\]

There is no omitted theta tail. Shift each \(u\)-exponent by \(K\), use radix \(R=2NK+1\), and encode \(u^{k+K}\tau^n\) as a univariate exponent \(k+K+Rn\). A product of at most \(N\) entries has its shifted \(u\)-degree at most \(2NK<R\), so no carry occurs. Truncate at univariate degree \((d+1)R\) after each multiplication. A subset determinant recursion requires \(N2^{N-1}\) polynomial multiplications. The retained polynomial length is \(O(d^2)\) at fixed rank, independent of the autocorrelation dimension \(N-1\).

The [implementation](whittaker-coherent-determinant-33.py) evaluates this finite determinant with Arb and applies the same dyadic-metric correction as (7). Its [rank-two check](whittaker-coherent-determinant-rank-two-check-33.json), at degrees \(6,20,40\), and [rank-three check](whittaker-coherent-determinant-rank-three-check-33.json), at degrees \(20,40\), agree with the independent integer-autocorrelation bounds at all printed digits. The degree-40 rank-three determinant took about \(0.50\) seconds and \(109\) MB.

A single bounded [rank-four calculation](whittaker-coherent-determinant-rank-four-33.json) at degree \(140\) proves

\[
\boxed{\|D_4|_{\Lambda_{140}}\|_+>1.0040022962709257\times10^{21},}
\]

\[
\boxed{(6/7)^{140}\|D_4|_{\Lambda_{140}}\|_+
>425{,}778{,}921{,}736.5718.}
\]

It used \(112\)-bit dyadic scalar coefficients and \(768\)-bit Arb arithmetic. The recovered logarithmic coefficients satisfy \(\varepsilon<8.831\times10^{-33}\) through this degree, with the factor \(e^{-140\varepsilon}\) already included. The weighted probe enclosure has radius less than \(7\times10^{-183}\); the displayed bound is rounded downward. Runtime was approximately \(115.3\) seconds and peak process memory \(1.187\) GB. The determinant retained only \(39{,}621\) univariate coefficient slots per polynomial. This result raises the necessary rank-independent prefactor in a \((7/6)^d\) norm bound above \(4.25\times10^{11}\), without asserting that such a prefactor fails to exist.

## Smaller power-sum probe

A cheaper preliminary test used only \(p_1^d\). Its exact lower bound is

\[
\frac{|\mathcal T_{N,p}((p_1p_{-1})^d)|}
{d!|1-p|^d}.
\tag{11}
\]

The Laurent polynomial \((p_1p_{-1})^d\) is a root-lattice random walk: a zero step has multiplicity \(N\), and each \(e_i-e_j\), \(i\ne j\), is a step of multiplicity one. Aggregating counts by permutation orbits, then contracting the exact affine Fourier polynomial, yields (11) without a Gram matrix. The [script](whittaker-coherent-root-walk-33.py) checks the total walk count \(N^{2d}\) and the exact stable identity \(\mathcal T((p_1p_{-1})^d)=d!(1-p)^d\) for \(d<N\).

Its weighted maximum in the [rank-three sample](whittaker-coherent-root-walk-rank-three-33.json), through degree \(100\), is approximately \(9.11796\) at degree \(34\). The [rank-four sample](whittaker-coherent-root-walk-rank-four-33.json), through degree \(120\), peaks near \(3.17146\) at degree \(60\). The latter run used about \(521\) MB and \(127\) seconds. This single-mode vector misses most of the growth; the complete coherent vector in (6) is markedly more informative.

## Limitation

All certified numbers here are lower bounds for finite \(N,d\). They constrain the necessary prefactor in a bound such as \(\|D_N|_{\Lambda_d}\|_+\le C(7/6)^d\). They establish neither a rank-uniform finite prefactor nor its failure. The positive-Gram transfer solves a computational bottleneck, and the coherent vector supplies a rigorous lower diagnostic, but the all-rank signed-source estimate remains open.
