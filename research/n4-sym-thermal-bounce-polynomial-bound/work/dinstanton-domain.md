# D-instanton action domain

The corrected dilaton gives a larger uniform domain than the fixed compact region considered in [caloron-strong-coupling.md](caloron-strong-coupling.md). At the known order, the bare \(e^{-8\pi^2\sqrt N}\) suppression survives on every radial domain \(|w|=o(N^{1/4})\), even though the thermal correction to the exponent can already be large for \(|w|\gg N^{1/12}\). Competition with the bare action first occurs at the string-curvature scale. This is a statement about the displayed probe action; an exact-action version requires the explicit remainder bound below.

The second result is a conditional vacuum OPE argument that would fix the marginal coefficient from an integrated dilaton charge. It identifies the missing protection statement more sharply than matching the weak and strong formulas alone.

## Uniform action estimate

Set

\[
S_0=\frac{8\pi^2N}{\lambda},\qquad
a=\frac{45\zeta(3)}{64},\qquad
P_3(w)=w+\frac{w^2}{2}+\frac{w^3}{3},
\qquad q_\lambda(w)=a\lambda^{-3/2}P_3(w).
\]

The known dilaton correction is \(\varphi_1=-q_\lambda\), and the action through that order is

\[
S_{[3]}(w)=S_0[1+q_\lambda(w)].
\tag{1}
\]

For every complex \(w\) with \(|w|\leq W\), define

\[
M_\lambda(W)=a\lambda^{-3/2}
\left(W+\frac{W^2}{2}+\frac{W^3}{3}\right).
\]

The polynomial profile then proves the all-angle bound

\[
\boxed{\operatorname{Re}S_{[3]}(w)
\geq S_0[1-M_\lambda(W)].}
\tag{2}
\]

No real-axis monotonicity or choice of radial ray is used. If \(W=o(\lambda^{1/2})\), then \(M_\lambda(W)=o(1)\). Along \(\lambda=\sqrt N\), this yields

\[
|e^{-S_{[3]}(w)}|
\leq\exp\{-8\pi^2\sqrt N[1-o(1)]\},
\qquad |w|\leq o(N^{1/4}).
\tag{3}
\]

For the larger scaling \(W=c\lambda^{1/2}\),

\[
M_\lambda(W)=a\left(c\lambda^{-1}
+\frac{c^2}{2}\lambda^{-1/2}+\frac{c^3}{3}\right).
\tag{4}
\]

Thus any prescribed margin \(M_\lambda(W)<\eta<1\) gives an explicit lower bound \((1-\eta)S_0\). Equation (4) is an estimate of the truncated expression, not a guarantee that the background expansion is accurate for \(c=O(1)\).

One can also bound the unexpanded exponential of the truncated dilaton without claiming that it resums the unknown background corrections. If \(|q_\lambda|\leq\eta<\pi/2\), then

\[
\operatorname{Re}e^{q_\lambda}
=e^{\operatorname{Re}q_\lambda}
\cos(\operatorname{Im}q_\lambda)
\geq e^{-\eta}\cos\eta>0.
\tag{5}
\]

This is a useful general action lemma: for an actual dilaton satisfying \(|\varphi|\leq\eta<\pi/2\), its DBI factor obeys the same positive lower bound. The required bound is on the complex dilaton, not on its real-axis value alone.

## Two radial scales

For growing \(|w|\gg1\), the known relative and absolute corrections behave as

\[
\frac{\Delta S_{[3]}}{S_0}=O(\lambda^{-3/2}|w|^3),
\qquad
\Delta S_{[3]}=O(N\lambda^{-5/2}|w|^3).
\]

Along \(\lambda=\sqrt N\), these distinguish two thresholds:

| Radial range | Absolute thermal correction | Relative correction to \(S_0\) |
| --- | --- | --- |
| \(|w|=O(1)\) | \(O(N^{-1/4})\) | \(O(N^{-3/4})\) |
| \(|w|\sim N^{1/12}\) | \(O(1)\) | \(O(N^{-1/2})\) |
| \(|w|\sim N^b,\ 1/12<b<1/4\) | \(O(N^{3b-1/4})\) | \(O(N^{3b-3/4})\to0\) |
| \(|w|\sim N^{1/4}\) | \(O(\sqrt N)\) | \(O(1)\) |

Accordingly, the thermal factor itself tends to one uniformly only on \(|w|=o(N^{1/12})\). On the larger domain of (3) it need not tend to one, but it cannot cancel the leading bare-action suppression at the displayed order. Confusing these two statements would discard a significant controlled radial range.

Since \(w=(r_h/r)^4\), competition with \(S_0\) requires

\[
|w|\sim\lambda^{1/2},\qquad
|r|/r_h\sim\lambda^{-1/8}=N^{-1/16}.
\tag{6}
\]

This is precisely the string-scale core of [string-scale-core.md](string-scale-core.md). With \(w=\lambda^{1/2}v\),

\[
q_\lambda(w)\longrightarrow
\frac{15\zeta(3)}{64}v^3.
\tag{7}
\]

The relative correction can then be order one, but so can the omitted terms. Exponentiating the single term in (7) to infer a new complex saddle or a negative real action would be an uncontrolled extrapolation.

## Frame and remainder

The dilaton is a scalar and does not change under Einstein/string-frame conversion. In the weak-curvature overlap, the dominant thermal Weyl curvature obeys

\[
\alpha'|C|\asymp\lambda^{-1/2}|w|.
\]

The known radial gauge changes, sphere breathing mode, and frame factor are of relative order \(\lambda^{-3/2}|w|^3\) at large \(|w|\). Thus before (6), when \(|w|=o(\lambda^{1/2})\), they cannot change the scaling of the boundary of the domain. At (6), they cease to be perturbatively small. A continuation of the vacuum identification \(\rho=z=L^2/r\) into this region is not established.

For an exact-action implication, write

\[
\frac{S_{m exact}(w)}{S_0}
=1+q_\lambda(w)+\mathcal R_N(w).
\]

If on a specified radial cycle inside \(|w|\leq W_N\) one proves

\[
M_\lambda(W_N)+\sup|\mathcal R_N|\leq1-\delta,
\qquad \delta>0,
\tag{8}
\]

then \(\operatorname{Re}S_{m exact}\geq\delta S_0\) on that cycle. Alternatively, bounds on the exact complex dilaton and the additional normalized disk/axion terms can be inserted in (5). The first-order black-brane calculation does not prove (8); ordinary power counting is not a bound on the entire derivative expansion.

For real \(w\geq0\), \(P_3'(w)=1+w+w^2>0\), so the displayed dilaton decreases and the displayed DBI action increases toward the interior. This monotonicity has no complex analogue. Even the polynomial \(P_3(iR)= -R^2/2+i(R-R^3/3)\) has an imaginary part growing cubically, which can change the sign of \(\operatorname{Re}e^{q_\lambda}\) once it is large. That occurs in the same uncontrolled core scaling; it is not evidence of an exact sign change there.

The estimates are pointwise action bounds. They do not bound the collective-coordinate measure, insertion factors, length of a deformed cycle, or contributions from other saddles. The boundary path \(\gamma\) has not been shown to keep the full D-instanton integration cycle in the domain of (8).

For comparison only, the BPST model in [caloron-contour.md](caloron-contour.md) has residue coordinate \(y_{\rm BPST}=(\pi\rho T)^2=i\pi^2u(1-u)/2\). Formally identifying \(\rho=z\) would map this to the fixed segment \(w=y_{\rm BPST}^2\in[-\pi^4/64,0]\). On that segment \(P_3(w)\) is negative real, so the displayed thermal correction reduces the bare action but only by \(O(N^{-1/4})\). This is not a derivation of the bulk image of that cycle: its sizes are not parametrically small, where the finite-temperature size dictionary was justified. It does make explicit why the weak model's \(e^{cN}\) factor cannot be assigned to the known strong-coupling disk potential on the same formal coordinates.

## Conditional marginal OPE

There is a possible protection mechanism with explicit hypotheses. Suppose a vacuum fixed-size instanton insertion \(\mathcal D_{\rho,a}\) can be defined such that:

* It is obtained by dividing an unnormalized functional \(\mathcal V_{\rho,a}\) by its nonzero vacuum amplitude \(Z_{\mathcal V}\), and transforms bosonically under the conformal group as an AdS-moduli point \((\rho,a)\).
* Its normalized marginal one-point function has integrated charge \(Q_\Phi\), with a Ward identity \(Q_\Phi=-\partial_{\Phi_0}\log Z_{\mathcal V}\) free of extra explicit-insertion and contact terms.
* The unnormalized amplitude obeys \(\partial_{\Phi_0}\log Z_{\mathcal V}=S_0\), so \(Q_\Phi=-S_0\).

Conformal covariance would then give

\[
\langle\mathcal O_\Phi(x)\rangle_{\mathcal D}
=Q_\Phi\frac6{\pi^2}
\frac{\rho^4}{[\rho^2+(x-a)^2]^4},
\tag{9}
\]

where the profile has unit integral. The normalization follows from the scalar bulk-to-boundary kernel in [Freedman, Mathur, Matusis and Rastelli, hep-th/9804058, Eqs. (10)–(11)](https://arxiv.org/abs/hep-th/9804058). The classical D-instanton response in [Balasubramanian et al., hep-th/9808017, Eqs. (27)–(29)](https://arxiv.org/abs/hep-th/9808017) indeed has this form with \(Q_\Phi=-S_0\).

Choose the conformal-primary representative of the exactly marginal operator, in the physical dilaton-source normalization. Total-derivative changes of the Lagrangian representative do not change its homogeneous thermal one-point function but do matter when specifying a local two-point function. Its protected vacuum normalization is

\[
\langle\mathcal O_\Phi(x)\mathcal O_\Phi(0)\rangle
=\frac{C_{\Phi\Phi}}{|x|^8},\qquad
C_{\Phi\Phi}=\frac{3(N^2-1)}{\pi^4}.
\]

The stress-tensor/Lagrangian-multiplet two-point protection is described in [Eden, Howe and West, hep-th/9905085, Eqs. (42)–(48) and conclusion](https://arxiv.org/abs/hep-th/9905085). The numerical coefficient follows from the tree representative \(\mathcal O_\Phi=-(4g^2)^{-1}\sum_a F_a^2+\cdots\) and \(\langle F_a^2(x)F_b^2(0)\rangle=48g^4\delta_{ab}/(\pi^4|x|^8)\). This protected normalization does not assume protection of the instanton insertion.

The far-field limit of (9), compared with
\(\mathcal D=1+c_\Phi\rho^4\mathcal O_\Phi(a)+\cdots\), fixes

\[
c_\Phi=\frac{6Q_\Phi}{\pi^2C_{\Phi\Phi}}
=-\frac{16\pi^4N}{(N^2-1)\lambda}.
\tag{10}
\]

At linear order in the thermal OPE, this would imply

\[
\boxed{
\Delta S\big|_{\rho^4,\Phi}
=\frac{16\pi^4N}{N^2-1}\,
\rho^4\partial_\lambda f.
}
\tag{11}
\]

The finite-rank normalization in (11), combined with the known weak coefficient \(\partial_\lambda f=(N^2-1)T^4/4+\cdots\), reproduces \(4N(\pi\rho T)^4\). The calculation is a derivation of (11) from the stated insertion and charge hypotheses, not a proof of those hypotheses for the thermal measure.

## Missing Ward statement

The unsaturated one-instanton vacuum partition function vanishes because of its sixteen exact fermion zero modes. Thus it cannot directly define the identity-normalized insertion assumed in (9). A nonzero vacuum quantity needs a specified zero-mode-saturating factor \(\mathcal P\). Differentiating its constrained path integral with respect to \(\Phi_0\) gives an integrated marginal insertion **and** derivatives of \(\mathcal P\), the constraint defining the fixed collective coordinate, and its normalization. The topological charge fixes the dependence on the theta angle; it does not by itself remove those extra terms from the real-dilaton Ward identity.

Even a protected integrated correlator does not immediately determine a fixed-\(\rho\) density. Total derivatives in collective coordinates and contact terms can preserve an integrated Ward identity while changing its local representation. The coupling operator's protected two-point normalization supplies \(C_{\Phi\Phi}\) in (10), but does not supply \(Q_\Phi\) or an exact definition of \(\mathcal D\).

Finally, (11) concerns only the projection onto the marginal operator. A full insertion OPE may also contain Konishi and other singlets,

\[
\mathcal D=1+c_\Phi\rho^4\mathcal O_\Phi
+c_K\rho^{\Delta_K}\mathcal K
+\sum_A c_A\rho^{\Delta_A}\mathcal O_A+\cdots.
\]

Their coefficients and thermal one-point functions are different data. Protection of the marginal projection would not exclude them, including dimension-four mixtures or near-degenerate contributions in a large-rank expansion. The weak one-loop cancellation of the quadratic size term is not such an exclusion theorem.

The actionable missing result is therefore a Ward identity for the **same**, explicitly normalized fixed-size functional whose thermal saturation produces the measure under study, proving its integrated dilaton charge and controlling its other singlet projections. Without that result, the coefficient match remains evidence for a mechanism, while the radial estimates (2)–(8) specify exactly where the known strong-coupling action can and cannot support suppression.
