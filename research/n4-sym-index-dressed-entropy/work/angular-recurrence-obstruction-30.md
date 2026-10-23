# Exact angular recurrence obstruction

Date: 2026-10-23. The exact index has fixed-electric-charge rows whose minimal angular recurrence order is at least their scalar charge. At scalar charge proportional to $N^2$, an eventual homogeneous recurrence therefore cannot have range $o(N^2)$. This obstructs one proposed route to signed dressing monotonicity using recurrences supported inside shrinking coefficient windows. It does not disprove entropy monotonicity or the comparison in the specified question.

The [entry](../ENTRY.md) and [authoritative input](../input/81-n4-sym-index-dressed-entropy.md) were read in full. The proof uses the actual SU($N$) face identity already recorded in [exact sign frustration](exact-sign-frustration-30.md), rather than an auxiliary signed array. The deductions below await independent review.

## Exact row

Put $t=x_1$, $p=y$, and set $x_2=x_3=0$. The exact identity is

\[
\mathcal I_N(t,0,0,p)
=\frac{(t;p)_\infty}{(t;t)_N(t^Np;p)_\infty}
=H_N(t)\frac{(tp;p)_\infty}{(t^Np;p)_\infty},
\qquad
H_N(t)=\prod_{d=2}^N(1-t^d)^{-1}.
\tag{1}
\]

Write $h_N(\ell)=[t^\ell]H_N(t)$, $D_m(p)=(p;p)_m$, and

\[
R_{N,M}(p)=[t^M]\mathcal I_N(t,0,0,p).
\]

The two elementary Euler expansions give the finite exact formula

\[
\boxed{
R_{N,M}(p)=
\sum_{\substack{j,k,\ell\ge0\\j+Nk+\ell=M}}
\frac{(-1)^j h_N(\ell)\,p^{j(j+1)/2+k}}
{D_j(p)D_k(p)}.
}
\tag{2}
\]

All coefficients in this expression are the signed coefficients after the full gauge integral. In particular, no assertion about an unsigned embedding is involved.

Since $j+k\le M$,

\[
\frac{D_M}{D_jD_k}
=\frac{D_M}{D_{j+k}}{j+k\brack j}_p
\in\mathbb Z[p].
\]

Thus

\[
R_{N,M}(p)=\frac{P_{N,M}(p)}{D_M(p)},
\qquad P_{N,M}\in\mathbb Z[p].
\tag{3}
\]

The denominator in (3) need not be reduced.

## Unavoidable pole and recurrence range

For fixed $j$,

\[
D_j(p)=j!(1-p)^j(1+O(1-p))
\qquad(p\to1).
\]

The pole order of a summand in (2) is at most

\[
j+k=M-(N-1)k-\ell.
\]

For every $N\ge2$, its maximum $M$ is attained only at $j=M$, $k=\ell=0$. There is consequently no cancellation of the highest pole:

\[
\boxed{
R_{N,M}(p)
=\frac{(-1)^M}{M!(1-p)^M}
+O((1-p)^{-M+1})
\quad(M\ge1).
}
\tag{4}
\]

This proves a necessary condition on every eventual constant-coefficient angular recurrence for this exact row. If

\[
\sum_{r=0}^{L}q_r c_N(M,0,0,k-r)=0
\]

holds for all sufficiently large $k$, with $q_0\ne0$ and $q_L\ne0$, then $Q(p)=\sum_{r=0}^{L}q_rp^r$ satisfies $Q(p)R_{N,M}(p)\in\mathbb C[p]$. Equation (4) forces

\[
\boxed{(1-p)^M\mid Q(p),\qquad L\ge M.}
\tag{5}
\]

The coefficients $q_r$ may depend on $N$ and $M$; the conclusion still holds. Thus, for $M_N/N^2\to a>0$, no such recurrence has lag $o(N^2)$. A translation-invariant recurrence whose complete stencil fits inside every fixed window after the window width tends to zero is already impossible on this exact face family.

This conclusion concerns constant-coefficient recurrences in angular charge. It does not exclude variable-coefficient recurrences, relations involving other electric charges, or a nonlocal estimate that controls cancellation across a larger region.

## Exact numerator degree

The same formula gives a sharper obstruction for the natural denominator $D_M$. The degree of the summand of $P_{N,M}$ labeled by $j,k,\ell$ is

\[
\deg D_M-\deg D_j-\deg D_k+\frac{j(j+1)}2+k
=\frac{M(M+1)}2-\frac{k(k-1)}2.
\tag{6}
\]

Only $k=0,1$ can contribute to degree $M(M+1)/2$. Their leading coefficients have signs $(-1)^M$ and $(-1)^{M-1}$, respectively. Summing over $j$ gives

\[
\boxed{
\begin{aligned}
\deg P_{N,M}&=\frac{M(M+1)}2,\\
[p^{M(M+1)/2}]P_{N,M}
&=(-1)^M
\sum_{\ell=\max(0,M-N+1)}^M h_N(\ell).
\end{aligned}}
\tag{7}
\]

The final sum is strictly positive. If $M<N$, it includes $h_N(0)=1$. If $M\ge N$, the interval contains at least two consecutive nonnegative integers and therefore an even integer; a partition into parts of size two proves $h_N(\ell)\ge1$ at that integer.

Hence the numerator does not terminate earlier than the full denominator degree. For $M\asymp N^2$, the exact inhomogeneous equation $D_M R_{N,M}=P_{N,M}$ has a nonzero source coefficient at angular degree $\asymp N^4$. Replacing that source by zero at angular degree $O(N^2)$ is unjustified. This statement is exact for every $N\ge2$, including when the scalar charge grows faster than rank.

## Fixed-row asymptotic and limit

For fixed $N,M$, all poles are roots of unity. At any root other than one, the pole order is at most $\lfloor M/2\rfloor$, by (3). Partial fractions and (4) therefore give

\[
[p^k]R_{N,M}(p)
=\frac{(-1)^M}{M!(M-1)!}\,k^{M-1}
+O_{N,M}(k^{M-2})
\qquad(M\ge2).
\tag{8}
\]

For $M=1$, the row is exactly $-p/(1-p)$. In particular, every fixed row eventually has sign $(-1)^M$. This fixed-row conclusion has no established uniformity when $M\asymp N^2$ and $k\asymp N^2$. The degree in (7) makes that nonuniformity explicit; (8) cannot be inserted into the target's simultaneous large-charge, large-rank limit.

Even the most direct finite-charge descendant inequality fails in the actual index: for every $N\ge3$,

\[
c_N(2,0,0,0)=1,
\qquad c_N(2,0,0,1)=0.
\tag{9}
\]

Equation (2) proves (9). It identifies cancellation of an angular descendant, while (5)–(7) show why replacing the descendant argument by a short angular annihilator does not automatically solve the macroscopic problem. Neither statement is an interior entropy counterexample; the exact facet entropy is already known to vanish. The unresolved monotonicity target remains $s_-(\alpha+v e_4)\ge s_-(\alpha)$ for fixed interior $\alpha$ and $v\ge0$.

As a small symbolic check of the formulas, an exact SymPy computation with `uv run --with sympy python` evaluated $P_{N,M}$ for $2\le N\le5$, $1\le M\le10$. All 40 cases obeyed (7) and $P_{N,M}(1)=(-1)^M$, the latter being the equivalent numerator statement of (4). The argument above does not depend on those finite checks.
