# D3 escape and localized excursion

## Status

This route does not produce a nonperturbative counterexample or an upper bound for [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md). It gives a concrete restriction within the leading neutral D3 probe action: the homogeneous escape cost is extensive in boundary volume, and the source-free real radial graph ansatz has no localized finite-action stationary excursion. Complex embeddings and other brane sectors remain uncontrolled.

The distinction from [the D(-1) discussion](nonperturbative-sector.md) is material. A thermal-cell-sized D3 profile has a classical action of order $N$, whereas the D(-1) action along the selected sequence is of order $\sqrt N$. Neither action scale establishes the existence or contribution of a saddle for the local two-point function.

## Neutral probe potential

Work first in the leading planar, two-derivative black D3-brane background, with no chemical potential. Write

\[
ds_E^2=\frac{r^2}{L^2}\bigl[f(r)d\tau^2+d\mathbf x^2\bigr]
+\frac{L^2}{r^2f(r)}dr^2+L^2d\Omega_5^2,
\quad
f(r)=1-\frac{r_h^4}{r^4},
\quad
r_h=\pi L^2T.
\]

The probe is a color D3-brane parallel to the boundary, at fixed internal angle, with no worldvolume gauge field. Choose the RR potential gauge in which its Euclidean Wess–Zumino contribution vanishes at the horizon. The DBI-plus-Wess–Zumino potential density relative to the horizon is

\[
\mathcal V(r)=\frac{T_3}{L^4}
\left[r^4\sqrt{f(r)}-r^4+r_h^4\right],
\qquad
T_3L^4=\frac{N}{2\pi^2}.
\tag{1}
\]

This is the horizon-subtracted version of [Kiritsis and Taylor, hep-th/9906048, equations (5.7)–(5.9)](https://arxiv.org/html/hep-th/9906048#S5). Their convention subtracts the asymptotic self-energy instead; potential differences agree. A probe extracted from an SU(N) plasma leaves an $N-1$ background, so replacing the background rank by $N$ in (1) is a leading large-rank approximation.

Set $\rho=r/r_h\geq1$ and $s=\sqrt{1-\rho^{-4}}$. Equation (1) simplifies to

\[
\mathcal V(\rho)=\frac{\pi^2}{2}NT^4
\left[\rho^4\sqrt{1-\rho^{-4}}-\rho^4+1\right]
=\frac{\pi^2}{2}NT^4\frac{s}{1+s}.
\tag{2}
\]

The bracket increases from zero at the horizon to $1/2$ at infinity. There is no lower-energy separated-brane minimum in this neutral probe potential. Its total escape cost is

\[
\Delta F_{\mathrm{hom}}=\frac{\pi^2}{4}NV_3T^4,
\qquad
\Delta S_{E,\mathrm{hom}}=\frac{\pi^2}{4}NV_3T^3.
\tag{3}
\]

As a consistency check within the same approximation, the plasma free energy $F_N=-(\pi^2/8)N^2V_3T^4$ gives $F_{N-1}-F_N=(\pi^2/4)NV_3T^4+O(V_3T^4)$. Decoupling the abelian constituent affects only the subleading term.

## Flat-limit distinction

A homogeneous eigenvalue displacement extends over the whole boundary sphere. Its large-$RT$ action therefore scales as

\[
\Delta S_{E,\mathrm{hom}}\asymp N(RT)^3.
\]

The problem takes $R/\beta=RT\to\infty$ separately at each finite rank before continuing the local correlator. A factor written merely as $e^{-aN}$ has silently discarded this volume factor if it is meant to describe homogeneous escape. A state with a fixed positive free-energy-density excess has zero homogeneous thermodynamic weight in that local limit; a polynomial insertion of finitely many local fields does not cancel the volume exponent.

This statement about a positive density excess is an elementary thermodynamic implication. Equations (1)–(3) provide that excess in the classical probe approximation, not an exact finite-N proof of its sign. They must not be used to reverse the specified order of limits. Local finite-action fluctuations are a different candidate and require a spatially varying embedding.

## Local radial action

For a real radial graph $r=r(\tau,\mathbf x)>r_h$ with periodic $\tau$, fixed internal angle, and no worldvolume flux, the induced determinant gives

\[
S_E=T_3\int_0^\beta d\tau\int d^3x
\left[A(r)\sqrt{1+y_\tau+y_x}-C(r)\right],
\tag{4}
\]

where

\[
A(r)=\frac{r^4}{L^4}\sqrt f,
\qquad C(r)=\frac{r^4-r_h^4}{L^4},
\]

\[
y_\tau=\frac{L^4}{r^4f^2}(\partial_\tau r)^2,
\qquad y_x=\frac{L^4}{r^4f}|\nabla r|^2.
\]

Here $A-C=\mathcal V/T_3\geq0$, with strict positivity away from the horizon. In dimensionless coordinates $\widehat\tau=T\tau$, $\widehat{\mathbf x}=T\mathbf x$ and $\rho=r/r_h$, (4) becomes

\[
S_E=\frac{\pi^2N}{2}\int_0^1d\widehat\tau\int d^3\widehat x
\left[
\rho^4\sqrt f\sqrt{1+
\frac{(\partial_{\widehat\tau}\rho)^2}{\pi^2\rho^4f^2}
+\frac{|\nabla_{\widehat x}\rho|^2}{\pi^2\rho^4f}}
-\rho^4+1\right].
\tag{5}
\]

Thus a fixed dimensionless localized profile has action proportional to $N$. This is only a scaling statement; it does not make an arbitrary profile a saddle.

### Restricted absence of a real bubble

Assume the profile is source free, localized in the three boundary spatial directions, has finite (4), and admits the spatial dilation

\[
r_\lambda(\tau,\mathbf x)=r(\tau,\mathbf x/\lambda)
\]

as a differentiable variation, including at any smooth cap on the Euclidean horizon. Changing integration variables in (4) gives

\[
\left.\frac{dS_E[r_\lambda]}{d\lambda}\right|_{\lambda=1}
=T_3\int d\tau\,d^3x\left[
A\frac{3(1+y_\tau)+2y_x}{\sqrt{1+y_\tau+y_x}}-3C
\right].
\tag{6}
\]

For $a\geq1$ and $y\geq0$,

\[
\frac{3a+2y}{\sqrt{a+y}}\geq3\sqrt a\geq3.
\]

The first inequality follows because the left side has derivative $(a+2y)/(2(a+y)^{3/2})>0$ in $y$ and equals $3\sqrt a$ at $y=0$. Applying it with $a=1+y_\tau$ proves

\[
\left.\frac{dS_E[r_\lambda]}{d\lambda}\right|_1
\geq3T_3\int d\tau\,d^3x\,(A-C)>0
\tag{7}
\]

for every nontrivial finite excursion with a region above the horizon. A stationary solution would instead require this derivative to vanish. Therefore the stated real, source-free radial graph ansatz has no localized Euclidean bubble saddle when its dilation is admissible.

This is a direct calculation in the leading probe action, pending separate review. It excludes neither complex embeddings, punctures or sources, nontrivial internal motion, worldvolume gauge fields, other topology, nor backreaction. The assumptions about horizon caps and variation are part of the statement. It is not a no-saddle theorem for the full string path integral or for the exact inserted correlator.

## Coupling to the cubic probe

An elementary separated-eigenvalue configuration in SU(N) is

\[
Z=\operatorname{diag}\left(v,-\frac{v}{N-1},\ldots,-\frac{v}{N-1}\right).
\]

It gives the exact algebraic identity

\[
\operatorname{tr}Z^3
=\left[1-\frac1{(N-1)^2}\right]v^3.
\]

Thus evaluating the cubic insertion on this configuration supplies a fixed-degree polynomial in the displacement. It does not by itself supply an $e^{+aN}$ factor. In canonical field normalization the vacuum normalization coefficient has $\nu_N=O(N^{-3/2})$, as derived in [the free normalization benchmark](sym-control.md). This observation does not bound the integral over large displacements or the continued fluctuation determinant.

R-charge gives a sharper but limited selection rule. With $A=\operatorname{tr}Z^3$, the chosen U(1) subgroup obeys $[Q_R,A]=3A$, so the Hermitian $O_N$ only connects charge eigenstates differing by $\pm3$. It cannot create a macroscopic $J\sim N$ giant directly from the neutral vacuum. It can connect thermal giant states with charges $J$ and $J\pm3$, and neutral brane fluctuations are not eliminated by this argument. Separating a constituent color brane also does not change the total asymptotic D3 charge; fixed gauge rank is not a prohibition on such configurations.

There is a useful small-charge qualification. Newton's identity in SU(N) gives $e_3(Z)=\operatorname{tr}Z^3/3$, where $e_3$ is the degree-three elementary symmetric polynomial, proportional to the corresponding subdeterminant. The usual giant-radius relation is $r_g/L=\sqrt{J/N}$; see [McGreevy, Susskind and Toumbas, hep-th/0003075, section 3.2](https://arxiv.org/html/hep-th/0003075#S3.SS2) and [Balasubramanian et al., hep-th/0107119, section 2](https://arxiv.org/html/hep-th/0107119#S2). At $J=3$ along the target sequence,

\[
\frac{r_g}{\ell_s}=\sqrt{\frac3N}\lambda_N^{1/4}
=\sqrt3\,N^{-3/8}\longrightarrow0.
\]

The formal small subdeterminant therefore does not admit a controlled macroscopic D3 description. For pairs of BPS charge-$J$ states on $S^3_R$, $E=J/R$ further implies that the allowed $J\to J\pm3$ transition has gap $3/R$. Its time-continuation factor has magnitude $e^{O(\beta/R)}$, not $e^{O(N)}$. This last observation concerns that BPS subsector only, not generic non-BPS thermal matrix elements.

## Complex continuation

The insertion-time path $\gamma$ changes neither the real thermal period nor the neutral potential (2). Simply replacing a positive Euclidean brane action by its negative is not a continuation prescription. A genuine enhancement would require solving the inserted, complexified embedding or fluctuation problem and determining its integration cycle and coefficient.

If a localized brane sector were justified as $e^{-N s}F_N(z)$ with $s>0$, a polynomial bound for $F_N$ on the physical strip would still not control $F_N^\gamma(z_b)$. Conversely, a candidate complex saddle with $\operatorname{Re}S_E<0$ would not by itself be a counterexample: its integration-cycle coefficient could vanish, and other saddles could cancel it. An exact sector expansion with an endpoint remainder estimate or a lower bound on the full sum is still needed.

The real graph calculation narrows a concrete mechanism: it supplies no source-free neutral bubble around which such a semiclassical continuation can immediately be organized. It does not prove that all complex D3 sectors are absent.

## Literature scope and next input

[Henriksson, 2106.13254v2](https://arxiv.org/html/2106.13254v2) constructs localized D3 bubbles and an action proportional to $N$, but in finite-density Klebanov–Witten theory on the conifold. Its instability depends on a chemical potential. [Henriksson, Hoyos and Jokela, 1907.01562v2](https://arxiv.org/html/1907.01562v2) studies brane nucleation in N=4 SYM with nonzero R-charge chemical potential. Neither provides the neutral saddle required here.

The next useful input would be a finite-action brane embedding appropriate to the neutral plasma and the actual two cubic insertions, together with a contour prescription after continuation. If no such saddle is available, substituting a thermal-cell volume into (3) does not create one. Current evidence rules out the simplest real radial bubble ansatz and leaves the complex, inserted problem open.
