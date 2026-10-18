# General character bound at positive mode parameters

The positive-mode estimate extends from hooks to every irreducible symmetric-group character. At any fixed strict parameter point with \(M_m=(1-q^m)(1-u^m)>0\) for every \(m\), there is a universal finite tail base \(B_0\) such that

$$
\|X_\mu\|_\rho
\le C K_\rho(q,u)(d+1)^3p(d)\dim\mu\,B_0^{d-\mu_1},
\qquad \mu\vdash d.
\tag{1}
$$

The parameters include all real \(q,u\in(-1,1)\) and the conjugate slice \(u=\overline q\). Here the norm extracts every \(\xi\) coefficient, while \(q,u\) remain evaluated at the fixed point. The proof retains a complete supersymmetric source, extracts the character through its Frobenius coordinates, and compares the resulting entropy factor with the exact dimension formula. It does not estimate isolated Macdonald eigenvectors.

Combining (1) with the growing-tail theorem removes its polynomial factor and gives a universal finite tail base for all partitions on these parameter slices. Only that last removal uses the raw Macdonald lemma underlying the growing-tail result. No independent \(q,u\) coefficient norm is proved. The new deductions await review.

## Complete multimode estimate

Use the notation and assumptions of [the positive-parameter hook bound](ward-positive-parameter-hook.md):

$$
C_M=\prod_{m\ge1}\max\{1,M_m^{-1}\},\qquad
J_\rho=(-\rho;|q|)_\infty(-\rho|u|;|u|)_\infty,
\qquad
K_\rho=\frac{C_MJ_\rho}{1-\rho}.
$$

For an arbitrary complex sequence \(A=(A_m)_{m\ge1}\), let

$$
\Psi_Ap_\nu=\left(\prod_{m\ge1}A_m^{k_m(\nu)}\right)p_\nu,
\qquad
\mathcal F(A)=\operatorname{Tr}(\Psi_A\mathsf R_\xi).
$$

The paired-mode proof in that note uses only \(M_m>0\) and \(|A_m|<1\). Consequently, whenever \(|A_m|\le a_m<1\) and the products converge,

$$
\boxed{
\|\mathcal F(A)\|_\rho
\le K_\rho\prod_{m\ge1}(1-a_m)^{-1}.
}
\tag{2}
$$

Indeed, the exact finite-rank representation has letter
\(1-M_m/(1-A_m)\) and vacuum \(\prod_m(1-A_m)^{-1}\). The estimate

$$
\frac{1}
{|1-A_m|\left(1-\max\{0,\operatorname{Re}(1-M_m/(1-A_m))\}\right)}
\le\frac{\max\{1,M_m^{-1}\}}{1-a_m}
$$

pairs this vacuum with the Gaussian Haar moment envelope. Summing the complete rank series and retaining \(R_\infty\) gives (2).

For two alphabets \(X=(x_1,\ldots,x_k)\), \(Y=(y_1,\ldots,y_k)\), specialize

$$
A_m=p_m(X)+(-1)^{m-1}p_m(Y).
$$

If \(\sum_i|x_i|+\sum_j|y_j|=s<1\), then \(|A_m|\le s^m\), and hence

$$
\boxed{\|\mathcal F(X\mid Y)\|_\rho\le K_\rho\mathcal Z(s).}
\tag{3}
$$

The Frobenius character formula gives the exact expansion

$$
\mathcal F(X\mid Y)=\sum_\lambda X_\lambda\,s_\lambda(X\mid Y),
\qquad
s_\lambda(X\mid Y)
=s_\lambda[p_m(X)+(-1)^{m-1}p_m(Y)].
\tag{4}
$$

Every homogeneous degree in (4) is a finite identity.

## Frobenius extraction

Let \(\mu\) have Durfee side \(k\) and decreasing Frobenius coordinates

$$
\mu=(a_1,\ldots,a_k\mid b_1,\ldots,b_k),
\qquad
d=\sum_i(a_i+b_i+1),
\qquad
b=d-\mu_1=d-a_1-1.
$$

Set \(C_{ij}=(x_i+y_j)^{-1}\). The exact extraction is

$$
\boxed{
X_\mu=
\left[\prod_{i=1}^kx_i^{a_i}y_i^{b_i}\right]
\det(C)\,\mathcal F(X\mid Y).
}
\tag{5}
$$

The bracket is a Laurent coefficient on any product of circles whose radii satisfy \(|x_i|\ne|y_j|\) for all \(i,j\). There is no prescribed ordering of these radii.

Here is an algebraic proof including that freedom. Define \(u_i(v)=(1-vx_i)^{-1}\) and \(t_j(w)=(1-wy_j)^{-1}\). The entrywise identity

$$
C+(v+w)u(v)t(w)^{\mathsf T}
=
\operatorname{diag}\!\left(\frac{1+wx_i}{1-vx_i}\right)
C
\operatorname{diag}\!\left(\frac{1+vy_j}{1-wy_j}\right)
$$

and the rank-one determinant lemma give

$$
1+(v+w)t(w)^{\mathsf T}C^{-1}u(v)=H(v)E(w),
$$

where

$$
H(v)=\frac{\prod_j(1+vy_j)}{\prod_i(1-vx_i)},
\qquad
E(w)=\frac{\prod_i(1+wx_i)}{\prod_j(1-wy_j)}.
$$

The hook generating identity
\((H(v)E(w)-1)/(v+w)=\sum_{a,b\ge0}s_{(a\mid b)}(X\mid Y)v^aw^b\)
therefore implies

$$
s_{(a\mid b)}(X\mid Y)
=(y_j^b)_j\,C^{-1}\,(x_i^a)_i.
\tag{6}
$$

For a partition \(\lambda=(\alpha_1,\ldots,\alpha_r\mid\beta_1,\ldots,\beta_r)\), let \(X_\alpha=(x_i^{\alpha_j})_{i,j}\) and \(Y_\beta=(y_j^{\beta_i})_{i,j}\). Giambelli and (6) yield

$$
\det(C)s_\lambda(X\mid Y)
=(-1)^r
\det\begin{pmatrix}C&X_\alpha\\Y_\beta&0\end{pmatrix}.
\tag{7}
$$

If \(r>k\), the Giambelli matrix \(Y_\beta C^{-1}X_\alpha\) has rank at most \(k\), so the Schur function vanishes. If \(r=k\), (7) is
\(\det(x_i^{\alpha_j})\det(y_j^{\beta_i})\); the monomial in (5) has coefficient one exactly when \(\lambda=\mu\).

If \(r<k\), expanding the bordered determinant selects \(r\) variables from each alphabet for the monomial blocks, leaving a Cauchy determinant on the unused variables. In every term of that remaining determinant, each unused variable occurs in exactly one factor \((x_i+y_j)^{-1}\). In either Laurent expansion of this factor, one of its two variables has a negative exponent. Neither selected monomial block can offset it. Hence there is no coefficient with all \(x,y\) exponents nonnegative. This argument works in every strict radius chamber, proving (5) with no contour-order restriction. Identities first proved with distinct alphabet entries extend across equal entries by polynomial continuation.

## Radius choice

Choose

$$
w_i=a_i+k,\qquad v_j=b_j+k+\frac12,\qquad
D=\sum_iw_i+\sum_jv_j=d+2k^2-\frac{k}{2}.
$$

For \(0<s<1\), take the product contour

$$
|x_i|=\frac{s w_i}{D},\qquad
|y_j|=\frac{s v_j}{D}.
\tag{8}
$$

The radii sum to \(s\), and their cross differences have modulus at least \(s/(2D)\), since \(a_i-b_j-\tfrac12\) is a nonzero half-integer. Thus

$$
|\det C|\le k!\left(\frac{2D}{s}\right)^k.
$$

Applying (3) and Cauchy extraction to (5) gives

$$
\boxed{
\|X_\mu\|_\rho
\le K_\rho s^{-d}\mathcal Z(s)\,
\frac{k!\,2^kD^d}
{\prod_i(a_i+k)^{a_i}\prod_j(b_j+k+\tfrac12)^{b_j}}.
}
\tag{9}
$$

Zero exponents contribute one. No individual character value or Macdonald projection has entered this estimate.

## Dimension comparison

There is a numerical constant \(C_0\) such that

$$
\frac{k!\,2^kD^d}
{\prod_i(a_i+k)^{a_i}\prod_j(b_j+k+\tfrac12)^{b_j}}
\le C_0(d+1)^{3/2}\dim\mu\,e^{C_0b}.
\tag{10}
$$

We prove this with constants left unoptimized. The Frobenius dimension formula is

$$
\dim\mu
=\frac{d!}{\prod_i a_i!\,b_i!}
\frac{\Delta(a)\Delta(b)}
{\prod_{i,j}(a_i+b_j+1)},
\qquad
\Delta(a)=\prod_{i<j}(a_i-a_j),
\tag{11}
$$

and all factors are positive. Write

$$
\mathfrak H=\frac{\prod_{i,j}(a_i+b_j+1)}
{\Delta(a)\Delta(b)}.
$$

First,

$$
\mathfrak H\le C(d+1)e^{Cb}.
\tag{12}
$$

For completeness, distinct nonnegative integer coordinates satisfy
\(\Delta(a),\Delta(b)\ge V_k:=\prod_{j=1}^{k-1}j!\), and

$$
V_k\ge k^{k(k-1)/2}e^{-2k^2}.
$$

This last coarse inequality follows by summing the elementary factorial estimate \(j!\ge(j/e)^j\). The arithmetic mean of the \(k^2\) numerator factors in \(\mathfrak H\) is \(d/k\). Hence

$$
\mathfrak H
\le e^{4k^2}(d/k^2)^{k^2}k^k
\le e^{6d}.
\tag{13}
$$

Here \(k^2\le d\), \(x\log(d/x)\le d/e\), and \(k\log k\le k^2\).
If \(a_1\le2(b+1)\), then \(d\le3(b+1)\), and (13) proves (12), with small cases included in the constant.

If \(a_1>2(b+1)\), separate the first numerator row and its Vandermonde factors. Since \(\sum_{i\ge2}a_i+\sum_jb_j=b-k+1\),

$$
\frac{\prod_j(a_1+b_j+1)}
{\prod_{i\ge2}(a_1-a_i)}
\le e^2d.
$$

For \(k=1\), this is the entire expression. For \(k\ge2\), the remaining \(k(k-1)\) numerator factors have arithmetic mean at most \(b/(k-1)\). Their Vandermonde denominator is at least
\((k-1)^{(k-1)^2}e^{-4k^2}\).
Putting \(n=k-1\) bounds their ratio by

$$
e^{4k^2}(b/n^2)^{n(n+1)}n^n\le e^{10b},
$$

using \(b\ge k(k-1)=n(n+1)\), \(k^2\le2b\), and
\(n^2\log(b/n^2)\le b/e\). This proves (12) in the second case as well.

The elementary Stirling bounds now give

$$
\begin{aligned}
\frac{d^d}{\prod_i a_i^{a_i}b_i^{b_i}}\frac1{\dim\mu}
&=
\frac{d^d}{d!}
\prod_i\frac{a_i!b_i!}{a_i^{a_i}b_i^{b_i}}\,
\mathfrak H\\
&\le
e^{3k}
\left[\prod_i(a_i+1)(b_i+1)\right]^{1/2}\mathfrak H\\
&\le C(d+1)^{3/2}e^{Cb}.
\end{aligned}
\tag{14}
$$

In the last step, the first arm contributes at most \(\sqrt{d+1}\), while \(n+1\le2^n\) bounds all remaining factors by \(2^{b/2}\). We use \(0^0=1\).

Finally, \(k(k-1)\le b\) implies \(k^2\le2b+1\). Thus
\((D/d)^d\le e^{2k^2}\) and \(k!2^k\le e^{C(b+1)}\).
The denominators in (9) are at least \(\prod_i a_i^{a_i}b_i^{b_i}\). Combining these observations with (14) proves (10).

## Character estimate

Set \(s=e^{-\sqrt{A_0/d}}\), \(A_0=\pi^2/6\). As in the hook argument,

$$
s^{-d}\mathcal Z(s)\le C(d+1)p(d).
$$

Equations (9)–(10) give (1), after increasing the numerical constant and choosing \(B_0=e^{C_0}\). The exponent three is a convenient rounding of the polynomial loss \(5/2\).

There is consequently a universal finite \(B\), independent of \(\rho,q,u\) within the positive-mode family, such that

$$
\boxed{
\|X_\mu\|_\rho
\le A(\rho;q,u)\,p(d)\dim\mu\,B^{d-\mu_1}
\qquad(\mu\vdash d).
}
\tag{15}
$$

To remove the polynomial in (1), fix \(0<\alpha<1/2\). For \(b\le d^\alpha\), [the generic growing-tail theorem](ward-generic-growing-tail.md) gives the stronger estimate with tail base one; evaluation at \(q,u\) is bounded by its joint parameter norm on any slightly larger strict radii. For \(b>d^\alpha\), choose any fixed \(B>B_0\) and use

$$
\sup_{d\ge1}(d+1)^3(B_0/B)^{d^\alpha}<\infty.
$$

This proves (15). Its small-tail input depends on [the raw Macdonald multiplication estimate](ward-macdonald-skew.md#endpoint-restriction), through the growing-tail argument. The unconditional polynomial estimate (1), the complete multimode estimate, and the Frobenius extraction do not use that input.

Equation (15) treats every partition, including arbitrary simultaneous row and column tails. Its parameter domain remains the positive-mode family. It does not establish a joint Wiener estimate in independent complex \(q,u\), and the conjugate slice is not being polarized to such a bidisk.
