# Diagonal finite Macdonald boundary commutator

Date: 2026-10-22. The complete commutator of multiplication by $p_1$ and its finite Macdonald adjoint is diagonal in the Macdonald basis. Its nonzero entries have a joint coefficient-norm bound independent of rank and partition, with leading quantum-dilogarithm constant $\pi^2/2$ as the native first parameter approaches one. The cancellation uses the whole commutator and then telescopes consecutive equal row lengths. A complete boundary-determinant packet has the stronger joint thermal bound (20), uniform in the number of shifts as well as rank. These estimates do not select individual Pieri edges.

This controls a diagonal multiplier in the finite Macdonald basis. It does not control that basis change in a positive coefficient norm, or the complete physical thermal source. The derivation awaits independent review.

## Finite adjoint and boundary

Use the normalized finite Macdonald pairing with parameters $(h,u)$ from [the finite thermal pairing](ward-hall-thermal-source.md). Write

$$
g_{N,\lambda}
=\langle P_\lambda,P_\lambda\rangle_{N;h,u}
=\frac{D_{N,\lambda}}{b_\lambda},
\qquad
D_{N,\lambda}
=\prod_{i=1}^N
\frac{(u^{N-i+1};h)_{\lambda_i}}
{(hu^{N-i};h)_{\lambda_i}}.
\tag{1}
$$

All partitions are padded with zero parts. The pairing is positive at real $0<h,u<1$. Elsewhere the following adjoints mean its bilinear rational continuation, without conjugating the parameters.

On symmetric polynomials in $N$ variables let

$$
M=M_{p_1},\qquad A=M^{\dagger_N},\qquad
S=M_{e_N},\qquad E=M_{e_{N-1}}.
\tag{2}
$$

For $N=1$, use $e_0=1$. Multiplication by the determinant is an isometry: the Laurent weight depends only on ratios, and

$$
S P_\lambda=P_{\lambda+(1^N)},\qquad
g_{N,\lambda+(1^N)}=g_{N,\lambda}.
$$

Let $P_0=I-SS^{\dagger_N}$. It is the diagonal projection onto partitions with $\lambda_N=0$. The Laurent identity $p_{-1}=e_{N-1}/e_N$, followed by projection to polynomials, gives

$$
A=S^{\dagger_N}E,
\qquad
E^{\dagger_N}=S^{\dagger_N}M.
\tag{3}
$$

Since $S$ commutes with $M$ and $S^{\dagger_N}S=I$,

$$
[S^{\dagger_N},M]=S^{\dagger_N}MP_0.
$$

Therefore the full commutator is

$$
\boxed{
C_N:=[A,M]
=E^{\dagger_N}P_0E
=(P_0E)^{\dagger_N}(P_0E).
}
\tag{4}
$$

This identity retains the finite boundary. In particular, it is a positive operator in the native Hilbert space at positive real parameters.

## Exact diagonal entry

If $\lambda_N>0$, then $P_\lambda$ is divisible by $e_N$, so $P_0EP_\lambda=0$. If $\lambda_N=0$, specializing the last variable to zero identifies the $P_0$ subspace with symmetric polynomials in $N-1$ variables. Under this specialization, $e_{N-1}$ is their determinant. Macdonald stability and determinant translation consequently give

$$
P_0EP_\lambda=P_{\lambda+(1^{N-1})}
\qquad(\lambda_N=0).
\tag{5}
$$

Thus (4) is diagonal:

$$
\boxed{
C_NP_\lambda=c_{N,\lambda}P_\lambda,
\qquad
c_{N,\lambda}=
\begin{cases}
\displaystyle\frac{g_{N,\lambda+(1^{N-1})}}{g_{N,\lambda}},&\lambda_N=0,\\[2mm]
0,&\lambda_N>0.
\end{cases}
}
\tag{6}
$$

For $N=1$, the nonzero value is one at the empty partition. For $N\ge2$ and $\lambda_N=0$, set

$$
F(a,d)=
\frac{(1-h^au^{d-1})(1-h^{a-1}u^{d+1})}
{(1-h^au^d)(1-h^{a-1}u^d)}.
\tag{7}
$$

Cancelling the hook factors in (1) gives

$$
\boxed{
c_{N,\lambda}
=\prod_{d=1}^{N-1}F(\lambda_{N-d}+1,d).
}
\tag{8}
$$

One way to see this cancellation explicitly is to write the finite norm as a product over row differences. Up to its vacuum normalization, its factor for row separation $d$ and difference $m$ is

$$
G(m,d)=
\frac{(h^{m+1}u^d;h)_\infty(h^mu^d;h)_\infty}
{(h^{m+1}u^{d-1};h)_\infty(h^mu^{d+1};h)_\infty},
\qquad
g_{N,\lambda}
=\prod_{i<j}\frac{G(\lambda_i-\lambda_j,j-i)}{G(0,j-i)}.
\tag{9}
$$

Equation (9) follows by cancelling rowwise factors in $D_{N,\lambda}/b_\lambda$. Raising the first $N-1$ rows changes only their differences from the last row, and $G(m+1,d)/G(m,d)=F(m+1,d)$, proving (8).

For example, at the vacuum the product telescopes to

$$
c_{N,\varnothing}
=\frac{1-h}{1-u}\frac{1-u^N}{1-hu^{N-1}}.
\tag{10}
$$

At $u=0$, (8) reduces to $c_{N,\lambda}=1-h^{\lambda_{N-1}+1}$ for $N\ge2$, recovering the earlier native boundary commutator.

## A rank-independent coefficient bound

Let $0<H,U<1$, and use the joint Taylor coefficient norm at these radii. Define

$$
\mathcal J(H,U)
=\frac{(-H;H)_\infty(-U^2;H)_\infty}
{(HU;H)_\infty(U;H)_\infty}.
\tag{11}
$$

Then

$$
\boxed{
\sup_{N\ge1}\sup_\lambda
\|c_{N,\lambda}\|_{H,U}
\le\mathcal J(H,U).
}
\tag{12}
$$

For the proof, the integers $a_d=\lambda_{N-d}+1$ in (8) are nondecreasing. On one maximal interval $l\le d\le r$ with constant value $a$, the complete product is

$$
\prod_{d=l}^rF(a,d)
=\frac{1-h^au^{l-1}}{1-h^au^r}
 \frac{1-h^{a-1}u^{r+1}}{1-h^{a-1}u^l}.
\tag{13}
$$

Only after this cancellation take the coefficient norm. Since $l\ge1$ and $r+1\ge2$, the result is at most

$$
\frac{(1+H^a)(1+H^{a-1}U^2)}
{(1-H^aU)(1-H^{a-1}U)}.
\tag{14}
$$

Every positive integer $a$ labels at most one block. Each bound in (14) is at least one, so extending the product to all $a\ge1$ gives exactly (11). The empty product for $N=1$ is also covered. All denominator factors have positive total parameter degree, so these Taylor coefficient norms are well defined.

Put $\beta=-\log H$. Monotone integral comparison gives the explicit bound

$$
\boxed{
\log\mathcal J(H,U)
\le\frac{\pi^2}{2\beta}+\log\frac2{1-U}.
}
\tag{15}
$$

Indeed, the two numerator logarithms contribute at most $\pi^2/(12\beta)$ and $\log2+\pi^2/(12\beta)$, while the reciprocal denominator logarithms contribute at most $\pi^2/(6\beta)$ and $-\log(1-U)+\pi^2/(6\beta)$. This estimate is uniform in $U<1$.

At the native radii of [the positive-pressure criterion](corner-positive-pressure-criterion.md),

$$
H=e^{-c/\theta},\qquad U=e^{-\eta/2},\qquad
\eta=\theta^{-\kappa},\quad\kappa>1,
$$

equation (15) becomes

$$
\log\mathcal J(H,U)
\le\frac{\pi^2}{2c}\theta+O(\log\theta).
\tag{16}
$$

Thus one such diagonal cost per thermal pair would have a leading constant below the admissible threshold whenever $\pi^2/2<c<\pi^2$. This last statement compares constants; it is not a bound for the full source.

## Complete boundary determinant packet

The same boundary operator admits a stronger estimate when its determinant shifts are completed before taking norms. Put

$$
T=P_0E.
$$

Multiplication by $E$ preserves the determinant-divisible subspace, so $P_0E(I-P_0)=0$. Consequently

$$
T^r=P_0E^r,\qquad
(T^{\dagger_N})^rT^r=(E^{\dagger_N})^rP_0E^r
\qquad(r\ge1).
\tag{17}
$$

This is a complete multiplication-then-adjoint packet with its boundary projection retained. By (5), it is diagonal, zero on $\lambda_N>0$, and has eigenvalue

$$
w_{N,\lambda}^{(r)}
=\frac{g_{N,\lambda+(r^{N-1})}}{g_{N,\lambda}}
=\prod_{d=1}^{N-1}\prod_{j=\lambda_{N-d}}^{\lambda_{N-d}+r-1}
\frac{(1-h^ju^{d+1})(1-h^{j+1}u^{d-1})}
{(1-h^{j+1}u^d)(1-h^ju^d)}.
\tag{18}
$$

In particular, the successive copies of (8) telescope. Equivalently, with
$R_N(\lambda)=g_{N,\lambda}/g_{N-1,\lambda}=D_{N,\lambda}/D_{N-1,\lambda}$ on $\lambda_N=0$, the eigenvalue is $R_N(\lambda+(r^{N-1}))/R_N(\lambda)$; determinant translation is isometric in rank $N-1$.

Define the convergent double product

$$
\mathcal W(H,U)
=\prod_{d\ge1}\prod_{j\ge0}
\frac{(1+H^jU^{d+1})(1+H^{j+1}U^{d-1})}
{(1-H^{j+1}U^d)(1-H^jU^d)}.
\tag{19}
$$

It converges at every strict $H,U<1$: none of its monomials is one, and their total sum is finite. Every pair $(d,j)$ occurs at most once in (18), so taking the norm only after the complete shift gives

$$
\boxed{
\sup_{N\ge1,\ r\ge1,\ \lambda_N=0}\|w_{N,\lambda}^{(r)}\|_{H,U}
\le\mathcal W(H,U),
\qquad
\left\|\operatorname{Tr}\!\left(q^{\mathsf D}
(T^{\dagger_N})^rT^r\right)\right\|_{Q,H,U}
\le\frac{\mathcal W(H,U)}{(Q;Q)_\infty}.
}
\tag{20}
$$

Here $\mathsf D$ is polynomial degree. For the trace, sum the already diagonal expression over $\lambda_N=0$ and use $\sum_{\ell(\lambda)\le N-1}Q^{|\lambda|}\le(Q;Q)_\infty^{-1}$. For $N=1$, the sum consists only of the empty partition. Thus (20) is a full joint coefficient-norm estimate, uniform in the number of boundary shifts as well as rank. Its fixed-radius constant may be large, but is not paid again at each shift.

The inserted projection $P_0$ is part of this theorem. Removing it would change the packet in (17); the statement is not a bound for the unrestricted source $e_{N-1}^r$ paired with itself, or for a general Schur source.

## Thermal recurrence and remaining estimate

Let $\mathsf D$ denote polynomial degree. For $0<q<1$ and positive native parameters, or formally coefficient by coefficient, put

$$
T_{N,r}=\operatorname{Tr}\bigl(q^{\mathsf D}A^rM^r\bigr).
$$

Using $AM^r=M^rA+\sum_{j=0}^{r-1}M^jC_NM^{r-1-j}$ and $Aq^{\mathsf D}=q\,q^{\mathsf D}A$ gives the exact recurrence

$$
\boxed{
(1-q)T_{N,r}
=\sum_{j=0}^{r-1}
\operatorname{Tr}\!\left(
q^{\mathsf D}A^{r-1}M^jC_NM^{r-1-j}
\right).
}
\tag{21}
$$

The recurrence has summed the complete first commutator, rather than selecting a particular up/down edge. It still contains the diagonal multiplier between noncommuting multiplication operators.

At positive real $h,u$, the one-box Pieri coefficients of $M$ and their finite adjoints are nonnegative in the $P_\lambda$ basis. Replacing each diagonal $c_{N,\lambda}$ in a trace summand of (21) by the upper bound $\mathcal J(H,U)$, evaluated at $H=h,U=u$, is therefore valid. Induction gives

$$
T_{N,r}
\le r!\left(\frac{\mathcal J(h,u)}{1-q}\right)^r
\operatorname{Tr}(q^{\mathsf D})
\le r!\left(\frac{\mathcal J(h,u)}{1-q}\right)^r
\frac1{(q;q)_\infty}.
\tag{22}
$$

Equation (22) is a real-parameter thermal trace estimate. It cannot be promoted to a joint parameter coefficient bound by replacing the diagonal entries alone: the Pieri coefficients in the remaining factors of (21) have signed Taylor series. Nor does (12) bound the same diagonal operator after changing from its parameter-dependent Macdonald basis to a fixed positive metric.

The proved complex-parameter statements are (12), with the explicit constant (15), for the complete diagonal commutator, and (20) for the complete boundary determinant packet. A qualifying physical estimate still requires retaining the cancellations in the inserted traces on the right side of (21), or controlling the full averaged compounds of [the completed cofactor source](corner-completed-cofactor-compound.md). No common all-source bound for the finite-cutoff matrix, and no full-index pressure conclusion, is established here.
