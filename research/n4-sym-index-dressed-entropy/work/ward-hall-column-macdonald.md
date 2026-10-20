# Complete Hall column in a finite Macdonald pairing

The complete column source at $q=0$ has an exact finite Macdonald pairing with parameters $(v^2,v)$, where $v=-y$ and $y$ marks the column degree. Macdonald Cauchy and the finite norm formula give the partition sum (8). After its scalar factor is combined with the finite norm, every denominator cancels and every remaining factor $1-v^k$ occurs at most once. Consequently the complete column character satisfies

$$
\|X_{(1^d)}(\xi;0,u)\|_{\rho,U}
\le \frac{(-\rho;U)_\infty}{(\rho;U)_\infty}\,q(d)
\le \frac{(-\rho;U)_\infty}{(\rho;U)_\infty}\,p(d),
\qquad 0\le\rho,U<1,
$$

where $q(d)$ counts partitions into distinct parts. This proves the column estimate with tail base one in the joint Taylor coefficient norm, retaining the full Ward operator and its grand prefactor. These are new derivations awaiting review.

## Complete source

Write

$$
\mathcal C_u(y;\xi)
=1+\sum_{d\ge1}y^dX_{(1^d)}(\xi;0,u),
\qquad v=-y.
\tag{1}
$$

The pure-column alphabet is $A=-(-y)$, so $A_m=(-1)^{m-1}y^m=-v^m$. The complete source formula in [the affine Hall source note](ward-hall-affine-source-domain.md), equation (2), gives

$$
\begin{aligned}
\mathcal C_u(y;\xi)
&=Z_A(\xi;u)_\infty\sum_{N\ge0}\xi^N I_N(u,v),\\
Z_A&=\prod_{m\ge1}(1+v^m)^{-1}
=\frac{(v;v)_\infty}{(v^2;v^2)_\infty},\\
I_N(u,v)
&=\mathbb E_{U(N)}\exp\left[
\sum_{m\ge1}\frac{u^m+v^m}{m(1+v^m)}
|\operatorname{Tr}U^m|^2\right],
\qquad I_0=1.
\end{aligned}
\tag{2}
$$

The grand prefactor is $(\xi;u)_\infty$, including its factor $1-\xi$. No spectral projector has been estimated separately.

## Native pairing

Separate the activity as

$$
\frac{u^m+v^m}{1+v^m}
=\frac{v^m-v^{2m}}{1-v^{2m}}
+u^m\frac{1-v^m}{1-v^{2m}}.
\tag{3}
$$

The first term combines with Haar measure into the ordinary finite Macdonald pairing with parameters

$$
(q_{\mathrm M},t_{\mathrm M})=(v^2,v).
$$

Indeed, for each off-diagonal eigenvalue ratio $z$, its density is

$$
(1-z)\exp\left(\sum_{m\ge1}\frac{v^m z^m}{m(1+v^m)}\right)
=\frac{(z;v^2)_\infty}{(vz;v^2)_\infty}.
$$

Let $J_N(v)=I_N(0,v)$. The normalized finite Macdonald constant term, with its diagonal mass retained, is [the thermal source formula](ward-hall-thermal-source.md), equation (5), at $h=v^2$, $u=v$:

$$
J_N(v)
=\frac{(v^2;v^2)_\infty}
{(v;v)_N(v^{N+2};v^2)_\infty}.
\tag{4}
$$

This expression also equals one at $N=0$. The second term of (3) is exactly the native Macdonald Cauchy kernel. For $Z=z_1+\cdots+z_N$,

$$
\begin{aligned}
\exp\left[\sum_{m\ge1}
\frac{u^m(1-v^m)}{m(1-v^{2m})}
p_m(Z)p_m(Z^{-1})\right]
=\sum_{\ell(\lambda)\le N}
u^{|\lambda|}P_\lambda(Z;v^2,v)Q_\lambda(Z^{-1};v^2,v).
\end{aligned}
\tag{5}
$$

The normalized finite norm therefore gives

$$
\begin{aligned}
I_N(u,v)&=J_N(v)S_N(u,v),\\
S_N(u,v)&=\sum_{\ell(\lambda)\le N}u^{|\lambda|}D_{N,\lambda}(v),\\
D_{N,\lambda}(v)
&=\prod_{i=1}^N
\frac{(v^{N-i+1};v^2)_{\lambda_i}}
{(v^{N-i+2};v^2)_{\lambda_i}},
\qquad S_0=1.
\end{aligned}
\tag{6}
$$

Here $Q_\lambda=b_\lambda P_\lambda$. The stable factor $b_\lambda$ cancels the inverse factor in the finite $P_\lambda$ norm, leaving precisely $D_{N,\lambda}$. Equation (5) includes the diagonal terms $i=j$, so there is no omitted source mass.

## Resummation

The remaining scalar factors cancel exactly:

$$
Z_AJ_N(v)
=\frac{(v^{N+1};v)_\infty}{(v^{N+2};v^2)_\infty}
=(v^{N+1};v^2)_\infty.
\tag{7}
$$

Consequently the complete column generator is

$$
\boxed{
\mathcal C_u(y;\xi)
=(\xi;u)_\infty
\sum_{N\ge0}\xi^N(v^{N+1};v^2)_\infty
\sum_{\ell(\lambda)\le N}u^{|\lambda|}
\prod_{i=1}^N
\frac{(v^{N-i+1};v^2)_{\lambda_i}}
{(v^{N-i+2};v^2)_{\lambda_i}},
\qquad v=-y.
}
\tag{8}
$$

This is a sum over the finite-rank Macdonald norm. It does not assert a product evaluation of its general $N\ge2$ partition sum. At $N=1$, the ordinary $q$-binomial theorem does give

$$
S_1(u,v)
=\sum_{k\ge0}\frac{(v;v^2)_k}{(v^2;v^2)_k}u^k
=\frac{(uv;v^2)_\infty}{(u;v^2)_\infty}.
\tag{9}
$$

At $u=0$, only the empty partition survives in every inner sum. Thus

$$
\begin{aligned}
\mathcal C_0(y;\xi)
&=(1-\xi)\sum_{N\ge0}\xi^N(v^{N+1};v^2)_\infty\\
&=(1-\xi)\sum_{N\ge0}\xi^N
\prod_{j\ge0}\left(1+(-1)^Ny^{N+1+2j}\right).
\end{aligned}
\tag{10}
$$

This is exactly the complete origin product in [the hook resummation note](ward-hook-resummation.md), equation (11). At $y=0$, every finite norm equals one and

$$
S_N(u,0)=\frac1{(u;u)_N},
\qquad
(\xi;u)_\infty\sum_{N\ge0}\frac{\xi^N}{(u;u)_N}=1,
$$

which recovers the normalized vacuum.

## Complete factor cancellation

Retain the scalar and finite norm together:

$$
E_{N,\lambda}(v)
:=(v^{N+1};v^2)_\infty D_{N,\lambda}(v).
\tag{11}
$$

For $N\ge1$, reverse the rows and put

$$
a_r=\lambda_{N-r+1},
\qquad b_r=r+2a_r,
\qquad 1\le r\le N.
$$

The sequence $a_r$ is nondecreasing, so $b_r$ is strictly increasing. Let $e_k$ denote the exponent of $1-v^k$ in $D_{N,\lambda}$. A numerator contributes for $r\le k<b_r$ with $r\equiv k\pmod2$, and a denominator contributes for $r\le k<b_r$ with the opposite parity. Thus, setting

$$
R(k)=\min(k,N),\qquad
L(k)=\min\{r:b_r>k\},
$$

with $L(k)=N+1$ if the set is empty, gives

$$
e_k=\sum_{r=L(k)}^{R(k)}(-1)^{k-r}.
\tag{12}
$$

An empty sum is zero. If $k\le N$, the alternating sum ends with $+1$, so $e_k\in\{0,1\}$. If $k>N$, it is either zero or $(-1)^{k-N}$. The scalar factor in (11) adds exponent one exactly when $k>N$ and $k\equiv N+1\pmod2$. It therefore cancels every negative exponent and never overlaps a positive exponent. Consequently

$$
\boxed{
E_{N,\lambda}(v)=\prod_{k\in S_{N,\lambda}}(1-v^k)
}
\tag{13}
$$

for some subset $S_{N,\lambda}$ of the positive integers. Every factor occurs at most once. At $N=0$, the same statement holds with $S_{0,\varnothing}$ equal to the positive odd integers. This argument treats the complete multiplier; it would be lost by estimating its scalar and finite-norm factors separately.

More explicitly, the alternating sum gives $S_{N,\lambda}=\{k\ge1:k\equiv L(k)\pmod2\}$, with the same convention $L(k)=N+1$ beyond the last $b_r$. This records the remaining factors directly from the strictly increasing sequence $b_r$.

## Joint coefficient bound

Let

$$
\mathcal Q(Y)=\prod_{k\ge1}(1+Y^k)
=\sum_{d\ge0}q(d)Y^d,
\tag{14}
$$

where $q(d)$ counts partitions into distinct parts. Equation (13) gives the coefficientwise bound

$$
\sum_{d\ge0}|[v^d]E_{N,\lambda}(v)|Y^d
\preceq\mathcal Q(Y).
\tag{15}
$$

Here $\preceq$ compares coefficients of nonnegative series, not merely their values at a fixed radius. The same statement holds after $v=-y$.

For a series in $(\xi,u,y)$, write $\|\cdot\|_{\rho,U,Y}$ for its absolute Taylor coefficient norm. Since

$$
\sum_{\ell(\lambda)\le N}U^{|\lambda|}
=\frac1{(U;U)_N},
\qquad
\sum_{N\ge0}\frac{\rho^N}{(U;U)_N}
=\frac1{(\rho;U)_\infty},
$$

equations (8) and (15), together with $\|(\xi;u)_\infty\|_{\rho,U}\le(-\rho;U)_\infty$, give

$$
\boxed{
\|\mathcal C_u(y;\xi)\|_{\rho,U,Y}
\le K(\rho,U)\mathcal Q(Y),
\qquad
K(\rho,U)=\frac{(-\rho;U)_\infty}{(\rho;U)_\infty},
\qquad 0\le\rho,U,Y<1.
}
\tag{16}
$$

Because (15) is coefficientwise, the same proof with the degree extracted first yields the sharper statement

$$
\boxed{
\|X_{(1^d)}(\xi;0,u)\|_{\rho,U}
\le K(\rho,U)q(d)
\le K(\rho,U)p(d),
\qquad d\ge0,\quad 0\le\rho,U<1.
}
\tag{17}
$$

Thus the complete column satisfies the character estimate with tail base one. The dimension of a column representation is one. The partition pressure is in fact smaller than the unrestricted pressure: monotonicity of $\log(1+e^{-x})$ gives

$$
\log\mathcal Q(e^{-\varepsilon})
\le\frac1{\varepsilon}\int_0^\infty\log(1+e^{-x})\,dx
=\frac{\pi^2}{12\varepsilon}.
$$

Optimizing the coefficient bound in $\varepsilon$ gives the elementary estimate $q(d)\le\exp(\pi\sqrt{d/3})$.

## Scope

Equations (2)–(8) first follow coefficientwise from the complete Ward source, Macdonald Cauchy, and finite orthogonality. For $|v|<1$, the native pairing has equal-radius contours and convergent products. The estimate (16) proves absolute convergence of the recombined rank and partition expression throughout $|\xi|<1$, $|u|<1$, $|y|<1$, and justifies the stated coefficient norms. No evaluation of an ungrouped affine bath sum or deformation to a positive-stiffness source contour is required.

The result concerns the full column. It gives its $p(d)$ estimate with a degree-independent prefactor and tail base one throughout the strict joint Hall and grand radii. A general hook or arbitrary-character estimate, and an extension to two independent nonzero Macdonald parameters, remain outside this result.
