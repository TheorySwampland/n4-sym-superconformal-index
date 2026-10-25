# Depth-one source partner and the surviving normal coefficient

Date: 2026-10-25. Batch 44, starting from baseline `3ee47cb`. For every even \(N\ge6\), the completed full-cycle residue on \(1-p^2qt^N=0\), restricted to \(u=p^2\), is holomorphic at \(t=-p^{-1}\). The proof counts all theta zeros in every surviving allocation, without a rank scan. Thus this whole source family is invisible to the required scalar normal projection.

Together with the completed partial-cycle residue and local divisor classification in [the first merged-cycle note](macdonald-first-merged-source-cycle-44.md), this proves that a different source pole, \(1-qt^{N-2}=0\), survives in the lowest scalar principal-part coefficient. The companion [projected-source bound](macdonald-first-projected-source-bound-44.md) bounds this explicit polar family at subquadratic cost in the original coefficient window, retaining both original filters and the complete special-unitary division. The remainder remains open; the source pole is not an entropy lower bound.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The physical input is the completed [primitive full-cycle formula](antipodal-source-cycle-family-36.md). All arguments here are analytic; no additional numerical computation is used. The deductions await independent review.

## Complete full-cycle residue

Set

\[
N\ge6\text{ even},\qquad
u=p^2,\qquad t=-p^{-1}s,\qquad h=1-s^2,
\qquad
T=1-p^2qt^N.
\tag{1}
\]

On \(T=0\),

\[
q=p^{-2}t^{-N}=p^{N-2}s^{-N}.
\tag{2}
\]

The primitive cycle formula sums allocations \((r_i,n_i)\), \(1\le i\le N\), with

\[
\sum_i r_i=2,\qquad \sum_i n_i=1,
\qquad
x_1=1,\quad x_{i+1}=tp^{r_i}q^{n_i}x_i,
\quad x_{N+1}=1.
\tag{3}
\]

For every finite symmetric common-rotation-invariant insertion \(F_N\), it gives

\[
R_T[F_N]
:=\left.T\mathcal I_N^U[F_N]\right|_{T=0}
=\frac1N\sum_\alpha F_N(x_\alpha)\,
\prod_{i,j=1}^N
\frac{E_{r_i,n_i}(p^2x_{i+1}/x_j)}
{E_{r_i,n_i}(x_{i+1}/x_j)},
\tag{4}
\]

where

\[
E_{r,n}(x)=\prod_{v=1}^{r}\theta(p^{-v}x;q)
\prod_{w=1}^{n}\theta(p^{-r}q^{-w}x;p).
\tag{5}
\]

Specializing the generic physical residue to \(u=p^2\) creates no additional divisor on \(T\). Indeed the mixed-cycle relation
\(t^{L-c}u^{B-c}p^{j+c}q^{k+c}=1\), with \(L+B+c\le N\), becomes, for generic independent \(p,t\),

\[
L=(N+1)c+Nk,\qquad 2B+j=3c+2k.
\tag{6}
\]

The rank bound excludes \(c\ge1\). The only nonempty solution is \(c=B=0\), \(k=1,L=N,j=2\), the original full cycle. Thus (4) is the completed slice residue, not a residue of only one component before an unaccounted specialization.

## Allocations with a double first-nome shift vanish

If \(r_i=2\), the numerator in (5) at \(v=2\) contains
\(\theta(x_{i+1}/x_j;q)\). Taking the column \(j=i+1\), cyclically, gives the identically zero factor \(\theta(1;q)\).

The denominator is generically nonzero on the primitive divisor. A nontrivial column ratio has a first-scalar exponent strictly between \(-N\) and \(N\); it cannot be a pure power of \(q=p^{-2}t^{-N}\) at generic independent \(p,t\). At the same column, the denominator arguments are \(p^{-1}\) and \(p^{-2}\), also generic nonzeros. Therefore every allocation containing \(r_i=2\) vanishes identically as a meromorphic residue. This is not an indeterminate specialization at \(h=0\).

Every potentially nonzero allocation consequently has two distinct selected edges \(e,f\), with \(r_e=r_f=1\), and all other \(r_i=0\).

## Reduction to two theta quotients

The factors with nome \(p\) in (5) introduce no normal pole. If the unique second-nome shift occurs on edge \(k\), quasi-periodicity gives its complete contribution as the nonzero Laurent monomial

\[
p^{N(2r_k-1)}q^{2N}
x_{k+1}^{-2N}\left(\prod_{j=1}^Nx_j\right)^2.
\tag{7}
\]

The remaining quotient is

\[
G_eG_f,
\qquad
G_e=\prod_{j=1}^N
\frac{\theta(p x_{e+1}/x_j;q)}
{\theta(p^{-1}x_{e+1}/x_j;q)}.
\tag{8}
\]

To count its zeros, lift the orbit modulo powers of \(q\), so that

\[
\widetilde x_{i+1}=tp^{r_i}\widetilde x_i,
\qquad
\widetilde x_{i+N}=q^{-1}\widetilde x_i.
\tag{9}
\]

Moving a factor by an integral power of \(q\) only multiplies its theta quotient by a nonzero Laurent monomial. Thus (9) preserves its normal valuation and handles every position of the unique second-nome shift.

For a selected edge \(e\), write its column as \(j=e+1-d\) modulo \(N\), with \(0\le d\le N-1\). Let \(n_e(d)\) be the sum of the first-nome shifts on the \(d\) consecutive edges ending at \(e\). Then \(n_e(0)=0\), and \(n_e(d)\in\{1,2\}\) for \(d\ge1\), since the interval contains the selected edge \(e\). The lifted theta arguments in (8) are

\[
(-1)^d p^{\,1-d+n_e(d)}s^d
\quad\text{and}\quad
(-1)^d p^{-1-d+n_e(d)}s^d.
\tag{10}
\]

At \(s=1\), \(q_0=p^{N-2}\). Since \(0<|p|<1\), a zero in (10) requires \(d\) even and the displayed nome exponent to be an integral multiple of \(N-2\). The case \(d=0\) gives no zero. For even \(2\le d\le N-2\), \(n_e(d)=2\) gives an odd exponent, so also gives none. For \(n_e(d)=1\), the numerator exponent is \(2-d\), while the denominator exponent is \(-d\). Their complete zero lists are therefore

\[
\boxed{
\begin{array}{c|c|c}
&\text{column}&\text{condition}\\ \hline
\text{numerator}&j=e-1&f\ne e-1,\\
\text{denominator}&j=e+3&f\in\{e+1,e+2\}.
\end{array}
}
\tag{11}
\]

All indices in (11) are cyclic. The numerator zero comes from \(d=2,n_e(d)=1\), so its theta argument is exactly \(s^2\). The denominator zero comes from \(d=N-2,n_e(d)=1\), so its argument is \(t^{N-2}=q^{-1}s^{-2}\). There is an exact identity

\[
\boxed{\theta(t^{N-2};q)=q^{-1}s^{-4}\theta(s^2;q).}
\tag{12}
\]

It follows from theta quasi-periodicity and \(\theta(x^{-1};q)=-x^{-1}\theta(x;q)\). Thus every listed zero is simple in \(h=1-s^2\), and numerator and denominator zeros cancel with a holomorphic nonzero ratio whenever both occur.

## Exact valuation and regularity

Let \(d\in\{1,\ldots,N-1\}\) be the cyclic distance from \(e\) to \(f\). Summing (11) for both selected edges yields

\[
\boxed{
\operatorname{ord}_{h=0}(G_eG_f)=
\begin{cases}
0,&d\in\{1,N-1\},\\
1,&d\in\{2,N-2\},\\
2,&3\le d\le N-3.
\end{cases}
}
\tag{13}
\]

For adjacent edges there is one numerator zero and one denominator zero. At distance two there are two numerator zeros and one denominator zero. Otherwise both numerator zeros occur and neither denominator zero occurs. These cases exhaust the columns by (10).

All factors omitted from this count are normal units, including (7). Every finite orbit insertion is holomorphic in \(h\); it can increase a summand's zero order but cannot introduce a pole. Since the complete residue (4) is a finite sum,

\[
\boxed{R_T[F_N]\text{ is holomorphic at }h=0.}
\tag{14}
\]

The prescribed quadratic filter, its threshold and normalization, and any finite number of marks remain exactly inside \(F_N\). No norm bound on their individual orbit values is needed for (14).

On the physical chart \(q=-sz\), the complete source pole lies at

\[
z_T(h)=-p^{N-2}s^{-(N+1)}.
\]

Its whole polar family

\[
\mathcal Q_T(h,z)=\frac{R_T[F_N](h)}{1-z/z_T(h)}
\tag{15}
\]

is holomorphic in \(h\), coefficientwise in its inherited source series. For \(m=N/2\),

\[
\boxed{\operatorname{pr}_{<m}\bigl(h^m\mathcal Q_T\bigr)=0.}
\tag{16}
\]

The full \(SU(N)\) abelian division preserves this statement. Near the source origin its inverse is a holomorphic normal unit coefficientwise, and at the collision point its exact expression

\[
\mathcal I_1^U(t,p^2;p,q)
=\frac{(q;q)_\infty^2\theta(p;q)}{\theta(t;q)\theta(pt;q)}
\tag{17}
\]

is finite and nonzero at \(t=-p^{-1},q=p^{N-2}\), for even \(N\ge6\).

## Consequence for the first normal collision

The [completed first-merge calculation](macdonald-first-merged-source-cycle-44.md) isolates

\[
S=1-qt^{N-2},\qquad T=1-p^2qt^N=h+(1-h)S.
\tag{18}
\]

It removes the competing second/third-flavor candidate and proves that these are the only remaining source families through the local collision. Its actual \(S\)-residue has a simple scalar pole with coefficient

\[
[h^{-1}]\operatorname{Res}_{S}\mathcal I_N^U[f(X_1)]
=\frac{p^{N^2}}2 f(Y_{N-2}),
\qquad
Y_{N-2}=P_{N-2}(-p^{-1})P_{N-2}(-p),
\tag{19}
\]

where \(P_\ell(t)=\sum_{j=0}^{\ell-1}t^j\). Subtracting (15) leaves this residue unchanged at generic \(h\), removes \(T\), and does not alter any required normal coefficient by (16). The remaining local meromorphic function has only the scalar divisor and \(S\). Therefore, at \(z_0=-p^{N-2}\),

\[
\boxed{
\lim_{z\to z_0}(1-z/z_0)
[h^{m-1}]\bigl(h^m\mathcal I_N^U[f(X_1)]\bigr)
=\frac{p^{N^2}}2 f(Y_{N-2}).
}
\tag{20}
\]

For the unfiltered current the right side is nonzero. For the original filter take literally \(f(X)=B_N(1-X/N^2)\); additional marks replace it by \(X^nf(X)\). The corresponding special-unitary residue is obtained by dividing (20) by the full abelian value (17) at the collision point. Formula (20) is an actual pole of a required normal coefficient, after the confluence has been completed. It is not obtained by identifying an isolated iterated residue with the projected current.

The companion [projected-source estimate](macdonald-first-projected-source-bound-44.md) completes the original finite coefficient-window bound for the explicit surviving polar family, including the unchanged filters and the special-unitary factor. A bound on the remainder remains necessary. A stronger norm that assigns a cost to the discarded normal-regular family (15) is unnecessary.
