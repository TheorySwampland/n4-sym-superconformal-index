# Signed current moment from the thermal OPE

## Result

The protected stress-tensor term in the zero-momentum R-current OPE gives the coefficient

\[
\boxed{M_T=-\frac4{45}\frac{\epsilon}{C_J}.}
\tag{1}
\]

The derivation in [protected stress contribution](current-stress-ope.md) uses free-field extraction followed by vacuum projection onto the total stress tensor; it does not infer this coefficient from the black-brane answer.

There is a continuum, contact-independent signed sum rule with a positive rational frequency filter. It isolates (1) without assuming convergence of the ordinary first spectral moment. The full stress-only statement still requires the appropriate planar thermal OPE: besides the marginal selection rule, one needs a gap above dimension four for contributing unprotected single traces and the usual thermal large-N factorization. These conditions are additional physical input, not consequences proved here from the question's integrated-strip convergence.

The dimension-four singlet double trace built from two dimension-two BPS scalars is present. Its leading planar thermal contribution vanishes by color counting and R symmetry, rather than by a nonexistent protection or spectral-gap argument. At finite N its dimension can lie below four, so finite-N first moments cannot be interchanged with the planar limit.

## Convention and dispersion

Let \(j_1=J_1/\sqrt{C_J}\), with \(C_J=3(N^2-1)/(8\pi^4)\), and let \(\rho(\omega)\) be its zero-spatial-momentum commutator spectral density, positive for \(\omega>0\). The normalized vacuum density is

\[
\rho_{\rm vac}(\omega)=\frac{\pi^3}{6}\omega^2.
\]

Write \(g(s)=G_E(\sqrt{s},\mathbf0)\) for the distinguished Euclidean continuation, and \(\delta g=g_\beta-g_{\rm vac}\), \(\delta\rho=\rho_\beta-\rho_{\rm vac}\). The dispersion kernel is

\[
g(s)=P_1(s)+\int_0^\infty\frac{d\omega}{\pi}
\frac{\omega\rho(\omega)}{\omega^2+s},
\tag{2}
\]

where the divergent integral is understood with two subtractions and \(P_1\) records the usual degree-at-most-one local contact freedom. Equation (2) fixes the sign convention: the kernel and the positive-frequency density are positive. Higher-derivative artificial finite counterterms are excluded by the usual power-counting definition of the current distribution. Equivalently, the convergent combination below defines the contact-free observable directly from separated correlators.

The distinction between Euclidean inverse powers, spectral tails, and contact polynomials is explained in [Caron-Huot, arXiv:0903.3958v2, section II.1](https://arxiv.org/html/0903.3958v2#S2.SS1). That paper explicitly assumes an asymptotic expansion of the real-frequency density when transferring a Euclidean OPE to pointwise spectral asymptotics. Its argument does not eliminate possible nonperturbative oscillatory remainders.

For comparison, [Baier, arXiv:0910.3862v1, equation (11)](https://arxiv.org/html/0910.3862v1#S2) treats the inverse-frequency thermodynamic sum rule. It is not a proof of the first-moment identity considered here. Oddness of \(\rho\), applied to the full two-sided dispersion integral, gives the kernel in (2) directly.

## A convergent filtered identity

For \(s>0\), form

\[
\mathcal M_s[g]
=\frac{3s}{2}
\left[g(s)-\frac85g(4s)+\frac35g(9s)\right].
\tag{3}
\]

Both the constant and linear contact polynomials cancel. The elementary identity

\[
\frac1{x+s}-\frac{8/5}{x+4s}+\frac{3/5}{x+9s}
=\frac{24s^2}{(x+s)(x+4s)(x+9s)}
\]

then gives the exact, ultraviolet-convergent expression

\[
\boxed{\mathcal M_s[g]
=\int_0^\infty\frac{d\omega}{\pi}\,
\omega\rho(\omega)w_s(\omega),
\qquad
w_s(\omega)=\frac{36s^3}
{(\omega^2+s)(\omega^2+4s)(\omega^2+9s)}.}
\tag{4}
\]

Here \(0<w_s\leq1\), \(w_s\to1\) pointwise as \(s\to\infty\), and \(w_s=O(\omega^{-6})\) at fixed \(s\). Each unsubtracted thermal and vacuum expression in (4) is finite and positive; their difference is signed. The usual current ultraviolet degree, rather than decay of \(\delta\rho\), suffices for this formula.

All three frequencies can be Matsubara frequencies: take \(\sqrt{s}=2\pi nT\), so the combination uses \(n,2n,3n\). In the Euclidean time representation its test function is

\[
h_n(\tau)=\cos(2\pi nT\tau)
-\frac85\cos(4\pi nT\tau)
+\frac35\cos(6\pi nT\tau).
\]

It vanishes through quadratic order at both endpoints and has leading term \((2\pi nT\tau)^4\) at \(\tau=0\). Therefore it is integrable against the separated zero-momentum vacuum singularity \(G_E(\tau)\sim\pi^2/(6\tau^3)\). This is a continuum observable, not a replacement of the microscopic cutoff by the probing frequency.

If the nonlocal part of the strict planar thermal OPE gives

\[
\delta g(s)=P_1^{\delta}(s)+\frac{M}{s}+o(s^{-1}),
\tag{5}
\]

substitution into (3) immediately yields

\[
\boxed{\lim_{s\to\infty}
\int_0^\infty\frac{d\omega}{\pi}\,
\omega\delta\rho(\omega)w_s(\omega)=M.}
\tag{6}
\]

No differentiated OPE remainder is needed. This is the filtered signed first-moment statement. If additionally \(\int_0^\infty d\omega\,\omega|\delta\rho(\omega)|<\infty\), dominated convergence removes the filter and gives the ordinary first moment. Equation (5) alone does not justify that last step.

## Dimension-four operator census

The homogeneous R-symmetric state admits only R-singlet operators with isotropic Lorentz tensors as one-point functions. Derivative descendants have zero homogeneous one-point functions. The vacuum identity is removed in \(\delta g\). The relevant remaining sectors are as follows.

| Sector | Role at leading planar order |
| --- | --- |
| Total stress tensor, \(\Delta=4\) | Gives (1). |
| Chiral and antichiral exactly marginal scalars, \(\Delta=4\) | Their separated \(JJ\mathcal L\) coefficients vanish by the selection rule below. |
| Konishi and other unprotected singlet single traces | Can contribute at order one; they must have dimension above four for the stress-only form (5). |
| R-nonsinglet BPS operators | Their one-point functions vanish. |
| Singlet \([\mathcal O_{20'}\mathcal O_{20'}]\), planar \(\Delta=4\) | Present, but contributes only at order \(N^{-2}\) under ordinary thermal factorization. |
| Additional spin-two operators with \(\Delta\leq4\) | Would be conserved; an interacting simple theory has only the total stress tensor. |
| Even symmetric spin \(J\geq4\) | Unitarity gives \(\Delta\geq J+2\geq6\). |

The distinction between Konishi and the light double trace is explicit in [Beem–Rastelli–van Rees, arXiv:1612.02363v3, section 4.3.3](https://arxiv.org/html/1612.02363v3#S4.SS3.SSS3). Its strong-coupling double-trace formula, equation (4.3), has dimension \(4-16/N^2+\cdots\). This low-lying multi-trace sector must not be erased by the statement that unprotected string states become heavy.

The strong-coupling single-trace gap is the relevant extra condition. At smaller finite coupling, a Konishi contribution of dimension below four would produce a slower Euclidean term and invalidate a stress-only limit in (6). At an isolated dimension-four crossing its contribution must be included in \(M\). The coefficient (1) remains valid as one OPE term regardless of those cases.

## Marginal selection and contact

The current is a neutral \(Q\bar Q\) descendant of the stress-multiplet primary, whereas the chiral Lagrangian and its conjugate are \(Q^4\) and \(\bar Q^4\) descendants with bonus \(U(1)_Y\) charges \(+2\) and \(-2\). Separated two- and three-point stress-multiplet correlators conserve this charge. Consequently

\[
\langle J J\mathcal O_\tau\rangle_{
\rm separated}
=\langle J J\bar{\mathcal O}_{\bar\tau}\rangle_{
\rm separated}=0.
\tag{7}
\]

The charge assignment and low-point selection rule are given in [Green–Wen, arXiv:2009.01211v2, footnote 14 and appendix A.3](https://arxiv.org/html/2009.01211v2). Section 3.2, particularly equation (3.10), also retains contact terms in integrated marginal insertions. Thus (7) is a statement about the separated Wilson coefficient. It neither requires the thermal marginal one-point function to vanish nor follows merely by differentiating the protected \(C_J\). Marginal insertion contacts and operator-normalization derivatives can cancel in the integrated coupling derivative. They cannot produce a separated \(Q^{-2}\) term in the current OPE.

## Double-trace counting and order of limit

Use unit-normalized single-trace BPS primaries \(O^A\) of dimension two and define

\[
D=\mathcal N_D\sum_A:O^A O^A:,
\qquad \mathcal N_D=O(1).
\]

This paragraph is a large-N counting deduction, conditional on the standard genus expansion in the selected thermal state. R symmetry sets \(\langle O^A\rangle_\beta=0\); therefore the potentially enhanced product of one-point functions vanishes and \(\langle D\rangle_\beta=O(1)\). In the vacuum four-point function determining \(f_{jjD}\), disconnected cross-pairings vanish because \(\langle jO^A\rangle=0\), while normal ordering removes the remaining disconnected contraction. Hence

\[
f_{jjD}=O(N^{-2}),\qquad
f_{jjD}\langle D\rangle_\beta=O(N^{-2}).
\tag{8}
\]

By contrast, a normalized singlet single trace can have a thermal one-point function of order \(N\), compensating its \(O(N^{-1})\) current OPE coefficient. Thus one cannot discard all multi-trace terms using color counting without examining their constituents' one-point functions.

Away from a planar single/double-trace degeneracy, an \(O(N^{-1})\) single-trace admixture in \(D\) still changes its thermal expectation by only \(O(1)\). At a degeneracy one must treat the complete mixing sector together. A single-trace gap above four avoids that issue here.

Even an arbitrarily small finite-N term with dimension \(4-16/N^2+\cdots\) can obstruct an ordinary first moment at infinite frequency. A noninteger dimension \(\Delta\) generically gives \(\delta\rho\sim\omega^{2-\Delta}\), so the weighted moment behaves as \(\int^\infty\omega^{3-\Delta}d\omega\). Its small coefficient does not cure divergence for \(\Delta<4\). The strict planar suppression (8) therefore does not authorize taking the planar limit after the first-moment integral.

## Strong-coupling calibration

Set \(\nu=\beta\omega\) and \(\bar\rho(\nu)=\beta^2\rho(\nu/\beta)\). In the classical limit,

\[
\bar\rho_\infty(\nu)
=2A\nu^2\frac{\sinh(\nu/2)}
{\cosh(\nu/2)-\cos(\nu/2)},
\qquad A=\frac{\pi^3}{12}.
\]

The Poisson-kernel expansion gives

\[
\delta\bar\rho_\infty(\nu)
=4A\nu^2\sum_{m\geq1}e^{-m\nu/2}\cos(m\nu/2).
\]

Absolute integrability of the sum with weight \(\nu\) permits termwise integration. Since \(\int_0^\infty\nu^3e^{-m\nu/2}\cos(m\nu/2)d\nu=-24/m^4\),

\[
\frac1\pi\int_0^\infty d\nu\,\nu\delta\bar\rho_\infty
=-\frac{96A}{\pi}\zeta(4)
=-\frac{4\pi^6}{45}.
\tag{9}
\]

The classical energy density \(\epsilon_\infty=3\pi^2N^2T^4/8\) gives \(\beta^4\epsilon_\infty/C_J\to\pi^6\), so (9) agrees with (1). This is a calibration of the independently protected coefficient. In the free theory the full normalized moment happens to equal (9) as well, but additional conserved spin-two operators contribute there; that numerical coincidence cannot establish universality.

## Positive window and remaining uniformity

The vacuum part of (4) can be evaluated exactly:

\[
\mathcal M_s[g_{\rm vac}]
=\pi^2s^2\left(\frac{27}{20}\log3-\frac85\log2\right).
\tag{10}
\]

For \(0\leq\omega\leq\sqrt{s}\), \(w_s(\omega)\geq9/25\). Thus positivity gives

\[
\int_0^{\sqrt{s}}\frac{d\omega}{\pi}\,\omega\rho_\beta(\omega)
\leq\frac{25}{9}\mathcal M_s[g_\beta].
\tag{11}
\]

If (5) is available in the exact planar theory, (6) and (10) give a large-probe-energy positive bound of order \(s^2\), with a finite signed thermal correction tending to (1). This is a legitimate consequence of the filtered identity; it does not arise by applying positivity to \(\delta\rho\).

The unresolved requirement is uniformity for the original continuation problem. Applying (11) uniformly before the planar limit needs control of the filtered Euclidean combination or its OPE remainder uniformly in N. Locally uniform convergence on the open physical strip does not control its endpoint integral, despite the fourth-order zero of the test function. The zero-momentum estimate also does not by itself bound the full local positive KK measure with arbitrary spatial momenta. Finally, an energy-window polynomial bound and a signed first-moment identity do not control exponentially small oscillatory sectors or the required off-strip resummation.

The new result is therefore a precise continuum signed observable and a conditional positive-window consequence. It resolves the coefficient and contact ambiguity of this sum-rule route, while leaving the planar OPE uniformity and bounce continuation tasks open.
