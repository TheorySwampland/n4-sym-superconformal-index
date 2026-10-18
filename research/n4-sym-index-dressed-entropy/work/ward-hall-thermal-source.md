# Hall thermal source in a finite Macdonald pairing

At $q=0$, eliminating the external thermal bath turns the complete finite source into a constant term with ordinary Macdonald parameters $(h,u)$, both in the unit disk. The virtual activity $(u-h)/(1-h)$ is retained until the Haar factor has combined with it. The resulting formula keeps the complete factor $(\xi u;u)_\infty$ and every finite-width contribution. Cancelling both the finite norm and the pure-$u$ factors of the integral Macdonald form gives the paired-source bound (17), with a universal source-degree cost $\exp O(r\log r)$ and partition pressure strictly below the unrestricted pressure for every fixed $U<1$.

## Affine bath elimination

Use the original modified Ward operator $\mathsf R_\xi(0,u)$ and the Hall creation and translation operators

$$
P_Bf[X]=\Omega[BX]f[X],\qquad T_Af[X]=f[X+A],\qquad
\Omega[C]=\exp\left(\sum_{m\geq1}\frac{p_m[C]}m\right).
$$

Let $L$ denote degree, and set

$$
\mathcal A_h(A,B)=\operatorname{Tr}h^LT_A\mathsf R_\xi P_B,
\qquad \Pi_h(A,B)=\Omega\!\left[\frac{AB}{1-h}\right],
\qquad \mathcal Z(h)=(h;h)_\infty^{-1}.
$$

The exact two-copy operator in [ward-partial-trace.md](ward-partial-trace.md) substitutes, in mode $m$,
$x\mapsto u^mx+y$ and $y\mapsto y-(1-u^m)x$.
For clarity, suppress $m$ and write $v=u^m$, $t=h^m$, $a=p_m[A]$, $b=p_m[B]$. Closing the external oscillator after $t^{y\partial_y}T_a\Gamma_*P_b$ solves

$$
y=ty+a-(1-v)x,
\qquad y_* =\frac{a-(1-v)x}{1-t}.
$$

The affine trace is therefore

$$
\frac1{1-t}\exp\!\left(\frac{ab}{m(1-t)}\right)
\exp\!\left(\frac{(v-1)bx}{m(1-t)}\right)
f\!\left(\frac{v-t}{1-t}x+\frac a{1-t}\right).
$$

Multiplying the modes proves

$$
\boxed{
\frac{\mathcal A_h(A,B)}{\Pi_h(A,B)}
=(\xi u;u)_\infty\mathcal Z(h)
\operatorname{Tr}\left(
P_{(u-1)B/(1-h)}\Psi_w T_{A/(1-h)}T_\xi
\right),\qquad
w_m=\frac{u^m-h^m}{1-h^m}.
}
\tag{1}
$$

Here $T_\xi s_\lambda=\xi^{\lambda_1}s_\lambda$ at $q=0$. Every fraction in an alphabet is plethystic; for example $p_m[(u-1)/(1-h)]=(u^m-1)/(1-h^m)$. In particular, replacing the virtual numerator $u-h$ by its absolute value before taking the trace is not part of (1).

## Width projection and normalization

Let $\Pi_N^{\rm width}$ project onto Schur functions with $\lambda_1\leq N$. The exact identity

$$
T_\xi=(1-\xi)\sum_{N\geq0}\xi^N\Pi_N^{\rm width}
\tag{2}
$$

reduces (1) to a finite-variable pairing. Write $\epsilon$ for the sign alphabet $p_m[\epsilon]=(-1)^{m-1}$. Conjugating by $\omega$ changes width to length and changes both source alphabets to their products with $\epsilon$; it leaves $\Psi_w$ unchanged. The coherent-state Haar formula for the length projection then gives, for $N\geq1$ and $Z=z_1+\cdots+z_N$,

$$
\operatorname{Tr}\left(P_C\Psi_wT_D\Pi_N^{\rm width}\right)
=\mathbb E_{U(N)}\Omega[wZZ^{-1}+\epsilon DZ+\epsilon CZ^{-1}].
\tag{3}
$$

The Haar factor combines with the virtual activity exactly:

$$
(1-z)\exp\left(\sum_{m\geq1}\frac{w_mz^m}{m}\right)
=\frac{(z;h)_\infty}{(uz;h)_\infty}.
$$

Define the normalized finite Macdonald pairing

$$
\langle F,G\rangle_{N;h,u}
=\frac{\operatorname{CT}_z F(Z)G(Z^{-1})\Delta_N(Z;h,u)}
{\operatorname{CT}_z\Delta_N(Z;h,u)},\qquad
\Delta_N=\prod_{i\ne j}\frac{(z_i/z_j;h)_\infty}{(uz_i/z_j;h)_\infty}.
\tag{4}
$$

Thus the vacuum has norm one. The scalar mass in (3) is the finite Macdonald constant term, including its diagonal factors:

$$
\boxed{
Z_N(h,u)=\mathbb E_{U(N)}\Omega[wZZ^{-1}]
=\frac{(h;h)_\infty}{(u;u)_N(u^Nh;h)_\infty},\qquad Z_0=1.
}
\tag{5}
$$

For example, the usual constant-term product gives
$Z_N=\prod_{i=1}^N(hu^{i-1};h)_\infty/(u^i;h)_\infty$;
separating the first factor of each denominator telescopes to (5).

Equations (1)–(5) give the complete paired-source formula

$$
\boxed{
\frac{\mathcal A_h(A,B)}{\Pi_h(A,B)}
=(\xi u;u)_\infty(1-\xi)
\sum_{N\geq0}\frac{\xi^N}{(u;u)_N(u^Nh;h)_\infty}
\left\langle
\Omega\!\left[\frac{\epsilon AZ}{1-h}\right],
\Omega\!\left[\frac{\epsilon(u-1)BZ}{1-h}\right]
\right\rangle_{N;h,u}.
}
\tag{6}
$$

At $N=0$, the pairing means evaluation of both arguments at the empty alphabet. The scalar factor $(\xi u;u)_\infty$ has not been separated into individual spectral-projector estimates.

## Finite Schur insertion

For $|\alpha|=|\beta|=r$, the coefficient of $s_\alpha[A]s_\beta[B]$ in the pairing in (6) is exactly

$$
\begin{aligned}
I^{(N)}_{\alpha\beta}(h,u)
&=\left\langle
s_\alpha\!\left[\frac{\epsilon Z}{1-h}\right],
s_\beta\!\left[\frac{\epsilon(u-1)Z}{1-h}\right]
\right\rangle_{N;h,u}\\
&=(-1)^r\left\langle
s_{\alpha'}\!\left[\frac{Z}{1-h}\right],
s_\beta\!\left[\frac{(1-u)Z}{1-h}\right]
\right\rangle_{N;h,u}.
\end{aligned}
\tag{7}
$$

The second equality uses $s_\alpha[\epsilon X]=s_{\alpha'}[X]$ and $p_m[\epsilon(u-1)]=(-1)^m(1-u^m)$. Distinct source degrees have zero pairing. This is a finite homogeneous insertion of degree $r$, irrespective of the external degree of the original Ward trace.

For ordinary $P_\lambda(Z;h,u)$, write $b_\lambda=\langle P_\lambda,P_\lambda\rangle_{h,u}^{-1}$ for the stable inverse norm. The finite normalized norm is

$$
\langle P_\lambda,P_\kappa\rangle_{N;h,u}
=\delta_{\lambda\kappa}\frac{D_{N,\lambda}}{b_\lambda},\qquad
D_{N,\lambda}=\prod_{i=1}^{\ell(\lambda)}
\frac{(u^{N-i+1};h)_{\lambda_i}}
{(hu^{N-i};h)_{\lambda_i}},\qquad \ell(\lambda)\leq N.
\tag{8}
$$

This is the ordinary normalized norm used in [ward-super-projector.md](ward-super-projector.md), now entirely inside its original chamber. Thus (7) has a spectral expansion involving only $\lambda\vdash r$ of length at most $N$. At stable rank, the native metric $(1-h^m)/(1-u^m)$ cancels the multiplier $(1-u^m)/(1-h^m)$ in its second source. At finite rank the factors $D_{N,\lambda}$ remain, so that stable cancellation alone is not a bound for (7).

## Scalar and finite-norm cancellation

Set $W_N=((u;u)_N(u^Nh;h)_\infty)^{-1}$. For nonempty $\lambda$ of length $\ell\leq N$, all numerators in $W_ND_{N,\lambda}$ cancel:

$$
\boxed{
W_ND_{N,\lambda}
=\frac1{(u;u)_{N-\ell}}
\frac1{(u^Nh^{\lambda_1};h)_\infty}
\prod_{i=1}^{\ell-1}
\frac1{(u^{N-i}h^{\lambda_{i+1}};h)_{\lambda_i-\lambda_{i+1}+1}}
\frac1{(u^{N-\ell}h;h)_{\lambda_\ell}}.
}
\tag{9}
$$

The $h^0$ numerator in row $i$ cancels $1-u^{N-i+1}$ in $(u;u)_N$. Each remaining row numerator cancels the preceding row denominator, while the first row cancels the initial segment of the infinite product. This proves (9) directly, including $N=\ell$.

Every factor in (9) is reciprocal and has nonnegative coefficients. The finite products have exactly $\lambda_1+\ell-1\leq r$ factors. Consequently, for $0<H,U<1$ and $\delta=1-H$,

$$
\boxed{
\|W_ND_{N,\lambda}\|_{H,U}
\leq\frac{\mathcal Z(H)}{(U;U)_\infty}\,
\delta^{-(\lambda_1+\ell-1)}
\leq\frac{\mathcal Z(H)}{(U;U)_\infty}\,\delta^{-r}.
}
\tag{10}
$$

This bound is uniform in $N\geq\ell$ and has no exponential base depending on $U$. It estimates the scalar and finite-norm multiplier together. It does not estimate the two source expansion coefficients or the remaining factor $b_\lambda^{-1}$ in (8).

## Integral-form cancellation

For $\lambda\vdash r$, define

$$
\begin{gathered}
c_\lambda=\prod_{s\in\lambda}(1-h^{a(s)}u^{l(s)+1}),\qquad
c'_\lambda=\prod_{s\in\lambda}(1-h^{a(s)+1}u^{l(s)}),\qquad
J_\lambda=c_\lambda P_\lambda,\qquad b_\lambda=\frac{c_\lambda}{c'_\lambda},\\
d_\lambda(u)=\prod_{a(s)=0}(1-u^{l(s)+1})
=\prod_{j\geq1}(u;u)_{m_j(\lambda)},\qquad
\overline J_\lambda=\frac{J_\lambda}{d_\lambda},\qquad
\mathcal H_\lambda[X]=J_\lambda\!\left[\frac{X}{1-u};h,u\right].
\end{gathered}
\tag{11}
$$

The quotient $\overline J_\lambda$ is polynomial in $h,u$, coefficientwise as a symmetric function. To see this, [Mandelshtam, Theorem 1.1 and equation (1.3)](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/probabilistic-operators-for-nonattacking-tableaux-and-a-compact-formula-for-the-symmetric-macdonald-polynomials/D2A0A492ED4CF1D28EB933C217792DA4) expresses $P_\lambda$ as a filling sum without a scalar prefactor, whose denominators all have the form $1-h^a u^b$ with $a\geq1$. Thus $P_\lambda$ is regular along every pure-$u$ cyclotomic divisor over $\mathbb Q(h)$. Since $J_\lambda$ is polynomial, the full pure-$u$ factor $d_\lambda$ of $c_\lambda$ divides every coefficient of $J_\lambda$, including multiplicities. This divisibility is an inference from the cited formula.

For a degree-$r$ symmetric polynomial $F=\sum_\alpha F_\alpha(h,u)s_\alpha$, use the coefficient norm

$$
\|F\|_{\mathrm{dim};H,U}
=\sum_{\alpha\vdash r}f^\alpha\sum_{i,j\geq0}|[h^iu^j]F_\alpha|H^iU^j.
$$

The transformed form $\mathcal H_\lambda=u^{n(\lambda)}\widetilde H_\lambda(h,u^{-1})$ is Schur-positive, and at $(h,u)=(1,1)$ it is $p_1^r$. These are the Macdonald positivity and regular-representation consequences of [Haiman's $n!$ theorem](https://arxiv.org/abs/math/0010246). Consequently,

$$
\|\mathcal H_\lambda\|_{\mathrm{dim};1,1}=r!,\qquad
\|J_\lambda\|_{\mathrm{dim};1,1}\leq2^r r!.
\tag{12}
$$

For the second inequality, apply $X\mapsto(1-u)X$ to the first expression. The restriction identity $\sum_{\alpha\vdash r-k,\beta\vdash k}c_{\alpha\beta}^{\gamma}f^\alpha f^\beta=f^\gamma$ and the induction dimension $\dim(s_\alpha s_{\beta'})=\binom rk f^\alpha f^\beta$ bound the coefficient norm of $s_\gamma[(1-u)X]$ by $2^r f^\gamma$.

Also $\deg_u J_\lambda\leq n(\lambda)+r\leq r(r+1)/2$. Polynomial division by one factor $1-u^k$ increases the coefficient norm of a polynomial of $u$-degree at most $D$ by at most $\lfloor D/k\rfloor+1\leq D+1$: each quotient coefficient is a partial sum of coefficients in one residue class modulo $k$. There are $\ell(\lambda)\leq r$ factors in $d_\lambda$. Hence, for $r\geq1$,

$$
\boxed{
\|\overline J_\lambda\|_{\mathrm{dim};1,1}
\leq 2^r r!\,(r^2+1)^r.
}
\tag{13}
$$

The denominator $c_\lambda/d_\lambda$ has $r-\ell(\lambda)$ factors, each with strictly positive $h$-power. The denominator $c'_\lambda$ has $r$ such factors. No pure-$u$ denominator remains in these two products.

## Paired-source bound

Let $K_{N,r}(A,B)$ be the component of source bidegree $(r,r)$ of the pairing in (6). Macdonald Cauchy and (8) give

$$
\boxed{
\begin{aligned}
K_{N,r}(A,B)
&=(-1)^r\sum_{\substack{\lambda\vdash r\\\ell(\lambda)\leq N}}
D_{N,\lambda}\,Q_\lambda[B]\,
P_\lambda\!\left[\frac{\epsilon A}{1-u}\right]\\
&=(-1)^r\sum_{\substack{\lambda\vdash r\\\ell(\lambda)\leq N}}
\frac{D_{N,\lambda}\,\overline J_\lambda[B]\,
\mathcal H_\lambda[\epsilon A]}
{(c_\lambda/d_\lambda)c'_\lambda}.
\end{aligned}
}
\tag{14}
$$

Indeed, the first Cauchy source is $\epsilon A/(1-u)$ and the second is $-\epsilon B$, with $p_m[-\epsilon]=(-1)^m$. Homogeneity of the second source supplies $(-1)^r$. This explains both the sign and the single occurrence of the finite norm ratio $D_{N,\lambda}$.

For a bidegree-$(r,r)$ series $K=\sum_{\alpha,\beta}K_{\alpha\beta}s_\alpha[A]s_\beta[B]$, define $\|K\|_{\mathrm{dim}\otimes\mathrm{dim};H,U}=\sum_{\alpha,\beta}f^\alpha f^\beta\|K_{\alpha\beta}\|_{H,U}$. Set

$$
\mathcal Z_U(H)=\frac1{(UH;H)_\infty},\qquad
C_r=4^r(r!)^2(r^2+1)^r\quad(r\geq1),\qquad C_0=1.
$$

In (9), $N\geq1$ and $\lambda_1\geq1$ imply
$(U^NH^{\lambda_1};H)_\infty^{-1}\leq\mathcal Z_U(H)$.
The number of remaining reciprocal factors in (9) and (14), combined, is

$$
(\lambda_1+\ell-1)+(r-\ell)+r=2r+\lambda_1-1\leq3r.
$$

Every such factor has coefficient norm at most $\delta^{-1}$ for $\delta=1-H$. Combining (12)–(14), summing over at most $p(r)\leq2^r$ partitions, and using $\omega$-invariance of the dimension norm proves the uniform bound

$$
\boxed{
\|W_NK_{N,r}\|_{\mathrm{dim}\otimes\mathrm{dim};H,U}
\leq\frac{C_r}{(U;U)_\infty}\,
\delta^{-3r}\mathcal Z_U(H),\qquad N\geq1, r\geq0.
}
\tag{15}
$$

For $r=0$, this follows directly from $K_{N,0}=1$ and the definition of $W_N$. For $r>0$, $K_{0,r}=0$. If the kernel is paired in the Hall metric with $s_\eta[AB]$, $|\eta|=r$, the right-hand side of (15) can be multiplied by $f^\eta$ to bound that contraction, because every Kronecker coefficient $g(\eta,\alpha,\beta)$ is at most $f^\eta f^\alpha f^\beta$.

Finally define the source remainder

$$
\mathcal E_h(A,B)
=\frac{\mathcal A_h(A,B)}{\Pi_h(A,B)}
-(\xi;u)_\infty\mathcal Z(h).
\tag{16}
$$

The subtracted term is exactly the $N=0$ contribution in (6). For $0<\rho,H,U<1$, summing $N\geq1$ only after (15) gives

$$
\boxed{
\|\mathcal E_{h;(r,r)}\|_{\mathrm{dim}\otimes\mathrm{dim};\rho,H,U}
\leq A(\rho,U)C_r\delta^{-3r}\mathcal Z_U(H),\qquad
A(\rho,U)=\frac{\rho(1+\rho)(-\rho U;U)_\infty}
{(1-\rho)(U;U)_\infty}.
}
\tag{17}
$$

The coefficient norm on the left includes all powers of $\xi,h,u$. The factor $A(\rho,U)$ may depend on the fixed radii, while $C_r$ is independent of them. The pressure is strictly smaller than the unrestricted partition pressure: writing $H=e^{-\varepsilon}$,

$$
\log\mathcal Z_U(H)
=\sum_{m\geq1}\frac{U^m}{m(e^{\varepsilon m}-1)}
\leq\frac{\operatorname{Li}_2(U)}\varepsilon
<\frac{\pi^2}{6\varepsilon}.
\tag{18}
$$

## Interpretation

The identities first hold coefficientwise in the source alphabets, the fugacity, and the graded thermal expansion. For $|h|,|u|<1$, the constant terms in (4) use equal-radius circles and convergent $h$-Pochhammer products; no continuation through a Macdonald parameter outside the unit disk is involved. Fixed source degree reduces (8) to finitely many partitions. The full finite-degree expressions are continued from the generic parameters in these identities, rather than by assigning separate meanings to singular intermediate basis coefficients.

Equations (6), (14), and (17) provide the exact paired finite-Schur insertion and a bound for the complete source remainder. The only external results used for the polynomial quotient estimate are the primary compact filling formula and Macdonald positivity cited above. The source-degree cost is $\exp O(r\log r)$, multiplied by $\delta^{-3r}$; this note does not convert that cost into a character theorem or claim a bound for arbitrary linear-size tails.
