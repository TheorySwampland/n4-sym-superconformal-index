# Finite occupation determinant before the physical contraction

Date: 2026-10-25. Batch 46, baseline `91b79cd`. The exploration entry was reread in full. This note gives an exact finite determinant for the occupation-marked periodic Schur trace. Its thermal-height limit retains the complete complex bath. A quantitative bound on that limit allows the entire physical Taylor jet to be approximated, to any prescribed exponential accuracy, by a finite determinant followed by finite source operations. No infinite Gaussian contraction or Schur-complement denominator is needed in this representation.

The determinant and its convergence estimate do not bound the amplitude of the retained determinant. Thus they do not establish a new complete physical-sector interval. A separate unit-root identity performs the exact occupation projection on the full finite jet without a binomial expansion.

## Occupation and finite wedge

Put $d=mN$, $0<|p|<1$, and use the occupation-marked kernel from [batch 45](global-fredholm-escaped-block-amplitude-45.md):

$$
\mathcal Z(\xi;X,Y)
=\sum_{\nu,\mu}p^{|\mu|}\xi^{k(\nu)}
s_{(m^N,\nu)/\mu}(X)s_{\nu/\mu}(Y).
\tag{1}
$$

The first skew Schur function uses Bernstein straightening. A collision contributes zero; otherwise $k(\nu)$ is the number of occupied Maya modes $\nu_i-i\ge m+N$. Consequently $\mathcal Z(0)$ is the actual pure kernel and $\mathcal Z(1)$ is its unrestricted extension. Every nonzero summand has bidegree $(d+j,j)$, where $j=|\nu|-|\mu|$.

Fix a height $L\ge1$. Pad $\nu,\mu$ to $L$ rows and set

$$
a_i=\nu_i+L-i,\qquad b_i=\mu_i+L-i,
\qquad I=\{m+L,\ldots,m+L+N-1\}.
\tag{2}
$$

The $a_i$ and $b_i$ are distinct nonnegative integers. Prefixing $m^N$ inserts the fixed occupied block $I$. The lower partition in the first skew function has occupied set

$$
\{0,\ldots,N-1\}\ \cup\ (\{b_1,\ldots,b_L\}+N).
\tag{3}
$$

Thus a collision is exactly $\{a_i\}\cap I\ne\varnothing$, and an escape is an $a_i\ge m+L+N$. The thermal weight is

$$
p^{|\mu|}=p^{-L(L-1)/2}\prod_{i=1}^{L}p^{b_i}.
\tag{4}
$$

Choose a finite one-particle cutoff $H\ge L$ and retain $0\le a_i,b_i<H$. This is the same as imposing $\ell(\nu)\le L$ and $\nu_1\le H-L$; the second skew function already forces $\mu\subseteq\nu$. Denote this finite sum by $\mathcal Z_{L,H}(\xi)$. Define

$$
w_a(\xi)=
\begin{cases}
1,&a<m+L,\\
0,&m+L\le a<m+L+N,\\
\xi,&a\ge m+L+N.
\end{cases}
\tag{5}
$$

Write $h_r=0$ for $r<0$ and $h_0=1$. With $0\le b,b'<H$, $0\le i,c<N$, and $r_i=m+L+i$, form

$$
\begin{aligned}
\mathsf A_{bb'}&=\sum_{a=0}^{H-1}w_a\,
h_{a-b}(Y)h_{a-b'-N}(X),\\
\mathsf B_{bc}&=\sum_{a=0}^{H-1}w_a\,
h_{a-b}(Y)h_{a-c}(X),\\
\mathsf C_{ib'}&=h_{r_i-b'-N}(X),\\
\mathsf D_{ic}&=h_{r_i-c}(X),\qquad
\mathsf Q=\operatorname{diag}(1,p,\ldots,p^{H-1}).
\end{aligned}
\tag{6}
$$

Then the exact finite determinant is

$$
\boxed{
\mathcal Z_{L,H}(\xi;X,Y)
=(-1)^{NL}p^{-L(L-1)/2}[z^L]
\det\begin{pmatrix}
I_H+z\mathsf Q\mathsf A&z\mathsf Q\mathsf B\\
\mathsf C&\mathsf D
\end{pmatrix}.
}
\tag{7}
$$

All entries are polynomials in the source power sums. No positivity or replacement of $p$ by its modulus enters (7).

To prove it, apply Jacobi–Trudi in the occupied coordinates (2). Reverse both row and column orders in the first skew determinant. Its rows become $(A,I)$, with the $L$ elements of $A$ increasing, and its columns become $(0,\ldots,N-1,B+N)$. For a fixed set $B$, Cauchy–Binet sums the $A$-minor against $\det[h_{a-b}(Y)]\prod_{a\in A}w_a$. Interchanging the first $N$ and last $L$ columns supplies $(-1)^{NL}$ and gives the bordered minor of (6). Finally, expansion of the identity block in (7) sums all principal $B$-minors of size $L$, with precisely the weight (4).

For the actual wall, take

$$
\xi=0,\qquad H=m+L.
\tag{8}
$$

Equation (7) then has size $m+L+N$ and is exactly the actual periodic sum with $\ell(\nu)\le L$. Its only remaining limit is $L\to\infty$. For the marked trace, one may instead use $H=2L$ and $L\ge m+N$, then let $L\to\infty$.

For the smallest case $m=N=L=1$, $H=2$, equation (7) gives $(1+p)h_1(X)+e_2(X)h_1(Y)$. This is also the direct sum over $\nu=\varnothing,(1)$ and their allowed $\mu$, and fixes both the column-exchange sign and the thermal normalization.

## Quantitative thermal-height limit

Use the ordinary Hermitian Hall norm in both alphabets. Let $s=|p|$, $t=s^{1/3}$, and $\phi_\infty(t)=\prod_{r\ge1}(1-t^r)>0$. For a skew shape of size $h$,

$$
\|s_{\lambda/\mu}\|_0\le h!.
\tag{9}
$$

Indeed, its Schur expansion has nonnegative Littlewood–Richardson coefficients, whose sum is at most the number of standard tableaux of the skew shape, hence at most $h!$. For a fixed partition $\mu$ of size $n$, the number of $\nu\supseteq\mu$ with $j$ added boxes is at most

$$
(n+1)\cdots(n+j)=j!\binom{n+j}{j}.
\tag{10}
$$

This follows by counting possible one-box growth paths and overcounting their endpoints. If $\ell(\nu)>L$, then $n\ge L-j+1$. If $\nu_1>H-L$, then $n\ge H-L-j+1$.

For $|\xi|\le1$, equations (9)–(10) therefore give

$$
\boxed{
\left\|
\bigl(\mathcal Z-\mathcal Z_{L,H}\bigr)_{d+j,j}
\right\|_0
\le
\frac{(d+j)!(j!)^2\,t^{n_0}}
{(1-t)^{j+1}\phi_\infty(t)},
\quad
n_0=\min(L-j+1,H-L-j+1),
}
\tag{11}
$$

when $n_0\ge0$. For (8), only the first term in the minimum is needed. The bound follows from

$$
\begin{aligned}
\sum_{n\ge n_0}\mathsf p(n)s^n\binom{n+j}{j}
&=\sum_{n\ge n_0}\mathsf p(n)t^n
\left[t^n\binom{n+j}{j}\right]t^n\\
&\le
\frac{t^{n_0}}{(1-t)^{j+1}\phi_\infty(t)},
\end{aligned}
\tag{12}
$$

where $\mathsf p(n)$ counts partitions. The same argument with $n_0=0$ bounds a full block and either truncated block. Thus (7) converges in every Hall source block, uniformly for $|\xi|\le1$, and retains the full complex thermal trace in its limit.

For $D=d+J$, retain all pure reverse degrees $0\le j\le J$, and write $\mathcal Q_J$ for this orthogonal source truncation. Define

$$
B_{D,J}
=\frac{\sqrt{J+1}\,D!(J!)^2}
{(1-t)^{J+1}\phi_\infty(t)}.
\tag{13}
$$

Using either (8), or $H=2L$ for the marked trace, gives

$$
\begin{aligned}
\|\mathcal Q_J\mathcal Z\|_0,
\ \|\mathcal Q_J\mathcal Z_{L,H}\|_0&\le B_{D,J},\\
\|\mathcal Q_J(\mathcal Z-\mathcal Z_{L,H})\|_0
&\le B_{D,J}t^{L-J+1},\qquad L\ge J.
\end{aligned}
\tag{14}
$$

These deliberately coarse estimates serve to control a finite determinant approximation. They are not competitive sector-amplitude estimates.

## Complete self heat and signed jet

Retain the exact profiles

$$
\begin{aligned}
\delta_k(x)&=(1-p^k)
\left[\frac{1-x^{3k}/p^k}{(1-x^k)^3}-1\right],\\
\alpha_k(x)&=x^{-k}\delta_k(x),\qquad
\beta_k(x)=x^k[\delta_k(x)+2-p^k-p^{-k}],\\
\mathsf H_\delta(x)&=
\exp\left[-\sum_{k\ge1}k\delta_k(x)
\partial_{X_k}\partial_{Y_k}\right].
\end{aligned}
\tag{15}
$$

Let $\mathfrak B_{\alpha,\beta}$ be the stable bilinear Hall pairing with these two source multipliers. The exact physical sector is

$$
G_N^{(m)}(x)
=p^{m^2}x^d
\mathfrak B_{\alpha,\beta}
\bigl(\mathsf H_\delta\mathcal Z(0),
\mathsf H_\delta\mathcal Z(0)\bigr).
\tag{16}
$$

The source cutoff $\mathcal Q_J$ can be inserted in both arguments without changing $T_DG_N^{(m)}$. An input reverse degree $j_0$ can reach output degree $j\le j_0$ only after heat of physical order at least $j_0-j$; the reverse profile contributes at least $x^j$. With two input degrees $j_0,j'_0$, the total surplus is at least $\max(j_0,j'_0)$. This keeps every coefficient of the full self multiplier and both complete profiles through degree $D$.

Consequently, replacing $\mathcal Z(0)$ in (16) by the finite determinant (7)–(8), inserting $\mathcal Q_J$, and taking $T_D$ defines a pole-free finite approximation $G_{D,L}$. After the source cutoff, only modes $k\le D$ and finitely many heat derivatives act. Its coefficients are formed by polynomial operations and the functions in (15); no factor $\Delta_k^{-1}$ from the unrestricted Gaussian bulk appears. The approximation is analytic for $|x|<1$.

For an explicit error, fix $0<r<R<s^{1/3}$. Let

$$
\begin{aligned}
A_R&=\max\left(1,\max_{1\le k\le D}
\sup_{|x|=R}|\alpha_k(x)|^{1/k}\right),\\
B_R&=\max\left(1,\max_{1\le k\le J}
\sup_{|x|=R}|\beta_k(x)|^{1/k}\right),\\
E_R&=\sum_{k=1}^{J}\frac1k
\sup_{|x|=R}|\delta_k(x)|.
\end{aligned}
\tag{17}
$$

For $J=0$, take $B_R=1$ and $E_R=0$. On the retained source space,

$$
\|k\partial_{X_k}\partial_{Y_k}\|
\le\frac{\sqrt{DJ}}k,
\qquad
\|\mathsf H_\delta(x)\|
\le e^{\sqrt{DJ}E_R},
\qquad
\|\Psi_\alpha\otimes\Psi_\beta\|
\le A_R^D B_R^J.
\tag{18}
$$

The derivative estimate uses the normalized power coordinates $X_k/\sqrt k,Y_k/\sqrt k$ and the factorial Hall norm. Apply (14), the bilinear Cauchy–Schwarz inequality, and then Cauchy's estimate for the finite Taylor sum. The result is

$$
\boxed{
\sup_{|x|\le r}
\left|T_DG_N^{(m)}(x)-G_{D,L}(x)\right|
\le
\frac{2s^{m^2}r^d}{1-r/R}\,
B_{D,J}^{\,2}A_R^D B_R^J
e^{2\sqrt{DJ}E_R}
t^{L-J+1}.
}
\tag{19}
$$

For example, $r=2/7$, $R=1/2$, and the actual $p=9/10-i/4$ satisfy the hypotheses. At any fixed $R<s^{1/3}$, all three bounds in (17) have finite upper bounds independent of $D,J$: the mode tails follow directly from (15). Since $\log B_{D,J}=O(D\log(D+1))$, a choice $L=O(D\log(D+1))$, with a sufficiently large constant, makes (19) at most $e^{-cD}$ for any fixed $c>0$. At $D=24N^2$ this uses a determinant of size $O(N^2\log(N+1))$. Extracting its source polynomial is still a substantial operation, and its amplitude has not been estimated.

## Exact finite occupation projection

The [sharp escaped grading](global-fredholm-escaped-grading-45.md) gives $j\ge Nk$ in the pure $k$-escaped source block. Put $K=\lfloor J/N\rfloor$. Then $\mathcal Q_J\mathcal Z(\xi)$ is a polynomial in $\xi$ of degree at most $K$, and define

$$
\mathcal P_D(\xi;x)
=T_D\left[
p^{m^2}x^d
\mathfrak B_{\alpha,\beta}
\bigl(\mathsf H_\delta\mathcal Q_J\mathcal Z(\xi),
\mathsf H_\delta\mathcal Q_J\mathcal Z(\xi)\bigr)
\right].
\tag{20}
$$

This has $\xi$-degree at most $2K$. With $\omega=e^{2\pi i/(2K+1)}$,

$$
\boxed{
T_DG_N^{(m)}(x)
=\mathcal P_D(0;x)
=\frac1{2K+1}\sum_{a=0}^{2K}
\mathcal P_D(\omega^a;x).
}
\tag{21}
$$

For $D=24N^2$, $K=24N-m$. Equation (21) is a finite Fourier projection and retains the phases of all occupied sectors before the constant coefficient is selected. The same identity holds for the finite determinant approximation, and (19) is uniform in the unit fugacities used in that identity. Its norm-one property is only that of constant-coefficient extraction in the auxiliary fugacity; it does not bound the Hall-space wall projector or the values on the right side of (21).

The representation therefore supplies a concrete finite alternative to forming the singular unrestricted Gaussian bulk and subtracting its escaped series afterward. The complete thermal trace, actual self heat, both signed profiles, and full physical cutoff remain present. The unresolved step is an amplitude estimate for the jointly projected determinant or its equivalent finite source operator, not convergence of the determinant regularization.
