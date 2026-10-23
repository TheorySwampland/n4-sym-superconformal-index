# Affine Fourier formula for the finite Whittaker Gram matrix

Date: 2026-10-23. Each Fourier coefficient of the normalized rank-$N$ Whittaker torus density is an exact polynomial containing at most $N!$ signed monomials before equal powers are combined. A Schur Gram entry has a further reduction to the weights of one Schur polynomial, with a single affine-denominator coefficient per weight. These formulas retain the bottom-part finite norm factor. Their small exact author certificate passes; the analytic deduction awaits separate review. They supply finite Gram matrices but do not establish a norm estimate uniform in rank and degree.

The exploration entry was read in full. The operator and positive stable norm are those of the [complete Whittaker trace](one-nome-whittaker-trace-31.md) and the [rank-two Gram reduction](whittaker-rank-two-gram-32.md).

## Density

For $|p|<1$, define

$$
W_N(z;p)=\frac{(p;p)_\infty^{N-1}}{N!}
\prod_{i\ne j}(z_i/z_j;p)_\infty,
\qquad
w_m^{(N)}(p)=\operatorname{CT}_z z^mW_N(z;p).
\tag{1}
$$

Here $m\in\mathbb Z^N$ has $\sum_i m_i=0$. The density is invariant under coordinate permutations and $z\mapsto z^{-1}$, so the same coefficient is obtained from $[z^m]W_N$. Degree-matched Gram entries involve exactly this root lattice; there is no additional determinant-coordinate ambiguity.

Put $r=(0,1,\ldots,N-1)$, and let $\operatorname{sgn}(a)$ be the permutation sign of any rearrangement $a$ of $r$, relative to this increasing order. For each such $a$, form

$$
b_i=(a_i-m_i)\bmod N,\qquad 0\le b_i<N.
$$

Discard $a$ unless $b$ has distinct entries. Then

$$
\boxed{
w_m^{(N)}(p)=\frac1{N!}
\sum_{\substack{a\text{ a permutation of }r\\
                 b=(a-m)\bmod N\text{ has distinct entries}}}
\operatorname{sgn}(a)\operatorname{sgn}(b)\,
p^{(\|m\|^2-2m\cdot a)/(2N)}.
}
\tag{2}
$$

Each retained exponent is a nonnegative integer. The expression is a finite polynomial, although the density itself is an infinite product. It gives $w_0^{(N)}=1$ immediately. Direct enumeration costs $O(N!\,N^2)$ integer operations with an elementary inversion-count sign computation, or $O(N!\,N)$ after the permutation signs have been tabulated. Permutation and inversion symmetry allow a single cached value for the canonical representative of $m$.

## Affine derivation

Write

$$
\vartheta(x;p)=(x;p)_\infty(p/x;p)_\infty,\qquad
V(z)=\det_{1\le i,j\le N}(z_i^{j-1}),
$$

$$
\mathcal A_N(z;p)
=(p;p)_\infty^{N-1}\prod_{i<j}z_j\vartheta(z_i/z_j;p).
$$

The affine $A_{N-1}$ denominator identity is

$$
\mathcal A_N(z;p)
=\sum_{\substack{k\in\mathbb Z^N\\\sum k_i=0}}
\ \sum_{b\text{ a permutation of }r}
\operatorname{sgn}(b)\,
z^{Nk+b}p^{N\|k\|^2/2+b\cdot k}.
\tag{3}
$$

This is the $A_{n-1}$ case of Corollary 6.2 in [Rosengren–Schlosser, *Elliptic determinant evaluations and the Macdonald identities for affine root systems*](https://arxiv.org/pdf/math/0505213). Their exponent is written as $\sum_i[N\binom{k_i}{2}+b_i k_i]$; $\sum_i k_i=0$ gives (3).

For each pair $i<j$, the factor $z_j$ in $\mathcal A_N$ times the corresponding factor $z_j^{-1}-z_i^{-1}$ in $V(z^{-1})$ is $1-z_j/z_i$. Consequently,

$$
W_N(z;p)=\frac1{N!}\mathcal A_N(z;p)V(z^{-1}).
\tag{4}
$$

Inserting $V(z^{-1})=\sum_a\operatorname{sgn}(a)z^{-a}$ into (4), the constant term in (1) imposes

$$
Nk+b=a-m.
\tag{5}
$$

For each $a$, equation (5) has either no solution or exactly one solution: its residue $b$ must be a permutation of $r$, and then $k=(a-m-b)/N$. Its coordinate sum vanishes automatically. Moreover,

$$
\frac N2\|k\|^2+b\cdot k
=\frac{\|a-m\|^2-\|b\|^2}{2N}
=\frac{\|m\|^2-2m\cdot a}{2N},
$$

which proves (2). The integer property follows directly from the first expression, because $\|k\|^2$ is even on the root lattice. For nonnegativity, put $c=(N-1)/2$. Since $\sum k_i=0$,

$$
\frac N2\|k\|^2+b\cdot k
=\frac N2\|k\|^2+(b-c\mathbf1)\cdot k
\ge\frac N2\|k\|^2-\frac{N-1}{2}\|k\|_1
\ge\frac12\|k\|_1\ge0.
\tag{6}
$$

## Rank specialization

For $N=2$ and $m=(n,-n)$, both permutations are retained, with common sign $(-1)^n$. Equation (2) gives precisely

$$
w_{(n,-n)}^{(2)}
=\frac{(-1)^n}{2}
\left(p^{n(n-1)/2}+p^{n(n+1)/2}\right).
\tag{7}
$$

At ranks three and four, the residue rule becomes especially short. The following table gives the number of retained permutations and their common sign. A string such as $0013$ denotes the sorted residue multiset of $m\bmod N$.

| Rank | Residue multiset | Retained term count | Common sign |
| --- | --- | ---: | :---: |
| 3 | $000,111,222$ | 6 | $+$ |
| 3 | $012$ | 3 | $-$ |
| 4 | $0000,2222$ | 24 | $+$ |
| 4 | $1111,3333$ | 24 | $-$ |
| 4 | $0013,0022,1223$ | 8 | $-$ |
| 4 | $0112,0233,1133$ | 8 | $+$ |

These exhaust the multisets with residue sum zero. They follow by enumeration of six or twenty-four permutations in (2). In the rank-three $012$ case, the three retained permutations can be written directly as $a_i=(c-m_i)\bmod3$ for $c=0,1,2$.

Thus every root-lattice coefficient is a nonzero polynomial at these two ranks; within a Fourier coefficient there is no cancellation between retained monomials. This does not exclude zeros at particular complex values of $p$, and coefficients at distant modes vanish when $p=0$.

Some explicit values are

$$
\begin{aligned}
w_{(1,-1,0)}^{(3)}&=-\frac{2+p}{6},&
w_{(1,1,-2)}^{(3)}&=\frac{1+p+p^2}{3},&
w_{(2,-2,0)}^{(3)}&=-\frac{1+2p^2}{6},\\
w_{(1,-1,0,0)}^{(4)}&=-\frac{3+p}{12},&
w_{(1,1,-1,-1)}^{(4)}&=\frac{1+p}{6},&
w_{(2,-2,0,0)}^{(4)}&=-\frac{1+p^2}{6},\\
w_{(1,1,1,-3)}^{(4)}&=-\frac{1+p+p^2+p^3}{4},&
w_{(2,1,-1,-2)}^{(4)}&=-\frac{2+3p+2p^2+p^3}{24}.
\end{aligned}
\tag{8}
$$

## Schur cancellation

Let $\lambda,\mu$ be partitions of the same degree $d$, padded to length $N$, and define

$$
B^{\mathrm{Schur}}_{\lambda\mu}
=\operatorname{CT}_z
s_\lambda(z)s_\mu(z^{-1})W_N(z;p).
\tag{9}
$$

Write the ordinary finite-variable Schur weight expansion as

$$
s_\lambda(z)=\sum_{\substack{\alpha_i\ge0\\|\alpha|=d}}
K_{\lambda,\alpha}z^\alpha,\qquad
u_\mu=(\mu_N,\mu_{N-1}+1,\ldots,\mu_1+N-1).
$$

For any integer vector $c$ with $\sum c_i=N(N-1)/2$, set

$$
\mathscr A_N(c)=
\begin{cases}
\operatorname{sgn}(b)\,
p^{(\|c\|^2-\|r\|^2)/(2N)},
&b_i=c_i\bmod N\text{ are all distinct},\\
0,&\text{otherwise}.
\end{cases}
\tag{10}
$$

The affine identity (3) says exactly that $\mathscr A_N(c)=[z^c]\mathcal A_N$. The Schur alternant cancels the second factor of (4), so

$$
\begin{aligned}
B^{\mathrm{Schur}}_{\lambda\mu}
&=\frac1{N!}\operatorname{CT}_z
s_\lambda(z)\mathcal A_N(z;p)
\sum_{\tau\in S_N}\operatorname{sgn}(\tau)z^{-\tau u_\mu}\\
&=\operatorname{CT}_z s_\lambda(z)\mathcal A_N(z;p)z^{-u_\mu}\\
&=\boxed{\sum_{\alpha}K_{\lambda,\alpha}\,
\mathscr A_N(u_\mu-\alpha).}
\end{aligned}
\tag{11}
$$

For the second equality, $s_\lambda$ is symmetric and $\mathcal A_N$ is alternating; changing integration variables shows that each of the $N!$ signed summands equals the identity-permutation term.

Formula (11) has no factorial prefactor and no permutation sum. It uses at most $\binom{d+N-1}{N-1}$ weak-composition weights. For fixed rank the count is polynomial in $d$. The multiplicities $K_{\lambda,\alpha}$ can be obtained through the multiplicity-free branching rule

$$
s_\lambda(z_1,\ldots,z_N)
=\sum_{\lambda_i\ge\nu_i\ge\lambda_{i+1}}
s_\nu(z_1,\ldots,z_{N-1})z_N^{|\lambda|-|\nu|}.
\tag{12}
$$

Equations (10)–(12) are implemented directly in the companion Python file. Unlike the individual low-rank Fourier coefficients, Schur Gram entries can have substantial cancellation. The integer polynomial should therefore be combined before evaluation at a complex nome.

For example, at $N=3$, degree three and ordered basis $(s_{(3)},s_{(2,1)},s_{(1,1,1)})$, the exact result is

$$
B^{\mathrm{Schur}}=
\begin{pmatrix}
1-p+p^5&-p+p^2-p^4&p^2\\
-p+p^2-p^4&1-2p+2p^2&-p\\
p^2&-p&1
\end{pmatrix}.
\tag{13}
$$

The lower-right entry is $1$, as required because $s_{(1,1,1)}=\det z$. More generally, $B_{(k^N),(k^N)}=1$. The stable Whittaker polynomial $P_{(k^N)}$ specializes to this determinant vector and has stable squared norm $(p;p)_k$, so its operator eigenvalue is $(p;p)_k^{-1}$. Thus the finite density used here retains exactly the bottom-part correction; it does not replace it by a projector.

## Gram reduction

For a monomial basis, let $\mathcal O_\lambda$ denote the distinct coordinate permutations of $\lambda$. Equations (1)–(2) give

$$
B^{\mathrm{mon}}_{\lambda\mu}
=\sum_{\alpha\in\mathcal O_\lambda}
\sum_{\beta\in\mathcal O_\mu}w_{\alpha-\beta}^{(N)}
=|\mathcal O_\lambda|
\sum_{\beta\in\mathcal O_\mu}w_{\lambda-\beta}^{(N)}.
\tag{14}
$$

The second equality follows from permutation symmetry and reduces the orbit work by a factor $|\mathcal O_\lambda|$.

Either (11) or (14) can be combined with the positive feature Gram $G=EE^T$, where $E$ evaluates the complete degree-$d$ orthonormal stable power sums into the chosen finite symmetric-polynomial basis. For the norm

$$
\|p_\nu\|_+^2=z_\nu\prod_{m\in\nu}|1-p^m|,
$$

$E$ is real and $G$ is positive definite. If $G=LL^T$, the argument of the rank-two note applies without change:

$$
\boxed{\|D_N|_{\Lambda_d}\|_+=\|L^TBL\|_2.}
\tag{15}
$$

The unitary diagonal phase between the stable bilinear form and its positive Hermitian norm drops out of the operator norm. The matrix dimension is the number of partitions of $d$ with at most $N$ parts; equation (15) represents the entire stable degree-$d$ space through evaluation.

## Certificate and limitation

The [dependency-free implementation](whittaker-affine-fourier-33.py) exposes:

* **fourier_polynomial(m)**: exact rational coefficients of (2), with permutation and inversion caching.
* **schur_weights(partition, rank)**: the weights in (12).
* **schur_gram_polynomial(lam, mu, rank)**: the exact integer polynomial (11).
* **evaluate_polynomial(polynomial, nome)**: evaluation preserving the caller's numeric type.

The [exact output](whittaker-affine-fourier-33.json) records agreement with the defining product at ranks $2,3,4$ through nome degrees $6,4,2$, respectively; agreement with (7) for $-30\le n\le30$; and agreement of the Schur cancellation formula with direct Fourier contraction for every Gram entry through symmetric degree four at each of these ranks. The last check also verifies symmetry and the Haar constant coefficient $B(0)=I$.

The modest certificate can be reproduced with:

    uv run research/n4-sym-index-dressed-entropy/work/whittaker-affine-fourier-33.py --output research/n4-sym-index-dressed-entropy/work/whittaker-affine-fourier-33.json

No nome-product tail or affine-lattice truncation is used in (2), (11), or (15). Exact polynomial construction does not by itself control floating-point cancellation in a large Gram matrix, the conditioning of its positive factor, or a subsequent singular-value calculation. In particular, these formulas establish neither a bound uniform in $N,d$ nor the signed-index entropy conclusion.
