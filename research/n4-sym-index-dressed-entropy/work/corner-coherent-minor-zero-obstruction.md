# A complete coherent minor with a zero baseline on the target torus

A complete one-hole contraction can vanish exactly at zero thermal activity on the radii used in [the positive-pressure criterion](corner-positive-pressure-criterion.md), while its first thermal coefficient is nonzero. Thus a pointwise perturbation estimate proportional to that minor's zero-activity value cannot hold uniformly on the target torus. All coherent subtraction terms are retained in this example.

The same minor admits an additive thermal coefficient bound of order $\theta$. The calculation does not control the complete rank-$N$ projected source, and does not establish the thermal estimate in equation (30) of the criterion. The derivation awaits independent review.

## Complete one-hole contraction

Use the coherent graph from [the Gaussian hole calculation](ward-node-gaussian-hole-gram.md). For a field $T$ with $p_m[T]=\sqrt m\,t_m$, its entries are

$$
H_{b,a}(T)=(-1)^a s_{(b+1,1^a)}[T].
\tag{1}
$$

Equivalently, if $\mathcal H_T(y)=\sum_{j\ge0}h_j[T]y^j$, the complete generating function is

$$
\sum_{a,b\ge0}H_{b,a}(T)x^a y^b
=\frac{\mathcal H_T(y)/\mathcal H_T(x)-1}{y-x}.
\tag{2}
$$

In particular, $H_{0,0}(T)=p_1[T]=t_1$. The subtraction of $1$ in (2) is part of this identity, rather than an omitted vacuum term.

Let $\mathbb E_f$ be the formal Gaussian pairing of two independent field symbols $T,\widetilde T$ with cross covariance $f_m$ in mode $m$. Consider the complete $1\times1$ minor contraction

$$
\mathcal M(v)
=\mathbb E_f\!\left[
\det[H_{0,0}(T)]\det[H_{0,0}(\widetilde T)]
\right]
=f_1.
\tag{3}
$$

Higher modes cannot enter this coefficient, because both exact minors are homogeneous of degree one. Thus (3) is not an estimate obtained by deleting coherent terms.

For the physical letter in the positive-pressure criterion,

$$
f_m
=1-
\frac{(1-t^m)(1-u^m)(1-v^m w^m)}
 {(1-v^m)(1-(tuw)^m)},
\tag{4}
$$

put

$$
a(t,u,w)=\frac{(1-t)(1-u)}{1-tuw}.
$$

The full minor is therefore exactly

$$
\boxed{
\mathcal M(v)
=1-a(t,u,w)
-a(t,u,w)(1-w)\frac{v}{1-v}.
}
\tag{5}
$$

## Zero on the prescribed torus

Take the target radii

$$
Q=U=e^{-\eta/2},
\qquad
W=e^{\eta-c/\theta},
\qquad
0<\eta<c/\theta.
\tag{6}
$$

Both $Q$ and $W$ lie strictly between zero and one. Choose $\phi\in(0,\pi/2)$ by

$$
\cos\phi=\frac{Q(1+W)}2,
\tag{7}
$$

and set

$$
t=Qe^{i\phi},
\qquad
u=Qe^{-i\phi},
\qquad
w=W.
\tag{8}
$$

These points lie on the required parameter torus. Moreover,

$$
(1-t)(1-u)
=1-2Q\cos\phi+Q^2
=1-Q^2W
=1-tuw.
\tag{9}
$$

Hence $a(t,u,w)=1$, and (5) reduces to

$$
\boxed{
\mathcal M(0)=0,
\qquad
\mathcal M(v)=(W-1)\frac{v}{1-v},
\qquad
[v]\mathcal M=W-1\ne0.
}
\tag{10}
$$

The vanishing is exact for every admissible $\theta,\eta$, rather than an asymptotic cancellation. Along $\eta=\theta^{-\kappa}$ with $\kappa>1$, the phase in (7) tends to zero and $1-W\asymp\theta^{-1}$.

Consequently no finite pointwise factor $F(v)$ can give

$$
|\mathcal M(v)|\le|\mathcal M(0)|F(v)
\tag{11}
$$

for all sufficiently small nonzero $v$ at these torus points. In particular, a relative estimate of the form $|\mathcal M(v)|\le|\mathcal M(0)|e^{C V}$ fails here, regardless of the size of the finite constant $C$.

## Additive coefficient control

Equation (5) also shows why the zero does not obstruct an additive estimate. For every integer $r\ge1$,

$$
[v^r]\mathcal M(v)
=-\frac{(1-t)(1-u)(1-w)}{1-tuw}.
\tag{12}
$$

The full joint Taylor coefficient majorant in the independent variables $t,u,w$ consequently obeys

$$
\begin{aligned}
\left\|[v^r]\mathcal M(v)\right\|_{Q,U,W}
&\le
\frac{(1+Q)(1+U)(1+W)}{1-QUW}\\
&\le\frac8{1-QUW}.
\end{aligned}
\tag{13}
$$

At the target radii, $QUW=e^{-c/\theta}$, so the right side is $O(\theta)$ for fixed $c>0$. This estimate concerns the actual coefficient (12), after its signed numerator has been combined. It has no exponential deterioration in the small parameter gaps.

For a larger complete determinant, an additive expansion involves its lower cofactors and mixed minor contractions. A bound for the canceled scalar vacuum value alone does not control those objects. This calculation supplies neither a uniform bound for their sum nor a way to exchange that sum with the coefficient majorant while preserving the zero-activity cancellation.

## Scope

The obstruction is to pointwise relative control of individual complete coherent minor contractions. It is not an obstruction to a coefficient-norm estimate using the nonzero Wiener norm of the baseline, an additive full-minor expansion, or the globally projected rank-$N$ index. In particular, the scalar index at zero thermal activity has not been shown to vanish at (8).

The example distinguishes two requirements: retaining the coherent subtraction terms is necessary, but does not make each complete minor a nonvanishing multiplicative baseline. The full estimate in the positive-pressure criterion still requires additive or projected control with a subquadratic rank prefactor. That step remains open.
