# Three-coset normal factor for an arbitrary subgroup

Date: 2026-10-28. Fourteenth analytic batch. Status: exact fiber factorization and character-matrix interface, awaiting independent review. This companion extends the cyclic carrier geometry from a horizontal subgroup to any finite subgroup $H\subset E_\tau$. It does not infer inverse control from standard determinants or assign the original component current.

## Complete fiber factor

Let $|H|=m$, and assume the physical flavour classes $\pm\alpha,\pm2\alpha$ remain distinct modulo $H$. The selected prime regulator has this property because its flavour order has a $Q$-primary part and $Q\nmid m$.

The complete quotient multiplier

\[
R_H(z)=\prod_{h\in H}R(z+h)
\tag{1}
\]

is elliptic on $E_\tau/H$ and has divisor

\[
2[\bar\alpha]+[-2\bar\alpha]
-2[-\bar\alpha]-[2\bar\alpha].
\tag{2}
\]

It has degree three, satisfies $R_H(-z)=R_H(z)^{-1}$, and has $R_H(0)=-1$. A generic fiber consists of $\bar X,\bar Y,\bar Z$ with sum zero. The three quotient gauge positions $(0,\bar X+\bar Y,\bar X)$, lifted to three complete $H$-cosets, give an exact rank-$3m$ Bethe family.

Let $\mathcal Z_H^{(3)}(\xi)$ denote its full original SU gamma numerator, including its Cartan factor, where all three edge values of $R_H$ equal $\xi$. Every actual Bethe multiplier is one on this family. Therefore individual original gauge-period changes leave the complete numerator invariant, despite the pair kernel's quasi-periodicity. Permuting the three inverse branches changes the gauge set only by a permutation, common translation, and possibly inversion. The numerator consequently descends to a single-valued meromorphic function on the $\xi$ sphere.

Its only possible divisor values are $0,\infty,-1$. Electric gamma divisors project to the zero or pole fibers of (1), while the vector divisor projects to the identity fiber $\xi=-1$. At a generic point of that fiber, two $H$-cosets coalesce and exactly $m$ vector pair factors have double zeros. Thus the numerator has order $2m$ at $\xi=-1$. Inversion gives equal orders at zero and infinity; the divisor degree on the sphere forces both to be poles of order $m$. Meromorphic continuation includes ramified or confluent fibers.

Writing

\[
\mathfrak n(\xi)=\frac{(\xi+1)^2}{\xi},
\]

and letting $S$ be the three-coset configuration at $\xi=1$, one obtains the exact full-source identity

\[
\boxed{\mathcal Z_H^{(3)}(\xi)
=\mathcal Z_S\left[\frac{\mathfrak n(\xi)}4\right]^m.}
\tag{3}
\]

At $\xi=1$, the quotient inverse points are the three nonidentity two-torsion points. Up to common translation, $S=K\setminus H$, where $K=[2]^{-1}H$ has order $4m$. The source lead separately evaluates the complete numerator anchor using these actual subgroup configurations; no determinant estimate is included in that source identity.

## Complete normal factor

Decompose the tangent space along the three cosets into characters of $H$. The trivial character retains the effective rank-three equations. Every nontrivial character $\chi$ gives an actual $3\times3$ normal block $B_\chi(\xi)$, with the original character carry retained.

The complete determinant has the universal fiber factor

\[
\boxed{\det B_\chi(\xi)=d_{H,\chi}\,\mathfrak n(\xi).}
\tag{4}
\]

The argument uses the same divisor geometry as the horizontal identity, but no horizontal coordinate or nome asymptotic is needed.

At an electric fiber, each of the three oriented reduced edges selects an original physical divisor modulo $H$. Let its character weight be $\chi(h_e)$. Balance and the sum-zero edge relation imply $\sum_e h_e=0$ in $H$, so the product of the three weights is one. The leading pole matrix is therefore diagonally conjugate to the ordinary reduced Laplacian. Differentiating the fiber sum relation gives the familiar rank-one condition on its three leading edge coefficients. A $3\times3$ matrix with a rank-one leading Laurent coefficient has determinant pole order at most one.

At $\xi=-1$, the two coinciding cosets give conjugately identical rows and columns. The determinant vanishes there. Character inversion gives the transpose block, and inversion of every gauge point sends $\xi$ to $\xi^{-1}$. Thus the determinant is invariant under $\xi\mapsto\xi^{-1}$ and has a double zero at $-1$. Its only possible poles are zero and infinity. This proves (4), including the possibility that $d_{H,\chi}=0$ at a special physical parameter. Quantitative nonvanishing of the coefficient remains a separate assertion.

Combining (3)–(4) gives the entire scalar normal quotient

\[
\boxed{
\frac{\mathcal Z_H^{(3)}(\xi)}
{\prod_{\chi\ne1}\det B_\chi(\xi)}
=
\frac{\mathcal Z_S}{4^m\prod_{\chi\ne1}d_{H,\chi}}\,
\mathfrak n(\xi).}
\tag{5}
\]

All norm-end powers cancel exactly. The actual remaining trivial-character normal operation, coordinate conversion, and original component current are retained outside (5).

## Exact four-coset matrix

The anchor $\xi=1$ permits a useful exact relation to standard characters, but it is not a principal-minor lower bound.

Choose representatives $t_0=0,t_1,t_2,t_3$ for $K/H\simeq(\mathbb Z/2)^2$. Write $k(z)$ for the complete even logarithmic derivative of the physical multiplier. For a character $\chi$ of $H$, choose any extension $\widetilde\chi$ to $K$, and define

\[
\kappa_a=\sum_{h\in H}k(t_a+h),\qquad
b_a=\sum_{h\in H}k(t_a+h)\widetilde\chi(t_a+h)^{-1},
\quad a=1,2,3,
\]
\[
s=\kappa_1+\kappa_2+\kappa_3,\qquad
h_\chi=\Lambda_{H,\chi},\qquad q=h_\chi+s.
\tag{6}
\]

After the harmless diagonal character gauge, the full standard $K$ block is the Klein-four circulant matrix with diagonal $q$ and off-diagonal entries $-b_a$. Its four actual character eigenvalues are

\[
\lambda_\mu=q-\sum_{a=1}^3\mu(a)b_a,
\qquad \mu\in\widehat{K/H}.
\tag{7}
\]

The three-coset configuration omits the interaction with the removed coset $H$. Its block is therefore

\[
\boxed{
B_\chi(1)=
\begin{pmatrix}
q-\kappa_1&-b_3&-b_2\\
-b_3&q-\kappa_2&-b_1\\
-b_2&-b_1&q-\kappa_3
\end{pmatrix}.}
\tag{8}
\]

The subtraction of $\operatorname{diag}(\kappa_1,\kappa_2,\kappa_3)$ is essential. Even though (8) is formed from a principal submatrix of the full $K$ block, the physical normal matrix is not that principal submatrix alone.

The effective rank-three continuous relation is

\[
\kappa_1\kappa_2+\kappa_1\kappa_3+\kappa_2\kappa_3=0.
\tag{9}
\]

Expanding (8) with (9) gives

\[
\boxed{
\begin{aligned}
\det B_\chi(1)
={}&q^3-sq^2-q(b_1^2+b_2^2+b_3^2)\\
&+\kappa_1b_1^2+\kappa_2b_2^2+\kappa_3b_3^2
-\kappa_1\kappa_2\kappa_3-2b_1b_2b_3\\
={}&\frac14 e_3(\lambda_0,\lambda_1,\lambda_2,\lambda_3)
-sq^2+\sum_a\kappa_ab_a^2-\kappa_1\kappa_2\kappa_3.
\end{aligned}}
\tag{10}
\]

This is an exact expression in standard spectral values and the three untwisted coset sums. It contains an additional cancellation, rather than a product of known nonzero determinants.

For example, the algebraic data

\[
(\kappa_1,\kappa_2,\kappa_3)=(1,1,-1/2),\qquad
q=2,\qquad (b_1,b_2,b_3)=(0,0,1)
\tag{11}
\]

satisfy (9) and give $\det B_\chi(1)=0$. Nevertheless the four eigenvalues (7) are $1,1,3,3$, and $h_\chi=q-s=1/2$. The three intermediate order-$2m$ subgroup eigenvalue pairs $h_\chi+\kappa_a\pm b_a$ are also nonzero: $(3/2,3/2)$, $(3/2,3/2)$, and $(1,-1)$. The nontrivial order-two $K$ eigenvalues are $1,1,4$.

Equation (11) is an algebraic interface example, not a claim that these numbers are attained by the physical theta kernel. It proves that standard nonvanishing and this matrix decomposition alone cannot provide the missing lower bound. A further elliptic identity or a quantitative symbol anchor is necessary.

## Dual-pole cofactor

There is an explicit cofactor formula useful for the separate dual-symbol argument. Suppose one of the full $K$ eigenvalues has a simple pole and write it as $\lambda_0=t$, while the other three have finite values $\ell_1,\ell_2,\ell_3$. Label them so that

\[
q=\frac{t+\ell_1+\ell_2+\ell_3}{4},\qquad
b_i=\frac{-t-\ell_i+\ell_j+\ell_k}{4}.
\]

The quadratic powers of $t$ in (10) cancel. Its coefficient of $t$ is exactly

\[
\boxed{
\frac14\left[
e_2(\ell_1,\ell_2,\ell_3)
-\sum_{i=1}^3(s-\kappa_i)\ell_i
\right].}
\tag{12}
\]

Since the three untwisted order-two eigenvalues of $K$ are
$\lambda_i^{(0)}=2(s-\kappa_i)$, this is also

\[
\frac14\left[e_2(\ell)-\frac12\sum_i\lambda_i^{(0)}\ell_i\right].
\]

It is a quadratic cofactor of the finite companion values. It should not be replaced by the nonzero residue of the single diverging standard eigenvalue. The separate isogeny-normal route derives the needed coefficient anchor from the full Kronecker phase polynomial; equation (12) supplies a compatible matrix normalization.

## Scope

The exact results here are the universal full-source fiber dependence (3), complete normal fiber dependence (4), global scalar quotient (5), and the matrix/cofactor interfaces (8)–(12). They retain every character and every contact-end power. They do not bound $\prod_{\chi\ne1}d_{H,\chi}$ at a specified regulator by appealing to standard principal minors.

Even after that coefficient product is bounded, the original trivial-character current, its auxiliary-target continuation, all physical caps, and the assigned incidence remain part of the full nonstandard complement. The subgroup extension does not remove that current by a formal fiber norm.
