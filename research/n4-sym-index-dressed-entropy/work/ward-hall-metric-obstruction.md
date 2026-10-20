# Universal positive-metric obstruction on the Hall axis

At a fixed real Hall parameter $0<U<1$, every positive metric that makes even one nontrivial real Ward operator self-adjoint has exponentially large condition number in the external degree. In that metric, hook-character operators also have a compulsory norm cost of at least $U^{-b}$ for tail size $b$. These conclusions use an exact rank-one length projector, so they do not depend on selecting the standard Hall–Littlewood metric or on estimating a particular transition matrix.

The same projector has an exponentially large positive Gram pairing at any two fixed strict positive parameters. At the origin, a full Jordan block on the hook span rules out a normalizing similarity that remains holomorphically invertible there. These are new deductions awaiting independent review. They obstruct separate metric and projector estimates; they do not obstruct cancellation in the complete Ward trace.

## Exact rank-one projector

Use the Hall inner product with orthonormal Schur basis. On degree $d\geq1$, let

$$
Jp_m=-p_m,
\qquad
\widetilde{\mathsf R}_\xi=J\mathsf R_\xi(0,U)J,
\qquad
\widetilde{\mathsf R}_\xi
=\sum_{k=1}^d(\xi;U)_k\Pi_k(U).
\tag{1}
$$

The length-one eigenspace is spanned by $e_d=s_{(1^d)}$. Write

$$
v_k=s_{(k+1,1^{d-k-1})},
\qquad 0\leq k\leq d-1,
\qquad v_0=e_d,
$$

and define

$$
a_d(U)=\sum_{k=0}^{d-1}(-U^{-1})^k v_k.
$$

The exact boundary row in [ward-hall-boundary-row.md](ward-hall-boundary-row.md#exact-row), evaluated at $\xi=U^{-1}$, gives

$$
\boxed{\qquad
\Pi_1(U)f=\langle a_d(U),f\rangle_{\mathrm H}e_d,
\qquad
p_d(U):=\|\Pi_1(U)\|_{\mathrm H}
=\left(\sum_{k=0}^{d-1}U^{-2k}\right)^{1/2}.
\qquad}
\tag{2}
$$

Here the Hermitian product is conjugate-linear in its first entry. In particular,

$$
p_d(U)^2
=U^{2-2d}\frac{1-U^{2d}}{1-U^2}.
\tag{3}
$$

This is an exact norm, rather than only the lower bound from its $h_d$ matrix element.

## Every self-adjoint metric is ill-conditioned

Let $G$ be any positive-definite operator relative to the Hall metric, with

$$
\langle x,y\rangle_G=\langle x,Gy\rangle_{\mathrm H},
\qquad
\kappa_{\mathrm H}(G)=\frac{\lambda_{\max}(G)}{\lambda_{\min}(G)}.
$$

Suppose that $\widetilde{\mathsf R}_{\xi_0}$ is self-adjoint in this metric for one fixed $0<\xi_0<1$. Its length eigenvalues $(\xi_0;U)_k$ are positive and strictly decreasing in $k$. Thus its distinct length eigenspaces are $G$-orthogonal, and every $\Pi_k(U)$ is a $G$-orthogonal projector.

For the rank-one projector (2), this implies

$$
Ge_d=c\,a_d(U),
\qquad c=\langle e_d,Ge_d\rangle_{\mathrm H}>0.
\tag{4}
$$

Put $m=\lambda_{\min}(G)$ and $M=\lambda_{\max}(G)$. The operator inequality $G^2\leq(M+m)G-mMI$ gives

$$
p_d(U)^2
=\frac{\|Ge_d\|_{\mathrm H}^2}{c^2}
\leq\frac{(M+m)c-mM}{c^2}
\leq\frac{(M+m)^2}{4mM}.
$$

Solving this inequality for $\sqrt{M/m}$ proves

$$
\boxed{\qquad
\kappa_{\mathrm H}(G)
\geq\left(p_d(U)+\sqrt{p_d(U)^2-1}\right)^2.
\qquad}
\tag{5}
$$

For fixed $U$ and $d\to\infty$, the right side is asymptotic to

$$
\frac{4}{1-U^2}\,U^{2-2d}.
\tag{6}
$$

The scalar bound in (5) is sharp for orthogonalizing the image and kernel of the single projector $\Pi_1$. Indeed, on the plane spanned by $e_d$ and $a_d(U)$, choose an orthonormal basis in which $e_d=(1,0)$ and $a_d(U)=(1,s)$, where $s=\sqrt{p_d^2-1}$. Up to positive scale, the positive matrix

$$
G_*=
\begin{pmatrix}
1&s\\
s&1+2s^2
\end{pmatrix}
$$

satisfies (4) and attains (5); extend it by an intermediate eigenvalue on the orthogonal complement. This does not assert that the same metric orthogonalizes every length eigenspace. The minimum condition number for the complete spectral decomposition can be larger.

If $S^{-1}\widetilde{\mathsf R}_{\xi_0}S$ is Hermitian, its induced metric is $G=(S^{-1})^*S^{-1}$. Therefore every such similarity has

$$
\|S\|_{\mathrm H}\|S^{-1}\|_{\mathrm H}
\geq p_d(U)+\sqrt{p_d(U)^2-1}.
\tag{7}
$$

The obstruction is not confined to a conventional Hall–Littlewood basis.

## Character-tail cost in the adapted metric

The operators $\mathsf K_\mu$ commute with $J$. Since Kronecker multiplication by $e_d$ twists by the sign representation,

$$
\mathsf K_\mu e_d=s_{\mu'}.
$$

Equation (2) consequently gives the exact contracted projector

$$
\operatorname{Tr}(\mathsf K_\mu\Pi_1(U))
=\frac{s_\mu[1-U^{-1}]}{1-U^{-1}}
=
\begin{cases}
(-U^{-1})^b,&\mu=(d-b,1^b),\\
0,&\mu\text{ is not a hook}.
\end{cases}
\tag{8}
$$

In any metric from the preceding section, $\Pi_1$ is orthogonal. With $e_d$ normalized in that metric, (8) is a diagonal matrix element of $\mathsf K_\mu$. Hence every hook satisfies

$$
\boxed{\qquad
\|\mathsf K_{(d-b,1^b)}\|_G\geq U^{-b}.
\qquad}
\tag{9}
$$

For the sign character, $b=d-1$ and $\dim(1^d)=1$. Thus a separate bound

$$
\|\mathsf K_\mu\|_G
\leq A(U)B^{d-\mu_1}\dim\mu
$$

with a prefactor independent of $d$ necessarily has $B\geq U^{-1}$. Such a direct same-parameter metric comparison cannot provide one base valid for all $0<U<1$.

The involution $\mathsf K_{(1^d)}=\omega$ gives a slightly stronger bound:

$$
\|\mathsf K_{(1^d)}\|_G
\geq U^{1-d}+\sqrt{U^{2-2d}-1}.
\tag{10}
$$

For completeness, an involution $T$ with a unit vector $v$ satisfying $|\langle v,Tv\rangle|=a>1$ leaves $\operatorname{span}\{v,Tv\}$ invariant. After an orthonormal change of basis and a possible sign, its matrix on this plane has the form

$$
\begin{pmatrix}
a&-(a^2-1)/c\\
c&-a
\end{pmatrix},
\qquad c>0.
$$

Its determinant is $-1$ and its squared Frobenius norm is at least $4a^2-2$. Its largest singular value is therefore at least $a+\sqrt{a^2-1}$. Apply this to (8) with $a=U^{1-d}$; $d=1$ is immediate.

This does not exclude a method that first transfers coefficients to a larger auxiliary parameter $V\geq V_0>0$ and then uses a $V$-dependent metric. Such a transfer requires its own proof. Nor does (9) lower-bound the complete contracted trace, which sums length sectors with cancellations.

## Two-parameter positive kernel

For real $0<U,V<1$, the Hall adjoint and (2) give

$$
\boxed{\qquad
\operatorname{Tr}\bigl(\Pi_1(V)^*\Pi_1(U)\bigr)
=\langle a_d(U),a_d(V)\rangle_{\mathrm H}
=\sum_{k=0}^{d-1}(UV)^{-k}.
\qquad}
\tag{11}
$$

This is the positive Gram kernel of the isolated rank-one projector. At any two fixed strict positive parameters it grows exponentially in $d$. Allowing the radii to depend on $d$, a bound of the form $\exp(O(\sqrt d))$ holds precisely at the scale

$$
-\log(U_dV_d)=O(d^{-1/2}),
\tag{12}
$$

up to the harmless factor $d$: the sum in (11) lies between $(U_dV_d)^{1-d}$ and $d(U_dV_d)^{1-d}$. In particular, sending only $V_d$ to one while keeping $U_d<1$ fixed cannot give such a bound. This is a statement about pairing separate projectors, not about a kernel formed from the complete $\widetilde{\mathsf R}_\xi$.

## No regular analytic normalizer at the origin

At $u=0$, the zero-mode Bernstein operator acts on the hook basis above by

$$
\mathcal B_0v_0=0,
\qquad
\mathcal B_0v_k=-v_{k-1}\quad(1\leq k\leq d-1).
\tag{13}
$$

Thus it is a single nilpotent Jordan block of length $d$ on that invariant span. The exact origin identity from [ward-baxter-finite.md](ward-baxter-finite.md) is

$$
\widetilde{\mathsf R}_{\xi_0}(0)
=(1-\xi_0)(I-\xi_0\mathcal B_0)^{-1}.
\tag{14}
$$

For $0<\xi_0<1$, the linear coefficient of this function of $\mathcal B_0$ is nonzero. Therefore (14) also has a Jordan block of length $d$ when $d\geq2$.

Suppose a matrix function $S(u)$ and its inverse were holomorphic at $u=0$, and $S(u)^{-1}\widetilde{\mathsf R}_{\xi_0}(u)S(u)$ were Hall-normal for every sufficiently small positive real $u$. Normality is closed under matrix limits. The limit at zero would consequently be normal and hence diagonalizable, contradicting (14). Thus no such regular invertible analytic normalizer exists. The same argument rules out a continuous positive metric with a positive-definite limit at zero that makes these operators self-adjoint.

A meromorphic normalizing similarity has a quantitative compulsory singularity. If $S(u)$ has pole order at most $p$ and $S(u)^{-1}$ has pole order at most $q$ at zero, then the normal spectral projector has norm one and (2) gives

$$
u^{1-d}\leq\|\Pi_1(u)\|_{\mathrm H}
\leq\|S(u)\|_{\mathrm H}\|S(u)^{-1}\|_{\mathrm H}
=O(u^{-p-q}).
$$

Consequently

$$
\boxed{\qquad p+q\geq d-1.\qquad}
\tag{15}
$$

In particular, if $S$ is holomorphic at zero, its meromorphic inverse must have pole order at least $d-1$.

A singular or meromorphic factorization can therefore still exist, but its singular factors cannot be estimated separately in a Taylor coefficient norm around zero without retaining the cancellation that restores the regularity of the complete Ward operator. None of these obstructions rules out a direct grouped-length identity, a coefficient transfer combined with a different metric, or a bound on the complete character trace.
