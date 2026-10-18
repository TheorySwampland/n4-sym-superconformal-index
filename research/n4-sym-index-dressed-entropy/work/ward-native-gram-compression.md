# Native Gram compression

The normalized finite $q$-Whittaker Gram polynomial satisfies a uniform multicycle bound with the correct centralizer factor. The proof keeps the complete Laurent character expansion until after the affine denominator has been contracted. For a partition $\nu$ of $n$, it gives

$$
\boxed{
\|G_{N,\nu}\|_{h,1}
\le
\left(\sum_{m=0}^{n}p(m)^2\right)^{1/2}
\sqrt{z_{\nu\sqcup\nu}}
\le
2^{\ell(\nu)}\left(\sum_{m=0}^{n}p(m)^2\right)^{1/2}z_\nu
\le 4^n z_\nu .
}
\tag{1}
$$

Here $p(m)$ is the partition number, $z_\nu=\prod_j j^{m_j(\nu)}m_j(\nu)!$, and $\nu\sqcup\nu$ doubles every multiplicity. The constant is independent of $N$. The first two bounds retain a subexponential factor in $n$ when $\ell(\nu)=o(n)$. This is a new derivation awaiting independent review.

## Normalization

For $N\ge1$, define the normalized finite $(h,0)$ functional on symmetric Laurent polynomials by

$$
\mathcal T_{N,h}(H)
=\frac{(h;h)_\infty^{N-1}}{N!}
\operatorname{CT}_{z_1,\ldots,z_N}
\left[H(z)\prod_{i\ne j}(z_i/z_j;h)_\infty\right].
\tag{2}
$$

It has vacuum mass one. In particular,

$$
G_{N,\nu}(h)
=\langle p_\nu,p_\nu\rangle_{h,0,N}
=\mathcal T_{N,h}\bigl(p_\nu(z)p_\nu(z^{-1})\bigr).
\tag{3}
$$

This is the normalization in which the finite monic $q$-Whittaker norm is

$$
\langle P_\lambda,P_\lambda\rangle_{h,0,N}
=\prod_{i=1}^{N-1}(h;h)_{\lambda_i-\lambda_{i+1}},
\qquad \ell(\lambda)\le N.
\tag{4}
$$

For a polynomial $f(h)=\sum_j f_jh^j$, write $\|f\|_{h,1}=\sum_j|f_j|$. The argument below proves directly that (3) is a polynomial; no boundary value of the infinite product in (2) is needed at $|h|=1$.

## Laurent character contraction

Put $\varrho_i=(N+1)/2-i$ and $\delta(z)=\det(z_i^{\varrho_j})$. The centered affine denominator identity recorded in [squashed-contour.md, equations (39)–(40)](squashed-contour.md) is

$$
(h;h)_\infty^{N-1}\delta(z)
\prod_{i\ne j}(hz_i/z_j;h)_\infty
=\sum_{\substack{\pi\in S_N,\ k\in\mathbb Z^N\\ \sum_i k_i=0}}
\operatorname{sgn}(\pi)
h^{(\|\pi\varrho+Nk\|^2-\|\varrho\|^2)/(2N)}
z^{\pi\varrho+Nk}.
\tag{5}
$$

The primary denominator formula is [Rosengren–Schlosser, Corollary 6.2](https://arxiv.org/pdf/math/0505213#page=22). Half-integral centered exponents when $N$ is even cancel in the products used below.

Let $\lambda=(\lambda_1\ge\cdots\ge\lambda_N)$ be an integral signature with $\sum_i\lambda_i=0$, and let

$$
s_\lambda(z)=\frac{\det(z_i^{\lambda_j+\varrho_j})}{\delta(z)}
$$

be its Laurent Schur character. Applying (5) with $z$ replaced by $z^{-1}$ gives

$$
\boxed{
\mathcal T_{N,h}(s_\lambda)
=
\begin{cases}
\operatorname{sgn}(\pi)h^{E_\lambda},
&\lambda+\varrho=\pi\varrho+Nk,\quad \sum_i k_i=0,\\
0,&\text{otherwise},
\end{cases}
\qquad
E_\lambda=\frac{\|\lambda+\varrho\|^2-\|\varrho\|^2}{2N}.
}
\tag{6}
$$

The residues of the entries of $\varrho$ modulo $N$ are distinct, so the pair $(\pi,k)$ in (6), when it exists, is unique. The $N!$ alternant terms all give the same signed contribution and cancel the factor $1/N!$ in (2). The exponent is an integer: $\sum_i k_i^2$ is even because $\sum_i k_i=0$, and the common half-integer shift in $\varrho$ disappears against that same constraint. It is nonnegative because every $\varrho_i$ lies strictly between $-N/2$ and $N/2$, so adding a nonzero multiple of $N$ cannot decrease its squared absolute value.

Consequently, if a charge-zero symmetric Laurent polynomial has the finite character expansion $H=\sum_\lambda c_\lambda s_\lambda$, then

$$
\|\mathcal T_{N,h}(H)\|_{h,1}
\le\sum_\lambda|c_\lambda|.
\tag{7}
$$

Possible collisions between different exponents $E_\lambda$ only improve this inequality.

## Support and Haar norm

Take $H=p_\nu(z)p_\nu(z^{-1})$. Every Laurent character in its expansion has

$$
\sum_{\lambda_i>0}\lambda_i
=\sum_{\lambda_i<0}(-\lambda_i)
\le n.
\tag{8}
$$

Indeed, $p_\nu$ is a virtual polynomial character of degree $n$. Its product with its dual is a virtual character built from $V^{\otimes n}\otimes(V^*)^{\otimes n}$. Every weight of this mixed tensor space is a sum of $n$ positive and $n$ negative coordinate weights, and every occurring highest weight is itself such a weight. This proves (8) without estimating individual tensor multiplicities.

A charge-zero signature satisfying (8) is specified by its positive partition $\alpha$, its reversed negative partition $\beta$, and the intervening zeros, with $|\alpha|=|\beta|\le n$. Thus its support has at most

$$
K_n:=\sum_{m=0}^{n}p(m)^2
\tag{9}
$$

elements, independently of $N$. The length restriction $\ell(\alpha)+\ell(\beta)\le N$ can only reduce this count.

Laurent Schur characters are orthonormal for normalized Haar measure on $U(N)$. Therefore Parseval and ordinary Haar character orthogonality give

$$
\sum_\lambda|c_\lambda|^2
=\int_{U(N)}|p_\nu(U)|^4\,dU
=\int_{U(N)}|p_{\nu\sqcup\nu}(U)|^2\,dU
\le z_{\nu\sqcup\nu}.
\tag{10}
$$

For the last inequality, expand a power sum into Schur characters and sum the squared symmetric-group character values over partitions of length at most $N$; completing the sum gives $z_{\nu\sqcup\nu}$.

Combining (7), (9), and (10) proves the first bound in (1). Moreover,

$$
\frac{\sqrt{z_{\nu\sqcup\nu}}}{z_\nu}
=\prod_{j\ge1}\binom{2m_j(\nu)}{m_j(\nu)}^{1/2}
\le 2^{\ell(\nu)}.
\tag{11}
$$

For $n\ge1$, the elementary partition bound $p(m)\le2^{m-1}$ gives

$$
K_n\le1+\sum_{m=1}^{n}4^{m-1}
=\frac{4^n+2}{3}\le4^n.
\tag{12}
$$

Equations (11)–(12) yield $4^n z_\nu$. The empty partition gives equality $G_{N,\varnothing}=1$ separately. Rank zero is also harmless: its positive-degree power sums vanish.

The same argument for $|\nu|=|\tau|=n$, followed by Haar Cauchy–Schwarz, gives the bilinear extension

$$
\boxed{
\|\langle p_\nu,p_\tau\rangle_{h,0,N}\|_{h,1}
\le \sqrt{K_n}\,
\bigl(z_{\nu\sqcup\nu}z_{\tau\sqcup\tau}\bigr)^{1/4}.
}
\tag{13}
$$

The cancellation retained by this proof is the normalized affine character contraction (6). No absolute norm of the infinite density, separate Pieri history, or factorial endpoint estimate is used.
