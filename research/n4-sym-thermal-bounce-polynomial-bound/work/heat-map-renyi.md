# The energy-to-local-Rényi map

The known conformal modular contraction does not by itself establish a Rényi upper bound for an arbitrary energy-damped global vector. The stronger assertion has a precise dual formulation as a two-sided energy-damping map on local weighted $L^p$ observables. This note identifies that map, distinguishes it from the standard nuclearity embeddings, and computes the extensive cost of a direct canonical Gibbs mixture even if the stronger map were available.

No theorem establishing the stronger map for interacting four-dimensional SYM was located in the primary-source pass described below. This is not a proof that the map fails in a particular CFT.

For free conformal scalars, the full map is now proved in [bosonic-ou-transfer.md](bosonic-ou-transfer.md). The subsequent [finite-collar comparison](collar-gibbs-comparison.md) and [analytic thermal preparation](analytic-thermal-preparation.md) address the distinct preparation step. The latter gives an explicit approximate free thermal preparation with an $O(m)$ energy-and-comparison budget at fixed parameters; [thermal-reference-transfer.md](thermal-reference-transfer.md) supplies the precise reference-change inequality. The global canonical-mixture loss computed below remains valid for that particular mixture and is not used in the new preparation.

## An exact equivalent map criterion

Let $\mathcal M=\mathcal A(B_R)$ act on the vacuum Hilbert space, let $\omega$ be the faithful local vacuum restriction, and let $H\geq0$ be the global Hamiltonian. Work first in a finite type-I regulator with local vacuum density $\sigma$. For $q>1$ put

\[
p=\frac q{q-1},\qquad \gamma=\frac1p,
\qquad
\|A\|_{p,\omega}^{\rm obs}
=\|\sigma^{1/(2p)}A\sigma^{1/(2p)}\|_p.
\tag{1}
\]

For $\xi$ in the global Hilbert space, the unnormalized vector functional

\[
\varphi_{b,\xi}(A)=\langle e^{-bH}\xi,Ae^{-bH}\xi\rangle
\]

has local weighted norm

\[
\|\varphi_{b,\xi}\|_{q,\omega}
=\|\sigma^{-\gamma/2}\rho_{b,\xi}\sigma^{-\gamma/2}\|_q,
\tag{2}
\]

where $\rho_{b,\xi}$ is its unnormalized local density. For a normalized state this norm is $\exp[\gamma\widetilde D_q]$.

Positive-cone Schatten duality proves the equivalence

\[
\boxed{
\|\varphi_{b,\xi}\|_{q,\omega}\leq C\|\xi\|^2
\quad\text{for every }\xi
}
\tag{3}
\]

if and only if

\[
\boxed{
\|e^{-bH}Ae^{-bH}\|_\infty
\leq C\|A\|_{p,\omega}^{\rm obs}
\quad\text{for every bounded }A\in\mathcal M_+.
}
\tag{4}
\]

Indeed, the norm in (2) is the supremum of $\varphi_{b,\xi}(A)$ over positive $A$ with observable norm at most one. Taking the supremum over unit vectors $\xi$ then gives the operator norm in (4), and the argument reverses. The same criterion can be expressed intrinsically using the dual Haagerup/Kosaki weighted $L^p$ spaces in [Berta, Scholz and Tomamichel, arXiv:1608.05317](https://arxiv.org/abs/1608.05317), with the usual domain closures for unbounded sandwiches.

Thus the missing assertion is a bounded map

\[
A\longmapsto e^{-bH}Ae^{-bH}:
L^p(\mathcal M,\omega)_{\rm obs}\longrightarrow\mathcal B(\mathcal H).
\tag{5}
\]

This is stronger than the automatic estimate with $\|A\|_\infty$ on the right. For $A\geq0$, $\|A\|_{p,\omega}^{\rm obs}\leq\|A\|_\infty$; the stronger norm tests local effects having very small vacuum weight.

If (3) holds and a normalized global vector $\psi$ belongs to $\operatorname{Dom}e^{bH}$, take $\xi=e^{bH}\psi$. It yields the concrete conditional consequence

\[
\boxed{
\widetilde D_q^B(\psi\Vert\omega)
\leq\frac1\gamma
\left[\log C+\log\langle\psi,e^{2bH}\psi\rangle\right].
}
\tag{6}
\]

For a spectrally energy-bounded vector $\psi\in P(E)\mathcal H$, the last logarithm is at most $2bE$. A finite mean energy alone does not imply the exponential-energy domain in (6).

## Why the existing modular estimate has a different target

In a finite standard representation, identify a global vector $\psi$ with a Hilbert–Schmidt coefficient matrix $C_\psi$ and identify the vacuum with $\sigma^{1/2}$. The vector's local density is $C_\psi C_\psi^*$. Therefore

\[
\exp[\gamma\widetilde D_q^B(\psi\Vert\omega)]
=\|\sigma^{-\gamma/2}C_\psi\|_{2q}^2.
\tag{7}
\]

By contrast, the full vacuum modular operator acts by left and inverse right multiplication. At $a=\gamma/2$,

\[
\|\Delta_B^{-a}\psi\|^2
=\|\sigma^{-\gamma/2}C_\psi\sigma^{\gamma/2}\|_2^2.
\tag{8}
\]

The known contraction $\|\Delta_B^{-a}e^{-bH}\|\leq1$ controls (8). The extra right factor in (8) cannot be discarded to obtain (7). Equivalently, the inverse right multiplication needed to do so is unbounded when the vacuum density has eigenvalues tending to zero.

A Schatten bound on $\Delta_B^{-a}e^{-bH}$ as an operator on the global Hilbert space does not repair this factorization by itself. It controls singular values of that Hilbert-space operator, whereas (7) concerns the Schatten norm of the coefficient matrix of its output after inverse right multiplication. A further range estimate into precisely the weighted target in (5) is required. This is the same distinction expressed abstractly by the relative-modular supremum in [local-modular-renyi.md](local-modular-renyi.md).

## What the nuclearity embedding actually gives

[Buchholz, D'Antoni and Longo, math-ph/0603083v2, section 5.1](https://arxiv.org/html/math-ph/0603083v2#S5.SS1) studies the canonical embeddings

\[
L^\infty(M)\longrightarrow L^2(M)\longrightarrow L^1(M)
\]

and their restrictions associated with an inclusion $N\subset M$. In a finite standard representation these maps have the form

\[
A\longmapsto\sigma^{1/4}A\sigma^{1/4},
\qquad
X\longmapsto\sigma^{1/4}X\sigma^{1/4}.
\tag{9}
\]

The first is the modular-localization map $A\mapsto\Delta_M^{1/4}A\Omega$. The second takes a Hilbert–Schmidt vector linearly into a normal functional. It does not take a vector coefficient matrix $C$ into the density $CC^*$ with the inverse weights in (7). Their Proposition 5.3 factors the operator-norm-to-Hilbert map through the $L^2$ inclusion $\Delta_M^{1/4}\Delta_N^{-1/4}$, giving modular nuclearity and split consequences. It does not state (4).

Similarly, the Buchholz–Wichmann map is

\[
A\in\mathcal A(B_R)\longmapsto e^{-bH}A\Omega,
\tag{10}
\]

with the operator norm on its domain. Its adjoint produces functionals with one arbitrary vector leg and one vacuum leg. The functional in (3) has two arbitrary energy-damped vector legs.

The strengthened modular $\ell^p$ conditions of [Lechner and Sanders, arXiv:1511.09027, Definition 2.4](https://arxiv.org/html/1511.09027#S2.SS1) require stronger approximation-number decay for maps $A\mapsto\Delta_{O,\omega}^{\alpha}A\Omega_\omega$ between nested local regions. Their free-field theorem covers quasifree Hadamard states, and their condition is stable under mixtures. The paper explicitly leaves detailed dependence on geometry and the parameters as extra quantitative conditions. Its $\ell^p$ exponent concerns approximation numbers; it is not the local weighted state-space exponent $q$ in (2). No stated result identifies its map with (5).

Consequently, the proposed composition of standard $L^{2,1}$ nuclearity and the conformal character does not establish (3). The precise unproved step is the change from a linear map with a vacuum leg to the two-sided local weighted estimate (4), not the existence of a split inclusion or the finiteness of a character.

## A direct canonical mixture would still cost a partition ratio

Even if (3) were proved, its immediate application to the global canonical mixture has another limitation. At a finite spatial-volume regulator, let

\[
\rho_\beta=\frac{e^{-\beta H}}{Z(\beta)},\qquad \beta>2b.
\]

Write

\[
\rho_\beta=e^{-bH}
\left[\frac{e^{-(\beta-2b)H}}{Z(\beta)}\right]
e^{-bH}.
\]

Decomposing the middle positive trace-class operator into vector states and using the weighted-$L^q$ triangle inequality gives

\[
\boxed{
\exp[\gamma\widetilde D_q^B(\rho_\beta\Vert\omega)]
\leq C\frac{Z(\beta-2b)}{Z(\beta)}.
}
\tag{11}
\]

This is the exact normalization cost of the elementary canonical-mixture route. It is not generally volume uniform.

For $m$ free real conformal scalars on a three-sphere of radius $L$, with vacuum energy subtracted,

\[
Z_L(\beta)=\prod_{n\geq1}(1-e^{-\beta n/L})^{-mn^2},
\qquad
\log Z_L(\beta)\sim\frac{m\pi^4L^3}{45\beta^3}
\quad(L/\beta\to\infty).
\tag{12}
\]

Hence, for fixed $b>0$ and $\beta>2b$,

\[
\log\frac{Z_L(\beta-2b)}{Z_L(\beta)}
\sim\frac{m\pi^4L^3}{45}
\left[(\beta-2b)^{-3}-\beta^{-3}\right].
\tag{13}
\]

The right side diverges in the local sphere-to-flat limit, although the actual local free thermal Rényi bound in [free-local-renyi-upper.md](free-local-renyi-upper.md) is finite. Thus (13) diagnoses a loss in the global energy mixture estimate, not a divergence of the desired local quantity.

The conformally confining Hamiltonian proposed for a different infrared regulator has exactly the same ratio problem. Let $P$ be the Minkowski Hamiltonian and $C=K_0$ the positive special-conformal generator, and set

\[
H_\epsilon=P+\epsilon^2C\simeq2\epsilon D,
\qquad
\chi_N(s)=\operatorname{Tr}e^{-sD}.
\tag{14}
\]

The equivalence is by a unitary dilation in the time-axis conformal subgroup. Applying the same mixture argument with $H_\epsilon$ gives

\[
\frac{Z_\epsilon(\beta-2b)}{Z_\epsilon(\beta)}
=\frac{\chi_N(2\epsilon(\beta-2b))}{\chi_N(2\epsilon\beta)}.
\tag{15}
\]

Whenever $\log\chi_N(s)\sim f_Ns^{-3}$ with $f_N>0$, as in the exact four-dimensional free-scalar example, the logarithm of (15) is

\[
f_N(2\epsilon)^{-3}
\left[(\beta-2b)^{-3}-\beta^{-3}\right](1+o(1)).
\tag{16}
\]

It diverges for every fixed $b>0$ as the confinement is removed. Equation (16) is conditional on the stated character asymptotic in a general interacting theory, and exact in its applicable free-CFT benchmark; no uniform SYM character estimate is assumed. Choosing a small rank-dependent local radius $R_N$ and damping $b_N>0$ does not remove this divergence, because the infrared limit is taken first at each fixed $N$. Letting $b$ or the Rényi order collapse with the infrared regulator would be a different limiting statement requiring a new argument.

To use this strategy for problem 117, a successful theorem would need both the map estimate (4) and a local thermal construction or comparison avoiding the extensive ratio (11). The ball may shrink with rank, but the prescribed flat limit occurs at each fixed rank; a fixed positive damping parameter at that rank does not suppress the $L^3$ cost in (13).
