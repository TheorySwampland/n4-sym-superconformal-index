# Radial control of the exact rank multiplier

Date: 2026-10-28. Status: elementary uniform estimate for the exact Macdonald rank factor. The complete signed pressure remains unresolved.

A slowly vanishing scalar regulator gives polynomial upper bounds for every exact rank multiplier, uniformly in partition degree and all complex phases. Below any fixed fraction of full partition length, the multiplier and its inverse both converge uniformly to one. These statements concern the multiplier itself; they do not estimate its product trace with the physical source.

The [unit entry](../ENTRY.md) was reread in full. This note uses the exact rank factor in [scalar-uniform-projection.md](scalar-uniform-projection.md), retains the original physical variables, and leaves [multirow-source-pressure.md](multirow-source-pressure.md) unchanged.

## Exact factor

Fix $0<t<1$, let $|p|\le t$ and $|x|=r<1$, and write $L=\ell(\lambda)\le N$. The exact nonzero rank multiplier is

\[
d_{N,\lambda}(p,x)
=\prod_{i=1}^{L}\prod_{j=1}^{\lambda_i}
\frac{1-p^{j-1}x^{N-i+1}}
     {1-p^jx^{N-i}}.
\tag{1}
\]

Every numerator and denominator in (1) is nonzero. In particular, its logarithm can be defined by summing the analytic logarithms $\log(1-z)=-\sum_{k\ge1}z^k/k$ of its factors. Denote that sum by $\mathfrak l_{N,\lambda}$, so $e^{\mathfrak l_{N,\lambda}}=d_{N,\lambda}$ and $\operatorname{Re}\mathfrak l_{N,\lambda}=\log|d_{N,\lambda}|$.

No bound below depends on the row sizes $\lambda_i$ or on $|\lambda|$.

## All-length upper bound

The elementary inequalities

\[
\log|1-z|\le |z|,
\qquad
-\log|1-z|\le\frac{|z|}{1-|z|}
\qquad (|z|<1)
\]

give, after extending each row sum to all $j\ge1$,

\[
\begin{aligned}
\log|d_{N,\lambda}|
&\le\sum_{i=1}^{L}r^{N-i}
\left(\frac r{1-t}+\frac{t}{(1-t)^2}\right)\\
&\le\frac{1-r^N}{1-r}
\left(\frac r{1-t}+\frac{t}{(1-t)^2}\right)\\
&\le\frac{1-r^N}{(1-r)(1-t)^2}.
\end{aligned}
\tag{2}
\]

For the denominator, the bound used in the first line is

\[
\sum_{j\ge1}\frac{t^jr^{N-i}}{1-t^jr^{N-i}}
\le r^{N-i}\sum_{j\ge1}\frac{t^j}{1-t^j}
\le r^{N-i}\frac{t}{(1-t)^2}.
\]

Thus (2) is uniform over every partition of length at most $N$, including arbitrary degree and complete repeated-row families.

Take the explicit scalar radius

\[
r_N=e^{-a_N},\qquad a_N=\frac1{\log(N+1)}.
\tag{3}
\]

Since $(1-e^{-a})^{-1}\le1+a^{-1}$ for $a>0$, (2) proves

\[
\boxed{
|d_{N,\lambda}(p,x)|
\le\exp\!\left(\frac{1+\log(N+1)}{(1-t)^2}\right)
=e^{1/(1-t)^2}(N+1)^{1/(1-t)^2}.}
\tag{4}
\]

The exact all-length rank cost is therefore $O_t(\log N)$ on this scalar circle. This is an upper bound, with no uniform all-length lower bound asserted.

## Uniform identity below full length

For $1\le L<N$, put $R=r^{N-L}<1$. The analytic-log estimate $|\log(1-z)|\le|z|/(1-|z|)$ gives

\[
\begin{aligned}
|\mathfrak l_{N,\lambda}|
&\le\frac{r+t}{(1-t)(1-R)}
\sum_{i=1}^{L}r^{N-i}\\
&\le\frac{1+t}{(1-t)(1-R)}L R.
\end{aligned}
\tag{5}
\]

The first line follows because each numerator and denominator argument has modulus at most $R$, and their absolute row sums are respectively at most $r^{N-i+1}/(1-t)$ and $tr^{N-i}/(1-t)$. If $R\le1/2$, (5) implies

\[
\boxed{
|\mathfrak l_{N,\lambda}|
\le C_t Lr^{N-L},\qquad C_t=\frac{2(1+t)}{1-t}.}
\tag{6}
\]

Fix $0<\rho<1$ and use (3). For all sufficiently large $N$, uniformly over $L\le\rho N$,

\[
|\mathfrak l_{N,\lambda}|
\le\eta_{N,\rho,t}
:=C_tN\exp\!\left(-\frac{(1-\rho)N}{\log(N+1)}\right)
\longrightarrow0.
\tag{7}
\]

This includes $L=0$, where the logarithm is zero. Consequently

\[
\boxed{
\sup_{\substack{|p|\le t,\ |x|=r_N\\\ell(\lambda)\le\rho N}}
\max\{|d_{N,\lambda}-1|,\ |d_{N,\lambda}^{-1}-1|\}
\le e^{\eta_{N,\rho,t}}-1\longrightarrow0.}
\tag{8}
\]

Both $|\log|d_{N,\lambda}||$ and $|\log|d_{N,\lambda}^{-1}||$ are bounded by (7). More generally, the same conclusion holds for any scalar sequence satisfying $N r_N^{(1-\rho)N}\to0$. Merely requiring $r_N\to1$ does not imply this additional estimate.

## Original coefficient use

For the full original SU index, any radii $r_N\to1$ may be used directly in the original four-variable Cauchy integral, provided a bound is established on those same physical tori. With $|u|=|v|=|p|=t$ and $q=xuv/p$, the strict chamber condition remains $|q|=r_Nt<1$.

At charge $a\in\mathbb Z^4$, the inverse-monomial modulus is

\[
r_N^{-a_1}t^{-(a_2+a_3+a_4)}
=\exp\!\left(a_Na_1+\log(1/t)(a_2+a_3+a_4)\right).
\tag{9}
\]

For $a/N^2$ in a fixed compact set, the scalar contribution in (9), divided by $N^2$, tends to zero whenever $a_N\to0$. Thus (3) has zero scalar Cauchy cost at the quadratic scale. For a complete Gaussian coefficient norm, its additional scalar square-completion cost is $a_N^2/(4\kappa)\to0$ at every fixed $\kappa>0$.

No comparison with pressure on the earlier circles $e^{-\tau/N^2}$ is needed for this direct use. Equation (4), however, supplies only the rank-factor part of a potential complete bound.

## Trace replacement limit

The existing complete absolute source estimate shows exactly what (8) permits. Write $a_\lambda=[P_\lambda]T_HP_\lambda$. Equation (22) of [multirow-determinant-pressure.md](multirow-determinant-pressure.md) gives

\[
\sum_{\ell(\lambda)\le L}|d_{N,\lambda}a_\lambda|
\le \mathfrak A_t^N N!\,e^{\mathcal C(t)L^2},
\qquad \mathcal C(t)=\log\mathcal F_t(1)>0,
\tag{10}
\]

uniformly at every strict scalar radius. Take $L=\lfloor\rho N\rfloor$ and (3). Factoring the replacement error as $(d-1)a=(1-d^{-1})da$ and using (8) proves

\[
\left|\sum_{\ell(\lambda)\le L}(d_{N,\lambda}-1)a_\lambda\right|
\le (e^{\eta_{N,\rho,t}}-1)
\mathfrak A_t^N N!\,e^{\mathcal C(t)\rho^2N^2}.
\tag{11}
\]

The multiplier-error bound is $\exp[-\Theta(N/\log N)]$, while the available complete source majorant is $\exp[\mathcal C(t)\rho^2N^2+o(N^2)]$. Their product still has quadratic upper cap $\mathcal C(t)\rho^2$. Restoring the original reference and SU prefactor adds only $o(N^2)$: the reference and singlet are bounded, and $|D_N(x)|^{-1}\le(1-r_N)^{-(N-1)}=\exp[O(N\log\log(N+1))]$.

Thus uniform $d_{N,\lambda}\to1$ does not justify replacing $d$ by one at zero quadratic error in the signed trace. At complex parameters the rank and source operators have different eigenbases, and (11) retains the same positive source cap. The estimate also does not identify the finite-rank trace with an unrestricted stable trace.

The original signed source, its macroscopic multirow contribution, and its cancellation remain to be estimated. No new complete-index pressure bound or entropy conclusion follows from this rank estimate alone.
