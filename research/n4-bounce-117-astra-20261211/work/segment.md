# A two-segment derivative test at a single physical separation

## Result

There is a real Euclidean derivative criterion which allows **exponential** growth with derivative order, even after removing the usual factorial and dimension factors. Only a finite number of derivatives at one separation are tested. The permissible exponential rate is optimal for a choice of two relative heat increments. The proof keeps a particular phase between the mixed derivatives. We also give a stronger sufficient condition using just a bound on the negative parts of a real array. These criteria need the time-axis hypotheses of [#117](../input/problem.md) alone.

Suppress $N$, write $g(z)=z^{-6}H(z)$, $A=1+\log(2+M_N(49/50))$, and set
$$
 F(a,b)=(a+b)^{-6}g\left(\frac a{a+b}\right),\qquad a,b>0 .
$$
This is the physical correlator with positive Euclidean time segments $a,b$ around the thermal circle, by scaling. Differentiate **after** the flat limit. Define
$$
 x=\frac1{1+\sqrt5},\qquad
 \phi=\frac12\arctan(1/2),\qquad
 \rho=\cos\phi=\sqrt{\frac{1+2/\sqrt5}{2}},\qquad
 d_n=\frac{(6)_n}{n!}=\binom{n+5}5.
$$
At $a=x$, $b=1-x$, form the real array
$$
 p_{n,k}=\left.
 \frac{(-1)^n\binom nk}{(6)_n}\,a^k b^{n-k}
                    \partial_a^k\partial_b^{n-k}F(a,b)\right|_{x,1-x},
 \qquad 0\le k\le n,
$$
and one scalar per order
$$
 B_n=\sum_{k=0}^n e^{i(n-2k)\phi}p_{n,k}.
$$
Then for absolute $C_0,C$ and every integer $L\ge C_0 A$,
$$
 \boxed{\displaystyle
 |H^\gamma(z_b)|\le C\left(1+\sum_{n=0}^L d_n\rho^n|B_n|\right).}
 \tag{1}
$$
For instance a sufficient estimate through $L=\lceil C_0 A\rceil$ is
$$
 A\le C c_N^p,\qquad
 |B_n|\le C c_N^p(1+n)^p\,\rho^{-n}.
 \tag{2}
$$
A strict improvement in the exponential base in (2) eliminates the upper bound needed on $A$ if the derivative control is available to the stated depth or to all orders. Note $\rho^{-1}>1$. The derivative sequence is measured on the **real physical axis**. Neither a cut-plane analytic density nor prior convergence of a continued series of these derivatives is required.

The array has the exact consistency laws
$$
 \sum_{k=0}^n p_{n,k}=g(x),\qquad
 p_{n,k}=\frac{k+1}{n+1}p_{n+1,k+1}
           +\frac{n+1-k}{n+1}p_{n+1,k}.
 \tag{3}
$$
These follow by uniform scaling in both segments and by applying Euler's homogeneity identity to each derivative. The law is the marginalization rule for symmetric binary counts, but the entries can be signed. Thus
$$
 |B_n|\le\sum_k|p_{n,k}|=g(x)+2\sum_k(-p_{n,k})_+ .
 \tag{4}
$$
In particular a polynomial bound on $g(x)$ and the allowance of (2) for the negative mass suffice. If the array is nonnegative at order $L$, then it is so at every lower order and (1) gives $|H^\gamma(z_b)|\le C(1+g(x))$ independently of $L$. Such positivity is **not** assumed or proved for the interacting theory.

## The geometry and why finite derivatives suffice

Put
$$
 C_x=x e^{-i\phi}+(1-x)e^{i\phi},\qquad
 m=2x(1-x)\sin\phi,\qquad
 z(w)=\frac{x(1-e^{-i\phi}w)}{1-C_x w}
     =x+\frac{imw}{1-C_x w}.
$$
The segment substitution is $a=x(1-e^{-i\phi}w)$, $b=(1-x)(1-e^{i\phi}w)$. At $w=\rho$ both relative heat widths are strictly in the right half-plane. Moreover
$$
 \frac{z(\rho)}{1-z(\rho)}
   =\frac{x}{1-x}\exp(i(\pi-2\phi))=\frac{-2+i}{5}
   =\frac{z_b}{1-z_b}.
$$
For real $0\le w\le\rho$ the ratio has constant modulus $1/\sqrt5$ and argument increasing from zero to $\pi-2\phi$. The image $z$ stays in the upper half-plane after leaving the positive axis and $|z|\le1/(\sqrt5-1)<49/50$. There is no zero. Starting from $r_b$ move to $x$ on the positive axis first. The new path has exactly the same lift as the original upper arc. Its closed segment in $w$ has a fixed open neighborhood where
$$
 f(w)=(1-C_x w)^{-6}g(z(w)),\qquad |f(w)|\le C e^A
 \tag{5}
$$
by real-radius partial summation. This argument continues the **flat** function. It does not continue an unnormalized Gibbs trace in complex temperature and then take its quotient limit.

By the real derivatives and the holomorphic germ at zero, the Taylor polynomial is $Q_L(w)=\sum_{n\le L}d_n B_n w^n$. Its norm on $|w|\le\rho$ is bounded by $P=1+\sum_{n\le L}d_n\rho^n|B_n|$. On a sufficiently small fixed subdisk about zero, (5) gives $|f-Q_L|\le C e^A e^{-cL}$. These two estimates are enough. In fact the disk $|w|\le\rho$ can extend outside the domain justified for $f$ in (5).

Here is the precise propagation. Divide both functions by $P$. Take a sufficiently small closed disk internally tangent to $|w|=\rho$ at $\rho$ with center on the positive axis, lying with a fixed collar in the neighborhood of (5). A finite chain of interior disks from zero to its center propagates the exponential smallness of the difference to a smaller concentric disk, with exponent $-c'L$ for $L\ge C_0 A$, by the two-constants theorem. In the tangent disk let $M=\max(1,\sup |f/P|)$. The difference has modulus at most $2M$ there. On the concentric disk of relative radius $1-h$, the maximum modulus of $f/P$ is at most $1+2M e^{-c'' L h}$ by harmonic measure of the smaller disk. By three circles applied to $f/P$ with the outer collar, $M$ is bounded by the maximum of one and that inner bound times $e^{C A h}$. Choose $h=1/(2A)$ and increase $C_0$ to absorb the term proportional to $M$. This is the smooth-boundary case of [the corner argument](corner.md). It gives $|f(\rho)|\le CP$ and (1) follows since $z_b$ and $1-C_x\rho$ are fixed nonzero constants.

The rate in this construction is optimal for a relative-increment polydisk. For any real $0<y<1$ and any complex total width $\beta'$ achieving the ratio $z_b$, put
$$
 r=\max\left\{\left|1-\beta' z_b/y\right|,
              \left|1-\beta'(1-z_b)/(1-y)\right|\right\}.
$$
For $r<1$, the arguments of the two relative widths have magnitude at most $\arcsin r$. Their difference has magnitude $\pi-2\phi$. Thus $r\ge\cos\phi=\rho$. Equality is attained by the choice above. Equality requires both tangent points, of the same modulus, forcing $y=x$. This is only an optimization of this geometry.

## A single real spectral integral at each order

Write $g(z)=\int_{\mathbb R}e^{-z\omega}d\mu(\omega)$ on the physical strip, including both frequency signs and any atom at zero. The generalized Laguerre generating function
$$
 (1-t)^{-6}\exp[-X t/(1-t)]=\sum_{n\ge0}L_n^{(5)}(X)t^n
$$
gives
$$
 \boxed{\displaystyle
 B_n=\frac{C_x^n}{d_n}
         \int e^{-x\omega} L_n^{(5)}(im\omega/C_x)\,d\mu(\omega).}
 \tag{6}
$$
The interchange of a finite Taylor coefficient with $\mu$ follows from an open margin of heat damping at $x$. Formula (6) avoids temperature derivatives of finite-volume normalized traces. In particular by [the superprimary result](superprimary.md) the same $B_n$ is obtained at fixed $n,N$ by replacing $\mu$ by $\pi_s^W$ and taking $s\downarrow0$, under the extra hypotheses of that result. The polynomial factor is covered by the two nearby tilts.

There is a strict fixed-rank obstruction to dropping the phase in (6). Let $U_n$ be its integral with the full absolute integrand including the scalar factor. Set
$$
 R^{-1}=\sqrt{\cos^2\phi+x^2\sin^2\phi}+(1-x)\sin\phi.
$$
For the stated $x$ and $\phi$, $R<\rho$. Indeed $R^{-1}\ge \cos\phi+(1-x)\sin\phi>1/\cos\phi$ since $1-x>\tan\phi$. At every fixed finite rank,
$$
 \boxed{\displaystyle \lim_{n\to\infty} U_n^{1/n}=R^{-1}.}
 \tag{7}
$$
This fixed value is strictly larger than the sufficient rate in (2).

For the proof, $R$ is the largest centered $w$-disk radius staying in $0<\Re z(w)<1$. On $|w|=r$ the minimum of $|1-C_x w|^2\Re z(w)/x$ equals
$$
 1-r|e^{-i\phi}+C_x|+r^2\Re(e^{-i\phi}\overline{C_x}).
$$
Its first zero occurs at $R$. The opposite endpoint $\Re z=1$ has the same formula with $x$ replaced by $1-x$. Its radius is strictly larger since the displayed expression for $R^{-1}$ is decreasing in $x$ and $x<1/2$. The unique point of contact $w_0$ at $R$ satisfies $z(w_0)=i\tau_0$ for some real $\tau_0$. For every $r<R$ the Cauchy coefficient integral and positivity of $\mu$ bound $U_n\le C_{N,r}r^{-n}$.

For the matching lower bound multiply the integrand of (6) by $e^{i\tau_0\omega}$ before integrating. Its complex integral is bounded in modulus by $U_n$ and equals $d_n^{-1}$ times the $n$-th coefficient of
$$
 (1-C_x w)^{-6}g(z(w)-i\tau_0).
$$
On $|w|<R$, subtraction of
$$
 (x-i\tau_0)^{-6}(1-w/w_0)^{-6}
$$
leaves a function bounded by $C_N|1-w/w_0|^{-5}$. Near contact use the vacuum singularity with the unitary gap $E\ge1$ for the rest, by the stated OPE and partial summation. Away from contact the shifted argument is in a compact physical set. The subtraction is exact on the leading pole by the linear numerator in $z(w)-i\tau_0$. Taking the coefficient on radius $R n/(n+1)$ bounds the remainder by $O_N(R^{-n}(1+n)^4)$ before division by $d_n$. Therefore
$$
 U_n\ge R^{-n}\left(|x-i\tau_0|^{-6}-O_N((1+n)^{-1})\right).
$$
This proves (7). Nothing in this argument controls the rank at which this asymptotic sets in.

## Free calibration and the remaining issue

For the free normalized cubic $F(a,b)$ is the cube of
$$
 \sum_{\ell\ge0}\left[
 ((\ell+1)a+\ell b)^{-2}
 +(\ell a+(\ell+1)b)^{-2}
 \right].
$$
Each summand is completely monotone in the two positive variables, and so is the cube by termwise differentiation on compact positive sets and Leibniz's rule. Thus all $p_{n,k}$ are nonnegative. This directly verifies $\sum d_n\rho^n|B_n|\le g(x)(1-\rho)^{-6}$ at zero coupling, even though the absolute spectral cost still has (7). In particular there is no general issue with the allowance of (2) being smaller than that cost.

At nonzero coupling (3) is an identity, not a positivity theorem. The derivative of the denominator of the thermal expectation contributes to every higher derivative. Bounds on bare moments before this division would not imply (2). The open issue is to obtain the smaller exponential rate through a rank-dependent but finite depth on the normalized thermal data.
