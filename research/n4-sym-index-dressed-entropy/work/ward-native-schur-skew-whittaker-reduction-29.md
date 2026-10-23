# Schur multiplication and the coproduct Whittaker skew

Date: 2026-10-23. The rational Hall–Littlewood Schur-source positivity problem has an exact reformulation as Schur positivity of the standard coproduct skew $q$-Whittaker polynomial. The finite adjoint introduces no additional positivity question: it is another forward Schur coefficient after a rectangular complement. These are algebraic reductions. The required general positivity statement is not proved here, and finite positive examples do not establish it. The derivation awaits separate review.

## Forward coefficient

Use the ordinary Hall–Littlewood bases $P_\nu(X;0,u)$ and $Q_\nu=b_\nu P_\nu$, dual for

$$
\langle p_\gamma,p_\delta\rangle_{0,u}
=\delta_{\gamma\delta}z_\gamma
\prod_{j\in\gamma}(1-u^j)^{-1}.
\tag{1}
$$

Define the complete Schur multiplication coefficient by

$$
s_\alpha P_\nu
=\sum_\eta C_{\alpha,\nu}^{\eta}(u)P_\eta.
\tag{2}
$$

Let $Q_{\eta/\nu}$ denote the standard coproduct skew, equivalently characterized by

$$
\langle Q_{\eta/\nu},F\rangle_{0,u}
=\langle Q_\eta,FP_\nu\rangle_{0,u}.
\tag{3}
$$

Writing $\langle\ ,\ \rangle_{\rm Hall}$ for the ordinary Schur-orthonormal pairing, equations (1)–(3) give

$$
C_{\alpha,\nu}^{\eta}(u)
=\left\langle Q_{\eta/\nu}\!\left[\frac X{1-u};0,u\right],s_\alpha(X)\right\rangle_{\rm Hall}.
\tag{4}
$$

The skew Macdonald duality map is $\omega_{0,u}p_m=(-1)^{m-1}p_m/(1-u^m)$ and sends $Q_{\eta/\nu}(0,u)$ to the standard coproduct skew $P_{\eta'/\nu'}(u,0)$. Since $\omega_{0,u}=\omega\circ[X\mapsto X/(1-u)]$, (4) becomes the exact identity

$$
\boxed{
C_{\alpha,\nu}^{\eta}(u)
=[s_{\alpha'}]P_{\eta'/\nu'}(X;u,0).
}
\tag{5}
$$

Thus nonnegativity in $\mathbb Z_{\ge0}[u]$ of every Schur multiplication entry is precisely Schur positivity of this standard coproduct skew Whittaker family. Equation (5) specifies the normalization and the skew operation; a theorem for a differently defined skew family cannot be substituted without an identification proof.

## Finite reverse coefficient

Fix rank $N$, pad $\alpha$ to $N$ rows, and put $L=\alpha_1$. Let

$$
\alpha^{\mathrm c}=(L-\alpha_N,L-\alpha_{N-1},\ldots,L-\alpha_1).
\tag{6}
$$

On the unitary torus, the exact character identity is

$$
s_\alpha(Z^{-1})=(\det Z)^{-L}s_{\alpha^{\mathrm c}}(Z).
\tag{7}
$$

For the normalized finite Hall pairing, multiplication by $s_\alpha(Z^{-1})$ is the bilinear adjoint of multiplication by $s_\alpha(Z)$. Hall–Littlewood determinant translation gives

$$
P_{\nu+(L^N)}(Z;0,u)=(\det Z)^L P_\nu(Z;0,u).
\tag{8}
$$

Combining (2), (7), and (8) proves

$$
\boxed{
(M_{s_\alpha}^{\dagger_N})_{\nu\eta}
=C_{\alpha^{\mathrm c},\eta}^{\nu+(L^N)}(u)
=C_{\alpha,\nu}^{\eta}(u)\frac{g_{N,\eta}}{g_{N,\nu}}.
}
\tag{9}
$$

Here $g_{N,\nu}=(u;u)_N/\prod_{a\ge0}(u;u)_{m_a(\nu)}$ includes the zero-part population. Formula (9) does not estimate a rational Gram ratio separately. It identifies the entire finite reverse coefficient with a forward coefficient of another ordinary Schur function.

Consequently a proof of nonnegativity for all forward coefficients in (5) would immediately give it for every finite reverse matrix, including the last-row boundary. The finite complement may have degree $NL-|\alpha|$; a degreewise estimate for a fixed small Schur shape alone is insufficient for this implication.

## Exact small source

The elementary Jacobi–Trudi identity $s_{21}=e_2e_1-e_3$, combined with the positive finite strip formulas in [the rational Pieri contraction](ward-native-rational-pieri-deformation-28.md), gives at rank four

$$
\begin{aligned}
s_{21}P_1
={}&P_{31}+(1+u)P_{22}+(1+u)^2P_{211}\\
&+(u+2u^2+2u^3+2u^4+u^5)P_{1111}.
\end{aligned}
\tag{10}
$$

The reverse coefficients for these four endpoints, with the bath $\nu=(1,0,0,0)$, are respectively

$$
1+u+u^2,\qquad
1+u+u^2,\qquad
1+3u+4u^2+3u^3+u^4,\qquad
u+u^2.
\tag{11}
$$

These are finite exact examples of the signed determinant recombination. They support trying (5) as a general route, but establish no arbitrary-shape positivity theorem.

## Source distinction and conditional consequence

[Alexandersson–Uhlin, §5](https://alco.centre-mersenne.org/item/10.5802/alco.123.pdf) defines a skew specialized nonsymmetric Macdonald family by coinversion-free fillings and proves its Schur positivity. That paper does not identify the new skew family with the standard coproduct skew in (3)–(5). Its theorem is therefore not an established bridge for the present multiplication coefficients.

If the needed positivity in (5) is proved, (9) and the complete rational occupation trace would imply, for arbitrary Schur functions and their products,

$$
\|\mathcal R_N[F,G]\|_{Q,U}
\le\frac{F(1^N)G(1^N)}{(Q;Q)_\infty(U;U)_\infty},
\tag{12}
$$

by the same real-positive Hilbert pairing argument used for elementary and complete products. This would allow complete Cauchy and dual-Cauchy source expansions before signed power-sum conversion. Equation (12) is conditional here. Even with it, a useful fixed-radius geometric continuation still needs a signed bound for the full infinite product; generic absolute Cauchy products can themselves have quadratic rank pressure.
