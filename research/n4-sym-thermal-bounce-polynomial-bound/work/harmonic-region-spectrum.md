# A full-region Gaussian spectrum diagnostic

Arbitrary-precision calculations for the massive harmonic chain support a fixed near-one Rényi interval for all modes in a fixed physical inner interval, but do not prove its continuum limit. They also expose two distinct limitations of possible proofs: a proposed common pure Gaussian reference can violate the uncertainty inequality, and the Petz sufficient domain can fail while the sandwiched sufficient domain remains open.

The calculation extends the one-oscillator setting of [harmonic-collar-comparison.md](harmonic-collar-comparison.md) to $9,17,33,65$ interior oscillators. It retains the small symplectic mixing margins rather than replacing them by machine precision. The script is [harmonic-region-spectrum.py](harmonic-region-spectrum.py), and the full output, including the threshold bracket, is [harmonic-region-spectrum.json](harmonic-region-spectrum.json).

## Geometry and covariance

Use the Hamiltonian and principal-matrix Dirichlet convention of the companion note,

\[
H_{a,L}=\frac1{2a}\left(p^{\mathsf T}p+q^{\mathsf T}K_{a,L}q\right),
\qquad K_{a,L}=(m^2a^2+2)I-\mathsf A_L.
\tag{1}
\]

The target $\rho_a$ is the infinite-chain thermal state restricted to the inner sites $-J,\ldots,J$. The reference $\sigma_a$ is the thermal state of the finite Dirichlet chain $-L,\ldots,L$, restricted to those same sites. The reported family has

\[
m=r=1,\qquad\beta=4,\qquad\delta=\frac14,
\qquad Ja=r,\qquad La=r+\delta.
\tag{2}
\]

The Dirichlet walls lie at $\pm(L+1)a$. Thus the actual physical collar width is $\delta+a\geq\delta$, tending to the fixed positive width $\delta$ as $a\downarrow0$. The inner interval remains $[-1,1]$ throughout, while its number of oscillator modes grows.

For either state write $V_\chi=\operatorname{diag}(X_\chi,P_\chi)$, in the convention $[q_j,p_k]=i\delta_{jk}$ and vacuum covariance $I/2$ for a unit oscillator. The reference covariance is obtained by the exact sine diagonalization of $K_{a,L}$. For the target, the coefficients are evaluated directly by Fourier integration:

\[
(X_\rho)_{ij}=x_{|i-j|},\qquad
x_d=\frac1{2\pi}\int_0^\pi
\frac{\cos(d\theta)}{\omega_a(\theta)}
\coth\frac{\beta\omega_a(\theta)}{2a}\,d\theta,
\qquad
\omega_a(\theta)=\sqrt{m^2a^2+4\sin^2(\theta/2)}.
\tag{3}
\]

The momentum coefficients follow without a second integral,

\[
p_d=(m^2a^2+2)x_d-x_{|d-1|}-x_{d+1}.
\tag{4}
\]

These are actual infinite-chain covariances, rather than a large finite exterior approximation. The integrals and symmetric eigensystems were evaluated with mpmath at $80,90,140,240$ decimal digits for the four lattice spacings. They are arbitrary-precision evaluations, not interval-certified error bounds.

## Williamson transform and tested domain

For a positive block-diagonal covariance, diagonalize

\[
X_\chi^{1/2}P_\chi X_\chi^{1/2}
=U_\chi\operatorname{diag}(\nu_{\chi,j}^2)U_\chi^{\mathsf T},
\qquad
A_\chi=X_\chi^{1/2}U_\chi\operatorname{diag}(\nu_{\chi,j}^{-1/2}).
\tag{5}
\]

Then $S_\chi=\operatorname{diag}(A_\chi,A_\chi^{-\mathsf T})$ is symplectic and $V_\chi=S_\chi\operatorname{diag}(\nu_\chi,\nu_\chi)S_\chi^{\mathsf T}$. For $p>0$, the normalized Gaussian power $\chi^p/\operatorname{Tr}\chi^p$ has the same $S_\chi$ and symplectic eigenvalues

\[
\nu_{\chi,j}(p)=\frac12\coth\left[
\frac p2\log\frac{\nu_{\chi,j}+1/2}{\nu_{\chi,j}-1/2}
\right].
\tag{6}
\]

Let $V_\chi(p)$ denote the corresponding covariance. The scalar power normalization is

\[
\log\operatorname{Tr}\chi^q
=-\sum_j\log\left[(\nu_{\chi,j}+1/2)^q
-(\nu_{\chi,j}-1/2)^q\right].
\tag{7}
\]

For the Petz calculation at $q>1$, form

\[
M_q=V_\sigma(q-1)-V_\sigma(q)>0,
\qquad
A_q=M_q^{-1/2}
\bigl[V_\rho(q)-V_\sigma(q)\bigr]M_q^{-1/2}.
\tag{8}
\]

When $I-A_q>0$, the centered Gaussian formula gives the exact normalized identity

\[
\boxed{
\operatorname{Tr}\rho^q\sigma^{1-q}
=\frac{\operatorname{Tr}\rho^q}{\operatorname{Tr}\sigma^q}
\det(I-A_q)^{-1/2}.
}
\tag{9}
\]

This is [Seshadreesan, Lami and Wilde, arXiv:1706.09885v2, Theorem 19](https://arxiv.org/html/1706.09885v2#S4), divided by its identical-state value. The division cancels the reference determinant before evaluating the answer. No sign restriction on $V_\rho-V_\sigma$ is imposed. The covariance convention of the cited source is twice the one used here; the factor cancels in (8)–(9).

For the sandwiched domain, set $\gamma=(q-1)/q$ and test instead

\[
F_\gamma=V_\sigma(\gamma)-V_\sigma>0,
\qquad
T_\gamma=F_\gamma^{-1/2}(V_\rho-V_\sigma)F_\gamma^{-1/2}.
\tag{10}
\]

The condition $\lambda_{\max}(T_\gamma)<1$ is precisely $V_\sigma(\gamma)>V_\rho$, the sufficient domain in [the same source, Theorem 22](https://arxiv.org/html/1706.09885v2#S5). Both $T_\gamma$ and $A_q$ are signed matrices in this problem. Their tests are different: (10) contains the raw target covariance, while (8) contains the normalized $q$th power of the target.

The implementation evaluates these congruences in the reference Williamson coordinates. There $M_q$ and $F_\gamma$ are diagonal, so the normalization does not require subtracting and inverting nearly singular matrices in the original spatial coordinates. The spectra agree with (8) and (10), because the two normalized representations are related by orthogonal transformations.

## Refinement result

The smallest symplectic excesses are already far below double precision after the first refinement:

| Lattice spacing $a$ | Inner modes | $\min_j(\nu_{\sigma,j}-1/2)$ | $\min_j(\nu_{\rho,j}-1/2)$ |
| --- | ---: | ---: | ---: |
| $1/4$ | 9 | $1.1473\times10^{-13}$ | $2.8522\times10^{-11}$ |
| $1/8$ | 17 | $5.3357\times10^{-27}$ | $1.3362\times10^{-21}$ |
| $1/16$ | 33 | $6.8569\times10^{-54}$ | $1.0460\times10^{-42}$ |
| $1/32$ | 65 | $7.6848\times10^{-108}$ | $4.5805\times10^{-85}$ |

Clipping these excesses to a double-precision floor therefore changes the large modular eigenvalues. Such clipping is not used for the reported results.

The small fixed-order Petz estimates remain finite as all the interior modes are retained:

| $a$ | $D^{\rm P}_{1.1}(\rho_a\Vert\sigma_a)$ | $D^{\rm P}_{1.25}(\rho_a\Vert\sigma_a)$ | $\lambda_{\min}(I-A_{1.25})$ |
| --- | ---: | ---: | ---: |
| $1/4$ | 0.069170 | 0.127481 | 0.858042 |
| $1/8$ | 0.105386 | 0.202808 | 0.815825 |
| $1/16$ | 0.133517 | 0.267251 | 0.782308 |
| $1/32$ | 0.151387 | 0.312072 | 0.762262 |

At each displayed lattice spacing, these finite Petz values also upper-bound the corresponding sandwiched divergences. They are evidence for a finite fixed-order continuum bound, not proof of uniformity beyond the tested matrices.

The domain tests separate at larger order:

| $a$ | $\lambda_{\max}(T_{\gamma})$, $q=1.5$ | $\|T_\gamma\|_1$, $q=1.5$ | $\lambda_{\min}(I-A_{1.5})$ |
| --- | ---: | ---: | ---: |
| $1/4$ | 0.352298 | 0.843341 | $-1.10575$ |
| $1/8$ | 0.454645 | 1.132563 | $-21.17884$ |
| $1/16$ | 0.523830 | 1.284929 | $-2165.11017$ |
| $1/32$ | 0.573394 | 1.420103 | $-1.62280\times10^7$ |

Thus the displayed Petz sufficient condition fails at $q=1.5$ even though the sandwiched sufficient condition still holds for all four finite matrices. Failure of the Petz condition is not a demonstration of divergence of the sandwiched quantity. At $q=2$, the sandwiched condition also fails in the tested family; no separate divergence claim is inferred from that failure here.

For the 33-mode case, bisection locates the zero of the Petz domain's smallest eigenvalue between

\[
q_-=1.40142822265625,\qquad
q_+=1.401458740234375.
\tag{11}
\]

The evaluated minimum eigenvalues are respectively $+0.000477927625922458$ and $-0.000504901906119776$. This is a numerical bracket for the positivity test (8), not an interval-certified theorem about a continuum critical order.

## A common pure covariance can fail

A possible positive-noise shortcut would choose a pure covariance below both $V_\rho$ and $V_\sigma$. In the present block geometry, the particularly natural hybrid is

\[
V_{\rm hyb}=\operatorname{diag}(X_\sigma,P_\rho).
\]

It is physical exactly when $4X_\sigma^{1/2}P_\rho X_\sigma^{1/2}\geq I$. The high-precision diagnostic gives

| $a$ | $\lambda_{\min}(4X_\sigma^{1/2}P_\rho X_\sigma^{1/2}-I)$ |
| --- | ---: |
| $1/4$ | $-0.00267468540337903$ |
| $1/8$ | $-0.0104498434969188$ |
| $1/16$ | $-0.0181403239787657$ |
| $1/32$ | $-0.0225374328711333$ |

The negative signs are macroscopic compared with the working precision. In particular, the proposed interval $(4P_\rho)^{-1}\leq Q_0\leq X_\sigma$ for a block-diagonal common pure covariance is empty in these examples. This rules out that shortcut for the tested parameters; it does not rule out the positive-noise construction in parameter ranges where the hybrid is physical, or more general comparison methods for signed covariances.

## Remaining analytical estimate

The data support controlling the signed boundary correction relative to a powered-reference margin, rather than uniformly lower-bounding every symplectic eigenvalue away from $1/2$. They do not establish a trace-class continuum operator, a uniform determinant normalization, or the passage to the full continuum local algebra. Those require an analytic estimate linking the boundary-induced smooth covariance difference to the reference modular spectrum. The parent analysis in [continuum-region-collar.md](continuum-region-collar.md) addresses that remaining problem.

All computations in this note are diagnostics for a stable massive one-dimensional Gaussian model. They are not an interacting SYM estimate or a verdict on the thermal-bounce proposition.
