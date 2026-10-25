# Area growth of the unrestricted Hall wall projector

Date: 2026-10-25. Batch 47, baseline 6ef4c95. The exploration entry was reread in full. This note gives an exact family of source vectors on which the complex Hall wall projector has area-scale norm growth. The lower bound also holds in an explicit finite source-degree range that fits part of the complete $24N^2$ physical budget. It rules out a general uniform or perimeter bound for this projector in the ordinary Hall norm.

The vectors are not proved to belong to the actual rank-$N$ bulk source image. Accordingly, this result does not rule out a bound restricted to that image, estimate the complete signed sector, or remove a new physical-sector interval. It identifies why such a source restriction is necessary.

## Projector and its restricted Toeplitz inverse

Apply ordinary involution to the width-$m$ $q$-Whittaker projector from [batch 46](global-fredholm-heat-conjugated-projection-46.md). This is an isometry for the Hall norm. The resulting projector $\mathsf P_m$ has range

$$
\mathcal H_m^+=\operatorname{span}\{s_\lambda:\ell(\lambda)\le m\}
$$

and kernel spanned by $Q'_\lambda(p)$ with $\ell(\lambda)>m$. Let $\Pi_m$ be the ordinary Hall projection onto $\mathcal H_m^+$ and set

$$
g_k=1-p^k,\qquad
\mathsf G_m=\Pi_m\Psi_g\Pi_m.
$$

Degree by degree, the exact projector is

$$
\mathsf P_m=\mathsf G_m^{-1}\Pi_m\Psi_g.
\tag{1}
$$

On the polynomial-character Hardy space of $U(m)$, put

$$
W_{m,p}(U)=
\exp\sum_{k\ge1}\frac{p^k}{k}
|\operatorname{Tr}U^k|^2
=\prod_{i,j=1}^{m}(1-pu_i/u_j)^{-1},
\qquad
T_Wf=\Pi_m(W_{m,p}f).
\tag{2}
$$

The inverse-Gram identity in [batch 43](global-fredholm-complete-inverse-gram-43.md), with determinant charge one, says precisely

$$
\boxed{
\mathsf G_m^{-1}f=T_Wf,
\qquad f\in\det(U)\mathcal H_m^+.
}
\tag{3}
$$

This domain restriction matters. Equation (3) is not asserted on all of $\mathcal H_m^+$: the vacuum of $T_W$ is $1/\phi_m(p)$, whereas $\mathsf G_m^{-1}$ fixes the vacuum.

## Exact supersymmetric source family

Let $\alpha$ have at most $m$ parts, let $\beta_1\le m$, and form the partition

$$
\mu=(m+\alpha_1,\ldots,m+\alpha_m,\beta_1,\beta_2,\ldots).
\tag{4}
$$

The supersymmetric Schur factorization across the contained square $(m^m)$ gives

$$
s_\mu[U-pU]
=(-p)^{|\beta|}s_\alpha(U)s_{\beta'}(U)
\prod_{i,j=1}^{m}(u_i-pu_j).
\tag{5}
$$

Here specialization after $\Psi_g$ is exactly $s_\mu[U-pU]$. To recall the factorization, for independent alphabets of $m$ variables the hook Schur function $s_\mu[X-Y]$ contains the resultant $\prod_{i,j}(x_i-y_j)$; after this factor is removed, its two remaining diagrams are $\alpha$ and $\beta'$, with sign $(-1)^{|\beta|}$. Substitution $Y=pU$ yields (5).

The resultant in (5) is divisible by $\det(U)$ because its $m$ diagonal factors are $(1-p)u_i$. Thus (3) applies to the entire right side of (5). Moreover,

$$
W_{m,p}(U)\prod_{i,j}(u_i-pu_j)=\det(U)^m.
\tag{6}
$$

Combining (1), (3), (5), and (6) proves the exact identity

$$
\boxed{
\mathsf P_m s_{(m+\alpha,\beta)}
=(-p)^{|\beta|}
\det(U)^m s_\alpha(U)s_{\beta'}(U).
}
\tag{7}
$$

No modulus has entered (7). Both its phase and its normalization are exact at every strict complex nome.

The Schur functions in (4) are orthonormal, with independent labels $\alpha$ and $\kappa=\beta'$, each of length at most $m$. Since multiplication by $\det(U)^m$ is an isometry, the restriction (7) is the row multiplication operator

$$
\mathsf R_m:
\bigoplus_{\ell(\kappa)\le m}\mathcal H_m^+
\longrightarrow\mathcal H_m^+,
\qquad
(f_\kappa)_\kappa\longmapsto
\sum_\kappa(-p)^{|\kappa|}s_\kappa f_\kappa.
\tag{8}
$$

For $s=|p|$, its exact norm is

$$
\|\mathsf R_m\|^2
=\sup_{U\in U(m)}
\sum_\kappa s^{2|\kappa|}|s_\kappa(U)|^2
=(1-s^2)^{-m^2}.
\tag{9}
$$

The upper bound is pointwise Cauchy–Schwarz followed by the Schur Cauchy identity. For the matching lower bound, apply the adjoint to the Schur reproducing vector at $(r,\ldots,r)$, $0<r<1$, and let $r\uparrow1$. Its squared amplification is $(1-s^2r^2)^{-m^2}$.

Consequently,

$$
\boxed{
\|\mathsf P_m\|\ge(1-|p|^2)^{-m^2/2}.
}
\tag{10}
$$

If the full degreewise projector does not extend to a bounded operator, (10) is read as a lower bound on the supremum of its finite-degree norms. Either interpretation rules out a bound of the form $\exp(O(m))$ with constants depending only on the fixed nome.

## Finite source-degree certificate

The growth in (10) is not solely a statement about an unspecified infinite-degree limit. Put $M=m^2$ and retain in (8) only

$$
|\alpha|+|\kappa|\le E.
$$

The corresponding input Schur functions (4) have degrees between $M$ and $M+E$. Let $\mathsf P_{m,\le M+E}$ denote the projector on all source degrees at most $M+E$. Then

$$
\boxed{
\|\mathsf P_{m,\le M+E}\|^2
\ge
\frac{
\displaystyle\sum_{\ell=0}^{E}
s^{2\ell}
\binom{M+\ell-1}{\ell}
\binom{M+E-\ell}{E-\ell}
}{
\displaystyle\binom{M+E}{E}
}.
}
\tag{11}
$$

To prove this, use the finite Schur reproducing vector at $(1,\ldots,1)$ through degree $E$. The Cauchy identity gives

$$
\sum_{|\lambda|=n}s_\lambda(1^m)^2
=\binom{M+n-1}{n},
\qquad
\sum_{|\lambda|\le E}s_\lambda(1^m)^2
=\binom{M+E}{E}.
\tag{12}
$$

The adjoint of multiplication by $s_\kappa$ sends that vector to $s_\kappa(1^m)$ times the reproducing vector through degree $E-|\kappa|$. Its Rayleigh quotient is exactly the right side of (11).

In particular, take $E=M$ and $\ell=\lfloor M/4\rfloor$ in the sum. For $\ell\ge1$,

$$
\binom{M+\ell-1}{\ell}\ge4^\ell,
\qquad
\frac{\binom{2M-\ell}{M-\ell}}{\binom{2M}{M}}
=\prod_{i=0}^{\ell-1}\frac{M-i}{2M-i}
\ge(3/8)^\ell.
\tag{13}
$$

The trivial $\ell=0$ case has the same resulting bound. Hence

$$
\boxed{
\|\mathsf P_{m,\le2m^2}\|^2
\ge
\left(\frac{3|p|^2}{2}\right)^{\lfloor m^2/4\rfloor}.
}
\tag{14}
$$

At the actual nome $p=9/10-i/4$, $|p|^2=349/400$, so

$$
\boxed{
\|\mathsf P_{m,\le2m^2}\|^2
\ge
\left(\frac{1047}{800}\right)^{\lfloor m^2/4\rfloor}.
}
\tag{15}
$$

This is an exact rational finite-degree lower bound with a base greater than one.

For comparison, at $m=1$ every nonzero projected Schur source is a hook, so (7) gives the full degree-$h$ operator explicitly:

$$
\|\mathsf P_{1,h}\|^2
=1+s^2+\cdots+s^{2(h-1)}
=\frac{1-s^{2h}}{1-s^2},
\qquad h\ge1.
\tag{16}
$$

Its uniformity in $h$ therefore does not extend to a perimeter bound in the general rank $m$.

## Physical scope

For $D=24N^2$ and $N\le m\le\sqrt{12}\,N$, the source degrees $m^2\le h\le2m^2$ used in (15) satisfy $mN\le h\le D$. With reverse degree $j=h-mN$, they lie inside the full triangular source budget underlying the exact physical jet. One may tensor each input with a unit reverse-source vector of that degree. Thus a generic Hall-space estimate for the pure projector already has an area-scale loss within this finite budget.

The actual rank-$N$ bulk supplies a particular correlated source vector, rather than all vectors allowed by that budget. Nothing above identifies the amplifying vectors with that image. Likewise, the complete physical operation is the heat-conjugated projector and the signed bilinear pairing; this note does not replace either by the generic norm in (10) or (15).

The new quantitative conclusion is that improving the unrestricted projector norm to a uniform or perimeter bound cannot solve the amplitude problem. Any sharper estimate must use the actual source image, its weighted metric, or a cancellation retained through the complete heat and signed pairing. Those joint amplitude estimates remain open.
