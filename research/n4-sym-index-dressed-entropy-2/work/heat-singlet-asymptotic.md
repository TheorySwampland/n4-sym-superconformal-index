# Finite gauge representation content of the filtered norm

Date: 2026-10-28. Status: analytic estimate of the complete heat-filtered norm; no positive dressed singlet lower rate has been obtained. The physical source, four charges, SU subtraction, and all integer ranks are retained. No numerical calculation or independent review was performed.

## Result

At any fixed positive heat strength, the complete localized replica norm can be reduced, with any prescribed negative \(N^2\)-scale error, to a finite list of gauge representations whose tensor degree is bounded independently of \(N\). The number of retained representations is independent of rank. Their contributions are the full four-charge norms of exact Wilson-character insertions, each multiplied by an explicit heat weight.

More precisely, the representations are labeled, at sufficiently large rank, by pairs of fixed partitions \((\mu,\nu)\) of the same integer \(k\). Their Casimir is

\[
C_2^{(N)}(\mu,\nu)
=Nk+\frac{\varkappa(\mu)+\varkappa(\nu)}2,
\qquad
\varkappa(\mu)=\sum_i\mu_i(\mu_i+1-2i).
\tag{1}
\]

Thus their heat penalty is \(\exp[-TkN^2+O_{T,k}(N)]\). The singlet is \(k=0\). This makes the upper limiting heat pressure a finite maximum of affine functions with slopes \(-k/2\) on every compact interval of positive heat strengths. Its zero-slope branch is the actual singlet pressure.

The reduction controls the non-singlet part of the filtered norm. Evaluating its remaining \(k=0\) contribution still requires the signed index asymptotic. In particular, the finite list by itself does not prove a lower rate for the original coefficients.

## Exact representation sector

Use the notation of [singlet-compression.md](singlet-compression.md). For the original unintegrated coefficient,

\[
A_{N,a}(U)=\sum_\lambda m_{N,a,\lambda}\chi_\lambda(U),
\qquad
q_{N,\lambda}(\kappa,\alpha)
=\sum_a|m_{N,a,\lambda}|^2
e^{-2\kappa|a-N^2\alpha|_2^2/N^2}.
\tag{2}
\]

Every appearing highest weight is center neutral. Write it as a decreasing integer vector \(\lambda_1,\ldots,\lambda_N\) of total sum zero, and define its positive weight

\[
k(\lambda)=\sum_{\lambda_i>0}\lambda_i
=-\sum_{\lambda_i<0}\lambda_i.
\tag{3}
\]

This is a nonnegative integer. It is zero exactly for the singlet.

There is a useful strengthening of the isolated nonzero Casimir gap:

\[
\boxed{C_2(\lambda)\ge\frac N2 k(\lambda).}
\tag{4}
\]

To prove it, let the positive and negative parts have respectively \(p\) and \(q\) entries. The positive entries and the first \(p\) Weyl-vector entries are both decreasing. The elementary rearrangement inequality gives

\[
\sum_{i=1}^{p}\lambda_i\rho_i
\ge\frac{k}{p}\sum_{i=1}^{p}\rho_i
=\frac{k(N-p)}2.
\]

Apply the same argument to the absolute values of the negative entries, read in reverse order. Their contribution to \((\lambda,\rho)\) is at least \(k(N-q)/2\). Since \(p+q\le N\),

\[
(\lambda,\rho)\ge k\left(N-\frac{p+q}{2}\right)\ge Nk/2.
\]

Adding \(|\lambda|^2/2\ge0\) proves (4). The sharper gap \(C_2\ge N\) for all \(k\ge1\), proved in the preceding note, remains available.

## Uniform removal of large gauge weight

Fix a compact charge set \(\mathcal K\), a Gaussian floor \(\kappa_0>0\), and a heat floor \(T_0>0\). The full-source coefficient estimate supplies a finite constant

\[
B=2C_b+2\sup_{\alpha\in\mathcal K}\beta\cdot\alpha
+\frac{|\beta|^2}{2\kappa_0},
\qquad \beta=b(2,2,2,3),\quad b>0,
\tag{5}
\]

such that the complete diagonal norm obeys

\[
Q_{N,\kappa}(\alpha)
\le P_N e^{BN^2},
\qquad
P_N=\left(1+\sqrt{\frac{\pi N^2}{2\kappa_0}}\right)^4.
\tag{6}
\]

The exact \(C_b\), with all Adams modes retained, is given in (11) of [the compression note](singlet-compression.md). If convenient, increase \(B\) to a positive number.

For an integer \(K\ge0\), retain only \(k(\lambda)\le K\) in the positive heat expansion:

\[
Z^{\mathrm{heat},\le K}_{N,\kappa,T}(\alpha)
=\sum_{k(\lambda)\le K}
e^{-TN C_2(\lambda)}q_{N,\lambda}.
\tag{7}
\]

Equations (4) and (6) give the explicit error

\[
\boxed{
0\le Z^{\mathrm{heat}}_{N,\kappa,T}
-Z^{\mathrm{heat},\le K}_{N,\kappa,T}
\le P_N\exp\left[
N^2\left(B-\frac{T(K+1)}2\right)\right].}
\tag{8}
\]

Therefore, for any desired \(A>0\), it is enough to choose the fixed integer \(K\) so that

\[
\frac{T_0(K+1)}2\ge B+A.
\tag{9}
\]

The resulting omitted norm is at most \(P_Ne^{-AN^2}\), uniformly on \(\alpha\in\mathcal K\), \(\kappa\ge\kappa_0\), and \(T\ge T_0\). No gauge-character dimension or growing count of sectors appears in this estimate.

## Explicit retained insertion

For \(N\ge2K\), every retained highest weight is uniquely determined by two partitions \(\mu,\nu\vdash k\), \(0\le k\le K\):

\[
\lambda^{(N)}(\mu,\nu)
=(\mu_1,\ldots,\mu_{\ell(\mu)},0,\ldots,0,
 -\nu_{\ell(\nu)},\ldots,-\nu_1).
\tag{10}
\]

There are exactly \(\sum_{k=0}^{K}p(k)^2\) such labels in this stable rank range. Substitution of (10) into \(C_2=|\lambda|^2/2+(\lambda,\rho)\) proves (1) directly. The elementary bound

\[
|\varkappa(\mu)|\le k(k-1)
\tag{11}
\]

follows by comparing a partition and its transpose with the one-row partition.

Define the completed physical inserted index

\[
\mathcal I_{N;\mu,\nu}(X)
=\int_{SU(N)}
\overline{\chi_{\lambda^{(N)}(\mu,\nu)}(U)}
\mathcal A_N(U;X)\,dU.
\tag{12}
\]

Its coefficient at \(X^a\) is exactly \(m_{N,a,\lambda^{(N)}(\mu,\nu)}\). Thus the corresponding term in (7) is the four-charge Gaussian norm of (12), with its full signed Haar integral and source completed before taking the square.

The character insertion is completely explicit. For eigenvalues \(z_i\), Weyl's character formula gives

\[
\chi_{\lambda^{(N)}(\mu,\nu)}(z)
=\frac{\det(z_i^{\lambda_j^{(N)}+N-j})_{i,j=1}^N}
{\det(z_i^{N-j})_{i,j=1}^N}.
\tag{13}
\]

The apparent collision singularities are removable. For \(k=0\), this is the original index. For \(k=1\), the only character is the adjoint,

\[
\chi_{(1),(1)}(U)=|\operatorname{Tr}U|^2-1,
\qquad C_2=N.
\tag{14}
\]

Equation (12) is an auxiliary inserted observable; it does not modify the definition of the original index. The finite heat assembly keeps the singlet and all required inserted terms with their exact heat weights. A large inserted norm is not yet a singlet lower bound.

## Discrete heat-pressure slope

Fix \(\kappa,\alpha\), and collect the finitely many representation labels of positive weight \(k\) into

\[
Q^{(k)}_N
=\sum_{\mu,\nu\vdash k}
q_{N,\lambda^{(N)}(\mu,\nu)}.
\tag{15}
\]

For each fixed \(k\), define the raw rates

\[
\sigma_k^+=\limsup_N\frac1{2N^2}\log Q_N^{(k)},
\qquad
\sigma_k^-=\liminf_N\frac1{2N^2}\log Q_N^{(k)},
\tag{16}
\]

using \(\log0=-\infty\). The \(k=0\) sector is precisely the original singlet norm. Its added-one rates are \(\max\{0,\sigma_0^\pm\}\).

Let

\[
h^+(T)=\limsup_{N\to\infty}
\frac1{2N^2}\log(1+Z^{\mathrm{heat}}_{N,\kappa,T}),
\qquad
h^-(T)=\liminf_{N\to\infty}
\frac1{2N^2}\log(1+Z^{\mathrm{heat}}_{N,\kappa,T}).
\]

On any compact interval \([T_0,T_1]\subset(0,\infty)\), choose \(K\) by (9), with any \(A>0\). Equations (1), (8), and (11) imply

\[
\boxed{
h^+(T)=\max\left\{0,
\max_{0\le k\le K}\left(\sigma_k^+-\frac{Tk}{2}\right)
\right\}.}
\tag{17}
\]

Indeed, each fixed-sector heat weight is \(e^{-TkN^2+O_{T_1,K}(N)}\), and a finite positive sum has upper exponential rate equal to the maximum of the upper rates of its terms. The omitted sector is exponentially small absolutely, so it cannot change the added-one rate.

For the lower rate, the unconditional statement is

\[
h^-(T)\ge\max\left\{0,
\max_{0\le k\le K}\left(\sigma_k^--\frac{Tk}{2}\right)
\right\}.
\tag{18}
\]

Equality in (18) need not follow when different sectors alternate between large and small values on rank subsequences. If the finitely many rates in (16) coincide pairwise, then the full heat pressure exists and is given by (17) with their common values. Thus the upper heat pressure is a finite piecewise-affine function on each positive compact heat interval, with slopes among \(0,-1/2,-1,\ldots,-K/2\). The all-rank lower pressure requires the explicitly stated additional care.

This identifies a concrete diagnostic: a positive heat branch with slope \(-k/2\), \(k\ge1\), can be carried entirely by a non-singlet inserted norm. Only the \(k=0\) branch, or the two-time lower certificate in the compression note with its stated upper comparison, establishes a singlet lower rate.

## Full-source upper estimate

The retained character norms admit an explicit bound using the actual scalar reference. This gives a leakage estimate whose leading cost is independent of the scalar charge center.

Fix \(0<t<1\), write \(\ell=-\log t\), and take the legal scalar regulator

\[
|x|=e^{-\tau/N^2},\qquad |u|=|v|=|p|=t,
\qquad |q|=e^{-\tau/N^2}t.
\]

The complete source estimate of [signed-remainder.md](signed-remainder.md) gives

\[
\sum_{m\ge1}\frac{|g_m|}{m}\le B_t,
\qquad
B_t=-\frac{12\log(1-t)}{(1-t)^2},
\]

and the Haar integral of the scalar-reference modulus is \(\exp[O_\tau(N\log N)]\). A fixed \((\mu,\nu)\vdash(k,k)\) representation is contained in \(V^{\otimes k}\otimes(V^*)^{\otimes k}\), so

\[
|\chi_{\mu,\nu}^{(N)}(U)|\le\dim\chi_{\mu,\nu}^{(N)}\le N^{2k}.
\]

Consequently the completed signed insertion (12), uniformly in all four physical phases, obeys

\[
|\mathcal I_{N;\mu,\nu}|
\le N^{2k}\exp[N^2B_t+O_\tau(N\log N)].
\tag{19}
\]

This is an upper estimate only. It retains the source inside its signed integral before the final comparison and includes the original SU subtraction.

Cauchy's inequality followed by completion of the four-dimensional Gaussian square, with logarithmic radii \((\tau/N^2,\ell,\ell,\ell)\), proves

\[
\boxed{
\sigma_k^+\le U_{\kappa,t}(\alpha)
:=B_t+\ell(\alpha_2+\alpha_3+\alpha_4)
+\frac{3\ell^2}{4\kappa}
\quad\text{for every fixed }k.}
\tag{20}
\]

All physical charge tails are included. The scalar inverse-radius cost is subquadratic for each fixed scalar center, which explains the absence of \(\alpha_1\) from (20).

Combining (20) with the finite-sector truncation, and choosing the latter's negative error rate arbitrarily large, yields the actual non-singlet leakage estimate

\[
\boxed{
\limsup_N\frac1{2N^2}
\log\left(Z^{\mathrm{heat}}_{N,\kappa,T}-Z_{N,\kappa}\right)
\le U_{\kappa,t}(\alpha)-\frac T2.}
\tag{21}
\]

As usual, \(\log0=-\infty\). Thus any fixed \(T>2U_{\kappa,t}(\alpha)\), with \(T>0\), makes the leakage exponentially small. The same conclusion holds uniformly on compact centers and \(\kappa\ge\kappa_0\) after taking the supremum of the displayed right-hand cost. The heat norm itself has upper added-one rate at most \(\max\{0,U_{\kappa,t}(\alpha)\}\). One may optimize over \(t\), but no numerical optimization or sharper benchmark claim is made here.

The bound (20) is a complete-source modulus estimate for a bounded insertion family. It supplies no positive lower rate. Replacing its source cost by a sharper valid full-torus bound is allowed; replacing it by a selected saddle action is not justified by this argument.

## What has been bounded

The complete non-singlet remainder after retaining finitely many bounded gauge tensor degrees has an explicit arbitrarily negative quadratic rate, as in (8)–(9). The surviving positive heat norm is an exact finite sum of completed inserted-index norms up to that error. This is a finite-character assembly of the physical heat target, not a replacement by the unfiltered diagonal replica trace.

The remaining rates \(\sigma_k^\pm\), including \(\sigma_0^\pm\), have not been evaluated at the dressed benchmark. The positive Hall–Littlewood domain in [extensive-trace.md](extensive-trace.md) does not determine them after full physical charge extraction. The original activities still contain signed coefficients. Likewise, the low-mode source and retained tail in [signed-remainder.md](signed-remainder.md) can be inserted into (12), but their complete signed assembly must be estimated before a lower norm value can be claimed.

The companion [finite symmetric-group assembly](character-singlet-lower.md) records a different concrete organization of the singlet itself through the forbidden ordinary-Schur diagram tail. Its stable-gas subtraction and low symmetric-degree estimates can be used at their stated scope. Neither that reduction nor the finite heat sector count substitutes for a noncancellation proof of the retained macroscopic sum.
