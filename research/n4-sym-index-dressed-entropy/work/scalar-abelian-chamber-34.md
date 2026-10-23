# Abelian chamber and the rotated contact projection

Date: 2026-10-23. Batch 34. The coefficient theorem for the rotated contact must be stated in the auxiliary \(U(N)\) convention. The original \(SU(N)\) abelian division can have flavor poles between the initial series chamber and the rotated radius, so a local analytic multiplier bound there does not transfer its original coefficients. The closed \(U(N)\) contact has no such flavor-pole problem: its exact polygon activity telescopes to finite theta factors with the same coefficient positivity as the powered kernel.

The forced-cancellation conclusion of [the rotated contact note](scalar-rotated-contact-projection-33.md) survives this correction. The established \(SU(N)\) facet bound transfers to the complete \(U(N)\) index by a rank-independent abelian factor of subquadratic coefficient growth. Thus the auxiliary closed contact still exceeds the actual full-index upper bound at sufficiently small fixed nome. No \(SU(N)\) closed-component coefficient theorem is inferred from an exterior annulus.

The [entry](../ENTRY.md) was read in full and the current report consulted. These deductions await independent review.

## Exact activity without a flavor pole

Use \(t_0=-p^{-a}\), \(a\ge1\), and the original closed highest coefficient at \(N=2m\). The exact rank-two activity is

\[
\mathfrak a_2(p,q,u)=
\frac{\mathfrak c(t_0,u)^2}{2}\,
\mathfrak r_a^2
\frac{\Gamma_e(-u;p,q)^2}
{\Gamma_e(-1;p,q)^2\Gamma_e(-t_0u;p,q)^2},
\qquad
\mathfrak c(t,u)=\varkappa\frac{\Gamma_e(t)\Gamma_e(u)}{\Gamma_e(tu)}.
\tag{1}
\]

All factors independent of \(u\) can be collected in \(C_a(p,q)\). The gamma multiplication and shift identities give

\[
\Gamma_e(u;p,q)\Gamma_e(-u;p,q)
=\Gamma_e(u^2;p^2,q^2)
\]

and hence

\[
\boxed{
\mathfrak a_2(p,q,u)
=C_a(p,q)\prod_{j=1}^a\theta(p^{-2j}u^2;q^2)^2.
}
\tag{2}
\]

The coefficient \(C_a\) is nonzero and meromorphic only in the two nomes. At generic points in a sufficiently small-nome contact domain it and its inverse are analytic on a fixed product annulus. The existing divisor exclusions are retained.

Theta inversion rewrites the product as

\[
\prod_{j=1}^a\theta(p^{-2j}u^2;q^2)^2
=p^{-2a(a+1)}u^{4a}
\prod_{j=1}^a\theta(p^{2j}/u^2;q^2)^2.
\tag{3}
\]

At \(u=iU\), the right side has nonnegative Laurent coefficients in \((p,q,U)\), apart from its fixed scalar power of \(p\), which can be included in \(C_a\). In fact each theta factor is \(\theta(-p^{2j}/U^2;q^2)\) and has only factors \(1+\) a positive Laurent monomial. It is holomorphic for every nonzero \(u\); no flavor pole is crossed when passing to the rotated annulus.

Consequently one can put the entire \(u\)-dependent activity into the positive Laurent core:

\[
H^{\mathrm{cl},U}_{2m}(p,q,iU)
=\frac{\widetilde C_a(p,q)^m}{m!}\,
\widetilde Z_m(p,q,U),
\tag{4}
\]

where \(\widetilde Z_m\) has nonnegative Laurent coefficients. Its logarithm differs from the pressure of the powered polygon integral by only \(O(N)\), locally uniformly in logarithmic radii. The remaining multiplier and its inverse involve only \(p,q\) and have coefficient norms \(e^{O(N\log N)}\) on the fixed common annulus.

This proves the three-charge concentration and activity-transfer argument in the rotated note for the original Laurent coefficients of the **closed \(U(N)\) contact**. It also makes precise why positivity of a locally continued meromorphic value alone was not the needed justification. The finite theta product (2) supplies the missing absence of flavor poles for this component.

## Why the \(SU(N)\) division needs a different argument

The abelian factor is \(\mathfrak c(t,u)\). At the Macdonald face \(q=0\), write \(v=up^{-a}\). Direct \(p\)-Pochhammer shifts give

\[
\boxed{
\mathfrak c(-p^{-a},u;p,0)^{-1}
=
2p^{-a(a+1)/2}
\frac{(-p;p)_a(-p;p)_\infty}{(p;p)_\infty}
\frac{(vp^a;p)_\infty}{(-v;p)_\infty}.
}
\tag{5}
\]

In particular, its original \(u\)-series has poles at \(u=-p^{a-k}\), \(k\ge0\), unless canceled by the numerator of the component being divided. A Laurent expansion on \(|u|=U>1\) can therefore differ from the initial coefficient expansion. A nonzero analytic value, or a Wiener norm on that exterior annulus, does not identify the two expansions.

Equation (5) does not invalidate the meromorphic \(U/SU\) relation. It invalidates treating that relation as a harmless *local coefficient* multiplier at the rotated radius without specifying and transporting its coefficient chamber. The corrected rotated-contact theorem uses (4), and does not claim that division by \(\mathfrak c\) preserves the same local three-charge rate for the \(SU(N)\) closed component.

The separate exact Macdonald aggregate calculation treats (5) in the adapted variables \((v,p)\). That argument proves zero bounded joint-charge entropy for the actual aggregate and is not an exterior-annulus transfer of the closed component.

## Subquadratic coefficient growth of the full abelian factor

For the complete original index, before a scalar wall is substituted, the factorization is exact in the physical series chamber:

\[
\mathcal I_N^{U}=\mathcal I_1\,\mathcal I_N^{SU}.
\tag{6}
\]

Both \(\mathcal I_1\) and its formal inverse have support in the physical charge cone and subquadratic absolute coefficient growth at grading \(O(N^2)\). Here the positive grading is

\[
j(a)=2(a_1+a_2+a_3)+3a_4.
\]

To see this directly, take \(x_i=e^{-2\beta}\), \(y=e^{-3\beta}\), so both nomes have modulus \(e^{-3\beta}\). The absolute single-letter series is bounded by a fixed polynomial numerator divided by \((1-e^{-3\beta})^2\). The plethystic coefficient norm of either sign of that letter therefore satisfies

\[
\log\|\mathcal I_1^{\pm1}\|_{\beta}
\le C\beta^{-2}+C\log(1/\beta)
\qquad(0<\beta<1).
\tag{7}
\]

Taking \(\beta=J^{-1/3}\) gives

\[
\boxed{
\sum_{j(a)\le J}|[x^a]\mathcal I_1^{\pm1}|
\le \exp[O(J^{2/3})].
}
\tag{8}
\]

At \(J=O(N^2)\), the logarithm is \(O(N^{4/3})=o(N^2)\). These estimates concern the original power series, where all letter monomials lie in the positive grading cone; they do not substitute \(t=-p^{-a}\) before expanding.

## Transfer of the full facet upper bound

Let \(M_N^G(\eta,L)\) be the absolute coefficient mass of the full \(G=SU,U\) index in

\[
0\le a_3\le\eta N^2,\qquad
0\le a_1,a_2\le LN^2,\qquad
-\eta N^2\le a_4\le LN^2,
\tag{9}
\]

with one added to handle the vacuum. In the convolution (6), both summands have nonnegative first three coordinates. Thus every summand contributing to (9) has \(0\le b_3\le\eta N^2\) and \(0\le b_1,b_2\le LN^2\). The support-cone inequality \(b_4\ge-b_3\) bounds its fourth coordinate above by \((L+\eta)N^2\). Its grading is \(O_L(N^2)\).

Applying (8) to the abelian factor and enlarging \(L\) by one, for \(0<\eta<1\), gives

\[
M_N^U(\eta,L)
\le e^{O_L(N^{4/3})}\,M_N^{SU}(\eta,L+1).
\tag{10}
\]

The same argument with \(\mathcal I_1^{-1}\) gives the reverse comparison after another harmless bounded-box enlargement. Therefore the exact \(SU(N)\) theorem in [Macdonald cycle](macdonald-cycle.md) implies

\[
\boxed{
\lim_{\eta\downarrow0}\limsup_{N\to\infty}
\frac1{N^2}\log M_N^U(\eta,L)=0.
}
\tag{11}
\]

This is the only abelian transfer needed for the forced-cancellation result.

## Corrected scope of the earlier conclusion

The closed contact in (4) has the positive local three-charge rate \(\mathfrak h_a\) and the mixed charge direction \((1,0,0,a)\) established in the rotated note. Its limit as \(q\downarrow0\) is positive. Equation (11) gives a full-\(U(N)\) coefficient upper bound tending uniformly to zero on the same bounded near-facet charge region.

Thus one can first choose a sufficiently small **fixed** positive \(q\), then take rank to infinity, and conclude that the actual \(U(N)\) assembly must cancel the closed-component excess if that component occurs with its stated incidence. The cancellation may already be in its same-wall aggregate. This is an obstruction within the auxiliary exact \(U(N)\) representation of the original problem, obtained using the established \(SU(N)\) upper bound; it is not a new \(SU(N)\) closed-component coefficient theorem.

The actual \(SU(N)\) problem and its prescribed coefficient chamber remain unchanged. An exterior-annulus division is not used to claim a physical microcanonical lower bound.
