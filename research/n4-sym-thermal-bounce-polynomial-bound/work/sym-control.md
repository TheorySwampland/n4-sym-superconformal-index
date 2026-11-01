# SYM control

## Status

This route does not determine the proposition for $\lambda_N=\sqrt N$. It gives an exact free-plasma benchmark, an algebraic obstruction to a weak-coupling duality frame, and a more probe-specific formulation of the missing thermal estimate. The free benchmark and duality calculation below have complete elementary derivations within their stated scope. The proposed thermal estimate remains unproved.

The research target and limit order are those in [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md). In particular, the benchmark at zero coupling is a different theory sequence and is not evidence for a uniform perturbative expansion along the specified sequence.

## Free benchmark

Use canonical component fields and generators satisfying $\operatorname{tr}(T^aT^b)=\delta^{ab}/2$. Write

$$
A=\operatorname{tr}Z^3=\frac14d^{abc}Z^aZ^bZ^c,
\qquad
d^{abc}d^{abc}=\frac{(N^2-1)(N^2-4)}N=:d_N^2.
$$

The antisymmetric invariant does not contribute because the three bosonic fields are symmetric. If $\langle Z^a(x)\bar Z^b(0)\rangle=\delta^{ab}D(x)$, Wick contraction gives

$$
\langle A(x)A^\dagger(0)\rangle
=\frac{3!}{16}d_N^2D(x)^3,
\qquad
\langle(A+A^\dagger)(x)(A+A^\dagger)(0)\rangle
=\frac34d_N^2D(x)^3.
$$

The charged contractions $\langle ZZ\rangle$ and $\langle\bar Z\bar Z\rangle$ vanish. Consequently, there are no internal thermal Wick contractions or thermal normal-ordering shifts for either holomorphic cubic. For $D_{\mathrm{vac}}(x)=1/(4\pi^2x^2)$, vacuum normalization fixes

$$
\nu_N^2=\frac{4(4\pi^2)^3}{3d_N^2}.
$$

At zero spatial separation the free thermal scalar propagator is

$$
D_\beta(\tau)=\frac1{4\pi^2}\sum_{m\in\mathbb Z}\frac1{(\tau+m\beta)^2}
=\frac1{4\beta^2\sin^2(\pi\tau/\beta)}.
$$

The color factor therefore cancels exactly:

$$
G_N^{\mathrm{free}}(\beta z)=\beta^{-6}\frac{\pi^6}{\sin^6(\pi z)},
\qquad
H_N^{\mathrm{free}}(z)=\left(\frac{\pi z}{\sin\pi z}\right)^6.
$$

Since $\sin(\pi z_b)=-\cosh(\pi/2)$ and $z_b^6=i/8$,

$$
H_N^{\mathrm{free},\gamma}(z_b)=\frac{i\pi^6}{8\cosh^6(\pi/2)}
\simeq0.48152620383687367\,i.
$$

This function is meromorphic, so the prescribed arc introduces no monodromy. The formula holds for every $N\geq3$ in the Gaussian plasma benchmark. A canonical gauge theory on a finite sphere includes the singlet/holonomy projection; identifying its local thermodynamic limit with the Gaussian plasma uses the usual free deconfined limit. The displayed formula is not a finite-sphere identity.

The finite-rank half-BPS color sector is also discussed in [Brown, *Half-BPS SU(N) Correlators in N=4 SYM*, hep-th/0703202v2](https://arxiv.org/abs/hep-th/0703202v2). The calculation above does not import a protected thermal correlator from that vacuum result.

## Coupling obstruction

For the requested sequence,

$$
g_{\mathrm{YM}}^2=N^{-1/2}\longrightarrow0,
\qquad
g_{\mathrm{YM}}^2N=\lambda_N=\sqrt N\longrightarrow\infty.
$$

Planar color loops change a nominal $g_{\mathrm{YM}}^{2\ell}$ contribution into a contribution of order $\lambda_N^\ell=N^{\ell/2}$ before any special cancellations. Small microscopic gauge coupling therefore does not make the thermal perturbation series uniform in rank. Thermal screening introduces additional nonanalytic dependence on $\lambda$: [Du, Strickland and Tantary, arXiv:2105.02101v3](https://arxiv.org/abs/2105.02101v3) explicitly compute $\lambda^{3/2}$ and $\lambda^2\log\lambda$ terms in the ordinary thermal free energy. That result concerns thermodynamics, but it directly identifies the expansion parameter and screening issue in this state.

S-duality cannot transform this sequence to small 't Hooft coupling. Set

$$
\tau_N=iy_N,
\qquad y_N=4\pi\sqrt N.
$$

For any $\gamma=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\in SL(2,\mathbb Z)$,

$$
\operatorname{Im}(\gamma\tau_N)
=\frac{y_N}{c^2y_N^2+d^2}.
$$

If $c=0$, then $d=\pm1$ and the transformed 't Hooft coupling remains $\sqrt N$. If $c\ne0$, then

$$
\operatorname{Im}(\gamma\tau_N)\leq\frac1{y_N},
\qquad
\lambda_N'=\frac{4\pi N}{\operatorname{Im}(\gamma\tau_N)}
\geq16\pi^2N^{3/2}.
$$

This holds also for an $N$-dependent choice of duality transformation. It already rules out the desired weak frame even if one disregards the changes in global gauge-group form and discrete data. Modular spectral methods may still constrain observables, but they do not remove the need for rank-uniform control of their spectral coefficients. A primary reference for those methods is [Collier and Perlmutter, arXiv:2201.05093v3](https://arxiv.org/abs/2201.05093v3).

## Protection and thermal state

The ordinary Gibbs trace does not provide the supersymmetric cancellation of a supertrace. Formally, for an odd $V$ and a conserved supercharge commuting with $\rho=e^{-\beta\mathcal H}$, ordinary cyclicity gives

$$
\operatorname{Tr}(\rho\{Q,V\})
=2\operatorname{Tr}(\rho QV),
$$

which need not vanish. With periodic supersymmetric boundary conditions the relevant graded trace has a different cancellation, but it is not the thermal ensemble specified in the problem. Thus protected external dimension and vacuum normalization do not determine the ordinary thermal two-point function.

The normalized vacuum four-point function is useful because it controls the norm of the two-operator radial state. Exact integrated vacuum correlators from localization constrain part of that data: examples include [Chester et al., arXiv:1912.13365](https://arxiv.org/abs/1912.13365) and [Alday et al., arXiv:2310.12322](https://arxiv.org/abs/2310.12322). These results do not supply the thermal one-point coefficients in the ordinary Gibbs state. Even a successful bound for the required separated vacuum four-point function would leave a thermal factor to estimate.

R symmetry further restricts the thermal one-point function to singlet operators. That selection rule does not make the operator product protected: singlet long multiplets and arbitrarily high-dimension singlet composites remain. Finite-rank trace identities for holomorphic operators do not truncate this neutral thermal operator product at a finite scaling dimension.

## Probe-specific norm route

The radial-state representation in [Komargodski's supplied source](../input/arxiv-2609.31309v2/source/Mainv2.tex), equations labeled `eq:Fdefinition` through `eq:bound`, gives

$$
H_N(re^{i\theta})=\langle\Psi_N|e^{i\theta D_N}|u_N\rangle,
\qquad
\langle\Psi_N|0\rangle=\langle0|u_N\rangle=1.
$$

Here the cut radius satisfies $r<r_0<1$, the exterior thermal norm is $F_N=\|\Psi_N\|^2$, and the vacuum norm is $X_N=\|u_N\|^2$. The published bound uses $\sqrt{(F_N-1)(X_N-1)}$. Its unrestricted thermal norm includes many components to which this probe does not couple.

A sharper exact formulation follows by using the cyclic subspace of the actual two-operator state. Let $E_{\delta,N}$ be the spectral projector of $D_N$ at eigenvalue $\delta$, and put

$$
u_{\delta,N}=E_{\delta,N}u_N,
\quad
w_{\delta,N}=\|u_{\delta,N}\|^2,
\quad
v_{\delta,N}=\langle\Psi_N|u_{\delta,N}\rangle.
$$

Let $P_{u,N}$ project onto the closed span of the nonzero $u_{\delta,N}$. It commutes with $D_N$, and $e^{i\theta D_N}u_N$ lies in its image. Orthogonality between distinct dimensions gives

$$
F_{u,N}:=\|P_{u,N}\Psi_N\|^2
=\sum_{\delta:w_{\delta,N}>0}\frac{|v_{\delta,N}|^2}{w_{\delta,N}}
\leq F_N,
$$

and therefore

$$
|H_N(re^{i\theta})-1|
\leq\sqrt{(F_{u,N}-1)(X_N-1)}.
$$

This is an elementary Hilbert-space refinement, not a bound on $F_{u,N}$ in SYM. It is independent of the continuation angle because the projection commutes with dilatations. It identifies a concrete sufficient task: bound the weighted thermal overlaps in the displayed sum, using the vacuum spectral weights for this particular $O_N\times O_N$ state. At a fixed $r_0>r_b$, bounds $F_{u,N}-1\leq A c_N^a$ and $X_N-1\leq B c_N^b$ would imply the proposition with exponent $(a+b)/2$.

There are two material limitations.

* R-singlet projection alone does not improve the exterior norm: the assumed R-invariant thermal exterior is already a singlet. The projection must exploit the specific vacuum OPE vector within each dimension eigenspace, or some finer correlation between the vacuum and thermal data.
* The cyclic subspace can still contain one nonzero component at arbitrarily high dimension. For an approximate multi-stress coherent state its projected norm could remain exponential. No polynomial estimate follows from the projection algebra alone.

The most useful next SYM-specific input would therefore be control of the joint vacuum/thermal overlap distribution, rather than more accurate vacuum normalization or a bound on the entire thermal partition function. The source's signed-partial-sum route may retain cancellations that this positive norm discards, so the norm route should not displace it without evidence that $F_{u,N}$ is substantially smaller.

## Conditional obstruction to the projected norm

The projected norm can be too strong even when one only uses fixed-order large-rank factorization. This conclusion requires explicit spectral assumptions, which have not been established for the present SYM sequence.

Fix $r=r_b$ and a cut radius $r_0>r_b$ independent of $N$. Suppose there is an unbounded set of positive integers $n$ such that, for each fixed $n$ and every sufficiently large $N$, one can identify an exact dimension eigenspace $E_{n,N}$ with

$$
\|E_{n,N}\Psi_N\|^2\geq B_n c_N^n,
\qquad
\frac{|\langle E_{n,N}\Psi_N,E_{n,N}u_N\rangle|^2}
{\|E_{n,N}\Psi_N\|^2\|E_{n,N}u_N\|^2}
\geq\eta_n>0.
$$

Here $B_n,\eta_n$ are strictly positive and may depend arbitrarily on $n$, and $E_{n,N}u_N\ne0$. Then

$$
F_{u,N}\geq B_n\eta_n c_N^n.
$$

Consequently $F_{u,N}$ has no polynomial upper bound in $c_N$. To prove this, suppose $F_{u,N}\leq A c_N^p$ eventually. Choose one allowed fixed $n>p$, then take $N\to\infty$ after that choice. The inequality $B_n\eta_n c_N^n\leq A c_N^p$ is impossible. No estimate uniform in $n$, no interchange of $n$ and $N$ limits, and no control at $n\sim N$ is used.

The physical motivation for the first assumption is a normalized fixed-$n$ multi-stress composite with

$$
b_{[T^n],N}=B'_n c_N^{n/2}(1+o(1)),
\qquad B'_n\ne0.
$$

Fixed-radius geometric factors such as $(r_0/2)^{\delta_{n,N}}$, with $\delta_{n,N}\to4n$, change only the $n$-dependent constant. For an isolated, one-dimensional relevant eigenspace, every nonzero probe overlap gives alignment one. In that case the small vacuum OPE coefficient cancels exactly in $|v_\delta|^2/w_\delta$: the contribution to $F_{u,N}$ is the squared thermal component itself. In a nonresonant large-rank basis one might have $w_\delta\asymp c_N^{-n}$ and $v_\delta=O(1)$, yet the projected norm term is still of order $c_N^n$.

Exact degeneracy matters. If an eigenspace contains several independent states, the thermal vector can be almost orthogonal to the one vector selected by $u_N$. Nonzero coupling to one arbitrarily chosen basis state does not establish the displayed alignment inequality. Conversely, resolving a near-degeneracy into distinct exact dimensions can make the cyclic projection include every split eigenvector with nonzero probe overlap. The projection need not be continuous as the splitting tends to zero.

For a concrete two-state illustration, use a positive parameter $c>1$, real $\kappa\ne0$, and $d>|\kappa|$, with

$$
D=dI+\frac\kappa c\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
\Psi=\begin{pmatrix}c\\1\end{pmatrix},
\qquad
u=\begin{pmatrix}c^{-1}\\1\end{pmatrix}.
$$

This is a finite-dimensional spectral model, not a SYM computation. The two exact eigenvalues are distinct, both probe overlaps are nonzero, and hence $F_u=c^2+1$. Nevertheless, for any fixed complex $t$,

$$
\langle\Psi,e^{tD}u\rangle
=e^{td}\left[2\cosh\left(\frac{\kappa t}{c}\right)
+(c+c^{-1})\sinh\left(\frac{\kappa t}{c}\right)\right]
\longrightarrow e^{td}(2+\kappa t).
$$

The two spectral coefficients are $(2+c+c^{-1})/2$ and $(2-c-c^{-1})/2$, so they separately grow as $\pm c/2$ while their weighted sum has a finite limit. If $\kappa$ is set exactly to zero first, the cyclic space has rank one and $F_u=4/(1+c^{-2})$. This displays both the lost cancellation and the discontinuity of the projection at exact degeneracy. Taking $t$ to be a continued logarithm also explains how a finite logarithmic term can coexist with growing resolved coefficients.

For the actual external dimension three, the assumptions cannot be promoted to a theorem merely by invoking a formal $[T^n]$ label.

* In the Gaussian theory, $O_3\times O_3$ has at most six elementary letters. Its overlap with a jointly normal-ordered pure $n$-stress product in the $2n$-letter sector is exactly zero for $n>3$. Derivatives and free conformal-primary projection preserve letter number. This observation does not apply to interacting mixed eigenoperators, but it rules out a proof based only on the protected external dimension or a fixed number of elementary fields.
* The supplied [integer-dimension calculation](../input/arxiv-2510.20894v2/source/sections/blackbranev2.tex), equations labeled `eq:a84` through `eq:a80`, gives $a_{8,4}(\Delta_\phi=3)=17\tilde f_0^2/13440\ne0$, while the spin-two and scalar coefficients have resonance poles. Its later regularized infinite tower supports the plausibility of arbitrarily high multistress contributions in the classical approximation, but does not identify exact isolated finite-$N$ eigenstates with the required alignment.
* At $\Delta_\phi=3$, multistress dimensions $4n$ overlap double-trace dimensions $6+2m+J$. For every $n\geq3$, even the leading-twist spin-$2n$ component is degenerate in the classical limit with $[OO]_{n-3,2n}$, since $6+2(n-3)+2n=4n$. Mixing can change the naive $c_N^{-n}$ vacuum weight even at fixed $n$. The conditional argument is deliberately expressed through exact spectral projectors and alignment rather than through an unqualified factorization formula for a formal composite.

Under the stated fixed-$n$ assumptions, therefore, a polynomial bound on $F_{u,N}$ is impossible even though a polynomial bound on the requested endpoint may hold. Establishing or evading those assumptions is a test of the norm route, not a test of the original proposition. The signed or spectrally clustered estimate remains the more flexible candidate because it can retain the cancellation displayed in the model.

## Remaining gap

Available supersymmetric and duality structure fixes the probe and constrains vacuum data, but the unknown object is an ordinary thermal matrix element after a nontrivial continuation. The present exploration has not bounded its high-dimension thermal overlaps uniformly along $\lambda_N=\sqrt N$, nor excluded a nonperturbative enhancement at the selected point. The results above supply benchmarks and exclude specific shortcuts; they do not prove or disprove problem 117.
