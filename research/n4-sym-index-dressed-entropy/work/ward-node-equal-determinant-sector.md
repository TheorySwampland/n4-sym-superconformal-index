# Equal-determinant sector of the enlarged source

Date: 2026-10-20. The part of the total-homology Schur matrix in [the enlarged Littlewood source](ward-node-enlarged-littlewood-source.md) with equal determinant endpoint backgrounds satisfies a uniform \(8^r\) operator bound. This controls a restricted sector of formula (13), not the complete matrix. The derivation below has not received independent review.

## Sector

Let \(N\ge1\). In formula (13) of the source note, restrict the background labels to

\[
\eta=\zeta=(k^N),\qquad k\ge0.
\tag{1}
\]

Both background representations are \(\det^k\), so their diagonal tensor product is trivial. Consequently

\[
d_N((k^N),(k^N);\tau)
=
\begin{cases}
1,&\tau=(\varnothing,\varnothing),\\
0,&\text{otherwise}.
\end{cases}
\tag{2}
\]

Write \(T^{\mathrm{det}}_{N,r}(Q,U)\) for the nonnegative contribution of (1) to the total-homology matrix \(\widetilde\Phi_{N,r}(Q,U)\). Thus

\[
(T^{\mathrm{det}}_{N,r})_{\alpha\beta}
=
\sum_{\substack{k,\lambda,\mu\\
\tau_N(\lambda,\mu)=\varnothing\\
|\lambda|=|\mu|=kN+r}}
(QU)^{kN}
c_{(k^N),\alpha}^{\lambda}
c_{(k^N),\beta}^{\mu}.
\tag{3}
\]

For every \(0\le Q,U\le1\),

\[
\boxed{\quad
\|T^{\mathrm{det}}_{N,r}(Q,U)\|_{\mathrm{op}}
\le 8^r.
\quad}
\tag{4}
\]

The Hall inner product and Schur-orthonormal operator norm are the same as in the source note. No rank-dependent background is needed for (4).

## Empty endpoint classification

For a partition \(\chi\) with Durfee rank \(m\), define

\[
\begin{aligned}
\lambda_N(\chi)
&=(\chi_1,\ldots,\chi_m,
\underbrace{m,\ldots,m}_{N},
\chi_{m+1},\chi_{m+2},\ldots),\\
\mu_N(\chi)
&=((\chi^{\mathsf t})_1,\ldots,(\chi^{\mathsf t})_m,
\underbrace{m,\ldots,m}_{N},
(\chi^{\mathsf t})_{m+1},(\chi^{\mathsf t})_{m+2},\ldots).
\end{aligned}
\tag{5}
\]

For \(m=0\), these are both empty. The pairs whose modification endpoint is empty are exactly

\[
(\lambda,\mu)=(\lambda_N(\chi),\mu_N(\chi)).
\tag{6}
\]

They satisfy

\[
|\lambda|=|\mu|=|\chi|+mN,
\qquad i_N(\lambda,\mu)=|\chi|.
\tag{7}
\]

Here is a direct verification of completeness using the [general-linear Weyl modification rule of Sam–Snowden–Weyman, Section 5.4](https://arxiv.org/html/1209.3509#S5.SS4). Put \(a_i=\lambda_i^{\mathsf t}\), \(b_j=\mu_j^{\mathsf t}\), and introduce the strictly decreasing and strictly increasing sequences

\[
R_i=a_i-i,\qquad L_j=N-b_j+j-1.
\tag{8}
\]

The endpoint is empty exactly when these two sequences have no repeated value and their union, as a multiset, is

\[
\{-1,-2,\ldots\}\ \sqcup\ \{N,N+1,\ldots\}.
\tag{9}
\]

This is the vacuum sequence in the Weyl rule, with a common shift of all entries. Let \(m\) count the entries of \(R\) that are at least \(N\). There is no entry of \(R\) in the gap \(0,\ldots,N-1\), so

\[
a_i\ge N+i\quad(i\le m),
\qquad a_{m+1}\le m.
\tag{10}
\]

Define \(c_i=a_i-N\) for \(i\le m\) and \(c_i=a_i\) for \(i>m\). Then \(c=\chi^{\mathsf t}\) is a partition of Durfee rank \(m\), and \(\lambda=\lambda_N(\chi)\).

For conjugate partitions, the two beta sets

\[
\{c_i-i:i\ge1\},
\qquad
\{j-1-\chi_j:j\ge1\}
\tag{11}
\]

partition \(\mathbb Z\). The first \(m\) entries of the second set are negative and the remaining entries are nonnegative. Taking the complement of \(R\) inside (9) therefore determines

\[
b_j=
\begin{cases}
\chi_j+N,&j\le m,\\
\chi_j,&j>m.
\end{cases}
\tag{12}
\]

This is precisely \(\mu=\mu_N(\chi)\), proving completeness and uniqueness.

The sizes in (7) follow immediately. The homological degree can also be checked directly by rim strips. For nonempty \(\chi\), the required first strip has length

\[
\ell(\lambda)+\ell(\mu)-N-1
=N+\ell(\chi)+\chi_1-1.
\tag{13}
\]

This is the full outer rim length of each endpoint in (5). Removing both rims gives the pair (5) associated with the partition obtained from \(\chi\) by deleting its first row and first column. The homological increment is \(\chi_1+\ell(\chi)-1\), its first principal hook size. Repeating and summing the principal hook sizes proves \(i_N=|\chi|\).

## Source degree count

For a term in (3), equations (6)–(7) give

\[
r=|\chi|+(m-k)N.
\tag{14}
\]

The Littlewood–Richardson coefficients also require

\[
(k^N)\subseteq\lambda_N(\chi),
\qquad
(k^N)\subseteq\mu_N(\chi).
\tag{15}
\]

If \(k\le m\), equation (14) gives \(|\chi|\le r\).

If \(k>m\), containment forces \(N\le m\): otherwise row \(N\) of each endpoint lies in the inserted block of rows of length \(m\). Hence (15) implies

\[
\chi_N\ge k,\qquad(\chi^{\mathsf t})_N\ge k.
\tag{16}
\]

Besides its \(m\times m\) Durfee square, \(\chi\) therefore contains an \(N\times(k-m)\) rectangle to its right and a \((k-m)\times N\) rectangle below it. These three regions are disjoint. Thus

\[
|\chi|\ge m^2+2N(k-m),
\qquad
r=|\chi|-N(k-m)\ge\frac{|\chi|+m^2}{2}.
\tag{17}
\]

In both cases,

\[
|\chi|\le2r.
\tag{18}
\]

For fixed \(N,r,\chi\), equation (14) determines \(k\) uniquely. Consequently the number of nonzero candidate triples \((k,\lambda,\mu)\) is at most

\[
\sum_{s=0}^{2r}p(s)\le4^r.
\tag{19}
\]

For \(r\ge1\), the last inequality follows by counting partitions among compositions: \(p(s)\le2^{s-1}\) for \(s\ge1\), and \(1+\sum_{s=1}^{2r}2^{s-1}=2^{2r}\). For \(r=0\), only the empty partition and \(k=0\) survive.

## Rectangular skew estimate

Suppose \((k^N)\subseteq\lambda\), and let \(r=|\lambda|-kN\). Cut the skew diagram \(\lambda/(k^N)\) after row \(N\). Its top and bottom pieces, after translation, are the straight partitions

\[
\rho=(\lambda_1-k,\ldots,\lambda_N-k),
\qquad
\sigma=(\lambda_{N+1},\lambda_{N+2},\ldots).
\tag{20}
\]

There is a coefficientwise Schur inequality

\[
s_{\lambda/(k^N)}
\ \le_{\mathrm{Schur}}\
s_\rho s_\sigma.
\tag{21}
\]

To see it, take a Littlewood–Richardson tableau of \(\lambda/(k^N)\) of content \(\alpha\), read from right to left along each row and from top to bottom. Its restriction to the straight top shape \(\rho\) is a lattice tableau and is therefore the unique such tableau of content \(\rho\). Its restriction to the bottom shape \(\sigma\) is a semistandard tableau whose word, preceded by the top word, is lattice. Dropping the column inequalities across the cut leaves exactly the usual tensor-product Littlewood–Richardson tableau condition counted by \(c_{\rho,\sigma}^{\alpha}\). Restriction is injective, proving

\[
c_{(k^N),\alpha}^{\lambda}\le c_{\rho,\sigma}^{\alpha}.
\tag{22}
\]

Let \(v_{\lambda,k}\) be the vector with coordinates \(c_{(k^N),\alpha}^{\lambda}\), \(\alpha\vdash r\). The multiplication norm identity in the source note gives

\[
\|v_{\lambda,k}\|_2
\le \|s_\rho s_\sigma\|_{\mathrm{Hall}}
\le \|m_{|\rho|,|\sigma|}\|_{\mathrm{op}}
=\sqrt{\binom r{|\rho|}}
\le2^{r/2}.
\tag{23}
\]

Each summand in (3) is the outer product
\((QU)^{kN}v_{\lambda,k}v_{\mu,k}^{\mathsf T}\).
Its operator norm is at most \(2^r\). Summing at most \(4^r\) such terms proves (4). Keeping the partition count instead yields the sharper form

\[
\|T^{\mathrm{det}}_{N,r}(Q,U)\|_{\mathrm{op}}
\le 2^r\sum_{s=0}^{2r}p(s)
=2^r\exp(O(\sqrt r)).
\tag{24}
\]

## Rectangular example

Taking \(\chi=(m^m)\) gives

\[
\lambda=\mu=(m^{N+m}),\qquad
\tau_N(\lambda,\mu)=\varnothing,\qquad i_N=m^2.
\tag{25}
\]

For \(0\le k\le m\), the source degree is \(r=m^2+(m-k)N\). The skew Schur function is a single Schur function:

\[
s_{(m^{N+m})/(k^N)}
=s_{(m^m,(m-k)^N)}.
\tag{26}
\]

This follows from rectangular complement duality for Schur representations. The corresponding term of (3) therefore has multiplicity one and weight \((QU)^{kN}\). In particular \(k=m\) gives \(r=m^2\) and weight \((QU)^{mN}\). This family provides no obstruction to a universal source base.

## Scope

The estimate applies only to equal determinant backgrounds (1). Unequal determinant powers, general \(\eta,\zeta\), and the remaining diagonal branching multiplicities in formula (13) are outside this argument.

Applying the source note's Cauchy transfer to this sector alone would replace \(8^r\) by \(9^r\). This does not give a \(D=9\) bound for the complete normalized source and does not establish its physical consequence. The result isolates a uniformly controlled contribution to the stronger total-homology majorant.
