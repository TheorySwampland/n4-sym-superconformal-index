# Above-one Rényi tangent bound for the SYM vacuum residual

The protected damped marginal vacuum vector controls an actual quadratic sandwiched Rényi metric on a fixed interval above order one. This extends the BKM vacuum bound in [vacuum-marginal-modular-score.md](vacuum-marginal-modular-score.md). The bound holds uniformly on every finite-dimensional subalgebra of the ball algebra and on the intrinsic continuum variational tangent form. It is polynomial in the central charge at every coupling.

This is an infinitesimal result at the vacuum state. It does not bound the Rényi divergence of a finite displaced state, the thermal-vacuum pair away from coincidence, or the conditional thermal and boundary terms in the paired response. In particular, it does not replace the missing relative-modular supremum by a vacuum modular norm. The new application and restriction argument remain subject to independent review.

## Exact sandwiched Hessian

Use natural logarithms. For a faithful finite-dimensional state $\sigma=\operatorname{diag}(p_i)$ and a Hermitian traceless tangent $\delta$, define

\[
\widetilde D_q(\sigma+t\delta\Vert\sigma)
=\frac{t^2}{2}\,I_q(\sigma;\delta)+O(t^3),\qquad q>1.
\tag{1}
\]

Then

\[
\boxed{
I_q(\sigma;\delta)
=\sum_{i,j}\frac1{p_j}h_q(p_i/p_j)|\delta_{ij}|^2,
\qquad
h_q(x)=\frac{q}{q-1}\frac{1-x^{-(q-1)/q}}{x^{1/q}-1}.
}
\tag{2}
\]

The continuous diagonal value is $h_q(1)=q$, so the commuting Hessian is $q\sum_i\delta_{ii}^2/p_i$. At $q=1$ the continuous limit is

\[
h_1(x)=\frac{\log x}{x-1},
\tag{3}
\]

which gives the BKM metric with the same Taylor convention.

To derive (2), put $A=\sigma^{-(q-1)/(2q)}\delta\sigma^{-(q-1)/(2q)}$. The sandwiched trace is $\operatorname{Tr}(\sigma^{1/q}+tA)^q$. Its first derivative is $q\operatorname{Tr}\delta=0$, and its second derivative is

\[
q\sum_{i,j}|A_{ij}|^2
\frac{p_i^{(q-1)/q}-p_j^{(q-1)/q}}{p_i^{1/q}-p_j^{1/q}}.
\]

Dividing by $q-1$ gives (2). The logarithm introduces no additional quadratic term because the first derivative vanishes. The same Hessian applies to any normalized twice-differentiable curve with this first tangent; the second-order state correction drops out at coincidence.

The kernel is consistent with [Takahashi and Fujiwara, arXiv:1608.07977v1, Lemma 4 and Theorem 1](https://arxiv.org/pdf/1608.07977). Their divergence is the present sandwiched divergence divided by $q$. Consequently their normalized operator-monotone representing function is $q/h_q$, and the unnormalized covariance function used here is

\[
k_q(x)=h_q(x)^{-1}.
\tag{4}
\]

For $q\geq1/2$, $k_q$ is positive operator monotone and therefore operator concave. Only $q\geq1$ is used below.

## Vector tangent and the dual quadratic form

In the standard representation, let $\Omega=\sigma^{1/2}$ and let a vector $r$ satisfy $\operatorname{Re}\langle\Omega,r\rangle=0$. Its state tangent is

\[
\delta_r(A)=2\operatorname{Re}\langle r,A\Omega\rangle,
\qquad
\delta=r\sigma^{1/2}+\sigma^{1/2}r^*.
\tag{5}
\]

Here vectors are Hilbert–Schmidt matrices in finite dimension, and $\Delta X=\sigma X\sigma^{-1}$. Equation (2) implies

\[
\boxed{I_q(\sigma;\delta_r)\leq4\langle r,h_q(\Delta)r\rangle.}
\tag{6}
\]

Indeed, apply $|u+v|^2\leq2|u|^2+2|v|^2$ to $\delta_{ij}=r_{ij}\sqrt{p_j}+\sqrt{p_i}\,\overline{r_{ji}}$, then use the symmetry $h_q(1/x)=xh_q(x)$.

There is an intrinsic form of the same argument. For a von Neumann algebra $\mathcal M$ with a cyclic separating vacuum vector $\Omega$, define

\[
\mathfrak I_q^{\mathcal M}(\delta_r)
=\sup_{\substack{A=A^*\in\mathcal M\\\langle\Omega,A\Omega\rangle=0}}
\left\{2\delta_r(A)-\langle A\Omega,k_q(\Delta_{\mathcal M})A\Omega\rangle\right\}.
\tag{7}
\]

The covariance form is meaningful for bounded $A$: positive operator concavity bounds $k_q(x)$ by a constant times $1+x$, and $A\Omega$ is in the Tomita form domain. In finite matrices, completing the square entry by entry identifies (7) exactly with the Hessian (2). In any standard representation, Hilbert-space Cauchy–Schwarz and completion of the square give

\[
\boxed{
\mathfrak I_q^{\mathcal M}(\delta_r)
\leq4\|h_q(\Delta_{\mathcal M})^{1/2}r\|^2.
}
\tag{8}
\]

This is a bound on a tangent functional. It contains no optimization over a second, independently varied state vector of the kind entering the full sandwiched Rényi divergence.

## Uniformity on actual finite restriction

Let $\mathcal N\subset\mathcal M$ be any finite-dimensional unital subalgebra. Let $V:\mathcal H_{\mathcal N}\to\mathcal H_{\mathcal M}$ be the GNS isometry $V(A\Omega_{\mathcal N})=A\Omega$. The vacuum restriction to $\mathcal N$ is faithful. The Tomita quadratic forms satisfy

\[
\|\Delta_{\mathcal M}^{1/2}V(A\Omega_{\mathcal N})\|^2
=\|A^*\Omega\|^2
=\|\Delta_{\mathcal N}^{1/2}A\Omega_{\mathcal N}\|^2.
\tag{9}
\]

Thus $\Delta_{\mathcal N}=V^*\Delta_{\mathcal M}V$ in the sense of quadratic-form compression. This statement is justified by (9); no compression identity for a nonlinear modular power is assumed.

Since $k_q$ is operator concave, Jensen's inequality gives

\[
\boxed{k_q(\Delta_{\mathcal N})\geq V^*k_q(\Delta_{\mathcal M})V.}
\tag{10}
\]

For an unbounded ambient modular operator, (10) can be seen directly from the positive operator-monotone representation of $k_q$. Its constant and linear terms obey (9), while each kernel $x/(x+u)$ obeys the inequality because

\[
V^*(\Delta_{\mathcal M}+u)^{-1}V
\geq(\Delta_{\mathcal N}+u)^{-1},\qquad u>0.
\]

The latter is the inverse quadratic-form variational inequality. Truncating the positive representing measure and passing monotonically gives (10).

The finite-subalgebra dual covariance is therefore at least the ambient covariance on every test $A\in\mathcal N$. Applying (7) first on $\mathcal N$ and then on $\mathcal M$ proves

\[
\boxed{
I_q(\sigma|_{\mathcal N};\delta_r|_{\mathcal N})
\leq\mathfrak I_q^{\mathcal M}(\delta_r)
\leq4\langle r,h_q(\Delta_{\mathcal M})r\rangle.
}
\tag{11}
\]

Thus the result is uniform for actual finite restrictions. A separate assumption of a generating increasing family is not needed to state (11). If such a family is used, no interchange of a finite-displacement Rényi divergence with a coupling derivative is licensed by this infinitesimal estimate alone.

## Modular power and a uniform order interval

Set $\gamma=(q-1)/q$ and $\delta=1/q$. The endpoint behavior is

\[
h_q(x)\sim\frac q{q-1}x^{-\gamma}\quad(x\downarrow0),\qquad
h_q(x)\sim\frac q{q-1}x^{-\delta}\quad(x\to\infty).
\tag{12}
\]

Consequently, for a fixed $q>1$,

\[
C_{q,a}:=\sup_{x>0}x^{2a}h_q(x)<\infty
\quad\text{if}\quad \gamma\leq2a\leq\delta.
\tag{13}
\]

For $0<a\leq1/4$, this includes $1<q\leq(1-2a)^{-1}$. The constant can also be uniform as $q\downarrow1$. Choose

\[
1<q_0<(1-2a)^{-1},\qquad
\eta=\min\left\{\frac1{q_0}-2a,\;2a-\left(1-\frac1{q_0}\right)\right\}>0.
\tag{14}
\]

For $1\leq q\leq q_0$,

\[
\boxed{h_q(x)\leq C_{a,q_0}x^{-2a},\qquad
C_{a,q_0}=q_0+\frac1{e\eta}.}
\tag{15}
\]

To check this without a spurious $1/(q-1)$ loss, put $x=e^y$. For $y\geq0$,

\[
h_q(e^y)=\frac1\gamma e^{-y/2}
\frac{\sinh(\gamma y/2)}{\sinh(y/(2q))}
\leq\frac y{e^{y/q}-1}
\leq(q+y)e^{-y/q}.
\tag{16}
\]

The first inequality uses $\sinh z\leq ze^z$, and the second uses $z/(1-e^{-z})\leq1+z$. The symmetry of $h_q$ gives the corresponding bound for $y\leq0$. After multiplication by $e^{2ay}$, both tails are bounded by $(q_0+|y|)e^{-\eta|y|}\leq C_{a,q_0}$. The limit $q=1$ follows continuously.

Combining (11) and (15),

\[
\boxed{
\sup_{1\leq q\leq q_0}
I_q(\sigma|_{\mathcal N};\delta_r|_{\mathcal N})
\leq4C_{a,q_0}\|\Delta_{\mathcal M}^{-a}r\|^2.
}
\tag{17}
\]

## Actual marginal vacuum residual

Now take $\mathcal M=\mathcal A(B_R)$ in the interacting four-dimensional conformal theory. Use the usual positive-energy conformal representation and geometric vacuum ball modular flow. The conformal semigroup estimate in [local-modular-renyi.md, equation (5a)](local-modular-renyi.md) is

\[
\|\Delta_{B_R}^{-a}e^{-bH}\|\leq1,
\qquad b\geq R\tan(\pi a),\quad0<a<1/2.
\tag{18}
\]

For a real smooth compact spatial source $w$, let $r_\beta(w)$ be the damped marginal vacuum vector from [thermal-scale-marginal-dressing.md](thermal-scale-marginal-dressing.md):

\[
r_\beta(w)=-\frac\beta2\operatorname{csch}\frac{\beta H}{2}\,Q V(w)\Omega,
\qquad V(w)=\int d^3x\,w(x)M_s(0,x).
\tag{19}
\]

The protected separated two-point coefficient is $C_M=12c_N/\pi^4$. Choose

\[
b=\frac\beta4,\qquad
 a=\min\left\{\frac14,\frac1\pi\arctan\frac\beta{4R}\right\}>0.
\tag{20}
\]

The heat-dressed vector has the exact positive spectral expansion

\[
\|e^{bH}r_\beta(w)\|^2
=\beta^2\sum_{n\geq1}n\,
\langle V(w;\beta(n-1/2))V(w;0)\rangle_0.
\tag{21}
\]

Applying the protected kernel bound from equation (16) of the thermal-scale note gives

\[
\|e^{bH}r_\beta(w)\|^2
\leq\frac{\pi^2C_M}{8\beta^3}\,S_5\|w\|_2^2,
\qquad
S_5=\sum_{n\geq1}\frac n{(n-1/2)^5}
=15\zeta(4)+\frac{31}{2}\zeta(5).
\tag{22}
\]

Equations (18)–(22) and (17) prove the all-coupling actual SYM estimate

\[
\boxed{
\sup_{\substack{1\leq q\leq q_0\\\mathcal N\subset\mathcal A(B_R)\ {m finite}}}
I_q(\sigma_{0,N}|_{\mathcal N};\delta_{r_\beta(w)}|_{\mathcal N})
\leq
\frac{6C_{a,q_0}S_5}{\pi^2}\,
\frac{c_N}{\beta^3}\|w\|_2^2.
}
\tag{23}
\]

The same upper bound holds for the continuum variational form (7). Here $q_0>1$ depends only on $R/\beta$ and the chosen strict margin in (14), not on rank or coupling. There is no spectral gap or spectator-volume factor. The source must remain the renormalized conformal marginal representative specified in the thermal-scale note.

## Limit of the result

Equation (23) controls the damped vacuum residual tangent in a stronger local quadratic metric than BKM, uniformly over a fixed order interval above one. At coincident finite states, the Hessian of a paired divergence with tangents $\delta_1,\delta_2$ is the same metric applied to $\delta_1-\delta_2$. This fact can be used once both tangents at that reference point are controlled.

The actual thermal and vacuum restrictions are not coincident. Their escort response is evaluated at the full unequal state pair, so the metric (23) cannot be inserted there as an upper bound without an additional relative-state comparison. It also does not control the causal boundary commutator remaining after the common dressing. The source $w$ is compactly supported; replacing it by the uniform coupling source on all of space is not a finite-$\|w\|_2$ limit of this estimate.

Even for the vector curve proportional to $\Omega+t r_\beta(w)$, a uniform Hessian bound on finite restrictions does not establish finiteness of the full-algebra Rényi divergence at any nonzero $t$, nor justify exchanging $t\to0$ with a continuum supremum. A nonlinear remainder or an above-one domain estimate is still required for such a conclusion. The completed statement is the continuum quadratic-form bound and its actual finite-restriction Hessian realization, not finite-displacement Rényi transport.
