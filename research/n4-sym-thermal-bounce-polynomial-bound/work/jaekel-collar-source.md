# What the thermal collar construction controls

Jäkel's thermal version of the Buchholz–Junglas construction gives a useful analytic-observable commutator estimate. It does not directly compare the two vacuum-representation preparations

\[
\rho_{E,\beta}=Z_E(\beta)^{-1}Ee^{-\beta H}E,
\qquad
\widehat\rho_{E,\beta}=Z_E(\beta)^{-1}e^{-\beta H/2}Ee^{-\beta H/2},
\tag{1}
\]

in a local weighted $L^q$ norm. The distinction matters even when an ordinary local state-norm error is small.

## The primary estimate

The relevant source is the revised published version, [Jäkel, arXiv:hep-th/9803245v5](https://arxiv.org/html/hep-th/9803245v5), rather than the 1998 ESI draft. In a thermal GNS representation it uses an auxiliary modular operator $\Delta_p$ and states proportional to $(E_\Lambda\Delta_p^\alpha E_\Lambda)^n$, with new inverse temperature $n\alpha\beta$. Proposition 3.4 proves a local KMS condition on a strip cut outside the real collar. This condition does not identify a finite-region preparation with a selected global thermal phase.

Writing $Q_\Lambda=\Delta_p^\alpha E_\Lambda$ and $Z_\Lambda=\operatorname{Tr}(Q_\Lambda^2)$, its equation (22) has the form

\[
\left|\operatorname{Tr}\rho_\Lambda A
[\tau_{2i\alpha\beta}(B),E_\Lambda]\right|
\leq
\frac{C_{A,B}}{Z_\Lambda}
\exp[-c_2r_\circ^{2p}+c_3r^d].
\tag{2}
\]

Here $A,B$ belong to its almost-local analytic algebra. Lemma 2.1 supplies the negative exponent; Proposition 3.3 bounds $\|Q_\Lambda\|_1$. The additional cluster assumption (3) controls product-state distance by $c'r_\circ^{d'}\delta_\circ^{-\eta}$; Lemma 4.4 then gives $\liminf Z_\Lambda>0$ along a suitable expanding sequence. Theorem 4.5 obtains KMS limit points. These are operator-norm and weak-state statements, not weighted-$L^q$ estimates. The thermal generator is not positive; $\Delta_p$ is not the vacuum Hamiltonian in (1).

## A concrete collar commutator bound

The analytic-observable mechanism can be written independently with explicit constants in the vacuum setting. Let $A$ be bounded and localized so that

\[
[E,\alpha_t(A)]=0\qquad(|t|<\delta),
\tag{3}
\]

and assume norm-continuous translations on the chosen observable algebra. For $\kappa>0$, define the Gaussian analytic element

\[
A_\kappa=\sqrt{\frac\kappa\pi}
\int_{\mathbb R}e^{-\kappa t^2}\alpha_t(A)\,dt.
\tag{4}
\]

Shifting the scalar kernel gives the norm-convergent entire continuation

\[
\alpha_{iy}(A_\kappa)=\sqrt{\frac\kappa\pi}
\int_{\mathbb R}e^{-\kappa(t-iy)^2}\alpha_t(A)\,dt.
\]

Only the tail $|t|\geq\delta$ contributes to the commutator. Therefore

\[
\boxed{
\|[E,\alpha_{iy}(A_\kappa)]\|
\leq2\|A\|e^{\kappa y^2}
\operatorname{erfc}(\sqrt\kappa\,\delta).
}
\tag{5}
\]

This follows solely from (3), $\|[E,X]\|\leq2\|X\|$, and the Gaussian tail integral. More generally, if $T$ is trace class and $C$ is bounded, then

\[
\boxed{
|\operatorname{Tr}TC[E,\alpha_{iy}(A_\kappa)]|
\leq2\|T\|_1\|C\|\|A\|
e^{\kappa y^2}\operatorname{erfc}(\sqrt\kappa\,\delta).
}
\tag{6}
\]

For a normalized quasi-Gibbs expression whose numerator contains $Q^n$, the immediate estimate is $\|Q^n\|_1/Z\leq\|Q\|_1^n/Z$. Both the positive trace denominator and the trace-class numerator cost remain present. Equation (6) is useful for a fixed analytic test observable; it does not control the unit ball of the vacuum-weighted observable $L^p$ space, since it retains $\|A\|_\infty$.

The smoothing parameter also cannot be removed at complex time by norm continuity alone. Although $A_\kappa\to A$ in norm as $\kappa\to\infty$, the bound $\|\alpha_{iy}(A_\kappa)\|\leq e^{\kappa y^2}\|A\|$ grows. Any limiting complex-time statement needs its own estimate.

## Ordinary state distance does not control the desired norm

This failure of inference occurs inside the actual free scalar local algebra, rather than only in a finite-dimensional comparison model. Choose real compact time-zero smearings $f,g$ inside the ball with $\int fg\ne0$, and set

\[
X=\phi(f),\qquad U_t=e^{it\pi(g)}.
\]

The state $\omega_t(A)=\omega_0(U_t^*AU_t)$ has an $X$ measurement distribution $\mathcal N(m_t,V)$, where $V>0$ is the vacuum variance and $m_t$ grows linearly with $t$. For $0<\varepsilon<1$, put

\[
\psi_{\varepsilon,t}=(1-\varepsilon)\omega_0+
\varepsilon\omega_t.
\tag{7}
\]

These are normal states of the same continuum theory, and

\[
\|\psi_{\varepsilon,t}-\omega_0\|_{\mathcal A(B)_*}
\leq2\varepsilon.
\tag{8}
\]

For $q>1$, Gaussian integration gives

\[
\left\|\frac{d\mathcal N(m_t,V)}{d\mathcal N(0,V)}\right\|_q
=\exp\left[\frac{(q-1)m_t^2}{2V}\right].
\]

The measurement density of (7) is pointwise at least $\varepsilon$ times the shifted Gaussian density. Measurement data processing consequently implies

\[
\boxed{
\|\psi_{\varepsilon,t}\|_{q,\omega_0}
\geq\varepsilon
\exp\left[\frac{(q-1)m_t^2}{2V}\right].
}
\tag{9}
\]

At any fixed $q>1$, the right side is unbounded as $|t|\to\infty$, even with arbitrarily small fixed $\varepsilon$. Choosing $m_t$ to grow sufficiently rapidly while $\varepsilon\to0$ produces convergence in ordinary state norm and divergence of the weighted norm. The same reasoning applies when a positive order $q-1$ is chosen separately at each rank.

This example is not asserted to equal either preparation in (1), and is not a counterexample to a possible collar-specific comparison theorem. Its role is exact: an estimate such as (8), including one obtained from cluster control or a bounded analytic strip, cannot by itself be converted into the weighted error required by the Rényi route. A successful transfer needs the corresponding bound against the weighted observable unit ball, or another quantitative control of rare local measurement outcomes.

## Consequence for the selected thermal state

The source establishes existence of KMS limit points under extra nuclearity and clustering assumptions. Applying it here would additionally require identifying those limit points with the canonical thermal phase in problem 117, and obtaining rank-uniform constants before the prescribed flat and ultraviolet limits. Neither the analytic-observable estimate (2) nor the explicit bound (6) supplies these identifications or a weighted comparison between the states in (1).

The separate [weighted collar comparison](collar-gibbs-comparison.md) obtains a finite-region transfer by adding a weighted horizontal-edge bound and interpolating the entire glued analytic family. Its loss in Rényi order and its trace-normalization costs remain explicit. That theorem uses more information than the ordinary state-distance estimate discussed here and does not identify the expanding-region KMS limit.
