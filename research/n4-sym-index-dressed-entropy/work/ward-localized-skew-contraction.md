# Localized skew-Macdonald contraction

The Cauchy expansion of a long complete-function factor localizes its contracted projector to ordinary skew Macdonald polynomials of the complementary degree. Its normalization is the ordinary ratio $b_\lambda/b_\kappa$. No super norm of $\kappa$ occurs, so lower-Durfee intermediate diagrams remain present. This is a new derivation awaiting review.

## Convention

Work over generic ordinary Macdonald parameters $(q,t)$, with the physical substitution $t=u^{-1}$ made rationally. Use the bilinear scalar product

$$
A_m=\frac{1-t^m}{1-q^m},\qquad
\langle p_\nu,p_\rho\rangle_{q,t}
=\delta_{\nu\rho}\frac{z_\nu}{A_\nu},\qquad
Q_\lambda=b_\lambda P_\lambda,
\qquad
\langle P_\lambda,Q_\rho\rangle_{q,t}=\delta_{\lambda\rho}.
\tag{1}
$$

For multiplication adjoints in this scalar product, define the ordinary skew functions by

$$
P_{\lambda/\kappa}=Q_\kappa^{\perp_{q,t}}P_\lambda,
\qquad
Q_{\lambda/\kappa}=P_\kappa^{\perp_{q,t}}Q_\lambda
=\frac{b_\lambda}{b_\kappa}P_{\lambda/\kappa}.
\tag{2}
$$

Thus the coproduct convention is $P_\lambda[X+Y]=\sum_\kappa P_\kappa[X]P_{\lambda/\kappa}[Y]$. These conventions differ from formulas that put $Q_\kappa$ in that coproduct and consequently use a differently normalized skew symbol.

For a homogeneous symmetric function $f\in\Lambda_n$, define its power-sum diagonal operator by

$$
\mathsf K_f p_\nu
=z_\nu[p_\nu]f\;p_\nu
\qquad(\nu\vdash n).
\tag{3}
$$

For $f=s_\sigma$, this is the character operator $\mathsf K_\sigma$.

## Exact identity

Let $\lambda\vdash d$ have Durfee side $r$, let $S_\rho=\phi_rP_\rho$ be the super-Macdonald specialization, and let $\ell_\lambda$ extract the coefficient of $S_\lambda$ in that specialization. Equivalently, for every ordinary symmetric function $g$ of degree $d$,

$$
\ell_\lambda(\phi_rg)=[P_\lambda]g.
\tag{4}
$$

The normalized nonzero-norm dual functional of [the finite super-projector formula](ward-super-projector.md) gives this extractor. Its existence only requires the target $\lambda$ to have Durfee $r$.

Write $\mathcal B_r$ for the Cauchy alphabet characterized by

$$
p_m[\mathcal B_r]
=A_m\phi_r(p_m)(Z)\phi_r(p_m)(W).
\tag{5}
$$

For $N+n=d$ and $f\in\Lambda_n$, the localized identity is

$$
\boxed{
\frac1{b_\lambda}
(\ell_\lambda^Z\otimes\ell_\lambda^W)
\left(h_N[\mathcal B_r]f[\mathcal B_r]\right)
=\sum_{\substack{\kappa\subseteq\lambda\\|\kappa|=N}}
\frac{b_\lambda}{b_\kappa}
\left\langle
\mathsf K_fP_{\lambda/\kappa},P_{\lambda/\kappa}
\right\rangle_{q,t}.
}
\tag{6}
$$

The equivalent summand in skew-$Q$ convention is

$$
\frac{b_\kappa}{b_\lambda}
\left\langle
\mathsf K_fQ_{\lambda/\kappa},Q_{\lambda/\kappa}
\right\rangle_{q,t}.
\tag{7}
$$

Both expressions involve only a degree-$n$ contraction. The scalar factor is the ordinary Macdonald norm ratio, without any division by a super norm of $\kappa$.

## Derivation

The homogeneous Cauchy identity gives

$$
h_N[\mathcal B_r]
=\sum_{\kappa\vdash N}b_\kappa S_\kappa(Z)S_\kappa(W).
\tag{8}
$$

For any $g\in\Lambda_n$, equations (2) and (4) imply

$$
\ell_\lambda(S_\kappa\phi_rg)
=[P_\lambda](P_\kappa g)
=\langle g,Q_{\lambda/\kappa}\rangle_{q,t}.
\tag{9}
$$

In particular this vanishes unless $\kappa\subseteq\lambda$. Write $f=\sum_{\nu\vdash n}f_\nu p_\nu$ and $Q_{\lambda/\kappa}=\sum_{\nu\vdash n}q_\nu p_\nu$. Applying (9) to the two factors of

$$
f[\mathcal B_r]
=\sum_{\nu\vdash n}f_\nu A_\nu
\phi_r(p_\nu)(Z)\phi_r(p_\nu)(W)
$$

produces

$$
\sum_{\nu\vdash n}
f_\nu A_\nu
\langle p_\nu,Q_{\lambda/\kappa}\rangle_{q,t}^{\,2}
=\sum_{\nu\vdash n}
f_\nu\frac{z_\nu^2}{A_\nu}q_\nu^2
=\langle\mathsf K_fQ_{\lambda/\kappa},Q_{\lambda/\kappa}\rangle_{q,t}.
\tag{10}
$$

This uses a bilinear square, with no coefficient conjugation. Multiplication by $b_\kappa/b_\lambda$ from (8) and the outer normalization proves (7); equation (2) then proves (6).

## Bernstein localization

Write the character shape as $\mu=(d-b,\tau)$, with $|\tau|=b$. The Bernstein identity is

$$
s_\mu
=\sum_{j=0}^{b}(-1)^j
h_{d-b+j}\,e_j^{\perp_{\mathrm H}}s_\tau,
\tag{11}
$$

where $\perp_{\mathrm H}$ denotes the ordinary Hall scalar-product adjoint, not the Macdonald adjoint in (2). Put $f_j=e_j^{\perp_{\mathrm H}}s_\tau\in\Lambda_{b-j}$. Combining (6) and (11) gives

$$
\boxed{
Y_{\mu,\lambda}
=\sum_{j=0}^{b}(-1)^j
\sum_{\substack{\kappa\subseteq\lambda\\|\lambda/\kappa|=b-j}}
\frac{b_\lambda}{b_\kappa}
\left\langle
\mathsf K_{f_j}P_{\lambda/\kappa},P_{\lambda/\kappa}
\right\rangle_{q,t}.
}
\tag{12}
$$

If individual character operators are preferable, the vertical-strip rule gives

$$
f_j=\sum_{\substack{\sigma\subseteq\tau\\\tau/\sigma\ \text{vertical }j\text{-strip}}}s_\sigma,
\qquad
\mathsf K_{f_j}
=\sum_{\substack{\sigma\subseteq\tau\\\tau/\sigma\ \text{vertical }j\text{-strip}}}\mathsf K_\sigma.
\tag{13}
$$

For $b=0$, only $\kappa=\lambda$ remains; $P_{\lambda/\lambda}=1$ and the ordinary ratio is one, recovering $Y_{(d),\lambda}=1$.

Every $\kappa\subseteq\lambda$ in (12) must be retained. For instance, removing the southeast corner from $(r^r)$ lowers the Durfee side to $r-1$, while its one-cell ordinary skew Macdonald polynomial is generically nonzero. The zero super norm of that intermediate shape does not make its product with a degree-one insertion invisible to $\ell_\lambda$.

## Local norm ratio

The ordinary ratio in (12) has an exact expression using only short Pochhammer products, without separately estimating $b_\lambda$ and $b_\kappa$. Put

$$
\beta(a,l)=\frac{1-q^at^{l+1}}{1-q^{a+1}t^l},\qquad
\Delta_i=\lambda_i-\kappa_i,\qquad
\delta_j=\lambda'_j-\kappa'_j,
\qquad n=|\lambda/\kappa|.
\tag{14}
$$

Start with the $n$ new-cell factors $\prod_{v\in\lambda\setminus\kappa}\beta(a_\lambda(v),l_\lambda(v))$. For each changed row $i$, divide its surviving columns $1,\ldots,\kappa_i$ into maximal intervals $[L,U]$ on which $\kappa'_j=h$ is constant. Set $A=\kappa_i-U$, $B=\kappa_i-L$, and $l=h-i$. Associate to this interval the factor

$$
R_{i,[L,U]}=
\frac{(q^{B+1}t^{l+1};q)_{\Delta_i}
(q^{A+1}t^l;q)_{\Delta_i}}
{(q^At^{l+1};q)_{\Delta_i}
(q^{B+2}t^l;q)_{\Delta_i}}.
\tag{15}
$$

For each changed column $j$, divide its surviving rows $1,\ldots,\kappa'_j$ into maximal intervals $[L,U]$ on which $\lambda_i=w$ is constant. Set $C=\kappa'_j-U$, $D=\kappa'_j-L$, and $a=w-j$. Associate the factor

$$
T_{j,[L,U]}=
\frac{(q^at^{D+2};t)_{\delta_j}
(q^{a+1}t^C;t)_{\delta_j}}
{(q^at^{C+1};t)_{\delta_j}
(q^{a+1}t^{D+1};t)_{\delta_j}}.
\tag{16}
$$

Then

$$
\boxed{
\frac{b_\lambda}{b_\kappa}
=\prod_{v\in\lambda\setminus\kappa}\beta(a_\lambda(v),l_\lambda(v))
\prod_{i,[L,U]}R_{i,[L,U]}
\prod_{j,[L,U]}T_{j,[L,U]}.
}
\tag{17}
$$

Indeed, for every surviving cell, factor its ratio as

$$
\frac{\beta(a_\lambda,l_\lambda)}{\beta(a_\kappa,l_\kappa)}
=\frac{\beta(a_\lambda,l_\kappa)}{\beta(a_\kappa,l_\kappa)}
\frac{\beta(a_\lambda,l_\lambda)}{\beta(a_\lambda,l_\kappa)}.
$$

The first factor telescopes along the row intervals to (15), and the second along the column intervals to (16). This ordering accounts for cells whose row and column both change, without an intersection correction.

A partition of Durfee at most $r$ has at most $2r$ distinct positive row lengths, and the same statement holds for column heights. Consequently there are at most $4rn$ interval factors in (17), with sum of their Pochhammer lengths at most $4rn$. Each interval factor contains four finite Pochhammers. The long arm and leg lengths enter only through the initial arguments; every product length is at most $n$.

At $t=u^{-1}$, each finite product in (16) may be inverted using

$$
(z;t)_\delta=(-z)^\delta t^{\delta(\delta-1)/2}(z^{-1};u)_\delta.
\tag{18}
$$

All explicit monomial factors cancel inside each quotient (16), since its two numerator arguments have the same product as its two denominator arguments. Thus the local ratio uses only finite products with bases $q$ and $u$ and the $n$ individual new-cell factors.

## Scope

Formula (12) is an exact rational identity and places every nontrivial contracted operator in degree at most $b$. Formula (17) additionally expresses its ordinary norm ratio through $O(rn)$ short product segments. Fixed-Durfee estimates remain possible, but a tail base independent of the Durfee side cannot bound each local contraction: the contained rectangle example in [ward-spectral-rank-obstruction.md](ward-spectral-rank-obstruction.md) disproves that stronger estimate even at complementary degree $d/2$ and zero south-degree difference. Any stronger bound must retain cancellation in the sum over intermediate shapes or in an earlier full-trace recombination.
