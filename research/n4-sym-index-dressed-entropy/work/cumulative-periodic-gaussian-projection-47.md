# Periodic Gaussian and the finite rank cutoff

Date: 2026-10-25. Batch 47, baseline `6ef4c95`. The exploration entry was reread in full. This note contracts the independent physical-mode Gaussian through the exact periodic Hall–Littlewood finite-cutoff formula. The complete quadratic normalization is retained. It cancels the reference factors but changes the one-denominator centered source $y$ back to $h=y/(1+y)$, reproducing the original finite-rank integral.

The identity retains all multiplicity sites and is valid on each finite physical jet. It supplies no smaller shell-rank norm and no linear shell-height estimate by itself. No numerical calculation or old check is used.

## Source and finite cutoff operator

Use physical variables $t,u,v,p,q$, with $pq=tuv$, and

$$
f_k=t^k+(1-t^k)g_k,
\qquad
g_k=u^k+(1-u^k)h_k,
\qquad
y_k=\frac{h_k}{1-h_k}.
\tag{1}
$$

For the actual source,

$$
y_k=\frac{v^k-p^k-q^k+(pq)^k}{1-v^k},
\qquad
1+y_k=\frac{(1-p^k)(1-q^k)}{1-v^k}.
\tag{2}
$$

Let $Z_t=(t;t)_\infty$ and $Z_u=(u;u)_\infty$. In the stable Hall–Littlewood space with parameter $t$, define the diagonal cutoff

$$
\mathsf F_NP_\lambda
=\begin{cases}
\displaystyle\frac{Z_t}{(t;t)_{N-\ell(\lambda)}}P_\lambda,
&\ell(\lambda)\le N,\\
0,&\ell(\lambda)>N.
\end{cases}
\tag{3}
$$

This is the length cutoff convolved with the independent $t$-geometric shift. It is not an idempotent projection. If
$\rho_g=(\prod_k(1-g_k))\Psi_g$, the exact normalized finite-rank index is

$$
R_N=\operatorname{Tr}(\rho_g\mathsf F_N).
\tag{4}
$$

Indeed, summing (3) in $N$ gives $Z_t(\zeta;t)_\infty^{-1}L_\zeta$, which recovers the rank trace used in [the centered-source construction](cumulative-meixner-rank-transfer-46.md).

## Displacement as a periodic Hall–Littlewood source

For mode $k$, use canonical oscillators

$$
b_k^\dagger=\sqrt{\frac{1-t^k}{k}}\,p_k,
\qquad
b_k=\sqrt{\frac{k}{1-t^k}}\,\partial_{p_k},
\qquad [b_k,b_l^\dagger]=\delta_{kl}.
\tag{5}
$$

Let $D=\prod_ke^{A_kb_k^\dagger}e^{B_kb_k}$ and use the formal mixed Gaussian

$$
\mathbb E[A_kB_l]
=-\delta_{kl}\frac{y_k}{1-u^k},
\qquad
\mathbb E[A_kA_l]=\mathbb E[B_kB_l]=0.
\tag{6}
$$

The exact displacement identity proved in batch 46 is
$\mathbb E[D\rho_uD^{-1}]=\rho_g$, with $\rho_u=Z_uu^{\mathsf D}$.
Before applying the Gaussian, its density can be put in periodic Hall–Littlewood form. Define alphabets by their power sums

$$
a_k=(1-u^k)A_k\sqrt{\frac{k}{1-t^k}},
\qquad
b_k^{\rm ext}=-(1-u^k)B_k\sqrt{\frac{k}{1-t^k}},
\tag{7}
$$

and define the usual two vertices

$$
\Gamma_+(a)=\exp\sum_{k\ge1}\frac{1-t^k}{k}a_kp_k,
\qquad
\Gamma_-(b^{\rm ext})=\exp\sum_{k\ge1}b_k^{\rm ext}\partial_{p_k}.
\tag{8}
$$

Their normalized periodic density is exactly

$$
\boxed{
D\rho_uD^{-1}
=e^{-S(a,b)}\Gamma_+(a)\rho_u\Gamma_-(b),
\quad
S(a,b)=\sum_{k\ge1}
\frac{1-t^k}{k(1-u^k)}a_kb_k.
}
\tag{9}
$$

Here and below $b_k$ in an alphabet expression means $b_k^{\rm ext}$. To check (9) in one mode with thermal parameter $a_0=u^k$, move the annihilation exponential through $\rho_{a_0}$ and normal order. The resulting creation and annihilation coefficients are $(1-a_0)A_k$ and $-(1-a_0)B_k$, and the scalar is $e^{(1-a_0)A_kB_k}=e^{-S_k}$. Thus the normalization in (9) is part of the conjugation identity.

The induced external-alphabet covariance is

$$
\boxed{
\sigma_k:=\mathbb E[a_kb_k]
=\frac{k(1-u^k)y_k}{1-t^k}.
}
\tag{10}
$$

## Finite-cutoff integral

[He–Wheeler, Corollary 3.2](https://arxiv.org/pdf/2310.03527#page=7) gives the periodic Hall–Littlewood length distribution after the geometric shift, for arbitrary alphabets, with a formal constant-term interpretation. In the present notation its normalized finite-cutoff kernel is

$$
\begin{aligned}
\mathcal K_N(a,b)
&:=\operatorname{Tr}
\left(e^{-S}\Gamma_+(a)\rho_u\Gamma_-(b)\mathsf F_N\right)\\
&=Z_tZ_u\int_{U(N)}
\exp\left[\sum_{k\ge1}\frac{f_k^0}{k}p_k(U)p_{-k}(U)\right]\\
&\quad\times
\exp\left[\sum_{k\ge1}\frac{1-t^k}{k}
\bigl(a_kp_{-k}(U)+b_kp_k(U)\bigr)-S(a,b)\right]dU,
\end{aligned}
\tag{11}
$$

where $f_k^0=t^k+u^k-(tu)^k$ and Haar measure has mass one. To translate the source formula to (11), combine its two-axis deformed Vandermonde with the diagonal factors; their product is the reference weight displayed here. Its alphabet normalization leaves exactly $e^{-S}$. In particular, no high-site analytic contribution is discarded in (11).

## Exact Gaussian contraction

For one formal mixed Gaussian with covariance $\sigma$, direct Wick expansion gives

$$
\mathbb E\exp(-d ab+Ja+Kb)
=\frac1{1+d\sigma}
\exp\left(\frac{\sigma JK}{1+d\sigma}\right).
\tag{12}
$$

The constant term of $1+d\sigma$ is one in the source variables. In (11), take

$$
d_k=\frac{1-t^k}{k(1-u^k)},\qquad
J_k=\frac{1-t^k}{k}p_{-k}(U),\qquad
K_k=\frac{1-t^k}{k}p_k(U).
\tag{13}
$$

Equations (10) and (13) give $d_k\sigma_k=y_k$ and

$$
\boxed{
\frac{\sigma_kJ_kK_k}{1+d_k\sigma_k}
=\frac{(1-t^k)(1-u^k)}k
\frac{y_k}{1+y_k}\,p_k(U)p_{-k}(U).
}
\tag{14}
$$

Both reference factors cancel as required by the exact displacement. However, the effective source is $y_k/(1+y_k)=h_k$, not $y_k$. Applying (12) in every mode proves

$$
\boxed{
\mathbb E\mathcal K_N(a,b)
=Z_tZ_u\prod_{k\ge1}(1+y_k)^{-1}
\int_{U(N)}\operatorname{PE}
\left[\bigl(f^0+(1-t)(1-u)h\bigr)|\operatorname{Tr}U|^2\right]dU
=R_N.
}
\tag{15}
$$

The plethystic notation in (15) means the full mode sum in (11), with the exact coefficients in (14). The scalar prefactor is precisely the inverse physical stable factor. This derivation verifies the finite-cutoff identification while retaining the required Gaussian quadratic term.

If $e^{-S}$ were omitted before pairing, (12) would incorrectly be replaced by its $d=0$ case. That operation would retain $y$ as the source and would produce a different normalized observable.

The same calculation gives an explicit complete source coefficient. With
$X_k=(1-t^k)(1-u^k)p_k(U)p_{-k}(U)/k$, the ordinary Laguerre generating identity is

$$
[y_k^r]\frac1{1+y_k}
\exp\left(\frac{X_ky_k}{1+y_k}\right)
=(-1)^rL_r(X_k),
\qquad
L_r(X)=\sum_{j=0}^r\binom rj\frac{(-X)^j}{j!}.
\tag{15a}
$$

Consequently $[\mathbf y^\alpha]R_N$ is the two-axis reference integral of
$\prod_k(-1)^{\alpha_k}L_{\alpha_k}(X_k)$, multiplied by $Z_tZ_u$. The lower-degree terms in each polynomial are precisely the normalization contractions; keeping only its highest term again changes the coefficient.

## Physical jet and norm consequence

All these Gaussian operations can be done through a fixed physical height $H$. Since $y_k=O_h(2k)$, only covariance monomials of total weighted order at most $\lfloor H/2\rfloor$ occur. The factors $1/(1+y_k)$ are formal series with constant term one, and every coefficient uses only finitely many terms. Thus (15) is an exact finite-jet identity; it does not require convergence of a full Gaussian source integral at the physical parameters.

Equation (2) makes the denominator change explicit:

$$
\frac{y_k}{1+y_k}
=\frac{v^k-p^k-q^k+(pq)^k}{(1-p^k)(1-q^k)}.
\tag{16}
$$

The one scalar denominator of $y_k$ is therefore not an independent one-denominator norm estimate after the complete projected Gaussian contraction. The resulting expression is the original rank-$N$ integral with its two spin denominators. Its rank has not been replaced by the shell level $K$.

Nor can one automatically sum the absolute independent-source coefficients in (15a) at the physical radius: $\|y_1\|_\tau$ grows on the scale $\tau^{-1}$ as $\tau\downarrow0$. The finite physical substitution is valid coefficientwise, but the cancellation between its different source orders remains part of the required physical coefficient estimate.

The periodic theorem supplies the exact arbitrary-alphabet finite-cutoff identity needed to keep all sites. The remaining task is an additional collective rank-residue or conditional-transfer estimate applied to this complete identity, with a physical source norm and a linear shell-height loss. Neither a naive site cutoff nor deletion of the quadratic normalization yields that estimate. No new bound for the original entropy is claimed.
