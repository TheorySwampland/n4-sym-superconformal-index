# Minimal positive branch before the stationary target

Date: 2026-10-25. Batch 47, baseline 6ef4c95. The exact harmonic budget and a quantitative separating annulus extend to the positive elimination curve before its remaining stationary residual reaches zero. On that part of the minimal branch, coefficients cannot diverge or leave the positive chart at a positive source value. A first obstruction is therefore a finite interior optical fold. The argument does not yet bound the residual at that fold.

The [entry](../ENTRY.md) was reread in full. Inputs are the [positive elimination equation](finite-beta-escape-positive-coefficient-schur-44.md), [positive-cell existence theorem](finite-beta-positive-cell-degree-continuation-45.md), [trace–Perron bound](finite-beta-positive-trace-perron-bound-46.md), and [Hardy projection and moment identity](finite-beta-hardy-projection-bloch-linearization-46.md). This is a new analytic extension off the stationary locus; no computation or earlier-certificate rerun is used.

## Elimination curve and residual

Let \(1\le n\le k\) be coprime, \(l=n+k\), and fix

\[
0<\delta<1/k,\qquad \lambda=1+\delta.
\tag{1}
\]

Use the positive monic chart

\[
A=z^n-\sum_{p=1}^n\alpha_pz^{n-p},\qquad
B=z^k+\sum_{q=1}^{k-1}\beta_qz^{k-q}-1,\qquad
\alpha_n=\eta>0.
\tag{2}
\]

Solve all the positive coefficient equations except the remaining equation at degree \(n\). They have the fixed-point form

\[
x=T_\delta(x;\eta),\qquad
x=(\alpha_1,\ldots,\alpha_{n-1},
\beta_1,\ldots,\beta_{k-1}),
\tag{3}
\]

with nonnegative coefficients, positive source dependence, and degree at most two in \(x\). The exact remaining residual is

\[
\begin{aligned}
R&=\overline R-nk\delta,\\
\overline R
&=\sum_{p=1}^n
\bigl[l(1+\delta)p-nk\delta\bigr]\alpha_p\beta_{k-p},
\qquad \beta_0=1.
\end{aligned}
\tag{4}
\]

The coefficient in brackets is positive under (1). Let \(D=z\partial_z\) and \(C=AB\). Equation (3) means exactly

\[
D^2C-lDC+\lambda\{k(DA)B-nA(DB)\}=Rz^n.
\tag{5}
\]

At \(\eta=0\), the unique finite positive-chart solution is \(A=z^n\), \(B=z^k-1\), and \(R=-nk\delta\). On the local positive branch, \(\overline R\) is a nonnegative series in \(\eta\), with its first allowed positive power \(\eta^k\).

The discussion below concerns the portion of a positive elimination branch issuing from this endpoint on which

\[
R\le0.
\tag{6}
\]

It does not assume that (5) is already stationary.

## Separation before the target

Let \(a>0\) and \(b>0\) be the unique positive roots of \(A\) and \(B\). Positive coefficients give

\[
\max_{A(w)=0}|w|\le a,\qquad
\min_{B(w)=0}|w|\ge b,\qquad b\le1.
\tag{7}
\]

The two positive roots are simple. Initially \(a<b\). If equality first occurred at \(a=b=c>0\), evaluating (5) there would give

\[
2c^2A'(c)B'(c)=Rc^n.
\tag{8}
\]

The left side is strictly positive, while the right side is nonpositive under (6). This is impossible. Hence \(a<b\) throughout the stated pre-target portion. This argument requires no stationary implicit inverse and does not require that other roots within the same color remain distinct.

On its separating annulus, set

\[
U=\sum_{m\ge1}u_mz^{-m},\qquad
V=\sum_{m\ge1}v_mz^m,
\qquad
u_m=\sum_i a_i^m,\quad v_m=\sum_j b_j^{-m}.
\tag{9}
\]

The two sequences are nonnegative. Define also

\[
W(z)=-\frac{z^n}{AB}
=\frac1{
\left(1-\sum_{p=1}^n\alpha_pz^{-p}\right)
\left(1-z^k-\sum_{q=1}^{k-1}\beta_qz^{k-q}\right)}
=\sum_{j\in\mathbb Z}w_jz^j.
\tag{10}
\]

Each \(w_j\) is nonnegative, and \(w_0\ge1\). All products in (9)–(10) converge absolutely on a compact separating circle.

## Forced harmonic budget

Put

\[
N=n+k\delta,\qquad K_*=k+n\delta,\qquad c=l\lambda=N+K_*.
\tag{11}
\]

Dividing (5) by \(C\) gives the forced Riccati identity

\[
nk\delta+NU+K_*V+U^2+V^2-2UV
-\sum_{m\ge1}m(u_mz^{-m}+v_mz^m)
=-RW.
\tag{12}
\]

Its constant coefficient is

\[
\boxed{
Rw_0=2\varepsilon-nk\delta,\qquad
\varepsilon=\sum_{m\ge1}u_mv_m.
}
\tag{13}
\]

In particular,

\[
\boxed{0<\varepsilon\le nk\delta/2\quad\text{when }R\le0,\ \eta>0.}
\tag{14}
\]

At \(R=0\), this becomes the exact stationary budget. Before the target it is an upper budget, derived from the forced coefficient equation rather than the stationary root-force identity.

The nonnegative companion tensor has dimension \(nk\), Perron root \(r=a/b\), and trace resolvent \(\varepsilon\). The trace–Perron inequality therefore gives

\[
nk\,\frac{r^{nk}}{1-r^{nk}}
\le\varepsilon\le\frac{nk\delta}{2}.
\]

Consequently

\[
\boxed{
\left(\frac ab\right)^{nk}\le\frac{\delta}{2+\delta},
\qquad
\eta^k\le\frac{\delta}{2+\delta}.
}
\tag{15}
\]

The second inequality uses \(\eta\le a^n\) and \(b\le1\). The positive logarithmic expansion also gives

\[
e^{-nk\delta/2}\le
\prod_{i,j}(1-a_i/b_j)\le1.
\tag{16}
\]

Thus the annulus and protected cross-resultant remain available along the whole pre-target curve.

## Forced moment identity

Let \(\mu=-R\ge0\). The nonconstant coefficients of (12) are

\[
\begin{aligned}
(m-N)u_m
&=\sum_{i=1}^{m-1}u_iu_{m-i}
-2\sum_{j\ge1}u_{m+j}v_j-\mu w_{-m},\\
(m-K_*)v_m
&=\sum_{j=1}^{m-1}v_jv_{m-j}
-2\sum_{i\ge1}u_iv_{m+i}-\mu w_m.
\end{aligned}
\tag{17}
\]

Define

\[
\begin{aligned}
M_j&=\sum_{m\ge1}m^ju_mv_m,\\
\mathcal S&=\sum_{i,j\ge1}
(u_iu_jv_{i+j}+v_iv_ju_{i+j}),\\
\mathcal J_j&=\sum_{m\ge1}m^j(w_{-m}v_m+w_mu_m).
\end{aligned}
\tag{18}
\]

Every displayed sum is nonnegative and convergent. Pairing (17) with the opposite moments, first without a weight and then with weight \(m\), gives

\[
\boxed{
2M_1-c\varepsilon=-\mathcal S-\mu\mathcal J_0,\qquad
2M_2-cM_1=-\mu\mathcal J_1.
}
\tag{19}
\]

In particular \(M_1\le c\varepsilon/2\) and \(M_2\le cM_1/2\). The positive polynomial inequalities remain valid off the stationary locus:

\[
2M_1-l\varepsilon\le\mathcal S\le2M_1-2\varepsilon.
\tag{20}
\]

Combining the lower bound with (19) sharpens the first upper bound:

\[
\boxed{
M_1\le\frac{c+l}{4}\varepsilon-\frac{\mu\mathcal J_0}{4}
\le\frac{c+l}{4}\varepsilon.
}
\tag{21}
\]

The stationary lower bound for \(M_1/\varepsilon\) does not transfer unchanged: the extra nonnegative term \(\mu\mathcal J_0\) must be retained. These equations alone do not prove that the pre-target harmonic mean is of order \(l\).

The linearized Hardy identity likewise retains a forcing term. For a polynomial variation \(y=a/A+b/B\), with \(T_0\) defined in batch 46,

\[
\boxed{\frac{H_0(a,b)}C=T_0Dy-RWy.}
\tag{22}
\]

At an optical kernel direction with residual derivative \(R_v\), this becomes

\[
T_0Dy-RWy=-R_vW.
\tag{23}
\]

Dropping \(-RWy\) before the target would apply a stationary factorization at a nonstationary elimination point.

## Minimal branch and finite fold alternative

For fixed \(\eta\), iteration of \(T_\delta\) from zero produces the minimal nonnegative solution whenever a finite nonnegative supersolution exists. At a positive minimal solution, convexity and minimality imply

\[
\rho(J)\le1,\qquad J=\partial_xT_\delta.
\tag{24}
\]

For the nontrivial coprime case \(n\ge2\), the positive recursion makes the optical graph irreducible. If \(\rho(J)>1\), a positive Perron vector \(v\) gives
\(T_\delta(x-hv;\eta)<x-hv\) for small \(h>0\). Iteration from zero would then give a fixed point below the minimal one, a contradiction.

A strict supersolution above the minimal solution rules out equality in (24): pair the convexity inequality with a positive left Perron vector. The strict supersolution defect would have positive pairing, while \((I-J)\) has zero pairing.

The minimal branch is therefore analytic and its optical matrix is a nonsingular M-matrix while \(\rho(J)<1\). When \(n=1\), the optical block is triangular and has no such fold.

Suppose the branch has not reached \(R=0\). On every source interval \(\eta\ge\eta_0>0\), (7) and (15) imply

\[
b\ge\eta_0^{1/n},\qquad
0\le\alpha_p\le1,\qquad
0\le\beta_q\le\eta_0^{-(k-q)/n}.
\tag{25}
\]

Thus all coefficients remain bounded, and (15) preserves quantitative separation. Coprimality and the positive recursion force every declared coefficient of a limiting solution at positive \(\eta\) to be positive. An invertible limiting optical matrix would permit continuation by the implicit function theorem.

Hence a first obstruction before the stationary target is a finite positive interior point with

\[
\boxed{\rho(J)=1,\qquad R\le0.}
\tag{26}
\]

The alternative excludes source escape to infinity, coefficient divergence at a positive source, and collision of the two positive roots as explanations for a pre-target loss. It does not exclude the fold itself.

In the nontrivial coprime case this is a genuine local fold. The optical graph is irreducible, so the Perron eigenvalue one is simple, with positive left and right vectors \(w,v\). The source coefficient gives \(w^\mathsf T\partial_\eta T_\delta>0\). The quadratic term \(\alpha_1\beta_1\) in the \(\beta_2\) equation exists for \(n\ge2,\ k\ge3\), so
\(w^\mathsf T\partial_x^2T_\delta[v,v]>0\).
The one-dimensional reduced equation consequently has a nonzero source derivative and a nonzero quadratic coefficient. With a local parameter \(s\), the minimal side has

\[
\eta=\eta_c-a s^2+O(s^3),\qquad
x=x_c-sv+O(s^2),\qquad
R=R_c-b s+O(s^2),\qquad a,b>0.
\tag{27}
\]

Here \(b>0\) follows from the positive gradient of \(\overline R\) paired with \(v\). Thus the residual approaches its critical value from below on the minimal side. This local description does not determine the sign of \(R_c\).

## Remaining branch-selection question

It is enough to prove that the first optical fold has \(R>0\), or quantitatively that its positive residual \(\overline R\) exceeds \(nk\delta\) at the required scale \(\delta=\tau/l^2\). The pre-target budgets (14), (19), and (21) are available for a contradiction argument.

Existence of a positive stationary cell by Brouwer degree does not establish this comparison: the cell may lie on a nonminimal elimination branch. Compactness also does not exclude \(\rho(J)=1\). The first-fold residual bound, the half-frequency optical estimate, the final scalar feedback bound, and continuation along the actual complex path remain open.
