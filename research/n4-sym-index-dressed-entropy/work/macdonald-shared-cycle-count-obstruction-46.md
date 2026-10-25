# Shared-cycle obstruction to an unsigned Euler bound

Date: 2026-10-25. Batch 46, starting from baseline `91b79cd`. A concrete shared-vertex contact on \(C=1-pt^{\ell+1}z=0\) violates the proposed unsigned inequality
\((v-1)+U+V-P\ge0\), even when every occupied vertex lies on a valid critical cycle and the actual paired-vector zeros are counted with their full multiplicity. The example has
\[
n=88,\qquad \ell=86,\qquad N=170,\qquad v=169,
\]
and its exact counts are
\[
P=602,\qquad U=5,\qquad V=425,
\qquad (v-1)+U+V-P=-4.
\]

This is an obstruction to that count-based criterion, not an actual pole of the continued index. The companion [thermal analytic completion](macdonald-thermal-analytic-source-completion-46.md) proves that the whole divisor \(C\) is removable, including shared graphs and residue derivatives. Thus the completed cancellation cannot be deduced from a universally nonnegative total of these unsigned orders.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The exact local graph and scaling convention are those of the [shared-cycle local complex](macdonald-shared-cycle-local-complex-46.md). Everything below is a finite symbolic derivation; no numerical run, enumeration, or old computation is used.

## Actual local factor

At a generic point of \(C=0\), keep independent \(p,t,q\) and use balance to write

\[
z=p^{-1}t^{-(\ell+1)},\qquad
u=p^2qt^\ell.
\tag{1}
\]

A vertex has coordinate \(x=t^ip^r\), up to a common nonzero scale. For a pair of vertices, the actual scalar gamma factors give the following local list:

* A first-scalar pole from \((i,r)\) to \((i+1,r')\) when \(r'\ge r\).
* A third-scalar pole from an upper row to a row lower by \(\ell+1\), when \(r_{\mathrm{lower}}-r_{\mathrm{upper}}\ge-1\).
* A second-scalar zero between a lower row and a row higher by \(\ell\), when \(r_{\mathrm{upper}}-r_{\mathrm{lower}}\le1\).

All these zeros and poles are simple at generic \(p,t,q\). The full paired vector factor is

\[
\frac1{\Gamma_e(v;p,q)\Gamma_e(v^{-1};p,q)}
=-v^{-1}\theta(v;p)\theta(v;q).
\tag{2}
\]

Consequently every unordered pair in the same \(i\)-row contributes one vector zero. If its \(r\)-coordinates also coincide, it contributes a second zero. The example below retains both zeros for coincident labeled vertices; it does not count an unpaired vector pole.

Write \(n=\ell+2\). In the anchored representation, logical column \(k\) and Boolean state \((P,Z)\in\{0,1\}^2\) have coordinate

\[
(i,r)=(k-nZ,P-Z).
\tag{3}
\]

The anchor is state \(00\) at column zero, identified with state \(11\) at column \(n\). Scalar pole edges are precisely the monotone transitions between consecutive columns. The states \(00,10,01,11\) therefore have adjacency matrix

\[
\begin{pmatrix}
1&1&1&1\\
0&1&0&1\\
0&0&1&1\\
0&0&0&1
\end{pmatrix}.
\tag{4}
\]

Multiple labeled vertices can occupy one state. Those multiplicities matter both for the scalar edges and for the double vector zeros in (2).

## Explicit occupancy

Take \(n=88\), \(\ell=86\), \(N=170\). There is one anchor. Columns \(1,\ldots,35\) each contain a single vertex in state \(00\). Columns \(53,\ldots,87\) each contain a single vertex in state \(11\).

Columns \(36,\ldots,52\) contain only states \(00\) and \(10\), with multiplicities \((a_k,b_k)\) given by

| Column | Multiplicity \((a_k,b_k)\) |
| --- | --- |
| \(36\le k\le40\) | \((k-35,1)\) |
| \(41\le k\le44\) | \((5,k-39)\) |
| \(45\le k\le48\) | \((49-k,5)\) |
| \(49\le k\le52\) | \((1,53-k)\) |

Thus this block follows the unit-step rectangle

\[
(1,1)\longrightarrow(5,1)\longrightarrow(5,5)
\longrightarrow(1,5)\longrightarrow(1,1),
\tag{5}
\]

including the repeated final endpoint as a separate logical column. It has seventeen columns and

\[
\sum_{k=36}^{52}(a_k+b_k)=98.
\tag{6}
\]

The number of vertices in the contact component is therefore

\[
v=1+35+98+35=169.
\tag{7}
\]

The remaining rank-one spectator can be placed generically away from the contact. The long-cycle and size conditions hold:

\[
\ell=86>N/2=85,
\qquad v\le N=170<2n-4=172.
\tag{8}
\]

Every occupied vertex lies on a monotone \(00\)-to-\(11\) path. For a state-\(00\) vertex, stay in state \(00\) through that column and change both Boolean coordinates on the later edge into the singleton \(11\) suffix. For a state-\(10\) vertex, change the first Boolean coordinate before or at that column, stay in state \(10\), and change the second coordinate on entry into the suffix. All required states have positive multiplicity. A path chooses one labeled vertex at each column and closes at the anchor, so it is a simple critical cycle with exactly \(n=88\) edges.

There is exactly one third-scalar edge on each such path, at columns \(52\to53\); all other edges have first-scalar color. The total first-nome budget is one: it is spent either on the first-coordinate change along a first-scalar edge or on the closing-color transition. Thus every path has exactly the critical type required on \(C\). Their union is strongly connected through the anchor and includes every labeled vertex.

## Symbolic rectangle identity

For multiplicity pairs \(x=(a,b)\), define

\[
Q(x)=a^2+b^2+ab,
\qquad
H(x,x')=aa'+ab'+bb'.
\tag{9}
\]

The first is the vector-zero count plus the local vertex count; the second is the number of scalar pole edges between consecutive two-state columns.

For any closed multiplicity path \(x_0,\ldots,x_T=x_0\), a direct telescoping identity gives

\[
\begin{aligned}
\sum_{i=0}^{T-1}\bigl(Q(x_i)-H(x_i,x_{i+1})\bigr)
={}&\frac12\sum_{i=0}^{T-1}
\bigl((a_{i+1}-a_i)^2+(b_{i+1}-b_i)^2\bigr)\\
&-\sum_{i=0}^{T-1}a_i(b_{i+1}-b_i).
\end{aligned}
\tag{10}
\]

For the unit-step rectangle with corners \((1,1),(M,1),(M,M),(1,M)\), the first sum is \(2(M-1)\). The second is its oriented area \((M-1)^2\). Therefore the closed path has value

\[
(M-1)(3-M).
\tag{11}
\]

At \(M=5\), this is \(-8\). Including the repeated final endpoint in the sum of local \(Q\)'s adds \(Q(1,1)=3\), so the seventeen-column block obeys

\[
\sum Q(x_k)-\sum_{k=36}^{51}H(x_k,x_{k+1})=-5.
\tag{12}
\]

For completeness, the finite sums along the four sides of the rectangle give

\[
\sum a_k^2=\sum b_k^2=189,
\qquad \sum a_kb_k=145.
\]

Hence

\[
\sum Q(x_k)=523,
\qquad \sum_{k=36}^{51}H(x_k,x_{k+1})=528.
\tag{13}
\]

These identities follow from the four explicitly specified arithmetic progressions; they are not counts inferred from a numerical graph search.

## Complete local count

The seventy scalar edges outside the variable-multiplicity block each have multiplicity one: thirty-five along the prefix including its anchor edge, and thirty-five along the suffix including its return to the anchor. The edge into the block has two choices, and the edge out has two choices. Equation (13) consequently gives

\[
\boxed{P=70+2+528+2=602.}
\tag{14}
\]

The last two block columns are \((1,2)\) and \((1,1)\). The only second-scalar zeros come from the two-step logical pairs \(51\to53\) and \(52\to54\). They have multiplicities three and two respectively. In actual coordinates these are precisely row differences \(\ell=86\), and each first-nome difference is zero or one, so the factors in (1) are actual simple gamma zeros. Thus

\[
\boxed{U=3+2=5.}
\tag{15}
\]

At a block column with multiplicities \((a,b)\), the actual paired-vector contribution is

\[
a(a-1)+b(b-1)+ab=Q(a,b)-(a+b).
\tag{16}
\]

The first two terms retain the two vector zeros for each coincident unordered pair. All other columns have one vertex and contribute no vector zero. Equations (6) and (13) give

\[
\boxed{V=523-98=425.}
\tag{17}
\]

The contact fixes all \(v\) vertex ratios up to one common anchor, so its relative gauge codimension is \(v-1=168\). The resulting unsigned scaling degree is exactly

\[
\boxed{
E=(v-1)+U+V-P
=168+5+425-602=-4.
}
\tag{18}
\]

Equivalently, the rectangle's closed-path value \(-8\) acquires the finite boundary correction four. The correction consists of the repeated endpoint, the two entry choices, and the last-two-column zero count after the exit contribution cancels. This also follows directly from
\[
E=\sum Q-\sum H-(a_{36}+b_{36})+(a_{51}+b_{51})
=-5-2+3=-4.
\]

## Interpretation

Equation (18) disproves the proposed nonnegative unsigned Euler inequality under the stated occupancy, rank, and critical-path constraints. In particular, increasing the paired-vector count from one to two at coincident coordinates does not rescue that inequality; the example already uses the actual double zero.

A negative scaling degree is not a proof of a nonzero parameter residue. It permits a singular term in local power counting, but its coefficient can vanish when the meromorphic differential, its continued integration cycle, and the full sum of confluent residue flags are retained. The count also does not identify which derivatives survive those flags. Thus this note supplies no pole or entropy lower bound.

The [whole-germ analytic completion](macdonald-thermal-analytic-source-completion-46.md) proves actual removability of \(C\) by a different route, including every shared-vertex configuration and residue derivative. The explicit contact above explains why isolated-cycle zeros or one unsigned total cannot replace that completed analytic argument.
