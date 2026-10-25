# All-shape HHL vertical-pair reduction

Date: 2026-10-25. Batch 37. The complete degree-two derivative vector of every transformed Macdonald polynomial has a positive filling decomposition with only three types of primitive pair. Every pair except a vertical adjacent pair already belongs to the required endpoint cone. The remaining vertical primitive depends only on the arm and leg of its upper cell. This gives an exact uniform reduction to two explicit coefficientwise inequalities; those inequalities are not proved here. A separate small inverse-system example shows why a generic alternating Gorenstein module argument cannot supply the missing matching without further structure from the full symmetric group.

## Derivative coefficient

For a partition \(\lambda\vdash n\), set
\[
\mathsf H_\lambda[X;h,u]
=J_\lambda[X/(1-u);h,u]
=u^{n(\lambda)}\widetilde H_\lambda[X;h,u^{-1}],
\qquad n(\lambda)=\sum_i(i-1)\lambda_i.
\]
Write
\[
\partial_{p_1}^{n-2}\mathsf H_\lambda
=A_\lambda s_2+B_\lambda s_{11}.
\tag{1}
\]
For any homogeneous symmetric function \(f\) of degree \(n\), if
\(\partial_{p_1}^{n-2}f=A_fs_2+B_fs_{11}\), then
\[
\boxed{
A_f=[x_1^2x_2\cdots x_{n-1}]f,
\qquad A_f+B_f=[x_1x_2\cdots x_n]f.
}
\tag{2}
\]
Indeed, taking the coefficient of \(z_1\cdots z_{n-2}\) in \(f[X+z_1+\cdots+z_{n-2}]\) gives \(\partial_{p_1}^{n-2}f[X]\): every plethystic power sum of degree at least two repeats one of the \(z_i\), so it cannot contribute. Extracting \(x_1^2\) or \(x_1x_2\) afterward proves (2). There is no extra factorial.

## Filling convention

Use the French diagram and the Haglund--Haiman--Loehr formula
\[
\widetilde H_\lambda[X;h,t]
=\sum_{\sigma:\lambda\to\mathbb Z_{>0}}
h^{\operatorname{inv}(\sigma)}t^{\operatorname{maj}(\sigma)}x^\sigma.
\tag{3}
\]
The formula, its statistics, and nonnegativity of the inversion statistic are proved in [Haglund--Haiman--Loehr, Theorem 2.2 and the discussion following it](https://arxiv.org/pdf/math/0409538). Two cells attack if they lie in one row, or in adjacent rows with the upper cell strictly to the right. Reading order runs from the top row downward, and from left to right within each row. An inversion is an attacking pair with the earlier entry larger. A descent is an upper entry larger than the entry directly below it. If \(a(c)\) and \(\ell(c)\) are the number of cells to the right of and above \(c\), respectively, then
\[
\operatorname{inv}=\#\operatorname{Inv}-\sum_{c\in\operatorname{Des}}a(c),
\qquad
\operatorname{maj}=\sum_{c\in\operatorname{Des}}(\ell(c)+1).
\tag{4}
\]

Let \(\mathcal D_\lambda\) consist of fillings with two entries equal to \(1\), and with every label \(3,4,\ldots,n\) used once. This is just a relabeling of the coefficient defining \(A_f\) in (2). Each \(\sigma\in\mathcal D_\lambda\) has exactly two standard lifts, obtained by replacing one of its two \(1\)'s by \(2\). Every standard filling appears in precisely one such pair.

All comparisons with other entries are unchanged under either lift, because every other entry is greater than \(2\). Only the comparison between the two marked cells can change.

## Exact primitive pair

Put \(w(\sigma)=h^{\operatorname{inv}(\sigma)}t^{\operatorname{maj}(\sigma)}\). The contribution of \(\sigma\) to \(\widetilde A\) is \(w(\sigma)\), while its contribution to \(\widetilde B\) is the sum of its two lift weights minus \(w(\sigma)\), by (2). There are exactly three cases.

* If the marked cells neither attack nor are vertically adjacent, both lift weights equal \(w\). The pair contribution is \(w(1,1)\).
* If the marked cells attack, the lift weights are \(w\) and \(hw\). The pair contribution is \(w(1,h)\).
* If the marked cells are vertically adjacent, let \(c\) be the upper cell and put \(a=a(c)\), \(b=\ell(c)+1\). They do not attack. One lift creates the descent at \(c\), and no other statistic changes. The lift weights are \(w\) and \(h^{-a}t^bw\). Thus the pair contribution is
\[
h^{\operatorname{inv}(\sigma)-a}t^{\operatorname{maj}(\sigma)}
(h^a,t^b).
\tag{5}
\]

The coefficient in front of (5) is a polynomial: \(\operatorname{inv}(\sigma)-a\ge0\), because it is the inversion statistic of the lift with upper entry \(2\). The exponent bound needed after native reversal is also exact. The sum of all possible descent weights is \(n(\lambda)\), and \(c\) is not a descent of \(\sigma\), so
\[
\operatorname{maj}(\sigma)\le n(\lambda)-b.
\tag{6}
\]

Define \(C_\lambda,R_\lambda\in\mathbb Z_{\ge0}[h,u]\) by summing the native weights
\(h^{\operatorname{inv}(\sigma)}u^{n(\lambda)-\operatorname{maj}(\sigma)}\) in the first and second cases, respectively. For each cell \(c\) with a cell directly below it, define
\[
T_{\lambda,c}(h,u)
=\sum_{\substack{\sigma\in\mathcal D_\lambda\\
\text{the two }1\text{'s occupy }c\text{ and the cell below}}}
h^{\operatorname{inv}(\sigma)-a(c)}
u^{n(\lambda)-\ell(c)-1-\operatorname{maj}(\sigma)}.
\tag{7}
\]
Equations (5)--(6) prove \(T_{\lambda,c}\in\mathbb Z_{\ge0}[h,u]\), without a coefficient scan.

**Uniform decomposition.** For every partition of every size \(n\ge2\),
\[
\boxed{
(A_\lambda,B_\lambda)
=C_\lambda(1,1)+R_\lambda(1,h)
+\sum_{c:\,d(c)\in\lambda}
T_{\lambda,c}\bigl(h^{a(c)}u^{\ell(c)+1},1\bigr).
}
\tag{8}
\]
Here \(d(c)\) denotes the cell directly below \(c\). This is an identity for the complete finite polynomial vector, not for a truncation. It retains every filling and has no signed coefficient in the displayed scalar weights.

For an ungraded check of the indexing, each unordered pair of cells supports exactly \((n-2)!\) fillings. In particular
\[
T_{\lambda,c}(1,1)=(n-2)!,
\qquad
C_\lambda(1,1)+R_\lambda(1,1)+\sum_cT_{\lambda,c}(1,1)=\frac{n!}{2}.
\tag{9}
\]
These equalities are consequences of the construction, not evidence replacing its weighted identity.

## Canonical cone reduction

For \(a\ge0,b\ge1\), use \([0]_h=0\). There is an exact signed identity
\[
\begin{aligned}
(h^au^b,1)={}&
\bigl(hu^b[a]_h-u[b-1]_u\bigr)(1,1)\\
&-u^b[a]_h(1,h)+[b]_u(u,1).
\end{aligned}
\tag{10}
\]
Applying it to (8), define
\[
\begin{aligned}
S_0&=\sum_c[b(c)]_uT_{\lambda,c},\\
R_0&=R_\lambda-\sum_cu^{b(c)}[a(c)]_hT_{\lambda,c},\\
C_0&=C_\lambda+\sum_c
\bigl(hu^{b(c)}[a(c)]_h-u[b(c)-1]_u\bigr)T_{\lambda,c}.
\end{aligned}
\tag{11}
\]
Then
\[
\boxed{(A_\lambda,B_\lambda)=C_0(1,1)+R_0(1,h)+S_0(u,1),}
\qquad S_0\ge_{\rm coeff}0.
\tag{12}
\]
Consequently the two explicit coefficient inequalities \(C_0\ge0\) and \(R_0\ge0\) would supply the uniform cone required by [the universal endpoint criterion](ward-native-universal-endpoint-cone-36.md). They are sufficient conditions on this particular gauge, not necessary conditions for existence of some positive cone.

For a hook \(\lambda=(a,1^b)\), every cell having a lower neighbor lies in a row of length one. Therefore every arm \(a(c)\) appearing in (11) is zero. This gives the more specific uniform hook target
\[
R_0=R_\lambda\ge0,
\qquad
\boxed{
C_\lambda\ \ge_{\rm coeff}
\sum_c u[\ell(c)]_uT_{\lambda,c}.
}
\tag{13}
\]
Thus the HHL description moves the entire unrestricted-hook difficulty into one weighted common-pair inequality. It does not require long row primitives \((1,h^j)\), unlike the different descent model in [the hook transposition reduction](ward-native-hook-transposition-cone-35.md). Neither the positivity of (13) nor a positive alternative gauge follows from the present decomposition.

## Generic module obstruction

The native reversal is useful when assessing module arguments. If
\((A,B)=u^m(\widetilde A(h,u^{-1}),\widetilde B(h,u^{-1}))\), then the desired native generators correspond in ordinary grading to
\[
(1,1),\qquad (1,h),\qquad (1,t),\qquad t=u^{-1}.
\tag{14}
\]
Both nonconstant generators pair an invariant element with an alternating element one coordinate degree higher. A prospective proof must therefore establish a directed graded matching, not just equality of ungraded eigenspace dimensions.

Consider the inverse system generated by the bihomogeneous polynomial
\[
F(x,y)=xy^2,
\qquad s(x,y)=(-x,-y).
\]
Its derivative span is isomorphic to the apolar quotient
\(\mathbb Q[x,y]/(x^2,y^3)\) as a bigraded \(S_2\)-module. The polynomial is alternating, its apolar algebra is Gorenstein with alternating one-dimensional socle, and its invariant and alternating subspaces both have dimension three. Their Hilbert polynomials are
\[
\boxed{
\widetilde A=1+ht+t^2,
\qquad
\widetilde B=h+t+ht^2.
}
\tag{15}
\]
Nevertheless (15) has no positive cone using (14). The two invariant monomials \(ht\) and \(t^2\) each have exactly one allowed alternating neighbor in the support of \(\widetilde B\), namely \(ht^2\). Their total multiplicity is two and that neighbor has multiplicity one. This violates the weighted Hall inequality directly.

The example can be realized in the usual two-label coordinate space by taking \(x=x_1-x_2\), \(y=y_1-y_2\). It is not a Garsia--Haiman module for a partition, and it does not contradict any endpoint result. It proves that alternating inverse-system generation, Gorenstein duality, and a regular ungraded \(S_2\) character are jointly insufficient for the desired cone. A module proof needs additional structure, such as a filtration or matching using the full \(S_n\) module.

## Remaining step

Equation (8) isolates an all-shape combinatorial defect at vertical adjacent pairs. Equation (11) makes a sufficient positive gauge explicit, and (13) leaves only one inequality for unrestricted hooks. These statements are proved above from the HHL formula. No all-shape Hall inequality, positive filtration, or uniform bound for the complete native packet is established here. The complete second-thermal theorem at arbitrary source order and the specified entropy proposition remain open in this route.
