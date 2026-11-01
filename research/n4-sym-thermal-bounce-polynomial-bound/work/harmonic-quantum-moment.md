# Harmonic quantum moment with noncommuting forces

This note proves a volume-uniform local sixth-moment bound for harmonic lattice bosons linearly coupled to arbitrary bounded internal operators. The internal Hamiltonian and force components need not commute or admit a positive path expansion. The proof uses a Gaussian source shift followed by a bound on the full quantum trace. It extends the commuting-force example in [local-moment-bound.md](local-moment-bound.md), but excludes the scalar commutator quartic and dynamical gauge transport required by the regulated SYM model.

The [reflection-positivity route](reflection-local-moment.md) treats those additional terms under a different, explicit spatial chessboard hypothesis; it does not extend the Gaussian shift identity used here.

## Hamiltonian and statement

Let $\Lambda$ be any finite weighted undirected graph, with nonnegative edge weights, and let $L$ be its graph Laplacian. Each site has $d$ real bosonic coordinates $q_x$, with canonical kinetic energy $p_x^2=-\Delta_{q_x}$. Fix $u>0$, $\beta>0$, and put $A=uI+L$. On

\[
L^2(\mathbb R^{d|\Lambda|})\otimes\mathcal K_\Lambda,
\]

where $\mathcal K_\Lambda$ is finite dimensional, consider

\[
H=\sum_xp_x^2+\sum_{x,y}q_x\cdot A_{xy}q_y
+K+g\sum_xq_x\cdot F_x.
\tag{1}
\]

Here $K=K^\dagger$ is any bounded internal Hamiltonian, each $F_x^a$ is Hermitian, and

\[
\|v\cdot F_x\|\leq F|v|\qquad(v\in\mathbb R^d)
\tag{2}
\]

with a constant $F$ independent of the graph volume. Operators at different sites, components at the same site, and $K$ may all fail to commute. The norm of $K$ and the dimension of $\mathcal K_\Lambda$ need not be uniform in volume. Bounded fermion hopping is included in $K$.

At each finite volume the linear force is relatively form bounded with arbitrarily small relative bound against the positive quadratic potential. Thus $H$ is bounded below and has a trace-class Gibbs operator. Define

\[
m_*:=\frac{|g|F}{2u},
\qquad
v_*:=\frac{1}{2\sqrt u}\coth(\beta\sqrt u).
\tag{3}
\]

For every site $x$, unit vector $e\in\mathbb R^d$, and real source $s$,

\[
\boxed{
\left\langle e^{s e\cdot q_x}\right\rangle_\beta
\leq \exp\left(\frac{v_*s^2}{2}+m_*|s|\right).
}
\tag{4}
\]

In particular,

\[
\boxed{
\langle |q_x|^6\rangle_\beta
\leq720e^{3/2}d^3(m_*+\sqrt{v_*})^6.
}
\tag{5}
\]

Neither bound assumes translation invariance. Its constants are independent of spatial volume, internal Hilbert-space dimension, and $\|K\|$. They are polynomial in rank when $d$, $F$, and $g$ are polynomially bounded at fixed positive $u$ and fixed $\beta$.

## Gaussian source identity

Write $H_B=p^2+q^{\mathsf T}(A\otimes I_d)q$. Its periodic imaginary-time Gaussian covariance is

\[
C(\tau)=\frac12A^{-1/2}
\frac{\cosh[(\beta-2|\tau|)A^{1/2}]}{\sinh(\beta A^{1/2})},
\qquad 0\leq|\tau|\leq\beta,
\tag{6}
\]

with periodic interpretation. Equivalently, it is the integral kernel of

\[
\left(-\frac12\partial_\tau^2+2A\right)^{-1}
\tag{7}
\]

on the time circle. In particular,

\[
C_{xx}(0)\leq v_*.
\tag{8}
\]

The source $s e\cdot q_x(0)$ shifts the Gaussian path by

\[
\phi_y(\tau)=sC_{yx}(\tau)e.
\]

The interaction $W(q)=K+g\sum_yq_y\cdot F_y$ is affine in the bosons. Consequently its shift adds the bounded, time-dependent internal perturbation

\[
B_s(\tau)=g\sum_y\phi_y(\tau)\cdot F_y.
\tag{9}
\]

Gaussian completion of the square gives the exact identity

\[
\left\langle e^{s e\cdot q_x}\right\rangle_\beta
=e^{s^2C_{xx}(0)/2}
\frac{\operatorname{Tr}\mathcal T
\exp[-\int_0^\beta(H+B_s(\tau))\,d\tau]}{Z(H)}.
\tag{10}
\]

One can justify (10) without introducing a positive internal path measure. At a finite Trotter mesh, the bosonic heat kernels define the joint Gaussian distribution of the sampled free periodic oscillator path. Its covariance is $C(\tau_i-\tau_j)$. Completing the square shifts every sampled coordinate by $sC(\tau_j)e_x\otimes e$, and changes each internal factor from $e^{-\epsilon W(q_j)}$ to $e^{-\epsilon[W(q_j)+B_s(\tau_j)]}$. The matrix product is kept intact. The Gaussian covariance factor is exactly $e^{s^2C_{xx}(0)/2}$. Taking the Trotter limit yields the ordered full-Hamiltonian trace in (10). Finite-volume Gaussian domination by a linear exponential justifies the source integrals and their limit. The covariance shift belongs to the periodic Cameron–Martin space, including its harmless derivative jump at the insertion time.

Equation (10) is an equality of integrated traces. It makes no pointwise comparison between a signed internal path weight and its perturbed version.

## Full-trace bound

For any bounded Hermitian time-dependent perturbation $B(\tau)$, the ordered trace obeys

\[
\left|\operatorname{Tr}\mathcal T
\exp[-\int_0^\beta(H+B(\tau))\,d\tau]\right|
\leq Z(H)\exp\left[\int_0^\beta\|B(\tau)\|\,d\tau\right].
\tag{11}
\]

Indeed, for a piecewise-constant approximation with interval lengths $t_j>0$ summing to $\beta$, Schatten Hölder gives

\[
\begin{aligned}
\left|\operatorname{Tr}\prod_j e^{-t_j(H+B_j)}\right|
&\leq\prod_j\left\|e^{-t_j(H+B_j)}\right\|_{\beta/t_j}\\
&=\prod_j[\operatorname{Tr}e^{-\beta(H+B_j)}]^{t_j/\beta}\\
&\leq Z(H)\exp\left(\sum_jt_j\|B_j\|\right).
\end{aligned}
\tag{12}
\]

The last step follows from eigenvalue min–max comparison under a bounded Hermitian perturbation. It does not require the exponential to be operator-monotone. Taking the ordered-product limit proves (11). Crucially, the denominator canceled in (11) is the partition function of the full interacting Hamiltonian $H$, including $K$ and the noncommuting linear force.

Because $L$ is a graph Laplacian with nonnegative edge weights, the heat semigroup of $A$ preserves entrywise positivity. The time-circle heat kernel is also positive, so the resolvent representation (7) gives

\[
C_{yx}(\tau)\geq0,
\qquad
\sum_y\int_0^\beta C_{yx}(\tau)\,d\tau
=\frac12\sum_y(A^{-1})_{yx}=\frac1{2u}.
\tag{13}
\]

Equations (2), (9), and (13) imply

\[
\int_0^\beta\|B_s(\tau)\|\,d\tau
\leq\frac{|s||g|F}{2u}=m_*|s|.
\tag{14}
\]

Combining (8), (10), (11), and (14) proves (4).

## Sixth moment

Applying (4) at sources $s$ and $-s$ gives, for $s>0$,

\[
\langle\cosh(s e\cdot q_x)\rangle_\beta
\leq e^{v_*s^2/2+m_*s}.
\]

Since $\cosh t\geq t^6/6!$,

\[
\langle(e\cdot q_x)^6\rangle_\beta
\leq720s^{-6}e^{v_*s^2/2+m_*s}.
\tag{15}
\]

Choose $s=(m_*+\sqrt{v_*})^{-1}$. The exponent is at most $3/2$, giving a directional sixth-moment bound. Finally, the pointwise inequality

\[
|q_x|^6=\left(\sum_{a=1}^d(q_x^a)^2\right)^3
\leq d^2\sum_{a=1}^d(q_x^a)^6
\]

proves (5). The constants were chosen for a simple polynomial bound, rather than optimized.

## Boundary of the result

The proof admits arbitrary noncommuting internal forces and hopping because source shifting changes the interaction by a bounded operator. It does not establish the corresponding estimate after adding a scalar quartic $V_4(q)\geq0$. In that case the shift introduces

\[
V_4(q+\phi)-V_4(q),
\]

which generally has an unbounded negative cubic component. Even for $V_4(q)=q^4$ and a nonzero constant shift $h$, the difference $4hq^3+6h^2q^2+4h^3q+h^4$ is unbounded below in one direction. Nonnegativity or radial homogeneity of $V_4$ does not make this difference bounded. Dropping $V_4$ from a normalized Gibbs expectation is not a justified monotonicity step.

The graph covariance argument also assumes a fixed scalar quadratic form $A\otimes I_d$. Dynamical gauge links make the transported gradient operator depend on quantum gauge coordinates and destroy the Gaussian factorization used here. No Gauss-projected version of (10) is asserted: the unconstrained Gaussian completion alone does not establish an identity for a constrained trace.

The constants in (3) diverge as $u\downarrow0$. Thus this theorem removes spatial volume from the local sixth-moment estimate for a genuine noncommuting harmonic comparison model at fixed mass. It is not an existence theorem for a thermodynamic Gibbs limit. The quartic gauge–Yukawa local sixth moment, ultraviolet composite normalization, and prescribed SYM flat limit remain unresolved.
