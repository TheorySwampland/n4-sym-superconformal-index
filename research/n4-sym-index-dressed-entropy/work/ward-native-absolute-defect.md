# Absolute activity obstruction in the native rank defect

The native $q$-Whittaker rank-defect operator is bounded uniformly in rank after restoring the scalar mass. Nevertheless, expanding the residual activity and taking absolute values term by term gives a divergent defect majorant whenever $Q+U+QU\geq1$. This includes every pair of auxiliary radii $Q,U\geq1/2$. The divergence persists after the full stable Gaussian has been subtracted and at every fixed source degree. It is an obstruction to this particular absolute expansion, rather than to the exact marked kernel or to a cancellation-preserving norm. This new derivation awaits independent review.

## Native defect operator

Fix real $0<H<1$, let $M=(H;H)_\infty$, and write $\langle\cdot,\cdot\rangle_H$ for the positive stable Macdonald pairing with parameters $(H,0)$. Thus

$$
\langle p_\nu,p_\rho\rangle_H
=\delta_{\nu\rho}z_\nu\prod_{j\in\nu}(1-H^j).
\tag{1}
$$

The normalized finite pairing $\langle\cdot,\cdot\rangle_{N;H,0}$ is positive on the unitary torus. For $N\geq1$, define $\mathscr D_N$ by

$$
\langle F,\mathscr D_NG\rangle_H
=\langle F,G\rangle_{N;H,0}-\langle F,G\rangle_H.
\tag{2}
$$

The finite norm formula in [the marked rank-defect note](ward-marked-rank-defect.md#the-reference-pairing) makes this a diagonal operator in the native $P_\lambda(H,0)$ basis:

$$
\mathscr D_NP_\lambda=
\begin{cases}
0,&\ell(\lambda)<N,\\
\bigl((H;H)_{\lambda_N}^{-1}-1\bigr)P_\lambda,
&\ell(\lambda)=N,\\
-P_\lambda,&\ell(\lambda)>N.
\end{cases}
\tag{3}
$$

Consequently,

$$
\boxed{
\|\mathscr D_N\|_H=\max(1,M^{-1}-1),
\qquad
M\|\mathscr D_N\|_H=\max(M,1-M)\leq1.
}
\tag{4}
$$

It also annihilates every homogeneous degree below $N$. The scalar-mass cancellation in (4) is useful, but it does not by itself control the activity inserted into this operator.

## The absolute activity majorant

The residual activity is $w=(q+u-qu)/(1-h)$. Taking its coefficient norm before pairing replaces its mode values by

$$
A_m=\frac{s_m}{1-H^m},
\qquad s_m=Q^m+U^m+(QU)^m,
\qquad 0<Q,U<1.
\tag{5}
$$

For $A_\nu=\prod_{j\in\nu}A_j$, a natural positive majorant at source degree $b$ is

$$
\mathcal B_{N,b}
=M\sum_\nu\frac{A_\nu}{z_\nu}
\left\langle p_1^bp_\nu,
|\mathscr D_N|p_1^bp_\nu\right\rangle_H.
\tag{6}
$$

The insertion $p_1^b$ is unnormalized. In the one-mode coherent source $\exp(xp_1(Z)+yp_1(Z^{-1}))$, the coefficient of $x^by^b$ has the additional factor $(b!)^{-2}$. Failure of (6) persists after this fixed-degree normalization. Every summand is nonnegative. Moreover,

$$
\langle F,|\mathscr D_N|F\rangle_H
\geq
\left|\langle F,F\rangle_{N;H,0}-\langle F,F\rangle_H\right|.
\tag{7}
$$

For $F=p_1^{k+b}$, the stable moment is exactly

$$
\langle p_1^{k+b},p_1^{k+b}\rangle_H
=(k+b)!(1-H)^{k+b}.
\tag{8}
$$

On the finite unitary torus, $|p_1|\leq N$. Positivity and normalization of the native measure therefore give

$$
0\leq\langle p_1^{k+b},p_1^{k+b}\rangle_{N;H,0}
\leq N^{2(k+b)}.
\tag{9}
$$

For each fixed $N,b,H$, the ratio of the bound in (9) to (8) tends to zero. Keeping only $\nu=(1^k)$ in (6) consequently gives, as $k\to\infty$, the lower bound

$$
\begin{aligned}
M\frac{A_1^k}{k!}
\left\langle p_1^{k+b},|\mathscr D_N|p_1^{k+b}\right\rangle_H
&\geq M(1-o(1))(1-H)^b
\frac{(k+b)!}{k!}\,s_1^k\\
&=M(1-o(1))(1-H)^b k^b s_1^k.
\end{aligned}
\tag{10}
$$

Thus

$$
\boxed{
\mathcal B_{N,b}=\infty
\quad\text{if }Q+U+QU\geq1,
\qquad N\geq1,\ b\geq0.
}
\tag{11}
$$

The equality case diverges as well. Removing the finitely many activity degrees below $N-b$ cannot alter this conclusion. The obstruction therefore survives the exact charge-support theorem and the subtraction of the stable Gaussian.

## The convergence domain of this method

Conversely, suppose $s_1<1$ and choose $1<R<s_1^{-1}$. Since $s_m\leq s_1^m$, the product below converges. Degree support, (4), and the diagonal power-sum metric give the uniform estimate

$$
\boxed{
\mathcal B_{N,b}
\leq R^{-\max(N-b,0)}
\frac{b!(1-H)^b}{(1-Rs_1)^{b+1}}
\prod_{m\geq2}\frac1{1-R^m s_m}.
}
\tag{12}
$$

Indeed, a surviving term has $|\nu|+b\geq N$, so insert $R^{|\nu|}$ at the cost $R^{-\max(N-b,0)}$. Apply $M|\mathscr D_N|\leq I$. The mode-one sum is

$$
\sum_{k\geq0}\frac{(RA_1)^k}{k!}(k+b)!(1-H)^{k+b}
=\frac{b!(1-H)^b}{(1-Rs_1)^{b+1}},
$$

and every remaining mode supplies $(1-R^m s_m)^{-1}$. This proves (12). Thus the threshold $Q+U+QU<1$ is exact for the majorant (6), and inside that domain it gives exponential rank decay. This is a native positive-$H$ bound; it is not a joint absolute coefficient-norm theorem in the variable $h$. No sum over source degree or hook-fugacity disk is asserted by (12).

There is also a useful distinction on the positive real parameter slice. If the negative letter is retained inside each mode before any estimate, then

$$
\widetilde s_m=Q^m+U^m-(QU)^m
=1-(1-Q^m)(1-U^m)<1.
\tag{13}
$$

The associated positive activity series converges for every $0<Q,U<1$, with stable factor $\prod_m(1-\widetilde s_m)^{-1}=((Q;Q)_\infty(U;U)_\infty)^{-1}$. This is a pointwise positive-real statement. It does not bound the independent complex-fugacity coefficient norm, which led to (5).

## Gaussian and grand-rank scope

The complete stable source is kept exactly as

$$
\mathcal H_\infty(C,D)
=\frac{M(h)}{(q;q)_\infty(u;u)_\infty}
\Omega\!\left[\frac{(1-h)CD}{(1-q)(1-u)}\right].
\tag{14}
$$

Equations (6)–(11) concern the remaining finite-minus-stable pairing, not an estimate obtained by discarding (14). Even the source-free defect is already enough to force divergence.

The exact grand-rank expression still contains

$$
R_\infty(\xi;q,u)
\sum_{N\geq0}\xi^N
\bigl(\mathcal H_N-\mathcal H_\infty\bigr),
\qquad
R_\infty=(\xi;q)_\infty(\xi u;u)_\infty.
\tag{15}
$$

At strict radii $R_\infty$ has a finite coefficient norm. Bounding every rank contribution by (6) first, and then multiplying by this norm, nevertheless gives infinity for every nonzero rank-fugacity radius when (11) applies. A cancellation with the complete prefactor before taking absolute values is not excluded.

Nor does (11) assert that the exact fixed-rank defect has divergent $q,u$ Taylor norm. At fixed $N,H$, the finite native integral is analytic in the strict bidisk, and its complete stable Gaussian is analytic there as well. Their collected $q,u$ Taylor coefficients have finite norm at every smaller strict pair of radii. The divergent expansion has lost cancellations between different activity orders, including those supplied by the negative $qu$ letter. Quantitative continuation beyond this domain must retain such recombination; neither rank support nor the bounded native defect operator supplies it alone.
