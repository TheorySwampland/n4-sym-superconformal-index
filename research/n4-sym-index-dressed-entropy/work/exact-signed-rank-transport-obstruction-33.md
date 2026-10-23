# Exact signed obstruction to rank transport

Date: 2026-10-23. Batch 33. The exact full-index rank jump has a signed first trace-relation term. On the one-scalar/angular face, its complete rank quotient can be evaluated: it has a negative coefficient for every pair of distinct ranks, and an absolute coefficient strictly decreases at every adjacent rank. These are obstructions to coefficientwise positive rank transport. They do not exclude an asymptotic transport theorem with a subexponential loss, and do not provide an interior entropy counterexample.

## Full-letter rank jump

Retain the complete physical single-letter function

$$
f=1-\frac{(1-x_1)(1-x_2)(1-x_3)}{(1-p)(1-q)},
\qquad pq=x_1x_2x_3.
$$

Introduce an auxiliary formal marker $z$ and set

$$
\mathcal I_N(z)
=\int_{SU(N)}\operatorname{PE}[z f\chi_{\rm adj}]\,d\mu.
\tag{1}
$$

The physical index is recovered at $z=1$. This marker belongs to the free-letter plethystic presentation; it is not asserted to be a grading of the interacting cohomology. The derivative and vector terms of $f$ are retained in (1).

For a partition $\lambda=(1^{m_1}2^{m_2}\cdots)$, write

$$
f_\lambda=\prod_{j\ge1}f(x_1^j,x_2^j,x_3^j,p^j,q^j)^{m_j},
\qquad z_\lambda=\prod_{j\ge1}j^{m_j}m_j!.
$$

The Haar character formula used in [the connected Ward calculation](ward-connected-diagonal.md) gives

$$
\mathcal I_N(z)
=\operatorname{PE}[-zf]
\sum_\lambda\frac{z^{|\lambda|}f_\lambda}{z_\lambda}
\sum_{\substack{\mu\vdash|\lambda|\\\ell(\mu)\le N}}
\chi^\mu(\lambda)^2.
\tag{2}
$$

Indeed, the adjoint character is $|\operatorname{tr}U|^2-1$, and the central $U(1)$ acts trivially on all eigenvalue ratios. Expanding the exponential and then the power sums in the Schur basis proves (2) by orthogonality. This is an exact formal identity for the complete letter function, not an approximation by a scalar ring.

For $|\lambda|\le N$ the character sums at ranks $N$ and $N+1$ agree. At $|\lambda|=N+1$, their sole difference is the sign representation $\mu=(1^{N+1})$, whose squared character is one. Consequently

$$
\boxed{
\mathcal I_{N+1}(z)-\mathcal I_N(z)
=z^{N+1}h_{N+1}[f]+O(z^{N+2}),
}
\tag{3}
$$

where

$$
\sum_{r\ge0}u^rh_r[f]=\operatorname{PE}[uf].
$$

Thus the first rank jump is a symmetric power of the virtual letter alphabet. Its character coefficients need not be nonnegative. The positivity of the squared symmetric-group characters in (2) does not remove the physical signs inside $f_\lambda$.

This also gives a physical homogeneous statement without the auxiliary marker. In the positive grading $h=2(a_1+a_2+a_3)+3a_4$, the scalar letters have grade two, both $p$ and $q$ have grade three, and

$$
f=(x_1+x_2+x_3)-(p+q)+O_{h\ge4}.
$$

Let $h_j(x_1,x_2,x_3)$ denote the ordinary complete symmetric polynomial. For every $2\le M<N$, (2) and the absence of a rank difference through letter degree $M$ imply

$$
\boxed{
\frac{\mathcal I_N}{\mathcal I_M}
=1+h_{M+1}(x_1,x_2,x_3)
-(p+q)h_M(x_1,x_2,x_3)+O_{h\ge2M+4}.
}
\tag{3a}
$$

Only letter degree $M+1$ can contribute to either displayed positive grade. The scalar-only choice gives grade $2M+2$; replacing one scalar by either negative vector letter gives grade $2M+3$. The scalar singlet subtraction and multiplication by $\mathcal I_M^{-1}$ cannot affect those terms because their nonconstant terms have grade at least two. In particular the coefficient of $p x_1^{n_1}x_2^{n_2}x_3^{n_3}$ in the rank quotient is $-1$ whenever $n_1+n_2+n_3=M$. This includes strictly positive electric exponents, rather than only the scalar face below. The charge scale is still order $N$ when $M$ is proportional to $N$.

## Exact scalar/angular rank quotient

Set $x_1=t$ and $x_2=x_3=0$, with $p$ retained. The support cone makes this a well-defined face extraction, with $q=0$. The exact identity recorded in [the sign-frustration calculation](exact-sign-frustration-30.md), from [Hatsuda's finite-rank formula](https://arxiv.org/abs/2503.03952), is

$$
F_N(t,p):=\mathcal I_N(t,0,0,p)
=\frac{(t;p)_\infty}{(t;t)_N(t^Np;p)_\infty},
\qquad N\ge2.
\tag{4}
$$

For any $2\le M<N$, division gives the complete formal quotient

$$
\boxed{
\frac{F_N}{F_M}
=\frac1{\prod_{j=M+1}^{N}(1-t^j)}
\frac{(t^Mp;p)_\infty}{(t^Np;p)_\infty}.
}
\tag{5}
$$

In particular,

$$
[p]\frac{F_N}{F_M}
=\frac{t^N-t^M}{\prod_{j=M+1}^{N}(1-t^j)},
\qquad
\boxed{[t^Mp]\frac{F_N}{F_M}=-1.}
\tag{6}
$$

Suppose the full four-charge indices obeyed $\mathcal I_N=\mathcal I_M A_{M,N}$ with $A_{M,N}$ a formal series of nonnegative coefficients supported in the physical cone. Since $\mathcal I_M$ has constant term one, this factor is uniquely determined. Extracting the face would give $F_N/F_M$ with nonnegative coefficients, contradicting (6). Hence there is no such nonnegative multiplicative rank factor for any pair $2\le M<N$.

This conclusion concerns an exact tensor-factor interpretation of the index. It does not prohibit a signed rank identity, a map of cohomology, or estimates which allow cancellations in the factor.

## A strict absolute-coefficient decrease at every rank

The first angular row of (4) is especially simple:

$$
[p]F_N=(t^N-t)\prod_{j=2}^{N}(1-t^j)^{-1}.
\tag{7}
$$

For $N\ge3$ this cancels to

$$
[p]F_N
=-\frac{t}{(1-t^N)\prod_{j=2}^{N-2}(1-t^j)}.
\tag{8}
$$

An empty product is one. Put

$$
A_N=[t^N]\prod_{j=2}^{N-2}(1-t^j)^{-1}\ge0.
$$

At rank $N$, the part $N$ contributes one extra partition, so (8) gives

$$
[t^{N+1}p]F_N=-(A_N+1).
$$

At rank $N+1$, a part $N+1$ is too large to contribute, and a part $N-1$ would leave an unavailable part $1$. Therefore

$$
[t^{N+1}p]F_{N+1}=-A_N.
$$

Writing $c_N$ in the original four-charge coordinates, this proves

$$
\boxed{
|c_{N+1}(N+1,0,0,1)|
=|c_N(N+1,0,0,1)|-1,
\qquad N\ge3.
}
\tag{9}
$$

For example, the coefficients at ranks three and four are respectively $-1$ and $0$ at $(4,0,0,1)$; at ranks four and five they are $-2$ and $-1$ at $(5,0,0,1)$. Equation (9) is an all-rank result, not an inference from these examples.

## Consequence for the entropy strategy

The tempting partial-rank argument would place a rank $M\sim\theta N$ sector inside rank $N$ and infer a local signed-coefficient lower bound. Equations (6) and (9) show why neither a positive index factor nor coefficientwise absolute monotonicity is available even in the exact theory. The full-letter identity (3) identifies the signed trace-relation mechanism behind the issue.

The violations above occur at boundary charges of order $N$, and the strict drop in (9) is one. They do not refute a transport inequality valid only at order $N^2$ in interior windows and with a factor $e^{-o(N^2)}$. Such an inequality would require a new estimate on the complete signed rank kernel. An injection into unsigned cohomology does not supply that estimate.

There is also a separate, macroscopic charge cost in the direct spectral-projector construction: [the full-jet calculation](full-jet-spectral-lift-cost-33.md) shows that a common scalar denominator for all projector jets through order $r$ must have degree at least $(2r+1)M(N-M)$. This obstructs extending a fixed BMN block construction uniformly over the full derivative tower at the desired charge scale. It leaves open cancellations after assembling gauge-invariant operators and alternative rank-lifting mechanisms.
