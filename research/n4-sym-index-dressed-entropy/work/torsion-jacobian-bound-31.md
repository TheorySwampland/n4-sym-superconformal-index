# Torsion Jacobian bound

For the physical Bethe operator at \(\theta=13/10\) or \(\theta=2\), the shifted configuration with \(T=50\omega+1\) has a nonzero Jacobian for every \(N\ge800\). Explicit eigenvalue bounds prove

\[
\log|H_N|=N\log N-(N-1)\log|T|+O(N)=o(N^2).
\tag{1}
\]

This removes the determinant-degeneracy alternative for this family at sufficiently large rank. It does not evaluate the complete shift sum.

## Physical convention

Set

\[
\omega=\frac{-5/4+3i\theta/(2\pi)}{51},\quad
T=50\omega+1,\quad
\Delta=\frac14+\frac{i\theta}{2\pi}=\frac23+17\omega.
\]

The physical Bethe operator uses potentials \((\Delta,\Delta,-2\Delta)\), as in [Aharony et al., arXiv:2402.03977v2, equation (2.9)](https://arxiv.org/html/2402.03977v2). This distinction matters for the Jacobian, even though the three physical chiral fugacities are equal.

Define

\[
F_\omega(z)=\frac{2\pi iz}{\omega}-\pi i+\partial_z\log\theta_0(z;\omega),
\]

\[
h(x)=\frac{1}{2\pi i}\sum_{D\in\{\Delta,\Delta,-2\Delta\}}
\left[F_\omega(D+xT)+F_\omega(D-xT)\right].
\tag{2}
\]

Because \(-2\Delta=\Delta-51\omega-2\), \(F_\omega(z+\omega)=F_\omega(z)\), and \(F_\omega(z+1)=F_\omega(z)+2\pi i/\omega\), replacing \(-2\Delta\) by \(\Delta\) would incorrectly add \(4/\omega\) to \(h\). That replacement produces a spurious large constant and must not be used in a regularity argument.

## Fourier calculation

Apply the modular transformation with matrix \(\left(\begin{smallmatrix}1&0\\50&1\end{smallmatrix}\right)\), and set

\[
\tau'=\frac\omega T,\quad q'=e^{2\pi i\tau'},\quad
\delta=\frac23+\frac23\tau',\quad
\alpha=e^{2\pi i(1+\tau')/3},\quad r=|\alpha|<1.
\tag{3}
\]

The theta transformation gives \(F_\omega(z)=T^{-1}F_{\tau'}(z/T)\); this follows by logarithmically differentiating the standard theta transformation and canceling the linear terms, using the formulas in [DLMF, section 20.7(viii)](https://dlmf.nist.gov/20.7#viii). Also \(\Delta/T=\delta-17\tau'\). The absolutely convergent Fourier expansion in the strip \(0<\Im\delta<\Im\tau'\) therefore yields

\[
h(x)=\sum_{n\in\mathbb Z}h_ne^{2\pi inx},\qquad h_0=\frac1T,
\]

\[
h_n=h_{-n}=\frac3T\frac{\alpha^n}{1+\alpha^n+\alpha^{2n}},\qquad n\ge1.
\tag{4}
\]

The useful factorization is

\[
P_n:=1-Th_n=\frac{(1-\alpha^n)^3}{1-\alpha^{3n}}\ne0.
\tag{5}
\]

Thus the torsion value of \(\Delta\) does not cause a zero continuum Fourier factor. The following bounds are immediate:

\[
|Th_n|\le A r^n,\qquad A=\frac6{1-r^3},\qquad
|P_n|\ge\delta_*:=\frac{(1-r)^3}{1+r^3}>0.
\tag{6}
\]

## Finite-rank eigenvalue

At the equally spaced representatives \(u_j=jT/N+\text{constant}\), the unconstrained logarithmic derivative matrix is circulant. Its nonconstant Fourier eigenvalues are

\[
\mu_\ell=\sum_{j=0}^{N-1}h(j/N)\left(e^{-2\pi i\ell j/N}-1\right)
=N\left(\sum_{k\in\mathbb Z}h_{\ell+kN}-\sum_{k\in\mathbb Z}h_{kN}\right),
\quad 1\le\ell<N.
\tag{7}
\]

The constant mode vanishes. Imposing the SU\((N)\) coordinate constraint and taking the ratios \(Q_i/Q_N\) gives \(H_N=N\prod_{\ell=1}^{N-1}\mu_\ell\), with the displayed orientation convention; its modulus is independent of determinant orientation.

For \(1\le\ell\le N/2\), separate the \(h_\ell\) term in (7). Equations (5)–(6) give

\[
\left|\frac{T\mu_\ell}{N}+P_\ell\right|
\le A\frac{r^{N-\ell}+r^{N+\ell}+2r^N}{1-r^N}
\le A\frac{r^{N/2}+3r^N}{1-r^N}.
\tag{8}
\]

The symmetry \(\mu_{N-\ell}=\mu_\ell\) covers all other modes.

## Uniform endpoint certificate

For both requested values of \(\theta\),

\[
\frac{2\pi\Im\tau'}3
=\frac\theta{51|T|^2}>\frac1{24},\qquad
|T|^2=\frac{529}{10404}+\frac{625\theta^2}{289\pi^2}.
\tag{9}
\]

The elementary bound \(\pi>3.14\) proves the strict inequality by rational arithmetic. Since \(e^{-x}\le(1+x)^{-1}\), it follows that

\[
r<\frac{24}{25},\qquad A<53,\qquad \delta_*>\frac1{31250}.
\tag{10}
\]

At \(N=800\), exact rational arithmetic gives

\[
53\frac{(24/25)^{400}+3(24/25)^{800}}{1-(24/25)^{800}}
<\frac1{62500}.
\tag{11}
\]

The left side of (8) is bounded by a decreasing function of \(N\), so (11) applies to every \(N\ge800\). Consequently all nonconstant eigenvalues satisfy

\[
\frac{N}{62500|T|}\le|\mu_\ell|\le\frac{5089N}{|T|},
\qquad N\ge800.
\tag{12}
\]

The upper bound follows by summing the absolute Fourier coefficients using (6) and (10); it is deliberately loose. Taking logarithms of the product proves (1). The script [one-nome-jacobian-certificate-31.py](one-nome-jacobian-certificate-31.py) verifies the rational inequalities in (9)–(11), without a parameter scan.

## Stronger determinant limit

Equation (8) also gives a convergent normalized determinant. Since \(|P_n|\ge\delta_*>0\), the accumulated relative alias error is \(O(Nr^{N/2})\). Pairing the modes \(\ell\) and \(N-\ell\) then gives

\[
\frac{|T|^{N-1}|H_N|}{N^N}
\longrightarrow
\left|\prod_{n=1}^{\infty}P_n\right|^2
=\left|\frac{(\alpha;\alpha)_\infty^3}{(\alpha^3;\alpha^3)_\infty}\right|^2>0.
\tag{13}
\]

Every product converges absolutely because \(|\alpha|<1\). This strengthens (1), but the elementary bounds (12) already suffice to show that the Jacobian contributes no \(N^2\) rate.

With the orientation \(H_N=N\prod\mu_\ell\), the stronger complex statement is

\[
H_N=N\left(-\frac NT\right)^{N-1}
\left[\frac{(\alpha;\alpha)_\infty^3}{(\alpha^3;\alpha^3)_\infty}\right]^2
\left(1+O(Nr^{N/2})\right).
\tag{14}
\]

Indeed the product of the \(N-1\) relative errors in (8) differs from one by \(O(Nr^{N/2})\). The remaining product pairs \(P_n\) with itself, except for the single middle mode when \(N\) is even; its difference from the infinite paired product is \(O(r^{N/2})\).

As a convention check, the direct physical sum (2), evaluated from the logarithmic derivative of the Jacobi theta function at 50 decimal digits, agrees with the Fourier series (4) truncated after 3000 positive modes at \(x=0.1,0.3\), for each of \(\theta=1.3,2\). Absolute discrepancies are below \(1.6\times10^{-48}\). This check uses the three arguments \(\Delta,\Delta,-2\Delta\) directly; the proof of (4) is the modular calculation above.
