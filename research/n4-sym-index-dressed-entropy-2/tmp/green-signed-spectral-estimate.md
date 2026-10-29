# A quantitative failure of uniform Green spectral suppression

Date: 2026-10-28. Sixteenth exploration, baseline \(\texttt{5427491}\). Status: the proposed bound \(7/10\) for the actual signed lower Green endpoint has **not** been established. A previously untested spectral-removal mechanism is ruled out quantitatively: a complete high-Casimir part of an actual source-supported diagonal component has zero quadratic Green-endpoint pressure, despite the rare neutral endpoint and the Casimir inverse. This does not estimate the coherent full physical coefficient. The mechanism is stopped at this obstruction; no additional reformulation is claimed as completion. New derivations await independent review.

The unit entry, sixteenth coordination, report completion requirement, [actual Green reduction](../work/neutral-gram-pressure.md), and [actual Gram input](neutral-gram-operator.md) were read. The target path was checked absent before writing. The old trace-norm barrier and finite-representation heat filter are inputs, not reproved. No numerical scan, unchanged-proof review, report edit, commit, or delegation was performed.

## Named estimate and mechanism tested

The target is the complete original lower endpoint
\[
J_{N,K}(a)=\int_{SU(N)}w_{K_N^\star}(Q_N)
\Gamma_N(Q_N,\mathscr C_N^\dagger F_{N,a})\,dU,
\qquad F_{N,a}=[X^a]e^{S_N(X,U)}.
\tag{1}
\]
Here every source mode, the original SU factor, all column identifications, and all four charges remain. The assigned goal was a complete Gaussian upper rate at most \(7/10\) at
\(\alpha_\star=(1,544/3375,544/3375,0)\), improving the inherited \(733/1000\) ceiling.

The live mechanism tested was uniform quadratic suppression of the growing Casimir spectrum by the actual endpoint coupling and the inverse \(\mathscr C_N^\dagger\). Such a suppression could have made a coherent low-spectrum calculation sufficient. The result below shows that the complete complementary spectrum cannot be discarded on that basis.

Write
\[
Q_N=\sum_{m\ge1}\frac{a_m}{m}|p_m|^2,\qquad
a_m=\Lambda\mathfrak q^m,\qquad
w_k(q)=e^{-q}q^k/k!,
\]
\[
\chi_N=\sum_{K_N^\star<k\le L_N}w_k(Q_N),
\qquad K_N^\star=\lfloor\kappa_B^\star N^2\rfloor,
\quad L_N=\lceil\Theta N^2\rceil.
\tag{2}
\]
The parameters are the actual fixed parameters of the prior reduction. Put
\[
\sigma_B=\sqrt{2\kappa_B^\star/a_1},\qquad
d_0=\kappa_B^\star\log(1+1/a_1)>0.
\]
The actual Haar band mean has rate \(-d_0\), and the inherited bounds give
\(\sigma_B<3/250\) at both small targets.

## An actual source-supported sequence of character labels

Let
\[
a_N=(N^2,\operatorname{round}(BN^2),
\operatorname{round}(BN^2),0),\qquad
D_N=N^2+2\operatorname{round}(BN^2).
\]
Write
\[
D_N-N(N-1)=q_N(N-1)+r_N,\qquad 0\le r_N<N-1.
\]
Choose the canonical SU partition
\[
\lambda_{N,i}
=2(N-i)+q_N+\mathbf1_{\{i\le r_N\}}
\quad(1\le i\le N-1),\qquad
\lambda_{N,N}=0.
\tag{3}
\]
It has size \(D_N\), and all consecutive momentum gaps
\[
\ell_i-\ell_{i+1}\ge3,\qquad \ell_i=\lambda_{N,i}+N-i.
\tag{4}
\]

This is an actual label in the surviving maximal-grade canonical diagonal block of the fully folded coefficient matrix. Its diagonal coefficient is strictly positive: the minimal-grade three-scalar contribution with cycle type \((1^{D_N})\) already contributes
\[
\frac{(\dim_{S_{D_N}}\lambda_N)^2}
{a_{N,1}!\,a_{N,2}!\,a_{N,3}!}>0.
\tag{5}
\]
No same-charge SU subtraction or higher column can enter this maximal canonical degree, by the saved exact block identity. This observation only establishes that the channel occurs in the actual target coefficient; it is not a lower bound for the full signed coefficient.

Its label Casimir is macroscopic. With the normalization
\[
c_\lambda=N|\lambda|+
\sum_i\lambda_i(\lambda_i-2i+1)-|\lambda|^2/N,
\]
one may write \(\lambda_N=2\rho+q_N\omega_{N-1}+\omega_{r_N}\). Hence
\[
\begin{aligned}
c_{\lambda_N}
={}&\frac23N(N^2-1)+3q_N(N-1)+3r_N(N-r_N)\\
&+\frac{q_N^2(N-1)}N+\frac{2q_Nr_N}N+
\frac{r_N(N-r_N)}N,
\end{aligned}
\]
and
\[
\boxed{c_{\lambda_N}/N^3\longrightarrow2/3.}
\tag{6}
\]

## Actual Gram coupling with only linear-rank loss

For a partition satisfying (4), consider the actual probability measure
\[
d\mu_{\lambda,N}=|s_\lambda(U)|^2dU
\]
on \(U(N)\). Its mass is one. The neutral diagonal equals its SU value because \(\chi_N|s_\lambda|^2\) is invariant under common rotation.

At the fixed tilt \(t=1/10\), Weyl's formula and the determinant integration identity give exactly
\[
Z_{\lambda,N}(t)
:=\int e^{t(p_1+p_{-1})}d\mu_{\lambda,N}
=\det\bigl[I_{\ell_i-\ell_j}(2t)\bigr]_{i,j=1}^N.
\tag{7}
\]
This is an actual finite Toeplitz minor, with no Gaussian replacement.

Every diagonal entry is \(I_0(2t)\ge1+t^2\). The off-diagonal row sum is at most
\[
2\sum_{n\ge3}I_n(2t)
\le2e^{t^2}\sum_{n\ge3}\frac{t^n}{n!}
\le\frac4{11583}.
\]
For the last bound use \(e^{1/100}\le100/99\) and
\[
\sum_{n\ge3}\frac{(1/10)^n}{n!}
\le\frac{1}{5850}.
\]
The matrix is Hermitian positive definite, and the row-sum bound therefore gives
\[
\boxed{Z_{\lambda,N}(1/10)\ge(126/125)^N.}
\tag{8}
\]

Let
\[
\mathcal E_N=\{\operatorname{Re}p_1/N\ge\sigma_B\}.
\]
Since \(|p_1|\le N\),
\[
Z_{\lambda,N}(1/10)
\le e^{\sigma_BN/5}
+e^{N/5}\mu_{\lambda,N}(\mathcal E_N).
\]
Now
\[
\log(126/125)\ge1/126>3/1250\ge\sigma_B/5.
\]
Consequently, for all sufficiently large ranks,
\[
\mu_{\lambda,N}(\mathcal E_N)
\ge\frac12
\exp\left[-N\left\{\frac15-\log(126/125)\right\}\right].
\tag{9}
\]
This estimate is uniform over every label satisfying (4).

On this whole event,
\[
Q_N\ge a_1\sigma_B^2N^2=2\kappa_B^\star N^2.
\]
The actual lower Poisson deletion and the complete upper tail are both exponentially small at speed \(N^2\). Thus \(\chi_N\ge1/2\), uniformly on \(\mathcal E_N\), through all sufficiently large ranks. Equations (8)–(9) prove
\[
\boxed{
G_N^\chi(\lambda_N,\lambda_N)
\ge\frac14e^{-C N},\qquad
C=\frac15-\log(126/125).}
\tag{10}
\]
Since this diagonal is at most one,
\[
\boxed{
\lim_NN^{-2}\log G_N^\chi(\lambda_N,\lambda_N)=0.}
\tag{11}
\]

Thus the actual endpoint Gram coupling on an original target-supported sequence with label Casimir of order \(N^3\) has no negative quadratic rate. This is stronger than the earlier generic diagonal lower bound, but is used here only to test the spectral-removal mechanism.

## The group Casimir must act on the diagonal function

A large matrix-label Casimir is not by itself a statement about the group-Casimir spectrum of \(|s_\lambda|^2\). The latter contains low representations as well. The following estimate keeps that distinction and controls the complete low part.

Let
\[
H_N(U)=|s_{\lambda_N}(U)|^2-1.
\]
It has zero Haar mean and a finite character expansion
\[
H_N=\sum_{\nu\ne0}m_{\nu,N}s_\nu,\qquad
m_{\nu,N}\ge0.
\tag{12}
\]
The multiplicity satisfies
\[
m_{\nu,N}\le\dim\nu,
\tag{13}
\]
because it is the multiplicity of \(\lambda_N\) in
\(\nu\otimes\lambda_N\), whose total dimension is
\((\dim\nu)(\dim\lambda_N)\).

Define the complete infinite Poisson tail
\[
T_{N,K}(Q)=\sum_{k>K_N^\star}w_k(Q).
\]
For every nontrivial character, the actual lower Green endpoint has the exact identity
\[
\begin{aligned}
J_{N,K}(s_\nu)
&=\frac1{c_\nu}\int w_{K_N^\star}(Q_N)
\Gamma_N(Q_N,s_\nu)dU\\
&=\int T_{N,K}(Q_N)s_\nu\,dU.
\end{aligned}
\tag{14}
\]
Here \(T_{N,K}'=w_{K_N^\star}\), and the Dirichlet identity supplies the factor \(c_\nu\) that cancels the inverse. All modes in \(Q_N\) remain.

The entire upper neutral tail changes the mean of \(T_{N,K}\) only by the already controlled negative error. Therefore
\[
h_{N,K}:=\int T_{N,K}(Q_N)dU
=\exp[-d_0N^2+o(N^2)].
\tag{15}
\]

Use the growing **true group-Casimir** cutoff
\[
\mathcal L_N=\frac{d_0N^2}{4\log(N+1)}.
\]
Let \(H_N^{\rm low}\) retain every nontrivial character in (12) with
\(c_\nu\le\mathcal L_N\), and set
\(H_N^{\rm high}=H_N-H_N^{\rm low}\).
Canonical SU partitions obey \(c_\nu\ge|\nu|\) and
\(\dim\nu\le N^{|\nu|}\). Equations (13)–(15) give
\[
\begin{aligned}
|J_{N,K}(H_N^{\rm low})|
&\le h_{N,K}
\sum_{\substack{\nu\ne0\\c_\nu\le\mathcal L_N}}
(\dim\nu)^2\\
&\le
\exp[-d_0N^2/2+o(N^2)].
\end{aligned}
\tag{16}
\]
The partition count contributes only \(o(N^2)\), and the bound includes every character below the cutoff.

The full test has
\[
J_{N,K}(H_N)
=G_N^\chi(\lambda_N,\lambda_N)-g_N
+\int T_{N,L}(Q_N)H_N\,dU,
\tag{17}
\]
where \(g_N=\int\chi_N\) has rate \(-d_0\).
The last term is at most twice the uniform complete upper-Poisson-tail bound, since \(\int|s_{\lambda_N}|^2=1\). It is exponentially smaller than (10). Hence
\[
\boxed{
\lim_NN^{-2}\log|J_{N,K}(H_N)|=0.}
\tag{18}
\]
Combining (16) and (18) finally proves
\[
\boxed{
\lim_NN^{-2}\log
|J_{N,K}(H_N^{\rm high})|=0.}
\tag{19}
\]
Thus the **complete complementary true spectrum** above order \(N^2/\log N\) has zero quadratic endpoint pressure on this actual source-supported diagonal component. The Casimir denominator has not made it negligible.

## Consequence for the proposed estimate

Equations (10) and (19) rule out a uniform argument that discards high-Casimir channels merely because of the Green inverse, the small neutral endpoint, or a low-spectrum estimate. They use the actual band and endpoint couplings, with no replacement by an arbitrary positive contraction. They also show why a large matrix-label Casimir and the group Casimir of the diagonal source cannot be conflated.

This does **not** prove a lower rate for the full physical \(J_{N,K}(a_N)\). The complete source is a signed sum of these components and all other diagonal and off-diagonal terms. Those coherent cancellations remain essential. No physical charge, SU column, high source mode, or old phase-overlap current is discarded from the required observable.

The named \(7/10\) estimate remains unproved. The spectral-removal strategy tested here is therefore stopped rather than extended into another representation. A successful continuation must estimate the coherent signed physical spectral coefficients together with the actual endpoint couplings; (19) shows that their entire growing-spectrum complement cannot be omitted. No improvement of the original \(733/1000\) ceiling is claimed by this record.
