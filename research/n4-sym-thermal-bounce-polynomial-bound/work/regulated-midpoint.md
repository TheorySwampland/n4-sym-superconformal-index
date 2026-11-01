# Midpoint bound with regulated fermions

This note extends the [bosonic midpoint estimate](midpoint-bound.md) to a class of finite-regulator Hamiltonians containing the fermionic Yukawa interaction. It proves a rank-polynomial midpoint bound for that regulated class without assuming positivity of a Euclidean Pfaffian. The constants are not uniform in the ultraviolet and sphere-to-flat limits, so this is **not** a bound on the midpoint in [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md).

## Hamiltonian hypothesis

Work first on $L^2(\mathbb R^{D_N})\otimes\mathbb C^{r_{F,N}}$ with

\[
H_N=-\Delta_x+\mu^2|x|^2+g_N^2V_{4,N}(x)
+g_NY_N(x)+K_N^{\rm f},
\tag{1}
\]

where $\mu>0$, $V_{4,N}\geq0$ is a scalar quartic potential, $Y_N(x)$ is Hermitian and linear in $x$, and $K_N^{\rm f}$ is bounded Hermitian. Assume

\[
\|Y_N(x)\|\leq F_N|x|,
\qquad \|K_N^{\rm f}\|\leq k_N.
\]

All coefficients and the dimension $D_N$ may grow polynomially in rank; the fermion Hilbert-space dimension may grow exponentially, provided $\log r_{F,N}$ is polynomial. The coupling trajectory is $g_N^2=N^{-1/2}$, although the argument applies to any polynomially bounded coupling.

Young's inequality gives the quadratic-form bound

\[
H_N\geq-\Delta_x+a|x|^2-b_N,
\qquad
a=\frac{\mu^2}{2},
\qquad
b_N=\frac{g_N^2F_N^2}{2\mu^2}+k_N.
\tag{2}
\]

The matrix potential is therefore bounded below and confining. Standard finite-mode domains, or initial compact-support cores followed by closure, suffice for the estimates below. No homogeneity assumption on the Yukawa eigenvectors and no fermionic determinant representation is used.

## Taking a logarithm before estimating the thermal moment

Put $L_N=H_N+b_N$. The min–max principle applied to (2) gives

\[
Z_{L,N}(s)=\operatorname{Tr}e^{-sL_N}
\leq r_{F,N}[2\sinh(s\sqrt a)]^{-D_N}.
\tag{3}
\]

This is a trace comparison of eigenvalues; it does not assume that the exponential is operator-monotone. Suppose a normalized trial state has $\langle H_N\rangle\leq E_{{\rm tr},N}$, where $E_{{\rm tr},N}$ is polynomial in $N$. A fixed Gaussian bosonic state and a fixed fermion state provide such a trial whenever the Gaussian expectation of $V_{4,N}$ and the remaining coefficients are polynomial. Jensen's inequality gives

\[
Z_{L,N}(\beta)\geq
e^{-\beta(E_{{\rm tr},N}+b_N)}.
\]

Consequently the exact nonnegative quantity

\[
A_N=\log\frac{Z_{L,N}(\beta/2)}{Z_{L,N}(\beta)}
\]

obeys the explicit upper bound

\[
A_N\leq\overline A_N:={\max}\!\left\{0,
\log r_{F,N}
-D_N\log[2\sinh(\beta\sqrt a/2)]
+\beta(E_{{\rm tr},N}+b_N)\right\}.
\tag{4}
\]

At fixed regulator, $\overline A_N$ is polynomial in rank. The exponentially large fermion space enters only through its logarithm. This is more useful than bounding a normalized moment directly by an exponentially large partition-function ratio.

The thermal spectral tail of $L_N\geq0$ satisfies

\[
\Pr_\beta(L_N>u)
\leq\min\{1,e^{A_N-\beta u/2}\}.
\tag{5}
\]

Integrating this tail, split at $u=2A_N/\beta$, gives

\[
\langle L_N\rangle_\beta
\leq\frac2\beta(A_N+1),
\]

\[
\langle L_N^3\rangle_\beta
\leq\left(\frac2\beta\right)^3
(A_N^3+3A_N^2+6A_N+6).
\tag{6}
\]

The same argument controls every fixed positive integer moment. Replacing $A_N$ by $\overline A_N$ preserves the upper bounds.

## Position moment and cubic insertion

For a normalized eigenvector $\psi$ of $H_N$ with eigenvalue $E$, let $S_m=\langle\psi,|x|^{2m}\psi\rangle$. The weighted identity for $f(x)=|x|^m$ is

\[
\langle f\psi,(H_N-E)f\psi\rangle
=\int |\nabla f|^2|\psi|^2
=m^2S_{m-1}.
\]

It follows by integration by parts; the Hermitian matrix potential commutes with the scalar weight. Cutoffs in $f$ justify the identity before removing them. Using (2),

\[
aS_{m+1}\leq(E+b_N)S_m+m^2S_{m-1}.
\tag{7}
\]

Starting at $S_0=1$ therefore gives

\[
S_3\leq\frac{(E+b_N)^3}{a^3}
+\frac{5(E+b_N)}{a^2}.
\]

After the thermal average,

\[
\langle|x|^6\rangle_\beta
\leq a^{-3}\langle L_N^3\rangle_\beta
+5a^{-2}\langle L_N\rangle_\beta.
\tag{8}
\]

For a Hermitian cubic multiplication operator with $|O_N(x)|^2\leq C_N|x|^6$, the midpoint spectral inequality gives

\[
\boxed{
G_N^{\rm reg}(\beta/2)
\leq C_N\left[
\frac{8}{a^3\beta^3}
(\overline A_N^3+3\overline A_N^2+6\overline A_N+6)
+\frac{10}{a^2\beta}(\overline A_N+1)
\right].}
\tag{9}
\]

This is polynomial in rank whenever $C_N$ and the stated Hamiltonian data are polynomially bounded. It includes the full finite fermionic Hilbert space and does not require a positive Pfaffian. The normalization $H_N^{\rm reg}(1/2)=\beta^6G_N^{\rm reg}(\beta/2)/64$ changes only the prefactor.

For canonical adjoint matrices at a fixed mode cutoff, the bare cubic coefficient obeys $C_N=O(N^{-3})$ times the cutoff-dependent sixth power of its evaluation map. A coarse Yukawa estimate is $F_N=O(N^2)$: the one-particle color commutator has norm bounded by a constant times $|x|$, and the fixed-regulator fermion occupation number is $O(N^2)$. Together with a Gaussian quartic expectation $O(N^3)$, these estimates give finite powers of rank along $g_N^2=N^{-1/2}$. An exponent optimized for this regulator is immaterial; no assertion is made that the bare regulated insertion already has the exact continuum chiral normalization.

## Compact gauge factor and Gauss constraint

The argument extends to a finite compact spatial lattice with gauge link Hilbert space $L^2(SU(N)^\ell)$, a fixed number of links, and positive electric Hamiltonian. Scalar covariant-gradient, magnetic, and commutator terms are nonnegative. Fermion hopping is bounded at fixed lattice spacing, and Yukawa terms satisfy the same scalar-linear estimate. The lower comparison then contains the scalar oscillator plus the compact electric Hamiltonian.

Its group trace has sufficiently mild logarithmic growth. For one link, let

\[
Z_{SU(N)}(t)=\sum_\lambda(\dim\lambda)^2e^{-tC_2(\lambda)}.
\]

Writing the dominant weight in Dynkin labels $m_i\geq0$ and $S=\sum_i m_i$, the Weyl formula and inverse Cartan matrix give

\[
\dim\lambda\leq(1+S)^{N(N-1)/2},
\qquad C_2(\lambda)\geq\frac{S^2}{2N}.
\]

There are at most $(S+1)^{N-2}$ such labels at fixed $S$. With $M=N^2-2$, an elementary Gaussian-sum estimate gives

\[
Z_{SU(N)}(t)
\leq\left(1+\sqrt{\frac{2NM}{t}}\right)^M
\left(1+\sqrt{\frac{\pi N}{t}}\right).
\tag{10}
\]

For $t\asymp g_N^2\asymp N^{-1/2}$, its logarithm is $O(N^2\log N)$. A fixed number of links only multiplies this logarithmic cost. Add the corresponding $\log Z_g(\beta/2)$ to (4).

The physical trace can be restricted to the Gauss-invariant subspace. Its numerator is no larger than the unconstrained positive trace. For the denominator, a radial scalar Gaussian, constant gauge-link wavefunction, and fermion Fock vacuum provide a gauge-invariant trial state with polynomial energy at fixed regulator. The scalar radial multiplier in (7) commutes with the gauge kinetic term and preserves this subspace. Thus the same proof is compatible with Gauss projection.

This extension assumes the explicit stable Hamiltonian structure above. It is not a construction of a supersymmetry-preserving continuum regulator, nor a bound on arbitrary counterterms required by a different discretization.

## Why the continuum midpoint does not follow

The estimate contains inverse powers of the confining coefficient $a$, global mode counts, trial energies, and the point-evaluation norm. Curvature confinement weakens as $R\to\infty$, and the number of modes grows with volume and ultraviolet cutoff. None of these constants has been shown uniform in the limits defining #117.

Finite existence of the limit at every rank cannot repair this defect. For example,

\[
F_N(L)=e^N\left[1-e^{-LN^p/e^N}\right]
\leq LN^p
\]

has a polynomial bound at every fixed cutoff parameter $L$, but tends to $e^N$ as $L\to\infty$ at fixed rank. This is a mathematical warning about nonuniform bounds, not a model of SYM.

Vacuum subtraction does not preserve the positivity estimate used in (9). The free charged-cubic benchmark makes the problem explicit. With a sharp three-momentum cutoff $\Lambda$,

\[
D_{0,\Lambda}(0)=\frac{\Lambda^2}{8\pi^2},
\qquad
D_{\beta,\Lambda}(0)-D_{0,\Lambda}(0)
\longrightarrow\frac{T^2}{12}.
\]

The normalized cubic's diagonal thermal moment is $(4\pi^2)^3D_{\beta,\Lambda}(0)^3$. Subtracting its vacuum value still leaves

\[
\frac{\pi^2}{4}\Lambda^4T^2
+\frac{\pi^4}{6}\Lambda^2T^4
+\frac{\pi^6}{27}T^6+o(1).
\tag{11}
\]

The lower divergent powers reflect other local OPE contributions, not a failure to normalize the individual chiral cubic. Vacuum Wick-ordering the entire six-field product removes those terms as well and leaves $\pi^6T^6/27$. But the actual free midpoint is

\[
G_{\rm free}(\beta/2)=\pi^6T^6.
\]

It is larger by a factor of $27$. Therefore replacing the positive coincident norm in (1) of [midpoint-bound.md](midpoint-bound.md) by that finite Wick-ordered quantity would already give a false inequality in the free benchmark. The renormalized six-field operator is not positive, even though its displayed thermal expectation happens to be positive.

This calculation does not obstruct a more refined estimate that retains the noncoincident Euclidean kernels from the beginning. It does show why protected chiral normalization, a subtraction of the vacuum divergence, or the existence of a finite separated correlator cannot be inserted into the present positive-moment proof as a uniformity argument.

## Result

Fermions and the exponentially large regulated fermion space are not by themselves an obstruction to a polynomial rank bound: confinement, logarithmic partition estimates, and weighted eigenfunction identities produce (9). The unresolved step is a bound for the renormalized local insertion that is uniform in the continuum and prescribed flat limit. No such estimate, and therefore no polynomial bound for the actual SYM midpoint, is established here.
