# First-row reduction of the Hall character trace

At the Hall boundary, the conjugated zero-mode operator is strictly triangular in first-row length after its scalar diagonal is removed. A character with \(k\) boxes below its first row therefore retains at most \(k\) off-diagonal transitions in its complete grand-fugacity trace. The infinitely many intervening diagonal transitions can be summed exactly by divided differences, whose joint coefficient norms have one common strict-radius prefactor and no cost depending on the external degree. This is a new derivation awaiting review. The remaining contracted transition estimate is stated explicitly; it is not proved here.

## Width triangularity

Use the notation of [ward-hall-operator-obstruction.md](ward-hall-operator-obstruction.md). Thus Schur functions are orthonormal for the Hall inner product,

\[
D_u=\sum_{r\geq0}u^rB_rh_r^\perp,
\qquad B_rs_\nu=s_{(r,\nu)},
\qquad Jp_m=-p_m.
\tag{1}
\]

The operator \(D_u=J\mathscr D_0J\) has eigenvalues \(u^{\ell(\lambda)}\). Let \(w(\lambda)=\lambda_1\) for a nonempty partition. On each positive degree set

\[
A_us_\lambda=u^{w(\lambda)}s_\lambda,
\qquad T_u=D_u-A_u.
\tag{2}
\]

Then

\[
\boxed{\qquad
[s_\beta]T_us_\lambda\ne0
\quad\Longrightarrow\quad
w(\beta)<w(\lambda).
\qquad}
\tag{3}
\]

Indeed, \(h_r^\perp s_\lambda\) sums over horizontal \(r\)-strip removals \(\lambda/\nu\), so \(r\leq\lambda_1\). If the inserted \(r\) in \(B_rs_\nu\) lands in the first row, the resulting first part is \(r\leq\lambda_1\). If it lands in a later row, the resulting first part is \(\nu_1-1\leq\lambda_1-1\). Equality with \(\lambda_1\) is possible only in the first case with \(r=\lambda_1\). A horizontal strip of this maximal size removes one cell from every column, hence its unique remainder is \(\nu=(\lambda_2,\lambda_3,\ldots)\). Reinserting \(\lambda_1\) gives exactly \(s_\lambda\), with positive sign and coefficient \(u^{\lambda_1}\). This proves both (2) and (3), including the absence of off-diagonal transitions between different shapes of equal width.

In particular, on degree \(d\geq1\), \(T_u^d=0\). This nilpotence does not imply a uniform operator norm: the obstruction in the companion note still applies.

## Divided-difference expansion

Write

\[
\mathcal R_\xi=J\mathsf R_\xi(0,u)J.
\]

Since \(J\) commutes with every contracted-character operator, replacing \(\mathsf R_\xi\) by \(\mathcal R_\xi\) leaves \(X_\mu\) unchanged. The Hall eigenvalue identity gives

\[
\mathcal R_\xi=F_{\xi,u}(D_u),
\qquad
F_{\xi,u}(v)=\frac{(\xi;u)_\infty}{(\xi v;u)_\infty}
=(\xi;u)_\infty\sum_{n\geq0}
\frac{\xi^n v^n}{(u;u)_n}.
\tag{4}
\]

For distinct positive integers \(w_0>w_1>\cdots>w_j\), define the divided difference without Vandermonde denominators by

\[
\begin{aligned}
\mathcal F_{w_0,\ldots,w_j}(\xi,u)
&=F_{\xi,u}[u^{w_0},\ldots,u^{w_j}]\\
&=(\xi;u)_\infty
\sum_{n\geq j}\frac{\xi^n}{(u;u)_n}
h_{n-j}(u^{w_0},\ldots,u^{w_j}).
\end{aligned}
\tag{5}
\]

The second line defines its regular continuation when some numerical arguments coincide, including \(u=0\) and roots of unity whenever the complete expression is regular. No estimate below is obtained by dividing by \(u^{w_i}-u^{w_j}\).

For each width \(w\), let \(P_w\) be the Schur-coordinate projection onto partitions with first part \(w\). Expanding a word in \(A_u+T_u\), and summing its diagonal dwell times, gives the finite exact identity on \(\Lambda_d\):

\[
\boxed{\quad
\mathcal R_\xi\big|_{\Lambda_d}
=\sum_{j=0}^{d-1}
\sum_{d\geq w_0>\cdots>w_j\geq1}
\mathcal F_{w_0,\ldots,w_j}(\xi,u)
P_{w_j}T_uP_{w_{j-1}}\cdots T_uP_{w_0}.
\quad}
\tag{6}
\]

For \(j=0\), the final operator is \(P_{w_0}\). To verify (6), the coefficient of \(P_{w_j}T_u\cdots T_uP_{w_0}\) in \(D_u^n\) is

\[
\sum_{a_0+\cdots+a_j=n-j}
u^{a_0w_0+\cdots+a_jw_j}
=h_{n-j}(u^{w_0},\ldots,u^{w_j}).
\]

Substituting the series (4) proves (6). All expansions are valid first as formal series in \(\xi\) with coefficients over \(\mathbb Q(u)\); (5) also supplies convergence on every strict joint radius used below.

## Complete scalar bound

For \(0\leq\rho,U<1\), use the joint Taylor coefficient norm

\[
\|f\|_{\rho,U}
=\sum_{a,b\geq0}|[\xi^a u^b]f|\rho^aU^b.
\]

Define

\[
C(\rho,U)
=\frac{(-\rho;U)_\infty}
{(U;U)_\infty(\rho U;U)_\infty}.
\tag{7}
\]

This is finite at every strict pair of radii. Uniformly over all \(j\) and all distinct positive widths,

\[
\boxed{\qquad
\|\mathcal F_{w_0,\ldots,w_j}\|_{\rho,U}
\leq C(\rho,U)\rho^j.
\qquad}
\tag{8}
\]

The infinite product in the numerator of (5) has norm at most \((-\rho;U)_\infty\), while \(\|(u;u)_n^{-1}\|_U\leq(U;U)_\infty^{-1}\). The complete symmetric functions have nonnegative coefficients, and

\[
\begin{aligned}
\sum_{n\geq j}\rho^n
h_{n-j}(U^{w_0},\ldots,U^{w_j})
&=\rho^j\prod_{i=0}^j(1-\rho U^{w_i})^{-1}\\
&\leq\frac{\rho^j}{(\rho U;U)_\infty}.
\end{aligned}
\]

The final inequality uses the distinctness and positivity of the widths. In particular, it costs only one strict-radius prefactor, rather than a power of a factor depending on \(1-U\) for every off-diagonal transition. The prefactor may diverge as \(U\uparrow1\); this is allowed by the proposed strict-radius character estimate.

At \(U=0\), equation (5) simplifies to \((1-\xi)\xi^j\). Bound (8) becomes \((1+\rho)\rho^j\), as expected from the Bernstein degeneration.

## Character truncation

Let \(\mu=(d-k,\tau)\), \(k=|\tau|\). The Schur matrix of \(\mathsf K_\mu\) is the nonnegative Kronecker coefficient \(g_{\mu,\alpha,\beta}\). The established selection rule is

\[
g_{\mu,\alpha,\beta}>0
\quad\Longrightarrow\quad
d-|\alpha\cap\beta|\leq k.
\tag{9}
\]

If the endpoint term in the trace of a path in (6) survives, then

\[
w_0-w_j
\leq d-|\lambda^{(0)}\cap\lambda^{(j)}|
\leq k.
\tag{10}
\]

Every strict transition lowers width by at least one, so \(j\leq k\). Thus define the polynomial

\[
E^\mu_{w_0,\ldots,w_j}(u)
=\operatorname{Tr}_{\Lambda_d}\!\left(
\mathsf K_\mu
P_{w_j}T_uP_{w_{j-1}}\cdots T_uP_{w_0}
\right).
\tag{11}
\]

Then

\[
\boxed{\quad
X_\mu(\xi;0,u)
=\sum_{j=0}^{\min(k,d-1)}
\sum_{\substack{d\geq w_0>\cdots>w_j\geq1\\w_0-w_j\leq k}}
\mathcal F_{w_0,\ldots,w_j}(\xi,u)
E^\mu_{w_0,\ldots,w_j}(u).
\quad}
\tag{12}
\]

For each fixed starting width, the number of possible decreasing width sequences in (12), including the length-zero sequence, is at most \(2^k\). Their scalar weights have already been bounded by (8). The intermediate Schur partitions have not been restricted by the endpoint intersection bound: their intersection deficits may be larger than \(k\), and no contrary assertion is used in this derivation.

For \(j=0\), \(E_w^\mu=\sum_{\lambda_1=w}g_{\mu,\lambda,\lambda}\geq0\). Since \(\|\mathsf K_\mu\|_{\mathrm{Hall}}=\dim\mu\),

\[
\sum_w E_w^\mu
\leq p(d)\dim\mu.
\tag{13}
\]

This includes the complete diagonal contribution in the desired scale. At \(u=0\), \(T_u=B_0\); equations (5) and (12) also show directly that the complete origin character polynomial has degree at most \(k+1\).

## One-box tail

The width reduction gives a second proof of the complete Hall one-box-tail estimate, without introducing a thermal degree variable. For \(d\geq2\),

\[
\boxed{\qquad
\|X_{(d-1,1)}(\xi;0,u)\|_{\rho,U}
\leq C(\rho,U)(1+4\rho)\,p(d)(d-1).
\qquad}
\tag{14}
\]

Indeed, \(\mathsf K_{(d-1,1)}=p_1\partial_{p_1}-I\). Its off-diagonal Schur entry equals one when the two distinct shapes have a common predecessor of size \(d-1\), and equals zero otherwise. Its diagonal entry is the number of removable corners minus one, and is bounded by \(d-1\).

A nonzero off-diagonal contribution in (12) has one transition and width drop one. Thus its endpoint is obtained by moving one box from the first row of \(\lambda\) to a later row. There are at most \(d\) possible endpoint partitions for a fixed source. The finite-defect identity in [ward-hall-operator-obstruction.md](ward-hall-operator-obstruction.md), equation (10), says that a Bernstein contribution to such a transition can insert only in row one or row two. For a fixed endpoint and insertion row, its inserted integer \(r=\beta_\ell-\ell+1\) and the horizontal-strip remainder are uniquely determined by inverse straightening. Consequently each complete transition polynomial has at most two monomials, with coefficients of absolute value one, before coincident exponents are combined. In particular,

\[
\|[s_\beta]T_us_\lambda\|_U\leq2,
\qquad 0\leq U\leq1.
\tag{15}
\]

Summing over endpoints and sources bounds the grouped one-transition contribution by \(2dp(d)\). Equations (8) and (13) then give

\[
\|X_{(d-1,1)}\|_{\rho,U}
\leq C(\rho,U)p(d)\bigl((d-1)+2\rho d\bigr),
\]

which implies (14) because \(d\leq2(d-1)\). This argument keeps the representation dimension \(d-1\), and all dependence on the strict Hall radius is in the single prefactor (7).

## Remaining contracted estimate

Combining (8) and (12) gives the rigorous reduction

\[
\|X_\mu(\xi;0,u)\|_{\rho,U}
\leq C(\rho,U)
\sum_{j=0}^{\min(k,d-1)}\rho^j
\sum_{\substack{d\geq w_0>\cdots>w_j\geq1\\w_0-w_j\leq k}}
\|E^\mu_{w_0,\ldots,w_j}\|_U.
\tag{16}
\]

A sufficient next estimate would bound the sum on the right by

\[
A_0(\rho,U)\,p(d)\dim\mu\,B(\rho)^{\kappa_*(\tau)},
\tag{17}
\]

with \(A_0\) independent of \(d,\mu\) and \(B\) independent of \(U<1\). The subsequent [fixed-tail theorem](ward-hall-finite-tail.md) proves a bound with \(C_k=\exp(O(k^2\log(k+1)))\) in place of \(B^{\kappa_*(\tau)}\); equation (17) remains open with its required exponential tail cost. The grouped polynomial (11), retaining cancellations among all intermediate partitions at each fixed width sequence, is a weaker target than the sum of absolute values of individual Bernstein paths used in that theorem. The Hall results do not establish a neighborhood with both nonzero Macdonald parameters or decide the entropy proposition.
