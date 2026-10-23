# Exact nome flow and the first Schur boundary crossing

Date: 2026-10-23. The complete finite-variable Whittaker operator satisfies an exact differential identity in the nome. At the Hall point its first derivative is a single crossing of the Schur length boundary, with a rank-uniform sublinear bound in source degree. This is a possible starting point for a degree-sensitive continuation estimate; no such continuation to the physical nome is proved here. The derivation awaits separate review.

The entry was reread in full. The operator is the full $D_N$ of [the trace identity](one-nome-whittaker-trace-31.md), including the bottom-part norm factor. The [quadratic unweighted obstruction](one-nome-whittaker-norm-obstruction-32.md) is unchanged.

## Exact differential identity

To separate the nome $p$ from the power-sum variables, write $P_m$ for multiplication by the symmetric function $p_m$ and put

$$
c_m(p)=1-p^m,\qquad
L_m(p)=m c_m(p)\frac{\partial}{\partial p_m},\qquad
\beta_m(p)=\frac{p^{m-1}}{c_m(p)^2}.
\tag{1}
$$

The operator $L_m$ is the bilinear adjoint of $P_m$ for the stable Whittaker pairing. The claim is

$$
\boxed{
\frac{\partial D_N}{\partial p}
=\sum_{m\ge1}\beta_m(p)L_m(p)[P_m,D_N].}
\tag{2}
$$

This is a coefficientwise analytic identity on each fixed source degree for every fixed $N$ and $|p|<1$. Its right-hand side can involve higher degree blocks $D_N|_{\Lambda_{d+m}}$, even when the input has degree $d$.

To prove it, the derivative of the stable pairing is represented by

$$
S_p=-\sum_{m\ge1}\beta_m P_mL_m,
\qquad
\partial_p\langle F,G\rangle_p=\langle F,S_pG\rangle_p
\tag{3}
$$

for fixed symmetric polynomials $F,G$. The normalized finite pairing is integration against

$$
W_{N,p}(U)=\exp\left[-\sum_{m\ge1}
\frac{p^m}{m(1-p^m)}\bigl(|\operatorname{Tr}U^m|^2-1\bigr)\right].
$$

Consequently its derivative is

$$
\partial_p\mathcal T_{N,p}(F G^-)
=-\sum_{m\ge1}\beta_m
\left[\mathcal T_{N,p}((P_mF)(P_mG)^-)
-\mathcal T_{N,p}(F G^-)\right].
\tag{4}
$$

Here $G^-(U)=G(U^{-1})$, with no conjugation of its coefficients. The bound $|\operatorname{Tr}U^m|\le N$ and exponential decay of $\beta_m$ justify differentiation and summation on compact subsets of $|p|<1$.

Differentiating $\langle F,D_NG\rangle_p=\mathcal T_{N,p}(F G^-)$ and using (3)–(4) gives

$$
\partial_pD_N
=\sum_{m\ge1}\beta_m
\left(P_mL_mD_N-L_mD_NP_m+D_N\right).
\tag{5}
$$

Since $[L_m,P_m]=m c_m$, the difference between (5) and (2) is

$$
\left[\sum_{m\ge1}\beta_m(1-m c_m)\right]D_N=0.
$$

The last equality is the exact Lambert-series identity

$$
\sum_{m\ge1}\frac{p^{m-1}}{(1-p^m)^2}
=\sum_{m\ge1}\frac{m p^{m-1}}{1-p^m}.
\tag{6}
$$

Indeed, the coefficient of $p^{n-1}$ on either side is the divisor sum $\sum_{a\mid n}a$. The constant $-1$ in the adjoint character in (4) is necessary for this cancellation. Dropping it would produce a spurious scalar flow.

## First boundary crossing

At $p=0$, let $\Pi_N=D_N(0)$ be the Hall-orthogonal projection onto Schur functions with at most $N$ rows. Only $m=1$ survives in (2), so

$$
\boxed{
D_N'(0)=p_1^\perp[P_1,\Pi_N]
=p_1^\perp(1-\Pi_N)P_1\Pi_N.}
\tag{7}
$$

The second equality uses the fact that the span of Schur functions with more than $N$ rows is an ideal under multiplication by $p_1$. The crossing operator

$$
B_{N,d}=(1-\Pi_N)P_1\Pi_N|_{\Lambda_d}
$$

maps $s_\lambda$ with exactly $N$ rows to $s_{(\lambda,1)}$, and vanishes on the remaining Schur basis vectors. It is therefore a partial isometry. Since $\|p_1^\perp|_{\Lambda_{d+1}}\|=\sqrt{d+1}$ in the Hall norm,

$$
\boxed{\|D_N'(0)|_{\Lambda_d}\|_{\mathrm{Hall}}
\le\sqrt{d+1},\qquad D_N'(0)|_{\Lambda_d}=0\quad(d<N).}
\tag{8}
$$

A sharper bound follows by separating the removal of the newly added bottom box from the other removals. The first component is the identity on the length-$N$ source sector. Subtracting a full column $(1^N)$ identifies that sector with finite-variable Schur degree $n=d-N$. Under this identification the other component is a copy of the finite-variable adjoint of multiplication by $p_1$ in degree $n$. It has norm at most $\sqrt n$ by the stable Hall bound and at most $N$ by $|\operatorname{Tr}U|\le N$. The two output components have respectively $N$ and $N+1$ rows and are orthogonal. Thus

$$
\|D_N'(0)|_{\Lambda_d}\|_{\mathrm{Hall}}
\le\sqrt{1+\min\{d-N,N^2\}},\qquad d\ge N.
\tag{9}
$$

When $0\le n\le N$, the finite-variable cutoff removes no degree-$n$ Schur function, so the lowering norm is exactly $\sqrt n$. This gives the explicit fixed-excess law

$$
\boxed{\|D_N'(0)|_{\Lambda_{N+n}}\|_{\mathrm{Hall}}
=\sqrt{n+1}\qquad(0\le n\le N).}
\tag{10}
$$

Equation (8) identifies a boundary cancellation that a norm bound on the full Whittaker change-of-basis matrix would discard. It is an infinitesimal statement at the Hall point. Equation (2) is not a closed finite-degree evolution: its higher-mode terms couple to higher source degrees, and a useful bound for those complete commutators at the physical complex nome is still missing. Neither (8) nor a finite Taylor truncation proves the required $\kappa<7/6$ bound.

The complementary [Hardy cutoff estimate](one-nome-hardy-cutoff-33.md) quantifies determinant translation in a positive quadratic form, while [the complete-source filtration](one-nome-source-superhook-33.md) contracts a large set of source characters directly. The unresolved target remains the degree-damped operator or the remaining signed source trace at $\theta=1.3$.
