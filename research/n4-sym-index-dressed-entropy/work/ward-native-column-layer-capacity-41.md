# Column-layer capacity and LLT fiber obstruction

Date: 2026-10-25. Batch 41. Every positive endpoint cone has an explicit prescribed column-generator mass in each native \(u\)-degree. The formula is a product of column-height factorials and strengthens the batch-38 total-capacity identity. For three-row shapes it becomes a closed binomial-trinomial polynomial. A separate zeroth-moment calculation shows that the three-column LLT formula cannot produce positive cones one fixed descent fiber at a time: the empty-descent fiber already has unequal component totals. These are uniform constraints on a prospective three-row proof, not a proof of its feasibility.

## Layer-mass theorem

Let \(\lambda\vdash n\), \(n\ge2\), with column heights
\(s_1,\ldots,s_k\), and retain the native derivative vector

\[
\partial_{p_1}^{n-2}\mathsf H_\lambda
=A_\lambda s_2+B_\lambda s_{11}.
\]

Suppose an exact cone exists:

\[
(A_\lambda,B_\lambda)
=C(1,1)+R(1,h)+S(u,1).
\tag{1}
\]

The coefficients may be integral or rational; the following identity holds even for a signed polynomial cone. Set

\[
\begin{aligned}
P_\lambda(u)&=\prod_{i=1}^{k}[s_i]_u!,\\
\kappa_\lambda
&=\sum_{i:s_i\ge2}
\binom{n-2}{s_1,\ldots,s_i-2,\ldots,s_k}\\
&=\frac{(n-2)!}{\prod_i s_i!}\sum_i s_i(s_i-1).
\end{aligned}
\tag{2}
\]

The multinomial expression proves that \(\kappa_\lambda\) is an integer. Then

\[
\boxed{
S(1,u)=\kappa_\lambda\frac{P_\lambda(u)}{1+u}.
}
\tag{3}
\]

If \(\lambda\) is a row, \(\kappa_\lambda=0\) and (3) means \(S(1,u)=0\). Otherwise some \(s_i\ge2\), so the denominator \(1+u=[2]_u\) is a literal factor of \(P_\lambda\). Its quotient is a product of nonnegative geometric polynomials. Thus the right-hand side of (3) is an explicit nonnegative integral polynomial.

In particular, for every native degree \(j\), a positive cone must allocate exactly

\[
\boxed{
\sum_{i\ge0}[h^iu^j]S
=\kappa_\lambda[u^j]\frac{\prod_i[s_i]_u!}{1+u}
}
\tag{4}
\]

column pairs across all \(h\)-degrees. This prescribes each layer, rather than only the sum of all layers.

## Factorization proof

At \(h=1\), the inversion weight and every arm correction in the HHL formula become one. The major statistic is the sum of the column major statistics. Native reversal also factors because
\(n(\lambda)=\sum_i\binom{s_i}{2}\). Consequently the complete symmetric function specializes as

\[
\boxed{
\mathsf H_\lambda[X;1,u]
=\prod_{i=1}^{k}\mathsf H_{(1^{s_i})}[X;1,u].
}
\tag{5}
\]

This follows directly from the filling formula: after the inversion parameter is one, fillings in distinct columns are independent. The convention is the same as in [the HHL reduction](ward-native-hhl-vertical-pair-reduction-37.md).

For a column of size \(s\), its full derivative is \([s]_u!\). For \(s\ge2\), the established column vector is

\[
\partial_{p_1}^{s-2}\mathsf H_{(1^s)}
=\frac{[s]_u!}{1+u}(u s_2+s_{11}).
\tag{6}
\]

Apply \(n-2\) derivatives to (5). A term with residual degree one in two different factors is a multiple of \(p_1^2=s_2+s_{11}\), so it contributes nothing to \(A-B\). A term with residual degree two in the \(i\)-th factor contributes

\[
(u-1)
\binom{n-2}{s_1,\ldots,s_i-2,\ldots,s_k}
\frac{\prod_j[s_j]_u!}{1+u}
\]

to that difference. Therefore

\[
A_\lambda(1,u)-B_\lambda(1,u)
=(u-1)\kappa_\lambda\frac{P_\lambda(u)}{1+u}.
\tag{7}
\]

On the other hand, (1) gives
\(A(1,u)-B(1,u)=(u-1)S(1,u)\). Polynomial cancellation proves (3).

The capacity polynomial has degree \(n(\lambda)-1\), is palindromic, and is unimodal when it is nonzero: after one literal \([2]_u\) factor is removed, it remains a product of symmetric geometric polynomials. At \(u=1\), (3) reduces to

\[
S(1,1)=\frac{\kappa_\lambda}{2}\prod_i s_i!
=(n-2)!\sum_i\binom{s_i}{2}
=(n-2)!n(\lambda),
\]

recovering [the batch-38 total capacity](ward-native-hhl-local-block-obstruction-38.md). Thus the present statement contains that necessary condition and supplies all of its graded refinements in the column direction.

Native transposition gives the corresponding row-layer identity. If \(r_1,\ldots,r_\ell\) are the row lengths and

\[
\rho_\lambda
=\frac{(n-2)!}{\prod_i r_i!}\sum_i r_i(r_i-1),
\]

then

\[
\boxed{
R(h,1)=\rho_\lambda\frac{\prod_i[r_i]_h!}{1+h}.
}
\tag{8}
\]

Again the constant is an integer by its multinomial-sum expression, and the pure row/column boundary is interpreted as zero when appropriate.

## Three-row specialization

For \(\lambda=(a,b,c)\), \(a\ge b\ge c\ge1\), put \(n=a+b+c\). Its column heights are \(3^c,2^{b-c},1^{a-b}\), so (3) becomes

\[
\boxed{
S(1,u)
=\frac{(b+2c)(n-2)!}{2^{b-1}3^c}
(1+u)^{b-1}(1+u+u^2)^c.
}
\tag{9}
\]

The prefactor in (9) is the integer \(\kappa_\lambda\), as follows from (2). The displayed formula fixes the mass in every one of the \(b+2c\) possible column-pair layers. Its row counterpart is

\[
\boxed{
R(h,1)
=\frac{(n-2)!\bigl(a(a-1)+b(b-1)+c(c-1)\bigr)}{a!b!c!}
\frac{[a]_h![b]_h![c]_h!}{1+h}.
}
\tag{10}
\]

These constraints are available before any three-row coefficient enumeration. They do not determine the distribution inside a layer, so they do not by themselves satisfy the full cone-potential inequalities.

## Three-column LLT fiber

[Blasiak's three-column theorem, Corollary 1.2 and Corollary 4.3](https://arxiv.org/html/1411.3646v1), gives the Schur coefficient of a fixed three-ribbon LLT polynomial as

\[
\mathfrak c_{\boldsymbol\beta}^{\nu}(h)
=\sum_{\substack{T\in\mathrm{RSST}_\nu\\
\mathrm{sqread}(T)\in W'_3(\boldsymbol\beta)}}
h^{\operatorname{inv}'_3(\mathrm{sqread}(T))}.
\tag{11}
\]

The ribbon tuple \(\boldsymbol\beta\), hence the HHL vertical-descent fiber, is fixed in (11). The theorem proves positivity of its Schur coefficients. It does not assert a pairing between the derivative coefficients belonging to different ribbon tuples.

Let \(\mu\) have three columns of heights \(a\ge b\ge c\ge1\), and put \(n=a+b+c\), \(N=n(\mu)\). Consider the HHL fiber with no vertical descent. Its native \(u\)-weight is \(u^N\). At \(h=1\), every column is a weakly ordered word, so the corresponding LLT fiber specializes to

\[
u^N h_a[X]h_b[X]h_c[X].
\tag{12}
\]

This is the all-horizontal ribbon tuple. Write its degree-two derivative vector as \((A_\varnothing,B_\varnothing)\). A direct Leibniz calculation at \((h,u)=(1,1)\) gives

\[
\begin{aligned}
A_\varnothing(1,1)&=X+Y,\\
B_\varnothing(1,1)&=Y,\\
X&=\frac{(n-2)!}{a!b!c!}
\bigl(a(a-1)+b(b-1)+c(c-1)\bigr),\\
Y&=\frac{(n-2)!}{a!b!c!}(ab+ac+bc).
\end{aligned}
\tag{13}
\]

Indeed residual degree two in one factor gives \(h_2=s_2\), while residual degree one in two factors gives \(h_1^2=s_2+s_{11}\). These are all possibilities. The integer \(X\) is positive whenever \(a\ge2\), including every genuine three-row, three-column shape in this family.

Every polynomial cone of the form (1), even with signed coefficients, satisfies
\(A(1,1)=B(1,1)\), because its three generators all specialize to \((1,1)\). Equation (13) therefore proves:

**Fixed-fiber obstruction.** For three-column shapes with column heights \(a\ge b\ge c\ge1\) and \(a\ge2\), the complete empty-descent LLT fiber has no polynomial three-generator cone. In particular, a construction that requires a positive cone for each fixed LLT ribbon tuple cannot prove the full endpoint cone.

This is distinct from the batch-38 proper low-label-block obstruction: here every label and every column filling in the fiber is retained. The restriction is the complete vertical-descent data that indexes an LLT summand, and failure already occurs at the zeroth moment.

## Necessary mixing and scope

In the native grading, a column-generator monomial pairs an \(A\)-term of \(u\)-degree \(j+1\) with a \(B\)-term of degree \(j\). For the HHL descent decomposition, those fibers have major indices differing by exactly one. Thus a successful use of the three-column Schur formula must connect distinct descent fibers for its column pairs; internal reading-word or dual-equivalence manipulations that preserve one fixed ribbon tuple cannot supply the required pairing on their own.

The full endpoint is not contradicted by (13). The fiber in (12) has an excess of first-component weight, while the opposite extreme, in which every vertical comparison is a descent, specializes to \(e_a e_b e_c\) and has the opposite imbalance. The full cone must allocate these excesses through the intervening graded layers, whose total capacities are fixed by (3).

Equations (3), (8)--(10) give new exact marginal constraints, and (13) excludes a specific termwise LLT strategy uniformly. They do not establish the compatibility of those marginals with the local potential inequalities, prove a three-row cone, or settle the entropy proposition. No endpoint scan or numerical computation was used.
