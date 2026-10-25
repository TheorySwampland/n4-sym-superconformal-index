# Exact wall recombination by a heat-conjugated projection

Date: 2026-10-25. Batch 46, baseline `91b79cd`. The exploration entry was reread in full. This note recombines the rank-$N$ bulk and its entire escaped wall by one finite-degree $q$-Whittaker projection. Conjugating that projection by the complete physical heat operator gives an exact projection after bath integration. On the full $24N^2$ physical jet, its matrices have denominators depending only on $p$, with no interior Gaussian covariance denominator. The correction to the pure projection is an off-diagonal operator whose square is zero.

This is an exact finite representation of the joint expression. It does not bound the norm of the resulting oblique projection or prove a new suppressed sector interval.

## Pure wall as one projection

Fix $m,N\ge1$, $0<|p|<1$, and $d=mN$. Work after the ordinary Hall involution in both external alphabets. Use the conventions

$$
P_\lambda^{\mathrm W}(X;p)=P_\lambda(X;p,0),\qquad
Q_\lambda^{\mathrm W}=b_\lambda(p)P_\lambda^{\mathrm W},\qquad
b_\lambda(p)^{-1}=\prod_{i\ge1}\phi_{\lambda_i-\lambda_{i+1}}(p),
\quad \phi_h(p)=(p;p)_h.
\tag{1}
$$

The exact pure kernel is

$$
\mathcal K_{m,N}^{0}(X,Y)
=\sum_{\sigma_1\le m}
b_{(m^N,\sigma)}(p)
P_{(m^N,\sigma)}^{\mathrm W}(X;p)
P_\sigma^{\mathrm W}(Y;p).
\tag{2}
$$

Let $\mathcal U_{m,N}^{0}$ be its unrestricted Bernstein extension from [batch 45](global-fredholm-bath-integrated-bulk-45.md). Its rank-$N$ representation is

$$
\begin{aligned}
\mathcal U_{m,N}^{0}(X,Y)
={}&\phi_\infty(p)^{N-1}
\int_{U(N)}\det(Z)^{-m}T_p(Z)\\
&\quad\times
\exp\sum_{r\ge1}
\frac{X_r[Y_r+p_r(Z)]-Y_rp_{-r}(Z)}{r(1-p^r)}\,dZ,
\end{aligned}
\tag{3}
$$

where $X_r=p_r(X)$, $Y_r=p_r(Y)$, and

$$
T_p(Z)=\prod_{i\ne j}\prod_{\ell\ge1}(1-p^\ell z_i/z_j).
$$

The normalized finite-$N$ functional in (3) has mass one.

Let $\mathsf P_m$ denote the stable $q$-Whittaker bilinear orthogonal projection in the $X$ alphabet onto the span of $P_\lambda^{\mathrm W}$ with $\lambda_1\le m$. The exact identity is

$$
\boxed{
\mathcal K_{m,N}^{0}=\mathsf P_m\mathcal U_{m,N}^{0}.
}
\tag{4}
$$

This projects the complete extended kernel at once; it does not estimate separate escaped counts.

To prove (4), use the Macdonald Cauchy expansion in the $X$ alphabet:

$$
\exp\sum_{r\ge1}\frac{X_r[Y_r+p_r(Z)]}{r(1-p^r)}
=\sum_\lambda P_\lambda^{\mathrm W}(X;p)
Q_\lambda^{\mathrm W}(Y+Z;p).
\tag{5}
$$

For a retained shape $\lambda_1\le m$, branch the second factor as

$$
Q_\lambda^{\mathrm W}(Y+Z)
=\sum_\sigma Q_{\lambda/\sigma}^{\mathrm W}(Z)
Q_\sigma^{\mathrm W}(Y).
\tag{6}
$$

Each of the $N$ one-variable branching steps is a horizontal strip of at most $m$ boxes. Consequently the positive $Z$ degree in (6) is at most $mN$. The remaining vertex in (3),
$\exp[-\sum_rY_rp_{-r}(Z)/(r(1-p^r))]$, has nonpositive $Z$ degree. Center invariance of $T_p$ and the charge $\det(Z)^{-m}$ force the positive degree to be exactly $mN$ and the negative vertex to contribute its constant term.

Equality in the horizontal-strip bound forces
$\lambda=(m^N,\sigma)$, with $\sigma_1\le m$, and

$$
Q_{(m^N,\sigma)/\sigma}^{\mathrm W}(Z;p)
=\frac{\det(Z)^m}{\phi_{m-\sigma_1}(p)}.
\tag{7}
$$

After the normalized finite-$N$ integral, the retained coefficient is therefore
$P_{(m^N,\sigma)}^{\mathrm W}(X)Q_\sigma^{\mathrm W}(Y)/\phi_{m-\sigma_1}$.
Since $b_{(m^N,\sigma)}=b_\sigma/\phi_{m-\sigma_1}$, this is precisely (2). No positivity or real-$p$ specialization is used.

## Explicit finite Gram matrix

On homogeneous degree $h$, let

$$
\mathsf D_h=\Psi_{1-p^r}\big|_{\Lambda_h}.
\tag{8}
$$

In the normalized power-sum basis it is diagonal with entries
$\prod_i(1-p^{\nu_i})$. It represents the stable $q$-Whittaker bilinear scalar product relative to the ordinary Hall scalar product.

Let $S_{m,h}$ be the coordinate inclusion of the ordinary Schur functions with $\lambda_1\le m$ into $\Lambda_h$, and define

$$
G_{m,h}=S_{m,h}^{T}\mathsf D_hS_{m,h}.
\tag{9}
$$

The range spanned by those Schur functions is also the range spanned by the corresponding $P_\lambda^{\mathrm W}$. This follows from triangularity in dominance order: a shape dominated by $\lambda$ cannot have first part larger than $\lambda_1$.

The projection in (4) is explicitly

$$
\boxed{
\mathsf P_{m,h}
=S_{m,h}G_{m,h}^{-1}S_{m,h}^{T}\mathsf D_h.
}
\tag{10}
$$

The transpose in (9)–(10) is bilinear, not Hermitian. In particular, this is generally an oblique projection in the ordinary Hermitian Hall norm.

The restricted transition from Schur functions to monic $q$-Whittaker functions is unit triangular. Their stable bilinear norms are $b_\lambda^{-1}$, so

$$
\boxed{
\det G_{m,h}
=\prod_{\substack{\lambda\vdash h\\\lambda_1\le m}}
b_\lambda(p)^{-1}
=\prod_{\substack{\lambda\vdash h\\\lambda_1\le m}}
\prod_i\phi_{\lambda_i-\lambda_{i+1}}(p)\ne0.
}
\tag{11}
$$

Thus every matrix in (10) is defined for $|p|<1$. Its denominator factors depend only on $p$. In particular, none is the physical covariance
$(1-a_r(x))^2-\delta_r(x)[\delta_r(x)+\eta_r]$ that appeared after the unrestricted Gaussian contraction.

## Projection after the complete self heat

Retain the actual physical source

$$
\delta_r(x)=(1-p^r)
\left[\frac{1-x^{3r}/p^r}{(1-x^r)^3}-1\right],
\qquad
\mathsf H_\delta(x)
=\exp\left[-\sum_{r\ge1}r\delta_r(x)
\partial_{X_r}\partial_{Y_r}\right].
\tag{12}
$$

This is the full self multiplier, not its lowest physical term. Let

$$
\mathcal U(x)=\mathsf H_\delta(x)\mathcal U^0,
\qquad
\mathcal C(x)=\mathsf H_\delta(x)\mathcal K^0.
\tag{13}
$$

The first kernel is the already bath-integrated rank-$N$ expression; the second is the actual complete projected kernel. Define

$$
\mathsf P_{m,\delta}(x)
=\mathsf H_\delta(x)\mathsf P_m\mathsf H_\delta(x)^{-1}.
\tag{14}
$$

Then the exact joint identity is

$$
\boxed{
\mathcal C(x)=\mathsf P_{m,\delta}(x)\mathcal U(x),
\qquad
\mathsf P_{m,\delta}(x)^2=\mathsf P_{m,\delta}(x).
}
\tag{15}
$$

Equivalently, the full escaped correction is
$(1-\mathsf P_{m,\delta})\mathcal U$. Equation (15) groups the entire correction before the two copies of the kernel are paired. It does not separately bound the singular unrestricted bulk value.

There is a further useful algebraic restriction. Ordinary power-sum differentiation sends a Schur function to a signed sum of smaller Schur shapes. It therefore preserves the subspace of first row at most $m$. Both $\mathsf H_\delta$ and its inverse preserve the range of $\mathsf P_m$. Consequently

$$
\mathsf P_m\mathsf P_{m,\delta}=\mathsf P_{m,\delta},
\qquad
\mathsf P_{m,\delta}\mathsf P_m=\mathsf P_m.
\tag{16}
$$

In particular,

$$
\boxed{
\mathsf L_{m,\delta}:=\mathsf P_{m,\delta}-\mathsf P_m,
\qquad
\mathsf L_{m,\delta}
=\mathsf P_m\mathsf L_{m,\delta}(1-\mathsf P_m),
\qquad
\mathsf L_{m,\delta}^{,2}=0.
}
\tag{17}
$$

This does not mean that $\mathsf L_{m,\delta}$ contains only the first physical degree. It contains the complete heat action; its square vanishes because it maps the complementary space into the invariant range and vanishes on that range.

Relative to the bilinear decomposition into the range and kernel of $\mathsf P_m$, write

$$
\mathsf H_\delta=
\begin{pmatrix}H_{11}&H_{12}\\0&H_{22}\end{pmatrix}.
$$

Equation (14) becomes the finite block identity

$$
\boxed{
\mathsf P_{m,\delta}
=\begin{pmatrix}I&-H_{12}H_{22}^{-1}\\0&0\end{pmatrix}.
}
\tag{18}
$$

At bounded external degree, $H_{22}$ is identity plus a degree-lowering nilpotent matrix. Its inverse is a finite polynomial. It introduces no new physical denominator.

## Exact finite physical truncation

Set $D=24N^2$, $J=D-d$, and suppose $m\le24N$. A kernel block has external degrees $(d+j,j)$. A physical coefficient of degree $\ell$ in that block can contribute to the retained sector only when

$$
\ell+j\le J.
\tag{19}
$$

This is the appropriate triangular budget. A heat monomial of weighted derivative order $b$ lowers $j$ by $b$ and has physical order at least $b$, since $\delta_r(x)=O(x^r)$. It cannot lower the sum in (19). The same is true for the inverse heat operator, with the opposite signs. Therefore (10) and (14)–(18) can be computed exactly in the finite quotient retaining only (19).

Every required pure input degree satisfies $d+j\le D$. On these finite blocks, the heat exponential and its inverse terminate. Only $\delta_r$ with $r\le J$ and their complete Taylor coefficients allowed by (19) occur. This is exact truncation of the given source, not an approximation to its coefficients.

Let $\mathfrak B_{\alpha,\beta}^{\le J}$ denote the original degree-matched signed Hall pairing restricted to $j\le J$, with

$$
\alpha_r=x^{-r}\delta_r,
\qquad
\beta_r=x^r(\delta_r+\eta_r),
\qquad \eta_r=2-p^r-p^{-r}.
\tag{20}
$$

The complete retained sector is exactly

$$
\boxed{
T_DG_N^{(m)}
=p^{m^2}T_D\left[
x^d\,
\mathfrak B_{\alpha,\beta}^{\le J}
\left(\mathsf P_{m,\delta}\mathcal U,
\mathsf P_{m,\delta}\mathcal U\right)
\right].
}
\tag{21}
$$

Every kernel and operator on the right may first be reduced by (19). The forward multipliers have no negative physical powers, and a reverse degree-$j$ multiplier contributes at least $x^j$, so omitted terms cannot return below $D$. Undoing the Hall involution does not alter the pairing or any of these gradings.

Equation (21) is an exact finite matrix expression using the bath-integrated rank-$N$ kernel and a single grouped wall projection in each factor. It contains no inverse of the singular Gaussian covariance $\mathscr D_r$. Such inverses appeared only when the unrestricted infinite reverse-degree pairing was performed first.

There is also an ordinary holomorphic version of this statement. Restrict the external reverse degree to $0\le j\le J$, form the terminating heat matrices on that space, and keep the full analytic functions $\delta_r(x)$ in those matrices. Let $\mathcal F_{m,N,J}(x)$ be the finite expression inside $T_D$ on the right side of (21), including $p^{m^2}x^d$. Then

$$
\boxed{
T_D\mathcal F_{m,N,J}=T_DG_N^{(m)},
\qquad
\mathcal F_{m,N,J}\text{ is holomorphic for }|x|<|p|^{1/3}.
}
\tag{21a}
$$

Indeed, every fixed external coefficient of the rank-$N$ kernel $\mathcal U(x)$ uses only the factors

$$
g_r(x)^{-1}
=\frac{(1-x^r)^3}{(1-p^r)(1-x^{3r}/p^r)},
$$

and a convergent unitary Fourier exponent with source $-a_r/g_r$. These are holomorphic, with geometrically convergent mode sums on compact subdisks of the stated domain. The physical heat matrices are finite polynomials in the analytic $\delta_r$, and their Gram denominators are the $p$-only factors (11). The removable values of $\alpha_r$ at zero cause no difficulty. Thus the whole finite expression is holomorphic across the certified interior covariance zero, and its physical jet is exact. No infinite Gaussian reverse-degree sum is evaluated in constructing this lift.

For a size bound, let $\mathfrak p(h)$ be the partition number. Including the physical coefficient index, the finite external space in (19) has dimension at most

$$
\begin{aligned}
\sum_{j=0}^J(J-j+1)\mathfrak p(d+j)\mathfrak p(j)
&\le(J+1)^2\mathfrak p(D)\mathfrak p(J)\\
&\le(24N^2+1)^2e^{8\pi N}.
\end{aligned}
\tag{22}
$$

The last inequality uses the elementary bound
$\mathfrak p(h)\le\exp[\pi\sqrt{2h/3}]$.
This is a finite representation with exponential rather than area-exponential dimension. It is not a practical large-$N$ computation claim or an amplitude bound.

## Small explicit projection

On degree two with $m=1$, use the Schur basis $(s_{(2)},s_{(1,1)})$. Then

$$
\mathsf D_2=(1-p)
\begin{pmatrix}1&-p\\-p&1\end{pmatrix},
\qquad
\mathsf P_{1,2}=
\begin{pmatrix}0&0\\-p&1\end{pmatrix}.
\tag{23}
$$

It kills $P_{(2)}^{\mathrm W}=s_{(2)}+p s_{(1,1)}$ and fixes $P_{(1,1)}^{\mathrm W}=s_{(1,1)}$. Thus it removes the whole first escaped term in the $m=N=1$ pure kernel, including its component inside the ordinary Schur width-one subspace. An ordinary Hall orthogonal projection would not do this.

The same example shows why the heat conjugation matters. On
$P_{(2)}^{\mathrm W}(X)p_1(Y)$, the correction to (23) is

$$
(\mathsf P_{1,\delta}-\mathsf P_1)
\left[P_{(2)}^{\mathrm W}(X)p_1(Y)\right]
=\delta_1(x)(1+p)p_1(X).
\tag{24}
$$

The wide input can differentiate into the retained range. Applying the pure projection after the heat would miss this term; equation (14) includes it exactly.

## Scope and remaining estimate

The representation (21) preserves the complete self source, both signed profiles, the determinant charge, the physical cutoff, and the normalized SU observable. Its Gram denominators are explicit $p$-products, and its heat correction is a finite triangular operator. Hence the [interior covariance pole](global-fredholm-bulk-pole-45.md) is never introduced into this joint finite expression.

Neither idempotence nor the finite dimension in (22) implies a useful Hermitian norm bound. The projection is oblique at complex $p$, and the heat transfer can have large matrix elements. Controlling the **shared pairing in (21)** is the unresolved step. A separate estimate of $\mathcal U$ followed by a large generic norm for $\mathsf P_{m,\delta}$ can lose the cancellation that this representation retains.

The companion [occupation determinant](global-fredholm-occupation-determinant-46.md) gives a complementary finite-height approximation with an explicit complete-jet error and an exact finite Fourier projection in the occupation fugacity. The [higher-excess bridge](global-fredholm-excess-bridge-46.md) instead resolves the escaped expression into an all-excess factored part and finite seam insertions. Those are alternative ways to retain the same missing amplitude information; none is assumed to provide the norm estimate needed here.

The new result is the exact projection identity (4), its complete heat conjugation (15)–(18), and the holomorphic finite lift (21)–(21a) with the explicit denominator formula (11). A narrow internal check covered the maximal-degree branching step used in (4). No additional independent review, old certificate rerun, or new complete-sector suppression claim is made.
