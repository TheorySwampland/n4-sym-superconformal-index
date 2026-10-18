# All-character bound for a two-row spectral projector

Every Macdonald spectral projector with at most two rows satisfies an all-character bound with a universal exponential character-tail base. The bound has no loss in the total degree other than a quadratic polynomial in the character-tail size. The proof expands each local skew Macdonald polynomial into products of two row generators before taking absolute values. Its Pochhammer factors have a fixed number of segments, so no parameter-dependent constant is raised to the skew degree. Parameter exchange gives the same result for at most two columns. These deductions are new exploration and await independent review.

## Statement

Fix $1/2\le Q,U<1$ and assume

$$
Q^m\ne U^n\qquad(m,n\ge1).
\tag{1}
$$

The auxiliary quadratic-irrational radial ratios used elsewhere satisfy (1), but no quantitative Diophantine estimate is needed here. Let $\lambda,\mu\vdash d$, $d\ge1$, and write

$$
\mu=(d-b,\tau),\qquad |\tau|=b,
\qquad
Y_{\mu,\lambda}
=\operatorname{Tr}_{\Lambda_d}(\mathsf K_\mu\Pi_\lambda).
$$

There is a finite $C(Q,U)$, independent of $d,b,\lambda,\mu$, such that on $|q|=Q$, $|u|=U$,

$$
\boxed{
|Y_{\mu,\lambda}(q,u)|
\le C(Q,U)(b+1)^2\,6^b f^\tau
\quad
\text{if }\ell(\lambda)\le2\text{ or }\lambda_1\le2.
}
\tag{2}
$$

Take $f^\varnothing=1$. At $b=0$, the contracted trace is exactly one. Since $f^\tau\le f^\mu$, equation (2) also implies the corresponding bound with $f^\mu$, but the smaller tail dimension is retained throughout the proof.

The statement concerns individual meromorphic projectors on an auxiliary torus. It gives no holomorphic coefficient estimate for a partial spectral sum. Shapes with Durfee side two and arbitrarily long rows and columns are not covered merely by having Durfee side two.

## Normalization

Put $t=u^{-1}$, $T=|t|=U^{-1}\le2$, and use ordinary Macdonald functions with

$$
A=\frac{1-t}{1-q},\qquad
\langle p_\nu,p_\nu\rangle_{q,t}
=\frac{z_\nu}{p_\nu[A]},
\qquad
Q_\eta=b_\eta P_\eta,
\qquad
\langle P_\eta,P_\eta\rangle_{q,t}=b_\eta^{-1}.
\tag{3}
$$

The scalar product is bilinear, with no complex conjugation. The ordinary-to-modified plethystic transformation is diagonal on power sums, so it preserves the contracted projector trace. In this convention,

$$
Y_{\mu,\lambda}
=b_\lambda
\langle P_\lambda,\mathsf K_\mu P_\lambda\rangle_{q,t}.
\tag{4}
$$

Write

$$
\beta_m=\frac{(t;q)_m}{(q;q)_m},\qquad
g_m=Q_{(m)},\qquad m\ge0.
\tag{5}
$$

The empty convention is $P_\varnothing=Q_\varnothing=g_0=1$ and $b_\varnothing=\beta_0=1$. In particular, a generator with subscript zero does not carry an extra factor $1-t$.

For a partition $(a,b)$ with $a\ge b\ge0$, the cell product gives

$$
\boxed{
b_{(a,b)}
=\beta_{a-b}\beta_b
\frac{(t^2q^{a-b};q)_b}
{(tq^{a-b+1};q)_b}.
}
\tag{6}
$$

Indeed, the bottom row and the part of the first row beyond column $b$ give the two $\beta$ factors; the first $b$ cells in the top row have leg one and give the last quotient.

For a fixed positive modulus $V$ with $VQ^j\ne1$ for all relevant $j\ge0$, every segment $(zq^k;q)_m$, $|z|=V$, is bounded above and away from zero uniformly in $k,m$ and both parameter phases. For example, use

$$
\prod_{j\ge0}\min\{1,|1-VQ^j|\}
\le |(zq^k;q)_m|
\le\prod_{j\ge0}(1+VQ^j).
\tag{7}
$$

The products are positive and finite. For the segments below, only the fixed initial moduli $Q,T,T^2,T^{-1}$ and their $Q$-shifts occur. Consequently (1), (5), and (6) imply

$$
\boxed{
C_*^{-1}\le |\beta_m|\le C_* ,\qquad
C_*^{-1}\le |b_{(a,b)}|\le C_* ,
}
\tag{8}
$$

uniformly over all indices. Here and below $C_*$ can increase by a fixed factor depending on $Q,U$, but its number of occurrences does not grow with a degree. For two-row shapes, (8) only needs the exclusions $TQ^j\ne1$ and $T^2Q^j\ne1$.

## Row product and two-row inverse

For $\ell,m\ge0$, the row-product coefficients are

$$
P_{(\ell)}P_{(m)}
=\sum_{j=0}^{\min(\ell,m)}
L_{\ell,m,j}P_{(\ell+m-j,j)},
\tag{9}
$$

$$
\boxed{
L_{\ell,m,j}
=\frac{\beta_{\ell-j}\beta_{m-j}\beta_j}
{\beta_\ell\beta_m}
\frac{(t^2q^{\ell+m-2j};q)_j}
{(tq^{\ell+m-2j+1};q)_j}.
}
\tag{10}
$$

This is the ordinary horizontal Pieri formula in the row case. It also follows directly from [Rogers' linearization formula, reproduced as equation (A.12) by Guo and Schlosser](https://link.springer.com/article/10.1007/s00365-020-09524-z#EquA12): in two variables, $P_{(a,b)}(x,y)=(xy)^bP_{(a-b)}(x,y)$, and the continuous $q$-ultraspherical polynomial is $\beta_m(xy)^{-m/2}P_{(m)}(x,y)$. Substitution and cancellation give (10). The horizontal-strip support of the row Pieri rule shows that (9) is an identity of stable symmetric functions, not only a two-variable identity. Equations (7)–(8) give

$$
|L_{\ell,m,j}|\le C_*
\tag{11}
$$

uniformly in every index.

The inverse needed below is the stable two-row formula of [Jing and Józefiak, equations (1)–(2)](https://fpsac-archive.github.io/FPSAC92/POSTERS/Jing_proc.pdf). For $a\ge b\ge0$, put $p=a-b$. Then

$$
\boxed{
Q_{(a,b)}
=\sum_{j=0}^b A_j^{(p)}g_{a+j}g_{b-j},
\qquad A_0^{(p)}=1,
}
\tag{12}
$$

and, for $j\ge1$,

$$
\boxed{
A_j^{(p)}
=t^j\frac{(t^{-1};q)_j}{(q;q)_j}
\frac{(q^{p+1};q)_{j-1}(1-q^{p+2j})}
{(tq^{p+1};q)_j}.
}
\tag{13}
$$

The expression has no singular factor $1-q^p$, so it includes $a=b$. For $b=0$, (12) reads $Q_{(a)}=g_ag_0$. These are finite rational identities and continue to $t=u^{-1}$ without any contour interpretation. Equations (7) and (13) imply

$$
\boxed{|A_j^{(p)}|\le C_*T^j}
\tag{14}
$$

uniformly in $p,j$. Thus the local inverse has a permitted universal cost $2^j$; it is not asserted to have a polynomial bound in $j$.

## Local skew expansion

Define skew $P$ by

$$
P_\lambda[X+Y]
=\sum_\kappa P_\kappa[X]P_{\lambda/\kappa}[Y].
\tag{15}
$$

Let $f^\lambda_{\kappa\eta}(q,t)$ denote the coefficient of $P_\lambda$ in $P_\kappa P_\eta$, to distinguish it from tableau dimensions. Adjointness of multiplication and coproduct in (3) gives

$$
P_{\lambda/\kappa}
=\frac{b_\kappa}{b_\lambda}
\sum_\eta f^\lambda_{\kappa\eta}(q,t)Q_\eta.
\tag{16}
$$

Only $\eta\subseteq\lambda$ contributes. In particular, when $\lambda$ has at most two rows, every $\eta$ in (16) has at most two rows.

Write

$$
\lambda=(A,B),\qquad \kappa=(C,D)\subseteq\lambda,
\qquad
\alpha=A-C,\quad\beta=B-D,\quad n=\alpha+\beta,
\quad p=C-D,
$$

and set

$$
k_0=\max(0,B-C),\qquad k_1=\min(\alpha,\beta).
$$

For $\eta=(n-k,k)$, rectangle translation in two variables and (9) give

$$
f^\lambda_{\kappa,(n-k,k)}
=L_{p,n-2k,\beta-k}
\quad(k_0\le k\le k_1),
\tag{17}
$$

and zero outside this interval. Indeed, the product after removing $(xy)^{D+k}$ has row degrees $p,n-2k$, and its second row has length $\beta-k$. The three conditions $0\le\beta-k\le\min(p,n-2k)$ are exactly the stated interval. A coefficient of a shape with at most two rows is preserved by two-variable specialization, because all shapes with more rows vanish and the remaining Macdonald polynomials form a basis.

Combining (12), (16), and (17) gives the explicit stable expansion

$$
\boxed{
P_{\lambda/\kappa}
=\frac{b_\kappa}{b_\lambda}
\sum_{k=k_0}^{k_1}L_{p,n-2k,\beta-k}
\sum_{i=0}^k A_i^{(n-2k)}
g_{n-k+i}g_{k-i}.
}
\tag{18}
$$

Every summand has exactly two row-generator slots, with total degree $n$; a slot of degree zero is allowed. Define $M_{\lambda/\kappa}$ as the sum of the absolute scalar coefficients in this displayed, uncombined expansion. Since $k_1\le\lfloor n/2\rfloor$, equations (8), (11), and (14) imply

$$
\begin{aligned}
M_{\lambda/\kappa}
&\le C_*\sum_{k=0}^{K}\sum_{i=0}^kT^i
=C_*T^K\sum_{h=0}^K(h+1)T^{-h}\\
&\le\frac{C_*T^K}{(1-T^{-1})^2},
\qquad K=\lfloor n/2\rfloor.
\end{aligned}
$$

The geometric prefactor depends only on the fixed torus, so

$$
\boxed{M_{\lambda/\kappa}\le C_*T^{\lfloor n/2\rfloor}\le C_*2^{n/2}.}
\tag{19}
$$

The norm factors and the two product formulas use a fixed number of Pochhammer segments per summand. The coefficient sum in (19) therefore introduces neither a parameter-dependent exponential in $n$ nor a degree exponent depending on $n$.

## Character contraction of two row products

Let $\theta$ be an ordinary or skew character of degree $n$, with dimension $f^\theta$. From the generating function $\sum_{m\ge0}g_mz^m=\operatorname{Exp}[AXz]$ and (3),

$$
\boxed{
\langle g_ag_b,\mathsf K_\theta g_cg_e\rangle_{q,t}
=[x_1^ax_2^by_1^cy_2^e]
s_\theta[A(x_1+x_2)(y_1+y_2)]
}
\tag{20}
$$

when $a+b=c+e=n$. This retains the contracted character before estimating coefficients.

The first-row Schur specialization estimate of [ward-boundary-projector.md](ward-boundary-projector.md#schur-estimate-by-the-first-row) implies, for every partition $\eta$,

$$
|s_\eta[A]|
\le C_*3^{|\eta|}f^\eta,
\tag{21}
$$

including the empty partition after enlarging $C_*$. Decompose the alphabet in (20) into the four alphabets $Ax_iy_j$. For a fixed degree allocation $(n_{11},n_{12},n_{21},n_{22})$, the iterated Littlewood–Richardson expansion and (21) bound its coefficient by

$$
C_*^4\,3^n
\sum_{\eta_{ij}\vdash n_{ij}}
c^\theta_{\eta_{11},\eta_{12},\eta_{21},\eta_{22}}
\prod_{i,j}f^{\eta_{ij}}
=C_*^4\,3^n f^\theta.
\tag{22}
$$

The equality is the dimension identity for restriction of the character $\theta$ to the corresponding Young subgroup. It also holds for skew characters, which are genuine representations. There are only four specialization prefactors, regardless of $n$.

With the four margins $a,b,c,e$ fixed, a nonnegative $2\times2$ degree array is determined by $n_{11}$, so at most $n+1$ arrays contribute. Equations (20)–(22) give

$$
\boxed{
|\langle g_ag_b,\mathsf K_\theta g_cg_e\rangle_{q,t}|
\le C_*(n+1)3^n f^\theta.
}
\tag{23}
$$

Apply (23) to the two copies of (18), use (19), and include the norm ratio from (8). The resulting local estimate is

$$
\boxed{
\left|\frac{b_\lambda}{b_\kappa}
\langle P_{\lambda/\kappa},
\mathsf K_\theta P_{\lambda/\kappa}\rangle_{q,t}\right|
\le C_*(n+1)6^n f^\theta.
}
\tag{24}
$$

This bound is independent of the total degrees of $\lambda$ and $\kappa$.

## Induced character and Bernstein assembly

For any degree-$n$ character $\theta$ and $N=d-n\ge0$, coproduct adjointness gives the exact induced-character identity

$$
\boxed{
\operatorname{Tr}(\mathsf K_{h_Ns_\theta}\Pi_\lambda)
=\sum_{\substack{\kappa\subseteq\lambda\\|\kappa|=N}}
\frac{b_\lambda}{b_\kappa}
\langle P_{\lambda/\kappa},
\mathsf K_\theta P_{\lambda/\kappa}\rangle_{q,t}.
}
\tag{25}
$$

For a direct normalization check, expand the bidegree-$(N,n)$ coproduct in the power basis. Choosing an $n$-element invariant subset of a permutation amounts to choosing whole cycles, with the binomial multiplicities appearing in both the induced character and the coproduct. The identity $z_{\rho\cup\sigma}=\binom{a(\rho)+a(\sigma)}{a(\sigma)}z_\rho z_\sigma$ gives precisely one such binomial after the scalar product. Expanding the first tensor factor in the orthogonal $P_\kappa$ basis contributes its norm $b_\kappa^{-1}$; equation (4) supplies $b_\lambda$. This proves (25) without a changed scalar product.

For a two-row $\lambda$, at most $n+1$ inner shapes have $|\lambda/\kappa|=n$, since the numbers removed from the two rows sum to $n$. Equation (24) therefore gives

$$
|\operatorname{Tr}(\mathsf K_{h_Ns_\theta}\Pi_\lambda)|
\le C_*(n+1)^2\,6^n f^\theta.
\tag{26}
$$

Now apply the stable Bernstein identity

$$
s_{(d-b,\tau)}
=\sum_{j\ge0}(-1)^j h_{d-b+j}s_{\tau/(1^j)}.
\tag{27}
$$

For a nonzero term, $n=b-j$ and $f^{\tau/(1^j)}\le f^\tau$ by the standard-tableau deletion injection. Using (26), enlarging $(n+1)^2$ to $(b+1)^2$, and summing $\sum_{j\ge0}6^{b-j}\le(6/5)6^b$ proves (2) for two-row spectral shapes.

## Lower Durfee and parameter exchange

No equality of the Durfee sides of $\kappa$ and $\lambda$ was used. If $\kappa$ is a row, a hook with second row one, or the empty partition, formulas (6), (16), and (18) remain valid with zero parts and the conventions following (5). For $n=0$, the only term in (18) is $g_0g_0=1$. For $\kappa=\varnothing$, (16) reduces to $P_\lambda=Q_\lambda/b_\lambda$ before (12) is applied.

In the common-rank centering of [ward-super-projector.md](ward-super-projector.md), take $r=2$. Every shape in this proof has no cell below its second row, so $\operatorname{south}_2(\lambda)=\operatorname{south}_2(\kappa)=0$, including lower-Durfee $\kappa$. Thus $\bar b_\kappa=b_\kappa$ here; replacing this common-rank convention by a rank-one south count for a hook-shaped $\kappa$ would introduce an artificial factor. The direct uniform bound (8) is sufficient for every norm ratio actually used.

Finally, modified Macdonald parameter symmetry gives

$$
Y_{\mu,\lambda}(q,u)
=Y_{\mu,\lambda'}(u,q).
$$

Applying the two-row result with the parameters exchanged proves (2) for two-column spectral shapes. Condition (1) supplies the exchanged radial exclusions, and $Q^{-1}\le2$ keeps the same universal base $6$.

## Spectral-sector consequence

There are $O(d+1)$ two-row or two-column shapes in degree $d$. At fixed strict grand-fugacity and tangential radii, the Ward eigenvalues are uniformly bounded over spectral shapes. Hence their absolute spectral contribution is bounded on the auxiliary torus by

$$
C_*(d+1)(b+1)^2\,6^b f^\tau
\le C_*p(d)\,6^b f^\tau,
\tag{28}
$$

after enlarging the prefactor, since $b\le d$ and every fixed polynomial is bounded by a constant times $p(d)$. This settles this spectral sector only. It neither extends to all Durfee-two shapes nor provides a base uniform in arbitrary spectral Durfee size.
