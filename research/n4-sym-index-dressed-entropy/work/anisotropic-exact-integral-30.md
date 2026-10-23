# Exact integral in the asymmetric spin diagnostic

Date: 2026-10-23. This note evaluates the full signed SU(N) matrix integral at the fixed fugacity points used in [one-nome-bethe-cancellation-30.md](one-nome-bethe-cancellation-30.md), for \(N=2,3,4\). It is a finite-rank diagnostic, not a large-rank entropy result. In particular, all computed ranks are much smaller than the commensurability parameter \(L=50\).

## Point and result

Fix

\[
L=50,\qquad \epsilon=\frac{3\theta}{51},\qquad
\tau=\frac{5\pi}{6\theta},
\]

\[
x_1=x_2=x_3=i e^{-\theta},\qquad
p=e^{-\epsilon(1+i\tau)},\qquad q=p^{50}.
\tag{1}
\]

Then \(p q=-i e^{-3\theta}=x_1x_2x_3\), including its phase. The two test values are \(\theta=1.3\), where the large-rank full-integral question remains open, and \(\theta=2\), where the companion note proves confinement using its all-phase angle criterion.

The full integral values are

| \(\theta\) | \(N\) | \(\mathcal I_{SU(N)}\) | \(N^{-2}\log|\mathcal I_{SU(N)}|\) |
| --- | ---: | --- | ---: |
| 1.3 | 2 | \(0.00265472266685679+0.00132937307782995i\) | -1.45488501349083 |
| 1.3 | 3 | \(0.00226639788183616-0.00407316611948766i\) | -0.596496872870250 |
| 1.3 | 4 | \(0.00441382249017073-0.00546770994284507i\) | -0.309875376175250 |
| 2 | 2 | \(0.0971555759851651-0.0766853834248457i\) | -0.522325705788274 |
| 2 | 3 | \(0.0868051977776495-0.118887352630394i\) | -0.212880927282550 |
| 2 | 4 | \(0.0938181715384374-0.120772788150728i\) | -0.117360494201059 |

For comparison, the raw \((1,1)\) Bethe-Ansatz exponential rates evaluated in the companion note are approximately \(11.6487871101\) at \(\theta=1.3\) and \(11.2940812479\) at \(\theta=2\), both normalized by \(N^2\). Those are individual asymptotic candidate terms, rather than finite-rank predictions for the exact total. The large positive raw rate therefore has no visible counterpart in these small-rank total integrals. This observation does not prove that the candidate cancels at \(\theta=1.3\), nor that its asymptotic regime has started at \(N\le4\). The underlying candidate formulas are discussed in [Colombo, arXiv:2110.01911](https://arxiv.org/abs/2110.01911); the branch choices and the distinction between an individual term and the total are retained in the companion analysis.

## Constant-term evaluation

Write \(f_m=f(x_1^m,x_2^m,x_3^m,p^m)\), with \(q^m=x_1^m x_2^m x_3^m/p^m\), and define

\[
A=\sum_{m\ge1}\frac{f_m}{m},
\]

\[
W(\phi)=(1-e^{i\phi})(1-e^{-i\phi})
\exp\left[\sum_{m\ge1}\frac{2f_m\cos(m\phi)}m\right]
=\sum_{n\in\mathbb Z}W_n e^{in\phi}.
\tag{2}
\]

The symmetry \(W_n=W_{-n}\) holds even though the coefficients are complex. Weyl integration gives

\[
\mathcal I_{SU(N)}=
\frac{e^{(N-1)A}}{N!}
\operatorname{CT}\prod_{1\le i<j\le N}W(z_i/z_j).
\tag{3}
\]

The integrand depends only on eigenvalue ratios, so the normalized U(N) and SU(N) Haar integrations agree. The \(N-1\) zero weights of the adjoint account for the prefactor in (3); no extra U(1) is included.

For the first two ranks,

\[
\mathcal I_{SU(2)}=\frac{e^A W_0}{2},\qquad
\mathcal I_{SU(3)}=\frac{e^{2A}}6\sum_{n\in\mathbb Z}W_n^3.
\tag{4}
\]

The SU(4) calculation uses the exact six-edge contraction

\[
\mathcal I_{SU(4)}=\frac{e^{3A}}{24}
\sum_{a,b,d\in\mathbb Z}
W_aW_bW_{a+b}W_dW_{a-d}W_{b+d}.
\tag{5}
\]

All six coefficient factors, not just the three independent indices, are restricted to the stated Fourier band in the finite computation. Global sign reversal of \((a,b,d)\) halves the summation work.

At \(\theta=1.3\), \(|W_0|\simeq6.06\times10^{-4}\), whereas the largest \(|W_n|\) is about 6.12 and \(\sum_n|W_n|\simeq108.02\). The cubic sum in (4) is only

\[
0.00005403661518443894-0.00028621985774094426i.
\]

Thus substantial cancellation is present in the actual Fourier contraction. Taking absolute values before that contraction would discard the observed effect.

## Tail and alias estimate

Let \(r=e^{-\theta}\), \(P=|p|\), \(Q=|q|\). A positive upper bound for \(|f_m|\) is

\[
h_m=\frac{3(r^m+r^{2m})}{(1-P^m)(1-Q^m)}
+\frac{P^m}{1-P^m}+\frac{Q^m}{1-Q^m}.
\tag{6}
\]

For a cutoff \(M\), each geometric logarithmic tail is bounded by

\[
\sum_{m>M}\frac{u^m}{m}
\le\frac{u^{M+1}}{(M+1)(1-u)}.
\tag{7}
\]

Bounding the denominators in (6) by their values at \(M+1\) gives the explicit saved bound \(T_A\ge\sum_{m>M}|f_m|/m\). In particular, the omitted pair exponent has modulus at most \(2T_A\) on the unit circle.

Choose the strip width \(\delta=\epsilon/2\). The exact kernel is analytic for \(|\operatorname{Im}\phi|\le\delta\) and obeys

\[
|W(\phi)|\le B_\delta:=(2+2\cosh\delta)
\exp\left[2\sum_{m\ge1}\frac{h_m\cosh(m\delta)}m\right].
\tag{8}
\]

The remaining positive series is bounded using (7) at radii multiplied by \(e^{\pm\delta}\). Hence

\[
|W_n|\le B_\delta e^{-\delta|n|}.
\tag{9}
\]

For an even Fourier grid size \(G\), the total coefficient alias error over the canonical band is bounded by

\[
E_{\rm alias}\le
\frac{2B_\delta e^{-\delta G/2}}{1-e^{-\delta}}.
\tag{10}
\]

The code adds the coefficient error caused by the truncated pair exponent, bounded pointwise by \(B_0(e^{2T_A}-1)\). Cubic errors use

\[
|u^3-v^3|\le3\max(|u|,|v|)^2|u-v|,
\]

plus the tail outside the canonical band. For SU(4), the observed Fourier tail beyond the contraction band is enlarged by the alias and exponent errors. The six-factor telescoping inequality then bounds the contraction error by six times that \(\ell^1\) error times an upper bound for the fifth power of the full \(\ell^1\) norm. The error in \(e^{(N-1)A}\) is included separately.

These are analytic truncation and alias bounds, evaluated at high precision. The implementation does not perform formal outward-rounded interval arithmetic. The independent precision/grid/band change below tests the floating-point evaluation; the displayed result is a controlled numerical diagnostic, not a machine-verified interval certificate.

## Reproduction and precision check

The script is [anisotropic-exact-integral-30.py](anisotropic-exact-integral-30.py). It uses a radix-two arbitrary-precision Fourier transform and integer-index constant-term contractions. The initial run used 90 decimal digits, grid size 8192, letter cutoff 3000 and SU(4) band 64. It took about 3.3 seconds per point; its full output is [anisotropic-exact-integral-30.json](anisotropic-exact-integral-30.json).

The stronger independent run used 110 decimal digits, grid size 16384, letter cutoff 4000 and SU(4) band 96. It took 8.7 seconds per point; its full output is [anisotropic-exact-integral-high-30.json](anisotropic-exact-integral-high-30.json).

```shell
uv run --with mpmath python research/n4-sym-index-dressed-entropy/work/anisotropic-exact-integral-30.py --grid 16384 --cutoff 4000 --dps 110 --rank4-band 96 --output research/n4-sym-index-dressed-entropy/work/anisotropic-exact-integral-high-30.json
```

The SU(2) and SU(3) results agree through all 65 stored decimal digits between the two runs. The SU(4) result at \(\theta=1.3\) changes only at approximately \(1.3\times10^{-40}\) in absolute value when increasing the band from 64 to 96. The larger-run analytic truncation and alias bounds are

| \(\theta\) | SU(2) bound | SU(3) bound | SU(4) bound |
| --- | ---: | ---: | ---: |
| 1.3 | \(2.7\times10^{-104}\) | \(1.6\times10^{-97}\) | \(1.9\times10^{-31}\) |
| 2 | \(9.8\times10^{-194}\) | \(7.0\times10^{-190}\) | \(1.9\times10^{-63}\) |

Bounds smaller than the working arithmetic precision refer only to analytic truncation and aliasing, not total numerical error. The reported table deliberately displays far fewer digits than the agreement between runs.

## Interpretation

The calculation tests the full signed index, including all gauge-integral cancellation. It confirms that a large raw Bethe-Ansatz action is not by itself a quantitative approximation to these small-rank total integrals. At the control point \(\theta=2\), this is compatible with the separate confinement theorem. At \(\theta=1.3\), it supplies a reproducible finite-rank baseline for a future calculation reaching the commensurate large-rank regime.

No asymptotic inference is drawn from \(N=2,3,4\ll50\), and no claim is made about the four-charge coefficient window from these grand-canonical values. In particular, these data neither prove cancellation of the positive candidate at \(\theta=1.3\) nor establish a counterexample to the dressed entropy comparison.
