# Finite physical insertion beyond the two-scalar face

Date: 2026-10-27. Batch 59. The [complete paired-current bound](scalar-full-face-complete-paired-bound-59.md) extends to any fixed finite degree of additional physical source, while retaining every paired degree and every order of the base two-scalar source. The quantitative loss grows with that additional degree. This supplies an exact interface with the original four-charge source, but does not control its quadratic additional-charge window.

## Balanced polynomial insertion

Use the face notation \(y=x^{-1}\), \(a=xu\), \(X=x^\ell\), and \(n+\ell=N\), with \(n\ge1\). Let \(\mathcal R_X\) be the full scalar and regular pair in the companion theorem, and define
\[
\mathcal T_n[O]
=\mathcal Z_n\left[
\operatorname{CT}_z
\prod_{i=1}^n\mathcal R_X(z/w_i)\,O(z,W)\right].
\tag{1}
\]
The complete base source is already in \(\mathcal Z_n\). Consider a balanced power-sum monomial
\[
O(z,W)=z^{|\mu|-|\lambda|}
p_\lambda(W)p_\mu(W^{-1}),
\qquad |\lambda|,|\mu|\le D.
\tag{2}
\]
Finite linear combinations are bounded by their coefficient mass. The center power in (2) is retained in (1); it is not discarded before projection.

Put \(|y|=t<1\), give the formal \(X\) powers weight \(L\ge1\), and give the auxiliary nome \(a\) coefficient weight \(r<1\). The subset-cell lemma in the companion proof uses
\[
G(r)=\prod_{j\ge1}\frac{1+r^j}{1-r^j}.
\tag{3}
\]
At Macdonald parameters \((q,t_{\rm Mac})=(a,a^2)\), each elementary-symmetric Pieri factor has coefficient norm at most \(G(r)^{2n}\), uniformly in the starting partition and in its size.

Newton's identities express \(p_j\) as a polynomial in \(e_1,\ldots,e_j\). Its coefficient mass is at most \(2^j-1\): the recurrence for that mass is bounded by \(A_j\le\sum_{i=1}^{j-1}A_i+j\), with \(A_1=1\). Each elementary product has total elementary degree \(j\), and at most \(j\) factors. Therefore the two power sums in (2) introduce at most \(2D\) extra vertical-strip operations, coefficient mass at most \(2^{2D}\), and at most \(n^{2D}\) choices of their rows. Their additional Pieri coefficient cost is at most \(G(r)^{4nD}\).

The base all-paired-degree proof is unchanged after those operations. For fixed initial and final partitions, the two finite negative vertices still have at most \(4^n\) chains on each side. If the positive-center vertex has degree \(b\) and the negative-center vertex has degree \(c\), the center constraint is
\[
b+|\mu|=c+|\lambda|.
\tag{4}
\]
Reindexing by the common final partition \(\nu\) changes the thermal factor to \(y^{|\nu|-|\mu|}\), with the harmless cost \(t^{-D}\). The factor \(X^{-c}\) has weight at most one. The same unrestricted sum over \(\lambda_0\subseteq\nu\) as in the companion proof is bounded by \((1-t)^{-2n}\).

Consequently, for example,
\[
\boxed{
\|\mathcal T_n[O]\|_{t,L,r}
\le
2^{2D}n^{2D}t^{-D}
32^nL^{2n}
G(r)^{14n+4nD+2}(1-t)^{-2n}.
}
\tag{5}
\]
Here the norm is taken after the complete signed Macdonald contraction, using the nonnegative nome expansions of its Pieri factors and the absolute weights of its scalar Laurent monomials. It is not a norm of the original gauge measure. For a finite sum of monomials (2), multiply the right side by its coefficient mass.

At the original scalar radius \(R=e^{\kappa/N^2}\), take \(t=R^{-1}\), \(L=R^\ell\), and recover \(a=xu\). A base-source prefix through degree \(K\) costs at most \((R/r)^K\). Optimization of \(r=e^{-\eta}\), using \(\log G(e^{-\eta})\le\pi^2/(3\eta)\), gives the nonsharp quantitative form
\[
\log\|y^{E_n}\mathcal T_n[O]\|_{R,\le K}
\le C_\kappa\left[
n\log(N+1)+D\log(N+1)
+n(D+1)+\sqrt{n(D+1)(K+1)}+\frac K{N^2}
\right].
\tag{6}
\]
Increasing the constant covers fixed small ranks. For fixed \(D\), \(n\le N\), and \(K=O(N^2)\), the logarithm is \(O_D(N\log N+N^{3/2})\). This remains a complete paired-current estimate and is uniform at zeros of the vacuum period.

## Exact physical-source interface

Restore the original four-variable source, with \(q=xuv/p\), and write
\[
h=u+\Delta h,
\qquad
\Delta h=
\frac{u+v-uv-p-q+pq}{(1-p)(1-q)}-u.
\tag{7}
\]
On the actual one-string configuration, let
\[
P_j^{\rm tot}
=P_j(W)+z^j\sum_{s=0}^{\ell-1}x^{sj}.
\]
The full physical source differs from the base face source by exactly
\[
\mathcal D
=\operatorname{PE}\left[
(1-x)\Delta h\{P_1^{\rm tot}P_{-1}^{\rm tot}-1\}
\right].
\tag{8}
\]
Both orientations of every interaction and the original SU subtraction are present. Equation (8) is applied before the center projection and before the signed core contraction.

One can organize this identity without changing the physical charge lattice. Decompose \(\Delta h=\sum_{d\ge1}\Delta h^{[d]}\) by its original positive transverse cost \(d\), after imposing \(q=xuv/p\). Introduce a bookkeeping marker \(\tau^d\) on each such homogeneous piece, with the same Adams rule \(\tau\mapsto\tau^j\) in mode \(j\). Setting \(\tau=1\) restores (8) exactly. This marker records which finite part of the deformation is being bounded; it is not a replacement physical fugacity or a new capture window.

The coefficient through marker degree \(D\) is a finite sum of balanced insertions (2) with \(|\lambda|,|\mu|\le D\), multiplied by finite original-charge coefficients. Every mode-\(j\) letter has transverse cost at least \(j\), so its positive gauge degree is at most that cost. The actual string factors have coefficient mass at most \(\ell\) in either orientation at fixed mode, up to their explicit scalar-radius weight. Thus at fixed \(D\) the additional coefficient mass is at most \(C_{D,\kappa}N^{2D}\). This adds only \(O_D(\log N)\) to (6), while preserving every original scalar power and every original charge relation.

Accordingly, any fixed finite additional physical transverse cost can be inserted into the complete face theorem without restoring a quadratic logarithmic cost. Multiplication by the exact one-string composition prefactor also preserves this conclusion, by the finite-product estimate in the companion theorem.

For the full four-charge target, however, the extra cost need not remain fixed: it can itself be of order \(N^2\). The bound (5) then has \(G(r)^{O(nD)}\), and (6) no longer gives \(o(N^2)\). Summing the whole deformation by an unsigned source norm has the same problem. This is a limitation of the proved estimate, not a demonstration that the physical four-source current has quadratic growth. The missing mechanism is a collective signed contraction of the additional source that avoids paying a separate rank-dependent Pieri cost for every added letter.
