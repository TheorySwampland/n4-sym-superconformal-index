# Failure of the retained radial positive comparison

Date: 2026-10-28. Status: exact evaluation of a proposed positive comparison's pressure floor. No positive signed pressure or obstruction to confinement of the original index is proved.

Retaining both the scalar $q$-multinomial at $r_N<1$ and the positive Macdonald coefficients $F_\lambda(t,r_N)$ does not make the preceding Schur-majorant method subquadratic. At the legal slow regulator $r_N=e^{-1/\log N}$, its complete positive comparison has lower pressure at least $319/343$ at $t=2/9$, and at least $65/54$ at $t=1/4$. These exceed the respective gravitational allowances by a large margin.

The failure occurs after the physical signed alphabet has been replaced by its positive Schur majorant. The exact original product trace may be much smaller. The established [multirow bound](multirow-determinant-pressure.md) remains unchanged.

## Retained radial comparison

The [entry](../ENTRY.md) was reread in full. Retain the notation

\[
F_\lambda(X;p,x)=J_\lambda[X/(1-x);p,x],
\qquad
V=(1-p)(1-x)\frac{u+v-uv-q}{1-q},
\qquad q=xuv/p,
\tag{1}
\]

and the hook factors $c_\lambda,c'_\lambda$, rank multiplier $d_{N,\lambda}$, and scalar polynomial

\[
\mathscr Q_{N,\lambda}(r)=
\frac{(r;r)_N}
{(r;r)_{N-\ell(\lambda)}
\prod_j(r;r)_{m_j(\lambda)}}.
\tag{2}
\]

All these are the exact objects used in the preceding note. On the physical radii

\[
|x|=r<1,\qquad |u|=|v|=|p|=t<1,\qquad |q|=rt,
\tag{3}
\]

Macdonald positivity permits the tighter coefficient comparison
$|[s_\mu]F_\lambda(p,x)|\le[s_\mu]F_\lambda(t,r)$.

Keep $r$ also in the absolute numerator-letter radii of $V$. Let $\mathcal A_{r,t}$ and $\mathcal D_{r,t}$ be the positive alphabets majorizing its positive and negative letters. With $R=r^m,T=t^m$, their power sums are

\[
a_m=\frac{(2+R^2)T+4RT^2+T^3}{1-RT},
\qquad
d_m=\frac{3RT+(3+R^2)T^2+RT^3}{1-RT}.
\tag{4}
\]

For example, the exact $r$-weights of the positive numerator letters
$u,v,puv,pq,xuv,xq,pxu,pxv$
sum to $(2+r^2)t+4rt^2+t^3$. The denominator gives every $q$-descendant.

The Schur-positive superalphabet is

\[
\mathscr B_{r,t}=\mathcal A_{r,t}+\omega\mathcal D_{r,t},
\qquad
\beta_m=p_m[\mathscr B_{r,t}]
=a_m+(-1)^{m-1}d_m.
\]

Direct simplification gives

\[
\boxed{
\beta_m=
\begin{cases}
\displaystyle
\frac{(1+R)T(1+T)(2+R+T)}{1-RT},
&m\ \text{odd},\\[6pt]
\displaystyle
\frac{(1-R)(1-T)T(2-R-T)}{1-RT},
&m\ \text{even}.
\end{cases}}
\tag{5}
\]

In particular every $\beta_m$ is nonnegative. This includes all modes; the even modes are not discarded.

The precise positive comparison considered here is

\[
\boxed{
E_N(r,t)=
\sum_{\ell(\lambda)\le N}
\mathscr Q_{N,\lambda}(r)
\left\langle F_\lambda(t,r),
T_{\mathscr B_{r,t}}F_\lambda(t,r)
\right\rangle_{\rm H}.}
\tag{6}
\]

Every summand is nonnegative. The scalar hook cancellation and Schur-majorant argument in the preceding note bound the absolute physical shape sum by (6) times a factor $\exp[O_t(N)]$. Thus (6) retains exactly the two radial improvements proposed for that method.

The preceding common row kernel proves that (6) converges absolutely at each finite rank: the alphabets in (4) are bounded by their $r=1$ versions, $F_\lambda(t,r)$ is coefficientwise bounded by $F_\lambda(t,1)$ in the Schur basis, and $\mathscr Q_{N,\lambda}(r)\le N!$. This justification does not infer convergence from separate operator eigenvalues.

## Exact positive Macdonald recovery

At the positive Macdonald parameters $(p,x)=(t,r)$ define

\[
\mathcal H_m^+
=\frac{\beta_m}{(1-t^m)(1-r^m)}\ge0,
\qquad
g_m^+=\frac{\beta_m}{(1-t^m)^2},
\]
\[
f_m^+=\frac{r^m-t^m}{1-t^m}+g_m^+.
\tag{7}
\]

The complete source identity from the preceding note gives

\[
T_N^+(r,t)
=\sum_{\ell(\lambda)\le N}
\frac{d_{N,\lambda}(t,r)}
{c_\lambda(t,r)c'_\lambda(t,r)}
\left\langle F_\lambda(t,r),
T_{\mathscr B_{r,t}}F_\lambda(t,r)
\right\rangle_{\rm H}.
\tag{8}
\]

It is the actual Macdonald product trace for the artificial positive source $\mathcal H^+$. The associated exact SU integral is

\[
I_N^+(r,t)=
\int_{U(N)}
\exp\left(\sum_{m\ge1}\frac{f_m^+}{m}
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)\right)dU,
\]
\[
\boxed{
D_N(r)I_N^+(r,t)
=R_N(t,r)e^{-G^+}T_N^+(r,t),
\qquad
G^+=\sum_{m\ge1}\frac{g_m^+}{m}.}
\tag{9}
\]

The singlet subtraction is present in both lines. Normal convergence follows from the same row kernel; the source identity follows first in its graded expansion and then by analytic continuation. The integral in (9) is introduced only to evaluate the positive comparison. It is generally not the original physical index at any fugacity tuple.

Let $L_t=(t;t)_\infty$. After canceling the pure-$r$ factors exactly,

\[
\frac{d_{N,\lambda}(t,r)}
{c_\lambda(t,r)c'_\lambda(t,r)}
=\mathscr Q_{N,\lambda}(r)\,W_{N,\lambda}(r,t).
\]

In $W_{N,\lambda}$, there is one numerator family and three denominator families with positive powers of $t$. Each family is a rowwise finite segment of an infinite product bounded below by $L_t$. Since every factor is positive and at most one,

\[
L_t^N\le W_{N,\lambda}(r,t)\le L_t^{-3N}.
\]

Termwise positivity then gives the two-sided comparison

\[
\boxed{
L_t^N E_N(r,t)\le T_N^+(r,t)
\le L_t^{-3N}E_N(r,t).}
\tag{10}
\]

Thus the retained $q$-multinomial does not distinguish (6) from this positive gauge integral on the quadratic logarithmic scale.

## Complete pressure floor

Take any $r_N\uparrow1$ with

\[
\log\frac1{1-r_N}=o(N),
\tag{11}
\]

including $r_N=e^{-1/\log N}$. The source $G^+$ is bounded uniformly in $r_N$, because (5) decays geometrically in $m$. Also $R_N(t,r_N)$ is bounded above and below by fixed constants, and

\[
0\le-\log D_N(r_N)
\le N\log\frac1{1-r_N}=o(N^2).
\tag{12}
\]

Equations (9)–(12) imply that $E_N$ and $I_N^+$ have the same upper and lower quadratic pressure.

Here is a direct lower bound for the complete integral, requiring no asymptotic saddle theorem. Use Weyl integration and Jensen's inequality under independent eigenangles with density $1+\cos\theta$ relative to $d\theta/(2\pi)$. This density has Fourier moments $\mu_1=1/2$ and $\mu_m=0$ for $m\ge2$. Therefore

\[
\mathbb E\log|\Delta|^2=-\frac{N(N-1)}4,
\qquad
\mathbb E|\operatorname{Tr}U^m|^2
=N+\frac{N(N-1)}4\mathbf1_{m=1}.
\]

The entropy of the density costs at most $N\log2$, and Weyl normalization costs $\log N!$. Keeping the complete source and its SU subtraction gives

\[
\boxed{
\log I_N^+
\ge
\frac{N(N-1)}4(f_1^+-1)
+(N-1)\sum_{m\ge1}\frac{f_m^+}{m}
-N\log2-\log N!.}
\tag{13}
\]

The full diagonal source sum is $O_t(1+\log(1/(1-r_N)))$ and hence contributes only $o(N^2)$ under (11). For sufficiently large $N$, $r_N>t$ and all $f_m^+\ge0$, so this term could also be dropped as favorable. Its explicit presence in (13) records the complete singlet normalization.

By (5)–(7),

\[
f_1^+(r,t)-1
\longrightarrow
\frac{2(3t+4t^2+t^3)}{(1-t)^3}.
\]

Combining this with (10)–(13) proves

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}\log E_N(r_N,t)
\ge
\frac{3t+4t^2+t^3}{2(1-t)^3}>0.}
\tag{14}
\]

In particular,

\[
\boxed{
\liminf_N N^{-2}\log E_N(r_N,2/9)
\ge\frac{319}{343},
\qquad
\liminf_N N^{-2}\log E_N(r_N,1/4)
\ge\frac{65}{54}.}
\tag{15}
\]

These bounds hold through all sufficiently large ranks, and hence through every infinite rank subsequence.

## Exact scope of the blocker

The divergence of the effective first activity
$\mathcal H_1^+=\beta_1/((1-t)(1-r))$
is not merely a missing convergence argument. Equations (8)–(15) evaluate its completed positive comparison and show that its quadratic growth survives the full degree sum, the finite-rank multipliers, and the scalar normalization.

This excludes a subquadratic certificate obtained by retaining $F_\lambda(t,r_N)$ and $\mathscr Q_{N,\lambda}(r_N)$ while keeping the same positive Schur alphabet replacement. It also excludes this comparison from meeting the small fixed gravitational allowances at $2/9$ and $1/4$. Slowing the approach $r_N\uparrow1$ within (11), or selecting divisible ranks, does not remove its pressure floor.

The lower bounds are only for $E_N$ and its artificial positive recovery $I_N^+$. They are not lower bounds for the original signed index, its physical torus supremum, or its four-charge coefficients. A refinement retaining correlations erased by the alphabet replacement remains open. The existing physical multirow upper bounds and their precisely specified complementary traces are unchanged.
