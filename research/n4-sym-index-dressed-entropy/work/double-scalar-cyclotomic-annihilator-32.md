# Charge width of the complete cyclotomic annihilator

Date: 2026-10-23. This note considers the actual polynomial charge dependence of the physical cyclotomic residues established in [the scalar residue window bound](double-scalar-signed-residue-charge-window-32.md). It gives an exact annihilator for the full list of root-of-unity frequencies at one fixed nome depth. Its normalized coefficient norm is one, but its charge range is quadratic. A growing low-order subset can be annihilated within a shrinking intensive charge window at subquadratic cost. The latter operation only isolates a physical antipodal contribution if the remaining completed wall sum has a strict pressure gap.

The algebra does not assert that every listed frequency occurs in the complete original contour deformation. Incidences, coincident captured-state contributions, and the original Abel tail must be determined by that deformation. No arbitrary substitute for the physical remaining part is introduced here.

## Physical residue sequence

Fix a nome depth \(a\). At a primitive \(d\)-th root \(\omega\), the scalar wall is \(t_0=p^{-a}\omega\). The closed-current pole order is at most

\[
m_d=\lfloor N/d\rfloor.
\]

After retaining its original scalar Laurent weight, every residue from a pole of this order has the exact form

\[
R_{d,\omega}(k)=p^{ak}\omega^{-k}P_{d,\omega}(k),
\qquad \deg P_{d,\omega}<m_d.
\tag{1}
\]

The polynomial includes every normal coefficient required by that residue and its physical contour incidence. The common factor \(p^{ak}\) can be removed before applying the shift operator \(Ef(k)=f(k+1)\). All primitive roots of order \(d\) are invariant as a set under inversion, so their annihilator is \(\Phi_d(E)^{m_d}\), where \(\Phi_d\) is the cyclotomic polynomial.

For the antipodal frequency, put \(m=\lfloor N/2\rfloor\). Its stripped sequence is \((-1)^kP_2(k)\). At even rank the highest coefficient proved nonzero in the earlier work has \(\deg P_2=m-1\).

## Exact complete annihilator

The elementary factorization \(z^j-1=\prod_{d\mid j}\Phi_d(z)\) gives the finite identity

\[
\boxed{
\prod_{d=1}^{N}\Phi_d(z)^{\lfloor N/d\rfloor}
=\prod_{j=1}^{N}(z^j-1).
}
\tag{2}
\]

In particular,

\[
\sum_{d\le N}\varphi(d)\lfloor N/d\rfloor
=\sum_{j\le N}j=\frac{N(N+1)}2.
\tag{3}
\]

Remove the antipodal factor and define

\[
Q_N(z)=\frac{\prod_{j=1}^{N}(z^j-1)}{(z+1)^m}
=\prod_{\substack{j\le N\\j\text{ odd}}}(z^j-1)
\prod_{\substack{j\le N\\j\text{ even}}}\frac{z^j-1}{z+1}.
\tag{4}
\]

This kills every other listed frequency with its full possible polynomial multiplicity and preserves the leading antipodal polynomial coefficient multiplied by \(Q_N(-1)\). It has degree

\[
L_N=\frac{N(N+1)}2-m.
\tag{5}
\]

Any shift polynomial required to annihilate all those frequency-polynomial spaces must have their indicated roots with those multiplicities, and therefore has degree at least \(L_N\). If the diagonal frequency \(d=1\) is absent, remove \((z-1)^N\); the degree becomes \(L_N-N\), still quadratic. This is a minimality statement for an annihilator based on the established pole-order information. Specific vanishing physical incidences or lower pole orders could reduce it and would require separate physical evidence.

The coefficient cost of (4) is much better than a generic root-separation estimate suggests. Directly,

\[
|Q_N(-1)|=2^{N}m!,
\qquad
\frac{Q_N(-z)}{Q_N(-1)}
=\prod_{\substack{j\le N\\j\text{ odd}}}\frac{1+z^j}{2}
\prod_{\substack{j\le N\\j\text{ even}}}\frac{1+z+\cdots+z^{j-1}}{j}.
\tag{6}
\]

The polynomial on the right has nonnegative coefficients summing to one. Thus

\[
\boxed{\|Q_N/Q_N(-1)\|_{\ell^1}=1.}
\tag{7}
\]

Multiplying (4) by \((E+1)^{m-1}\) additionally extracts the highest antipodal polynomial coefficient. The resulting degree is exactly \(N(N+1)/2-1\), and its normalized coefficient norm is at most \(2^{m-1}\). Restoring the common radial factor \(p^{ak}\) changes coefficient weights by a fixed exponential per unit shift. The quadratic charge range already precludes an arbitrarily small intensive scalar-charge window, regardless of the favorable stripped norm.

More explicitly, for \(R(k)=p^{ak}S(k)\),

\[
Q(E)S(k)=p^{-ak}Q(p^{-a}E)R(k).
\]

Multiplication of a filter by \(E^{-\lfloor L_N/2\rfloor}\) recenters its support and has an antipodal multiplier of unit modulus; it does not reduce its support diameter. A quadratic interval could still be useful for a distinct compactness argument if the entire intensive interval is in the required physical region and admits a uniform comparison estimate. The width calculation rules out the direct shrinking-window deduction from this complete filter, not every possible use of a fixed intensive interval.

## Concentration does not repair the width without a pressure estimate

Equation (6) is the probability-generating polynomial of a sum \(X=\sum_{j=1}^{N}X_j\) of independent variables. For odd \(j\), \(X_j\) is equally likely to be \(0\) or \(j\); for even \(j\), it is uniform on \(\{0,\ldots,j-1\}\). Hence

\[
\mathbb E X=L_N/2,
\qquad
\operatorname{Var}X
=\sum_{j\text{ odd}}\frac{j^2}{4}
+\sum_{j\text{ even}}\frac{j^2-1}{12}
=\frac{N^3}{18}+O(N^2).
\tag{8}
\]

After recentering, the effective charge width is therefore \(N^{3/2}\). The elementary bounded-variable estimate gives

\[
\mathbb P(|X-\mathbb EX|>w)
\le 2\exp\!\left[-\frac{2w^2}{\sum_{j\text{ odd}}j^2+\sum_{j\text{ even}}(j-1)^2}\right]
\le 2\exp[-c w^2/N^3].
\tag{9}
\]

This upper estimate does not provide quadratic exponential accuracy at any \(w=o(N^2)\). In fact such accuracy is impossible for this truncation. Require every odd variable to take its upper endpoint and every even variable to lie in its upper quarter. That event has probability at least \(2^{-\lceil N/2\rceil}4^{-\lfloor N/2\rfloor}\), while on it

\[
X-\mathbb EX
\ge\sum_{j\text{ odd}}\frac j2
+\sum_{j\text{ even}}\frac{j-1}{4}
=\frac{3N^2}{16}+O(N).
\tag{10}
\]

For every \(w=o(N^2)\), the discarded coefficient mass is therefore at least \(\exp[-O(N)]\). Truncating this exact filter to a shrinking intensive charge window cannot by itself suppress an unknown physical remaining contribution whose pressure exceeds the antipodal pressure by a fixed positive amount. More favorable cancellation inside that remaining contribution would need its own proof. The norm-one full filter alone supplies none.

## Low-order filter and the remaining condition

Let \(2\le D_N\le N\) and annihilate only orders \(d\le D_N\), excluding \(d=2\):

\[
Q_{N,D_N}(z)
=\prod_{\substack{d\le D_N\\d\ne2}}\Phi_d(z)^{\lfloor N/d\rfloor}.
\tag{11}
\]

Its degree obeys the elementary bound

\[
L_{N,D_N}
=\sum_{\substack{d\le D_N\\d\ne2}}\varphi(d)\lfloor N/d\rfloor
\le N D_N.
\tag{12}
\]

For every \(d\ne2\), the integer \(\Phi_d(-1)\) is nonzero, so \(|\Phi_d(-1)|\ge1\). Bounding each unit-root linear factor by two yields

\[
\left\|\frac{Q_{N,D_N}}{Q_{N,D_N}(-1)}\right\|_{\ell^1}
\le 2^{L_{N,D_N}}.
\tag{13}
\]

Thus \(D_N=o(N)\) gives charge width \(o(N^2)\) and coefficient cost \(\exp[o(N^2)]\). The additional antipodal difference \((E+1)^{m-1}\), and restoring radial weights on this shorter interval, retain both properties. A fixed finite set of actual competing walls is the special case of width \(O(N)\) and cost \(\exp[O(N)]\).

Consequently a strict, uniform quadratic pressure gap for the completed sum of all remaining physical wall contributions would make this low-order isolation effective: subquadratic filter costs cannot close the gap. Only the walls with comparable or larger pressure would then need exact annihilation. The highest polygon coefficient formula alone does not provide that required upper bound for their full signed residues. It omits their macroscopic normal contractions, captured-state components, and Abel incidence. The antipodal full normal bound currently established does not supply an upper bound for the general \(d>2\) completed residue.

The exact algebra therefore identifies a useful sufficient route and a concrete obstruction. Finite or slowly growing competing order sets are cheap to isolate; blindly annihilating all allowed cyclotomic orders requires a quadratic charge range. A pressure gap for the actual residual assembly, rather than a sharper bound on this complete algebraic filter, is the missing ingredient.
