# Shared boundary block for the first Hall current

The complete first-mode iterated commutator admits an exact block expansion in which each bottom-row lowering segment is closed by its adjacent positive-current segment. The original Leibniz factorial is retained, and no independent bottom-row matching count is introduced. The formula holds at every source degree and every rank \(N\geq2\). It removes only the bottom matching problem: the remaining gap trace has not been bounded, and no mixed-cycle or complete Schur-source estimate is claimed. This derivation awaits independent review.

## Native decomposition

Use the native finite \(q\)-Whittaker space and the gap operators of [the boundary-commutator note](ward-hall-native-boundary-commutator.md). Write

$$
\mathcal H_N=\mathcal G_{N-1}\otimes\ell^2(\mathbb Z_{\geq0}),
\qquad
L=L_{\mathrm g}+Nn_{\mathrm b},
\qquad
L_{\mathrm g}=\sum_{i=1}^{N-1}i n_i.
\tag{1}
$$

Here \(n_{\mathrm b}\) is the bottom-row occupation, \(S\) is its unilateral raising shift, and \(P_0=I-SS^\dagger\) is its vacuum projection. All gap operators commute with \(S,S^\dagger,P_0\). Set

$$
\begin{aligned}
b&=b_{N-1},
&
Q&=h^{n_{N-1}},
\\
B&=b_1^\dagger+\sum_{i=1}^{N-2}b_i b_{i+1}^\dagger,
&
M&=M_{p_1}=B+bS,
\\
A&=M^\dagger=B^\dagger+S^\dagger b^\dagger.
\end{aligned}
\tag{2}
$$

The sum in \(B\) is empty when \(N=2\). The native first-current identity is

$$
D_1:=[A,M]=P_0(1-hQ).
\tag{3}
$$

For \(s\geq0\), let

$$
D_s=\operatorname{ad}_A^s(M),
\qquad D_0=M.
\tag{4}
$$

Thus \(D_s\) has degree \(1-s\).

## Boundary coefficient

Define gap operators \(F_{s,j}\), for \(s\geq1\), by

$$
F_{1,0}=1-hQ,
\qquad
F_{s,j}=0\quad\text{if }j<0\text{ or }j>s-1,
\tag{5}
$$

and the recurrence

$$
\boxed{
F_{s+1,j}=[B^\dagger,F_{s,j}]-F_{s,j-1}b^\dagger.
}
\tag{6}
$$

Then

$$
\boxed{
D_s=\sum_{j=0}^{s-1}P_0(S^\dagger)^jF_{s,j},
\qquad s\geq1.
}
\tag{7}
$$

Indeed, (3) gives the initial case. For a gap operator \(F\), the relation \(S^\dagger P_0=0\) gives

$$
[A,P_0(S^\dagger)^jF]
=P_0(S^\dagger)^j[B^\dagger,F]
-P_0(S^\dagger)^{j+1}Fb^\dagger.
\tag{8}
$$

Substitution in (7) proves the recurrence and induction. Every nonzero \(F_{s,j}\) has gap degree \(Nj+1-s\).

For \(q\geq0\), define \(W_{q,d}\) by a commuting formal variable \(z\):

$$
(B+zb)^q=\sum_{d=0}^q z^dW_{q,d}.
\tag{9}
$$

Thus \(W_{0,0}=I\), coefficients outside \(0\leq d\leq q\) vanish, and

$$
W_{q+1,d}=BW_{q,d}+bW_{q,d-1},
\qquad
M^q=\sum_{d=0}^q S^dW_{q,d}.
\tag{10}
$$

No commutation of \(B\) and \(b\) is asserted. Every nonzero \(W_{q,d}\) has gap degree \(q-Nd\).

Define the gap block

$$
\boxed{
K_{s,q}=\sum_{j=0}^{\min(s-1,q)}F_{s,j}W_{q,j},
\qquad s\geq1,\quad q\geq0.
}
\tag{11}
$$

It has gap degree \(q+1-s\).

## Local bottom closure

Suppose \(n\geq1\), \(s_a\geq1\), \(q_a\geq0\), and
\(\sum_{a=1}^n(q_a+1-s_a)=0\). Then

$$
\boxed{
\operatorname{Tr}_{\mathcal H_N}
\left(u^L D_{s_1}M^{q_1}\cdots D_{s_n}M^{q_n}\right)
=
\operatorname{Tr}_{\mathcal G_{N-1}}
\left(u^{L_{\mathrm g}}K_{s_1,q_1}\cdots K_{s_n,q_n}\right).
}
\tag{12}
$$

To prove (12), expand each factor with (7) and (10). At every internal block boundary,

$$
P_0(S^\dagger)^jS^dP_0=\delta_{j,d}P_0.
\tag{13}
$$

For the last block, its bottom trace has the same effect:

$$
\operatorname{Tr}_{\ell^2(\mathbb Z_{\geq0})}
\left(u^{Nn_{\mathrm b}}P_0(S^\dagger)^jS^d\right)
=\delta_{j,d}.
\tag{14}
$$

Consequently the number \(d\) of bottom raises in each positive-current segment is forced to equal the number \(j\) of bottom lowers in its preceding \(D_s\). Summing the surviving gap operators gives precisely (11) and (12). In particular, the bottom trace contributes one, rather than a geometric partition factor.

## Complete first-mode assembly

For \(k\geq1\), let

$$
\mathfrak B_{1^k}=\operatorname{ad}_A^k(M^k),
\qquad
[t+1]_u=1+u+\cdots+u^t\quad(t\geq0).
\tag{15}
$$

The exact expansion is

$$
\boxed{
\begin{aligned}
\frac{1}{k!}\operatorname{Tr}_{\mathcal H_N}
\left(u^L\mathfrak B_{1^k}\right)
&=
\sum_{n=1}^k
\sum_{\substack{s_1,\ldots,s_n\geq1\\s_1+\cdots+s_n=k}}
\frac{1}{s_1!\cdots s_n!}
\\
&\quad\times
\sum_{\substack{q_1,\ldots,q_n\geq0\\q_1+\cdots+q_n=k-n}}
[q_n+1]_u
\operatorname{Tr}_{\mathcal G_{N-1}}
\left(u^{L_{\mathrm g}}
K_{s_1,q_1}\cdots K_{s_n,q_n}\right).
\end{aligned}
}
\tag{16}
$$

The derivation property first gives the ordered multinomial formula

$$
\frac{1}{k!}\mathfrak B_{1^k}
=
\sum_{\substack{t_1,\ldots,t_k\geq0\\t_1+\cdots+t_k=k}}
\frac{D_{t_1}\cdots D_{t_k}}{t_1!\cdots t_k!}.
\tag{17}
$$

For each summand, let \(s_1,\ldots,s_n\) be its positive derivative orders, in their original order. Its zero derivative orders form \(n+1\) runs, so its word is uniquely

$$
M^{a_0}D_{s_1}M^{a_1}\cdots D_{s_n}M^{a_n},
\qquad
a_0+\cdots+a_n=k-n.
\tag{18}
$$

Since \(M^{a_0}\) has degree \(a_0\), graded trace cyclicity yields

$$
\operatorname{Tr}\left(
u^L M^{a_0}D_{s_1}M^{a_1}\cdots D_{s_n}M^{a_n}
\right)
=u^{a_0}
\operatorname{Tr}\left(
u^L D_{s_1}M^{a_1}\cdots D_{s_n}M^{a_n+a_0}
\right).
\tag{19}
$$

Put \(q_j=a_j\) for \(j<n\) and \(q_n=a_n+a_0\). At fixed \(q_1,\ldots,q_n\), the possible values \(0\leq a_0\leq q_n\) sum the factor in (19) to \([q_n+1]_u\). This proves the right-hand side of (16) with its gap trace replaced by the left-hand side of (12). Applying (12) proves (16).

These identities may first be read for real \(0<h,u<1\), where the native adjoints are defined by the positive pairing and the fixed-degree trace expressions converge. Their formal coefficient interpretation follows from the same finite operator identities and the geometric occupation sums. No inverse power of \(u\) is introduced in (19).

## Scope of the reduction

Thermal cyclicity also gives

$$
\operatorname{Tr}\left(u^L\mathfrak B_{1^k}\right)
=(1-u)^k\operatorname{Tr}\left(u^L A^kM^k\right).
\tag{20}
$$

Thus (16) assembles the complete first-mode commutator appearing in the native source, with its \(k!\) centralizer already visible. Formula (16) retains both the derivative distribution and the bottom closure in a single ordered block structure. Taking separate absolute bounds before (13) would discard an exact constraint.

The gap factors in (16) can still interact across different blocks. No uniform joint coefficient estimate for their traces is proved here. In particular, (16) does not justify replacing those gap traces by independent occupation grids, and it does not establish the desired universal exponential source-degree bound. The scalar bath factor \((u^Nh;h)_\infty^{-1}\), the thermal source denominators, and all mixed cycles remain to be treated in a full-source estimate.

One elementary boundary identity has a wider scope. In the ordinary finite Macdonald torus pairing, wherever that pairing and its compressed polynomial adjoints are defined, put \(E_r=M_{e_r}\), \(S=E_N\), and \(P_0=I-SS^\dagger\). Rectangle multiplication is an isometry, so \(S^\dagger S=I\); the torus identity \(e_r(Z^{-1})=e_N(Z)^{-1}e_{N-r}(Z)\), followed by polynomial compression, gives \(E_r^\dagger=S^\dagger E_{N-r}\). Since the elementary multipliers commute with \(S\), one obtains \([S^\dagger,E_s]=S^\dagger E_sP_0\), and therefore

$$
[E_r^\dagger,E_s]=S^\dagger E_sP_0E_{N-r},
\qquad 0\leq r,s\leq N.
\tag{21}
$$

This algebraic extension does not extend the \(q\)-Whittaker local coefficient estimates, the native bath factorization, or the shared \(q\)-boson block formula (16) to parameters away from the \(q\)-Whittaker specialization.
