# Scalar support of the complete Green trace

Date: 2026-10-28. Fourth analytic batch. Status: exact support restriction and finite signed scalar-degree assembly, awaiting independent review. No new benchmark entropy rate is established here.

The original scalar prefix $a_1\le A$ only needs Green-polynomial degrees at most $A$, even when the Hall–Littlewood degree is $O(N^2)$ and $n(\lambda)$ is $O(N^3)$. A charge/Greene argument gives a stronger restriction on the Schur channels entering that prefix. For rectangular content with quadratic size and macroscopic length, it excludes every Schur channel with a submacroscopic number of rows.

The complete character signs, physical source, scalar denominator, and SU singlet factor remain assembled. A separate directed-flow formula bounds the scalar-degree coefficients without introducing a factor of $N!$. These statements constrain the surviving trace; they do not turn its signed character sum into a positive lower bound.

## Input and notation

The [unit entry](../ENTRY.md) and [current report](../output/report.md) were reread in full. The original problem and source convention are unchanged. The preceding shape proofs remain read-only inputs.

Use $q=xuv/p$, $f_m=x^m+g_m$, $g_m=(1-x^m)h_m$, and $G=\sum_mg_m/m$. The exact full-source Green expansion from [fifth-root-shape-bound.md](fifth-root-shape-bound.md) is

\[
I_N=(1-x)e^{-G}
\sum_{\ell(\lambda)\le N}
\frac{1}{b_\lambda(x)(x;x)_{N-\ell(\lambda)}}
\sum_{\nu\vdash D}\frac{X_\nu^\lambda(x)^2}{z_\nu}g_\nu,
\qquad D=|\lambda|,
\tag{1}
\]

where

\[
Q'_\lambda=
\sum_{\mu\vdash D}K_{\mu\lambda}(x)s_\mu
=\sum_{\nu\vdash D}X_\nu^\lambda(x)\frac{p_\nu}{z_\nu},
\qquad
X_\nu^\lambda=\sum_\mu K_{\mu\lambda}\chi^\mu(\nu).
\tag{2}
\]

The $K_{\mu\lambda}$ have nonnegative coefficients and count semistandard tableaux of shape $\mu$, content $\lambda$, by charge. This is the standard Lascoux–Schützenberger theorem, with a proof in [Nelsen–Ram, Theorem 4.12](https://arxiv.org/pdf/math/0401298#page=32). The charge-subword convention used below is stated explicitly in [Bandlow–Morse, Section 2.2](https://dmtcs.episciences.org/2860/pdf#page=5).

Let $\operatorname{val}_x F$ be the smallest scalar degree of a nonzero polynomial $F$, with value $+\infty$ for zero. Trailing zeros in partitions are allowed. Dominance is denoted by $\mu\succeq\lambda$.

## A transport lower bound for charge

For $\lambda,\mu\vdash D$, define an integer transport cost

\[
V_\lambda(\mu)=
\min\left\{
\sum_{j,i}z_{ji}^2:
z_{ji}\in\mathbb Z_{\ge0},\quad
\sum_i z_{ji}=\lambda'_j,\quad
\sum_j z_{ji}=\mu_i
\right\}.
\tag{3}
\]

The matrix has $\lambda_1$ rows and may have $\ell(\lambda)$ columns padded by zeros. When $K_{\mu\lambda}\ne0$, $\ell(\mu)\le\ell(\lambda)$, so this padding is sufficient. Every feasible matrix has total entry sum $D$, and consequently $V_\lambda(\mu)-D$ is a nonnegative even integer.

The new support bound is

\[
\boxed{
\operatorname{val}_x K_{\mu\lambda}(x)
\ge\mathcal E_\lambda(\mu):=
\frac{V_\lambda(\mu)-D}{2}.}
\tag{4}
\]

Only a lower bound is asserted. The integer optimization need not equal the actual minimum tableau charge.

### Standard word

First consider a permutation word $w$ of length $d$, with insertion shape $\nu$. Its charge labels satisfy $c_1=0$ and

\[
c_i=c_{i-1}+\mathbf1\{i\text{ is to the right of }i-1\}.
\]

Each constant-label class is a decreasing subsequence. If $d_r$ is the number of letters with charge label $r$, any union of $a$ increasing subsequences meets this class in at most $\min(a,d_r)$ positions. Greene's theorem identifies the largest such union with $\sum_{i\le a}\nu_i$. Therefore

\[
\nu\preceq(d^\downarrow)',
\tag{5}
\]

where $d^\downarrow$ is the decreasing rearrangement of the nonzero $d_r$.

Rearrangement minimizes $\sum_r r d_r$ by assigning the largest classes the smallest labels. Convexity under dominance then gives

\[
\operatorname{charge}(w)=\sum_r r d_r
\ge n(d^\downarrow)
\ge n(\nu')
=\frac{\sum_i\nu_i^2-d}{2}.
\tag{6}
\]

Here $n(\gamma)=\sum_i(i-1)\gamma_i$. The version of [Greene's theorem](https://scholarship.haverford.edu/mathematics_facpubs/172/) used in (5) is its standard word form: row partial sums of the insertion shape are the maximal cardinalities of unions of disjoint weakly increasing subsequences. The rest of (6) is the displayed elementary rearrangement argument.

### Charge subword

Take a tableau $T$ of shape $\mu$ and content $\lambda$. Its reading word decomposes into $k=\lambda_1$ standard charge subwords of lengths

\[
\lambda'_1,\ldots,\lambda'_k.
\]

Let their insertion shapes be $\nu^{(1)},\ldots,\nu^{(k)}$. Charge is additive over these subwords, so (6) gives

\[
\operatorname{charge}(T)
\ge\frac12\left(\sum_{j,i}(\nu_i^{(j)})^2-D\right).
\tag{7}
\]

Every increasing-subsequence family of the complete word restricts to such a family in each charge subword. A second application of Greene therefore shows

\[
\mu\preceq S,
\qquad S_i=\sum_j\nu_i^{(j)}.
\tag{8}
\]

The integer matrix $z_{ji}=\nu_i^{(j)}$ has row sums $\lambda'_j$ and column sums $S_i$. Integer majorization transforms $S$ to $\mu$ by successive unit transfers from a larger column sum to a smaller one, with column permutations if needed. Such a transfer can be realized without increasing the square cost: if column $a$ has larger sum than column $b$, some row has $z_{ja}>z_{jb}$; moving one unit in that row changes the cost by

\[
(z_{ja}-1)^2+(z_{jb}+1)^2-z_{ja}^2-z_{jb}^2
=2(z_{jb}-z_{ja}+1)\le0.
\]

This keeps every row sum and nonnegativity. After the transfers, the matrix is feasible for (3), proving

\[
V_\lambda(\mu)\le\sum_{j,i}(\nu_i^{(j)})^2.
\]

Combine with (7), then use the positive tableau formula for $K$, to obtain (4).

## Explicit row barrier

Assume $D>0$ in this section. The empty partition has zero transport cost and is retained with its usual vacuum contribution.

For an integer $k\ge1$, put

\[
\Phi_k(m)=\sum_{a\ge1}(m-ak)_+,
\qquad E_k(\mu)=\sum_i\Phi_k(\mu_i).
\tag{9}
\]

If $m=kq+r$, $0\le r<k$, then $\Phi_k(m)=k\binom q2+qr$. A column with sum $m$ distributed among $k$ integer entries has minimum square cost $kq^2+r(2q+1)$. Thus (3) implies

\[
\boxed{
\operatorname{val}_x K_{\mu\lambda}(x)
\ge\mathcal E_\lambda(\mu)
\ge E_{\lambda_1}(\mu)
\ge\frac12\left(\frac{\|\mu\|_2^2}{\lambda_1}-D\right).}
\tag{10}
\]

The final expression is only a convenient relaxed bound; $E_k$ itself is nonnegative and integral.

For rectangular content $\lambda=(k^L)$, the row constraints in (3) do not increase the columnwise minimum. To realize every column's balanced entries, write $\mu_i=kq_i+r_i$, put $q_i$ in all $k$ entries of that column, and place its $r_i$ extra units successively around a cyclic list of the $k$ rows. The total number of extras is divisible by $k$ because $D=kL$, so each row receives the same total. Its row sum is exactly $L$. Hence

\[
\boxed{
\mathcal E_{(k^L)}(\mu)=E_k(\mu).}
\tag{11}
\]

This is equality of the transport bound with its explicit formula, not a claim that every such bound is attained by a tableau.

One endpoint is sharp for arbitrary content. For $\mu=(D)$, the unique tableau has charge $\sum_j\binom{\lambda'_j}{2}=n(\lambda)$. The transport matrix has one column and gives the same value. Thus (4) recovers the exact identity $K_{(D),\lambda}=x^{n(\lambda)}$, including its cubic scalar order for dense rectangular content.

## Directed flow and a second support bound

Let $L=\ell(\lambda)$ and $R=L(L-1)/2$. The standard raising-operator identity is

\[
Q'_\lambda=
\prod_{1\le i<j\le L}(1-xR_{ij})^{-1}s_\lambda.
\tag{12}
\]

The operators act on formal composition labels before Schur straightening. This interpretation is essential; see the group-algebra formulation in [Désarménien–Leclerc–Thibon, Sections 2–3](https://www.mat.univie.ac.at/~slc/s/s32leclerc.pdf#page=3).

A nonnegative flow $F=(F_{ij})_{i<j}$ contributes degree $|F|=\sum_{i<j}F_{ij}$ and the generalized Schur function with label

\[
\lambda+\operatorname{div}F,
\qquad
(\operatorname{div}F)_i=
\sum_{j>i}F_{ij}-\sum_{j<i}F_{ji}.
\tag{13}
\]

Straightening gives zero or one Schur function with sign $\varepsilon(F)\in\{-1,1\}$. Consequently

\[
\boxed{
[x^r]K_{\mu\lambda}(x)
=\sum_{\substack{|F|=r\\\operatorname{straight}(\lambda+\operatorname{div}F)=\mu}}
\varepsilon(F).}
\tag{14}
\]

All cancellations in (14) remain part of the formula. Positivity of the final Kostka coefficient does not make the individual flows positive.

Put $\rho=(L-1,L-2,\ldots,0)$. If a flow straightens to $\mu$, then $\lambda+\operatorname{div}F+\rho$ is a permutation of $\mu+\rho$. Pairing two sorted vectors minimizes their $\ell^1$ distance, so

\[
\|\mu-\lambda\|_1
\le\|\operatorname{div}F\|_1\le2|F|.
\]

Thus a second exact restriction is

\[
\operatorname{val}_xK_{\mu\lambda}(x)
\ge\frac12\|\mu-\lambda\|_1.
\tag{15}
\]

The usable lower bound below is

\[
e_\lambda(\mu)=
\max\left\{\mathcal E_\lambda(\mu),
\tfrac12\|\mu-\lambda\|_1\right\}.
\tag{16}
\]

## Coefficientwise flow bound

For $k_{\mu r}=[x^r]K_{\mu\lambda}$, summing (14) over final partitions gives

\[
\boxed{
\sum_\mu k_{\mu r}\le f_R(r),
\qquad
\sum_{r\ge0}f_R(r)z^r=(1-z)^{-R}.}
\tag{17}
\]

For $R=0$, use $f_0(0)=1$ and $f_0(r)=0$ for $r>0$. Otherwise $f_R(r)=\binom{r+R-1}{R-1}$. Every flow has a unique straightening outcome, so no factor of $L!$ is needed in (17).

Write $X_\nu^\lambda(x)=\sum_r A_r(\nu)x^r$. Symmetric-group character orthogonality gives

\[
\sum_{\nu\vdash D}\frac{|A_r(\nu)|^2}{z_\nu}
=\sum_\mu k_{\mu r}^2\le f_R(r)^2.
\]

For a scalar polynomial, let $\operatorname{abs}_x$ replace each coefficient by its absolute value. Cauchy–Schwarz in the cycle type then proves the coefficientwise majorant

\[
\boxed{
\sum_{\nu\vdash D}\frac{\operatorname{abs}_x(X_\nu^\lambda(x)^2)}{z_\nu}
\preceq(1-x)^{-2R}=(1-x)^{-L(L-1)}.}
\tag{18}
\]

Indeed, the scalar coefficient of degree $a$ on the left is at most

\[
\sum_{r+s=a}
\sum_\nu\frac{|A_r(\nu)A_s(\nu)|}{z_\nu}
\le\sum_{r+s=a}f_R(r)f_R(s).
\]

In particular,

\[
\boxed{
\sum_{\nu\vdash D}\frac{\|[x^{\le A}]X_\nu^\lambda(x)^2\|_1}{z_\nu}
\le\binom{A+L(L-1)}{L(L-1)}.}
\tag{19}
\]

The bound depends on the actual scalar budget $A$, not on the full possible degree $2n(\lambda)$. At $A=O(N^2)$ it has an explicit quadratic logarithmic cost. It is not claimed to be subquadratic.

## Exact original scalar-prefix assembly

Define the full signed source character

\[
\mathcal C_{\mu\omega}(g)
=\sum_{\nu\vdash D}
\frac{\chi^\mu(\nu)\chi^\omega(\nu)}{z_\nu}g_\nu.
\tag{20}
\]

This retains every Adams mode allowed by $D$ and its complete physical expansion. The singlet exponential in (1) is still outside (20) and is not discarded.

Let $\mathsf P_{A,H_0}$ project onto original charges with $0\le a_1\le A$ and $0\le b+c+d\le H_0$. Every factor other than the Green polynomials in (1) has nonnegative scalar exponents in the original chamber. Also $\mathcal C_{\mu\omega}(g)$ starts at transverse degree $D$. Therefore

\[
\boxed{
\begin{aligned}
\mathsf P_{A,H_0}I_N
=\mathsf P_{A,H_0}\Bigg[
&(1-x)e^{-G}
\sum_{\substack{\ell(\lambda)\le N\\D\le H_0}}
\frac1{b_\lambda(x)(x;x)_{N-\ell(\lambda)}}\\
&\times\sum_{\substack{\mu,\omega\vdash D\\
e_\lambda(\mu)+e_\lambda(\omega)\le A}}
[x^{\le A}]\!\left(K_{\mu\lambda}(x)K_{\omega\lambda}(x)\right)
\mathcal C_{\mu\omega}(g)
\Bigg].
\end{aligned}}
\tag{21}
\]

Here $[x^{\le A}]$ denotes polynomial truncation rather than a single coefficient. Formula (21) is an exact identity for all sufficiently specified finite prefixes; no asymptotic error or saddle assumption is used. It includes the entire scalar denominator and the original SU convolution.

The source's nonnegative scalar support is the only scalar minimum used to remove pairs in (21). There is no replacement of $\mathcal C_{\mu\omega}(g)$ by its value at a root or by a positive character count. More refined source minima can be kept within the same formula, but a transverse specialization cannot supply them for the original four-charge array.

For rectangular $\lambda=(k^L)$, $D=kL$, the relaxed last bound in (10) gives the necessary coupled condition

\[
\boxed{
L\left(\frac1{\ell(\mu)}+\frac1{\ell(\omega)}\right)
\le2+\frac{2A}{D}.}
\tag{22}
\]

Each individual channel has $\ell(\mu)\ge LD/(D+2A)$. In a diagonal channel $\mu=\omega$, the stronger restriction is

\[
\boxed{\ell(\mu)\ge\frac{LD}{D+A}.}
\tag{23}
\]

For example, with $L=N$, $D=dN^2+o(N^2)$, and the benchmark scalar prefix $A=(5+o(1))N^2$, every diagonal Schur channel in (21) has

\[
\frac{\ell(\mu)}N\ge\frac{d}{d+5}+o(1).
\]

This excludes all submacroscopic-row channels for every fixed $d>0$, even though the unrestricted Schur expansion permits the one-row channel at scalar degree $n(\lambda)=\Theta(N^3)$.

## Scope

The new mechanism is scalar localization inside the complete Green trace. It replaces a cubic possible scalar degree by an exact quadratic flow packet and imposes transport restrictions on its Schur channels. The restriction is stronger than only recording $K_{\mu\lambda}(0)=\delta_{\mu\lambda}$ or bounding the full unweighted Kostka matrix at $x=1$.

The remaining packet can still contain exponentially many flows and large signed character contributions. Neither (19) nor the support condition (22) proves that its completed original coefficient norm is below gravity. The actual source convolution in (21), rather than an isolated Green coefficient or an unsigned transport count, remains the object that must be estimated.

No finite-rank numerical experiment, optimization, independent review, or edit to the preceding shape proofs was performed. The standard charge, Greene, and raising-operator identities are cited as inputs; the transport bound, its explicit rectangular form, the scalar flow majorant, and their original-coefficient assembly are the deductions of this note.
