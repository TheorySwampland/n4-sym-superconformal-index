# Cumulative stable defect

Date: 2026-10-25. Batch 40. Dividing the $U(N)$ index by its coefficientwise stable index changes the cumulative logarithmic norm by at most $O(N)$ on every bounded charge downset. The resulting ratio is the same for $U(N)$ and $SU(N)$. Its first nonconstant physical degree is exactly $2N+2$, with an explicit complete symmetric polynomial as its first layer. Consequently the finite cone operator of the [companion construction](cumulative-operator-40.md) has a logarithm and exponential of depth only $O(N)$ after this normalization. An exact signed character-tail formula supplies that operator without an infinite coefficient tail. No estimate of its $N^2$ singular-value rate is obtained here.

The [entry](../ENTRY.md) was reread in full after recovery. The [question](../input/81-n4-sym-index-dressed-entropy.md), [character expansion](coefficient.md#character-expansion-and-stable-range), and [cumulative normalization](cumulative-coefficient-normalization-39.md) fix the definitions and the relation to the original local window. The result below uses the full physical grading; it is distinct from the fixed-nome Taylor defect in [the earlier scalar-disk calculation](global-physical-rank-defect-34.md).

## Stable factor

Use the cone and grading

$$
C=\{b:b_i\ge0,\ b_i+b_4\ge0\ (i=1,2,3)\},
\qquad h(b)=2\sum_i b_i+3b_4,
$$

with $p=z_4$, $q=z_1z_2z_3/z_4$, and $x_i=z_i$. All five physical fugacities have positive grading. Write $f_m=f(x_1^m,x_2^m,x_3^m,p^m)$ and

$$
F_\infty^U
=\prod_{m\ge1}(1-f_m)^{-1}
=\prod_{m\ge1}
\frac{(1-p^m)(1-q^m)}{(1-x_1^m)(1-x_2^m)(1-x_3^m)}.
\tag{1}
$$

This is the coefficientwise stable formal series, whether or not a particular analytic rank limit has been proved. Both $F_\infty^U$ and its inverse are cone-supported series with constant coefficient one. At physical radius $z^b=e^{-\tau h(b)}$, an absolute coefficient majorant for either is

$$
G(\tau)=\prod_{m\ge1}
(1-e^{-2\tau m})^{-3}(1-e^{-3\tau m})^{-2}.
\tag{2}
$$

Replacing numerator factors by their absolute series and using $1+r\le(1-r)^{-1}$ proves (2). Also

$$
\begin{aligned}
\log G(\tau)
&=\sum_{k\ge1}\frac1k
\left[\frac3{e^{2\tau k}-1}+\frac2{e^{3\tau k}-1}\right]\\
&\le\frac{13\pi^2}{36\tau}.
\end{aligned}
\tag{3}
$$

Removing the radius through degree $H>0$ and choosing $\tau=\pi\sqrt{13}/(6\sqrt H)$ gives

$$
\boxed{
\sum_{h(b)\le H}\left|[z^b](F_\infty^U)^{\pm1}\right|
\le \exp\!\left(\frac\pi3\sqrt{13H}\right).
}
\tag{4}
$$

For $H=0$ the left side is one. The bound is uniform in $N$, since the stable factor has no rank parameter.

Define the exact rank ratio

$$
R_N=\frac{\mathcal I_N^U}{F_\infty^U}
=\frac{\mathcal I_N^{SU}}{F_\infty^{SU}},
\qquad F_\infty^{SU}=\operatorname{PE}[-f]F_\infty^U.
\tag{5}
$$

The second equality follows from the same abelian factor in the finite and stable indices. For the cumulative norm $\mathscr A_N$ of the [preceding batch](cumulative-coefficient-normalization-39.md#charge-order), convolution within the downset of $N^2\alpha$ and (4) imply

$$
\boxed{
\left|\log\mathscr A_N(\mathcal I_N^U;\alpha)
-\log\mathscr A_N(R_N;\alpha)\right|
\le\frac{\pi N}{3}\sqrt{13h(\alpha)}.
}
\tag{6}
$$

The abelian comparison already proved in that note then gives

$$
\left|\log\mathscr A_N(\mathcal I_N^{SU};\alpha)
-\log\mathscr A_N(R_N;\alpha)\right|
=O_\alpha(N^{4/3}).
\tag{7}
$$

Thus the original cumulative entropy can be assigned entirely to the finite-rank ratio. This conclusion concerns cumulative absolute coefficients after the exact gauge projection, and does not assume coefficient positivity or a canonical saddle.

## First physical layer

The character expansion is

$$
\mathcal I_N^U
=\sum_\lambda\frac{f_\lambda}{z_\lambda}
\sum_{\substack{\mu\vdash|\lambda|\\\ell(\mu)\le N}}
\chi^\mu(\lambda)^2,
\qquad
f_\lambda=\prod_{m\ge1}f_m^{m_m(\lambda)}.
\tag{8}
$$

Each $f_m$ has minimum physical grading $2m$, with initial part $x_1^m+x_2^m+x_3^m$. Therefore the stable and finite character sums agree through grading $2N+1$. At grading $2N+2$, the only omitted partition is $\mu=(1^{N+1})$ at $|\lambda|=N+1$. Its character is the sign character, whose square is one. The first homogeneous layer is consequently

$$
\begin{aligned}
[\mathcal I_N^U-F_\infty^U]_{h=2N+2}
&=-\sum_{\lambda\vdash N+1}\frac1{z_\lambda}
\prod_{m\ge1}(x_1^m+x_2^m+x_3^m)^{m_m(\lambda)}\\
&=-h_{N+1}(x_1,x_2,x_3),
\end{aligned}
\tag{9}
$$

by the complete symmetric-function generating formula. Since the inverse stable factor has constant coefficient one and no negative physical grading, the normalized ratio has the same first layer:

$$
\boxed{
R_N=1-h_{N+1}(x_1,x_2,x_3)
+O_h(2N+3).
}
\tag{10}
$$

Here $O_h(d)$ means support at physical grading at least $d$, and

$$
h_{N+1}(x_1,x_2,x_3)
=\sum_{a_1+a_2+a_3=N+1}x_1^{a_1}x_2^{a_2}x_3^{a_3}.
$$

The first defect has $\binom{N+3}{2}$ coefficients, each equal to $-1$. It is a genuine finite-rank correction but carries zero $N^2$ entropy. The formula alone does not constrain the coefficients at grading proportional to $N^2$.

## Finite rank-defect operator

Use $D_A$, $\mathcal H_A$, $T_A$, and the finite source operators $\mathsf f_m$ from [the cone construction](cumulative-operator-40.md). Every point in $D_A$ has physical grading at most $H=6A$. Define

$$
V_{N,A}=T_A(R_N),\qquad B_{N,A}=V_{N,A}-I,
\qquad L_{N,A}=\left\lfloor\frac{6A}{2N+2}\right\rfloor.
\tag{11}
$$

Multiplication adds the physical grading, so (10) immediately gives

$$
\boxed{B_{N,A}^{L_{N,A}+1}=0.}
\tag{12}
$$

The logarithm and its inverse exponential are exact finite polynomials:

$$
\begin{aligned}
\Lambda_{N,A}
&=\log V_{N,A}
=\sum_{k=1}^{L_{N,A}}\frac{(-1)^{k+1}}kB_{N,A}^{k},\\
V_{N,A}
&=\exp\Lambda_{N,A}
=\sum_{k=0}^{L_{N,A}}\frac1{k!}\Lambda_{N,A}^{k}.
\end{aligned}
\tag{13}
$$

The empty logarithm is zero when $L_{N,A}=0$. At $A=\lfloor aN^2\rfloor$, this depth is $3aN+O_a(1)$, rather than the $3A=O(N^2)$ exponential depth before stable normalization.

There is also an exact finite signed character-tail representation. Set

$$
\begin{aligned}
P_A&=\prod_{m=1}^{3A}(I-\mathsf f_m),\\
E_{N,A}
&=\sum_{\substack{\lambda\\N+1\le|\lambda|\le3A}}
\frac{\prod_m\mathsf f_m^{m_m(\lambda)}}{z_\lambda}
\sum_{\substack{\mu\vdash|\lambda|\\\ell(\mu)>N}}
\chi^\mu(\lambda)^2.
\end{aligned}
\tag{14}
$$

All sums and products are finite; terms of grading larger than $6A$ vanish automatically. Character orthogonality gives

$$
\boxed{
V_{N,A}=I-P_AE_{N,A}
=P_A\int_{U(N)}dU\,
\exp\!\left[
\sum_{m=1}^{3A}\frac{\mathsf f_m}{m}|\operatorname{Tr}U^m|^2
\right].
}
\tag{15}
$$

The gauge exponential in (15) is again a finite polynomial in shifts. The displayed character-tail coefficients are nonnegative as functions of the abstract modes $f_m$, but the physical $\mathsf f_m$ contain the original signs. Taking their absolute values would change the quantity whose asymptotic is sought.

## Cumulative singular value

The contraction property of each cone shift and (4) imply

$$
\|T_A((F_\infty^U)^{\pm1})\|_{\rm op}
\le\exp\!\left(\frac\pi3\sqrt{78A}\right).
\tag{16}
$$

Hence the logarithmic singular-value norms of $T_A(\mathcal I_N^U)$ and $V_{N,A}$ differ by at most the exponent in (16). The abelian conditioning bound and the exact column/operator comparison in the companion note give, for $A_N=\lfloor aN^2\rfloor$,

$$
\boxed{
\frac1{N^2}\log\left(1+\sum_{b\in D_{A_N}}|c_N^{SU}(b)|\right)
=\frac1{N^2}\log\|V_{N,A_N}\|_{\rm op}
+O_a(N^{-2/3}).
}
\tag{17}
$$

The statement applies to lower and upper limits separately. No existence of an entropy limit is assumed.

The reduction (17) moves the remaining cumulative problem into an explicit matrix with polynomial dimension $O(N^8)$, unit eigenvalues, and nilpotent depth $O(N)$. Neither unit eigenvalues nor the reduced depth bounds its largest singular value. In particular, a coefficient at grading of order $N^2$ can already occur in the first power $B_{N,A}$; (12) does not make it small. The only lower bound from these algebraic facts is the vacuum bound $\|V_{N,A}\|\ge1$.

An estimate of (15), or an equivalent control of the physical signed character tail in (14), remains necessary. The stable factor and the $U(1)$ correction cannot be the source of positive cumulative entropy, but their removal has not yet supplied that estimate. The five-cap argument can transfer a sharp cumulative result near equal charges to the original local window once the required strict cap gaps are also controlled. This batch establishes the finite signed target and its shorter rank-defect expansion; it establishes no new equal-charge asymptotic or strict comparison with the gravitational entropy.
