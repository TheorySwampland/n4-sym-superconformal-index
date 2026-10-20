# Exact rank-three Euler coefficient matrix

The accompanying [Sage script](ward_node_rank_three_probe.sage) computes the original node source \(P_{3,r}\) and enlarged source \(\Phi_{3,r}\) for \(0\le r\le4\), with both parameter degrees between zero and four. The [JSON output](ward_node_rank_three_probe.json) contains exact integer coefficient matrices. Absolute values are taken only after the complete Euler sum. The data are a finite rectangle of the two independent parameter series, not a full coefficient-norm estimate.

## Exact expansion

Let \(Z\) be the eigenvalue alphabet of \(U(N)\). The coefficient of \(q^a u^b\) in the node background is obtained from

\[
\operatorname{Sym}(q\,\operatorname{End}V)
\operatorname{Sym}(u\,\operatorname{End}V)
\Lambda(-qu\,\operatorname{End}V).
\]

More explicitly, it is

\[
\sum_{k=0}^{\min(a,b)}(-1)^k
\sum_{\substack{\lambda\vdash a-k,\ \mu\vdash b-k\\\nu\vdash k}}
s_\lambda(Z)s_\mu(Z)s_\nu(Z)\,
s_\lambda(Z^{-1})s_\mu(Z^{-1})s_{\nu'}(Z^{-1}).
\tag{1}
\]

Partitions vanishing in \(N\) variables are omitted. Multiplying by external Schur functions and applying finite-unitary Schur orthogonality evaluates every raw coefficient exactly.

The two normalized source factors are included before taking absolute values:

\[
s_\alpha[(1-u)Z],
\qquad
s_\beta[(1-q)Z^{-1}].
\tag{2}
\]

The script obtains their polynomial parameter coefficients by applying \(p_m\mapsto(1-t^m)p_m\) and converting back to the Schur basis. Thus (1)–(2) compute the full Euler matrix \(P_{N,r}\), rather than a positive-real specialization or a total-dimension proxy.

Finally,

\[
\Phi_N(F,G)=P_N(F,G)\prod_{i,j}(1-f_i g_j)
\]

is implemented by the exact inverse Cauchy expansion

\[
\prod_{i,j}(1-f_i g_j)
=\sum_\gamma(-1)^{|\gamma|}s_\gamma(F)s_{\gamma'}(G).
\tag{3}
\]

Littlewood–Richardson multiplication transfers (3) to the coefficient matrix without truncating the source degree.

## Output

The completed command was

```sh
sage research/n4-sym-index-dressed-entropy/work/ward_node_rank_three_probe.sage --rank 3 --marks 4 --degree 4 --output research/n4-sym-index-dressed-entropy/work/ward_node_rank_three_probe.json
```

At \(Q=U=1/2\), the numerical operator norms of the **truncated** coefficient-majorant matrices are:

| Mark degree \(r\) | \(P_{3,r}\) | \(\Phi_{3,r}\) |
| --- | ---: | ---: |
| 0 | 6.06640625 | 6.06640625 |
| 1 | 4.48437500 | 1.80078125 |
| 2 | 5.13383195 | 2.58656792 |
| 3 | 5.89961281 | 4.48707324 |
| 4 | 7.22921107 | 6.44080426 |

These numerical values are diagnostic lower estimates for the full norms. The exact rational majorant matrices, squared row-norm lower bounds, and squared Frobenius upper bounds for each truncated matrix are retained in the output. Values at \(Q=U=1/4,3/4,9/10,99/100\) are also recorded.

For every computed \(r=1,2,3,4\), the row–row entry

\[
(P_{3,r})_{(r),(r)}
\]

has the same coefficients throughout \(0\le\deg_q,\deg_u\le4\). This is finite evidence for a one-letter source recursion; it is not a proof of all-degree or all-\(r\) stability.

The enlarged matrix is zero at \(q=u=0\) for \(1\le r\le3\). At \(r=4\), its sole nonzero constant coefficient is \(-1\) at the column–column entry \(((1^4),(1^4))\), consistent with the first finite-rank determinant relation.

## Scope

The coefficient rectangle is exact. No rational reconstruction from that rectangle is asserted, and no conclusion about an asymptotic source base is drawn from four mark degrees. In particular, the data do not establish a subquadratic-rank background. They complement the exact rank-one formula, rank-two rational matrices, and fixed-rank all-degree bound developed separately in this batch.
