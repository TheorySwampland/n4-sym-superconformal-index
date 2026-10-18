# Rectangular obstruction to a universal spectral tail base

The proposed all-character bound for individual Macdonald spectral projectors cannot have an exponential character-tail base independent of the spectral Durfee side. On every positive nonresonant physical parameter pair, a rectangular spectral shape and the sign character give a lower bound with exponential rate proportional to that side. This is an obstruction for the actual projector contraction, not for a particular absolute-value proof. The full Ward trace can still contain cancellation between projectors. This new derivation awaits independent review.

## Statement

Fix real parameters

$$
0<q,u<1,\qquad t=u^{-1}>1,
\qquad q^m\ne u^n\quad(m,n\geq1).
\tag{1}
$$

In particular, the parameters can be any positive point of the auxiliary tori with $1/2\leq q,u<1$ and quadratic-irrational logarithmic ratio. Let

$$
Y_{\mu,\lambda}
=b_\lambda(q,t)\,
\langle \mathsf K_\mu P_\lambda,P_\lambda\rangle_{q,t},
\qquad
b_\lambda=\frac{c_\lambda}{c'_\lambda},
\tag{2}
$$

where

$$
c_\lambda=\prod_{v\in\lambda}(1-q^{a(v)}t^{l(v)+1}),
\qquad
c'_\lambda=\prod_{v\in\lambda}(1-q^{a(v)+1}t^{l(v)}).
$$

For every fixed positive integer $r$, there are constants $\eta_r(q,u)>0$ and $L_r(q,u)$ such that

$$
\boxed{
\left|Y_{(1^d),(L^r)}(q,u)\right|
\geq \frac{\eta_r(q,u)}d\,u^{-rd},
\qquad d=rL,\quad L\geq L_r(q,u).
}
\tag{3}
$$

Consequently, no finite number $C$, independent of $r$, can give

$$
|Y_{\mu,\lambda}|
\leq F_r(q,u)\,(d+1)^{M_r}\,C^{d-\mu_1}f^\mu
\tag{4}
$$

for all spectral shapes and all characters, even if $F_r$ and the finite polynomial exponent $M_r$ are otherwise unrestricted functions of $r$. In particular, the target $F_r=\exp(C_*(q,u)r^4)$ and $M_r=O(r^2)$ is impossible.

For the sign character, $\mu=(1^d)$ and its tail is $\tau=(1^{d-1})$. Therefore

$$
f^\mu=f^\tau=1,\qquad b=d-\mu_1=d-1,
\qquad
\kappa_*(\tau)=\sum_{(i,j)\in\tau}\min(i,j)=d-1.
\tag{5}
$$

Thus replacing $C^b$ in (4) by $C^{\kappa_*(\tau)}$ does not repair the all-projector assertion.

## Common sign of the power-sum summands

Write

$$
P_\lambda=\sum_{\nu\vdash d}\alpha_{\lambda,\nu}p_\nu.
$$

All coefficients are real at (1). The ordinary Macdonald scalar product is

$$
\langle p_\nu,p_\nu\rangle_{q,t}
=z_\nu\prod_{m\in\nu}\frac{1-q^m}{1-t^m}.
$$

Every factor in this product is negative. The sign-character operator is the ordinary involution

$$
\mathsf K_{(1^d)}p_\nu
=\omega p_\nu
=(-1)^{d-\ell(\nu)}p_\nu.
$$

It follows exactly that

$$
\begin{aligned}
\langle P_\lambda,\omega P_\lambda\rangle_{q,t}
&=(-1)^d
\sum_{\nu\vdash d}
\alpha_{\lambda,\nu}^{\,2}
z_\nu\prod_{m\in\nu}\frac{1-q^m}{t^m-1},\\
|Y_{(1^d),\lambda}|
&=|b_\lambda|
\sum_{\nu\vdash d}
\alpha_{\lambda,\nu}^{\,2}
z_\nu\prod_{m\in\nu}\frac{1-q^m}{t^m-1}.
\end{aligned}
\tag{6}
$$

All summands in the second line are nonnegative. Keeping only the one-part cycle type $(d)$ therefore gives a rigorous lower bound; there is no cancellation to estimate within this projector contraction.

## The one-part coefficient

The source input is [Macdonald, *A new class of symmetric functions*, §5, Theorem 5.3](https://www.mat.univie.ac.at/~slc/opapers/s20macdonald.pdf). In the present convention its evaluation theorem is

$$
P_\lambda\left[\frac{1-z}{1-t}\right]
=\frac{\displaystyle\prod_{(i,j)\in\lambda}
(t^{i-1}-zq^{j-1})}{c_\lambda(q,t)}.
\tag{7}
$$

The rest of the argument is a direct consequence of this formula. At $z=1$, the factor belonging to $(1,1)$ is $1-z$. Meanwhile,

$$
p_m\left[\frac{1-z}{1-t}\right]
=\frac{m(1-z)}{1-t^m}+O((1-z)^2).
$$

Among homogeneous power sums of degree $d$, only $p_d$ contributes to the coefficient of $1-z$. Hence

$$
\boxed{
[p_d]P_\lambda
=\frac{1-t^d}{d}\,
\frac{N_\lambda(q,t)}{c_\lambda(q,t)},
\quad
N_\lambda(q,t)=
\prod_{\substack{(i,j)\in\lambda\\(i,j)\ne(1,1)}}
(t^{i-1}-q^{j-1}).
}
\tag{8}
$$

Combining the $(d)$ summand of (6) with (8) gives the explicit bound

$$
\boxed{
|Y_{(1^d),\lambda}|
\geq
\frac{(1-q^d)(t^d-1)}d\,
\frac{N_\lambda(q,t)^2}
{|c_\lambda(q,t)c'_\lambda(q,t)|}.
}
\tag{9}
$$

The numerator $N_\lambda$ is positive under (1). Formula (9) is valid for every nonempty spectral shape at these parameters.

## A long rectangle

For $\lambda=(L^r)$, with $r$ fixed and $L\geq r$,

$$
n(\lambda)=\sum_i(i-1)\lambda_i
=\frac{Lr(r-1)}2
=\frac{(r-1)d}2.
$$

Factoring $t^{i-1}$ from each numerator factor in (8) gives

$$
N_{(L^r)}
=t^{n(\lambda)}V_{r,L},
\qquad
V_{r,L}
=(q;q)_{L-1}\prod_{i=2}^r(u^{i-1};q)_L.
\tag{10}
$$

As $L$ tends to infinity,

$$
V_{r,L}\longrightarrow
V_{r,\infty}
=(q;q)_\infty
\prod_{i=2}^r(u^{i-1};q)_\infty>0.
\tag{11}
$$

The two hook products are

$$
c_{(L^r)}
=\prod_{k=1}^r(t^k;q)_L,
\qquad
c'_{(L^r)}
=\prod_{k=0}^{r-1}(qt^k;q)_L.
\tag{12}
$$

For fixed $r$, both converge to finite nonzero limits. Indeed, every infinite product has base $0<q<1$, and a zero factor would contradict the nonresonance condition (1). No assertion uniform in $r$ is needed here.

Equations (9)–(12) imply

$$
\begin{aligned}
|Y_{(1^d),(L^r)}|
&\geq
\frac{(1-q^d)(t^d-1)}d\,
t^{2n(\lambda)}
\frac{V_{r,L}^{\,2}}{|c_{(L^r)}c'_{(L^r)}|}\\
&\geq
\frac{\eta_r(q,u)}d\,
t^{d+2n(\lambda)}
=\frac{\eta_r(q,u)}d\,u^{-rd}
\end{aligned}
$$

for all sufficiently large $L$. This proves (3).

## Consequence and scope

Suppose (4) held with a finite base $C$. Choose a fixed integer $r$ so large that $u^{-r}>C$, and then let $L$ tend to infinity. The quotient of the lower bound (3) by the proposed upper bound is at least

$$
\frac{\eta_r}{F_r}\,
\frac{C}{d(d+1)^{M_r}}
\left(\frac{u^{-r}}C\right)^d,
$$

which diverges. Allowing $C$ to depend on the fixed parameter pair would not help: every finite such base is defeated by a larger fixed $r$.

A bound with a universal base raised to $rb$ remains compatible with (3), and the linear dependence on $r$ in its exponent is necessary in this sense. Fixed-rank results, including the all-hook theorem and prospective Durfee-two estimates, are also compatible.

The example uses $b=d-1$, so it does not refute a theorem restricted to $b\leq d/2$. It has no dimension reserve: both $f^\mu$ and $f^\tau$ equal one. Finally, the full Ward trace is a signed sum $\sum_\lambda R_\lambda Y_{\mu,\lambda}$, whose spectral contributions need not have the same sign. The obstruction rules out the universal-base bound on each projector and any proof that first bounds all such projectors by that form. It does not disprove the desired bound on the recombined trace or the original entropy proposition.

## A contained local obstruction with zero south difference

The same mechanism already occurs in the exact local skew contraction arising after Bernstein decomposition. This strengthens the diagnosis of the local inverse problem; it does not give a lower bound for the full sum over inner shapes.

Fix $r$, let $N\geq r$, and set

$$
\kappa=\rho=(N^r),\qquad
\lambda=((2N)^r),\qquad
n=|\lambda/\kappa|=rN,\qquad
|\lambda|=2n.
\tag{13}
$$

Both outer and inner spectral shapes have Durfee side $r$. They have no cells below row $r$, so their common-$r$ south-degree difference is exactly zero.

There is an exact identity of stable skew Macdonald functions,

$$
Q_{\lambda/\kappa}=Q_\rho.
\tag{14}
$$

Indeed, specialize to $r$ variables. Then $P_\kappa=(x_1\cdots x_r)^N$, and rectangle translation gives

$$
P_\kappa P_\nu
=P_{\nu+(N^r)}
\qquad(\ell(\nu)\leq r).
$$

Consequently the coefficient of $P_\lambda$ in $P_\kappa P_\nu$ is one for $\nu=\rho$ and zero otherwise. Shapes with more than $r$ rows vanish under this specialization and cannot contribute to a surviving basis coefficient. The ordinary skew duality identity
$Q_{\lambda/\kappa}=\sum_\nu [P_\lambda](P_\kappa P_\nu)\,Q_\nu$
then proves (14).

Since $P_{\lambda/\kappa}=(b_\kappa/b_\lambda)Q_{\lambda/\kappa}$, the normalized local contraction satisfies

$$
\begin{aligned}
T_{\kappa,\lambda}(\theta)
&:=\frac{b_\lambda}{b_\kappa}
\langle P_{\lambda/\kappa},
\mathsf K_\theta P_{\lambda/\kappa}\rangle_{q,t}\\
&=\frac{b_\kappa b_\rho}{b_\lambda}
Y_{\theta,\rho}.
\end{aligned}
\tag{15}
$$

For fixed $r$, the three rectangle normalizations in (15) converge to the same nonzero limit as $N$ tends to infinity, by (12). Taking $\theta=(1^n)$ and applying (3) therefore gives

$$
\boxed{
|T_{\kappa,\lambda}((1^n))|
\geq \frac{\widetilde\eta_r(q,u)}n\,u^{-rn}
}
\tag{16}
$$

for all sufficiently large $N$.

Thus a local bound with universal base $C^n$ fails even when $\kappa\subseteq\lambda$, both Durfee sides equal $r$, the common-$r$ south difference is zero, and $n=|\lambda|/2$. An improvement from $C^{rn}$ to $C^n$ cannot follow from south-degree centering alone. The summation over inner spectral shapes, or an earlier recombination before diagonalization, must carry any cancellation needed to obtain a stronger character bound.
