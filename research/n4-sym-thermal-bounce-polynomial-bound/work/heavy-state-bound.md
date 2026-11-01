# Heavy-state replacement and its quantitative cost

This route asks whether a heavy-state or HHLL representation can supply the bound in [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md). It gives an explicit heavy-dimension cost in a valid vacuum positivity bound and an exact neutral heavy-state example in free adjoint theory. Neither is a counterexample to the specified interacting Gibbs sequence. The missing ingredient is stronger than ordinary ETH: it must control the thermodynamic limit and the selected continuation together.

## Heavy scale in the prescribed limit

Put $s=\beta/R$. Under ordinary extensive four-dimensional plasma thermodynamics, write $p_N(T)=\mathfrak p_NT^4$. Then

\[
E_{N,R}-E_{\rm vac}
=3\mathfrak p_N(2\pi^2R^3)\beta^{-4}+o(R^3),
\]

so the corresponding cylinder dimension is

\[
\Delta_H=R(E_{N,R}-E_{\rm vac})
=6\pi^2\mathfrak p_Ns^{-4}+o(s^{-4}).
\tag{1}
\]

With the leading strong-coupling pressure $\mathfrak p_N\sim\pi^2c_N/2$, this is $\Delta_H\sim3\pi^4c_Ns^{-4}$. The volume dependence, rather than the precise pressure coefficient, is the essential point. At every fixed rank the required flat limit takes $\Delta_H\to\infty$ before the comparison of ranks. A conventional HHLL limit with $\Delta_H/c_N$ fixed does not implement this order of limits.

Let $C_H(w)$ be the two-point function of the dimension-three probe on the unit cylinder in a normalized heavy state. Conformal scaling gives

\[
G_{H,R}(\beta z)=R^{-6}C_H(sz),
\qquad
H_{H,R}(z)=z^6s^6C_H(sz).
\tag{2}
\]

Even an estimate $|C_H(sz_b)|\leq A c_N^p\Delta_H^q$, with no further $s$ dependence, would yield a flat-limit bound only when $q\leq3/2$. For $q>3/2$, its right side grows as $s^{6-4q}$. Generic polynomial energy bounds for point operators do not establish this density-sensitive exponent or its coefficient. An estimate in the extensive total energy is not automatically an estimate in the local energy density.

## Exact vacuum radial comparison

Take a normalized scalar primary state $|H\rangle$ of dimension $\Delta_H$, and define

\[
\mathcal G_H(q,\bar q)
=\frac{\langle H^\dagger(\infty)O(1)O(q,\bar q)H(0)\rangle}
{\langle H^\dagger(\infty)H(0)\rangle}.
\]

At zero angular separation the exact cylinder map is

\[
q=\bar q=e^{-\tau/R},\qquad
G_{H,R}(\tau)=R^{-6}q^3\mathcal G_H(q,q).
\tag{3}
\]

The exponential involves $R$, not $\beta/(2\pi)$. The thermal uniformization familiar in two-dimensional CFT is not a conformal map of the four-dimensional flat thermal state. The cylinder map and its HHLL interpretation are reviewed in [Dodelson and Zhiboedov, arXiv:2204.09749v2, section 4.1](https://arxiv.org/html/2204.09749v2#S4.SS1).

At the selected endpoint,

\[
q_b=e^{-s z_b}=e^{s(1-i)/2}.
\]

Both cross ratios are the same nonreal number. They do not describe a real Lorentzian Rindler configuration. Nevertheless, the prescribed path has a useful mixed-channel radial coordinate

\[
\rho(q)=\frac{1-\sqrt{1-q}}{1+\sqrt{1-q}},
\qquad \rho_b=\rho(q_b),\quad r=|\rho_b|<1,
\]

where the square root is continued from $0<q<1$ along the inherited path below the $q\geq1$ cut. This is a domain statement along the full path, not merely a choice of principal root at its endpoint. Indeed, for all sufficiently large spheres let $a=r_b\beta/R<\pi$. Along the arc,

\[
q(\theta)=e^{-ae^{i\theta}},\qquad
\operatorname{Im}q(\theta)=-e^{-a\cos\theta}\sin(a\sin\theta)<0,
\quad0<\theta\leq3\pi/4.
\]

Starting from $q=e^{-a}\in(0,1)$, neither of the equal cross ratios crosses $[1,\infty)$. Hence $\operatorname{Re}\sqrt{1-q}>0$ and both inherited radial coordinates remain in the unit disk throughout the required continuation. No $q\mapsto1/q$ swap or additional winding is used. Define

\[
q_* =\frac{4r}{(1+r)^2},\qquad \tau_*=-R\log q_*>0.
\]

Reflection positivity of the $HO$ radial state gives a positive series $\mathscr F_H(\rho)=\sum_n b_n\rho^{\delta_n}$ with $b_n\geq0$. One convenient symmetric frame puts the four insertions at $-1,1,\rho,-\rho$. The map

\[
f(x)=\frac{2(x+\rho)}{(1+\rho)(x+1)}
\]

sends these to $\infty,1,q,0$. Transforming the primary factors gives

\[
G_{H,R}(\tau)=\frac{4^3}{R^6}\,
\rho^{-\Delta_H}(1-\rho)^{2(\Delta_H-3)}
(1+\rho)^6\mathscr F_H(\rho).
\]

Taking absolute values in the positive series and comparing at $r$ therefore proves

\[
|G_{H,R}^{\gamma}(\beta z_b)|
\leq B_s^{\Delta_H-3}L_s\,G_{H,R}(\tau_*)
\leq B_s^{\Delta_H}G_{H,R}(\tau_*),
\tag{4}
\]

\[
B_s=\frac{|1-\rho_b|^2}{(1-r)^2}\geq1,
\qquad L_s=\frac{|1+\rho_b|^6}{(1+r)^6}\leq1.
\]

This is the same positive-channel mechanism used in [Hartman, Jain and Kundu, arXiv:1509.00014v2, sections 4.4 and 5.2](https://arxiv.org/html/1509.00014v2#S5.SS2). The recent [Almheiri, Dodelson and Komargodski, arXiv:2610.31610v1, section 2, Eq. (22)](https://arxiv.org/html/2610.31610v1#S2) explicitly presents a bound with this exponential heavy-dimension cost and notes its quantitative weakness for black-hole states.

The cost does not become small in the flat limit. Since $1-q_b=s z_b+O(s^2)$,

\[
1-\rho_b=2\sqrt{s}\sqrt{z_b}+O(s),\qquad
1-r=2\sqrt{s}\operatorname{Re}\sqrt{z_b}+O(s).
\]

Consequently,

\[
\boxed{B_s\longrightarrow\sec^2(3\pi/8)=4+2\sqrt2,\qquad
\tau_*\longrightarrow\frac{\sqrt2-1}{4}\beta.}
\tag{5}
\]

The Euclidean comparison point remains separated and physical, but its multiplier is

\[
\exp\!\left[(\log(4+2\sqrt2)+o(1))\Delta_H\right].
\]

With (1), this is exponentially costly in $c_N(R/\beta)^4$, not merely in rank. This is the cost of this particular positive-channel comparison, not a lower bound on the correlator and not a proof that every HHLL estimate must have that cost. A light–light radial cut or a state-sensitive cancellation estimate could be substantially better. Optimizing this same comparison by replacing $r$ with a larger radial radius does not improve its heavy factor: $(r'/r)[|1-\rho_b|/(1-r')]^2$ increases for $r'\geq r$.

The ordinary $u$-channel positivity shortcut does not remove this factor on the same lift. Initially $q\in(0,1)$, so $u=1/q>1$ has the two Euclidean boundary roots $\sqrt{1-u}=\pm i\sqrt{u-1}$. Continuing the prescribed diagonal path leaves opposite inherited roots; one resulting $u$-channel radial variable is outside its positive convergence disk. Choosing two principal endpoint roots would change the continuation. This differs from the one-cross-ratio Regge prescription in the cited causality argument. It does not exclude a more dynamical crossing estimate, but the standard channel swap is insufficient.

There is a related thermal-sum problem. Multiplying a microstate estimate by $B_s^{\Delta_H}=e^{R\log B_s\,E_H}$ replaces a Boltzmann weight by one with effective inverse temperature $\beta-R\log B_s$, up to the vacuum shift. A further merely polynomial bound on the Euclidean microstate correlator then produces a nonconvergent upper estimate when this effective inverse temperature is negative. Thus positivity of each heavy-state correlator does not justify summing this bound in the high-temperature sphere regime.

## A neutral heavy primary need not be thermal

An exact free adjoint example shows that normalization, homogeneity, R symmetry, and large energy density do not by themselves give the required heavy-state estimate. This is the zero-coupling theory, not the trajectory $\lambda_N=\sqrt N$.

On the unit three-sphere, retain the lowest scalar harmonic for the six adjoint scalars. There are

\[
d=6(N^2-1)
\]

real oscillator components $a_A$, each of energy one. The state

\[
|K\rangle=
\frac{(\sum_A a_A^{\dagger 2})^K|0\rangle}
{\sqrt{4^K K!(d/2)_K}}
\tag{6}
\]

is a gauge-invariant, R-singlet scalar primary of dimension $2K$. It is created by the normal-ordered no-derivative operator proportional to $(\operatorname{tr}\sum_I X_I^2)^K$. The free conformal lowering generators annihilate each lowest harmonic and therefore their invariant product. The state is homogeneous on the sphere and its cubic one-point function vanishes.

The zero-mode part of the vacuum-normalized Hermitian cubic is a degree-three harmonic polynomial $P_3(Y)$ in $Y_A=a_A+a_A^\dagger$. Harmonicity follows from holomorphy of $\operatorname{tr}Z^3$ and its conjugate. Its vacuum Gaussian norm is one. Since (6) is invariant under rotations of all $d$ oscillator components, angular integration gives

\[
\langle K|P_3(Y)^2|K\rangle
=\frac{\langle K|(\sum_A Y_A^2)^3|K\rangle}
{d(d+2)(d+4)}.
\]

The denominator is the sixth radial moment of the unit-variance vacuum Gaussian. Oscillator energy and virial symmetry give $\langle\sum_A Y_A^2\rangle=4K+d$. Jensen's inequality then yields

\[
\langle K|P_3(Y)^2|K\rangle
\geq\frac{(4K+d)^3}{d(d+2)(d+4)}.
\tag{7}
\]

Projecting the Euclidean spectral sum onto the zero-mode sector preserves a lower bound because every spectral weight is nonnegative. The cubic changes the zero-mode energy by at most three, so for real $w>0$,

\[
\boxed{C_K(w)\geq e^{-3w}
\frac{(4K+d)^3}{d(d+2)(d+4)}.}
\tag{8}
\]

Choosing $K\asymp c_Ns^{-4}$ matches a finite nonzero energy density as $R\to\infty$. Equations (2) and (8), for fixed real $0<z<1$, then give a lower bound proportional to $s^{-6}$ for $H_{K,R}(z)$. By contrast, the ordinary free canonical cubic correlator has the finite flat limit $(\pi z/\sin\pi z)^6$, recorded in [sym-control.md](sym-control.md).

Thus this neutral primary family is not a thermal representative despite matching energy density and symmetries. The example does not challenge ETH in chaotic SYM; it shows why an arbitrary-primary HHLL inequality cannot replace a theorem about typical thermal states. No conclusion about the requested interacting sequence follows from its exceptional free states.

## What ETH would have to add

The exact canonical trace contains all energy eigenstates, including descendants and states with spin and charge. Replacing it by one scalar primary is an additional dynamical step. [Lashkari, Dymarsky and Liu, arXiv:1610.00302](https://arxiv.org/abs/1610.00302) derive subsystem conclusions conditional on local ETH; the hypothesis is not a general consequence of primary normalization or conformal kinematics.

Even a strong trace-distance statement for a finite subsystem bounds bounded observables through $|\operatorname{Tr}(\rho_H-\rho_\beta)A|\leq\|\rho_H-\rho_\beta\|_1\|A\|$. The selected local complex-time product is not a bounded finite-energy observable. Its raw inverse Euclidean evolution and ultraviolet limit require separate control, as the [commutator example](commutator-bound.md) already demonstrates. Small physical-strip errors or errors in finitely many ETH matrix elements therefore cannot be continued to the endpoint with a uniform estimate merely by invoking uniqueness of analytic continuation.

A successful use of heavy states would need a typical-state or averaged estimate on the continued germ, uniform as $s\to0$ at each rank, and then polynomial in rank. Alternatively it would need a locally uniform analytic bound along the whole continuation that permits exchanging the heavy-state/thermodynamic limit with continuation. Neither is supplied by the located HHLL or ETH results. Large-$N$ sparsity with fixed $\Delta_H/c_N$ also leaves the distinct limit (1) uncontrolled.

## Scope of the recent finite-temperature theorem

The temperature-continuation argument in arXiv:2610.31610v1 concerns finite volume and nonconstant **real-time** bulk-cone singularity loci. Its initial joint domain is $\operatorname{Re}\beta>0$ and $-\operatorname{Re}\beta<\operatorname{Im}t<0$, for the unnormalized thermal trace. The complex bounce lies elsewhere, and its prescribed flat limit is taken first. The paper's qualitative exclusion of real bulk-cone singularities supplies no uniform amplitude estimate for this task; its own microstate bound retains the cost in (4). This is a scope distinction, not an independent audit of that theorem.

## Result

The heavy-state route makes the quantitative gap sharper. A valid positive HHLL comparison costs $(4+2\sqrt2)^{\Delta_H+o(\Delta_H)}$ at the selected scaled endpoint, with $\Delta_H$ diverging as $c_N(R/\beta)^4$. An exact neutral free-primary family also shows why energy density and symmetry do not identify a thermal representative. The missing ingredient is a theory-specific typical-state estimate with controlled continuation and thermodynamic limits, not a further normalization of the heavy insertions. No polynomial bound or superpolynomial SYM subsequence is obtained here.
