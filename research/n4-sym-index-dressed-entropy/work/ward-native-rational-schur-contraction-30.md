# Complete rational Schur contraction

Date: 2026-10-23. Kato's positivity theorem for Schur multiplication in the ordinary Hall–Littlewood $P$ basis closes the conditional bridge in the previous batch. Combined with the exact rectangular-complement formula for the finite adjoint, it proves nonnegative joint coefficients and a dimension bound for the complete rational thermal functional with arbitrary Schur-positive sources. Signed Schur conversion gives a mixed power-sum estimate with the symmetric-group centralizer factor and the natural $N^2$ binomial. The result is on the rational face $h=0$; it does not by itself supply a useful pressure bound for the complete fixed-radius geometric deformation. The new transfer and estimates await separate review.

## Primary positivity theorem and normalization

[Syu Kato, *Symmetric functions and Springer representations*, Corollary 2.39(2)](https://www.math.kyoto-u.ac.jp/~syuchan/gp.pdf#page=24) proves

$$
s_\alpha Q_\nu^\vee
\in\sum_\eta\mathbb Z_{\ge0}[u]Q_\eta^\vee.
\tag{1}
$$

The paper uses $q$ where (1) uses $u$. Its paragraph preceding equation (2.2), on PDF page 10, explicitly defines $Q_\nu^\vee$ as the ordinary Hall–Littlewood $P$ function, with $Q_\nu^\vee=b_\nu^{-1}Q_\nu$. The change of name avoids conflict with a projective-module notation. Thus (1) concerns exactly $P_\nu(X;0,u)$, with no inversion of the Hall parameter or extra partition-dependent factor. The result follows there from a filtration theorem for induced Springer modules. The paper is [arXiv:2011.08374](https://arxiv.org/abs/2011.08374), published in *Indagationes Mathematicae* 33 (2022), 255–278.

In the notation

$$
s_\alpha P_\nu
=\sum_\eta C_{\alpha,\nu}^{\eta}(u)P_\eta,
$$

the established conclusion is

$$
\boxed{C_{\alpha,\nu}^{\eta}(u)\in\mathbb Z_{\ge0}[u].}
\tag{2}
$$

Together with [the exact skew-duality reduction](ward-native-schur-skew-whittaker-reduction-29.md), this also proves Schur positivity of the standard coproduct skew $P_{\eta'/\nu'}(X;u,0)$. The newly defined skew family in Alexandersson–Uhlin is not needed for this implication.

## Finite adjoint

Restrict to $N$ variables. Specialization removes the terms with more than $N$ rows and preserves the other coefficients in (2). The finite normalized Hall Gram coefficient is

$$
g_{N,\nu}
=\frac{(u;u)_N}{\prod_{a\ge0}(u;u)_{m_a(\nu)}},
\tag{3}
$$

where the zero-part population $m_0=N-\ell(\nu)$ is retained. Let $M_F$ denote multiplication by $F$ and $M_F^{\dagger_N}$ its finite bilinear adjoint.

For a Schur shape $\alpha$ padded to $N$ rows, put $L=\alpha_1$ and

$$
\alpha^{\mathrm c}=(L-\alpha_N,\ldots,L-\alpha_1).
$$

The character identity $s_\alpha(Z^{-1})=(\det Z)^{-L}s_{\alpha^{\mathrm c}}(Z)$ and Hall determinant translation give the exact reverse entry

$$
\boxed{
(M_{s_\alpha}^{\dagger_N})_{\nu\eta}
=C_{\alpha^{\mathrm c},\eta}^{\nu+(L^N)}(u)
=C_{\alpha,\nu}^{\eta}(u)\frac{g_{N,\eta}}{g_{N,\nu}}
\in\mathbb Z_{\ge0}[u].
}
\tag{4}
$$

This proves positivity after the entire finite Gram ratio has been combined with the forward coefficient. The complement may have large degree, but (2) applies to every Schur shape. No degree restriction or missing last-row normalization remains.

For a finite Schur-positive polynomial $F=\sum_\alpha f_\alpha s_\alpha$, with $f_\alpha\ge0$, both $M_F$ and $M_F^{\dagger_N}$ consequently have nonnegative polynomial entries. Products of arbitrary Schur functions are included, either by matrix multiplication or by the Littlewood–Richardson rule.

## Complete rational thermal theorem

Use the exact rational functional

$$
\begin{aligned}
\mathcal R_N[F,G](q,u)
={}&\int_{U(N)}F(Z)G(Z^{-1})
\exp\left[\sum_{m\ge1}\frac{q^m+u^m-(qu)^m}{m}
p_m(Z)p_m(Z^{-1})\right]dU\\
={}&\sum_{\ell(\nu)\le N}
\frac{q^{|\nu|}}{(u;u)_{m_0(\nu)}}
\bigl(M_G^{\dagger_N}M_F\bigr)_{\nu\nu}.
\end{aligned}
\tag{5}
$$

The second expression is the full finite pairing and bath contraction from [the rational Pieri theorem](ward-native-rational-pieri-deformation-28.md). It is unchanged when the insertion is expanded in Schur functions. For finite Schur-positive $F,G$, (2) and (4) imply

$$
[q^a u^b]\mathcal R_N[F,G]\ge0.
\tag{6}
$$

At a fixed $q$ degree there are finitely many bath partitions, and every source multiplication has finite degree. Hence (6) is first an exact formal statement. If $F,G$ are homogeneous of unequal degree, the functional is zero.

Let $0<Q,U<1$. At real parameters the finite Hall pairing is a positive Hilbert pairing on the unitary torus. Schur-positive polynomials satisfy

$$
\|M_F\|\le\sup_{Z\in U(N)}|F(Z)|\le F(1^N),
\qquad
\|M_G\|\le G(1^N).
\tag{7}
$$

For each normalized Hall state, Cauchy–Schwarz and (7) bound the absolute diagonal entry in (5) by $F(1^N)G(1^N)$. The retained rational vacuum satisfies

$$
\mathcal R_N[1,1](Q,U)
\le\mathcal Z_{Q,U}
:=\frac1{(Q;Q)_\infty(U;U)_\infty}.
\tag{8}
$$

Using positivity (6) before identifying the coefficient norm with a real evaluation proves

$$
\boxed{
\|\mathcal R_N[F,G]\|_{Q,U}
=\mathcal R_N[F,G](Q,U)
\le\mathcal Z_{Q,U}F(1^N)G(1^N).
}
\tag{9}
$$

The result holds for every $N\ge1$, arbitrary finite Schur-positive sources, and every strict independent rational bidisk. It retains every bath partition and the entire finite pairing. It therefore applies beyond the accretive chamber of the rational Haar density.

## Signed source conversion

For an arbitrary finite symmetric polynomial $F=\sum_\lambda f_\lambda s_\lambda$, define

$$
\mathfrak d_N(F)=\sum_{\ell(\lambda)\le N}|f_\lambda|s_\lambda(1^N).
\tag{10}
$$

Bilinearity and (9) give

$$
\boxed{
\|\mathcal R_N[F,G]\|_{Q,U}
\le\mathcal Z_{Q,U}\mathfrak d_N(F)\mathfrak d_N(G).
}
\tag{11}
$$

This takes signs only after the complete rational Schur contraction. It does not assert coefficient positivity for signed sources; [the paired power-sum witness](ward-native-rational-cycle-witness-28.md) remains compatible with (11).

For a cycle partition $\gamma\vdash n$, Frobenius's formula gives

$$
p_\gamma=\sum_{\lambda\vdash n}\chi^\lambda(\gamma)s_\lambda,
\qquad
D_\gamma(N):=\mathfrak d_N(p_\gamma).
\tag{12}
$$

Character orthogonality and the ordinary Schur Cauchy identity imply

$$
\sum_{\lambda\vdash n}|\chi^\lambda(\gamma)|^2=z_\gamma,
\qquad
\sum_{\substack{\lambda\vdash n\\\ell(\lambda)\le N}}s_\lambda(1^N)^2
=\binom{N^2+n-1}{n}.
\tag{13}
$$

Applying finite Cauchy–Schwarz to (12) consequently gives

$$
D_\gamma(N)
\le\sqrt{z_\gamma\binom{N^2+n-1}{n}}.
\tag{14}
$$

For $\gamma,\delta\vdash n$, the complete mixed power-sum bound is therefore

$$
\boxed{
\|\mathcal R_N[p_\gamma,p_\delta]\|_{Q,U}
\le\mathcal Z_{Q,U}D_\gamma(N)D_\delta(N)
\le\mathcal Z_{Q,U}\sqrt{z_\gamma z_\delta}
\binom{N^2+n-1}{n}.
}
\tag{15}
$$

If the same extra first-mode source $p_1^r$ is present on both sides, Schur multiplication is positive and evaluation at $1^N$ gives

$$
\mathfrak d_N(p_1^r p_\gamma)\le N^rD_\gamma(N).
$$

Thus

$$
\boxed{
\|\mathcal R_N[p_1^r p_\gamma,p_1^r p_\delta]\|_{Q,U}
\le\mathcal Z_{Q,U}N^{2r}\sqrt{z_\gamma z_\delta}
\binom{N^2+n-1}{n}.
}
\tag{16}
$$

Equations (15)–(16) have the natural centralizer and $N^2$-dimensional binomial, rather than a source bound obtained from independently majorizing elementary Newton words.

## Exact single-cycle mass

For a single cycle of length $m$, the only nonzero characters are the hooks, with signs $(-1)^j$. Hence

$$
D_{(m)}(N)
=\sum_{j=0}^{\min(m-1,N-1)}s_{(m-j,1^j)}(1^N).
\tag{17}
$$

The elementary-complete Pieri rule gives the symmetric-function generating identity

$$
\left(\sum_{a\ge0}h_a t^a\right)
\left(\sum_{b\ge0}e_b t^b\right)
=1+2\sum_{m\ge1}t^m\sum_{j=0}^{m-1}s_{(m-j,1^j)}.
\tag{18}
$$

Each hook appears twice, including the row and column boundary terms. Evaluating (18) at $1^N$ proves

$$
\boxed{
\begin{aligned}
D_{(m)}(N)
&=\tfrac12[t^m]\left(\frac{1+t}{1-t}\right)^N\\
&=\sum_{j=1}^{\min(m,N)}2^{j-1}\binom Nj\binom{m-1}{j-1}.
\end{aligned}
}
\tag{19}
$$

For example $D_{(1)}=N$, $D_{(2)}=N^2$, and $D_{(3)}=N(2N^2+1)/3$. At fixed rank, $D_{(m)}(N)$ is a polynomial in $m$ of degree $N-1$ once $m\ge N$, with leading coefficient $2^{N-1}/(N-1)!$. This is a substantial improvement over the exponentially growing elementary-word conversion at fixed $N$.

The exact whole-source Cauchy and dual-Cauchy identities can now be used inside (9), because arbitrary Schur products have a complete rational bound. A useful estimate for the remaining geometric product still has to control its signed full sum at fixed $h$; (9), (15), and (19) do not infer subquadratic rank cost for that sum.
