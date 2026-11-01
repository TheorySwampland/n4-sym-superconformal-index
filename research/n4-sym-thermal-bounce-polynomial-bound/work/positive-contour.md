# Positive contour and modular estimate

This route asks whether positivity of a thermal trace can directly bound the prescribed continuation in [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md). The elementary analysis below identifies the missing inverse-density moment. It does not prove that every possible dynamical reformulation must fail, and it gives no counterexample in N=4 SYM.

## Thermal trace

First impose a finite-dimensional regulator, so that all operator products and analytic continuations exist without domain questions. Set $\rho=e^{-\beta\mathcal H}/Z$ and take $O=O^\dagger$. In dimensionless time,

\[
G(\beta z)=\operatorname{Tr}\!\left(\rho^{1-z}O\rho^zO\right)
=\sum_{m,n}\rho_m^{1-z}\rho_n^z|O_{mn}|^2.
\tag{1}
\]

For $z=x+iy$, positivity gives

\[
|G(\beta(x+iy))|\leq G(\beta x).
\tag{2}
\]

In the physical strip $0\leq x\leq1$, positive powers of the density matrix make Hölder interpolation applicable. At the requested endpoint, however, $x=-1/2$, and (1) contains

\[
\rho^{3/2-iy}O\rho^{-1/2+iy}O.
\]

If the right side of (2) exists, its controlling norm is exactly

\[
G(-\beta/2)
=\left\|\rho^{3/4}O\rho^{-1/4}\right\|_2^2.
\tag{3}
\]

This norm weights transitions into small-probability energy states by an inverse density factor. Neither $\|O\|$ nor its ordinary thermal moments bound it independently of the Hamiltonian spectrum.

The finite regulator must not be confused with the finite-rank CFT. Even at finite rank, a local CFT has arbitrarily high energies and the unsmeared local field is unbounded. The negative-time spectral sum in (3) can diverge although the OPE defines a finite analytically continued value. For example, the vacuum power-law spectral tail already makes a negative-real-time Laplace integral divergent. Applying (3) after removing the regulator would therefore demand an extra convergence and uniformity theorem. Analytic regularization of that divergent integral does not preserve its positive-norm interpretation automatically.

## A bounded-operator example

The obstruction is present even before local-field subtleties. Take

\[
\beta\mathcal H_E=\begin{pmatrix}0&0\\0&E\end{pmatrix},
\qquad
O=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad \|O\|=1.
\]

Its exact thermal two-point function is

\[
G_E(\beta z)=\frac{e^{-Ez}+e^{-E(1-z)}}{1+e^{-E}}.
\]

It satisfies the finite-dimensional KMS relation and is bounded in the physical strip by $G_E(0)=1$. Yet at $z_b=(-1+i)/2$,

\[
|G_E(\beta z_b)|
\geq\frac{e^{E/2}-e^{-3E/2}}{1+e^{-E}}
\sim e^{E/2}.
\]

Thus no inequality depending only on a rank-independent operator norm and positive Gibbs normalization can produce the desired bound for general systems. This is a two-level quantum-mechanical example, not a conformal model. It realizes the elementary spectral atom used in the more detailed [spectral obstruction](spectral-obstruction.md).

## Modular form

On Hilbert–Schmidt operators define $\Delta_\rho=L_\rho R_{\rho^{-1}}$, and let $v=O\rho^{1/2}$. Formula (1) becomes

\[
G(\beta z)=\langle v,\Delta_\rho^{1-z}v\rangle_{\rm HS}.
\]

The physical strip uses real modular powers between zero and one. The endpoint uses real power $3/2$. Its absolute spectral estimate requires

\[
\|\Delta_\rho^{3/4}v\|_2^2<\infty,
\]

with polynomial rank growth to be useful. Unitarity of $\Delta_\rho^{it}$ controls real modular flow; it does not control this positive real power. Replacing ordinary Hamiltonian notation by modular notation therefore leaves the extra moment exposed rather than removing it.

## Contour and conformal map

A conventional two-insertion thermal contour with nonnegative Euclidean evolution between insertions has segment lengths $\beta x$ and $\beta(1-x)$. Their nonnegativity imposes $0\leq x\leq1$. Adding real-time folds contributes unitary evolution but does not change this restriction on the net Euclidean segments. At $x=-1/2$, retaining the same ordering requires a negative segment. A KMS move can place an insertion on a positive segment only by changing its ordering and branch; it does not establish equality with the specified continuation along $\gamma$.

Allowing complex spatial displacements does not supply an immediate positive contour. The relativistic KMS tube has imaginary displacement in the intersection of a forward cone and the translated backward cone; its zero-spatial-displacement restriction is the ordinary thermal strip. [Bros and Buchholz](https://arxiv.org/abs/hep-th/9807099) establish this stronger several-variable analyticity under additional locality and state assumptions. Locality can connect ordering domains through spacelike configurations, but doing so neither identifies the selected winding around the coincident-point singularity nor gives a rank-uniform bound on that winding.

A real conformal transformation acts unitarily on the vacuum representation, while a complex transformation generally introduces nonunitary factors. The ordinary flat thermal state is not conformally invariant. Consequently, a transformation that makes the insertion geometry convenient also transforms the thermal state. Its norm or density relative to a vacuum reference becomes additional data. The radial-state construction in the supplied source makes this cost explicit through the thermal exterior state. Unitarity of $e^{i\theta D}$ in that construction bounds the overlap by state norms, but does not normalize the thermal exterior norm to one.

## Relative-state estimate

One might compare the thermal state with the vacuum state reduced to a ball. At a regulator where faithful density matrices $\rho_B$ and $\sigma_B$ exist, Cauchy–Schwarz gives, for any operator $A$ in its domain,

\[
|\operatorname{Tr}\rho_B A|
\leq
\left\|\sigma_B^{-1/4}\rho_B\sigma_B^{-1/4}\right\|_2
\left\|\sigma_B^{1/4}A\sigma_B^{1/4}\right\|_2
=e^{\widetilde D_2(\rho_B\Vert\sigma_B)/2}
\left\|\sigma_B^{1/4}A\sigma_B^{1/4}\right\|_2.
\tag{4}
\]

Here $\widetilde D_2$ is the sandwiched Rényi relative entropy of order two; its general definition and properties are given by [Müller-Lennert et al.](https://arxiv.org/abs/1306.3142v4). If the vacuum factor in (4) is polynomial in $c_N$, this estimate would need $\widetilde D_2=O(\log c_N)$ to yield a polynomial bound. Representing the selected continuation by such an operator $A$, and taking a continuum limit of (4), are additional tasks.

Ordinary relative entropy does not replace this Rényi estimate. For the commuting two-state distributions

\[
\sigma_N=(1-q_N,q_N),\qquad\rho_N=(1-p_N,p_N),
\qquad q_N=e^{-N^2},\quad p_N=e^{-N^2/3},
\]

direct calculation gives

\[
D(\rho_N\Vert\sigma_N)
=\frac{2N^2}{3}e^{-N^2/3}+O(e^{-N^2/3})\longrightarrow0,
\]

but

\[
\widetilde D_2(\rho_N\Vert\sigma_N)
=\log\!\left(\frac{(1-p_N)^2}{1-q_N}+\frac{p_N^2}{q_N}\right)
=\frac{N^2}{3}+o(1).
\]

Even a very small ordinary relative entropy therefore supplies no needed upper bound for the order-two overlap.

For a ball of radius $R$ in a four-dimensional CFT, the local vacuum modular Hamiltonian is

\[
K_B=2\pi\int_{|\mathbf x|<R}\frac{R^2-|\mathbf x|^2}{2R}
T_{00}(\mathbf x)\,d^3x+\text{constant}.
\]

This standard conformal result is derived by [Casini, Huerta and Myers](https://arxiv.org/abs/1102.0440v2). For homogeneous thermal energy density $e_N$ above vacuum,

\[
\Delta\langle K_B\rangle
=\frac{8\pi^2}{15}e_NR^4.
\]

The expected plasma scaling $e_N\sim c_N\beta^{-4}$ would put this modular-energy scale at order $c_N$ when $R/\beta$ is fixed, rather than order $\log c_N$. This observation is a scaling diagnostic, not an established estimate of $\widetilde D_2$ in SYM. Shrinking the ball with rank cannot directly fix the radial-cut construction: a sphere enclosing the pair at separation $r_b\beta$ must have $R>r_b\beta/2$.

## Outcome

The route does not produce a positive contour with a polynomial bound. It gives two precise alternative inputs that would be needed: a controlled inverse-density moment after justified continuation, or a logarithmic Rényi cost for an appropriate restricted state comparison. Unrestricted entropy or norm estimates can be exponentially expensive. Restricting to the probe-accessible algebra or spectral subspace may be more useful, but no such quantitative estimate has been established here. The cancellation-sensitive [Riesz criterion](riesz-bound.md) avoids demanding these stronger positive norms and remains a better candidate until new dynamical information is available.
