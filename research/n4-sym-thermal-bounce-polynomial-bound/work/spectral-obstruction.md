# Positive spectral model with an unbounded continuation exponent

## Status

This is an exact mathematical construction, derived during the initial exploration on 2026-11-01. It shows that several useful thermal-correlator properties, even together, do not supply the rank-dependent estimate requested in [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md). It is **not a counterexample in N=4 SYM**, and no realization as a local four-dimensional CFT is established.

The properties retained are positive thermal spectral weights, KMS reflection in the physical strip, the normalized short-distance singularity, a locally finite dimension-ordered power expansion, finite continuation on the required path, eventual positivity of the OPE-like coefficients at each rank, and the usual leading fixed-rank cumulative coefficient asymptotic. A second version also has genuine monodromy. Nevertheless, the selected continuation grows exponentially in a rank parameter, while the added term and all its fixed-order derivatives are exponentially small on compact subsets of the physical strip.

## Positive spectral representation

Set the dimensionless inverse temperature to one. If a nonnegative measure \(q(d\omega)\) on \([0,\infty)\) gives a finite integral for \(0<x<1\), then

\[
g(z)=\int_0^\infty
\left(e^{-\omega z}+e^{-\omega(1-z)}\right)q(d\omega),
\qquad 0<\operatorname{Re}z<1,
\]

obeys

\[
g(z)=g(1-z),\qquad g(x)>0,\qquad |g(x+iy)|\leq g(x).
\]

The two exponential terms give the usual positive spectral weights with relative factor \(e^{-\omega}\); equivalently the positive-frequency commutator weight is \((1-e^{-\omega})q(d\omega)\). They also give the elementary reflection-positive quadratic form

\[
\sum_{i,j}\overline{c_i}c_jg(t_i+t_j)
=\int q(d\omega)\left[
\left|\sum_jc_je^{-\omega t_j}\right|^2
+e^{-\omega}\left|\sum_jc_je^{\omega t_j}\right|^2
\right]\geq0,
\qquad 0<t_j<\tfrac12.
\]

Here KMS means the strip relation and the corresponding boundary relation between the two operator orderings. It does **not** mean that the analytic continuation of this one ordering must be a globally single-valued periodic function. Periodically gluing a time-ordered Euclidean correlator can select a different ordering or branch; replacing the continued value by a shifted point in the physical strip would discard the effect under discussion.

## Atomic construction

Let

\[
g_0(z)=z^{-6}+(1-z)^{-6},\qquad
\Omega_N=N^2,\qquad \varepsilon_N=e^{-a\Omega_N},
\qquad 0<a<\tfrac12,
\]

and define

\[
g_N(z)=g_0(z)+\varepsilon_N
\left(e^{-\Omega_Nz}+e^{-\Omega_N(1-z)}\right),
\qquad h_N(z)=z^6g_N(z).
\]

The spectral measure is

\[
q_N(d\omega)=\frac{\omega^5}{\Gamma(6)}\,d\omega
+\varepsilon_N\delta_{\Omega_N}(d\omega).
\]

Thus all the preceding spectral properties hold exactly. The normalization is \(h_N(r)\to1\) as \(r\downarrow0\), separately for each \(N\). The power expansion is

\[
h_N(z)=1+\sum_{k\geq0}A_{k,N}z^{6+k},
\]

\[
A_{k,N}=\binom{k+5}{5}
+\varepsilon_N\frac{\Omega_N^k}{k!}
\left((-1)^k+e^{-\Omega_N}\right).
\]

It converges absolutely for \(|z|<1\). The atom is entire and introduces no new singularity. For every fixed \(N\), the factorial term is negligible compared with the positive polynomial baseline as \(k\to\infty\); in particular the coefficients are eventually positive. Since \(k!\geq(k/e)^k\), positivity already holds for every \(k\geq\lceil e\Omega_N\rceil\). The location of the eventual-positive tail is therefore only polynomial in \(N\).

For fixed \(N\), the cumulative coefficients obey

\[
\sum_{6+k\leq L}A_{k,N}\sim\frac{L^6}{\Gamma(7)}
\qquad(L\to\infty).
\]

Indeed, the binomial sum has that asymptotic, and the perturbation has an absolutely summable coefficient sequence at fixed \(N\). Its absolute coefficient sum can still be exponentially large in \(N\). Eventual positivity and a polynomial onset scale do not bound the preceding signed coefficients.

## Physical-strip invisibility

For the atomic perturbation \(\Delta g_N=g_N-g_0\), every fixed nonnegative integer \(m\) satisfies

\[
\sup_{\eta\leq\operatorname{Re}z\leq1-\eta}
|\partial_z^m\Delta g_N(z)|
\leq2\Omega_N^m e^{-(a+\eta)\Omega_N},
\qquad 0<\eta<\tfrac12.
\]

Consequently all fixed-order derivatives of \(h_N-h_0\) are exponentially small on every compact subset of the physical strip. Every fixed power-series coefficient of the perturbation is also smaller than any inverse power of \(N\). Any expansion that sees only finitely many orders in \(1/N\) would miss it.

## Endpoint amplification

Use precisely the path and endpoint in the problem:

\[
r_b=2^{-1/2},\qquad
\gamma(s)=r_be^{3\pi is/4},\qquad
z_b=\frac{-1+i}{2}.
\]

In the atomic model the added function is entire, so continuation along \(\gamma\) gives its ordinary value. Since \(|z_b|^6=1/8\),

\[
|h_N(z_b)|\geq
\frac18 e^{(1/2-a)\Omega_N}
-\frac18 e^{-(3/2+a)\Omega_N}
-|h_0(z_b)|.
\]

For example, \(a=1/4\) and \(\Omega_N=N^2\) give exponential growth \(e^{N^2/4}\), up to fixed multiplicative and additive constants. If the bookkeeping central charge is \(c_N=(N^2-1)/4\), then

\[
\lim_{N\to\infty}\frac{\log(1+|h_N(z_b)|)}{\log c_N}=\infty.
\]

The parameter \(c_N\) here is only a comparison sequence; this construction does not produce a stress tensor or an actual CFT central charge.

## Monodromy refinement

Fix a noninteger \(\alpha\in(1,6)\), for example \(\alpha=3/2\), and use branches that are positive on \(0<z<1\). Define

\[
b_\alpha(z)=z^{-6}+(1-z)^{-6}+[z(1-z)]^{-\alpha},
\]

\[
\widetilde g_N(z)=b_\alpha(z)
+\varepsilon_N\left[
e^{-\Omega_Nz}z^{-\alpha}
+e^{-\Omega_N(1-z)}(1-z)^{-\alpha}
\right],\qquad
\widetilde h_N(z)=z^6\widetilde g_N(z).
\]

This remains a positive symmetric spectral model. The product term has the representation

\[
[z(1-z)]^{-\alpha}
=\frac1{\Gamma(\alpha)^2}
\int_0^\infty\!\int_0^\infty
s^{\alpha-1}t^{\alpha-1}e^{-sz-t(1-z)}\,ds\,dt.
\]

Splitting the integration into \(s>t\) and \(s<t\) gives a nonnegative symmetric spectral density

\[
f_\alpha(\omega)=\frac1{\Gamma(\alpha)^2}
\int_0^\infty e^{-t}t^{\alpha-1}(t+\omega)^{\alpha-1}\,dt.
\]

The added term has spectral density

\[
\varepsilon_N\,
\frac{(\omega-\Omega_N)^{\alpha-1}}{\Gamma(\alpha)}
\mathbf1_{\omega>\Omega_N}.
\]

The leading short-distance singularity is still \(z^{-6}\), since \(\alpha<6\). On the universal cover of \(0<|z|<1\), the dimension-ordered expansion is

\[
\widetilde h_N(z)
=1+\sum_{k\geq0}B_{k,N}z^{6+k}
+\sum_{k\geq0}C_{k,N}z^{6-\alpha+k},
\]

\[
B_{k,N}=\binom{k+5}{5}
+\varepsilon_Ne^{-\Omega_N}
\sum_{j=0}^k\frac{\Omega_N^j}{j!}
\frac{(\alpha)_{k-j}}{(k-j)!}>0,
\]

\[
C_{k,N}=\frac{(\alpha)_k}{k!}
+\varepsilon_N\frac{(-\Omega_N)^k}{k!}.
\]

Both series converge absolutely on compact subsets of this cover. The two dimension towers are distinct because \(\alpha\) is not an integer, and together they have finitely many entries below every finite cutoff. Since \(\alpha>1\), the baseline \((\alpha)_k/k!\geq1\); the same factorial bound proves \(C_{k,N}>0\) for \(k\geq\lceil e\Omega_N\rceil\). Thus the entire dimension-ordered sequence is eventually positive at each finite rank. The cumulative sum still has leading behavior \(L^6/\Gamma(7)\): the extra positive tower and the mirrored shifted term contribute \(O_N(L^\alpha)\), whereas the remaining factorial series has a finite absolute sum.

The factor \(z^{-\alpha}\) acquires \(e^{-2\pi i\alpha}\) under a positive circuit of the origin, so this version has genuine nontrivial monodromy. The branch on \(\gamma\) has \(\arg z_b=3\pi/4\). Along this path, \(1-z\) never encircles zero. The endpoint estimate is

\[
|\widetilde h_N^\gamma(z_b)|\geq
r_b^{6-\alpha}e^{(1/2-a)\Omega_N}
-r_b^6|1-z_b|^{-\alpha}e^{-(3/2+a)\Omega_N}
-|z_b^6b_\alpha^\gamma(z_b)|.
\]

The last term is an \(N\)-independent finite constant. This proves the same superpolynomial growth. On a closed physical substrip, the \(m\)-th derivative of the perturbation is bounded by

\[
2e^{-(a+\eta)\Omega_N}
\sum_{j=0}^m\binom mj\Omega_N^{m-j}
(\alpha)_j\eta^{-\alpha-j},
\]

so its fixed-order derivatives remain exponentially small there.

## Intermediate coefficient growth

The monodromic construction also makes the gap in a cutoff-only argument explicit. Let \(k_N\) be the largest odd integer not exceeding \(\Omega_N=N^2\). Stirling's formula gives

\[
\log|C_{k_N,N}|=(1-a)\Omega_N+O(\log\Omega_N).
\]

The positive baseline in \(C_{k_N,N}\) is only a power of \(k_N\), so it does not cancel this negative exponential term. At the auxiliary radius from problem 117,

\[
r_{0,N}=r_be^{1/N},
\]

the magnitude of the corresponding single weighted OPE term obeys

\[
\log\left|C_{k_N,N}r_{0,N}^{6-\alpha+k_N}\right|
=\left(1-a-\tfrac12\log2\right)N^2+N+O(\log N).
\]

The quadratic coefficient is positive throughout \(0<a<1/2\). Since the difference between two adjacent dimension-ordered partial sums is exactly this term, at least one of those partial sums has magnitude at least half its magnitude. Therefore the model's \(M_N(r_{0,N})\) grows exponentially even though all coefficients beyond a dimension of order \(N^2\) are positive. This calculation uses exact distinct-dimension grouping: the noninteger tower cannot be canceled by an integer-dimension term at the same cutoff.

## Scope of the obstruction

Both constructions can be assigned the dimensionally correct thermal scaling

\[
G_{N,\beta}(\tau)=\beta^{-6}g_N(\tau/\beta),
\qquad H_{N,\beta}(z)=z^6g_N(z),
\]

and similarly for the monodromic version. This is scaling covariance of the functions, not a construction of one common Hamiltonian and local operator realizing the entire temperature family.

What is proved:

* Positive spectral weights, KMS reflection, and even exponentially accurate physical-strip control leave room for exponential amplification after the prescribed continuation.
* Finite-rank OPE convergence, eventual positivity, a polynomial threshold for that positivity, and fixed-rank cumulative Tauberian asymptotics do not eliminate this mechanism.
* A perturbative expansion that is uniformly accurate on physical-strip compact subsets to every algebraic order can miss the endpoint contribution entirely.
* Genuine anomalous-power monodromy can be included without changing any of these conclusions.

What is not proved:

* Neither model satisfies the complete four-dimensional conformal bootstrap, a specified local operator algebra, N=4 superconformal selection rules, or the sphere-to-flat prescription.
* The symbols labeling powers in these expansions have not been realized as dimensions and thermal one-point data of actual conformal primaries.
* The models give no counterexample to the fixed SU(N) SYM sequence and no reason that its exact nonperturbative contribution must have this form.

The practical implication is narrower: a proof of the requested proposition needs genuinely additional information controlling the selected theory's intermediate spectral/OPE data or its continuation. A cutoff scale, spectral positivity, or a physical-strip perturbative expansion alone cannot provide that missing estimate.
