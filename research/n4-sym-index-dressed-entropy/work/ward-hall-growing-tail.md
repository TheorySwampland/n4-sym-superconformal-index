# Growing character tail on the Hall axis

On either Hall axis, the complete Ward character trace has the scalar partition asymptotic uniformly for tails of size $b\leq d^\alpha$ for every fixed $\alpha<1/2$. The proof retains the complete spectral sum. Its error is controlled by the strictly smaller partition pressure of a finite Macdonald boundary term. The exponential base in the character tail is one; the constants and the onset may depend on the fixed strict fugacity radii. This is a new derivation awaiting independent review. It does not establish the corresponding statement when both Macdonald parameters are nonzero.

## Statement

Let $\mathsf R_\xi(0,u)$ be the full Ward ratio in the modified Macdonald realization, and put

$$
X_\mu(\xi,u)=\operatorname{Tr}_{\Lambda_d}
\bigl(\mathsf K_\mu\mathsf R_\xi(0,u)\bigr),
\qquad
\mathsf K_\mu p_\nu=\chi^\mu(\nu)p_\nu.
\tag{1}
$$

Write $f^\mu=\dim\mu$, let $p(d)$ be the partition number, and let $\|\cdot\|_{\rho,U}$ denote the joint coefficient norm at $|\xi|=\rho<1$, $|u|=U<1$. Set

$$
R_\infty(\xi,u)=(\xi;u)_\infty,
\qquad A_0=\frac{\pi^2}{6},
\qquad A_U=\operatorname{Li}_2(U)<A_0.
\tag{2}
$$

For every fixed $0\leq\alpha<1/2$ and fixed strict $\rho,U$, there are constants $c>0$ and $d_0$ such that, simultaneously for all $d\geq d_0$ and all partitions

$$
\mu=(d-b,\tau),\qquad \tau\vdash b,\qquad b\leq d^\alpha,
$$

one has

$$
\boxed{
\bigl\|X_\mu-R_\infty\operatorname{Tr}_{\Lambda_d}\mathsf K_\mu\bigr\|_{\rho,U}
\leq f^\tau p(d)e^{-c\sqrt d}.
}
\tag{3}
$$

In particular, after increasing a fixed prefactor to cover the finitely many degrees below $d_0$,

$$
\boxed{
\|X_\mu\|_{\rho,U}
\leq A_\alpha(\rho,U)\,p(d)f^\mu
\qquad (b\leq d^\alpha).
}
\tag{4}
$$

Thus the tail base in this Hall-axis sector is $B=1$, independent of $U$. Parameter exchange gives the same result on $u=0$ with $q$ in place of $u$.

## Complete source and boundary term

Use an independent degree fugacity $h$, and write $\mathcal Z(h)=\prod_{m\geq1}(1-h^m)^{-1}$. The paired Hall kernel of [the quotient-source note](ward-schur-quotient-source.md) is

$$
\mathcal A_h(A,B)=\operatorname{Tr}
\bigl(h^D\Gamma_+(A)\mathsf R_\xi\Gamma_-(B)\bigr),
\qquad
\Pi_h(A,B)=\operatorname{Exp}\!\left[\frac{AB}{1-h}\right].
\tag{5}
$$

Here $\Gamma_+$ is translation and $\Gamma_-$ is multiplication by the Cauchy exponential. The exact bath elimination and finite Macdonald normalization in [the thermal-source note](ward-hall-thermal-source.md) give

$$
\boxed{
\mathcal A_h
=\Pi_h R_\infty
\sum_{N\geq0}\xi^N W_N(h,u)\,\mathcal F_N(A,B;h,u),
\qquad
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty}.
}
\tag{6}
$$

The finite source $\mathcal F_N$ is the normalized finite Macdonald constant-term pairing at the ordinary parameters $(h,u)$. Both parameters lie inside their unit disks. Its degree-$(n,n)$ component has the exact spectral expression

$$
\mathcal F_{N,n}
=(-1)^n\sum_{\substack{\lambda\vdash n\\\ell(\lambda)\leq N}}
D_N(\lambda;h,u)\,
Q_\lambda[B;h,u]\,
P_\lambda\!\left[\frac{\omega A}{1-u};h,u\right],
\tag{7}
$$

where $\omega p_m=(-1)^{m-1}p_m$ and

$$
D_N(\lambda;h,u)
=\prod_{i=1}^{\ell(\lambda)}
\frac{(u^{N-i+1};h)_{\lambda_i}}
{(hu^{N-i};h)_{\lambda_i}}.
\tag{8}
$$

At $N=0$, $\mathcal F_0=1$ and $W_0=\mathcal Z(h)$. Consequently the entire error kernel is

$$
\mathcal A_h-R_\infty\mathcal Z(h)\Pi_h
=\Pi_h\mathcal B_h,
\qquad
\mathcal B_h
=R_\infty\sum_{N\geq1}\xi^N W_N\mathcal F_N.
\tag{9}
$$

The restriction $N\geq1$ in the error is essential. It will supply a strict pressure gap after all finite source operations.

## Finite source estimate

This section records the quantitative consequences of the thermal-source lemma, including the polynomial cancellation needed before a parameter norm is taken. Let $n=|\lambda|>0$ and put

$$
\begin{aligned}
c_\lambda&=\prod_{s\in\lambda}(1-h^{a(s)}u^{\ell(s)+1}),
&c'_\lambda&=\prod_{s\in\lambda}(1-h^{a(s)+1}u^{\ell(s)}),\\
J_\lambda&=c_\lambda P_\lambda=c'_\lambda Q_\lambda,
&H_\lambda[X;h,u]&=J_\lambda[X/(1-u);h,u],\\
d_\lambda(u)&=\prod_{r\geq1}(u;u)_{m_r(\lambda)},
&\widehat c_\lambda&=c_\lambda/d_\lambda.
\end{aligned}
\tag{10}
$$

Every pure-$u$ factor of $c_\lambda$ belongs to $d_\lambda$, and $d_\lambda$ divides $J_\lambda$ coefficientwise. One way to justify the cancellation is the compact filling formula for $P_\lambda$: all its denominators have strictly positive first-parameter exponent, so it has no pole on a pure second-parameter cyclotomic divisor. This is an inference from [Mandelshtam, Theorem 1.1, equation (1.3)](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/probabilistic-operators-for-nonattacking-tableaux-and-a-compact-formula-for-the-symmetric-macdonald-polynomials/D2A0A492ED4CF1D28EB933C217792DA4). Polynomiality of $J_\lambda$ then gives the stated divisibility, with multiplicities. No factor $(1-u^k)^{-1}$ is estimated separately.

For a symmetric polynomial, use the dimension-weighted Schur coefficient norm. [Macdonald positivity](https://arxiv.org/abs/math/0010246), together with $H_\lambda[X;1,1]=p_1^n$, gives

$$
\|H_\lambda\|_{\mathrm{Schur},f;1,1}=n!.
\tag{11}
$$

Plethystic multiplication of the alphabet by $1-u$ costs at most $2^n$ in this norm, by the dimension-weighted internal Cauchy argument of [the whole-source exchange note](ward-elementary-exchange.md). Also $\deg_u J_\lambda\leq n(\lambda)+n\leq n(n+1)/2$. If a polynomial $F(u)$ of degree at most $D$ is divisible by $1-u^k$, the coefficient norm of its polynomial quotient is at most $(D+1)\|F\|_1$: each quotient coefficient is a finite sum along a residue class modulo $k$. Divide successively by the $\ell(\lambda)$ factors in $d_\lambda$. This proves the uniform estimate

$$
\left\|\frac{J_\lambda}{d_\lambda}\right\|_{\mathrm{Schur},f;1,1}
\leq 2^n n!(n^2+1)^{\ell(\lambda)}.
\tag{12}
$$

Let $H=|h|<1$ and $\delta=1-H$. Every factor in $\widehat c_\lambda c'_\lambda$ has positive $h$ exponent, and there are $2n-\ell(\lambda)$ such factors. Therefore

$$
\left\|(\widehat c_\lambda c'_\lambda)^{-1}\right\|_{H,U}
\leq\delta^{-2n+\ell(\lambda)}.
\tag{13}
$$

The scalar mass and finite-rank norm ratio telescope exactly. For $\ell=\ell(\lambda)>0$ and $N\geq\ell$,

$$
\begin{aligned}
W_ND_N(\lambda)
={}&\frac1{(u;u)_{N-\ell}(u^Nh^{\lambda_1};h)_\infty}
\frac1{(u^{N-\ell}h;h)_{\lambda_\ell}}\\
&\times\prod_{i=1}^{\ell-1}
\frac1{(u^{N-i}h^{\lambda_{i+1}};h)_{\lambda_i-\lambda_{i+1}+1}}.
\end{aligned}
\tag{14}
$$

All remaining factors are reciprocal factors with nonnegative $(h,u)$ coefficients. The number of finite $h$-dependent factors is exactly $\lambda_1+\ell-1\leq n$. For $N\geq1$, the infinite factor is bounded by

$$
\mathcal Z_U(H):=(UH;H)_\infty^{-1}.
\tag{15}
$$

Combining (7) and (10) expresses each source term as

$$
(-1)^n W_ND_N(\lambda)
\frac{(J_\lambda/d_\lambda)[B]\,H_\lambda[\omega A]}
{\widehat c_\lambda c'_\lambda}.
\tag{16}
$$

For any $\eta\vdash n$, pairing a separated Schur product $s_\beta[B]s_\gamma[A]$ against $s_\eta[AB]$ gives its Kronecker multiplicity, which is at most $f^\eta f^\beta f^\gamma$. The preceding norm bounds, $p(n)\leq2^n$, and $\lambda_1\leq n$ imply

$$
\left\|
\left\langle W_N\mathcal F_{N,n},s_\eta[AB]\right\rangle
\right\|_{H,U}
\leq
\frac{f^\eta C_n\delta^{-3n}\mathcal Z_U(H)}{(U;U)_\infty},
\qquad
C_n=4^n(n!)^2(n^2+1)^n.
\tag{17}
$$

The same inequality holds for $n=0$, with $C_0=1$, whenever $N\geq1$. The coefficient bound is uniform in $N$; no $U$-dependent constant is raised to $n$. Summing $\xi^N$ and retaining the complete factor $R_\infty$ now gives

$$
\boxed{
\left\|
\left\langle\mathcal B_{h,n},s_\eta[AB]\right\rangle
\right\|_{H,\rho,U}
\leq C_{\rho,U}\,f^\eta C_n\delta^{-3n}\mathcal Z_U(H).
}
\tag{18}
$$

For example, one may take $C_{\rho,U}=(-\rho;U)_\infty/((1-\rho)(U;U)_\infty)$. These fixed prefactors may diverge as the strict radii close; the exponential degree cost in $C_n$ remains universal.

## Whole character tail

For $\tau\vdash b$, the complete Bernstein source is

$$
f_{\tau,h}[V]=s_\tau[hV-1].
\tag{19}
$$

The extended character series from the quotient-source note satisfies

$$
\mathcal X_\tau^{\mathrm{ext}}(h)
=\langle\mathcal A_h,f_{\tau,h}[AB]\rangle.
\tag{20}
$$

For $d\geq b+\tau_1$, its coefficient of $h^d$ is the actual character trace for $(d-b,\tau)$. Thus the finite invalid-row boundary does not affect the coefficient under consideration.

The adjoint of multiplication by $\Pi_h$ acts on a paired symbol by the finite heat operator $e^{\mathcal D_h}$, where

$$
\mathcal D_h
=\sum_{m=1}^b\frac{m}{1-h^m}
\left(p_m\partial_{p_m}^2+\partial_{p_m}\right).
\tag{21}
$$

Its homogeneous Schur coefficients have the signed positivity and dimension majorant proved in the appendix to the quotient-source note. In particular,

$$
\sum_{n=0}^b\delta^{-n}
\left\|[e^{\mathcal D_h}f_{\tau,h}]_n\right\|_{H}^{\mathrm{dim}}
\leq \mathcal P_2(1/2)\,2^b f^\tau\delta^{-b},
\qquad
\mathcal P_2(x)=\prod_{m\geq2}(1-x^m)^{-1}.
\tag{22}
$$

For completeness, the single-heat dimension matrix is
$Q_{k,n}=[x^{k-n}]\mathcal Z(x)/(1-x)^n$. Its row-sum generating function is $\mathcal P_2(x)/(1-2x)$, which bounds the row sum by $\mathcal P_2(1/2)2^k$. In the Bernstein expansion of (19), use $f^{\tau/(1^j)}\leq f^\tau$ and $\sum_{j=0}^bH^{b-j}\delta^j\leq1$. This proves (22), including its uniformity in the tail shape.

Apply (18) to the components in (22). Since $C_n\leq C_b$ and $\delta^{-2n}\leq\delta^{-2b}$, equations (9) and (20) give the complete generating-function error bound

$$
\boxed{
\left\|
\mathcal X_\tau^{\mathrm{ext}}
-R_\infty\mathcal Z(h)\langle\Pi_h,f_{\tau,h}[AB]\rangle
\right\|_{H,\rho,U}
\leq C'_{\rho,U}f^\tau G_b\delta^{-3b}\mathcal Z_U(H),
\quad
G_b=8^b(b!)^2(b^2+1)^b.
}
\tag{23}
$$

Use $G_0=1$. This is a bound on the full retained trace, rather than on an isolated source coefficient or a separate spectral projector. Its scalar comparison term is exactly the trace with $\mathsf R=R_\infty I$.

## Pressure gap and coefficient extraction

Set $H=e^{-\varepsilon}$. The reciprocal product in (15) satisfies the elementary bound

$$
\log\mathcal Z_U(e^{-\varepsilon})
=\sum_{k\geq1}\frac{U^k}{k(e^{\varepsilon k}-1)}
\leq\frac{\operatorname{Li}_2(U)}{\varepsilon}.
\tag{24}
$$

Choose $\varepsilon=\sqrt{A_0/d}$. The coefficient of $h^d$ in (23) is at most its norm times $H^{-d}$. Since $\delta\geq\varepsilon/2$ for large $d$ and
$\log G_b=O(b\log(b+1))$ with a universal constant, the Hardy–Ramanujan asymptotic for $p(d)$ gives

$$
\frac{
\|X_\mu-R_\infty\operatorname{Tr}\mathsf K_\mu\|_{\rho,U}
}{f^\tau p(d)}
\leq C_{\rho,U}d\,
\exp\left[
-\frac{A_0-A_U}{\sqrt{A_0}}\sqrt d
+C b\log(b+d+2)
\right].
\tag{25}
$$

For $b\leq d^\alpha$ and $\alpha<1/2$, the positive term in the exponent is $o(\sqrt d)$ uniformly over $b$ and $\tau$. This proves (3). More quantitatively, the same argument permits a sufficiently small fixed multiple, depending on $U$, of $\sqrt d/\log(d+2)$.

Finally, character boundedness gives $|\operatorname{Tr}_{\Lambda_d}\mathsf K_\mu|\leq p(d)f^\mu$, and adding the first row extends every standard tableau of $\tau$ to one of $\mu$, so $f^\tau\leq f^\mu$. Also $\|R_\infty\|_{\rho,U}=(-\rho;U)_\infty<\infty$. These facts prove (4).

The argument uses the Schur width projector available at $q=0$. For nonzero $q$, the corresponding internal projector is $q$-Whittaker, and the same bath elimination does not give the single native finite Macdonald form used in (7). Extending the retained-trace estimate to that case remains open.

As an exact normalization check, the standard-character coefficients from (6) agree with the direct full Hall spectral sum for $d=2,\ldots,6$, through degree four in $\xi$, at $u=1/2$. The check uses rational arithmetic and the Hall raising formula for every partition of $d$; the uniform estimate follows from the proof above.
