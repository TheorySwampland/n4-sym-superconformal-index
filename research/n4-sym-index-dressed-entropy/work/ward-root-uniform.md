# Uniform root sampling for the Ward diagonal

This note continues [ward-root.md](ward-root.md). It proves finite coefficient-degree bounds, gives an exact root-grid reduction for the joint coefficient norm, and identifies the quantitative information that a root-specialization argument still needs. The companion [Hall–Littlewood boundary proof](ward-root-hall.md) now supplies that missing information for repeated $p_1$ on the whole $q=0$ boundary, uniformly in root order. The independent complex $(q,u)$ estimate remains open.

## Convention

Let

$$
\mathsf R_\xi\widetilde H_\lambda
=R_\lambda\widetilde H_\lambda,
\qquad
R_\lambda
=\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i},
$$

and put

$$
d_\nu(\xi;q,u)=[p_\nu]\mathsf R_\xi p_\nu,
\qquad h=|\nu|,
\qquad F_{\nu,n}(q,u)=[\xi^n]d_\nu.
$$

The regularity theorem in [ward-gaussian.md](ward-gaussian.md) implies that every $F_{\nu,n}$ is a polynomial in $q,u$. The conclusions below also apply to arbitrary matrix entries $[p_\mu]\mathsf R_\xi p_\nu$ with $|\mu|=|\nu|=h$.

## Degree of one grand coefficient

For $h\ge1$ and $n\ge0$,

$$
\boxed{\qquad
\deg_q F_{\nu,n}\le nh,
\qquad
\deg_u F_{\nu,n}\le nh.
\qquad}
$$

Here is a proof that does not estimate the inverse eigenbasis near a finite resonance. Write $a(\lambda)=n(\lambda')=\sum_{s\in\lambda}a(s)$ and $l(\lambda)=n(\lambda)=\sum_{s\in\lambda}l(s)$. The polynomial modified Macdonald function has the separate degree bounds

$$
\deg_q\widetilde H_\lambda\le a(\lambda),
\qquad
\deg_u\widetilde H_\lambda\le l(\lambda).
$$

For completeness, polynomiality follows from the [Haglund–Haiman–Loehr formula](https://arxiv.org/abs/math/0409538). The degree bounds follow from polynomiality and the inversion identity

$$
\widetilde H_\lambda[X;q^{-1},u^{-1}]
=q^{-a(\lambda)}u^{-l(\lambda)}
\omega\widetilde H_\lambda[X;q,u].
$$

This identity can be derived directly from the integral-form definition. The ordinary polynomial $P_\lambda(X;q,t)$ is unchanged by $(q,t)\mapsto(q^{-1},t^{-1})$, since this changes the degree-$h$ Macdonald scalar product by the common factor $(t/q)^h$ and preserves its monic triangular characterization. Also

$$
c_\lambda(q^{-1},u)
=(-1)^h q^{-a(\lambda)}u^{l(\lambda)+h}
c_\lambda(q,u^{-1}),
$$

while the plethystic substitution $X/(1-u)=-u^{-1}X/(1-u^{-1})$ contributes $(-1)^hu^{-h}\omega$ in degree $h$. Substitution into $\widetilde H_\lambda=u^{l(\lambda)}J_\lambda[X/(1-u^{-1});q,u^{-1}]$ gives the displayed inversion formula.

For generic parameters the power-basis spectral projector has diagonal

$$
\Pi_{\lambda,\nu}
=\frac{g_\nu(q,u)\,([p_\nu]\widetilde H_\lambda)^2}
{w_\lambda(q,u)},
$$

where

$$
g_\nu=z_\nu(-1)^{h-\ell(\nu)}
\prod_{m\in\nu}(1-q^m)(1-u^m),
\qquad
w_\lambda=\prod_{s\in\lambda}
(q^{a(s)}-u^{l(s)+1})(u^{l(s)}-q^{a(s)+1}).
$$

The numerator has $q$-degree at most $h+2a(\lambda)$, and the denominator has exactly that degree for generic fixed $u$. Thus $\Pi_{\lambda,\nu}=O(1)$ as $q\to\infty$. The same statement holds with $q,u$ interchanged, and for off-diagonal projectors, where the square of the coefficient is replaced by the product of two coefficients.

Every $\xi^n$ term in $R_\lambda$ has $q$-degree at most $n\lambda_1\le nh$: choosing a numerator or denominator contribution of total grand degree $n$ selects at most $n$ cell weights, each with $q$-exponent at most $\lambda_1$. Consequently

$$
F_{\nu,n}
=\sum_{\lambda\vdash h}\Pi_{\lambda,\nu}[\xi^n]R_\lambda
=O(q^{nh})
$$

at infinity. Since all finite parameter poles have already canceled, this is the desired polynomial degree bound. The $u$ bound is identical.

## Exact root-grid reduction

Let $L>nh$ and $\zeta_L=e^{2\pi i/L}$. Discrete Fourier orthogonality gives

$$
\sum_{a,b}|[q^au^b]F_{\nu,n}|^2
=\frac1{L^2}\sum_{r,s=0}^{L-1}
|F_{\nu,n}(\zeta_L^r,\zeta_L^s)|^2.
$$

There are at most $(nh+1)^2$ coefficients, so

$$
\boxed{\qquad
\|F_{\nu,n}\|_{1,1}
\le(nh+1)
\max_{0\le r,s<L}|F_{\nu,n}(\zeta_L^r,\zeta_L^s)|.
\qquad}
$$

The same grid can of course be used with $Q\zeta_L^r,U\zeta_L^s$ to obtain the weighted polynomial norm at radii $Q,U$. This is an exact algebraic reduction, not an asymptotic sampling argument. In particular, fixed $n$ only requires root order proportional to $h$.

The root-pole theorem by itself does not control the right-hand side. At a root pair of order dividing $L$, that theorem supplies a polynomial

$$
P_{\nu,L}(\xi)
=(1-\xi^L)^{2h}d_\nu(\xi;\zeta_L^r,\zeta_L^s).
$$

For the interpolation grid above, $L>nh\ge n$ when $n\ge1$. Hence

$$
[\xi^n]P_{\nu,L}=F_{\nu,n}(\zeta_L^r,\zeta_L^s).
$$

The controlled denominator has no effect at the coefficient being sampled. Its exponential norm cost cannot replace a bound on the numerator. This is a precise limitation of an argument based only on root pole order; it does not show that the numerator is large.

## A sufficient uniform torus estimate

Suppose that, for some $0<r<1$, one can prove

$$
\sup_{|\xi|=r,\ |q|=|u|=1}|d_\nu(\xi;q,u)|
\le A(r)K(r)^h.
$$

Then every $0\le\rho<r$ and $0\le Q,U<1$ satisfy the joint Wiener estimate

$$
\boxed{\quad
\|d_\nu\|_{\rho,Q,U}
\le
\frac{A(r)K(r)^h}
{\sqrt{(1-\rho^2/r^2)(1-Q^2)(1-U^2)}}.
\quad}
$$

Indeed, Parseval bounds the squared coefficient sum weighted by $r^{2n}$, and Cauchy–Schwarz supplies the three geometric factors. For fixed $h$, regularity makes the boundary values continuous and there is no pole for $|\xi|<1$. It is therefore enough to prove the displayed torus estimate at all root pairs with a constant independent of their orders; those pairs are dense. The factor depending on $Q,U$ is permitted to diverge as either radius tends to one, while the exponential base remains fixed.

This separates two issues: transferring a uniform complete-diagonal bound into the desired coefficient norm is inexpensive, but proving that complete-diagonal bound remains the essential problem.

## A fixed normalization for root finite parts

There is a useful path choice when evaluating a root collision. Let $q_0,u_0$ be nonzero roots with $q_0u_0\ne1$, and approach by

$$
q(s)=q_0e^{-s},\qquad u(s)=u_0e^s.
$$

This path keeps $qu$ fixed. For a cell of arm $a$, leg $l$, and hook length $H=a+l+1$, put

$$
\alpha=q_0^a u_0^{-(l+1)},
\qquad\beta=q_0^{a+1}u_0^{-l}.
$$

Its two star-norm factors become

$$
(q^a-u^{l+1})(u^l-q^{a+1})
=-u_0^{2l+1}e^{(2l+1)s}
(1-\alpha e^{-Hs})(1-\beta e^{-Hs}).
$$

Whenever one factor vanishes at $s=0$, its first nonzero coefficient is exactly the positive integer $H$. The two factors cannot both vanish because $\beta/\alpha=q_0u_0\ne1$. Thus, if $k_\lambda$ is the number of resonant cells, the leading coefficient of the norm contains the explicit product of their hook lengths, and $k_\lambda\le h$.

This path removes arbitrary small directional slopes from the finite-part formula. One must still retain the divided derivatives of the complete summand, including the hook product and the nonresonant factors. Replacing each factor or each derivative by an independent maximum loses the cancellations and does not give a uniform exponential bound.

## Uniform Hall–Littlewood boundary result

The companion [occupation-weight proof](ward-root-hall.md) supplies an actual uniform estimate, without root-specific constants:

$$
\sup_{|u|=1}
\|d_{(1^h)}(\xi;0,u)\|_{\rho}
\le[16(1+\rho)]^h.
$$

Here $d_{(1^h)}$ is polynomial with $\xi$-degree at most $h$ and $u$-degree at most $\binom h2$. Parseval therefore gives

$$
\|d_{(1^h)}(\xi;0,u)\|_{\rho,1}
\le\sqrt{(h+1)(1+\tbinom h2)}[16(1+\rho)]^h.
$$

The proof pairs polynomial Hall–Littlewood creation and derivative paths before taking absolute values. It therefore continues to work when the root order grows with the external degree, unlike a fixed-root estimate with an uncontrolled order-dependent constant.

The same companion note also proves

$$
\|d_{(h)}(\xi;0,u)\|_{\rho,1}
\le4(1+\rho)(3+2\rho)^{h-1}
$$

for a single cycle of arbitrary length, and

$$
\|d_{(1^a2^b)}(\xi;0,u)\|_{\rho,1}
\le\sqrt{(h+1)(1+\tbinom h2)}[32(1+\rho)]^h,
\qquad h=a+2b,
$$

for every mixture of modes one and two. The latter uses pair occupations to resolve the second root resonance; it does not follow from the mode-one weight alone.

## Paired operator reduction for all boundary cycles

There is a common formulation of the remaining all-cycle boundary problem. Work in the ordinary Hall–Littlewood basis at $t=u^{-1}$, and let

$$
b_\lambda(t)=\prod_i(t;t)_{m_i(\lambda)},
\qquad G_\lambda=|b_\lambda(t)|,
\qquad\delta_m=|1-t^m|.
$$

At a generic point of the unit circle define

$$
T_m=\sqrt{\delta_m}\,G^{-1/2}M_{p_m}G^{1/2},
\qquad D'_m=m\partial_{p_m}.
$$

Adjunction in the Hall–Littlewood scalar product gives the exact entrywise identity

$$
(D'_m)_{\mu\lambda}
=(1-t^m)\frac{b_\mu(t)}{b_\lambda(t)}
(M_{p_m})_{\lambda\mu},
$$

and therefore

$$
\boxed{\qquad
|(T_m)_{\lambda\mu}|^2
=|(M_{p_m})_{\lambda\mu}(D'_m)_{\mu\lambda}|.
\qquad}
$$

Both factors on the right are polynomials in $t$: the Hall–Littlewood basis is a unitriangular polynomial change from the monomial basis, and its inverse is polynomial in each finite degree. Thus the paired matrix entries remain bounded at every root even when $G$ itself vanishes. This fact does not supply a bound uniform in the external degree, but it removes spurious singularities from the correct local quantity.

If $\nu=(m_1,\ldots,m_k)$ and $h=\sum_jm_j$, exact orthogonality gives the total absolute spectral weight

$$
\sum_{\lambda\vdash h}|\Pi_{\lambda,\nu}|
=\frac{\|T_{m_k}\cdots T_{m_1}e_\varnothing\|_2^2}{z_\nu}.
$$

The operators $T_m$ commute at each fixed generic parameter. Suppose one could prove the degree-block estimate

$$
\|T_m:\Lambda_n\longrightarrow\Lambda_{n+m}\|_{2\to2}
\le C^m\sqrt{n+m}
$$

with an absolute constant $C$, uniformly over the unit $t$ circle. Order $m_1\le\cdots\le m_k$ and write $h_j=m_1+\cdots+m_j\le jm_j$. Then

$$
\sum_\lambda|\Pi_{\lambda,\nu}|
\le C^{2h}\frac{\prod_jh_j}{z_\nu}
\le C^{2h}\frac{k!}{\prod_m a_m(\nu)!}
\le(2C^2)^h.
$$

The last multinomial counts the distinct ordered compositions with those parts and is bounded by the number $2^{h-1}$ of all compositions of $h$. Combining with $\|R_\lambda\|_\rho\le(1+\rho)^h$ would prove the all-cycle boundary theorem. For every cycle type, the same polynomial transition argument bounds the $q=0$ diagonal's $u$-degree by $\binom h2$ and its $\xi$-degree by $h$, so Parseval would again add only the displayed polynomial factor.

The companion proof establishes the required block estimate for $m=1,2$, with $C=4$. For a general $m$, cancellation of the resonant factors in the complete connected skew transition remains the missing step. A fixed mode-one occupation weight cannot be reused for this purpose: at $t=-1$, its gauged $p_2$ creation coefficient on a column of height $a$ has magnitude $\lfloor a/2\rfloor+1$, which is linear in $a$. The pair occupation in the mode-two proof is essential.

## Scope of a near-root diagnostic

A sequence with $h\to\infty$ and $Q_h,U_h\to1$ can test whether a uniform boundary estimate is plausible. Even superexponential growth along such a moving-radius sequence would not, by itself, disprove a bound of the form

$$
\|d_\nu\|_{\rho,Q,U}\le A(\rho,Q,U)K(\rho)^h,
$$

because the allowed prefactor $A$ may grow without restriction as $Q,U\to1$. To disprove that strict-radius statement one needs growth at fixed radii, or additional quantitative control on the prefactor. The previously observed fourth-root cancellation and the new Hall–Littlewood theorem provide positive evidence, but neither establishes the full independent complex estimate.
