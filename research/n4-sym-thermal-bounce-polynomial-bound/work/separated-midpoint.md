# A separated-point midpoint estimate

This note retains the separation between the two insertions instead of replacing their correlator by a coincident squared field. It gives an exact real-time filter for the physical midpoint, a conditional Schatten estimate, and a rank-independent ultraviolet bound for the normalized free cubic. The corresponding interacting SYM energy-bound constant and a local thermodynamic estimate remain unknown, so the result does not prove the midpoint hypothesis in [the monodromy criterion](monodromy-bound.md).

The later [protected-family calculation](protected-sector-energy.md) transfers the free constant to the complete interacting block of half-BPS scalar conformal families. It does not bound the remaining operator blocks or the full thermal midpoint. The [form-factor criterion](form-factor-energy-bound.md) specifies a possible all-state extension and the infrared obstacle to its bare perturbative implementation.

The [localization theorem](conformal-moment-localization.md) supplies a further conditional route: a polynomial full energy coefficient and a local near-one Rényi estimate control the exact midpoint filter, including its complete time tail, without a total-volume factor.

## Exact thermal filter

Start with a finite regulator, $\rho=e^{-\beta H}/Z$, and a Hermitian operator $O$. Define

\[
O_{f_\beta}=\int_{\mathbb R}f_\beta(t)e^{itH}Oe^{-itH}\,dt,
\qquad
\widehat f_\beta(\omega)=\int_{\mathbb R}e^{i\omega t}f_\beta(t)\,dt
=\left[\cosh\frac{\beta\omega}{2}\right]^{-1/2}.
\tag{1}
\]

The inverse transform is explicit:

\[
\boxed{f_\beta(t)=
\frac{|\Gamma(1/4+it/\beta)|^2}
{\sqrt2\,\pi^{3/2}\beta}.}
\tag{2}
\]

To obtain it, substitute $y=e^{2x}$ in the Fourier integral of $\cosh^{-\nu}x$. The beta integral gives

\[
\int_{\mathbb R}e^{ikx}\cosh^{-\nu}x\,dx
=\frac{2^{\nu-1}}{\Gamma(\nu)}
\Gamma\!\left(\frac\nu2+\frac{ik}{2}\right)
\Gamma\!\left(\frac\nu2-\frac{ik}{2}\right).
\]

Setting $\nu=1/2$ and rescaling by $\beta/2$ proves (2). The kernel is positive and even, has integral one, and is smooth with all derivatives integrable. Its large-time behavior is proportional to $|t|^{-1/2}e^{-\pi|t|/\beta}$. In particular, it is a Schwartz test function rather than a sharp time cutoff.

The midpoint identity is

\[
\boxed{G_\beta(\beta/2)=\langle O_{f_\beta}^{2}\rangle_\beta.}
\tag{3}
\]

Indeed, in the energy basis,

\[
\langle O_{f_\beta}^{2}\rangle_\beta
=\sum_{m,n}\rho_m|O_{mn}|^2
\operatorname{sech}\!\left[\frac\beta2(E_m-E_n)\right].
\]

Symmetrizing $m,n$ uses the elementary identity

\[
\frac{\rho_m+\rho_n}{2}
\operatorname{sech}\!\left[\frac\beta2(E_m-E_n)\right]
=\sqrt{\rho_m\rho_n},
\]

which is exactly the midpoint spectral weight. Equal-energy terms are included because $\widehat f_\beta(0)=1$.

For a local continuum field, (3) can be read through the positive thermal spectral measure or through regulated limits when its midpoint norm exists. It is not a subtraction of $O(0)^2$, and it does not require evaluating a raw off-strip trace. The time-smearing is an exact representation of the midpoint quantity, not a replacement of the observable by a freely chosen smeared probe. Establishing a polynomial bound on this filtered field is still a dynamical task.

## Heat-kernel inequality

Choose fixed energy units and take $H\geq0$, $Q=1+H$. Suppose the renormalized point field is a quadratic form for which

\[
K_s=\|Q^{-s}OQ^{-s}\|<\infty
\tag{4}
\]

for some fixed $s>0$. Suppose also that $\operatorname{Tr}(e^{-\beta H}Q^{4s})<\infty$. Let $A=Q^{-s}OQ^{-s}$ and $B=Q^se^{-\beta H/4}$. Schatten Hölder, with exponents $4,\infty,4$, gives

\[
\begin{aligned}
G_\beta(\beta/2)
&=Z^{-1}\|e^{-\beta H/4}Oe^{-\beta H/4}\|_2^2\\
&=Z^{-1}\|BAB\|_2^2
\leq K_s^2 Z^{-1}\|B\|_4^4.
\end{aligned}
\]

Consequently,

\[
\boxed{G_\beta(\beta/2)
\leq K_s^2\langle Q^{4s}\rangle_\beta.}
\tag{5}
\]

The partition function cancels at the same inverse temperature. There is no factor $Z(\beta/2)^2/Z(\beta)$ and no coincident $\langle O^2\rangle$. If (4) is uniform in an ultraviolet regulator, (5) remains an ultraviolet-safe statement whenever the energy moments have a controlled limit.

The logarithmic partition estimate in [regulated-midpoint.md](regulated-midpoint.md) supplies one way to bound fixed energy moments at a finite regulator. It does not automatically supply the uniform point-field constant (4). Conversely, an energy bound on $O$ alone does not make a global energy moment uniform in spatial volume.

## A direct free-field constant

The point-field constant can be controlled explicitly in the free benchmark, independently of the number of species. Consider $m$ canonical real free scalars on the unit three-sphere and a Hermitian homogeneous cubic Wick polynomial

\[
O=T_{abc}:\phi_a\phi_b\phi_c:,
\qquad T_{abc}=T_{(abc)}\in\mathbb R,
\]

whose flat vacuum two-point function is $|x|^{-6}$. Since the elementary propagator is $1/(4\pi^2|x|^2)$, vacuum normalization fixes

\[
\|T\|_{\rm HS}=\frac{(2\pi)^3}{\sqrt6}.
\tag{6}
\]

Let $P(E)$ be the spectral projection onto total free energy at most $E$, with vacuum energy set to zero. Frequencies on the unit sphere are $n\geq1$. At a fixed spatial point, the scalar annihilation wavefunction restricted to $n\leq E$ obeys

\[
\|g_E/\sqrt\omega\|^2
=\sum_{n\leq E,\ell}\frac{|Y_{n\ell}(x)|^2}{2n^2}
=\frac{\lfloor E\rfloor}{4\pi^2},
\]

because the frequency-$n$ harmonic multiplicity is $n^2$ and $\operatorname{vol}(S^3)=2\pi^2$. Thus the vector annihilation map over all species satisfies

\[
\|(a_a(g_E))_aP(E)\|
\leq\|g_E/\sqrt\omega\|\,\|H^{1/2}P(E)\|
\leq\frac E{2\pi}.
\tag{7}
\]

There is no factor of $m$: the sum over species is already part of the total free Hamiltonian. In a normally ordered cubic, initial and final energies at most $E$ force each created or annihilated frequency to be at most $E$. After annihilations and before the final creations, the intermediate energy also stays at most $E$. Each of the eight creation/annihilation terms can therefore be bounded using (7) three times. The operator norm of each splitting of the tensor $T$ is no larger than its Hilbert–Schmidt norm. Hence

\[
\boxed{\|P(E)OP(E)\|\leq\frac8{\sqrt6}E^3.}
\tag{8}
\]

This applies to the real polarization of the normalized free SU(N) cubic. The Gauss-invariant projection only restricts the Hilbert space and cannot increase the norm. Free gauge and fermion spectator energies are positive and do not spoil the scalar estimate. The bound is uniform in rank and in an elementary frequency cutoff. It concerns the zero-coupling benchmark, not $\lambda_N=\sqrt N$.

There is an explicit conversion from (8) to (4). In general, if $\|P(E)OP(E)\|\leq CE^\Delta$, then

\[
Q^{-s}=s\int_0^\infty(1+u)^{-s-1}P(u)\,du
\]

and $\|P(u)OP(v)\|\leq C\max(u,v)^\Delta$ imply, for $s>\Delta$,

\[
K_s\leq2sC\left[
B(\Delta+1,s-\Delta)-B(\Delta+1,2s-\Delta)
\right].
\tag{9}
\]

The formula follows by splitting the double integral into $u\geq v$ and $v\geq u$. For the normalized cubic and $s=4$,

\[
\boxed{K_4\leq\frac{552}{35\sqrt6}.}
\tag{10}
\]

The condition $s>3$ cannot be dropped in this example. The normalized vacuum cylinder correlator has spectral expansion

\[
(2\sinh(t/2))^{-6}
=\sum_{n\geq0}\binom{n+5}{5}e^{-(n+3)t}.
\]

Thus $Q^{-s}O|0\rangle$ has squared norm containing a tail proportional to $\sum n^{5-2s}$, which diverges for $s\leq3$. The necessity concerns this symmetric energy damping; it is not a lower bound on the actual thermal midpoint.

The general free-field phase-space setting and Wick-field energy exponent are discussed in [Bostelmann, math-ph/0409070v3, Appendix A, Theorem A.1 and Eqs. (A11), (A21)](https://arxiv.org/pdf/math-ph/0409070v3). Equations (6)–(10) give the explicit species-independent constant needed here rather than importing a uniform species estimate from that source.

## The filter turns two-sided bounds into a one-sided bound

The exact kernel also gives a useful operator formulation. Take an integer $s\geq1$ and a bounded $A=Q^{-s}OQ^{-s}$. For a test function $f$, write

\[
\mathcal T_f(A)=\int_{\mathbb R}f(t)e^{itH}Ae^{-itH}\,dt.
\]

If $f,f',\ldots,f^{(s)}$ are integrable, integration by parts gives
$\operatorname{ad}_H^k\mathcal T_f(A)=i^k\mathcal T_{f^{(k)}}(A)$ as bounded operators. The binomial commutator identity then yields

\[
O_fQ^{-2s}
=Q^s\mathcal T_f(A)Q^{-s}
=\sum_{k=0}^s\binom sk i^k
\mathcal T_{f^{(k)}}(A)Q^{-k}.
\]

Therefore

\[
\boxed{\|O_fQ^{-2s}\|
\leq K_s\sum_{k=0}^s\binom sk\|f^{(k)}\|_1.}
\tag{11}
\]

The point field need not have a one-sided energy bound, since $O|0\rangle$ is singular; the filtered field can have one. All derivatives of (2) meet the condition, with $\|f_\beta^{(k)}\|_1=\beta^{-k}\|f_1^{(k)}\|_1$. At fixed positive $\beta$ this introduces no rank dependence. Applying (11) to (3) again gives a bound by a fixed global energy moment. Its potential advantage is that it identifies an exponentially time-localized Hermitian observable for a future local-energy estimate.

## Missing interacting and thermodynamic estimates

Neither protected dimension nor vacuum normalization gives the all-state constant $K_{s,N}$ for the interacting theory. Dilation covariance of a Minkowski energy compression implies $\|P(E)O_NP(E)\|=E^3\|P(1)O_NP(1)\|$ if the latter exists, but does not bound its rank dependence or automatically translate it to a compact-cylinder estimate. [Bostelmann, math-ph/0502004v3, section II, Eq. (3)](https://arxiv.org/html/math-ph/0502004v3#S2) explicitly works with polynomially energy-bounded fields; it does not establish a rank-uniform theorem for this SYM sequence.

Global energy is a separate obstruction even in the free benchmark. Thermal total energy is extensive in volume. The energy moments on the right of (5) can therefore diverge in the sphere-to-flat limit although the actual local midpoint is finite. A change of energy units or a bound on the total energy cannot substitute for a volume-uniform estimate of a local thermal observable.

Replacing $H$ by an averaged local energy is a meaningful next task, but a suitable theorem is additional input. [Sanders, *Stress Tensor Bounds on Quantum Fields*, CMP 405 (2024), section 5](https://link.springer.com/article/10.1007/s00220-024-05017-3) treats a smeared massive minimally coupled free scalar and a point-field result in $1+1$ dimensions; higher-dimensional point estimates and the massless extension are not supplied as theorems there. It does not provide a local bound for the interacting four-dimensional cubic.

Ordinary thermal supersymmetry cannot remove these gaps by replacing the filtered norm with a protected vacuum correlator. The conditional Gaussian argument in [midpoint-bound.md](midpoint-bound.md) also concerns one real scalar at a time. Its inequality does not preserve the charged cancellations of a renormalized cubic at separated insertions once the other scalars and fermions are integrated. What is needed is a uniform bound on the renormalized field itself, or directly on the filtered thermal norm (3), not a subtraction of a positive coincident moment.

The result is a concrete separated-point route with no false positivity subtraction: (3) is an exact thermal identity, (5) is an ultraviolet-safe conditional inequality, and (8)–(10) provide a full free-field benchmark. The interacting rank constant and the local thermodynamic bound remain unresolved.
