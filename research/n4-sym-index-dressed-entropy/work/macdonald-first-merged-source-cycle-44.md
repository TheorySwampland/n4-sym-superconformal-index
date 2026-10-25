# First merged source cycle and its completed normal coefficient

Date: 2026-10-25. Batch 44, starting from \(\texttt{3ee47cb}\). The first source cycle with two spectator eigenvalues can be specialized to \(u=p^{a+1}\) after completing the additional mixed contact: that contact is removable because each of its allocations contains two fermionic zeros. The surviving partial-cycle residue is an explicit monomial times the complete rank-two current.

At depth \(a=1\), the companion [full-cycle calculation](macdonald-depth-one-confluent-source-44.md) also resolves the remaining normal confluence. It proves that the other full-rank source family is normal-regular. Consequently the partial cycle gives an actual simple source pole in the lowest scalar principal coefficient. The [finite-window estimate](macdonald-first-projected-source-bound-44.md) bounds that surviving family with the original filters; a small source radius alone is not used as an entropy lower bound.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the completed [cycle residue](antipodal-source-cycle-family-36.md), the [partial-cycle telescope](macdonald-penultimate-source-cycle-44.md), and the [rank-two highest-current theorem](macdonald-terminating-complete-source-bound-42.md). The contact removal below is analytic and uses no numerical calculation.

## Parameter and insertion

Let \(N\ge6\) be even, and put

\[
\ell=N-2,\qquad d=a+1,\qquad A=a(a+1),
\qquad u=p^d,\qquad t=-p^{-a}s,\qquad h=1-s^2.
\tag{1}
\]

Retain the physical balance \(q=tuz/p\). The partial source divisor and its source location are

\[
S_\ell=1-qt^\ell,\qquad
z_\ell(h,p)=p^{-a}t^{-(\ell+1)}
=-p^{a\ell}s^{-(\ell+1)}.
\tag{2}
\]

Thus \(S_\ell=1-z/z_\ell\). For a symmetric common-rotation-invariant finite Laurent insertion \(F_N\), define its block average on two spectator variables \(Y=(y_1,y_2)\) by

\[
\mathcal B_{\ell,t}F_N(Y)
=\operatorname{CT}_x
F_N\bigl(x,xt,\ldots,xt^{\ell-1},y_1,y_2\bigr).
\tag{3}
\]

The average is again common-rotation-invariant in \(Y\). It is a finite Laurent polynomial and preserves the original filter exactly.

## The additional specialization contact is removable

Initially keep \(u\) independent. A scalar cycle with counts \(L,b,c\) of the \(t,u,z\) colors and nome shifts \(j,k\ge0\) obeys

\[
t^{L-c}u^{b-c}p^{j+c}q^{k+c}=1,
\qquad L+b+c\le N.
\tag{4}
\]

After \(u=p^{a+1}\), \(q=t^{-\ell}\), and with generic independent \(p,t\), its exponent equations become

\[
L=(\ell+1)c+\ell k,\qquad
j+(a+1)b=ac.
\tag{5}
\]

At \(N=\ell+2\), the original solution is \(c=b=j=0\), \(k=1\), \(L=\ell\). The only extra solution is

\[
c=1,\quad b=k=0,\quad L=N-1,\quad j=a.
\tag{6}
\]

Before specializing \(u\), its divisor is

\[
C=1-p^at^{N-1}z
=1-\frac{p^{a+1}}u\,qt^{N-2}.
\tag{7}
\]

It merges with \(S_\ell\) when \(u=p^{a+1}\). It must therefore be analyzed before specializing the generic \(S_\ell\) residue.

At a generic point of \(C=0\), use independent \(p,t,q\) and balance to write

\[
u=\frac{p^{a+1}qt^{N-2}}{1-C}.
\tag{8}
\]

Equation (4) then forces exactly the full \(N\)-cycle described in (6): \(N-1\) first-scalar edges, one third-scalar edge, and total first-nome shift \(a\). There are no other critical scalar cycles at a generic point of this divisor.

Take its \(N-1\) first-scalar chain residues. Up to a common scale the resulting orbit is

\[
Z_i=t^i p^{r_i},\qquad 0\le i\le N-1,
\qquad 0=r_0\le r_1\le\cdots\le r_{N-1}\le a.
\tag{9}
\]

The unused part \(a-r_{N-1}\) is assigned to the closing third-scalar edge. For each of the two pairs
\((i,j)=(0,N-2),(1,N-1)\),
the second-scalar factor is

\[
\Gamma_e(uZ_i/Z_j;p,q)
=
\Gamma_e\!\left(
\frac{p^{a+1-(r_j-r_i)}q}{1-C};p,q
\right).
\tag{10}
\]

Since \(0\le r_j-r_i\le a\), both factors have a simple zero at \(C=0\). These are actual elliptic-gamma zeros \(p^{r+1}q\), with \(r\ge0\).

At generic \(p,t,q\), the only bosonic poles on (9) are the \(N-1\) adjacent first-scalar chain poles and the closing third-scalar pole. The vector factors are nonzero, and there are no extra scalar chords. After the chain residues, the last pole has order one in \(C\). Thus each complete cyclic allocation is \(O(C)\): the two zeros in (10) cancel its candidate \(C^{-1}\) singularity.

This proves that (7) is a removable parameter divisor of the full continued period, for every finite Laurent insertion. The conclusion is allocationwise and is unaffected by the physical incidence coefficients. There is consequently no additional actual divisor merging into \(S_\ell\) under the terminating specialization.

## Exact partial-cycle factorization

The completed \(\ell\)-cycle residue has the block factor

\[
B_\ell(t;p,u)
=\prod_{r=1}^{\ell}
\frac{\theta(ut^r;p)}{\theta(t^r;p)}.
\]

Its cross interaction with one spectator ratio \(r\) is

\[
\frac{\theta(ur/q;p)\theta(ut/r;p)}
{\theta(r/q;p)\theta(t/r;p)},
\qquad q=t^{-\ell}.
\]

Theta quasi-periodicity at \(u=p^d\) gives

\[
B_\ell(t;p,p^d)
=(-1)^{d\ell}p^{-A\ell/2}
t^{-d\ell(\ell+1)/2},
\qquad
C_\ell(t;p)
=p^{-A}t^{-d(\ell+1)}.
\tag{11}
\]

The cross interaction is independent of the spectator on the entire source divisor. The previous section justifies specializing this identity inside the completed residue, including every transported relative contour. Choosing the block labels, its cyclic incidence, and the two spectator labels cancels the original Weyl normalization exactly as in the full-cycle formula.

Therefore

\[
\boxed{
\left.S_\ell\mathcal I_N^U[F_N]\right|_{S_\ell=0,\,u=p^d}
=
B_\ell(t;p,p^d)\,C_\ell(t;p)^2\,
\mathcal I_2^U[\mathcal B_{\ell,t}F_N]
\bigl(t,p^d,z_\ell(t,p);p\bigr).
}
\tag{12}
\]

The rank-two factor is the complete physical current. No separate gauge pinch or fixed-torus component replaces it. Equation (12) is meromorphic in \(t,p\), so its full normal dependence is retained.

## Lowest normal coefficient of the source residue

For an insertion depending only on the original first statistic, write \(F_N(Z)=f_N(X_1(Z))\), and define

\[
Y_\ell(t)
=\left(\sum_{j=0}^{\ell-1}t^j\right)
\left(\sum_{j=0}^{\ell-1}t^{-j}\right).
\tag{13}
\]

On the paired rank-two alphabet \((y,-y)\), both spectator first power sums vanish. Hence the rank-two highest-current theorem applied to (3) gives

\[
\left.[h^{-1}]
\mathcal I_2^U[\mathcal B_{\ell,t}F_N]
\right|_{t=-p^{-a}s}
=\frac{p^{2A}}2\,f_N\bigl(Y_\ell(-p^{-a})\bigr).
\tag{14}
\]

It applies coefficientwise to the full source. Its right side is independent of that source, and (12) extends the equality meromorphically to the source value in (2).

Combining (11)–(14) yields

\[
\boxed{
[h^{-1}]
\left(
\left.S_\ell\mathcal I_N^U[f_N(X_1)]\right|_{S_\ell=0}
\right)
=
\frac{\epsilon_{N,a}}2\,p^{AN^2/2}
f_N\bigl(Y_\ell(-p^{-a})\bigr),
}
\tag{15}
\]

where

\[
\epsilon_{N,a}
=(-1)^{(a+1)(N-1)(N+2)/2}.
\]

The source residue has no normal pole of order greater than one. Formula (15) retains arbitrary finite polynomial degree, including the exact central or diffuse binomial filter \(f_N(X)=B_N(1-X/N^2)\).

## Complete local normal confluence

An iterated source residue alone does not determine the projected normal current. Another source divisor can meet it at \(h=0\) and cancel the apparent normal pole.

At the point

\[
t=-p^{-a},\qquad u=p^{a+1},\qquad
q=p^{a(N-2)},\qquad z=-p^{a(N-2)},
\tag{16}
\]

the full cycle equation (4) gives

\[
aL=(a+1)b+j+a\ell(k+c),
\qquad L-c\ \text{even},
\qquad L+b+c\le\ell+2.
\tag{17}
\]

A cycle whose equation involves the source has \(k+c\ge1\). Since \(N\ge6\), (17) excludes \(k+c\ge2\). For \(c=0,k=1\), it gives only \((L,j)=(\ell,0),(N,2a)\), with \(b=0\). For \(c=1,k=0\), it gives only (6), whose divisor is removable by (10).

Thus, after completing that cancellation, the only possible source divisors meeting at (16) are

\[
\boxed{
S_\ell=1-qt^{N-2},\qquad
T_N=1-p^{2a}qt^N.
}
\tag{18}
\]

Their exact relation is

\[
T_N=h+(1-h)S_\ell.
\tag{19}
\]

This is why (15) was not by itself a projected-current statement. For example,

\[
\frac1{hS_\ell}-\frac1{hT_N}
=\frac{1-S_\ell}{S_\ell T_N}
\]

is holomorphic in \(h\) at a generic fixed source. A nonzero iterated residue can disappear after the confluence is completed.

At depth \(a=1\), the [companion calculation](macdonald-depth-one-confluent-source-44.md) proves that the complete \(T_N\) residue is holomorphic in \(h\), allocation by allocation after the exact terminating cancellation. Its whole polar family can therefore be subtracted without changing any normal principal coefficient. Equations (17)–(19) then exclude any remaining family capable of canceling (15).

Since \(\epsilon_{N,1}=1\), the actual coefficient \([h^{-1}]\mathcal I_N^U[f_N(X_1)]\) has the simple source pole represented by

\[
\boxed{
\mathcal P_{N,f}^U(p,z)
=
\frac{p^{N^2}}2\,
\frac{f_N\bigl(Y_{N-2}(-p^{-1})\bigr)}
{1+z p^{-(N-2)}}.
}
\tag{20}
\]

Subtracting \(h^{-1}\mathcal P_{N,f}^U\) from the scalar principal part removes this generic source pole. No higher normal principal coefficient has a pole from this local family. The formula specifies a complete polar subtraction; its addition of a holomorphic source part is harmless for the finite-window estimate below.

## Complete special-unitary division

Start with the physical identity

\[
\mathcal I_N^{SU}[F_N]
=\mathcal I_N^U[F_N]/\mathcal A(h,p,z),
\qquad
\mathcal A(h,p,z)=\mathcal I_1^U(t,p^2,z;p).
\tag{21}
\]

The complete abelian factor is a holomorphic unit in \(h\), coefficientwise at the source origin. It is also nonzero at (16) for \(a=1\), since in its finite-theta expression no denominator or numerator theta argument is a \(q\)-power there.

Dividing the full term \(h^{-1}\mathcal P_{N,f}^U\) by (21), then projecting its normal principal part, gives exactly

\[
\boxed{
\mathcal P_{N,f}^{SU}(p,z)
=\frac{\mathcal P_{N,f}^U(p,z)}{\mathcal A(0,p,z)}.
}
\tag{22}
\]

All higher Taylor coefficients of \(1/\mathcal A\) multiply \(h^{-1}\) into the normal-regular sector. Thus (22) follows from the full abelian quotient and retains its entire source dependence. It does not divide only by the abelian value at one exterior pole.

The [companion bound](macdonald-first-projected-source-bound-44.md) shows that (20) and (22), with the exact original central or diffuse filter, have subquadratic absolute coefficient growth in every fixed quadratic \(p,z\) window. Their small source pole is therefore compatible with the required finite-window upper estimate.

For \(a>1\), (12), (15), and the exhaustive local classification (18) remain established. The normal behavior of the \(T_N\) family has not been determined here. Other shorter cycles and the remainder of the projected current also remain outside this result.
