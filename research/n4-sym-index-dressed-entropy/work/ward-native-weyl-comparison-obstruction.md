# Native hook bound and Weyl comparison obstruction

At fixed strict native radii, the Macdonald hook normalization of a partition with at most $N$ rows costs only an exponential in $N$. The normalization ratios in an entire multiplication word telescope to its two endpoints. This useful fact does not imply the same rank bound for a comparison with Schur evaluations: an explicit Hall–Littlewood family has a ratio growing as $\exp(cN^2)$, even though its hook factor grows only as $\exp(cN)$. In particular, an additional factor $N!$ does not repair that termwise comparison.

The obstruction concerns this specific comparison. It is not a lower bound for the complete paired source, a general basis condition number, or the physical index. The derivations below await review.

## Endpoint hook estimate

Use ordinary native Macdonald parameters $(h,u)$ and

$$
b_\lambda(h,u)
=\prod_{s\in\lambda}
\frac{1-h^{a(s)}u^{l(s)+1}}
{1-h^{a(s)+1}u^{l(s)}}.
\tag{1}
$$

Let $\|\cdot\|_{J,U}$ be the joint Taylor coefficient norm at $|h|=J<1$ and $|u|=U<1$. Set

$$
\begin{aligned}
B_+(J,U)&=\prod_{a\ge0}
\frac{1+UJ^a}{1-J^{a+1}},\\
B_-(J,U)&=\prod_{a\ge0}
\frac{1+J^{a+1}}{1-UJ^a},\\
B(J,U)&=\max\{B_+(J,U),B_-(J,U)\}.
\end{aligned}
\tag{2}
$$

Both products are finite. For every $\lambda$ with $\ell(\lambda)\le N$,

$$
\boxed{
\|b_\lambda\|_{J,U}\le B_+(J,U)^N,
\qquad
\|b_\lambda^{-1}\|_{J,U}\le B_-(J,U)^N.
}
\tag{3}
$$

Indeed, a cell with arm $a$ and leg $l$ contributes at most

$$
\frac{1+J^aU^{l+1}}{1-J^{a+1}U^l}
\le\frac{1+UJ^a}{1-J^{a+1}}
$$

to the first norm. In one row, the arm lengths are distinct nonnegative integers. Its product is therefore bounded by $B_+$. The inverse factor similarly satisfies

$$
\frac{1+J^{a+1}U^l}{1-J^aU^{l+1}}
\le\frac{1+J^{a+1}}{1-UJ^a},
$$

giving $B_-$ per row. Submultiplicativity proves (3). This is an estimate in the joint coefficient norm, not just at positive parameter values.

For a complete power-sum multiplication word, write

$$
a^P_{\lambda\kappa,\nu}
=[P_\lambda]p_\nu P_\kappa,
\qquad
a^Q_{\lambda\kappa,\nu}
=[Q_\lambda]p_\nu Q_\kappa,
\qquad Q_\lambda=b_\lambda P_\lambda.
$$

Then the exact relation is

$$
a^Q_{\lambda\kappa,\nu}
=\frac{b_\kappa}{b_\lambda}
a^P_{\lambda\kappa,\nu},
\qquad
a^P_{\lambda\kappa,\nu}a^Q_{\lambda\kappa,\nu}
=\frac{b_\kappa}{b_\lambda}
\bigl(a^P_{\lambda\kappa,\nu}\bigr)^2.
\tag{4}
$$

If both endpoints have at most $N$ rows, (3) yields

$$
\left\|\frac{b_\kappa}{b_\lambda}\right\|_{J,U}
\le B(J,U)^{2N}.
\tag{5}
$$

Intermediate hook factors cancel before estimation. Thus (5) is paid once for the entire word, independently of its length. It does not estimate the remaining raw coefficient in (4). The oscillator normalization and the independent bath marks must still be combined with the source as in [the retained paired-source formula](ward-sublinear-tail-pairing.md).

## Hall staircase evaluation

Fix $N\ge2$, put

$$
K=\frac{N(N-1)}2,
\qquad
\delta_N=(N-1,N-2,\ldots,1,0),
\qquad
\lambda(M)=M\delta_N,
\quad M\in\mathbb Z_{\ge1}.
\tag{6}
$$

For every fixed Hall parameter $t$, the exact Schur evaluation and the leading Hall–Littlewood evaluation are

$$
\boxed{
s_{\lambda(M)}(1^N)=(M+1)^K,
\qquad
P_{\lambda(M)}(1^N;0,t)
=(1-t)^K M^K+O_{N,t}(M^{K-1}).
}
\tag{7}
$$

In fact the second evaluation is a polynomial in $M$ of degree at most $K$, with displayed leading coefficient.

The Schur identity follows directly from the Weyl dimension formula:

$$
s_{\lambda(M)}(1^N)
=\prod_{i<j}
\frac{\lambda_i(M)-\lambda_j(M)+j-i}{j-i}
=\prod_{i<j}(M+1).
\tag{8}
$$

For the second identity, all $N$ padded parts of $\lambda(M)$ are distinct. Hence the Hall–Littlewood symmetrization has normalization one:

$$
P_{\lambda(M)}(x_1,\ldots,x_N;0,t)
=\sum_{\sigma\in S_N}
\sigma\left[
x^{M\delta_N}
\prod_{i<j}\frac{x_i-tx_j}{x_i-x_j}
\right].
\tag{9}
$$

Put $x_i=e^{\varepsilon y_i}$ with distinct $y_i$, and multiply (9) by $\Delta(x)=\prod_{i<j}(x_i-x_j)$. The numerator becomes an alternating sum. Since

$$
\Delta(e^{\varepsilon y})
=\varepsilon^K\Delta(y)+O(\varepsilon^{K+1}),
$$

the specialization at $1^N$ is determined by its coefficient of $\varepsilon^K$. That coefficient is polynomial in $M$ of degree at most $K$.

Its term of degree $K$ in $M$ takes every power of $\varepsilon$ from $x^{M\delta_N}$, and takes the constant term $(1-t)^K$ from $\prod_{i<j}(x_i-tx_j)$. The remaining alternating exponential is

$$
\det\!\left[e^{\varepsilon M(N-j)y_i}\right]_{i,j=1}^N
=\varepsilon^K M^K\Delta(y)+O(\varepsilon^{K+1}).
\tag{10}
$$

The leading constant is one because $\prod_{i<j}(j-i)=\prod_{j=0}^{N-1}j!$. Every other contribution to the coefficient of $\varepsilon^K$ uses at least one power of $\varepsilon$ from the finite product, and consequently has degree at most $K-1$ in $M$. Dividing by $\Delta(e^{\varepsilon y})$ proves (7).

Now choose $t=-U$ with fixed $0<U<1$. Equation (7) gives

$$
\boxed{
\lim_{M\to\infty}
\frac{P_{\lambda(M)}(1^N;0,-U)}
{s_{\lambda(M)}(1^N)}
=(1+U)^{N(N-1)/2}.
}
\tag{11}
$$

The native hook factor is much smaller. At $h=0$, (1) reduces to

$$
b_\lambda(0,t)
=\prod_{r\ge1}\prod_{j=1}^{m_r(\lambda)}(1-t^j).
$$

The $N-1$ positive parts of $\lambda(M)$ are distinct, so

$$
\boxed{
b_{\lambda(M)}(0,-U)=(1+U)^{N-1}.
}
\tag{12}
$$

## Consequence and scope

For fixed $U>0$, no constants $A,C$ independent of $N,M$ can satisfy the termwise comparison

$$
\left|P_{\lambda(M)}(1^N;0,-U)\right|
\le A\,N!e^{CN}\,s_{\lambda(M)}(1^N)
\qquad(N\ge2,\ M\ge1).
\tag{13}
$$

Taking $M\to\infty$ at fixed $N$ would force $(1+U)^{N(N-1)/2}\le A N!e^{CN}$, which fails as $N\to\infty$. The same argument excludes any proposed comparison whose logarithmic rank background is $o(N^2)$ uniformly in $M$.

Thus an exponential endpoint hook bound cannot by itself justify a Schur-evaluation comparison with an $N!e^{CN}$ background. A proof using Weyl grouping would need an additional cancellation that avoids this termwise estimate.

The degree in this example is $|\lambda(M)|=MK$. It tends to infinity in the limit used above. Degree weights, the retained thermal bath, the paired activity marks, and the complete signed source can therefore change the conclusion after summation. Equations (11)–(13) establish no lower bound for those completed objects and do not refute the sufficient source hypothesis in [the adaptive grand-radius criterion](ward-adaptive-grand-radius.md).
