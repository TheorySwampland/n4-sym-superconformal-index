# Physical marked coefficient as a supergroup contour

Date: 2026-10-25. Batch 38. The exploration entry was reread in full. The complete physical Taylor coefficient at the Fredholm mark $z=1$ is exactly a normalized supergroup contour integral with ranks $(N+r|r)$ and the original source $f$, rather than its dual covariance. The underlying super-Schur orthogonality and supergroup expansion are established results; the application here identifies their coefficients with the integrable physical Gaussian derivatives from [batch 37](marked-gaussian-hook-coefficient-37.md), including all modes. This gives an exact signed operator target for the unresolved growth in $r$. Its circular absolute envelope has rate greater than $1.13r^2$ at the actual physical point, so that envelope cannot settle mark analyticity. No lower bound on the signed coefficient, and no physical zero-radius obstruction, is obtained.

## Established input

For power sums $p_k(X-Y)=\sum_i x_i^k-\sum_j y_j^k$, write $S_\lambda(X,Y)=s_\lambda[X-Y]$. Set

$$
\Delta_{a,b}(X,Y)=
\frac{\prod_{i\ne j}(1-x_i/x_j)\prod_{i\ne j}(1-y_i/y_j)}
{\prod_{i=1}^a\prod_{j=1}^b(1-x_i/y_j)(1-y_j/x_i)},
\tag{1}
$$

and integrate the two species on distinct concentric circles. With $d\omega(X)=\prod_i dx_i/(2\pi i x_i)$, the exact orthogonality is

$$
\frac1{a!b!}\oint \Delta_{a,b}(X,Y)
S_\lambda(X,Y)S_\mu(X^{-1},Y^{-1})\,d\omega(X)d\omega(Y)
=\begin{cases}
1,&\lambda=\mu,\quad\lambda_{a+1}\le b\le\lambda_a,\\
0,&\text{otherwise}.
\end{cases}
\tag{2}
$$

Equation (2) follows from [Atai–Hallnäs–Langmann, Theorem 3.1 and Corollary 3.3](https://arxiv.org/pdf/1802.02016) at Jack parameter $1$. Every nonzero norm then equals one. The same typical-hook projection is proved in [Berele, §3, Lemma 7, and §4](https://arxiv.org/html/2511.19361v2); replacing his odd variables by their negatives gives the convention in (1). For a typical partition, the super-Schur factorization cancels every cross factor in (1), leaving two ordinary Schur orthogonality integrals. The vanishing of the atypical part is essential.

The contour integral below is the $Z^+$ proposed in [Budzik, equations (5)–(7)](https://arxiv.org/html/2509.20451v1). Berele proves the corresponding finite-alphabet invariant-theory statement. Neither the integral nor the typical-hook orthogonality is claimed as new here. Its normalization is not that of a positive Haar probability measure: when both ranks are positive, the integral of the constant function is zero.

## Complete-source identity

Retain the exact physical sequence $f_m(s)$, the Gaussian cycle, and the definition

$$
a_{N,r}(s)=\mathbb E\left[w(\xi)[u^r]
\det\bigl(I-(1-u)\mathcal K_N(\xi;s)\bigr)\right]
\tag{3}
$$

from [batch 37](marked-gaussian-hook-coefficient-37.md). Thus $u=1-z$, $a_{N,0}=R_N=I_N/I_\infty$, and each expectation in (3) is absolutely convergent. Put $C(f)=\prod_{m\ge1}(1-f_m)$.

For nonnegative integers $a,b$, define

$$
\begin{aligned}
Z^+_{a|b}[f]
={}&\frac1{a!b!}\oint\Delta_{a,b}(X,Y)\,
\exp\left[\sum_{m\ge1}\frac{f_m}{m}
P_m(X,Y)P_{-m}(X,Y)\right]\,d\omega(X)d\omega(Y),\\
P_m(X,Y)={}&\sum_{i=1}^a x_i^m-\sum_{j=1}^b y_j^m.
\end{aligned}
\tag{4}
$$

If $f_m=O(\sigma^m)$ for some $\sigma<1$, choose $|X|=1$ and $|Y|=\rho$ with $\sigma<\rho<1$. The complete exponent converges uniformly on this compact contour, and the cross denominator is nonzero. Thus (4) is an absolutely convergent finite-dimensional contour integral. It is holomorphic in the weighted source norm $\sum_m\rho^{-m}|f_m|/m$. At the physical source one may use any $|p|<\rho<1$, uniformly on the complete activity segment.

The exact physical identification is

$$
\boxed{a_{N,r}(f)=C(f)Z^+_{r|N+r}[f]
=C(f)Z^+_{N+r|r}[f].}
\tag{5}
$$

The equality of the two orientations follows either by exchanging the species or by transposing the partition in the character formula. Here the supergroup source is $f_m$, not $-f_m/(1-f_m)$.

To prove (5), first expand the exponential in (4) in cycle types:

$$
\exp\left[\sum_m\frac{f_m}{m}P_mP_{-m}\right]
=\sum_\mu\frac{f_\mu}{z_\mu}P_\mu P_{-\mu}.
\tag{6}
$$

This series converges absolutely and uniformly on the separated circles, since $|P_mP_{-m}|$ is bounded by $(a+b)^2\rho^{-m}$. The Frobenius formula gives $P_\mu=\sum_\lambda\chi^\lambda(\mu)S_\lambda$. Inserting (2) with $a=r,b=N+r$ leaves exactly the partitions with

$$
\lambda_{r+1}\le N+r\le\lambda_r,
$$

or equivalently $r_N(\lambda)=r$. Therefore

$$
Z^+_{r|N+r}[f]
=\sum_{r_N(\lambda)=r}\sum_{\mu\vdash|\lambda|}
\frac{\chi^\lambda(\mu)^2}{z_\mu}f_\mu.
\tag{7}
$$

The fixed-hook bound in batch 37 proves absolute convergence after this rearrangement. Its exact Gaussian contraction formula then proves (5). This argument permits complex winding data and infinitely many physical modes; it does not replace them with a finite alphabet.

In particular, define the cumulative hook trace

$$
\mathcal H_{a,b}[f]
=\sum_{\lambda_{a+1}\le b}\sum_{\mu\vdash|\lambda|}
\frac{\chi^\lambda(\mu)^2}{z_\mu}f_\mu.
$$

At fixed $a,b$, this is absolutely convergent under the same geometric source condition. Equation (5) is equivalently the exact rank-shift difference

$$
\boxed{
\frac{a_{N,r}(f)}{C(f)}
=\mathcal H_{r,N+r}[f]-\mathcal H_{r-1,N+r-1}[f]
\quad(r\ge1).
}
\tag{8}
$$

Thus the relevant rank shift adds one particle and one hole while keeping their difference $N$ fixed. The cumulative trace is the hook invariant quantity; a single contour (4) computes its typical increment.

## Finite activity jet and pure-vector value

The pure-vector subtraction used for the original Fredholm sectors applies to the activity in (3). Indeed,

$$
\gamma_m(s)=-p^m+\delta_m(s),\qquad
\delta_m(s)=\frac{(1-p^m)s^mh_m}{1-s^mh_m}=O(s^m).
\tag{9}
$$

The central-degree argument of [batch 35](global-fredholm-pure-vector-subtraction-35.md) therefore gives $G_N^{(m)}(s)=O(s^{mN})$. Introduce $G_N^{(0)}=1$. For a Taylor truncation $T_d$ in activity and every fixed $d$, the change of marking variable $z=1-u$ gives the **finite** identity

$$
\boxed{
T_d a_{N,r}(s)
=(-1)^r\sum_{m=r}^{\lfloor d/N\rfloor}
\binom mr\,T_dG_N^{(m)}(s).
}
\tag{10}
$$

For $r=0$ the sum includes $m=0$. For $r>d/N$ it is empty. One proves (10) first in the small-source domain, where all operations converge, and then continues each of its finitely many activity coefficients in the strict nome. Equivalently, it is the coefficientwise change of variable in a locally finite formal sector expansion. The complete-source holomorphy of every fixed coefficient, established by (7), makes this an identity of the stated activity jets.

In particular,

$$
\boxed{a_{N,r}(s)=O(s^{rN})\ (r\ge1),\qquad
a_{N,r}(0)=\delta_{r0}\quad(N\ge1).}
\tag{11}
$$

The pure-vector Taylor jet at $z=1$ is therefore exactly the constant one. This assertion concerns the averaged derivatives. It does not assert existence of the Gaussian expectation at every other mark on that baseline. Equation (10) is useful with finite physical-degree resummation, but it does not justify the untruncated infinite binomial transform at $s=1$.

## Physical circular envelope

The new representation retains signed cancellation, but its immediate positive envelope has a strict obstruction at the actual complex point. Fix $N$ and let $r\to\infty$. Write $a=r$, $b=N+r$, $x_i=u_i$ and $y_j=\rho v_j$, with $U\in U(a)$, $V\in U(b)$ and $|p|<\rho<1$. Rewriting the cross denominator in (1) gives

$$
\begin{aligned}
Z^+_{a|b}[f]
={}&(-1)^{ab}\rho^{ab}
\int_{U(a)\times U(b)}
\det(U)^{-b}\det(V)^a
\prod_{i,j}(1-\rho v_j/u_i)^{-2}\\
&\quad\times\exp\left[\sum_{m\ge1}\frac{f_m}{m}
\left(|U_m|^2+|V_m|^2
-\rho^m V_m\overline{U_m}-\rho^{-m}U_m\overline{V_m}\right)\right]dU\,dV.
\end{aligned}
\tag{12}
$$

Let $\mathcal A_{N,r}(\rho)$ be $|C(f)|\rho^{ab}$ times the integral of the absolute value of the remaining integrand in (12). It is an upper envelope for $|a_{N,r}|$. Define normalized limiting moments $u_m,v_m$ for the two eigenvalue densities. Since $a/r,b/r\to1$, the Haar-volume argument in [the joint-variation note](global-gaussian-variation-obstruction-37.md) gives the trial pressure

$$
\log\rho+\sum_{m\ge1}\frac1m
\operatorname{Re}\left[
(f_m-1)(|u_m|^2+|v_m|^2)
(2-f_m)\rho^m v_m\overline{u_m}
-f_m\rho^{-m}u_m\overline{v_m}
\right].
\tag{13}
$$

The complete interaction is continuous on the circle-pair measure space because $f_m=O(|p|^m)$ and $|p|/\rho<1$. Thus no finite-mode approximation is needed. Use the strictly positive densities

$$
d\mu_\pm(e^{i\theta})=\frac{1\pm(4/5)\cos\theta}{2\pi}\,d\theta.
$$

Their first moments are $u_1=2/5,v_1=-2/5$ and their higher positive moments vanish. Equation (13) then proves

$$
\liminf_{r\to\infty}\frac1{r^2}\log\mathcal A_{N,r}(\rho)
\ge\log\rho+\frac4{25}
\left[(2+\rho+\rho^{-1})\operatorname{Re}f_1-2-2\rho\right].
\tag{14}
$$

At the exact batch-35 endpoint, $|p|=e^{-13/170}$ and the existing first-mode certificate gives $\operatorname{Re}f_1>2.8857$. For every admissible $\rho<1$, use $\log\rho>\log|p|$, $2+\rho+\rho^{-1}\ge4$ and $-2-2\rho\ge-4$. Hence

$$
\boxed{
\liminf_{r\to\infty}r^{-2}\log\mathcal A_{N,r}(\rho)
> -\frac{13}{170}+\frac{16}{25}(2.8857-1)
=\frac{600513}{531250}>1.13.
}
\tag{15}
$$

This holds for every fixed $N\ge1$ and every fixed circular ratio $|p|<\rho<1$. It rules out summing this particular absolute contour envelope on any nonzero mark disk. It says nothing by itself about the radius of $\sum_r a_{N,r}u^r$: the determinant charges and the complex source phases in (12) can cancel at the same quadratic scale. It also does not exclude other contour geometries.

## Recent resummation scope

A targeted primary-source read of [Budzik–Sharma, arXiv:2610.18987v1](https://arxiv.org/html/2610.18987v1) did not supply the missing estimate. Appendix A.1 uses a formal Hubbard–Stratonovich integral in (A.3). Appendix A.2 obtains scaffold-node resummations from rank-zero Murthy identities and a Gaussian Schur complement, equations (A.12)–(A.20); its large-rank sector suppression is explicitly formal. The order of onset in (9.12) is tested through low-degree expansions. Section 10 identifies the Hagedorn pole through the resulting product identity. These statements provide no bound uniform in the growing sector rank or in a complex mark near $z=1$.

## Remaining target

The physical mark-order problem can now be stated entirely as growth of the signed supergroup increment (5), with the exact all-mode source and a finite-dimensional contour at each $r$. The established supergroup literature supplies the algebraic projector and finite-alphabet interpretation; equations (5), (7), and (10) provide its physical Gaussian and activity-jet connection. The new positive-envelope calculation shows that a useful order estimate must preserve cancellation inside (12). Neither a positive physical mark radius nor a physical zero-radius theorem has been proved, and the original coefficient-window entropy proposition remains unresolved.
