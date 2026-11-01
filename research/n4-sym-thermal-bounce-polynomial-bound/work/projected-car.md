# Energy projection and canonical fermion bounds

Keeping energy projections does give a genuine cutoff-free fermion estimate under explicit Hilbert-space hypotheses. The estimate follows from momentum-transfer support and a finite canonical anticommutation relation, without a free equation of motion. Its application to SYM is limited by which field and Hilbert space satisfy those hypotheses. In particular, a local gauge-invariant conformal spinor cannot be replaced by an elementary canonical adjoint fermion inside a physical energy projection.

This note complements the retained composite spectral matrix in [projected-descendant.md](projected-descendant.md) and the interaction-specific equation of motion in [descendant-dirac.md](descendant-dirac.md).

## A flat-space projection lemma

Suppose a positive Hilbert space carries commuting translations with joint spectrum in the closed forward light cone. Let $H=P^0$, $P_E=\mathbf1_{[0,E]}(H)$, and let one fermion component $\psi(0,\mathbf x)$ be translation covariant. Assume its sharp-time smear extends to $L^2(\mathbb R^3)$ with

\[
\{\psi(f),\psi(g)^\dagger\}
=Z_\psi(f,g)_{L^2}I,
\qquad0<Z_\psi<\infty.
\tag{1}
\]

Then $\|\psi(f)\|\leq\sqrt{Z_\psi}\|f\|_2$. The finite constant in (1), and the positive translation spectrum on the same Hilbert space, are substantive assumptions.

For an outgoing state of energy at most $E$ and an incoming state of energy at most $F$, their spatial momentum difference lies in the ball of radius $L=E+F$. Therefore the compressed operator-valued distribution $P_E\psi(0,\mathbf x)P_F$ has spatial Fourier support in that ball. Choose a smearing function whose Fourier transform is one there. The optimal $L^2$ norm is approached by smooth functions supported in slightly larger balls, giving

\[
\|f_L\|_2^2\longrightarrow
\frac{\operatorname{vol}(B_L)}{(2\pi)^3}
=\frac{L^3}{6\pi^2}.
\]

It follows that the compressed point field has a bounded extension and

\[
\boxed{
\|P_E\psi(0)P_F\|
\leq\sqrt{\frac{Z_\psi}{6\pi^2}}\,(E+F)^{3/2}.
}
\tag{2}
\]

The point value can be defined by these compressed smearings; it need not be assumed to be an operator before compression. The proof retains the two energy projections throughout. No replacement by a diagonal ultraviolet kernel occurs.

The same argument works for a unit vector in an internal component space with a CAR matrix bounded by $Z_\psi I$. It introduces no factor equal to the number of species. Summing a finite collection of components gives the corresponding explicit polynomial component factor.

## Cylinder version

There is a corresponding statement for a unit-radius cylinder with positive conformal energy $D$. Assume the same finite sharp-time CAR for a spinor on $S^3$, and a positive-energy unitary conformal representation on the Hilbert space in question. States with $D\leq E$ have $SO(4)$ spin $j_L+j_R\leq E$. Clebsch–Gordan decomposition therefore limits the spinor harmonics in a matrix element between energies at most $E,F$ to levels $\ell+1/2\leq E+F$.

For a safe integer cutoff $M=\lceil E+F\rceil$, use the spinor harmonic reproducing kernel through level $M$. The two intrinsic Dirac signs each have degeneracy $(\ell+1)(\ell+2)$. Homogeneity of $S^3$, whose volume is $2\pi^2$, makes the diagonal kernel for one spinor component

\[
K_M(\Omega,\Omega)
=\frac1{2\pi^2}\sum_{\ell=0}^M(\ell+1)(\ell+2)
=\frac{(M+1)(M+2)(M+3)}{6\pi^2}.
\]

The CAR bound on the reproducing smearing gives

\[
\boxed{
\|P_E\psi(\Omega)P_F\|
\leq\left[
\frac{Z_\psi(M+1)(M+2)(M+3)}{6\pi^2}
\right]^{1/2}.
}
\tag{3}
\]

The harmonic representations are the standard scalar/spinor/vector decomposition recorded, for example, in [Berenstein, Appendix A.1](https://arxiv.org/html/hep-th/0507203#A1.SS1). Equation (3) uses representation-theoretic angular support, not the assumption that interacting excitations obey a free dispersion relation.

## Which SYM field satisfies the assumptions

The physical gauge-invariant descendant $\Xi_R\sim\operatorname{tr}(\psi Z^2)$ does not have (1). Its canonical regulated anticommutator has an operator-valued quartic coefficient, and its retained energy-filtered version has the nontrivial spectral matrix in [projected-descendant.md](projected-descendant.md).

The elementary adjoint $\psi_a$ has a canonical CAR before projection, but on a closed spatial sphere

\[
P_{\mathrm{phys}}\psi_aP_{\mathrm{phys}}=0,
\qquad
P_{\mathrm{phys}}K_aP_{\mathrm{phys}}=0,
\qquad K_a=T_{abc}Z_bZ_c.
\tag{4}
\]

Each field carries a nontrivial adjoint gauge index. The nonzero gauge-invariant product instead has the intermediate structure

\[
P_{\mathrm{phys}}\Xi P_{\mathrm{phys}}
=\sum_aP_{\mathrm{phys}}\psi_a
(1-P_{\mathrm{phys}})K_aP_{\mathrm{phys}}.
\tag{5}
\]

Thus a bound on the physical compression of $\psi_a$ does not bound this product. The complement in (5) is not the physical positive-energy conformal representation for which the angular bound was proved. An enlarged charged or dressed Hilbert space would require its own energy, covariance, and CAR construction. No such construction with uniform constants is supplied here.

There is also a useful diagnostic for local physical conformal fields. If a nonzero local covariant spinor primary has dimension $\Delta$ and obeys the finite c-number CAR (1), dilation covariance of the equal-time relation requires

\[
\lambda^{2\Delta-3}Z_\psi=Z_\psi
\quad\text{for all }\lambda>0,
\]

so $\Delta=3/2$. The spinor unitarity bound is then saturated, giving the free Dirac shortening condition; see [Minwalla, section 2, Eq. (2.56)](https://arxiv.org/abs/hep-th/9712074). This applies to a local covariant primary on a positive-metric conformal Hilbert space. It is not an impossibility theorem for gauge-fixed canonical components, nonlocal dressed fields, or light-cone good components. In particular, the physical descendant of dimension $7/2$ cannot be assigned a finite c-number CAR merely by its protected normalization.

## The light-cone possibility and its remaining inverse derivative

A good light-cone fermion in SYM is not a local covariant conformal primary. The preceding $\Delta=3/2$ argument therefore does not exclude a finite canonical CAR for that component. If a positive Hilbert realization with the required translations and sharp-null-time CAR is available, bounded momentum-transfer support can again be used to bound its energy compression. This is a possible gauge-fixed route, not ruled out by (4).

Recovering scalar components through the kinematical supermultiplet relations, however, introduces inverse longitudinal derivatives. They are explicit in the light-cone superfield: [Belitsky et al., section 2, Eqs. (2.1)–(2.4)](https://arxiv.org/html/hep-th/0403085#S2) place $\partial_+^{-1}\bar\lambda$ below the scalar component and specify an inverse-derivative prescription.

For the corresponding CAR estimate, a multiplier $1/k^+$ changes the smearing norm to one containing

\[
\int\frac{dk^+\,d^2k_\perp}{(k^+)^2}
\,|\widehat f(k^+,k_\perp)|^2.
\tag{6}
\]

The total-energy upper bounds constrain longitudinal and transverse momenta from above, but impose no positive lower bound on longitudinal momentum transfer. Between general incoming and outgoing states, $k^+$ can approach zero while transverse transfer remains in a fixed bounded patch. Equation (6) therefore has an inverse-longitudinal-cutoff loss for a smearing nonzero on that patch. A prescription defining $1/\partial_+$ as a distribution does not supply the required positive $L^2$ norm bound.

This does not establish divergence of the exact physical composite norm: cancellations, constrained zero modes, or a different reconstruction may matter. It identifies the additional estimate needed before the valid good-fermion CAR bound could be used for the scalar cubic. The energy projections alone do not remove it.

## Result

Equations (2)–(3) are genuine interaction-independent projection bounds under their stated CAR and positive-spectrum hypotheses. For the local physical SYM descendant, those hypotheses are not available in that form. Keeping projections instead produces a positive finite-energy spectral matrix containing unprotected data, while the direct equation of motion has the specific surviving source exhibited in [descendant-dirac.md](descendant-dirac.md). No rank-polynomial all-state bound for the cubic follows yet.
