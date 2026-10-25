# Shared source cycle and its local zero count

Date: 2026-10-25. Batch 46, starting from `91b79cd`. A strongly connected union of critical cycles on the generic mixed divisor \(pt^{\ell+1}z=1\), with \(\ell>N/2\), admits an exact four-state description after choosing one common anchor. The resulting finite expression counts every scalar pole, every fermionic zero, and the full paired vector zero, including coincident eigenvalue labels. The companion [count obstruction](macdonald-shared-cycle-count-obstruction-46.md) shows that its scaling degree can be negative even for an allowed long-cycle configuration. Thus unsigned local counting alone cannot prove the required removal.

The separate [thermal analytic completion](macdonald-thermal-analytic-source-completion-46.md) does prove removal in the assembled current, including all shared graphs and confluent flags. The [rank-reduction scope note](macdonald-completed-long-source-reduction-46.md) distinguishes that completed result from the still-unproved continuity of the specialized relative period. The local reduction below explains why a stronger signed or assembled argument is needed.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The unresolved specialization problem and its literal filter are recorded in the [batch-45 scope note](macdonald-long-source-rank-reduction-45.md). No earlier full-rank calculation is rerun, and no numerical computation is used.

## Generic contact and pair factor

Put

\[
n=\ell+2,\qquad \ell>N/2,\qquad
C=1-pt^{n-1}z,
\qquad u=\frac{p^2qt^{n-2}}{1-C}.
\tag{1}
\]

Take a generic point of \(C=0\), with independent \(p,t,q\). The same cycle equations as in batch 45 show that every simple critical scalar cycle has exactly \(n-1\) first-scalar edges, one third-scalar edge, total first-nome budget one, and no second-nome shift. Its length is \(n\). There is no second disjoint such cycle in rank \(N\).

Coordinates in a strongly connected critical component may be written, up to a common scale, as

\[
x_v=t^{i_v}p^{r_v}.
\tag{2}
\]

Repeated pairs \((i_v,r_v)\) are allowed and represent coincident eigenvalue labels. At generic \(p,t,q\), the complete lists of scalar poles and fermionic zeros among these vertices are as follows.

* A first-scalar pole joins \((i,r)\) to \((i+1,r')\) when \(r'\ge r\).
* A third-scalar pole joins \((i,r)\) to \((i-n+1,r')\) when \(r'\ge r-1\).
* A second-scalar zero joins a lower row \((i,r)\) and an upper row \((i+n-2,r')\) when \(r'-r\le1\).

These follow directly from the actual gamma factors. For example, the third-scalar argument is \(t^{i-i'-n+1}p^{r-r'-1}\), so a pole requires \(i'=i-n+1\) and \(r'\ge r-1\). The second-scalar argument from the lower vertex to the upper is \(p^{2+r-r'}q\), which is a zero exactly under the stated inequality. No scalar gamma factor with an independent positive second-nome power can become an additional pole at this generic contact.

For the vector factor, retain both orientations:

\[
\frac1{\Gamma_e(v;p,q)\Gamma_e(v^{-1};p,q)}
=-v^{-1}\theta(v;p)\theta(v;q).
\tag{3}
\]

It has no poles. A pair in the same row \(i\), at different first-nome heights, gives one zero. If the heights also coincide, both theta factors vanish, giving two zeros. All other vector pairs are units at the generic contact. In particular, an isolated inverse-gamma pole cannot be used without the opposite orientation in (3).

## Common anchor and four-state coordinate

Both types of scalar pole edge advance the row index by one modulo \(n\). Every simple critical cycle has \(n\) edges and visits each row class modulo \(n\) exactly once.

Let the strongly connected component have \(v\le N<2n\) labeled vertices. All \(n\) row classes occur, and at least one contains exactly one labeled vertex. Every simple cycle passes through that vertex. Every vertex in the component lies on a simple directed cycle, so it lies on an anchored cycle through this same vertex.

Normalize the anchor to \(1\). At logical column \(k\in\{1,\ldots,n-1\}\), let \(P\in\{0,1\}\) be the first-nome budget already spent along its anchored cycle and \(Z\in\{0,1\}\) indicate whether its unique third-scalar edge has already been traversed. Then

\[
\boxed{x=t^{k-nZ}p^{P-Z}.}
\tag{4}
\]

The four possibilities are

\[
\begin{array}{c|c|c}
\text{state}&(P,Z)&(i,r)\\ \hline
a&(0,0)&(k,0)\\
b&(1,0)&(k,1)\\
c&(0,1)&(k-n,-1)\\
d&(1,1)&(k-n,0).
\end{array}
\tag{5}
\]

Thus the physical first-nome heights can occupy three levels. A global two-level assumption would be incorrect. The four states in (5), with possible label multiplicity, are sufficient for every strongly connected union under consideration.

The anchor is state \((0,0)\) at column zero and the same physical point as state \((1,1)\) at column \(n\). Every occupied state lies on a monotone path between these two endpoints. Between successive internal columns, a scalar pole is precisely a coordinatewise nondecreasing transition in \((P,Z)\). An increase of \(Z\) supplies the third-scalar edge; otherwise the edge has first-scalar color.

## Exact occupancy formula

Let

\[
f_k=(a_k,b_k,c_k,d_k)^T,\qquad
v_k=a_k+b_k+c_k+d_k,
\qquad 1\le k\le n-1,
\tag{6}
\]

where entries are nonnegative integer label multiplicities. Then
\(v=1+\sum_kv_k\).
Every column is nonempty, and every occupied state must lie on an anchored monotone path. These path conditions are essential; arbitrary nonnegative arrays are not the contact configurations proved by (4).

The scalar pole matrix is

\[
A=
\begin{pmatrix}
1&1&1&1\\
0&1&0&1\\
0&0&1&1\\
0&0&0&1
\end{pmatrix}.
\]

Including the edges from and to the anchor, the exact scalar pole count is

\[
\boxed{
\mathsf P=v_1+v_{n-1}
+\sum_{k=1}^{n-2}f_k^TAf_{k+1}.
}
\tag{7}
\]

The full vector-zero count is

\[
\boxed{
\mathsf V
=\sum_{k=1}^{n-1}\left[
a_kb_k+c_kd_k
+\sum_{\sigma\in\{a,b,c,d\}}
\sigma_k(\sigma_k-1)
\right].
}
\tag{8}
\]

The last term is twice the number of coincident pairs, as required by (3).

For the second-scalar zero, two logical steps across a third-color transition have \(\Delta Z=1\) and \(\Delta P\ge0\). Thus the internal zero matrix has precisely three nonzero entries: \((a,c),(a,d),(b,d)\), each equal to one. Including both anchor terms and the wrap from column \(n-1\) to column one, the exact count is

\[
\boxed{
\begin{aligned}
\mathsf U={}&
\sum_{k=1}^{n-3}
\left[a_kc_{k+2}+a_kd_{k+2}+b_kd_{k+2}\right]\\
&+(c_2+d_2)+(a_{n-2}+b_{n-2})\\
&+(a_{n-1}+b_{n-1})(a_1+b_1)
+(c_{n-1}+d_{n-1})(c_1+d_1).
\end{aligned}
}
\tag{9}
\]

For the wrap term, shift the representatives of column one by \((k,P,Z)\mapsto(k+n,P+1,Z+1)\). The required increase of \(Z\) is then one exactly when the two original states have the same \(Z\). The first-nome inequality is automatic because both original \(P\) values belong to \(\{0,1\}\). This yields the last line of (9), including its multiplicities.

## Local scaling and derivative flag

Use logarithmic deviations of the \(v\) coordinates, modulo their common scale, together with a logarithmic parameter transverse to \(C=0\). Each gamma pole and gamma zero above is an analytic unit times a linear form in those deviations; each coincident vector pair contributes the square of a linear form. The local integrand therefore has the exact zero and pole multiplicities \(\mathsf U+\mathsf V\) and \(\mathsf P\).

Under simultaneous scaling of the transverse parameter and the \(v-1\) relative coordinates, the leading degree of the relative differential form is

\[
\boxed{
\mathsf E=(v-1)+\mathsf U+\mathsf V-\mathsf P.
}
\tag{10}
\]

Equivalently, the linear part of the vertex count cancels against the last term of (8), so

\[
\mathsf E
=\sum_{k=1}^{n-1}
\left(a_k^2+b_k^2+c_k^2+d_k^2+a_kb_k+c_kd_k\right)
+\mathsf U-\mathsf P.
\tag{11}
\]

This expression counts the numerator before taking any iterated or confluent residue. A derivative flag cannot simply discard one of its zeros: differentiating that numerator also changes the power contributed by the corresponding higher pole. Uniformly scaling the complete local arrangement retains the degree (10). For an isolated simple cycle, \(\mathsf P=n\), \(\mathsf U=2\), \(\mathsf V=0\), and \(\mathsf E=1\), recovering the known two-zero cancellation.

Nonnegative degree for every allowed critical configuration would have supplied a useful local route to removal, after controlling nested contact strata. That inequality is false. The [explicit count obstruction](macdonald-shared-cycle-count-obstruction-46.md) has \(n=88\), \(\ell=86\), \(N=170\), and \(v=169\), with

\[
\mathsf P=602,\qquad \mathsf U=5,\qquad
\mathsf V=425,\qquad \mathsf E=168+5+425-602=-4.
\tag{12}
\]

Every vertex is on an anchored monotone path, and all coincident vector zeros are counted. A negative degree is only a possible local scaling order; it is not a nonzero coefficient or an actual physical pole. The completed period can cancel its signed incidence contributions. The thermal analytic proof establishes exactly that assembled removability without requiring the false inequality. In particular, a choice of one spanning cycle and deletion of every other pole edge would change (7) and would not address the shared-vertex issue.

The original finite filter \(B_N(1-X_1/N^2)\), including its full quadratic degree and any finite marks, is holomorphic in the local coordinates and can only increase the vanishing degree. The complete abelian factor is a unit at this generic divisor, so full special-unitary division does not alter the local count. These facts preserve the original insertion and quotient. Completed removal follows from the analytic assembled-current argument, rather than from positivity of (10).
