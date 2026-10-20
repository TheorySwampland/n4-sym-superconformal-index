# Macdonald density conjugation

The complete paired Ward source admits an exact translation-conjugation formula on the full stable Macdonald Fock space at ordinary parameters $(h,u)$. The independent factors $1-q^m$ and $1-u^m$ are absorbed before any absolute value, and the external Cauchy factor cancels the bulk Heisenberg contraction. The resulting Schur contraction retains the original single centralizer $z_\nu$ and has only one explicit thermal denominator per cycle. This is an algebraic reduction, not a uniform bound for the remaining density commutator.

The finite source and grand normalization are those of [ward-thermal-skew-insertion.md](ward-thermal-skew-insertion.md) and [ward-generic-growing-tail.md, equation (8)](ward-generic-growing-tail.md#exact-paired-kernel). In particular, the thermal Fock fugacity $q$ and the native Macdonald parameter $u$ are independent. No Hall specialization is made.

## Full stable space

Let $\Lambda$ have the ordinary Macdonald scalar product

$$
\langle p_\lambda,p_\mu\rangle_{h,u}
=\delta_{\lambda\mu}z_\lambda
\prod_{a\in\lambda}\frac{1-h^a}{1-u^a},
\qquad
L|_{\Lambda_d}=d.
\tag{1}
$$

Write $M_m$ for multiplication by $p_m$, and write $p_m^\perp=m\partial_{p_m}$ for the ordinary Hall adjoint. The stable Macdonald adjoint and its marked version are

$$
B_m=M_m^{*_{h,u}}
=\frac{1-h^m}{1-u^m}p_m^\perp,
\qquad
C_m=(1-u^m)B_m=(1-h^m)p_m^\perp.
\tag{2}
$$

Thus the full-space relation is exactly

$$
[C_m,M_n]=m(1-h^m)\delta_{mn}I.
\tag{3}
$$

For each $N\geq0$, define the degree-preserving operator $D_N$ by its eigenvalue on the stable Macdonald basis:

$$
D_NP_\lambda=D_{N,\lambda}P_\lambda,
\qquad
D_{N,\lambda}=
\begin{cases}
\displaystyle\prod_{i=1}^{\ell(\lambda)}
\frac{(u^{N-i+1};h)_{\lambda_i}}
{(hu^{N-i};h)_{\lambda_i}},
&\ell(\lambda)\leq N,\\[6pt]
0,&\ell(\lambda)>N.
\end{cases}
\tag{4}
$$

In particular, $D_0=P_{\varnothing}$ is the vacuum projection. The eigenvalue in (4) is the normalized finite norm divided by the stable norm. The zero extension is part of the definition; no inverse of $D_N$ on the full space is used.

Let $\mathcal T_N$ denote the normalized finite native pairing, and let

$$
\mathcal H_N(Z)
=\operatorname{Exp}\!\left[\frac{q(1-u)}{1-h}ZZ^{-1}\right].
$$

For symmetric functions $f,g$ of the same degree, set

$$
I_N(f,g)=\mathcal T_N\bigl(\mathcal H_N(Z)f(Z)g(Z^{-1})\bigr).
$$

Then

$$
\boxed{
I_N(f,g)=\operatorname{Tr}_{\Lambda}
\bigl(q^L B_gD_NM_f\bigr).
}
\tag{5}
$$

To prove (5), expand the bath as $\sum_\rho q^{|\rho|}P_\rho(Z)Q_\rho(Z^{-1})$ and take the trace in the stable $P$ basis with its dual $Q$ basis. Its $\rho$ term is

$$
q^{|\rho|}
\langle gQ_\rho,D_N(fP_\rho)\rangle_{h,u},
$$

which is exactly the finite pairing of $fP_\rho$ and $gQ_\rho$. If $\ell(\rho)>N$, multiplication by $f$ has no component of length at most $N$: this is either the usual skew containment rule or the fact that the kernel of specialization to $N$ variables is an ideal. Therefore the zero-extended full trace introduces no additional term. In particular, (3) can be used directly, with no finite-compression commutator correction.

## Paired cycle mark

For an operator $A$ of degree $-m$, graded cyclicity gives

$$
\operatorname{Tr}(q^L[A,X])
=(1-q^m)\operatorname{Tr}(q^LAX)
\tag{6}
$$

whenever the traces are degree balanced. Apply this repeatedly, using that the $C_m$ commute. If $\nu=(\nu_1,\ldots,\nu_k)$ and $M_\nu=\prod_iM_{\nu_i}$, then

$$
\boxed{
\prod_{m\in\nu}(1-q^m)(1-u^m)\,
I_N(p_\nu,p_\nu)
=\operatorname{Tr}\!\left(
q^L\operatorname{ad}_{C_{\nu_k}}\cdots
\operatorname{ad}_{C_{\nu_1}}(D_NM_\nu)
\right).
}
\tag{7}
$$

This identity retains the full $D_N$ in the commutator.

There is also an exact all-cycle Leibniz formula. Let $n_m=m_m(\nu)$ and $c_m=m(1-h^m)$. For a choice $0\leq k_m\leq n_m$, let $\kappa$ have multiplicities $k_m$. Then

$$
\begin{aligned}
\prod_m\operatorname{ad}_{C_m}^{n_m}(D_NM_\nu)
={}&\sum_{0\leq k_m\leq n_m}
\left[
\prod_m
\binom{n_m}{k_m}\frac{n_m!}{k_m!}
c_m^{\,n_m-k_m}
\right]\\
&\hspace{8mm}\times
\left(\prod_m\operatorname{ad}_{C_m}^{k_m}D_N\right)
M_\kappa.
\end{aligned}
\tag{8}
$$

Indeed, choose the $k_m$ commutators that hit $D_N$; the other $n_m-k_m$ differentiate $M_m^{n_m}$ by (3). Different modes commute, so the one-mode identities multiply. Equation (8) separates scalar bulk contractions from density derivatives without replacing the latter by diagonal eigenvalue masses.

## Completion of the paired source

Define

$$
X_A=\sum_{m\geq1}\frac{p_m[A]M_m}{m(1-h^m)},
\qquad
Y_B=\sum_{m\geq1}\frac{p_m[B]C_m}{m(1-h^m)}
=\sum_{m\geq1}p_m[B]\partial_{p_m},
\qquad
T_B=e^{Y_B}.
\tag{9}
$$

Thus $T_B$ is ordinary translation in power-sum coordinates and is independent of $h,u$. Let $P_{A/(1-h)}=e^{X_A}$ denote Cauchy multiplication, and put

$$
\Pi_h(A,B)=\operatorname{Exp}\!\left[\frac{AB}{1-h}\right].
$$

The exact asymmetric native source is

$$
\operatorname{Exp}\!\left[\frac{AZ}{1-h}\right]
\operatorname{Exp}\!\left[-\frac{(1-q)(1-u)BZ^{-1}}{1-h}\right].
$$

Consequently (5), degree by degree in the source alphabets, gives

$$
K_N(A,B)
=\operatorname{Tr}\!\left(
q^Le^{-Y_B+Y_{qB}}D_Ne^{X_A}
\right).
\tag{10}
$$

Here $p_m[qB]=q^mp_m[B]$, and the minus sign in the second exponential is plethystic.

Graded cyclicity moves $e^{Y_{qB}}$ from the left of the trace to $e^{Y_B}$ on the right. Since

$$
[X_A,Y_B]=-\sum_{m\geq1}
\frac{p_m[A]p_m[B]}{m(1-h^m)}I,
$$

the scalar Baker–Campbell–Hausdorff identity yields

$$
\boxed{
\Pi_h(A,B)K_N(A,B)
=\operatorname{Tr}\!\left(
q^LT_{-B}D_NT_BP_{A/(1-h)}
\right).
}
\tag{11}
$$

In detail, the right side of (10) first becomes
$\operatorname{Tr}(q^Le^{-Y_B}D_Ne^{X_A}e^{Y_B})$; commuting the last two exponentials produces precisely $\Pi_h^{-1}$. Thus the external factor is canceled as a formal identity before any norm estimate.

Retain the complete grand factor

$$
R_\infty=(\xi;q)_\infty(\xi u;u)_\infty,
\qquad
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty}.
\tag{12}
$$

The transformed paired Ward kernel is therefore

$$
\boxed{
\widehat{\mathcal A}_h(A,B)
=R_\infty\sum_{N\geq0}\xi^NW_N
\operatorname{Tr}\!\left(q^LT_{-B}D_NT_BP_{A/(1-h)}\right).
}
\tag{13}
$$

There is no additional $(q;q)_N$ factor. Equivalently, with the complete degree-preserving density

$$
G_\xi=R_\infty\sum_{N\geq0}\xi^NW_ND_N,
\tag{14}
$$

equation (13) reads
$\widehat{\mathcal A}_h=\operatorname{Tr}(q^LT_{-B}G_\xi T_BP_{A/(1-h)})$.

## Schur contraction and centralizer

For $\eta\vdash r$, use the ordinary Hall pairing separately in $A,B$, and write

$$
\mathcal C_\eta
=\langle\widehat{\mathcal A}_h,s_\eta[AB]\rangle_{A,B},
\qquad
(1-h)_\nu=\prod_{m\in\nu}(1-h^m).
$$

The translation-conjugation expansion is

$$
T_{-B}D_NT_B
=\sum_\nu\frac{(-1)^{\ell(\nu)}p_\nu[B]}{z_\nu}
\operatorname{ad}_{p_{\nu_{\ell(\nu)}}^\perp}\cdots
\operatorname{ad}_{p_{\nu_1}^\perp}D_N.
\tag{15}
$$

Combining (15) with

$$
P_{A/(1-h)}
=\sum_\kappa\frac{p_\kappa[A]M_\kappa}
{z_\kappa(1-h)_\kappa},
\qquad
s_\eta[AB]=\sum_{\nu\vdash r}
\frac{\chi^\eta(\nu)}{z_\nu}p_\nu[A]p_\nu[B],
$$

gives

$$
\boxed{
\mathcal C_\eta
=R_\infty\sum_{N\geq0}\xi^NW_N
\sum_{\nu\vdash r}
\frac{(-1)^{\ell(\nu)}\chi^\eta(\nu)}
{z_\nu(1-h)_\nu}
\operatorname{Tr}\!\left[
q^L
\left(
\operatorname{ad}_{p_{\nu_{\ell(\nu)}}^\perp}\cdots
\operatorname{ad}_{p_{\nu_1}^\perp}D_N
\right)M_\nu
\right].
}
\tag{16}
$$

The two Hall pairings supply $z_\nu^2$, while the two source expansions and the character expansion supply $z_\nu^{-3}$. Hence exactly the original single $z_\nu^{-1}$ remains. Equivalently, replace $(-1)^{\ell(\nu)}\chi^\eta(\nu)$ by $(-1)^r\chi^{\eta'}(\nu)$.

The $N=0$ term is a useful normalization check. Since $p_m^\perp P_{\varnothing}=0$,

$$
\operatorname{ad}_{p_{\nu_{\ell(\nu)}}^\perp}\cdots
\operatorname{ad}_{p_{\nu_1}^\perp}P_{\varnothing}
=(-1)^{\ell(\nu)}P_{\varnothing}p_\nu^\perp,
$$

and the trace after multiplication by $M_\nu$ is $(-1)^{\ell(\nu)}z_\nu$. Thus the $N=0$ contribution to (16) is exactly

$$
R_\infty\mathcal Z(h)
\sum_{\nu\vdash r}\frac{\chi^\eta(\nu)}{(1-h)_\nu},
\qquad
\mathcal Z(h)=(h;h)_\infty^{-1}.
\tag{17}
$$

This is $\langle R_\infty\mathcal Z\Pi_h,s_\eta[AB]\rangle$, with no residual $z_\nu^{-1}$ in this stable term.

## Complete grand eigenvalue

The rank sum in (14) can be performed exactly at each native Macdonald eigenvector. This scalar resummation keeps the full grand normalization.

For $\lambda\neq\varnothing$, put $\ell=\ell(\lambda)$ and define the positive series

$$
F_\lambda(x)=
\frac1{
(xu^\ell h^{\lambda_1};h)_\infty
\displaystyle\prod_{i=1}^{\ell-1}
(xu^{\ell-i}h^{\lambda_{i+1}};h)_{\lambda_i-\lambda_{i+1}+1}
(xh;h)_{\lambda_\ell}}
=\sum_{j\geq0}f_{\lambda,j}(h,u)x^j.
\tag{18}
$$

Set $F_{\varnothing}(x)=(xh;h)_\infty^{-1}$ and $\ell(\varnothing)=0$. Every $f_{\lambda,j}$ has nonnegative joint $(h,u)$ coefficients. Direct cancellation of successive row factors gives

$$
W_{K+\ell}D_{K+\ell,\lambda}
=\frac{F_\lambda(u^K)}{(u;u)_K},
\qquad K\geq0.
\tag{19}
$$

The $u$-binomial identity and
$R_\infty=(\xi q;q)_\infty(\xi;u)_\infty$
then imply that the eigenvalue $g_\lambda$ of $G_\xi$ is

$$
\boxed{
g_\lambda(\xi;q,h,u)
=(\xi q;q)_\infty\,\xi^\ell
\sum_{j\geq0}f_{\lambda,j}(h,u)(\xi;u)_j.
}
\tag{20}
$$

Indeed,
$\sum_{K\geq0}\xi^Ku^{Kj}/(u;u)_K=(\xi u^j;u)_\infty^{-1}$.
The factor $1-\xi$ in $(\xi;q)_\infty$ is essential: it completes $(\xi u;u)_\infty$ to $(\xi;u)_\infty$ before the cancellation.

For fixed radii $0\leq\rho,Q,H,U<1$, the positive function in (18) satisfies

$$
F_\lambda(1;H,U)\leq\frac{\mathcal Z(H)}{(U;U)_\ell}.
\tag{21}
$$

To see this, remove the initial factor of the top infinite product and of each middle finite product. Their Hall charges are exactly $1,\ldots,\ell$, and their reciprocal product is bounded by $(U;U)_\ell^{-1}$. The remaining factors cover thermal exponents $1,2,\ldots$ exactly once: the bottom interval is $1,\ldots,\lambda_\ell$, the successive intervals are $\lambda_{i+1}+1,\ldots,\lambda_i$, and the top interval is $\lambda_1+1,\ldots$. Dropping their nonnegative Hall charges gives $\mathcal Z(H)$.

Consequently the scalar eigenvalue has the joint coefficient bound

$$
\boxed{
\|g_\lambda\|_{\rho,Q,H,U}
\leq
\rho^\ell(-\rho Q;Q)_\infty(-\rho;U)_\infty
\frac{\mathcal Z(H)}{(U;U)_\ell}.
}
\tag{22}
$$

Equation (22) controls a scalar eigenvalue only. The Macdonald eigenprojectors depend on $h,u$, so it does not bound $G_\xi$ in the power-sum basis or estimate the commutator trace in (16).

## Oscillator resummation of the Schur source

The complete family in (16) also has an exact generating formula that keeps the cycle diagonal. Let $Z$ be an auxiliary alphabet and, for each $m\geq1$, set

$$
t_m=-\frac{p_m[Z]}{1-h^m},
\qquad
v_m=\frac{q^m+t_m}{1+t_m}.
$$

Define $S_{\mathbf v}$ on the power-sum basis by
$S_{\mathbf v}p_\nu=\prod_m v_m^{m_m(\nu)}p_\nu$.
Then, as a formal source series,

$$
\boxed{
\sum_\eta\mathcal C_\eta s_\eta[Z]
=\prod_{m\geq1}(1+t_m)^{-1}
\operatorname{Tr}_{\Lambda}(S_{\mathbf v}G_\xi).
}
\tag{23}
$$

To prove this, the one-mode identity for $a=\partial_p$, $a^\dagger=p$, and any degree-preserving diagonal block $D$ is

$$
\sum_{k\geq0}\frac{t^k}{k!}
\operatorname{Tr}\bigl(Q^n\operatorname{ad}_a^k(D)(a^\dagger)^k\bigr)
=\frac1{1+t}\sum_{n\geq0}d_{nn}
\left(\frac{Q+t}{1+t}\right)^n.
\tag{24}
$$

For the matrix unit $P_n$, the coefficient on the left, including $1/k!$, is

$$
\sum_{s=0}^{\min(k,n)}
(-1)^{k-s}Q^{n-s}
\binom ns\binom{n+k-s}{k-s}.
$$

Writing $k=s+j$ and summing first in $j$ gives
$(Q+t)^n/(1+t)^{n+1}$, proving (24). Off-diagonal matrix entries do not contribute to this trace. Applying (24) independently in every mode, with $Q=q^m$, proves (23): the factor $m^{m_m(\nu)}$ from $p_m^\perp=m\partial_{p_m}$ cancels that factor in $z_\nu$, and the Frobenius identity
$p_\nu[Z]=\sum_\eta\chi^\eta(\nu)s_\eta[Z]$
retains the full character sum.

The row series $\sum_{r\geq0}z^r\mathcal C_{(r)}$ is obtained by $p_m[Z]=z^m$, and the column series by $p_m[Z]=(-1)^{m-1}z^m$. For $G_\xi=P_{\varnothing}$, (23) gives the stable row or column product; for $G_\xi=I$, each mode equals $(1-q^m)^{-1}$ and all source dependence cancels. Formula (23) is an exact trace reduction, not a coefficient norm estimate for the substituted operator.

## Remaining estimate

Equations (13), (16), and (23) retain the entire finite density and the complete grand prefactor. They cancel both independent activity marks and the bulk Cauchy contraction before taking absolute values. The unresolved analytic step is a uniform bound for the grouped translation commutator in (16), or equivalently for the substituted trace in (23), at the required source degree.

There is no automatic extra factor $1-h$ in an individual density difference. If $\lambda$ is obtained from $\rho$ by adding $(i,j)$ inside the finite chamber and $x=h^{j-1}u^{N-i}$, then

$$
\frac{D_{N,\lambda}}{D_{N,\rho}}
=\frac{1-ux}{1-hx},
\qquad
D_{N,\lambda}-D_{N,\rho}
=D_{N,\rho}\frac{(h-u)x}{1-hx}.
\tag{25}
$$

Consequently the single explicit factor $(1-h)_\nu^{-1}$ in (16) is not by itself a proof of a $\delta^{-r}$ Wiener estimate. Bounds for isolated eigenvalues, for separate projectors, or for a truncation of the density do not supply the missing grouped estimate.
