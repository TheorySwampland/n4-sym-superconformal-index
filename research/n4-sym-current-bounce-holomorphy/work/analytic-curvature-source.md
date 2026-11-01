# Analytic curvature source and the summed massive exchange

An analytic norm for the complete curvature source is enough to extend the [massive-current remainder theorem](massive-current-remainder.md) beyond any finite vertex truncation. The relevant quantity is \(\|e^{\tau\sqrt P}J\|\), where \(P\) is the positive static radial operator. It controls every derivative coefficient and gives a Gevrey-2 remainder on the current's complex frequency line. A weighted version controls an entire scalar tower. Positivity of the curvature coefficients alone supplies no uniform analytic radius.

The theorem below concerns the specified radial exchange model. Establishing its source norm for the invariant IIB thermal response requires information about arbitrary background multiplicity, the current insertion, and their field/source map; the completed vacuum cubic projections do not provide that norm.

## Summed source

Keep the dimensionless operator and radial space

\[
P=-x^2\partial_x[(1-x)\partial_x],
\qquad H=L^2((0,1),dx/x^2),
\qquad 0<x<1.
\]

The complete source is \(J(x)=x^2F(x)\), where \(F\) can encode infinitely many curvature powers. When its Taylor series converges on the physical interval,

\[
J(x)=\sum_{k\geq2}a_kx^k.
\tag{1}
\]

Analytic continuation of \(F\) along a neighborhood of \([0,1]\) is also allowed; the operator estimate does not require a single Taylor disk centered at zero. The preserved factor \(x^2\) gives the correct normalizable endpoint behavior for these curvature-shaped sources.

Let

\[
\Omega_\delta=\{z:\operatorname{dist}(z,[0,1])<\delta\},
\quad 0<\delta\leq1,
\qquad
M_\delta(J)=\sup_{z\in\Omega_\delta}|J(z)/z^2|.
\tag{2}
\]

The quotient at zero is defined by its holomorphic value. A sufficient coefficient condition is

\[
\sum_{k\geq2}|a_k|(1+\delta)^{k-2}<\infty,
\tag{3}
\]

which bounds (2) by the displayed sum. Uniform control of (2), rather than separate estimates at every fixed \(k\), is the input needed to sum the source before estimating the exchange.

## Analytic derivative estimate

Conjugating by the boundary factor gives

\[
Q:=x^{-2}Px^2
=-x^2(1-x)\partial_x^2+(5x^2-4x)\partial_x+(4x-2).
\tag{4}
\]

Its three coefficients have absolute bounds \(8,28,10\) on \(\Omega_\delta\). On a nested pair of domains separated by \(d\leq1\), Cauchy's estimate therefore gives

\[
\|QF\|_{\Omega_{r-d}}
\leq(16d^{-2}+28d^{-1}+10)\|F\|_{\Omega_r}
\leq54d^{-2}\|F\|_{\Omega_r}.
\]

Use \(N\) steps of width \(\delta/N\), then \(N^{2N}\leq(e^2/4)^N(2N)!\). Since \(\|x^2h\|_H\leq\|h\|_\infty/\sqrt3\),

\[
\boxed{
\|P^NJ\|_H
\leq\frac{M_\delta(J)}{\sqrt3}
B_\delta^N(2N)!,
\qquad B_\delta=\frac{54e^2}{4\delta^2}.
}
\tag{5}
\]

The constants are convenient bounds, not sharp radii. Analyticity, the preserved \(x^2\) factor, and horizon regularity place \(J\) in \(D(P^N)\) for every \(N\). Thus (5) is an estimate for powers of the self-adjoint operator, not only a formal differential expression.

## Spectral analytic norm

A sharper, intrinsic source norm is

\[
\mathcal A_\tau(J)=\|e^{\tau\sqrt P}J\|_H,
\qquad \tau>0.
\tag{6}
\]

The elementary inequality \(y^{2N}\leq(2N)!e^y\) and the spectral theorem imply

\[
\boxed{\|P^NJ\|_H\leq
\mathcal A_\tau(J)\tau^{-2N}(2N)!.}
\tag{7}
\]

The position-space condition above implies this norm is finite. Summing the \(\cosh(\tau\sqrt P)\) series using (5), and using \(e^{\tau\sqrt P}\leq2\cosh(\tau\sqrt P)\) in the spectral norm, gives

\[
\mathcal A_\tau(J)
\leq\frac{2M_\delta(J)}{\sqrt3(1-B_\delta\tau^2)},
\qquad 0<\tau<B_\delta^{-1/2}.
\tag{8}
\]

The [Mehler–Fock calculation](massive-resolvent-scale.md) makes (6) explicit. Set \(z=2/x-1\), \(t(s)=s^2+1/4\), and

\[
\mathcal F_J(s)=\int_1^\infty J\!\left(\frac2{z+1}\right)
P_{-1/2+is}(z)\,dz.
\]

Then

\[
\mathcal A_\tau(J)^2
=\frac12\int_0^\infty s\tanh(\pi s)
e^{2\tau\sqrt{s^2+1/4}}|\mathcal F_J(s)|^2ds.
\tag{9}
\]

For a monomial, the exact transform is

\[
\begin{aligned}
\mathcal F_k(s)
&=\frac{2|\Gamma(k-1/2+is)|^2}{\Gamma(k)^2}\\
&=\frac{2\pi}{\cosh\pi s}
\frac{\prod_{j=0}^{k-2}[t(s)+j(j+1)]}{[(k-1)!]^2}>0.
\end{aligned}
\tag{10}
\]

Consequently a geometrically bounded coefficient series can be summed directly in spectral space. The positivity in (10) holds for each monomial transform, even though the conical eigenfunction itself oscillates in the radial integration variable.

## Exact generating-function majorant

Take

\[
J_q(x)=\frac{x^2}{1-qx},\qquad 0<q<1.
\]

In the \(z\) coordinate it is \((2/q)[(z+1-2q)^{-1}-(z+1)^{-1}]\). Applying [DLMF 14.20.13](https://dlmf.nist.gov/14.20#vi), continued analytically in its denominator parameter from values above one to \(1-2q\in(-1,1)\), gives

\[
\boxed{
\mathcal F_q(s)=\frac{2\pi}{q}\operatorname{sech}(\pi s)
\left[P_{-1/2+is}(1-2q)-1\right].
}
\tag{11}
\]

Put \(\theta=2\arcsin\sqrt q\) and \(a(q)=\pi-\theta=2\arccos\sqrt q\). The conical integral representation, [DLMF 14.20.9](https://dlmf.nist.gov/14.20#iv), gives by endpoint Laplace asymptotics

\[
P_{-1/2+is}(\cos\theta)
\sim\frac{e^{\theta s}}{\sqrt{2\pi s\sin\theta}},
\qquad
\mathcal F_q(s)
\sim\frac{\sqrt{8\pi}}{q\sqrt{\sin\theta}}
s^{-1/2}e^{-a(q)s}.
\tag{12}
\]

Therefore

\[
\mathcal A_\tau(J_q)<\infty
\quad\Longleftrightarrow\quad \tau<a(q).
\tag{13}
\]

If \(|a_k|\leq Mq^{k-2}\), (10) and absolute convergence give the useful majorant

\[
|\mathcal F_J(s)|\leq M\mathcal F_q(s),
\qquad
\mathcal A_\tau(J)\leq M\mathcal A_\tau(J_q).
\tag{14}
\]

A common \(q\leq q_*<1\), fixed \(\tau<a(q_*)\), and a uniform \(M\) thus provide a common analytic norm. In contrast, positive coefficients and convergence at \(x=1\) alone do not provide such a margin.

The all-source resummation changes a quantitative feature of the finite monomial example. The source \(x^2\) has spectral decay rate \(\pi\), whereas every fixed \(q>0\) in (11) has the smaller rate \(a(q)\). Even an arbitrarily weak nonzero tail proportional to \(x^2/(1-qx)\) eventually changes the sharp rate. A finite vertex truncation cannot determine this rate.

The diagonal resolvent still has genuine Gevrey-2 growth. Its positive spectral density for \(J_q\) has asymptotic form

\[
\frac12s\tanh\pi s\,|\mathcal F_q(s)|^2
\sim D_qe^{-2a(q)s},
\qquad D_q=\frac{4\pi}{q^2\sin\theta}.
\]

Thus its derivative moments satisfy

\[
\langle J_q,P^NJ_q\rangle
\sim D_q\frac{\Gamma(2N+1)}{[2a(q)]^{2N+1}}.
\tag{15}
\]

The Gevrey order remains two, while its constants depend on the full generating source. For the mixed current exchange, the estimates below are upper bounds; positivity of (15) does not rule out cancellations in a different mixed contraction.

## Current remainder after source resummation

Let \(g_n\) be the canonical scalar–Maxwell insertion from [the current model](massive-current-remainder.md), on \(\operatorname{Re}n=\sigma\in(1/2,1)\). That calculation gives \(\|g_n\|_H\leq C_\sigma(1+|n|)^{14}\). Define the bilinear pairing

\[
\mathcal E_n(m;J)=\int_0^1g_n(x)[(m^2+P)^{-1}J](x)\frac{dx}{x^2}.
\]

The finite resolvent identity acts on the summed source directly. Using (7),

\[
\boxed{
\left|\mathcal E_n-
\sum_{k=0}^{N-1}\frac{(-1)^k}{m^{2k+2}}
\int g_nP^kJ\frac{dx}{x^2}\right|
\leq C_\sigma\mathcal A_\tau(J)
\frac{(2N)!}{\tau^{2N}m^{2N+2}}
(1+|n|)^{14}.
}
\tag{16}
\]

This bound sums all curvature vertices before any large-mass expansion. For every fixed \(N,A\), the error on \(|n|\leq A\log m\) is \(O(m^{-2N-2}(\log m)^{14})\). At \(N\) nearest to \(m\tau/2\), Stirling's formula gives an upper bound of order

\[
C_\sigma\mathcal A_\tau(J)(1+|n|)^{14}
\sqrt\tau\,m^{-3/2}e^{-m\tau}.
\tag{17}
\]

This is a mixed-resolvent upper bound, not the sharp fixed-sign diagonal remainder. Since (16) holds on the entire complex line in this static exchange model, it can also be integrated against the exponentially damped Euclidean contour kernel to obtain the corresponding fixed-order estimate on any narrower physical strip. If a more general insertion is controlled only on the logarithmic segment, the existing [vertical-frequency transfer theorem](vertical-frequency-transfer.md) supplies the relevant finite-order route after its exact-tail hypothesis is established.

## Uniform scalar-tower criterion

Let scalar fields be indexed by \(\ell\), with masses \(m_\ell=\mu_\ell m_*\), \(\mu_\ell\geq1\). Allow their current insertions to have bounds

\[
\|G_{\ell,n}\|_H\leq C_\ell(1+|n|)^p
\]

with one common exponent \(p\). This includes fixed coupling constants and permits a more general insertion than a constant times \(g_n\). Let \(J_\ell\in D(e^{\tau_\ell\sqrt P})\), and assume

\[
\boxed{
\mathcal S:=\sum_\ell C_\ell\mu_\ell^{-2}
\mathcal A_{\tau_\ell}(J_\ell)<\infty,
\qquad
\tau_*:=\inf_\ell(\mu_\ell\tau_\ell)>0.
}
\tag{18}
\]

Then the summed exchange converges absolutely, with magnitude at most \(\mathcal S(1+|n|)^pm_*^{-2}\). Its finite derivative expansion can be summed term by term, and the total remainder obeys

\[
\boxed{
|\mathcal R^{\rm tower}_{N,n}|
\leq\mathcal S(1+|n|)^p
\frac{(2N)!}{\tau_*^{2N}m_*^{2N+2}}.
}
\tag{19}
\]

Indeed, each remainder is bounded by \(C_\ell\mu_\ell^{-2}\mathcal A_{\tau_\ell}(J_\ell)\) times the common factors in (19), using \((\mu_\ell\tau_\ell)^{-2N}\leq\tau_*^{-2N}\). The same argument bounds every coefficient. When the source and insertion data are independent of \(m_*\), this is a uniform Gevrey-2 expansion in \(m_*^{-2}\). If they themselves vary with the coupling, (19) remains a uniform resolvent estimate when (18) is uniform, but their own coupling dependence must also be expanded with a controlled remainder before claiming a full string-coupling asymptotic series.

The condition on the radii need not be a level-independent \(\tau_\ell\). Their decrease can be compensated by increasing masses: \(\mu_\ell\tau_\ell\geq\tau_*\) is sufficient. The weighted amplitude sum \(\mathcal S\) remains essential. Hagedorn state counting alone supplies neither its finiteness nor its coupling uniformity. Any field mixing or additional current vertex must be included in the data whose norms enter (18), rather than omitted after this scalar criterion is applied.

## Vertex information that would imply the norm

Choose canonically normalized massive fields, a specified off-shell action and curvature basis, and the map to the physical boundary current. Suppose its radial source coefficients have the convention

\[
J_\ell(x)=\sum_{k\geq2}\frac{\Gamma_{\ell;k}}{k!}x^k.
\]

The precise placement of the symmetry factor is part of this convention. A sufficient bound is

\[
|\Gamma_{\ell;k}|\leq k!\,A_\ell R^{-k},
\qquad R>1+\delta,
\tag{20}
\]

with one common \(R\). Summing the absolute series gives

\[
M_\delta(J_\ell)
\leq\frac{A_\ell}{R^2[1-(1+\delta)/R]}.
\tag{21}
\]

Equations (8), (18), and (21) then give the required tower estimate if the corresponding weighted \(A_\ell\) sum is finite. Factorial growth of an unsymmetrized \(k\)-leg vertex is compatible with (20); it is not by itself a zero-radius conclusion.

A background-leg expansion need not coincide term by term with powers of the radial curvature coordinate. For that situation the more direct sufficient input is

\[
\frac1{k!}
\left\|e^{\tau_\ell\sqrt P}
V_{\ell;k}[\Psi_{\rm bg},\ldots,\Psi_{\rm bg}]\right\|_H
\leq A_\ell R^{-k},
\qquad R>1.
\tag{22}
\]

Here the norm is taken after the derivatives, sphere and spacetime contractions, and background profiles have been applied. Summing over \(k\) bounds \(\mathcal A_{\tau_\ell}(J_\ell)\) directly. A similar estimate for the current insertion and induced local terms is needed to identify this bounded exchange with the physical response. It is sufficient to establish these estimates in one field convention with a controlled map to the observable; the separate source norm need not be invariant under every field redefinition.

There are constructive string-theory inputs for attempting (22):

| Primary input | What it determines | Estimate still needed |
| --- | --- | --- |
| [Guillen et al., 2104.03314](https://arxiv.org/html/2104.03314) | Exact-in-\(\alpha'\) amplitudes with one first-level massive state and arbitrarily many massless states, including Type II | A norm bound uniform in multiplicity, and control beyond the first massive level |
| [Biswas–Marotta–Pesando, 2410.17093v2, section 4](https://arxiv.org/html/2410.17093v2#S4) | A generating correlator for arbitrary numbers and levels of bosonic open-string DDF states, with exponential linear/quadratic oscillator-source kernels | Bounds after moduli integration and coefficient extraction, plus the Type-IIB/RR and off-shell background extension |
| [Fırat–Valdes-Meller, 2409.02982, Eqs. (4.22), (4.24), (6.9)](https://arxiv.org/pdf/2409.02982) | Recursive arbitrary-multiplicity hyperbolic string vertices and a quadratic integral equation | A bounded-operator/convergence theorem for the recursion in a norm such as (22), and its superstring implementation |
| [Sen, 1609.00459, section 4](https://arxiv.org/html/1609.00459#S4) | Stub suppression of Euclidean momenta and massive intermediate states in superstring field theory | Simultaneous multiplicity control and a bound on the accompanying field/background and observable transformations |

The hyperbolic generating functional in the third row is explicitly formal; its footnotes 10 and 12 allow divergent individual subtraction terms and possible divergence at zero length. These formulas supply an organization of all vertices, not the estimate (22). The general closed-string field-expansion radius also remains unresolved in the discussion of [Erler–Fırat, 2311.17322, section 5](https://arxiv.org/html/2311.17322v1#S5). These statements concern the inspected constructions and are not a proof that the desired IIB norm diverges.

The DDF formula is useful because it genuinely includes arbitrary level and multiplicity at the correlator level. Its puncture-collision denominators and momentum-dependent exponents indicate the next analytic work: choose common local-coordinate contours and establish a moduli-integrated majorant stable under the normalized oscillator coefficient extraction. A fixed-level or fixed-multiplicity formula alone does not perform those estimates.

## A concrete recursion criterion

A bounded quadratic recursion would provide one route from such a construction to the source norm. Suppose, after the linear kernels are included, a generating field or source in a Banach space \(\mathcal X\) satisfies

\[
U(\varepsilon)=\varepsilon U_1+\mathcal B(U(\varepsilon),U(\varepsilon)),
\qquad
\|\mathcal B(U,V)\|_{\mathcal X}\leq L\|U\|_{\mathcal X}\|V\|_{\mathcal X},
\quad \|U_1\|_{\mathcal X}\leq M.
\]

The coefficient recursion has the Catalan majorant

\[
\|U_k\|_{\mathcal X}
\leq\operatorname{Cat}_{k-1}L^{k-1}M^k,
\qquad
U=\sum_{k\geq1}\varepsilon^kU_k.
\tag{23}
\]

Thus it converges for \(4LM|\varepsilon|<1\). If \(4LM<1\) in a norm controlling (18) or (22), it gives a radius beyond the physical background value \(\varepsilon=1\). This is a conditional analytic lemma, not an assertion that the string recursion currently has a finite \(L\) in this norm or that the black-brane field has the required size \(M\). It identifies a quantitative target: bound the recursion kernel, the weighted massive-level contraction, and the physical background in one compatible space. Formal recursion alone leaves these constants undetermined.

## Why on-shell and stub bounds need an additional map

With one massive on-shell momentum \(p=-\sum_i k_i\), \(p^2=-M_\ell^2\), and massless \(k_i\),

\[
2\sum_{i<j}k_i\cdot k_j=-M_\ell^2.
\tag{24}
\]

The simultaneous soft Taylor point of a local curvature expansion is absent from this on-shell locus at fixed massive level. Bounds on the physical amplitude therefore do not directly bound its off-shell curvature-source coefficients. Reconstruction in a chosen covariant field convention, or a direct invariant estimate of the completed background response, is necessary.

For example, a local shift of a massive field changes the source by its kinetic operator acting on a local background functional. That change vanishes on an on-shell massive leg, while moving contributions between exchange and local interactions. The explicit cancellation is recorded in [the supermultiplet coupling calculation](massive-supermultiplet-coupling.md). The physical current map must be transformed along with the source.

Sen's stub construction makes the same issue concrete. The vertex acquires a factor of the form

\[
\exp\left[-\frac\Lambda2\sum_i(p_i^2+m_i^2)\right].
\]

It suppresses Euclidean momenta and high intermediate masses, but equals one on shell. Changing \(\Lambda\) also changes the vertex decomposition and the field coordinates. Its suppression cannot be inserted into (18) while keeping the background and current coupling untransformed. A useful sufficient result would be a stubbed vertex majorant such as (22), together with bounds on these transformations and the resulting local terms.

The missing string input is therefore more specific than an unspecified thermal coefficient: it is a controlled sum over background multiplicity in a radial analytic norm, with a compatible massive-level weight and physical-current map. Equations (18)–(22) show exactly how that input would produce a uniform Gevrey-2 and logarithmic-frequency remainder. No such input has been established here for the full IIB thermal response, and the bounce proposition remains undecided.
