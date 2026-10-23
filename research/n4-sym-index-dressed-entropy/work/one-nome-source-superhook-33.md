# Complete-source character filtration and a convergent Durfee sector

Date: 2026-10-23. Batch 33. The complete physical source has an exact expansion in signed supersymmetric Schur coefficients. Its small elliptic nome imposes a cubic lower bound on the nome order of characters with large Durfee square. Combining this structure with the existing weighted Whittaker estimate proves a rank-uniform, absolutely convergent trace for an entire source-character sector, including exponential convergence of that sector to its stable value. The unresolved trace is confined to characters with Durfee size $O(d^{1/3})$ in source degree $d$. This is a reduction of the full source, not a finite-nome truncation or a confinement theorem at the target. The deductions await separate review.

## Complete virtual alphabet

Keep the exact source and finite operator from [the full Whittaker trace](one-nome-whittaker-trace-31.md):

$$
h_m=\frac{3x^m-3x^{2m}-q^m(1-p^m)}{1-q^m},
\qquad
D_NP_\mu=
\begin{cases}
(p;p)_{\mu_N}^{-1}P_\mu,&\ell(\mu)\le N,\\
0,&\ell(\mu)>N.
\end{cases}
\tag{1}
$$

The physical point is $x=i e^{-1.3}$, $q=p^{50}$, with $p=\exp[-3(1.3)/51-5\pi i/102]$. Define two infinite alphabets

$$
\begin{aligned}
A&=\{x,x,x\}\sqcup\bigsqcup_{k\ge1}
\{xq^k,xq^k,xq^k,pq^k\},\\
B&=\{x^2,x^2,x^2\}\sqcup\bigsqcup_{k\ge1}
\{x^2q^k,x^2q^k,x^2q^k,q^k\}.
\end{aligned}
\tag{2}
$$

Summing their geometric series gives $p_m(A-B)=h_m$ exactly. The notation $s_\lambda(A-B)$ means the symmetric-function specialization with these power sums. Equivalently, it is the supersymmetric Schur function with even alphabet $A$ and odd alphabet $-B$. This convention retains the minus sign in $p_m(A)-p_m(B)$ at every mode.

For $\lambda\vdash d$ let

$$
\mathsf K_\lambda p_\nu=\chi^\lambda(\nu)p_\nu,
\qquad \nu\vdash d,
$$

where $\chi^\lambda$ is the irreducible symmetric-group character and $f^\lambda=\chi^\lambda(1^d)$. Frobenius inversion gives the finite exact identity

$$
\boxed{
H_h|_{\Lambda_d}=\sum_{\lambda\vdash d}
s_\lambda(A-B)\mathsf K_\lambda.
}
\tag{3}
$$

Consequently

$$
\operatorname{Tr}_{\Lambda_d}(D_NH_h)
=\sum_{\lambda\vdash d}s_\lambda(A-B)
\operatorname{Tr}_{\Lambda_d}(D_N\mathsf K_\lambda).
\tag{4}
$$

The boundary factor in (1) remains inside every contracted trace. The isometric [Hall duality](one-nome-whittaker-hall-duality-32.md) commutes with $\mathsf K_\lambda$, so (4) also holds for the Hall width cutoff with its terminal occupation factor.

## Nome filtration

Let $\mathcal H_a=\{(i,j):i\le a\text{ or }j\le a\}$ be the equal-arm hook. Define the integer

$$
v(\lambda)=\sum_{k\ge1}|\lambda\setminus\mathcal H_{4k-1}|
=\sum_{k\ge1}\sum_{i>4k-1}(\lambda_i-(4k-1))_+.
\tag{5}
$$

Treating $p,x$ as independent formal variables, one has the exact nome valuation

$$
\boxed{\quad\operatorname{ord}_q s_\lambda(A-B)=v(\lambda).\quad}
\tag{6}
$$

The proof uses the supertableau definition of supersymmetric Schur functions and its hook support theorem; see [Berele–Regev's original paper](https://doi.org/10.1016/0001-8708(87)90007-7). Order the letters in (2) by increasing nome level, placing the even letters before the odd letters within each level. Super Schur functions are independent of this interleaving of even and odd alphabets, as also follows by setting the factorial parameters to zero in [Foley–King's ordering-invariance theorem](https://arxiv.org/abs/2007.04714). Letters at levels below $k$ consist of $4k-1$ even and $4k-1$ odd letters. The boxes occupied by this initial alphabet form a Young subdiagram, and that subdiagram lies inside $\mathcal H_{4k-1}$. Therefore every box of $\lambda\setminus\mathcal H_{4k-1}$ must have level at least $k$. The total nome exponent of a tableau is the sum, over $k\ge1$, of the number of boxes with level at least $k$, and hence is at least (5).

This lower bound is attained. Fill $\lambda\cap\mathcal H_3$ by the three even row labels in its first three rows and the three odd column labels below those rows. At level $k\ge1$, fill the layer $\lambda\cap(\mathcal H_{4k+3}\setminus\mathcal H_{4k-1})$ by its four even row labels in rows $4k,\ldots,4k+3$, and by its four odd column labels below those rows. These fillings form a supertableau: even labels can repeat across a row, odd labels can repeat down a column, and successive levels are ordered. Its total nome exponent is exactly (5).

Finally, cancellation cannot remove its formal coefficient. In a monomial $q^Lx^ap^b$ of source degree $d$, let $e$ count the odd letters of $x^2$ type and $c$ count the neutral odd letters. Then $d-a-b=c-e$, so the sign from odd letters is always $(-1)^{e+c}=(-1)^{d-a-b}$. All tableau contributions to that monomial have the same sign. Equivalently, replacing $x,p$ by $-x,-p$ and multiplying the degree-$d$ specialization by $(-1)^d$ gives a power series with nonnegative integer coefficients. This proves the equality in (6), not just its lower bound. A special numerical choice of $x,p$ may further cancel its leading coefficient; the exact statement is over the formal coefficient ring.

This formal deformation is only an algebraic device. No balancing condition is imposed away from the physical value of $q$; all following estimates evaluate the complete alphabets at that value.

Let $\delta(\lambda)$ be the Durfee size. Its square gives the useful lower bound

$$
\begin{aligned}
v(\lambda)
&\ge\sum_{j\ge0}(\delta(\lambda)-3-4j)_+^2\\
&\ge\int_0^\infty(\delta(\lambda)-3-4t)_+^2\,dt
=\frac{(\delta(\lambda)-3)_+^3}{12}.
\end{aligned}
\tag{7}
$$

In particular a fixed formal nome coefficient can see only bounded Durfee size. Equation (6) is stronger than that support statement: it counts the complete southeast area at every alphabet level.

## Positive comparison of one character coefficient

Write

$$
r=|x|,\qquad P=|p|,\qquad Q=|q|.
$$

For an auxiliary real $Q<t<1$, define positive even and odd alphabets $A^+(t),B^+(t)$ by replacing $x,p,q$ in (2) with $r,P,t$ and $x^2$ with $r^2$. Write $s_\lambda(A^+(t)\mid B^+(t))$ for the supersymmetric Schur function with positive odd letters, so that every supertableau weight is nonnegative. The nome-order bound applied before taking absolute values gives

$$
\boxed{
|s_\lambda(A-B)|
\le (Q/t)^{v(\lambda)}
s_\lambda(A^+(t)\mid B^+(t)).
}
\tag{8}
$$

Indeed, a tableau of total level $L\ge v(\lambda)$ contributes the factor $Q^L\le(Q/t)^{v(\lambda)}t^L$. All remaining letter moduli agree with the positive comparison alphabets. Infinite-alphabet sums converge absolutely because their total letter mass is finite.

Their total mass is

$$
S(t)=p_1(A^+(t))+p_1(B^+(t))
=\frac{3r+3r^2+(1+P)t}{1-t}.
\tag{9}
$$

Specializing the identity $p_1^d=\sum_{\lambda\vdash d}f^\lambda s_\lambda$ yields

$$
\sum_{\lambda\vdash d}f^\lambda
s_\lambda(A^+(t)\mid B^+(t))=S(t)^d.
\tag{10}
$$

Thus (8) can be summed over a selected character family without estimating the number of its shapes or individual tableau multiplicities.

## Convergent large-Durfee sector at the target

The [weighted Whittaker theorem](one-nome-whittaker-hall-duality-32.md) gives a finite constant $K_2(p)$ such that

$$
\|D_N|_{\Lambda_d}\|_+\le K_2(p)2^d
\qquad(N\ge1,d\ge0)
\tag{11}
$$

at $\theta=1.3$. This weaker base does not control the entire physical source, but it suffices for the sector below. Since $|\chi^\lambda(\nu)|\le f^\lambda$,

$$
|\operatorname{Tr}(D_N\mathsf K_\lambda)|
\le p(d)K_2(p)2^df^\lambda.
\tag{12}
$$

For $d\ge1$ define

$$
\mathcal E_d=\{\lambda\vdash d:v(\lambda)\ge d\},
\qquad
T^{\mathcal E}_{N,d}
=\sum_{\lambda\in\mathcal E_d}
s_\lambda(A-B)\operatorname{Tr}(D_N\mathsf K_\lambda).
\tag{13}
$$

Take $t=1/3$. Equations (8), (10), and (12) show

$$
\sum_{\lambda\in\mathcal E_d}
|s_\lambda(A-B)\operatorname{Tr}(D_N\mathsf K_\lambda)|
\le K_2(p)p(d)\eta^d,
\qquad
\eta=6QS(1/3).
\tag{14}
$$

At the physical point,

$$
\boxed{\quad \eta=0.3308803022\ldots<\frac13.\quad}
\tag{15}
$$

The strict comparison is certified with rational Taylor bounds in [the author certificate](one-nome-source-superhook-33.py). Even the coarse inequalities

$$
r<\frac{273}{1000},\qquad
P<\frac{927}{1000},\qquad
Q<\frac{219}{10000}
$$

already give $\eta<1/3$ through the polynomial expression

$$
\eta=6Q\left[\frac92(r+r^2)+\frac{1+P}{2}\right].
$$

Therefore the full sum of absolute values in (14), also summed over every degree, is finite uniformly in gauge rank. No source coefficient or nome level has been omitted in this sector.

Define its physical contribution and stable value by

$$
I_N^{\mathcal E}=C(1)\sum_{d\ge1}T^{\mathcal E}_{N,d},
\qquad
I_\infty^{\mathcal E}=C(1)\sum_{d\ge1}
\sum_{\lambda\in\mathcal E_d}s_\lambda(A-B)
\operatorname{Tr}(\mathsf K_\lambda),
\tag{16}
$$

where $C(1)=\exp[-\sum_m h_m/(m(1-p^m))]$ is the complete Cartan factor. Since $D_N=I$ below degree $N$ and $\|D_N-I\|\le(K_2(p)+1)2^d$, the same proof, followed by $p(d)\le2^{d-1}$ for $d\ge1$, gives

$$
\boxed{
|I_N^{\mathcal E}-I_\infty^{\mathcal E}|
\le\frac32|C(1)|\bigl(K_2(p)+1\bigr)
\left(\frac23\right)^N.
}
\tag{17}
$$

Equation (7) shows that every partition with $\delta(\lambda)\ge3+(12d)^{1/3}$ belongs to $\mathcal E_d$. Hence all characters remaining in the unresolved complement satisfy

$$
\boxed{\quad\delta(\lambda)<3+(12d)^{1/3}.\quad}
\tag{18}
$$

For source degrees of order $N^2$, this is a Durfee restriction of order $N^{2/3}$. It is a restriction on the source-character index $\lambda$, not on the Whittaker partition $\mu$ in (1). The two indices must not be identified.

## Phase-sensitive work still required

The complement of (13) retains the exact signed coefficients $s_\lambda(A-B)$ and all source modes. It can contain arbitrarily large source degree and arbitrarily long rows or columns; the Durfee restriction is not a finite-dimensional truncation. Its stable convergence has not been proved here.

There is a simple reason to work with contracted traces rather than a new Schatten estimate for the complete source. In each degree write $H_h=|H_h|U_h$, with $U_h$ diagonal unitary. Every unitarily invariant norm satisfies

$$
\|D_NH_h\|_{\mathcal S}=\|D_N|H_h|\|_{\mathcal S}.
\tag{19}
$$

The same loss of phases occurs for a symmetric square-root sandwich, because its diagonal phase factors can be moved to the two outside edges. Such norms cannot distinguish the physical source phase from its modulus. Equation (4), in contrast, preserves that phase before contraction. The theorem above settles the family (13) by its nome valuation; the next problem is the signed contracted trace on the complement (18).

## Author certificate

Run

```sh
uv run python research/n4-sym-index-dressed-entropy/work/one-nome-source-superhook-33.py
```

The certificate checks the strict physical inequality (15) with rational Taylor bounds. It also checks the first nonzero nome coefficient of selected Schur specializations outside the initial $(3,3)$ hook using a truncated Jacobi–Trudi calculation over rational numbers. These finite calculations illustrate the new filtration; the all-shape proof is the tableau argument above. It does not rerun the earlier source or operator certificates.
