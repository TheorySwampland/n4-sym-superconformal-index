# Vacuum reciprocity and reduced denominator

The vacuum coefficient of the regular marked operator is symmetric in total degree and marked time. Consequently its generating function at every fixed time has a finite, explicitly determined reduced denominator. This supplies an exact all-time vacuum identity; it does not control a nonempty external cycle type or the independent parameter Wiener norm needed for the full Ward ratio. The argument below combines the marked spectral theorem with modified-Macdonald reciprocity and one-box Pieri identities. The derivation has been cross-checked between its two contributors and awaits independent review.

## Statement

Use the polynomial operator $K_d$ on $V_d$ defined in [ward-baxter-finite.md](ward-baxter-finite.md), and put

$$
b_{d,n}(q,u)=[y^d]K_d^ny^d,
\qquad
G_n(a;q,u)=\sum_{d\ge0}b_{d,n}(q,u)a^d.
$$

Here $[y^d]$ also selects external degree zero. Then, for every $d,n\ge0$,

$$
\boxed{b_{d,n}(q,u)=b_{n,d}(q,u).}
\tag{1}
$$

This is a polynomial identity in the independent parameters. In particular, it extends to coincident parameters and every root-of-unity specialization.

For $n\ge1$, the reduced denominator of $G_n(a;q,u)$ over $\mathbb Q(q,u)$ is exactly

$$
\boxed{
\mathcal D_n(a)=
\prod_{\substack{i,j\ge0,\ (i,j)\ne(0,0)\\
(i+1)(j+1)\le n+1}}
(1-aq^ju^i).
}
\tag{2}
$$

Its degree is

$$
\deg_a\mathcal D_n
=\sum_{k=1}^{n+1}\left\lfloor\frac{n+1}{k}\right\rfloor-1.
\tag{3}
$$

Moreover $G_n=N_n/\mathcal D_n$ with $N_n\in\mathbb Q[q,u,a]$, $\deg_aN_n<\deg_a\mathcal D_n$, and $N_n(0)=1$.

Thus a denominator containing only pure powers of $q$ or $u$ fails from time three onward: $1-aqu$ is a genuine generic factor of $G_3$. Further cancellation can occur after a parameter specialization. The boundary case is $G_0(a)=(1-a)^{-1}$.

## Convention and source input

Set

$$
M=(1-q)(1-u),\qquad M_r=(1-q^r)(1-u^r),
$$

$$
c(i,j)=q^ju^i,\qquad
B_\lambda=\sum_{b\in\lambda}c(b),\qquad
B_\lambda^{(r)}=\sum_{b\in\lambda}c(b)^r,
$$

$$
\Pi_\lambda=\prod_{\substack{b\in\lambda\\b\ne(0,0)}}(1-c(b)),
\qquad
w_\lambda=\prod_{b\in\lambda}
\bigl(q^{a_\lambda(b)}-u^{\ell_\lambda(b)+1}\bigr)
\bigl(u^{\ell_\lambda(b)}-q^{a_\lambda(b)+1}\bigr).
$$

For plethystic expressions, $p_r[M]=M_r$ and $p_r[B_\lambda]=B_\lambda^{(r)}$. Write $\Omega[X]=\exp(\sum_{r\ge1}p_r[X]/r)$ and

$$
\Psi_\lambda(z)=\Omega[-MzB_\lambda]
=\prod_{b\in\lambda}
\frac{(1-zc(b))(1-quzc(b))}
{(1-qzc(b))(1-uzc(b))}.
\tag{4}
$$

The sign in the modified-Macdonald scalar product is essential:

$$
\langle p_\nu,p_\nu\rangle_*
=(-1)^{|\nu|-\ell(\nu)}z_\nu\prod_jM_{\nu_j}.
\tag{5}
$$

Let $\widetilde H_\lambda$ denote the modified Macdonald basis with squared norm $w_\lambda$. Its evaluation and signed Cauchy formulas imply

$$
\widetilde H_\lambda[1-v]
=\prod_{b\in\lambda}(1-vc(b)),
\qquad
[p_d]\widetilde H_\lambda=\frac{\Pi_\lambda}{d}
\quad(|\lambda|=d>0),
\tag{6}
$$

$$
p_d[X]=(-1)^{d-1}M_d
\sum_{\lambda\vdash d}
\frac{\Pi_\lambda\widetilde H_\lambda[X]}{w_\lambda},
\tag{7}
$$

$$
\Omega[-zXY/M]
=\sum_\mu(-z)^{|\mu|}
\frac{\widetilde H_\mu[X]\widetilde H_\mu[Y]}{w_\mu}.
\tag{8}
$$

Formula (8) follows directly from (5): each homogeneous power-sum term of degree $m$ acquires the sign $(-1)^{\ell(\nu)}$ on both sides. In particular, the ordinary minus in $(-z)^m$ must not be replaced by a plethystic minus inside $\widetilde H_\mu$.

The reciprocity identity needed below is

$$
\frac{\widetilde H_\mu[MB_\lambda]}{\Pi_\mu}
=\frac{\widetilde H_\lambda[MB_\mu]}{\Pi_\lambda},
\qquad \lambda,\mu\ne\varnothing.
\tag{9}
$$

It follows from [Haiman, Proposition 3.5.19](https://www.intlpress.com/site/pub/files/_fulltext/journals/cdm/2002/2002/0001/CDM-2002-2002-0001-a002.pdf): multiply that proposition's identity by $1-v$ and let $v\to1$. Taking $\lambda=(1)$ in (9) also gives

$$
\widetilde H_\mu[M]=M B_\mu\Pi_\mu.
\tag{10}
$$

Define upward and downward Pieri coefficients by

$$
p_1\widetilde H_\lambda
=\sum_{\mu=\lambda+s}\delta_{\mu\lambda}\widetilde H_\mu,
\qquad
\partial_{p_1}\widetilde H_\mu
=\sum_{\lambda=\mu-s}\gamma_{\mu\lambda}\widetilde H_\lambda.
$$

The needed identities are

$$
\delta_{\mu\lambda}
=M\frac{w_\lambda}{w_\mu}\gamma_{\mu\lambda},
\qquad
\sum_{\lambda=\mu-s}\gamma_{\mu\lambda}=B_\mu,
\tag{11}
$$

$$
\sum_{s\in\mathcal A_\lambda}\delta_{\lambda+s,\lambda}
=1,\qquad
\sum_s\delta_{\lambda+s,\lambda}c(s)=1,\qquad
\sum_s\delta_{\lambda+s,\lambda}c(s)^2=1-MB_\lambda.
\tag{12}
$$

These are [Garsia–Haglund–Xin–Zabrocki, equations (2.12)–(2.14)](https://arxiv.org/html/1407.7916). Their equation (3.9) identifies the upward coefficient with the marked Kerov weight:

$$
\tau_\lambda^s=\delta_{\lambda+s,\lambda}
=\frac1{c(s)}
\frac{\displaystyle\prod_{r\in\mathcal R_\lambda}
(1-quc(r)/c(s))}
{\displaystyle\prod_{a\in\mathcal A_\lambda\setminus\{s\}}
(1-c(a)/c(s))}.
\tag{13}
$$

The source uses $t$ where this note uses $u$. All divisions in the proof are first performed over $\mathbb Q(q,u)$.

## Vacuum spectral formula

The marked spectral theorem and specialization formula in [Mickler, Propositions 3.11–3.13 and 4.4](https://arxiv.org/html/2610.12326v1#S4.SS1), with source parameters $(\mathsf q,\mathsf t)=(q^{-1},u)$, give an orthogonal basis $\Phi_\lambda^s$ of $V_d$, indexed by $\lambda\vdash d$ and $s\in\mathcal A_\lambda$, with

$$
K_d\Phi_\lambda^s=c(s)\Phi_\lambda^s,
\qquad
\pi_0\Phi_\lambda^s=J_\lambda,
\qquad
J_\lambda=\sum_s\tau_\lambda^s\Phi_\lambda^s,
$$

$$
\pi_\infty\Phi_\lambda^s
=(c(s)-1)\varpi_\lambda y^d,
\qquad
\|y^d\|^2=q^{-d},
\qquad
\|\Phi_\lambda^s\|^2=\frac{\|J_\lambda\|^2}{\tau_\lambda^s}.
\tag{14}
$$

The last norm identity follows by pairing the decomposition of $J_\lambda$ with $\Phi_\lambda^s$. The vacuum spectral weight is therefore

$$
q^{-d}\frac{(c(s)-1)^2\varpi_\lambda^2\tau_\lambda^s}
{\|J_\lambda\|^2}.
$$

Writing $n(\lambda')=\sum_{b\in\lambda}a'(b)$, direct conversion of the source products gives

$$
\varpi_\lambda
=(-1)^{d-1}q^{-n(\lambda')}\Pi_\lambda,
\qquad
\|J_\lambda(q^{-1},u)\|^2
=(-1)^d q^{-2n(\lambda')-d}w_\lambda.
$$

Hence, for $d\ge1$ and $n\ge0$,

$$
\boxed{
b_{d,n}=(-1)^d\sum_{\lambda\vdash d}\frac{\Pi_\lambda^2}{w_\lambda}
\sum_{s\in\mathcal A_\lambda}
\delta_{\lambda+s,\lambda}(c(s)-1)^2c(s)^n.
}
\tag{15}
$$

This formula concerns the full marked operator, with its genuine orthogonal eigenbasis. It is not an ordinary-trace substitution for a quantum Lax construction.

## Cauchy calculation

Define the time generating function in fixed degree by

$$
\mathcal B_d(z)=\sum_{n\ge0}b_{d,n}z^n.
$$

The corner-weight generating function is

$$
\mathcal H_\lambda(z)
=\sum_s\frac{\delta_{\lambda+s,\lambda}}{1-zc(s)}
=1+\frac{z\Psi_\lambda(z)}{1-z}.
\tag{16}
$$

For example, (16) follows by summing the general upward moment formula in equation (2.14b) of the Pieri source, with its alphabet $D_\lambda=MB_\lambda-1$. In particular, $\mathcal H_\lambda$ is not $\Psi_\lambda/(1-z)$.

Using the first two identities in (12), elementary rational algebra gives

$$
\sum_s\frac{\delta_{\lambda+s,\lambda}(c(s)-1)^2}{1-zc(s)}
=\frac{1-z}{z}\bigl(\Psi_\lambda(z)-1\bigr).
$$

Equation (15) consequently becomes

$$
\mathcal B_d(z)
=(-1)^{d-1}\frac{1-z}{z}
\sum_{\lambda\vdash d}\frac{\Pi_\lambda^2}{w_\lambda}
\bigl(1-\Psi_\lambda(z)\bigr).
\tag{17}
$$

Apply (8) with $X=MB_\lambda$ and $Y=M$:

$$
\Psi_\lambda(z)
=\sum_\mu(-z)^{|\mu|}
\frac{\widetilde H_\mu[MB_\lambda]\widetilde H_\mu[M]}{w_\mu}.
\tag{18}
$$

For a nonempty $\mu$, reciprocity (9) and expansion (7) imply

$$
\begin{aligned}
\sum_{\lambda\vdash d}\frac{\Pi_\lambda^2}{w_\lambda}
\widetilde H_\mu[MB_\lambda]
&=\Pi_\mu\sum_{\lambda\vdash d}
\frac{\Pi_\lambda\widetilde H_\lambda[MB_\mu]}{w_\lambda}\\
&=(-1)^{d-1}\Pi_\mu\frac{p_d[MB_\mu]}{M_d}\\
&=(-1)^{d-1}\Pi_\mu B_\mu^{(d)}.
\end{aligned}
\tag{19}
$$

Put $S_0(d)=0$ and, for $m\ge1$,

$$
S_m(d)=M\sum_{\mu\vdash m}
\frac{B_\mu\Pi_\mu^2}{w_\mu}B_\mu^{(d)}.
\tag{20}
$$

Substituting (10), (18), and (19) into (17) yields

$$
\mathcal B_d(z)
=\frac{1-z}{z}\sum_{m\ge1}(-1)^{m-1}z^mS_m(d).
$$

Thus

$$
\boxed{b_{d,n}=(-1)^n\bigl(S_{n+1}(d)+S_n(d)\bigr).}
\tag{21}
$$

The plus sign is forced by the signed modified-Macdonald Cauchy formula.

## Pieri calculation and reciprocity

Now apply (15) with the indices reversed. For $\mu=\lambda+s$,

$$
\Pi_\mu=\Pi_\lambda(1-c(s)),
\qquad
c(s)^d=B_\mu^{(d)}-B_\lambda^{(d)}.
$$

Together with (11), these give

$$
b_{n,d}
=(-1)^nM\sum_{\mu\vdash n+1}\frac{\Pi_\mu^2}{w_\mu}
\sum_{\lambda=\mu-s}\gamma_{\mu\lambda}
\bigl(B_\mu^{(d)}-B_\lambda^{(d)}\bigr).
\tag{22}
$$

The first term in the inner difference sums to $S_{n+1}(d)$ by (11). For the second term, (11)–(12) give

$$
\begin{aligned}
\sum_{\mu=\lambda+s}\frac{\Pi_\mu^2}{w_\mu}\gamma_{\mu\lambda}
&=\frac{\Pi_\lambda^2}{M w_\lambda}
\sum_s\delta_{\lambda+s,\lambda}(1-c(s))^2\\
&=-\frac{B_\lambda\Pi_\lambda^2}{w_\lambda}.
\end{aligned}
\tag{23}
$$

The minus in (22) therefore makes this contribution $+S_n(d)$. It follows that

$$
b_{n,d}=(-1)^n\bigl(S_{n+1}(d)+S_n(d)\bigr)=b_{d,n}
\qquad(d,n\ge1).
$$

The cases with a zero index follow from $K_0=1$ and $K_d^0=I$. Because every original matrix entry is polynomial in $q,u$, the identity proved over $\mathbb Q(q,u)$ extends polynomially to all parameter values. This proves (1).

## Reduced denominator

By reciprocity and (15),

$$
G_n(a)
=(-1)^n\sum_{\lambda\vdash n}\frac{\Pi_\lambda^2}{w_\lambda}
\sum_{s\in\mathcal A_\lambda}
\frac{\delta_{\lambda+s,\lambda}(c(s)-1)^2}{1-ac(s)}.
\tag{24}
$$

The possible factors are consequently indexed by addable corners of partitions of size $n$. A corner $(i,j)$ requires the first $i$ rows to have length at least $j+1$ and the next row to have length $j$. Its minimal supporting partition is $((j+1)^i,j)$, with a zero last part omitted, of size

$$
ij+i+j=(i+1)(j+1)-1.
$$

Every larger size is attainable while retaining that corner: if $i>0$, extend the first row; if $i=0$ and $j>0$, add lower rows of length one. Thus the possible factors are precisely those in (2).

None cancels identically. To see this, specialize to generic real parameters $q>1$ and $0<u<1$. Then the source parameters $q^{-1},u$ lie in $(0,1)$, so its scalar product and the marked extension are positive definite. Each individual spectral weight before conversion to (15) is

$$
q^{-n}\frac{(c(s)-1)^2\varpi_\lambda^2\tau_\lambda^s}
{\|J_\lambda\|^2}>0.
$$

Choose parameters avoiding the finitely many content collisions and zero factors. Positivity of $\tau_\lambda^s=\|J_\lambda\|^2/\|\Phi_\lambda^s\|^2$ then ensures that the aggregate coefficient of each distinct partial fraction $(1-ac)^{-1}$ is positive. Hence that coefficient is a nonzero rational function of the independent parameters. Distinct monomials $q^ju^i$ are distinct over $\mathbb Q(q,u)$, so all the factors in (2) survive in the reduced denominator. Counting the admissible pairs gives (3).

The partial-fraction sum (24) is proper in $a$, so its numerator has degree below (3). Each numerator coefficient is a finite convolution of coefficients of $\mathcal D_n$ with the polynomial coefficients $b_{d,n}$; it therefore lies in $\mathbb Q[q,u]$. Its constant term is $b_{0,n}=1$. In particular, multiplication by $\mathcal D_n$ gives a recurrence of order (3) for the fixed-time sequence in $d$.

## Scope

The constant-term vacuum formula from repeated use of the kernel in [ward-marked-trace.md](ward-marked-trace.md) is therefore symmetric under interchange of its diagonal coefficient and its number of variables:

$$
b_{d,n}
=[x_1^d\cdots x_n^d]
\left(
\prod_{i=1}^n\frac{1-x_i}{(1-qx_i)(1-ux_i)}
\prod_{1\le i<j\le n}
\frac{(1-x_i\cdots x_j)(1-qux_i\cdots x_j)}
{(1-qx_i\cdots x_j)(1-ux_i\cdots x_j)}
\right).
$$

The proof above establishes that transposition through Macdonald reciprocity and Pieri cancellation. It does not estimate the absolute parameter coefficients of the residues, which can have singular-looking individual expressions at resonances even though each $b_{d,n}$ is polynomial. The complete repeated-time Ward bound remains a separate problem.
