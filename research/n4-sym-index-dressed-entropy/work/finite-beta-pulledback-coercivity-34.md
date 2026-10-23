# Pulled-back real coercivity at the continued target

Date: 2026-10-23. A new diagnostic of the resolved batch-33 target finds a positive real fluctuation-energy gap and a non-negligible Gaussian phase factor:

\[
 \lambda_{\min}(I-D_R)\approx0.35012483791652,
 \qquad |G|\approx0.49835884049362.
\tag{1}
\]

These are floating-point diagnostics on the support, not certified lower bounds or finite-rank integral evaluations. They directly test two ingredients of the [quadratic Gaussian continuation theorem](finite-beta-quadratic-gaussian-continuation-34.md). They do not repeat the force or outer-saddle computation.

## Exact quantity

The saved target has

\[
 g=3.176135947962324+1.415266519319636i,
 \qquad b=0.873228721514361-0.616006999639442i.
\tag{2}
\]

The represented density from [the continuation data](finite-beta-one-cut-continuation-33.json) is mapped to a real semicircle reference coordinate by cumulative-mass inversion. Thus \(\chi(x)\), \(-1\le x\le1\), carries the positive measure \(2\sqrt{1-x^2}\,dx/\pi\) to the represented complex contour. The complete pulled-back regular pair kernel is

\[
 K(x,y)=2\log\frac{\chi(x)-\chi(y)}{x-y}
 +W_{\rm complete}(\chi(x)-\chi(y)).
\tag{3}
\]

On the diagonal the divided difference is \(\chi'(x)\). The complete scalar factor and the full product bath are retained; only the physical first Gaussian mode is supplied separately by the conditional one-body source, exactly as in batch 33.

Let \(k^R_{kl}\) and \(k^I_{kl}\) be the double Chebyshev coefficients of the real and imaginary parts of (3), with positive indices. Set

\[
 (D_R)_{kl}=\frac{\sqrt{kl}}4k^R_{kl},
 \qquad (D_I)_{kl}=\frac{\sqrt{kl}}4k^I_{kl}.
\tag{4}
\]

For a real zero-mass fluctuation, \(y_k=2\nu[T_k]/\sqrt k\), its real energy is \(y^T(I-D_R)y\). The positivity tested here is therefore the energy coercivity relevant to the real gas. It is a different matrix from the complex density-collocation Jacobian.

The physical difference kernel has a constant original diagonal and no extra one-body remainder. In the full double-sum pullback, Jacobian and diagonal terms leave a constant \(r\). At \(\beta=2\), the order-\(N\) forcing in the first loop equation cancels; with an invertible regular master operator its order-one linear-statistic bias is zero. Thus the conditional regular one-cut CLT has \(m=0\), and the constant imaginary remainder has no fluctuation.

Under these real-model assumptions, covariance in the \(y\) coordinate is \((I-D_R)^{-1}\): it is the inverse energy Hessian, equivalently the linear response of the equilibrium measure to a real analytic source. The Gaussian phase modulus is consequently

\[
 A=(I-D_R)^{-1/2}D_I(I-D_R)^{-1/2},
 \qquad
 |G|=\det(I+A^2)^{-1/4}.
\tag{5}
\]

The computation applies this formula to finite blocks. This predicts the phase ratio only if the exact regular real-model hypotheses hold; it does not establish those hypotheses by evaluating a determinant.

## Resolution

Double Chebyshev coefficients are evaluated by a discrete cosine transform at Gauss–Chebyshev nodes. The imaginary part of the complete logarithmic kernel is unwrapped continuously on the grid before taking coefficients. The largest adjacent phase step decreases from \(0.4203\) at 96 nodes to \(0.1583\) at 256 nodes; the resulting symmetry error is below \(6\times10^{-15}\). This resolves the branch numerically, without claiming a verified logarithm on a complex neighborhood.

At 256 quadrature nodes and density basis size 64:

| Block size | Minimum real eigenvalue | Gaussian phase modulus |
|---:|---:|---:|
| 8 | 0.35032983487807 | 0.50874366325022 |
| 16 | 0.35012485885207 | 0.49896358646368 |
| 32 | 0.35012483791653 | 0.49836165331261 |
| 64 | 0.35012483791652 | 0.49835884056840 |
| 96 | 0.35012483791652 | 0.49835884049362 |
| 128 | 0.35012483791652 | 0.49835884049362 |

Increasing the quadrature from 96 to 160 changes the first 64 real coefficients by at most \(1.9\times10^{-12}\); increasing from 160 to 256 changes them by at most \(2.2\times10^{-15}\). Replacing the represented density basis 64 by 48 at fixed quadrature 256 changes those coefficients by at most \(2.2\times10^{-13}\). The reported minimum eigenvalue and phase modulus agree at the displayed precision. These resolution changes are relevant to this new kernel spectrum, rather than a repeated force-equation test.

The sampled minimum of \(|\chi'|\) is approximately \(0.89745\). The product's omitted-log bound is below \(6.3\times10^{-20}\); this controls product truncation only, separately from density, transport, Chebyshev, and floating-point errors.

## Analytic tail target

To convert a finite-block gap into an infinite-dimensional coercivity bound, suppose one proves that \(K_R\) extends analytically to the filled biellipse \(E_R^2\) and obeys \(\|K_R\|\le M_K\) there. The exact estimate from the proof note is

\[
 \|D_R-P_JD_RP_J\|
 \le M_K\sqrt{S_\infty^2-S_J^2},
 \qquad
 S_\infty=\sum_{k\ge1}kR^{-2k},
 \quad S_J=\sum_{k=1}^J kR^{-2k}.
\tag{6}
\]

For example, at \(R=1.075\) and \(J=128\), the multiplier of \(M_K\) is

\[
 \sqrt{S_\infty^2-S_{128}^2}=0.02750245876653.
\tag{7}
\]

Thus a verified analytic bound \(M_K\le10\), together with a verified finite-block gap close to (1), would give the strict infinite-dimensional gap

\[
 \kappa>0.35012-10(0.027503)>0.0750,
\tag{8}
\]

before charging any enclosure errors. The analytic bound in this sentence is a target to prove, not an output of the floating-point calculation.

The script also probes complex semicircle coordinates by continuing the cumulative-mass inversion to ellipse boundaries and evaluating the reflected analytic extension of \(K_R\). The samples are:

| Ellipse parameter | Sampled maximum of the kernel modulus | Sampled minimum bath-zero factor |
|---:|---:|---:|
| 1.025 | 4.1736 | 0.11025 |
| 1.050 | 4.1871 | 0.06866 |
| 1.075 | 4.2706 | 0.03143 |
| 1.100 | 4.6596 | 0.02480 |

The mass-inversion residual is below \(5\times10^{-16}\) on these samples. Boundary samples cannot exclude an interior divisor or a branch obstruction, and their maximum is not a proved bound on the filled biellipse. In particular, the last row does not establish that the larger domain is admissible. They indicate a plausible size for a subsequent enclosure at the smaller radius used in (7). The JSON also lists prospective tail budgets for larger block sizes; blocks above 128 have not been computed here.

Once an exact analytic transport and a strict support coercivity gap are proved, the semicircle reduction in the theorem note extends coercivity to a slightly larger integration interval. Its exterior real gap is then exactly the semicircle gap. The [endpoint Ward proof](finite-beta-core-endpoint-ward-34.md) uses the same real fluctuation bounds and the resulting phase denominator to control the moving-endpoint contribution. That reduction explains why support coercivity is a useful first certificate, while preserving the need to establish the exact equilibrium and analytic continuation.

## Artifact

The [script](finite-beta-pulledback-coercivity-34.py) and [data](finite-beta-pulledback-coercivity-34.json) contain the block spectra, phase determinants, convergence comparison, and ellipse probes. Run with one BLAS thread:

~~~sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/n4-sym-index-dressed-entropy/work/finite-beta-pulledback-coercivity-34.py
~~~

The new evidence supports real stability and an order-one Gaussian phase factor at the resolved target. Establishing the exact transport and the finite-block/analytic-tail enclosure is still necessary before applying the theorem to the physical integral. The original cycle and any exterior contribution remain separate questions.
