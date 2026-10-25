# A complete source-pole family invisible to every required normal jet

Date: 2026-10-25. Batch 43, starting from baseline \(\texttt{5e61708}\). On the terminating slice \(u=p^{a+1}\), the completed physical pole \(1-qt^N=0\) has a residue that is holomorphic at the antipodal scalar wall. The theta quotient in its exact residue collapses to one Laurent monomial. This holds with the original polynomial filter and arbitrarily many finite marks retained.

Consequently the **entire** polar family can be subtracted without changing any scalar principal-part coefficient. After multiplying the current by \(h^{\lfloor N/2\rfloor}\), its contribution starts at order \(h^{\lfloor N/2\rfloor}\), beyond the last normal coefficient required by the full scalar residue. This is a full-normal cancellation statement.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The sole physical residue input is the already completed and incidence-calibrated [source-radius formula, equation (7)](antipodal-source-radius-obstruction-35.md). No separate pinch residue is substituted for that formula, and no numerical computation is used.

## Exact physical residue before specialization

Retain the original balance and source convention

\[
q=\frac{tuz}{p}.
\]

At the completed physical divisor

\[
S_N=1-qt^N=0,
\]

the exact residue with a symmetric common-rotation-invariant polynomial insertion \(F_N\) is

\[
\boxed{
\left.S_N\mathcal I_N^U[F_N]\right|_{S_N=0}
=F_N(1,t,\ldots,t^{N-1})
\prod_{r=1}^{N}\frac{\theta(ut^r;p)}{\theta(t^r;p)}.
}
\tag{1}
\]

This input includes the full physical continuation and its Weyl incidence. The insertion can be the prescribed filter multiplied by \(X_1^n\), or any other finite gauge polynomial; its degree need not be fixed as rank grows.

Now impose

\[
u=p^{a+1},\qquad
t=-p^{-a}s,\qquad
h=1-s^2.
\tag{2}
\]

For every nonzero \(x\), theta quasi-periodicity gives

\[
\theta(p^{a+1}x;p)
=(-x)^{-(a+1)}p^{-a(a+1)/2}\theta(x;p).
\tag{3}
\]

Applying (3) separately to each ratio in (1) proves the exact meromorphic identity

\[
\boxed{
R_{N,F}(t;p)
:=\left.S_N\mathcal I_N^U[F_N]\right|_{S_N=0}
=
(-1)^{(a+1)N}
p^{-a(a+1)N/2}
t^{-(a+1)N(N+1)/2}
F_N(1,t,\ldots,t^{N-1}).
}
\tag{4}
\]

All theta zeros and denominators have canceled before taking the scalar wall limit. In particular, (4) is holomorphic in \(h\) near zero for every finite insertion.

## Explicit moving source pole

Let

\[
A=a(a+1),\qquad
M=\frac{(a+1)N(N+1)}2,\qquad
\sigma_{N,a}=(-1)^{(a+1)N+M}.
\]

The moving source location on (2) is

\[
\boxed{
z_*(h,p)
=p^{-a}t^{-(N+1)}
=(-1)^{N+1}p^{aN}s^{-(N+1)}.
}
\tag{5}
\]

Thus \(S_N=1-z/z_*\). Formula (4) becomes

\[
\boxed{
R_{N,F}(h;p)
=\sigma_{N,a}p^{AN^2/2}s^{-M}
F_N(1,-p^{-a}s,\ldots,(-p^{-a}s)^{N-1}).
}
\tag{6}
\]

Define the complete polar subtraction

\[
\boxed{
\mathcal Q_{N,F}(h,p,z)
=\frac{R_{N,F}(h;p)}{1-z/z_*(h,p)}.
}
\tag{7}
\]

The remainder
\(\mathcal I_N^U[F_N]-\mathcal Q_{N,F}\)
has no generic pole on this divisor. Formula (7) retains the whole source series and the exact original filter value on the physical critical orbit. No truncation in mark number or transverse degree is made.

The source radius can be small: at \(h=0\),
\(|z_*|=|p|^{aN}\).
At the entropy nome radius \(p=e^{-\beta/(N+1)}\), this tends to \(e^{-a\beta}\). A norm on the full cleared current that treats (7) separately can therefore see large high-source coefficients even though this family contributes nothing to the desired scalar residue.

## Every required normal coefficient vanishes

Put \(m=\lfloor N/2\rfloor\). Since both \(R_{N,F}\) and \(z_*^{\pm1}\) are holomorphic in \(h\) near zero, every coefficient of the inherited \(z\)-series in (7) is holomorphic there. Explicitly,

\[
\begin{aligned}
[z^D]\mathcal Q_{N,F}
={}&
\sigma_{N,a}(-1)^{(N+1)D}
p^{AN^2/2-aND}
s^{-M+(N+1)D}\\
&\qquad\times
F_N(1,-p^{-a}s,\ldots,(-p^{-a}s)^{N-1}).
\end{aligned}
\tag{8}
\]

The orbit evaluation in (8) is a finite Laurent polynomial in \(t=-p^{-a}s\). This remains true for the original quadratic-degree binomial filter and for \(D,n=O(N^2)\).

It follows coefficientwise, without a uniform convergence assertion, that

\[
\boxed{
[h^jz^D]\bigl(h^m\mathcal Q_{N,F}\bigr)=0
\quad\text{for all }0\le j<m,\ D\ge0.
}
\tag{9}
\]

Equivalently,

\[
\boxed{
\operatorname{pr}_{<m}
\left(h^m\mathcal I_N^U[F_N]\right)
=
\operatorname{pr}_{<m}
\left(h^m(\mathcal I_N^U[F_N]-\mathcal Q_{N,F})\right).
}
\tag{10}
\]

This is the full set of normal coefficients needed for the scalar residue. Indeed that residue at charge \(k\) is

\[
-\frac{(-1)^kp^{ak}}2
[h^{m-1}](1-h)^{-k/2-1}
\left(h^m\mathcal I_N^U[F_N]\right).
\tag{11}
\]

The scalar factor in (11) is analytic at zero, so (9) proves the subtraction leaves (11) unchanged for every \(k\), including \(k=O(N^2)\).

The cancellation is stronger than the matched highest-current theorem. It removes this physical source-pole family simultaneously from every lower normal coefficient entering the scalar principal part.

## Original filter and group

For the original central or diffuse filter,

\[
F_N(Z)=B_N\!\left(1-\frac{p_1(Z)p_1(Z^{-1})}{N^2}\right),
\]

its value in (6) is exactly

\[
B_N\!\left(
1-\frac{(1-t^N)(1-t^{-N})}
{N^2(1-t)(1-t^{-1})}
\right).
\tag{12}
\]

Expression (12) is understood as the finite geometric-sum Laurent polynomial, so apparent singularities at \(t=1\) are removable. Its prescribed degree and threshold remain unchanged. Multiplying it by any finite marked insertion preserves the holomorphy used in (9).

For \(SU(N)\), first divide the complete auxiliary index by the complete physical abelian factor
\(\mathcal I_1^U(t,p^{a+1},z;p)\).
Near the source origin it is a holomorphic unit in \(h\), as in the batch-42 source formula. Therefore
\[
\mathcal Q_{N,F}/\mathcal I_1^U
\]
is still holomorphic in \(h\), coefficientwise in \(z\), and (9)–(11) hold after that division. Its generic source-pole residue is (4) divided by the abelian value on the source divisor, but the subtraction for a full normal calculation retains the complete \(h,z\)-dependent factor.

No isolated exterior \(U(N)\) component is used to infer a special-unitary coefficient estimate.

## Continuation strategy and unresolved part

Equations (7) and (10) give a concrete continuation step: remove a known complete source-pole family that belongs entirely to the normal-regular sector, then estimate the same scalar principal part in the remainder. A norm on the entire cleared current is stronger than necessary if it counts this sector.

The [normal-domain calculation](macdonald-terminating-normal-domain-43.md) independently provides a legal \(O(N^{-2})\) disk for each finite source coefficient and proves that the required Cauchy derivative factor is only \(e^{O(N\log N)}\). Together, these statements identify the relevant projected object and remove one genuine obstruction to enlarging its source domain.

They do not classify all mixed source divisors or bound the remaining nonmatching-cycle contribution. Such a classification or a direct estimate of the completed projected current is still required for a uniform all-normal source bound. In particular, subtracting (7) alone does not establish that the remainder has subquadratic coefficient pressure.
