# Boundary resolvents for a full harmonic interval

For a massive scalar on a line, the thermal covariance difference between the infinite line and a Dirichlet outer interval has an exact positive rank-two decomposition at each Matsubara frequency. Restricted to a strictly smaller inner interval, this proves a trace-class bound for the **full relative covariance correction**, with constants uniform in the exterior volume and the lattice spacing. Polynomial approximation in the collar also gives exponential singular-value tails after relative covariance normalization.

These estimates control the full inner phase space, unlike the central-oscillator theorem in [harmonic-collar-comparison.md](harmonic-collar-comparison.md). They do not yet establish a fixed-order Rényi comparison: exponential singular-value decay does not determine alignment with the reference state's almost-pure Williamson modes. The remaining modular-weighted condition is kept separate in [continuum-region-collar.md](continuum-region-collar.md).

## Continuum setup

Let $I=(-R,R)$ and $J=(-L,L)$, where $L\geq R+\delta$, $R,\delta>0$. Fix mass $m>0$ and inverse temperature $\beta>0$. On the outer interval, put

\[
h_J=\sqrt{-\partial_x^2+m^2}
\]

with Dirichlet boundary conditions. The normalized thermal state's position and momentum covariances are

\[
X_J=\frac12h_J^{-1}\coth(\beta h_J/2),
\qquad
P_J=\frac12h_J\coth(\beta h_J/2).
\tag{1}
\]

Let $X_\sigma,P_\sigma$ denote their compressions to $I$. Let $X_\rho,P_\rho$ be the corresponding compressions of the infinite-line covariances. The momentum compressions are understood as quadratic forms on compactly supported test functions and then by closure. There are no mixed position-momentum covariances.

Set

\[
\nu_n=\frac{2\pi n}{\beta},\qquad
\kappa_n=\sqrt{m^2+\nu_n^2},\qquad n\in\mathbb Z.
\tag{2}
\]

The scalar Matsubara expansion gives, in positive form order,

\[
X_J=\frac1\beta\sum_{n\in\mathbb Z}
(-\partial_x^2+\kappa_n^2)^{-1}_J.
\tag{3}
\]

Although the individual momentum covariance is unbounded in the continuum, its boundary difference below is a bounded trace-class operator.

## Exact boundary decomposition

The infinite-line resolvent kernel at mass $\kappa>0$ is

\[
G_\infty(x,y;\kappa)=\frac{e^{-\kappa|x-y|}}{2\kappa}.
\]

Subtracting the Dirichlet Green function on $J$ gives

\[
\boxed{
D_\kappa(x,y):=G_\infty(x,y;\kappa)-G_J(x,y;\kappa)
=\frac{\cosh(\kappa x)\cosh(\kappa y)}{\kappa(e^{2\kappa L}+1)}
+\frac{\sinh(\kappa x)\sinh(\kappa y)}{\kappa(e^{2\kappa L}-1)}.
}
\tag{4}
\]

Both sides solve the homogeneous resolvent equation in each interior variable; their values at $x=\pm L$ agree, which proves (4) by uniqueness of the Dirichlet problem. On $L^2(I)$, $D_\kappa$ is positive and has rank at most two.

Since $(-\partial_x^2+m^2)D_{\kappa_n}=-\nu_n^2D_{\kappa_n}$ in the interior, the signed covariance differences are

\[
\boxed{
\Delta X:=X_\rho-X_\sigma
=\frac1\beta\sum_{n\in\mathbb Z}D_{\kappa_n}\geq0,
\qquad
\Delta P:=P_\rho-P_\sigma
=-\frac1\beta\sum_{n\in\mathbb Z}\nu_n^2D_{\kappa_n}\leq0.
}
\tag{5}
\]

Thus the full phase-space correction is signed. It cannot be replaced by a positive displacement covariance without an additional construction.

Put $d_L=1-e^{-2mL}>0$. Direct integration of the two rank-one terms gives

\[
\operatorname{Tr}_I D_\kappa
=\frac{e^{2\kappa L}\sinh(2\kappa R)-2\kappa R}
{\kappa^2(e^{4\kappa L}-1)}
\leq\frac{e^{-2\kappa\delta}}{2d_L\kappa^2}.
\tag{6}
\]

Equations (5)–(6) prove ordinary trace-class convergence of both differences. Matsubara truncation at $|n|\leq N$ has rank at most $2(N+1)$ in each block; the trace remainder has exponential frequency decay. This first statement alone does not address inverse reference-covariance weights.

## Relative position trace from a collar extension

The required position normalization involves the unbounded inverse of $X_\sigma$. Extending an inner test vector by zero gives a spurious boundary singularity. The available collar gives a different extension with a controlled energy form.

For any $f\in L^2(I)$, any extension $g$ to $J$ satisfying $g|_I=f$ and lying in the form domain of $X_J^{-1}$ obeys

\[
\boxed{
\langle f,X_\sigma^{-1}f\rangle
\leq\langle g,X_J^{-1}g\rangle
\leq2\langle g,h_Jg\rangle.
}
\tag{7}
\]

The first inequality follows directly from weighted Cauchy–Schwarz: for every inner vector $v$,

\[
|\langle f,v\rangle|^2
=|\langle g,v\rangle_J|^2
\leq\langle g,X_J^{-1}g\rangle\langle v,X_\sigma v\rangle.
\]

The variational characterization of the inverse form gives (7). The second inequality uses $X_J^{-1}=2h_J\tanh(\beta h_J/2)\leq2h_J$. This proof also establishes that the selected $f$ belongs to the inverse form domain.

Choose a real Lipschitz cutoff $\chi$ equal to one on $I$, vanishing for $|x|\geq R+\delta/2$, with $|\chi'|\leq2/\delta$. Apply (7) to the two profiles $f_e(x)=\cosh(\kappa x)$ and $f_o(x)=\sinh(\kappa x)$, extended by $g_e=\chi f_e$ and $g_o=\chi f_o$. The elementary operator inequality

\[
h_J\leq\frac{h_J^2+\kappa^2}{2\kappa}
\]

and $f_e^2+f_o^2=\cosh(2\kappa x)$ give

\[
\sum_{v=e,o}\langle f_v,X_\sigma^{-1}f_v\rangle
\leq
\left(2+\frac4{\delta^2\kappa^2}\right)
e^{2\kappa(R+\delta/2)}.
\tag{8}
\]

For example, the sum of the derivative squares of $\chi f_e,\chi f_o$ is at most $2[(\chi')^2+\kappa^2\chi^2]\cosh(2\kappa x)$. Integrating this bound proves (8).

Using the larger coefficient in (4) now gives the relative estimate

\[
\boxed{
\operatorname{Tr}\!\left[X_\sigma^{-1/2}D_\kappa X_\sigma^{-1/2}\right]
\leq
\frac{2+4/(\delta^2\kappa^2)}{d_L\kappa}e^{-\delta\kappa}.
}
\tag{9}
\]

This proves more than a formal estimate: each profile lies in the necessary inverse form domain, and the positive rank-two operators on the left have a trace-norm summable Matsubara expansion.

## Full relative trace bound

The reference momentum covariance satisfies $P_\sigma\geq mI/2$. Therefore

\[
\operatorname{Tr}\!\left[P_\sigma^{-1/2}D_\kappa P_\sigma^{-1/2}\right]
\leq\frac{e^{-2\delta\kappa}}{m d_L\kappa^2}.
\tag{10}
\]

With

\[
V_\sigma=\begin{pmatrix}X_\sigma&0\\0&P_\sigma\end{pmatrix},
\qquad
\mathcal R=V_\sigma^{-1/2}(V_\rho-V_\sigma)V_\sigma^{-1/2},
\]

equations (5), (9), and (10) prove

\[
\boxed{
\|\mathcal R\|_1\leq
\frac1{\beta d_L}\sum_{n\in\mathbb Z}
\left[
\frac{2+4/(\delta^2\kappa_n^2)}{\kappa_n}e^{-\delta\kappa_n}
+\frac{\nu_n^2}{m\kappa_n^2}e^{-2\delta\kappa_n}
\right]<\infty.
}
\tag{11}
\]

The trace norm is the sum of the traces of the positive position block and the negative momentum block. The constants depend on $m,\beta,R,\delta$ but not on an exterior volume. Replacing the infinite target line by any larger Dirichlet interval only decreases the positive resolvent differences, so the same bound applies uniformly to that finite exterior.

For independent scalar copies the relative operators are direct sums, and (11) is additive in the number of copies.

## Lattice normalization and uniformity

The lattice statement requires the physical canonical scaling. Starting with the variables of [harmonic-collar-comparison.md](harmonic-collar-comparison.md), set $Q_j=\sqrt a\,q_j$ and $P_j=p_j/\sqrt a$. The Hamiltonian becomes

\[
H_a=\frac12(P^{\mathsf T}P+Q^{\mathsf T}h_a^2Q),
\qquad
h_a^2=m^2I+a^{-2}(2I-\mathsf A).
\tag{12}
\]

Let the inner sites obey $|ja|\leq R$ and let the outer Dirichlet boundary lie at $L_a=Ja\geq R+\delta$. At Matsubara frequency $\nu_n$, define

\[
E_a(\kappa_n)=\frac2a\operatorname{arsinh}\frac{a\kappa_n}{2},
\qquad \eta_n=aE_a(\kappa_n).
\tag{13}
\]

The exact discrete analogue of (4), for the physical resolvent $(h_a^2+\nu_n^2)^{-1}$, is

\[
D_{a,n}(i,j)=\frac{a^2}{\sinh\eta_n}
\left[
\frac{\cosh(\eta_n i)\cosh(\eta_n j)}{e^{2J\eta_n}+1}
+\frac{\sinh(\eta_n i)\sinh(\eta_n j)}{e^{2J\eta_n}-1}
\right].
\tag{14}
\]

Using vectors with components $\sqrt a\cosh(E_a(\kappa_n)ja)$ and $\sqrt a\sinh(E_a(\kappa_n)ja)$, the coefficients in this rank-two decomposition are

\[
\frac{a}{\sinh\eta_n}\frac1{e^{2L_aE_a(\kappa_n)}\pm1},
\qquad
\frac{a}{\sinh\eta_n}
=\frac1{\kappa_n\sqrt{1+a^2\kappa_n^2/4}}\leq\frac1{\kappa_n}.
\tag{15}
\]

The covariance differences retain the exact signed sums (5), with $D_\kappa$ replaced by $D_{a,n}$. Formula (7) is a finite-matrix inequality on the lattice and applies with the same smooth collar extensions sampled on the grid.

Here is one convenient uniform majorant. Assume

\[
0<a\leq a_0:=\min\{m^{-1},\delta/8\},\qquad
d_0=1-e^{-2c_0m(R+\delta)},\qquad
c_0=2\operatorname{arsinh}(1/2),\qquad B_0=2R+2\delta.
\tag{16}
\]

Take the cutoff to vanish by $R+\delta/4$, so $|\chi'|\leq4/\delta$. Its sampled finite differences involve points no farther than $R+\delta/2$. Bounding the discrete derivative energy by the corresponding supremum of the continuous derivative gives

\[
\boxed{
\|\mathcal R_a\|_1\leq
\frac{B_0}{\beta d_0}\sum_{n\in\mathbb Z}
\left[
\left(4+\frac{32}{\delta^2\kappa_n^2}\right)e^{-\delta E_a(\kappa_n)}
+\frac{2\nu_n^2}{m\kappa_n}e^{-2\delta E_a(\kappa_n)}
\right].
}
\tag{17}
\]

To check the first term, the sum of the two extension norms is at most $B_0e^{2E_a(R+\delta/4)}$, and their discrete gradient energy is at most $2B_0(\kappa_n^2+16/\delta^2)e^{2E_a(R+\delta/2)}$. Apply $h_a\leq(h_a^2+\kappa_n^2)/(2\kappa_n)$, then (15). The second term follows from $P_{\sigma,a}\geq mI/2$ and the same bound on the unweighted rank-two norm. Constants in (17) are deliberately coarse.

The function $E_a(\kappa)$ decreases as $a$ increases. Thus the right side of (17) is bounded by replacing $E_a$ with $E_{a_0}$. At large $\kappa$,

\[
e^{-\delta E_{a_0}(\kappa)}=O(\kappa^{-2\delta/a_0}),
\qquad \frac{2\delta}{a_0}\geq16.
\tag{18}
\]

Both series in (17) are therefore summable uniformly in $a$. This proves a full-inner-phase-space relative trace bound before the ultraviolet limit, with no hidden factor proportional to the number of inner sites. Equations (14)–(15) converge to (4) in the physical kernel normalization as $a\downarrow0$.

## Exponential singular-value approximation

The uniform trace statement can be strengthened without identifying the reference modular eigenvectors. Let

\[
R_1=R+\delta/4,\qquad R_2=R+\delta/2,
\qquad
\rho+\rho^{-1}=2R_2/R_1,\quad\rho>1,
\]

and fix any $1<\widehat\rho<\rho$. The Bernstein ellipse of parameter $\rho$ around $[-R_1,R_1]$ has real semiaxis $R_2$. The two entire profiles $f(z)=\cosh(Ez),\sinh(Ez)$ have modulus at most $e^{ER_2}$ on this ellipse.

Their degree-$N$ Chebyshev truncations $p_N$ therefore satisfy

\[
\sup_{[-R_1,R_1]}|f-p_N|
+\sup_{[-R_1,R_1]}|(f-p_N)'|
\leq C_{R_1,\rho,\widehat\rho}
\widehat\rho^{-N}e^{ER_2}.
\tag{19}
\]

This follows directly by writing the Chebyshev coefficients as Laurent coefficients under $z=R_1(w+w^{-1})/2$: their absolute values are at most $2e^{ER_2}\rho^{-j}$. On the real interval $|T_j'|\leq j^2/R_1$, and $\sum_{j>N}j^2\rho^{-j}\leq C\widehat\rho^{-N}$. Thus the derivative estimate does not assume a spectral theorem about the reference covariance.

Extend $f-p_N$ by the same cutoff supported in $[-R_1,R_1]$. Equation (7), together with

\[
2h\leq mI+m^{-1}h^2,
\]

bounds its inverse-position-covariance norm by a constant times the square of the right side of (19). The inverse-momentum-covariance norm is bounded by $2/m$ times its ordinary squared norm. The identical argument works for sampled polynomials on the lattice: the discrete gradient is bounded by the continuous derivative supremum, and the sampled support length is bounded uniformly by (16).

The corresponding rank-two coefficients contribute $e^{-2L_aE}/\kappa$. Since $L_a-R_2\geq\delta/2$, the squared approximation error is summable with the remaining factor $e^{-\delta E_a(\kappa)}$. For the position block, all approximating vectors lie in

\[
\operatorname{span}\{X_{\sigma,a}^{-1/2}x^j:0\leq j\leq N\};
\]

for the momentum block use $P_{\sigma,a}^{-1/2}x^j$. These inverse forms exist by the collar extension. Each span has dimension at most $N+1$, regardless of the number of lattice sites.

Let $s_j(\mathcal R_a)$ denote the decreasing singular values. Taking the orthogonal projections onto these two spans and using the positive rank-one expansions proves

\[
\boxed{
\sum_{j>2(N+1)}s_j(\mathcal R_a)
\leq C\widehat\rho^{-2N},
\qquad N\geq0,
}
\tag{20}
\]

where $C$ depends on $m,\beta,R,\delta,\widehat\rho$ but is uniform for $0<a\leq a_0$, exterior volume, and the continuum limit. For instance, a permissible constant is bounded by the extension constants in (19) times

\[
\frac1{\beta d_0}\sum_{n\in\mathbb Z}
\frac{1+\nu_n^2}{\kappa_n}e^{-\delta E_{a_0}(\kappa_n)},
\]

with the necessary powers of $m,R_1,\delta$ supplied by the two extension norms. This series is finite by (18). The best rank-$2(N+1)$ trace remainder is at most the remainder for the displayed projections, which proves (20).

In the continuum alone, the simpler Matsubara truncation and (9)–(10) also give exponential singular-value tails, with rate proportional to $\delta/\beta$. The polynomial approximation establishes uniformity through the lattice ultraviolet limit rather than extrapolating that continuum rate to arbitrarily large lattice Matsubara frequencies.

## What is still missing for Rényi control

Equations (11), (17), and (20) prove the unweighted relative trace-class ingredient for the entire inner interval. They preserve the opposite signs of the position and momentum corrections, and they retain the shared vacuum singularity of the two states. These are stronger than ordinary covariance convergence or a finite-mode cutoff calculation.

The finite-order Gaussian trace additionally weights the correction by functions of the reference Williamson thermal parameters. The smallest reference mixing margins tend to zero as the number of inner modes grows. A small singular-value tail for $\mathcal R_a$ does not by itself compare its eigenvectors to those nearly pure directions: a compact perturbation can have fast singular-value decay and still be concentrated on much smaller reference margins. No substitution of (20) for that signed modular-weighted estimate is justified here.

Thus this note closes the relative covariance trace and approximation problem while leaving a precise alignment problem for the powered Gaussian covariance. The estimate needed to finish the full fixed-order local Rényi comparison is recorded separately in [continuum-region-collar.md](continuum-region-collar.md). The derivation above is new work in this unit and remains subject to independent mathematical review.
