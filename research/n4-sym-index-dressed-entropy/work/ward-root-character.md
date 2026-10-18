# Contracted character on a root slice

The character contraction in [ward-physical-character.md](ward-physical-character.md) admits an exact positive mixing argument on the real order-two root slice. It bounds every contracted character by its representation dimension times the complete eigenvalue envelope, without a cost depending on the number of cycles. A second calculation identifies the highest Hall–Littlewood coefficient with a major-index polynomial. Neither statement proves the strict joint coefficient estimate required in that companion note. These new deductions await independent review.

## Convention

On homogeneous symmetric functions of degree $d$, write

$$
\mathsf R_\xi\widetilde H_\lambda
=R_\lambda\widetilde H_\lambda,
\qquad
R_\lambda(\xi;q,u)
=\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i}.
\tag{1}
$$

For $\nu,\mu\vdash d$, set

$$
d_\nu=[p_\nu]\mathsf R_\xi p_\nu,
\qquad
X_\mu=\sum_{\nu\vdash d}\chi^\mu(\nu)d_\nu.
\tag{2}
$$

There is no factor $z_\nu^{-1}$ in this character contraction. At fixed parameter values, $\|\cdot\|_\rho$ is the coefficient norm in $\xi$ alone, with $0\le\rho<1$. Define the full eigenvalue envelope

$$
\mathcal E_d(\rho;q,u)
=\sum_{\lambda\vdash d}\|R_\lambda(\xi;q,u)\|_\rho.
\tag{3}
$$

The complete product in (1) is retained before taking this norm. Splitting its factors can discard cancellations between a root block and the residual partition.

## Positive mixing at order two

For real $-1<q<1$ and $u=-1$,

$$
\boxed{\qquad
\|X_\mu(\xi;q,-1)\|_\rho
\le (\dim\mu)\mathcal E_d(\rho;q,-1).
\qquad}
\tag{4}
$$

The bound extends to $q=\pm1$ by continuity. It controls all cycle types simultaneously and applies to every shape $\mu$, without a near-row assumption.

Here is the finite-dimensional mixing matrix. The star form on the quotient by the even power sums is positive:

$$
\Gamma=\mathbb R[p_1,p_3,p_5,\ldots],
\qquad
\langle p_\nu,p_\nu\rangle_*
=z_\nu 2^{\ell(\nu)}\prod_{m\in\nu}(1-q^m)>0
\tag{5}
$$

for every odd partition $\nu$. In degree $h$, the normalized odd power sums form a real orthonormal basis. The surviving modified Macdonald functions indexed by strict partitions $\beta\vdash h$ form another real orthonormal basis after normalization. Their existence and completeness are proved in [ward-root.md](ward-root.md), using the root factorization and the positive quotient form.

Let $O^{(h)}_{\beta,\nu}$ be the orthogonal matrix between these two bases, and put

$$
\pi^{(h)}_{\beta,\nu}
=\bigl(O^{(h)}_{\beta,\nu}\bigr)^2.
\tag{6}
$$

It follows that

$$
\pi^{(h)}_{\beta,\nu}\ge0,
\qquad
\sum_\beta\pi^{(h)}_{\beta,\nu}=1,
\qquad
\sum_\nu\pi^{(h)}_{\beta,\nu}=1.
\tag{7}
$$

In particular, the quotient diagonal is

$$
\overline d_\nu
=\sum_{\beta\text{ strict},\ |\beta|=h}
\pi^{(h)}_{\beta,\nu}R_\beta.
\tag{8}
$$

The weights are independent of $\xi$. Both sum identities in (7) matter: the first bounds each diagonal, while the second permits summing over all cycle types without an extra partition factor.

Split a general power partition uniquely as

$$
\nu=\nu_{\rm odd}\cup\bigcup_{r\ge1}(2r)^{a_r},
\qquad
|\nu_{\rm odd}|=d-2\sum_{r\ge1}ra_r.
\tag{9}
$$

The exact root factorization in [ward-root.md](ward-root.md) gives

$$
d_\nu
=\prod_{r\ge1}\kappa_r^{a_r}\,
\overline d_{\nu_{\rm odd}},
\qquad
\kappa_r=\frac{1-\xi^2}{1-\xi^2q^{2r}}.
\tag{10}
$$

For a strict partition $\beta$ and a block multiplicity vector $a$, let $\lambda(a,\beta)$ have $2a_r+\mathbf1_{r\in\beta}$ rows of length $r$. Each pair of equal rows contributes $\kappa_r$, so

$$
R_{\lambda(a,\beta)}
=\prod_{r\ge1}\kappa_r^{a_r}R_\beta.
\tag{11}
$$

Equations (8)–(11) therefore give the exact full-degree decomposition

$$
d_\nu
=\sum_{\beta\text{ strict},\ |\beta|=|\nu_{\rm odd}|}
\pi^{(|\nu_{\rm odd}|)}_{\beta,\nu_{\rm odd}}
R_{\lambda(a,\beta)}.
\tag{12}
$$

Every partition $\lambda\vdash d$ has exactly one decomposition $\lambda(a,\beta)$, obtained by reducing each row multiplicity modulo two. Thus (12) is a doubly stochastic mixing of the complete degree-$d$ eigenvalue list, with blocks indexed by $a$.

Taking the norm only after (12), summing over $\nu$, and using the second identity in (7) proves

$$
\sum_{\nu\vdash d}\|d_\nu\|_\rho
\le\sum_{\lambda\vdash d}\|R_\lambda\|_\rho
=\mathcal E_d(\rho;q,-1).
\tag{13}
$$

The character inequality $|\chi^\mu(\nu)|\le\dim\mu$ now proves (4). For fixed $d$, the complete diagonals and the finitely many eigenvalues are analytic on every closed $\xi$ disk of radius less than one. The regularity theorem cited in [ward-root.md](ward-root.md), applied on a slightly larger disk, makes their $\rho$ norms continuous as $q\to\pm1$. This gives the endpoint assertion without choosing limiting individual orthogonal bases.

## Order-one root

At $u=1$ and every complex $q$ with $|q|\le1$, the order-one root factorization gives

$$
d_\nu(\xi;q,1)
=\prod_{m\ge1}
\left(\frac{1-\xi}{1-\xi q^m}\right)^{a_m(\nu)}
=R_\nu(\xi;q,1).
\tag{14}
$$

The last equality also follows by telescoping (1) along each row. Consequently

$$
\boxed{\qquad
\|X_\mu(\xi;q,1)\|_\rho
\le(\dim\mu)\mathcal E_d(\rho;q,1).
\qquad}
\tag{15}
$$

This is a statement about the power-sum diagonal; it does not require the full specialized operator to be diagonal in that basis.

## Boundary growth of the envelope

The envelope in (4) need not be subexponential in $d$. For $d=2a$, the column partition satisfies

$$
R_{(1^{2a})}(\xi;q,-1)
=\left(\frac{1-\xi^2}{1-q^2\xi^2}\right)^a.
$$

For real $|q|<1$ and $0<\rho<1$, evaluation at $\xi=i\rho$ yields

$$
\mathcal E_{2a}(\rho;q,-1)
\ge\left(\frac{1+\rho^2}{1+q^2\rho^2}\right)^a.
\tag{16}
$$

Even the complete scalar character can grow exponentially at a root pair. At $(q,u)=(-1,1)$ and $\xi=-\rho$, (14) has factor one for each even part and factor $(1+\rho)/(1-\rho)$ for each odd part. All these values are positive, so the term $\nu=(1^d)$ gives

$$
X_{(d)}(-\rho;-1,1)
\ge\left(\frac{1+\rho}{1-\rho}\right)^d.
\tag{17}
$$

Thus a boundary estimate by $A(\rho)p(d)\dim\mu$ already fails for the trivial character. This does not contradict the proposed strict joint-radius estimate in [ward-physical-character.md](ward-physical-character.md): its prefactor may diverge as a radius approaches one, and it makes no assertion on these boundary slices.

## Highest Hall coefficient

There is a different dimension-normalized identity on the entire Hall–Littlewood boundary. Put $\phi_d(u)=\prod_{j=1}^d(1-u^j)$. The highest-coefficient formula in [ward-hall-coefficient.md](ward-hall-coefficient.md) is

$$
[\xi^d]d_\nu(\xi;0,u)
=(-1)^{\ell(\nu)}
\frac{\phi_d(u)}{z_\nu\prod_{m\in\nu}(1-u^m)}.
\tag{18}
$$

Since $\chi^{\mu'}(\nu)=(-1)^{d-\ell(\nu)}\chi^\mu(\nu)$, Frobenius's character formula gives

$$
\boxed{\qquad
[\xi^d]X_\mu(\xi;0,u)
=(-1)^d\phi_d(u)
s_{\mu'}\!\left[\frac1{1-u}\right]
=(-1)^d\sum_{T\in\operatorname{SYT}(\mu')}
u^{\operatorname{maj}(T)}.
\qquad}
\tag{19}
$$

The final equality is the standard principal-specialization identity for the major index of a standard tableau; see [Méliot and Nikeghbali, §1.2](https://www.imo.universite-paris-saclay.fr/~pierre-loic.meliot/files/modqhook.pdf). In particular, this is a polynomial identity across all roots of unity.

For the coefficient norm in $u$ at any radius $0\le U\le1$, (19) proves

$$
\boxed{\qquad
\bigl\|[\xi^d]X_\mu(\xi;0,u)\bigr\|_U
=\sum_{T\in\operatorname{SYT}(\mu')}U^{\operatorname{maj}(T)}
\le\dim\mu.
\qquad}
\tag{20}
$$

Equality holds at $U=1$. The top layer of the joint $(\xi,u)$ norm is therefore at most $\rho^d\dim\mu$. This controls that complete contracted layer even though the corresponding unweighted Schur operator norm is $\sqrt{d!}$. No bound for the lower $\xi$ layers or for independent complex $(q,u)$ follows from (20).
