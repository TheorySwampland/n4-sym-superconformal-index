# A massless three-dimensional quantum collar

The full quantum collar comparison extends to the massless scalar in three spatial dimensions. For any fixed positive collar between two concentric cubes and any positive inverse temperature, the infinite-space thermal state and the thermal Dirichlet-cube reference have finite local sandwiched Rényi divergence at some fixed order above one. The bound concerns the entire field-and-momentum algebra of the inner cube, is uniform over its actual finite CCR restrictions, and adds over independent species.

The proof does not take a massless limit of the one-dimensional estimate. The [cube resolvent decomposition](massless-cube-resolvent.md) resolves the three-dimensional zero-frequency infrared integral and transverse multiplicity directly. A frequency-adapted tensor approximation below puts the resulting boundary profiles into a positive fractional power of the actual local thermal purity gap. The [fractional-power trace theorem](fractional-power-trace.md) then supplies the quantum trace estimate.

The derivation is new exploration and remains subject to independent mathematical review. It does not supply an interacting SYM comparison or determine problem 117.

## State and theorem

Fix

\[
0<R<L,\qquad \beta>0,
\qquad I=(-R,R)^3,\qquad J=(-L,L)^3.
\tag{1}
\]

Let $\rho_I$ be the restriction of the massless scalar thermal state on $\mathbb R^3$ to the full CCR algebra of compactly supported Cauchy data in $I$. Let $\sigma_I$ be the corresponding restriction of the normalized Dirichlet-cube thermal state on $J$. Its one-particle Hamiltonian is

\[
h_J=\sqrt{-\Delta_D},\qquad
h_J\geq h_0I,\qquad h_0=\frac{\sqrt3\pi}{2L}>0.
\tag{2}
\]

The covariances are

\[
X_J=\frac1{2h_J}\coth\frac{\beta h_J}{2},\qquad
P_J=\frac{h_J}{2}\coth\frac{\beta h_J}{2},
\tag{3}
\]

and the target uses the same functions of $|D|$ on $\mathbb R^3$. Its position form is locally infrared finite: near zero momentum its strongest singularity is $1/(\beta|k|^2)$, and $d^3k/|k|^2$ is integrable. This is the dimensional input missing in the massless one-dimensional case.

**Theorem.** There exist $q>1$ and $C_{\beta,R,L}<\infty$ such that

\[
\boxed{
\widetilde D_q(\rho_I\Vert\sigma_I)\leq C_{\beta,R,L}.
}
\tag{4}
\]

The order and constant are independent of the number of measured local modes. For $M$ independent identical species one may retain the same order and replace the right side by $M C_{\beta,R,L}$. No claim about an optimal order is made.

Here is one explicit sufficient positive range exponent used to choose the order. Put

\[
R_1=\frac{2R+L}{3},\qquad R_a=\frac{R+2L}{3},
\qquad D=\frac{R+L}{2},
\qquad A=(1+\sqrt2)R_a,
\tag{5}
\]

\[
r_1=\sin\frac{\pi R_1}{2L},\qquad
r_a=\sin\frac{\pi R_a}{2L},
\qquad a=\log(r_a/r_1)>0,
\]

\[
b=3\log(1/r_a)+\frac{\beta\sqrt3\pi}{4L},
\qquad
\boxed{
\theta_3=\frac{a}{2(a+b)}
\min\left\{1,\frac{L-D}{A-D}\right\}>0.
}
\tag{6}
\]

The deliberately conservative exponent is sufficient for every $0<\theta<\theta_3$. The denominator $A-D$ is positive for the radii in (5).

## Exact boundary data and the infrared budget

The companion [resolvent note](massless-cube-resolvent.md) telescopes through

\[
\Omega_j=(-L,L)^j\times\mathbb R^{3-j},\qquad j=0,1,2,3,
\tag{7}
\]

imposing one pair of walls at each step. At wall step $j$, the other two coordinates have transverse mode

\[
\Psi_{\ell,k}(x_{\perp j})=
\prod_{a<j}L^{-1/2}\sin\bigl(p_{\ell_a}(x_a+L)\bigr)
\prod_{a>j}e^{ik_ax_a},
\qquad p_\ell=\frac{\pi\ell}{2L},\quad \ell\geq1,
\tag{8}
\]

with counting measure for $\ell\in\mathbb N^{j-1}$ and Fourier measure $d^{3-j}k/(2\pi)^{3-j}$. For Matsubara frequency $\nu_n=2\pi n/\beta$, put

\[
\kappa^2=\nu_n^2+\sum_{a<j}p_{\ell_a}^2+|k|^2.
\tag{9}
\]

Use the normalized boundary profiles

\[
F_e(x)=\Psi_{\ell,k}(x_{\perp j})\cosh(\kappa x_j),
\qquad
F_o(x)=\Psi_{\ell,k}(x_{\perp j})
\frac{\sinh(\kappa x_j)}{\kappa},
\tag{10}
\]

where the odd factor is $x_j$ at $\kappa=0$. Their positive coefficients are

\[
c_e(\kappa)=\frac1{\kappa(e^{2L\kappa}+1)},
\qquad
c_o(\kappa)=\frac{\kappa}{e^{2L\kappa}-1}.
\tag{11}
\]

The exact resolvent difference is the sum of the two rank-one profiles at every mixed transverse mode and wall step. Accordingly,

\[
\Delta X=\frac1\beta\sum_n\sum_j\int
 \sum_{v=e,o}c_v(\kappa)|F_v\rangle\langle F_v|\,d\mu_j,
\qquad
\Delta P=-\frac1\beta\sum_n\sum_j\int
 \nu_n^2\sum_{v=e,o}c_v(\kappa)|F_v\rangle\langle F_v|\,d\mu_j.
\tag{12}
\]

Here $d\mu_j$ includes the discrete sums and Fourier measure just specified, and all profiles are restricted to $I$. The coefficient bound

\[
c_e(\kappa)+c_o(\kappa)
\leq\left(\kappa^{-1}+\kappa+\frac1{2L}\right)e^{-2L\kappa}
\tag{13}
\]

makes the relevant infrared issue explicit. Only $j=1,n=0$ has arbitrarily small $\kappa$, with $\kappa=|k|$ in two transverse dimensions. Its even term is integrable because

\[
\int_{|k|<u}\frac{d^2k}{(2\pi)^2|k|}=\frac{u}{2\pi}.
\tag{14}
\]

The normalized odd term has $c_o(0)=1/(2L)$. All other sectors have either a Matsubara or transverse Dirichlet gap. The mixed transverse-plus-Matsubara mode measure below energy $K$ grows at most as a constant times $(1+K)^3$. Consequently any polynomial weight times $e^{-s\kappa}$ is summable at large $\kappa$ for $s>0$.

The same note proves the unweighted relative covariance trace estimate

\[
B=V_\sigma^{-1/2}V_\rho V_\sigma^{-1/2}=I+\mathcal R,
\qquad \|\mathcal R\|_1<\infty.
\tag{15}
\]

There is also a positive comparison lower bound without a mass assumption. The scalar inequality $x\coth x\geq1$ gives $P_\rho\geq\beta^{-1}I$. With $K_P=P_\sigma-P_\rho\geq0$ trace class,

\[
P_\sigma\leq(1+\beta\|K_P\|)P_\rho,
\qquad
\boxed{B\geq b_0I,\qquad b_0=(1+\beta\|K_P\|)^{-1}>0.}
\tag{16}
\]

The position block is at least $I$. These estimates establish local quasiequivalence by the same covariance criterion as the earlier massive theorem, so (4) compares actual normal local states.

## Tensor approximation of a boundary profile

Let $F$ be either profile (10), and write $F(x)=\prod_{i=1}^3f_i(x_i)$. All transverse frequencies have Euclidean norm at most $\kappa$. The factors $L^{-1/2}$ from (8) can be absorbed into constants depending on the fixed geometry; the wall index takes only three values.

In each coordinate set

\[
u_i=\sin\frac{\pi x_i}{2L},\qquad
x_i=\frac{2L}{\pi}\arcsin u_i,
\]

and form the analytic function on the unit polydisk

\[
\mathcal F(u)=
\frac{F\left(\frac{2L}{\pi}\arcsin u_1,
\frac{2L}{\pi}\arcsin u_2,
\frac{2L}{\pi}\arcsin u_3\right)}
{\prod_{i=1}^3\sqrt{1-u_i^2}}.
\tag{17}
\]

For $|u_i|\leq r_a$, the positive Taylor coefficients of $\arcsin$ imply $|x_i|\leq R_a$. The hyperbolic normal factor costs $e^{\kappa R_a}$, and the two transverse factors cost at most

\[
e^{R_a(|p_1|+|p_2|)}\leq e^{\sqrt2R_a\kappa}.
\]

The normalized odd factor obeys $|\sinh(\kappa z)/\kappa|\leq|z|e^{\kappa|z|}$, uniformly down to $\kappa=0$. Therefore

\[
\boxed{\sup_{|u_i|\leq r_a}|\mathcal F(u)|\leq C e^{A\kappa},}
\tag{18}
\]

with $A$ from (5). The real shift $L$ in a transverse sine creates no extra exponential factor, since $|\sin(p(z+L))|\leq e^{p|\operatorname{Im}z|}$.

Take the rectangular Taylor truncation $p_N$, of degree at most $N$ in each variable, and put

\[
F_N(x)=\prod_{i=1}^3\cos\frac{\pi x_i}{2L}\;
 p_N\left(\sin\frac{\pi x_1}{2L},
          \sin\frac{\pi x_2}{2L},
          \sin\frac{\pi x_3}{2L}\right).
\tag{19}
\]

The one-variable identity used in [fractional-purity-range.md](fractional-purity-range.md) shows that $F_N$ is a finite Dirichlet eigenmode sum with each coordinate mode index at most $N+1$. Its largest energy obeys

\[
\Omega_N\leq\frac{\sqrt3\pi(N+1)}{2L}.
\tag{20}
\]

Multivariable Cauchy bounds give Taylor coefficients at most $Ce^{A\kappa}r_a^{-(j_1+j_2+j_3)}$. Summing the tails with at least one $j_i>N$, including their first derivatives, yields

\[
\|F-F_N\|_{H^1((-R_1,R_1)^3)}
\leq C e^{A\kappa}(N+1)e^{-aN},
\qquad
\|F_N\|_{L^2(J)}\leq C e^{A\kappa}r_a^{-3N}.
\tag{21}
\]

The Taylor truncation itself can grow outside the interior cube. That growth is paid in its finite purification-source norm; no exact global heat-range property is asserted for $F$.

## Normalization and the exact source

Let $d$ be the reference local symplectic polarizer and put

\[
G=I-d^2=G_\phi\oplus G_\pi,
\qquad
v_F^\phi=X_A^{-1/2}F|_I,
\quad v_F^\pi=P_A^{-1/2}F|_I.
\tag{22}
\]

Multiply an inner approximation error by a fixed smooth cutoff equal to one on $I$ and supported in $(-R_1,R_1)^3$. Compression of the covariance inverse and $X_J^{-1}\leq2h_J$ imply

\[
\|X_A^{-1/2}u|_I\|\leq C\|u\|_{H^1((-R_1,R_1)^3)}.
\tag{23}
\]

For momentum, $P_A\geq\beta^{-1}I$ gives the corresponding $L^2$ estimate. On the real cube, the transverse factors are uniformly bounded and their first derivatives have at most polynomial frequency growth. Thus

\[
\|v_F^\chi\|\leq C(1+\kappa)e^{R_1\kappa}
\leq C_D e^{D\kappa},\qquad \chi\in\{\phi,\pi\},
\tag{24}
\]

where $D-R_1=(L-R)/6>0$.

Use the exact thermofield purification of the Dirichlet-cube thermal state. Its position cross-covariance is $Z=(2h_J)^{-1}\operatorname{csch}(\beta h_J/2)$ and its momentum cross-covariance is $W=-h_J\operatorname{csch}(\beta h_J/2)/2$. A top-only source $Z^{-1}F_N$ or $W^{-1}F_N$ represents the finite-mode approximant exactly. As in the one-dimensional proof, its squared source cost is respectively

\[
\langle F_N,h_J\sinh(\beta h_J)F_N\rangle,
\qquad
\langle F_N,h_J^{-1}\sinh(\beta h_J)F_N\rangle.
\tag{25}
\]

The Dirichlet gap (2) controls the inverse in the second expression. No inverse mass is used. Equations (20)–(25) give

\[
\|v_F^\chi-v_N^\chi\|
\leq C e^{A\kappa}(N+1)e^{-aN},
\qquad
\|G_\chi^{-1/2}v_N^\chi\|
\leq C e^{A\kappa}(N+1)^{1/2}e^{bN}.
\tag{26}
\]

All constants are uniform over the Matsubara, transverse and wall labels. The exact Schur/purification factorization of the actual local gap justifies (25)–(26); neither a compressed global heat margin nor a separately selected pure covariance replaces it.

## A frequency-adapted fractional range

Using the same starting degree for every mode would retain the large complex transverse prefactor $e^{A\kappa}$ and could overwhelm a thin collar. The starting degree must increase with frequency.

Absorb the degree polynomials in (26) by setting

\[
a_0=a/2,\qquad b_1=b+a/2,
\]

so that the two bounds become $Ce^{A\kappa}e^{-a_0N}$ and $Ce^{A\kappa}e^{b_1N}$. Take

\[
N_\kappa=\left\lceil\frac{(A-D)\kappa}{a_0}\right\rceil.
\tag{27}
\]

The approximation error at degree $N_\kappa$ is at most $Ce^{D\kappa}$. Combining it with (24) bounds the approximant's ordinary norm by the same exponential. Its half-range cost, and the corresponding cost at degree $N_\kappa+j$, obey

\[
\|G_\chi^{-1/2}v_{N_\kappa+j}^\chi\|
\leq C e^{E\kappa}e^{b_1j},
\qquad
E=A+\frac{b_1(A-D)}{a_0}.
\tag{28}
\]

Successive approximation differences have ordinary norm at most $Ce^{D\kappa}e^{-a_0j}$. Spectral interpolation and telescoping therefore give

\[
\|G_\chi^{-\theta/2}v_F^\chi\|
\leq C_\theta e^{\Lambda_\theta\kappa},
\tag{29}
\]

provided

\[
\theta<\frac{a_0}{a_0+b_1},
\qquad
\Lambda_\theta=D+\theta(E-D)
=D+\frac{2\theta(A-D)(a+b)}a.
\tag{30}
\]

Indeed, the telescoping norm series is bounded by

\[
C e^{\Lambda_\theta\kappa}
\sum_{j\geq0}e^{-[a_0(1-\theta)-b_1\theta]j},
\]

and the initial approximant satisfies the same bound by interpolation between its ordinary norm and (28). Definition (6) ensures both convergence and

\[
\boxed{\Lambda_\theta<L\quad\text{for every }0<\theta<\theta_3.}
\tag{31}
\]

This is the needed balance: the expensive transverse continuation enters only multiplied by the small fractional exponent, while the ordinary real profile retains its strictly interior growth scale.

## Complete fractional trace budget

Insert (29) into the actual rank-one covariance decomposition (12). Define $S_\theta$ by replacing each normalized profile $v_F^\chi$ by $G_\chi^{-\theta/2}v_F^\chi$ in its positive position or negative momentum sum. Equations (13) and (31) give

\[
\boxed{
\begin{aligned}
\mathcal R&=G^{\theta/2}S_\theta G^{\theta/2},\\
\|S_\theta\|_1
&\leq\frac{C_\theta^2}{\beta}
\sum_{j=1}^3\sum_{n\in\mathbb Z}\int
(1+\nu_n^2)
\left(\kappa^{-1}+\kappa+\frac1{2L}\right)
 e^{-2(L-\Lambda_\theta)\kappa}\,d\mu_j<\infty.
\end{aligned}
}
\tag{32}
\]

The local target is an operator-valued integral over the transverse mode labels, but the displayed weighted trace majorant is an ordinary positive sum/integral. Equation (14) proves its only possible infrared corner is finite, and the cubic counting bound proves its ultraviolet convergence. Thus (32) is a complete frequency and transverse-mode estimate.

The factorization passes contractively to every actual finite symplectic restriction. If $E$ is its reference-metric isometric embedding, then

\[
G_F=I-(E^*dE)^2\geq E^*GE,
\qquad G_F^\theta\geq E^*G^\theta E,
\]

and $G_F^{-\theta/2}E^*G^{\theta/2}$ is a contraction. Hence its compressed $S_{\theta,F}$ obeys $\|S_{\theta,F}\|_1\leq\|S_\theta\|_1$. The lower bound (16) and physicality also survive restriction.

## Quantum comparison and limit

Fix $0<\theta<\theta_3$. The scalar domain estimate from [fractional-purity-range.md](fractional-purity-range.md) states

\[
f_\epsilon(d)-I\geq\frac{\theta k_\theta}{\epsilon}G^\theta,
\qquad
k_\theta=
\inf_{y\geq0}
\frac{\sinh((1-\theta)y)\cosh^{2\theta-1}y}{\sinh(\theta y)}>0,
\tag{33}
\]

for $0<\epsilon\leq\theta$. Choose

\[
0<\epsilon<\min\left\{
\frac{\theta}{2-\theta},
\frac{\theta k_\theta}{2(1+\|S_\theta\|_1)}
\right\},\qquad q=1+\epsilon.
\tag{34}
\]

The domain argument gives $T_{q,F}\leq(1+\epsilon^2)I/2$ on every actual finite restriction. The [fractional-power trace theorem](fractional-power-trace.md) gives a finite uniform bound $\operatorname{Tr}(T_{q,F})_+\leq L_q$. Its integrated-resolvent proof and Schatten quasicommutator estimate apply unchanged: they only require the physical covariance pair, a positive lower bound on $B$, and the fractional trace factorization now proved in (32).

Let $K_0\geq\|\mathcal R\|_1$. The normalized Gaussian determinant and increasing-algebra limit then give

\[
\boxed{
\widetilde D_q(\rho_I\Vert\sigma_I)
\leq\frac1\epsilon
\left[\frac{qK_0}{4b_0}
+\frac{L_q}{1-\epsilon^2}\right]<\infty.
}
\tag{35}
\]

This proves (4). The continuum passage uses actual finite CCR restrictions and local normality; it does not infer a full quantum result from separate commuting fields, extrapolate a lattice spectrum, or multiply a one-mode estimate by the diverging number of inner modes.

For independent species the covariance operators, fractional powers and power maps are direct sums. Use the one-species order in (34); both trace budgets in (35) are additive, while the operator norm controlling the domain margin is unchanged. This proves the stated linear species scaling.

## Scope

The theorem covers the ordinary thermal massless scalar in the spatial dimension relevant to the four-dimensional field-theory problem, with a finite Dirichlet-cube reference and a fixed positive spatial collar. The position covariance's zero-frequency infrared contribution, the transverse mode multiplicity, both quantum quadratures, and the actual local purity metric are all retained.

The result supplies a free-field collar benchmark. It does not prove a coupling-uniform comparison for interacting SYM, identify a gauge-theory regulator with a common continuum local algebra, bound the full interacting cubic field in energy, or control the selected second-sheet branch. Those remain independent requirements for the original polynomial thermal-bounce proposition. No claim that this free theorem alone settles its truth value is made.
