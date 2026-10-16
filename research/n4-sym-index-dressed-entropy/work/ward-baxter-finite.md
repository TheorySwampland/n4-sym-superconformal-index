# Finite Baxter representation of the Ward ratio

The full Ward ratio has a regular finite-dimensional marked-space realization. Its entries are polynomial in the independent parameters $q,u$, its spectrum consists of addable-corner weights, and its positive-index compression is a scaled copy of the same construction in one lower degree. At $q=u=0$, a separate Bernstein-operator degeneration gives a degree-independent bound for the complete power-sum diagonal. The finite realization does not yet give an exponential bound away from this point. The derivations below await independent review.

## Boundary operator

Write $\widehat{\mathsf R}_\xi$ for the operator in the ordinary Macdonald basis $P_\lambda(q^{-1},u)$ with the same eigenvalues as $\mathsf R_\xi$ in [ward-gaussian.md](ward-gaussian.md). Simultaneous inversion of ordinary Macdonald parameters changes the scalar product on each homogeneous degree by a common scalar, so $P_\lambda(q^{-1},u)=P_\lambda(q,u^{-1})$. The passage to modified Macdonald functions is diagonal in power sums. Consequently

$$
[p_\nu]\widehat{\mathsf R}_\xi p_\nu
=[p_\nu]\mathsf R_\xi p_\nu.
$$

Define the normalized row-boundary operator by

$$
E_zP_\lambda
=\prod_{i\ge1}\frac{1-zq^{\lambda_i}u^{i-1}}{1-zu^{i-1}}P_\lambda.
$$

Telescoping each finite row gives the exact Baxter product

$$
\boxed{\quad
\widehat{\mathsf R}_\xi
=\prod_{j\ge0}E_{qu\xi q^j}E_{\xi q^j}^{-1}.
\quad}
$$

This is an identity of commuting operators. It is formal in $\xi$ and converges on each fixed homogeneous degree when $|q|,|u|,|\xi|<1$.

For orientation, [Nazarov–Sklyanin, equations (25)–(26)](https://arxiv.org/html/1212.2960v3#S1.SS6) identify $E_z$ with $A(z^{-1};q^{-1},u)$. Their Hall–Littlewood normal form becomes

$$
E_z
=\sum_{k\ge0}\frac{(-z)^ku^{k(k-1)/2}}{(z;u)_k}
\sum_{\ell(\mu)=k}q^{|\mu|}Q_\mu(u)P_\mu^{*_{q^{-1},u}}.
$$

The inner sum is finite on each homogeneous degree. Although its separate terms can contain Hall–Littlewood normalization denominators, the marked construction below has no such denominators.

## Regular marked operator

Let $Q_n$ denote multiplication by the coefficient of $v^n$ in

$$
Q(v)=\exp\left(\sum_{m\ge1}\frac{1-u^m}{m}p_mv^m\right),
$$

and let $T_n$ be the differential operator defined by

$$
T(v)=\exp\left(\sum_{m\ge1}(q^m-1)v^m\partial_{p_m}\right)
=\sum_{n\ge0}T_nv^n.
$$

Both have polynomial coefficients in $q,u$. Put $s=qu$, give an auxiliary variable $y$ degree one, and set

$$
V_d=\bigoplus_{i=0}^d y^i\Lambda_{d-i}.
$$

Define $K_d\in\operatorname{End}(V_d)$ by its block entries

$$
\boxed{\quad
(K_d)_{ij}
=\sum_{k=0}^{\min(i,j)}s^kT_{i-k}Q_{j-k},
\qquad 0\le i,j\le d.
\quad}
$$

Composition is in the displayed order: $Q$ acts first. The summand raises external degree by $j-k$ and lowers it by $i-k$, so it has the required degree shift $j-i$. In particular, $K_d$ is a finite matrix over $\mathbb Q[q,u]$.

The potentially negative parameter powers in the original Lax operator cancel explicitly. Indeed, the ordinary adjoint generating series is

$$
Q^*(v)=\exp\left(\sum_{m\ge1}(1-q^{-m})v^m\partial_{p_m}\right),
\qquad q^nQ_n^*=T_n.
$$

Therefore $q^iQ_{i-k}^*u^kQ_{j-k}=s^kT_{i-k}Q_{j-k}$.

This $K_d$ is the degree-$d$ restriction of the full Lax operator constructed in [Mickler, Definition 3.1](https://arxiv.org/html/2610.12326v1#S3.SS1), with parameters $\mathsf q=q^{-1}$ and $\mathsf t=u$. That preprint, dated 8 October 2026, proves its corner eigenbasis. The following block calculation also gives its characteristic polynomial directly from the earlier Nazarov–Sklyanin identity.

Let

$$
C_d=(Q_1,\ldots,Q_d),\qquad
B_d=(T_1,\ldots,T_d)^{\mathsf T}.
$$

After identifying $y\Lambda[y]_{d-1}$ with $V_{d-1}$, the block form is

$$
K_d=
\begin{pmatrix}
1&C_d\\
B_d&sK_{d-1}+B_dC_d
\end{pmatrix}.
$$

In particular, subtracting the rank-$\dim\Lambda_d$ term $B_dC_d$ from the positive-index compression leaves exactly $sK_{d-1}$.

[Nazarov–Sklyanin, Theorem 1](https://arxiv.org/html/1411.1315v3#S2.SS1), with the same parameter inversion, now reads

$$
\boxed{\quad
(1-z)E_zE_{uz}^{-1}
=(1-z)-zC_d(1-zsK_{d-1})^{-1}B_d
\quad\text{on }\Lambda_d.
\quad}
$$

This formula uses the complete finite resolvent. It is unrelated to replacing a finite-rank quantum Lax operator by an ordinary trace of its powers, which fails in [macdonald-lax.md](macdonald-lax.md).

## Corner characteristic polynomial

Block Gaussian elimination gives

$$
\det_{V_d}(1-zK_d)
=\det_{V_{d-1}}(1-zsK_{d-1})
\det_{\Lambda_d}\bigl((1-z)E_zE_{uz}^{-1}\bigr).
$$

To see this without commuting operator entries, start with the ordinary finite block matrix $1-zK_d$ and subtract $B_d$ times its first block row from the second. The resulting block matrix is

$$
\begin{pmatrix}
(1-z)I&-zC_d\\
-B_d&1-zsK_{d-1}
\end{pmatrix}.
$$

Its Schur complement is $(1-z)I-zC_d(1-zsK_{d-1})^{-1}B_d$, giving the determinant identity above. The term $1-z$ is necessary already on the vacuum, where $E_z=1$ and the off-diagonal blocks are absent.

For a partition $\lambda$, let $\mathcal A_\lambda$ and $\mathcal R_\lambda$ denote its addable and removable cells, in zero-based coordinates, and put $c(i,j)=q^ju^i$. Row telescoping gives

$$
(1-z)\frac{E_\lambda(z)}{E_\lambda(uz)}
=\frac{\prod_{a\in\mathcal A_\lambda}(1-zc(a))}
{\prod_{r\in\mathcal R_\lambda}(1-zs c(r))}.
$$

The bijection $(\mu,a)\leftrightarrow(\lambda=\mu+a,r=a)$ identifies every denominator factor at degree $d$ with a numerator factor of $\det(1-zsK_{d-1})$. Starting from $K_0=1$, induction proves

$$
\boxed{\quad
\det_{V_d}(1-zK_d)
=\prod_{\lambda\vdash d}\prod_{a\in\mathcal A_\lambda}(1-zc(a)).
\quad}
$$

Thus the finite operator is regular at every parameter collision and has exactly the expected corner spectrum, with multiplicity. Its spectral radius for $d\ge1$ is at most $\max(|q|,|u|)$ on the closed bidisc. This controls pole location but does not by itself control the resolvent norm of a nonnormal matrix.

## Bernstein kernel after a universal conjugation

Let $S$ be the parameter-independent automorphism

$$
(Sf)(p,y)=f(p_1-y,p_2-y^2,\ldots;y).
$$

Write $\mathcal K=S^{-1}KS$ on $\Lambda[y]$. An explicit kernel is

$$
\boxed{\quad
\mathcal Kf(p,y)
=\operatorname{CT}_w
\frac{Q(w^{-1};p)}{1-qy/w},
f\bigl(p_m+(qy)^m-w^m\,;w\bigr).
\quad}
$$

Here $Q(w^{-1};p)$ and $(1-qy/w)^{-1}$ are expanded in nonpositive powers of $w$; the constant term is finite on a polynomial input. For a derivation, $K$ is semilinear over $\Lambda$ with the substitution $p_m\mapsto p_m+(q^m-1)y^m$. Its values on auxiliary monomials satisfy

$$
\sum_{i\ge0}K(y^i)v^i
=Q(v;p)\frac{1-yv}{(1-qyv)(1-uyv)}.
$$

Applying $S^{-1}$ cancels $1-yv$ against the additional factor in $Q(v;p+y)$ and cancels $1-uyv$ as well. Hence

$$
S^{-1}K(y^i)=\sum_{j=0}^iq^jy^jQ_{i-j}(p),
$$

which yields the boxed constant term by linearity.

This kernel exposes a regular Schur expansion. If $\lambda/\mu$ is a horizontal strip and $h=|\lambda|-|\mu|$, then

$$
\mathcal K(s_\lambda y^i)
=\sum_{\substack{\mu\subseteq\lambda\\\lambda/\mu\text{ horizontal}}}
\sum_{k,n\ge0}
q^{h+k}(-u)^n y^{h+k}e_n\,s_{(i-k-n,\mu)}.
$$

The generalized Schur function is interpreted by Jacobi–Trudi straightening, including its possible zero value. This is a finite identity in each degree. At $q=u=0$ it reduces to $\mathcal K(s_\lambda y^i)=s_{(i,\lambda)}$. Away from the origin, a successful norm argument would have to control complete sequences of these strip moves; taking absolute values at each repeated application is not yet justified by a degree-only exponential estimate.

## Complete diagonal bound at the origin

Return to the modified-Macdonald realization. Put

$$
D_0f[X]=\operatorname{CT}_z\operatorname{Exp}[-zX]f[X+1/z]
\qquad(q=u=0).
$$

At $u=0$ the row-boundary operator is $(1-zD_0)/(1-z)$. Setting $q=0$ in the Baxter product therefore gives the exact identity

$$
\boxed{\quad
\mathsf R_\xi\big|_{q=u=0}
=(1-\xi)(1-\xi D_0)^{-1}.
\quad}
$$

Let $J$ be the algebra automorphism $J(p_m)=-p_m$ for every $m$. Then

$$
JD_0J
=\operatorname{CT}_z H(z)E^\perp(-z^{-1})
=\mathcal B_0,
$$

where $\mathcal B_0$ is the zero-mode Bernstein operator. Jacobi–Trudi straightening gives

$$
\mathcal B_0s_\lambda=s_{(0,\lambda)}.
$$

Every nonzero image is a signed Schur function, and distinct nonzero inputs have distinct images. Explicitly, if the initial zero is moved past $k$ rows in straightening, the output is

$$
\mu=(\lambda_1-1,\ldots,\lambda_k-1,k,\lambda_{k+1},\ldots),
\qquad\text{with sign }(-1)^k.
$$

The integer $k$ is uniquely recoverable from $\mu$ by $\mu_{k+1}=k$: the left side is nonincreasing in $k$, while the right side is strictly increasing. Thus $\mathcal B_0$ is a signed partial permutation in the orthonormal Schur basis for the Hall inner product. It has operator norm at most one. On positive degree, each nonzero step lowers the first row, so it is nilpotent.

The automorphism $J$ is diagonal in power sums and leaves every matrix diagonal unchanged. Since $p_\nu/\sqrt{z_\nu}$ is a Hall unit vector,

$$
\left|[p_\nu]D_0^np_\nu\right|
=\left|\left\langle\frac{p_\nu}{\sqrt{z_\nu}},
\mathcal B_0^n\frac{p_\nu}{\sqrt{z_\nu}}\right\rangle\right|
\le1.
$$

For the absolute $\xi$ coefficient norm at any $0\le\rho<1$, this proves the uniform estimate

$$
\boxed{\quad
\left\|[p_\nu]\mathsf R_\xi p_\nu\big|_{q=u=0}\right\|_\rho
\le\frac{1+\rho}{1-\rho},
\qquad\text{for every partition }\nu.
\quad}
$$

The bound is independent of $|\nu|$ and controls the complete grand-fugacity series. It is a cancellation-preserving finite-time estimate at a single parameter point, not a bound for the independent $q,u$ Wiener norm.

## Remaining estimate

The marked formulation supplies a genuine regular Lax space and a recursive Schur complement, so the forbidden-partition issue of the finite-rank ordinary-trace shortcut does not occur. The unresolved task is to control the complete resolvents or their paired Baxter product with a cost exponential in external degree. The corner spectrum and the norm of a single vertex do not supply that control: a nonnormal resolvent can be much larger than its spectral radius suggests. The origin argument identifies a concrete cancellation mechanism, and the Bernstein kernel expresses its deformation without parameter-resonance denominators.
