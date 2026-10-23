# Certified real coercivity for the represented transport

Date: 2026-10-23. The exact represented basis-48 transport has a strictly positive infinite-dimensional real-energy gap:

\[
 \boxed{Q_R[\nu]\ge0.33996339\,Q_{\log}[\nu]}
\tag{1}
\]

for every real zero-mass signed measure of finite logarithmic energy on \([-1,1]\). This certifies the operator tested numerically in batch 34. It concerns the represented transport and kernel; it does not certify the exact physical equilibrium or the complex endpoint-and-density Newton inverse.

The [script](finite-beta-coercivity-enclosure-35.py) and [certificate](finite-beta-coercivity-enclosure-35.json) use the [CDF enclosure](finite-beta-cdf-enclosure-35.md) and the complete [analytic kernel bound](finite-beta-kernel-enclosure-35.md). The single finite-block calculation used 110-bit Arb arithmetic, 512 quadrature nodes, a block of size 256, and one internal thread. It completed successfully in approximately 6.45 seconds.

## Matrix normalization

Expand the real kernel as \(K_R(x,y)=\sum k_{kl}T_k(x)T_l(y)\). For positive indices define

\[
 D_{kl}=\frac{\sqrt{kl}}4k_{kl},
 \qquad y_k=\frac{2\nu[T_k]}{\sqrt k}.
\tag{2}
\]

Then

\[
 Q_{\log}[\nu]=\sum_{k\ge1}y_k^2,
 \qquad Q_R[\nu]=\langle y,(I-D)y\rangle.
\tag{3}
\]

The constant mode is absent because \(\nu[1]=0\). Thus positive definiteness of this real operator is the relevant energy coercivity, independently of any collocation Jacobian.

Let \(\theta_j=(2j+1)\pi/(2N)\), \(x_j=\cos\theta_j\), with \(N=512\). The script encloses the exact represented CDF root at every node and identifies it with the certified analytic branch. It evaluates the complete real kernel at these node pairs, including the diagonal divided difference \(\chi'(x_j)\). The only omitted product terms have an explicit bound below. With

\[
 B_{kj}=\frac{\sqrt k}{N}\cos(k\theta_j),\qquad1\le k\le J=256,
\tag{4}
\]

the discrete matrix is \(\widetilde D=BKB^T\). Ball matrix multiplication encloses all evaluation and transformation roundoff.

## Finite block

Form \(A=I-\widetilde D-0.34I\). A floating-point Cholesky inverse supplies a preconditioner \(P\), interpreted thereafter as an exact dyadic lower-triangular matrix with positive diagonal. Arb verifies

\[
 \|PAP^T-I\|_\infty<7.36\times10^{-15}<1.
\tag{5}
\]

The true matrix inside this enclosure is real symmetric. Hence \(PAP^T\) is positive definite, and invertibility of the triangular \(P\) proves \(A>0\). The discrete block therefore has a rigorously established gap of \(0.34\); no floating-point eigenvalue is used as a certificate.

## Aliasing and product remainder

The analytic kernel majorant is \(M_K=10\) on \(E_R^2\), \(R=1.075\). Its positive-index Chebyshev coefficients obey \(|k_{kl}|\le4M_KR^{-k-l}\). The discrete cosine transform folds higher indices \(2rN\pm k\). Put

\[
 u_k=\sqrt k\,R^{-k},\qquad
 v_k=\sqrt k\,(R^k+R^{-k})\frac{R^{-2N}}{1-R^{-2N}},
 \qquad1\le k\le J.
\tag{6}
\]

Summing the two-dimensional aliases and taking the operator norm bounds the discrepancy between the full-kernel discrete block and its exact coefficient block by

\[
 \epsilon_{\rm alias}
 \le M_K\big(2\|u\|\|v\|+\|v\|^2\big)
 <4.50\times10^{-21}.
\tag{7}
\]

The pointwise product remainder is bounded using the exact regrouping and tail formula in the kernel note, with imaginary span at most \(1.3\). If its uniform bound is \(\delta\), (4) gives the additional operator error

\[
 \epsilon_{\rm product}\le\delta\sum_{k=1}^Jk
 =\delta J(J+1)/2<2.04\times10^{-11}.
\tag{8}
\]

This error is charged separately, so an analytic bound for the complete product is never silently substituted for a truncated point evaluation.

## Infinite tail

For \(S_\infty=\sum_{k\ge1}kR^{-2k}\) and \(S_J=\sum_{k=1}^JkR^{-2k}\), coefficient decay gives

\[
 \|D-P_JDP_J\|
 \le M_K\sqrt{S_\infty^2-S_J^2}
 <0.000036607211.
\tag{9}
\]

On the complementary coordinates the unperturbed operator is the identity. Combining (5), (7), (8), and (9) proves

\[
 I-D\ge
 \big(0.34-\epsilon_{\rm alias}-\epsilon_{\rm product}
 -\epsilon_{\rm tail}\big)I,
\tag{10}
\]

whose certified lower endpoint is \(0.3399633927687757\). Equation (1) rounds that endpoint downward.

## Conditional neighborhood

The transport perturbation formulas in the CDF note are monotone in a common error budget. Consequently, for

\[
 \|\Delta A\|_{E_{1.2}}\le\varepsilon,
 \quad |\Delta b|\le\varepsilon,
 \quad 0\le\varepsilon\le10^{-4},
\tag{11}
\]

they imply \(\|\Delta\chi\|\le1.692\varepsilon\) and \(\|\Delta\chi'\|\le4.456\varepsilon\). The kernel enclosure includes the entire intervening map segment. Its pair derivative bound below 200 therefore gives

\[
 \|\Delta K_R\|_{E_{1.075}^2}
 \le\frac{8.912\varepsilon}{0.4368-4.456\varepsilon}
 +676.8\varepsilon.
\tag{12}
\]

The first term bounds the logarithm of the divided difference; the second bounds the pair interaction. The induced energy-operator difference is at most \(S_\infty\|\Delta K_R\|\), with \(S_\infty<48\). In particular, the explicit sufficient condition \(\varepsilon\le8\times10^{-6}\) preserves a coercivity gap greater than \(0.072\). This is an allowance for a future exact-equilibrium enclosure, not a claim that the true equilibrium already satisfies (11).

## Boundary of the result

The represented CDF transport, complete analytic kernel, and infinite real coercivity are now certified. The separate bounded complex Newton attempt did not prove existence of an exact physical equilibrium near the represented density. Therefore the noncancellation theorem and endpoint Ward argument still cannot be asserted for the original physical conditional integral solely from these certificates. The complex endpoint coordinate and its analytic norm conversion remain outside the real-energy certificate.

Reproduce the finite calculation after the CDF and kernel certificates with

~~~sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/n4-sym-index-dressed-entropy/work/finite-beta-coercivity-enclosure-35.py
~~~
