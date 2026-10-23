# One-nome Jacobian and reduced Bethe condition

The shifted standard family behind the batch-30 candidate has a nonzero physical Bethe Jacobian for every \(N\ge800\), at both \(\theta=1.3\) and \(\theta=2\). Its determinant has an explicit nonzero normalized limit. The family also satisfies the reduced Bethe equations at every rank, so the elementary central-orbit projector does not remove it. These statements close the Jacobian and reduced-equation qualifications for this family; they do not evaluate the coherent sum over its \(50^{N-1}\) shifts.

## Convention and finite-rank family

Set

\[
\omega=\frac{-5/4+3i\theta/(2\pi)}{51},\qquad
T=50\omega+1,\qquad
\Delta=\frac14+\frac{i\theta}{2\pi}=\frac23+17\omega.
\tag{1}
\]

The nomes and chiral fugacities are \(p=e^{2\pi i\omega}\), \(q=p^{50}\), and \(x_i=e^{2\pi i\Delta}=i e^{-\theta}\). They obey \(pq=x_1x_2x_3\).

The relevant representatives are

\[
u_j=\frac{jT}{N}+\bar u,\qquad j=0,\ldots,N-1,
\tag{2}
\]

with a common shift enforcing the SU\((N)\) constraint. On the Bethe torus with periods \(1,\omega\), these form a cyclic subgroup of order \(N\). There are no repetitions: if \(kT/N\in\mathbb Z+\omega\mathbb Z\), independence of \(1\) and \(\omega\) over \(\mathbb R\) gives \(k/N\in\mathbb Z\).

The integers \((1,N,1)\) label the *shifted configuration* in equation (4.31) of [Colombo, arXiv:2110.01911v1](https://arxiv.org/html/2110.01911v1). They are not generally the underlying Hong–Liu root labels. If \(h=\gcd(50,N)\), those labels are

\[
\widetilde p=h,\qquad \widetilde q=N/h,\qquad
(50/h)\widetilde r\equiv1\pmod{N/h}.
\tag{3}
\]

The source's existence condition \(\gcd(50,N,1)=1\) is automatic. The calculation below uses the cyclic representatives directly and hence avoids a rank-dependent relabeling.

## Exact elliptic operator

Use the physical operator in equation (2.9) of [Aharony, Mamroud, Nowik, and Weissman, arXiv:2402.03977v2](https://arxiv.org/html/2402.03977v2):

\[
Q_i=\prod_{j=0}^{N-1}S(u_i-u_j),\qquad
S(z)=e^{6\pi iz}
\prod_{D\in\{\Delta,\Delta,-2\Delta\}}
\frac{\theta_0(D-z;\omega)}{\theta_0(D+z;\omega)}.
\tag{4}
\]

The three arguments of the Bethe operator have sum zero. Their relation to the three equal physical chiral fugacities is essential: \(-2\Delta=\Delta-51\omega-2\). In particular, replacing the third argument by \(\Delta\) without adjusting the exponential prefactor changes the logarithmic derivative.

To make that correction explicit, let

\[
F_\omega(z)=\frac{2\pi iz}{\omega}-\pi i+\partial_z\log\theta_0(z;\omega).
\]

It obeys \(F_\omega(z+\omega)=F_\omega(z)\) and \(F_\omega(z+1)=F_\omega(z)+2\pi i/\omega\). The physical even kernel is

\[
h(x)=\frac{1}{2\pi i}
\sum_{D\in\{\Delta,\Delta,-2\Delta\}}
\bigl[F_\omega(D+xT)+F_\omega(D-xT)\bigr]
=-\frac{1}{2\pi i}\left.\partial_z\log S(z)\right|_{z=xT}.
\tag{5}
\]

The naive use of three identical arguments in (5) adds the spurious constant \(4/\omega\). Equivalently, the physical third chemical-potential representative can be chosen as \(\Delta-2\), so that the three representatives sum to \(51\omega\). The batch-30 action formula is invariant under this integer change; the Jacobian convention must nevertheless be tracked.

## Reduced Bethe condition

The kernel in (4) is elliptic and satisfies \(S(-z)=S(z)^{-1}\). At the torsion value (1), theta quasi-periodicity also gives the explicit identity

\[
S(z)=-\left[\frac{\theta_0(z+1/3;\omega)}{\theta_0(z-1/3;\omega)}\right]^3.
\tag{6}
\]

In the cyclic subgroup (2), every element other than the identity and a possible order-two element pairs with its negative. The paired factors in \(Q_i\) cancel and \(S(0)=1\). For odd \(N\) no other element remains, so \(Q_i=1\). For even \(N\), the remaining element is

\[
T/2=1/2+25\omega\equiv1/2\pmod{\mathbb Z+\omega\mathbb Z},
\]

and equation (4) gives \(S(1/2)=e^{3\pi i}=-1\), since each theta ratio is one. Consequently

\[
Q_i=(-1)^{N-1}\qquad\text{for every }i\text{ and every }N\ge2.
\tag{7}
\]

This is exactly the reduced equation required by the central-orbit projector in section 3 of the cited paper. The argument involves finite products and no large-rank approximation.

There are no theta zeros or poles along this configuration. Indeed, after the modular change below, every relevant chiral argument lies on a horizontal line at two thirds of the imaginary period. This also verifies the required off-wall condition directly.

## Exact spectrum and nonzero determinant

Define

\[
\tau'=\frac\omega T,\qquad
\alpha=e^{2\pi i(1+\tau')/3},\qquad r=|\alpha|<1.
\tag{8}
\]

The modular theta identity gives \(F_\omega(z)=T^{-1}F_{\tau'}(z/T)\). Since

\[
\frac\Delta T=\left(\frac23+\frac23\tau'\right)-17\tau',
\]

the logarithmic theta product has an absolutely convergent Fourier expansion on the integration line. With the physical convention (5), its coefficients are

\[
h(x)=\sum_{n\in\mathbb Z}h_ne^{2\pi inx},\qquad h_0=\frac1T,
\qquad
h_n=h_{-n}=\frac3T\frac{\alpha^n}{1+\alpha^n+\alpha^{2n}}\quad(n\ge1).
\tag{9}
\]

The decisive factorization is

\[
P_n:=1-Th_n=\frac{(1-\alpha^n)^3}{1-\alpha^{3n}}\ne0.
\tag{10}
\]

The unconstrained logarithmic derivative matrix of the \(Q_i\) is circulant, with a zero constant mode and the exact remaining eigenvalues

\[
\mu_\ell=\sum_{j=0}^{N-1}h(j/N)
\bigl(e^{-2\pi i\ell j/N}-1\bigr)
=N\left(\sum_{k\in\mathbb Z}h_{\ell+kN}-\sum_{k\in\mathbb Z}h_{kN}\right),
\quad 1\le\ell<N.
\tag{11}
\]

Let \(H_N\) be the normalized determinant of \(\partial\log(Q_i/Q_N)/\partial u_j\) in SU\((N)\) coordinates \(u_N=-\sum_{j<N}u_j\), with each derivative divided by \(2\pi i\). Then

\[
H_N=N\prod_{\ell=1}^{N-1}\mu_\ell.
\tag{12}
\]

One way to see the factor \(N\) is to use the coordinate basis \(e_j-e_N\): its Gram determinant is \(N\), while the restriction of the circulant matrix to the sum-zero subspace has eigenvalues \(\mu_1,\ldots,\mu_{N-1}\).

The complete estimates and their derivation are in [torsion-jacobian-bound-31.md](torsion-jacobian-bound-31.md). They give, at both fixed values of \(\theta\),

\[
\frac{N}{62500|T|}\le|\mu_\ell|\le\frac{5089N}{|T|},
\qquad N\ge800,\quad1\le\ell<N.
\tag{13}
\]

The certificate uses only \(r<24/25\), the lower bound \(|P_n|>1/31250\), and a geometric bound on the extra Fourier terms in (11). The corresponding rational inequalities are checked by [one-nome-jacobian-certificate-31.py](one-nome-jacobian-certificate-31.py), with output in [one-nome-jacobian-certificate-31.json](one-nome-jacobian-certificate-31.json).

In fact, pairing \(\ell\) with \(N-\ell\) and controlling the accumulated error gives the stronger complex asymptotic

\[
H_N=N\left(-\frac NT\right)^{N-1}
\left[\frac{(\alpha;\alpha)_\infty^3}{(\alpha^3;\alpha^3)_\infty}\right]^2
\left(1+O(Nr^{N/2})\right).
\tag{14}
\]

The product is convergent and nonzero. Therefore

\[
\log|H_N|=N\log N-(N-1)\log|T|
+2\log\left|\frac{(\alpha;\alpha)_\infty^3}{(\alpha^3;\alpha^3)_\infty}\right|+o(1),
\qquad
\frac{\log|H_N|}{N^2}\longrightarrow0.
\tag{15}
\]

This proves regularity at every sufficiently large rank, without an arithmetic subsequence or an assumption of generic determinant behavior. No assertion about the finitely many ranks below 800 is needed for (15).

## Consequence for the signed-index attempt

The action values in [one-nome-bethe-cancellation-30.md](one-nome-bethe-cancellation-30.md) cannot be discarded on grounds of a large-rank Jacobian zero or an exponentially small Jacobian for this family. The correct determinant has exactly the subleading behavior required for the individual-term calculation, and the reduced Bethe condition holds.

Let \(T_N(\theta)\) denote the actual individual shifted standard summand associated with (2), including its Jacobian and standard prefactors. Applying the off-wall integrand asymptotic in equations (4.38)–(4.44) of Colombo, together with (15) and the subleading prefactors, gives

\[
\log|T_N(\theta)|=F_{1,1}(\theta,50)N^2+o(N^2),
\qquad \theta\in\{1.3,2\}.
\tag{16}
\]

The term is regular for every \(N\ge800\); this is a limit along all sufficiently large ranks. The previously unresolved generic-Jacobian assumption has been removed.

At the control point, the actual summand retains the positive rate \(F_{1,1}(2,50)=11.2940812478989\ldots\), while the full matrix integral converges to a nonzero constant. For the exact remainder \(R_N=I_N-T_N(2)\), this proves

\[
\frac{R_N}{T_N(2)}=-1+\delta_N,\qquad
\log|\delta_N|=-11.2940812478989\ldots\,N^2+o(N^2).
\tag{17}
\]

Thus exponential cancellation in the exact decomposition containing this summand follows, without a remaining determinant qualification. At \(\theta=1.3\), the positive individual rate \(11.64878711011086\ldots\) still does not determine the full pressure: the complete coherent \(50^{N-1}\) shift sum of the root and any other Bethe sectors remain to be controlled.

Those other sectors now have additional exact structure: [the torsion-family construction](one-nome-torsion-bethe-family-31.md) gives three explicit continuous families when \(3\mid N\), and [the Hesse classification](one-nome-hesse-classification-31.md) classifies the reduced root set away from Weyl and chiral-pole collisions at every rank. Neither result evaluates the coherent shift sum or the continuous-component periods.

The parameter \(L=50\) is fixed throughout, before \(N\to\infty\). No one-nome limit is interchanged with the rank limit.
