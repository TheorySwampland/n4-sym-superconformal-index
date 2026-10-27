# Positive contact panel for the full physical continuation

Date: 2026-10-27. Batch 63, baseline `8597c34`. The exploration entry was read in full. This note gives a concrete positive-measure parametrization and a bounded integral residual for continuing the complete physical force through an isolated inversion-paired vector contact. It specializes the [physical cubic contact](full-physical-contact-cubic-60.md) to the one-arc continuation attempted in [Batch 62](full-physical-confined-continuation-62.md).

The construction replaces an analytic one-cut density by five physical panels, three of them independent. It enforces the required positive contact exponent, equal contact amplitude, perpendicular translated tangents, soft endpoints, inversion symmetry, and total mass before solving the force equation. Its full-force residual and parameter derivative have bounded contact corners. An exact rational integral for each polynomial panel evaluates the close Cauchy factors on that same positive current, avoiding raw quadrature across narrow translated poles. This supplies a usable numerical chart, not a solved saddle. No new numerical run, old certificate rerun, action, incidence, or pressure estimate is made in this analytic note.

## Physical variable and topology

Keep the full vector multiplicity one and the exact source

\[
p=e^{-1/17-i/10},\qquad x=e^{-1+17i/10},\qquad q=x^3/p,
\qquad a=\log p=-\frac1{17}-\frac i{10}.
\tag{1}
\]

Write the physical logarithm as \(U=\log z\), and define
\(k_\tau(u)=K(e^u)+2\tau\sinh u\). The auxiliary parameter changes only the first harmonic, as in Batch 62. At \(\tau=0\) this is the original full force; none of the following equations scales a vector residue.

Assume the support remains one oriented arc from \(-E\) to \(E\), with positive mass coordinate \(m\in[0,1]\), and

\[
U(1-m)=-U(m).
\tag{2}
\]

A generic isolated contact and its distinct inversion companion give four ordered interior vertices. Write their masses and positions as

\[
0<\alpha<\beta<\frac12<1-\beta<1-\alpha<1,
\qquad
Z_1,Z_2,-Z_2,-Z_1.
\tag{3}
\]

There are five physical panels \(C_0,\ldots,C_4\), with endpoints

\[
(-E,Z_1),\quad (Z_1,Z_2),\quad (Z_2,-Z_2),\quad
(-Z_2,-Z_1),\quad(-Z_1,E).
\tag{4}
\]

Their masses are

\[
q_0=\alpha,\quad q_1=\beta-\alpha,\quad q_2=1-2\beta,
\qquad q_3=q_1,\quad q_4=q_0,
\quad 2q_0+2q_1+q_2=1.
\tag{5}
\]

All three independent masses are strictly positive. This is the minimal panel count for a single physical arc with four distinct interior contact preimages. It does not assert that every support topology has this form.

Two inversion-compatible pairings must be distinguished:

| Pairing | Contact constraint | Physical contact pairs |
| --- | --- | --- |
| Each pair straddles the inversion center | \(Z_1+Z_2=a\) | \((1,3)\), \((2,4)\) |
| Each pair lies on one side of the inversion center | \(Z_1-Z_2=a\) | \((1,2)\), \((3,4)\) |

The first row is the central contact topology: \(Z_1-(-Z_2)=Z_2-(-Z_1)=a\). The second row has \(Z_1-Z_2=(-Z_2)-(-Z_1)=a\). Selecting the row requires the actual contact preimages of the continued curve; the saved minimum and maximum of a phase-shift function alone do not fix that order.

The tangents along increasing physical mass have the pattern

\[
T_1=T_4=T,\qquad T_2=T_3=\chi iT,
\qquad T=e^{i\phi},\quad \chi\in\{+1,-1\}.
\tag{6}
\]

This enforces the perpendicular translated tangents at both contacts. Inversion preserves the tangent along increasing mass, explaining the equalities in (6). The four vertices have one common positive leading line-density amplitude \(A>0\): equality within each reciprocal contact and inversion together identify all four amplitudes.

A self-dual contact, in which inversion exchanges its two preimages, would have equal translated tangents by (2). It therefore cannot be initialized as the regular perpendicular four-half-arc contact considered here. In the central topology, the limit \(Z_1=Z_2=a/2\) merges vertices and lies outside this chart. A degenerate contact, symmetry breaking, or another topology requires separate treatment rather than setting the five-panel mass or position data to that limit.

## Positive mass fixed before geometry

Use a real parameter \(r\in[0,1]\) on every panel. On the independent outer panel, which runs from a soft endpoint to a contact, prescribe

\[
d\mu_0=w_0(r)\,dr,
\qquad w_0(r)=60q_0r^2(1-r)^3.
\tag{7}
\]

On the contact-to-contact bridge and middle panel, prescribe

\[
d\mu_e=w_e(r)\,dr,
\qquad w_e(r)=140q_er^3(1-r)^3,
\qquad e=1,2.
\tag{8}
\]

The beta integrals are \(B(3,4)=1/60\) and \(B(4,4)=1/140\), so each panel has mass exactly \(q_e\). Set

\[
U_4(r)=-U_0(1-r),\quad w_4(r)=w_0(1-r),
\qquad
U_3(r)=-U_1(1-r),\quad w_3(r)=w_1(1-r),
\tag{9}
\]

and require

\[
U_2(1-r)=-U_2(r).
\tag{10}
\]

Equations (5), (7)–(10) produce exactly one normalized positive physical measure, pushed forward by \(z=e^{U_e(r)}\). There is no independent measure on a translated copy. Sheet and winding data, if needed for diagnostics, are computed from these physical panels and cannot be set separately.

Suppose near a left contact

\[
U(r)=Z+Vr^3+O(r^4),\qquad w(r)=Cr^3+O(r^4).
\]

Then its positive line density in the signed unit-tangent coordinate has leading amplitude

\[
\frac{d\mu}{d|U-Z|}
=\frac{C}{3|V|^{4/3}}|U-Z|^{1/3}[1+o(1)].
\tag{11}
\]

The same formula applies to a right contact with
\(U(r)=Z-V(1-r)^3+O((1-r)^4)\). Thus the required positive cubic contact is imposed exactly by the following endpoint coefficients:

\[
V_0=T_1\left(\frac{20q_0}{A}\right)^{3/4},
\qquad
V_{e,L}=T_L\left(\frac{140q_e}{3A}\right)^{3/4},
\quad
V_{e,R}=T_R\left(\frac{140q_e}{3A}\right)^{3/4}
\quad(e=1,2).
\tag{12}
\]

The positive real powers in (12) are unambiguous. For panel 1, \((T_L,T_R)=(T_1,T_2)\); for panel 2, both are \(T_2\). The right-contact coefficient of panel 0 is \(V_0\).

In every case the positive contact mass coordinate is

\[
|U-Z|=\left(\frac{4|m-m_*|}{3A}\right)^{3/4}[1+o(1)].
\tag{12a}
\]

Thus the integer-power panel variable resolves the required \(3/4\) inverse-mass law, rather than substituting the ordinary soft-endpoint \(2/3\) law at an interior contact.

At the outer soft endpoint, require
\(U_0(r)=-E+Dr^2+O(r^3)\), with \(D\ne0\). Since \(w_0(r)\sim60q_0r^2\), its positive line density is proportional to \(|U+E|^{1/2}\). Thus the same fixed mass coordinate handles the ordinary soft endpoint and the physical \(1/3\) contact without changing their exponents during Newton iteration.

For the central pairing, an equivalent implementation takes the independent panels on the upper half together with the full middle panel. Put

\[
C_-=-\frac a2-c,\qquad C_+=-\frac a2+c.
\tag{12b}
\]

The three panels then run from \(-C_-\) to \(C_-\), from \(C_-\) to \(C_+\), and from \(C_+\) to \(E\). Their weights are respectively \(140q_{\rm mid}r^3(1-r)^3\), \(140q_{\rm br}r^3(1-r)^3\), and \(60q_{\rm out}r^3(1-r)^2\), with \(q_{\rm mid}+2q_{\rm br}+2q_{\rm out}=1\). The remaining panels are the inverted bridge and outer panel. Taking tangents \(T\) at \(C_-\) and \(iT\) at \(C_+\) is one of the choices in (6). This is the same positive chart with the outer-panel orientation reversed, and matches the direct five-panel Newton parametrization used in the Batch 63 construction attempt.

## Explicit polynomial geometry

Let \(B_j^n(r)=\binom njr^j(1-r)^{n-j}\). A contact-to-contact panel from \(L\) to \(R\), with the coefficients \(V_L,V_R\) prescribed by (12), can be written

\[
U(r)=\sum_{j=0}^{7}b_j B_j^7(r)
+r^4(1-r)^4\sum_{j=0}^{J}c_jP_j(2r-1),
\tag{13}
\]

where \(P_j\) may be Legendre or Chebyshev polynomials and

\[
(b_0,\ldots,b_7)=
\left(L,L,L,L+\frac{V_L}{35},
R-\frac{V_R}{35},R,R,R\right).
\tag{14}
\]

The complex \(c_j\) are unconstrained shape variables. This gives

\[
U(r)=L+V_Lr^3+O(r^4),\qquad
U(r)=R-V_R(1-r)^3+O((1-r)^4)
\tag{15}
\]

identically, rather than through penalty equations. For the middle panel, \(R=-L\) and \(V_L=V_R\); its Bernstein part already satisfies (10). Keeping only odd \(j\) in its correction enforces (10) exactly.

The soft-to-contact panel has the analogous expression

\[
U_0(r)=\sum_{j=0}^{5}b_j B_j^5(r)
+r^2(1-r)^4\sum_{j=0}^{J_0}c_{0j}P_j(2r-1),
\tag{16}
\]

with

\[
(b_0,\ldots,b_5)=
\left(-E,-E,Z_1-\frac{V_0}{10},Z_1,Z_1,Z_1\right).
\tag{17}
\]

It has \(U_0'(0)=0\) and the required cubic contact at \(r=1\). The nonzero quadratic coefficient at its soft endpoint is an acceptance condition; the polynomial chart does not prevent its accidental degeneration.

The independent scalar variables are the positive masses \(q_0,q_1,q_2\) subject to (5), the positive amplitude \(A\), the tangent phase \(\phi\), the endpoint \(E\), and one of \(Z_1,Z_2\), with the other fixed by the selected contact relation. The polynomial corrections supply the remaining shape variables. Positivity can be parameterized without an inequality solver: choose positive \(a_0,a_1,a_2\) and set

\[
q_j=\frac{a_j}{2a_0+2a_1+a_2},\qquad
a_j=e^{\eta_j},\quad A=e^\gamma.
\tag{18}
\]

One common scaling of the \(a_j\) is redundant and should be fixed. The discrete pairing and \(\chi\) are topology choices, not continuous Newton variables.

## Complete force with exact self subtraction

The force on the actual positive current is

\[
F_e(r)=\sum_{f=0}^{4}
\int_0^1w_f(s)k_\tau\bigl(U_e(r)-U_f(s)\bigr)\,ds,
\tag{19}
\]

with the Haar principal value on \(f=e\). Every original vector factor and the entire correlated chiral bath remain in \(k_\tau\). The desired residual is \(F_e(r)=0\) on the occupied panels. Inversion makes the force odd, so a common constant force must be zero in this class. Only the independent panels and one half of the middle panel need collocation.

For an interior point where \(U'_e(r)\ne0\), the exact self contribution is

\[
\begin{aligned}
F_{e,\mathrm{self}}(r)
={}&\frac{2w_e(r)}{U'_e(r)}\log\frac r{1-r}\\
&+\int_0^1\left[
w_e(s)k_\tau\bigl(U_e(r)-U_e(s)\bigr)
-\frac{2w_e(r)}{U'_e(r)(r-s)}
\right]ds.
\end{aligned}
\tag{20}
\]

No principal value is left in the integral in (20). The diagonal value of its bracket is

\[
\boxed{\qquad
\frac{w_e(r)U_e''(r)}{U_e'(r)^2}
-\frac{2w_e'(r)}{U_e'(r)}.
\qquad}
\tag{21}
\]

To check its sign, put \(s=r+h\). The Haar part has expansion
\(2/[U(r)-U(r+h)]=-2/[U'(r)h]+U''(r)/U'(r)^2+O(h)\); multiplication by \(w(r+h)\) gives the second, negative term in (21). The physical regular remainder is odd at the Haar origin and has zero constant term.

For a complete numerical kernel one may use the same exact near-vector/far-vector split as Batch 62. In the protected chiral annulus,

\[
\begin{aligned}
k_\tau(u)
={}&\coth\frac u2
-2\sum_{n=1}^{L}
\frac{p^n\sinh u}{1-2p^n\cosh u+p^{2n}}\\
&+2\sum_{m\ge1}\left[
g_m-\frac{p^{(L+1)m}}{1-p^m}
\right]\sinh(mu)+2\tau\sinh u,\\
g_m={}&-\frac{q^m}{1-q^m}
+\frac{3(x^m-x^{2m})}{(1-p^m)(1-q^m)}.
\end{aligned}
\tag{22}
\]

The infinite sum in (22) includes every far vector. A numerical source cutoff requires its complete geometric tail bound; it must not be interpreted as changing the source. The contact poles themselves stay in the exact finite rational part. Evaluation near \(u=0\) should use the subtracted Haar expansion in (20), avoiding cancellation between two large floating-point values.

## Bounded contact corner and parameter derivative

After translating a reciprocal pair by \(a\), the local denominators of distinct contact half-panels have the form

\[
V_e r^3-V_f s^3+O(r^4+s^4),
\qquad w_f(s)=O(s^3).
\tag{23}
\]

For opposite half-panels of the same physical arc, the leading vectors have opposite directions, and the denominator is a nonzero multiple of a positive sum of cubes. For reciprocal panels, their directions differ by a right angle, so

\[
|V_e r^3-V_f s^3|
\ge\frac{\min(|V_e|,|V_f|)}{\sqrt2}(r^3+s^3)
\tag{24}
\]

at leading order. Therefore the cross-panel singular quotient is bounded by a constant times \(s^3/(r^3+s^3)\). The Haar residue on adjacent physical panels is two; the reciprocal vector residue is one. Both are retained. Neither creates an unbounded corner in the weighted variables.

The same-panel bracket in (20) is also bounded at a cubic contact. For its model \(U(r)=Vr^3\), \(w(r)=Cr^3\), the singular part is

\[
\frac{2C}{V}
\left[\frac{s^3}{r^3-s^3}-\frac{r}{3(r-s)}\right].
\tag{25}
\]

Its apparent diagonal pole is removable, and the expression is bounded as \((r,s)\to(0,0)\); the diagonal limit is \(-4C/(3V)\). The logarithmic term outside the integral in (20) is \(O(r\log r)\). At a soft endpoint, the corresponding powers are \(U-E=O(r^2)\) and \(w=O(r^2)\), with the same bounded conclusion. These statements assume the displayed leading coefficients are nonzero and the panel has no additional collision away from its assigned corners.

The bounded corner need not have a direction-independent limit. A quadrature implementation should split corner squares into the triangles \(s\le r\) and \(r\le s\) and use \(s=rt\) or \(r=st\), respectively. The transformed rational model contains \(t^3/(V_e-V_ft^3)\) and the triangular Jacobian; the assigned opposite or perpendicular rays keep the denominator away from zero. This is a direct way to resolve the corner without guessing a new Cauchy sheet.

The Newton derivative can be evaluated from (20) or from the consistently regularized version of

\[
\delta F_e(r)=\sum_f\int_0^1
\left[
\delta w_f(s)k_\tau(\Delta_{ef})
+w_f(s)k_\tau'(\Delta_{ef})
\bigl(\delta U_e(r)-\delta U_f(s)\bigr)
\right]ds,
\quad \Delta_{ef}=U_e(r)-U_f(s).
\tag{26}
\]

The contact relation is imposed identically in the chart, so at a reciprocal corner its variation satisfies
\(\delta U_e(0)-\delta U_f(0)=0\). The remaining numerator is \(O(r^3+s^3)\). Consequently the apparent double Cauchy pole in \(k_\tau'\) is again multiplied by sufficient vanishing mass to give a bounded corner. Moving the two contact positions independently would lose this property; it is one reason to eliminate the contact constraint analytically before Newton iteration.

## Exact polynomial-panel Cauchy integral

The contact corner is bounded in the preceding variables, but a translated pole very near a panel can still defeat a fixed raw quadrature. For the polynomial geometries (13), (16) and polynomial beta weights, the entire Cauchy contribution has an exact finite rational integral. Define, for each actual panel,

\[
C_e(Z)=\int_0^1\frac{w_e(r)}{Z-U_e(r)}\,dr.
\tag{27}
\]

This is the Cauchy transform of the prescribed positive measure, without a reference contour. Put \(D(r)=Z-U_e(r)\), \(N(r)=w_e(r)\), cancel any exact common polynomial factor, and perform polynomial division and partial fractions. When the remaining roots \(r_j\) of \(D\) are simple,

\[
\frac{N(r)}{D(r)}=Q(r)+\sum_j\frac{A_j}{r-r_j},
\qquad
A_j=-\frac{w_e(r_j)}{U'_e(r_j)}
\tag{28}
\]

at every uncancelled simple root. The latter residue expression is unchanged by an earlier exact common-factor cancellation. If \(Q(r)=\sum_lq_lr^l\), the result is

\[
\boxed{\qquad
C_e(Z)=\sum_l\frac{q_l}{l+1}+\sum_j A_j\,\mathcal L(r_j),
\qquad
\mathcal L(\zeta)=\operatorname{Log}\frac{1-\zeta}{-\zeta}.
\qquad}
\tag{29}
\]

The branch in (29) is fixed by

\[
\mathcal L(\zeta)=\int_0^1\frac{dr}{r-\zeta},
\qquad \zeta\notin[0,1],\qquad
\mathcal L(\zeta)\longrightarrow0\quad(\zeta\longrightarrow\infty).
\tag{30}
\]

Equivalently, continue the logarithm of \(r-\zeta\) along the actual real parameter path from 0 to 1 and take its endpoint difference. For this specific ratio, the principal logarithm in (29) already gives that continuation: the map \((1-\zeta)/(-\zeta)=1-1/\zeta\) sends the deleted interval \([0,1]\) to the negative real cut of the logarithm. This does not license a principal-log replacement in the original many-body action or in another inherited-sheet expression.

At a known self-evaluation point \(Z=U_e(r_0)\), with \(0<r_0<1\) and \(U_e'(r_0)\ne0\), first factor the known root \(r-r_0\) and use

\[
\mathcal L_{\rm PV}(r_0)=\log\frac{1-r_0}{r_0}
\tag{31}
\]

for that term. This is exactly the Haar principal value already specified in (19)–(20). It is preferable to infer this known real root from the collocation parameter rather than deciding whether a nearly real numerical root lies above or below the interval. An additional real interior root at a translated probe is an additional physical contact; it must not silently receive the self principal-value prescription.

At a prescribed cubic contact endpoint, cancellation precedes root finding. For example, at \(Z=U_e(0)\), both \(D\) and \(N\) have an exact factor \(r^3\), and

\[
\frac{N(r)}{D(r)}\longrightarrow-\frac{C}{V_L}.
\]

At \(Z=U_e(1)\), the common factor is \((1-r)^3\), and the limit is \(C/V_R\). A soft endpoint similarly cancels a common quadratic factor. These are identities of the imposed polynomial chart, not an instruction to discard a nonzero remainder from an arbitrary approximate curve.

Repeated nonphysical roots are possible at critical values of the polynomial map. The exact formula then includes higher partial fractions \(A_{j,k}(r-r_j)^{-k}\). Their elementary integrals are

\[
\mathcal L_k(\zeta)=
\frac{(1-\zeta)^{1-k}-(-\zeta)^{1-k}}{1-k},
\qquad k\ge2.
\tag{32}
\]

For a root of multiplicity \(m\), its coefficient is
\(A_{j,k}=[\partial_r^{m-k}\{(r-r_j)^mN/D\}]_{r=r_j}/(m-k)!\).
Near coalescing roots, the sum in (29) can be ill-conditioned even though the physical transform is regular; a grouped repeated-root evaluation or equivalent rational integration should preserve the cancellation. No accuracy claim follows merely from applying a polynomial root routine.

## Orientation and the one-current rule

The bank limits of the fixed function (30) are

\[
\mathcal L(r_0\pm i0)
=\log\frac{1-r_0}{r_0}\pm i\pi.
\]

Let the plus bank of a panel be its left side along increasing \(r\). Its corresponding root approaches \(r_0+i0\), so (28)–(29) give

\[
\boxed{\qquad
C_{e,+}(U_e(r_0))-C_{e,-}(U_e(r_0))
=-2\pi i\,\frac{w_e(r_0)}{U'_e(r_0)}.
\qquad}
\tag{33}
\]

Thus the rational formula has precisely the physical Cauchy jump of the same positive panel measure. Root permutations under analytic continuation do not change the sum. Crossing a panel changes a root's bank and produces (33); it does not introduce a freely selectable integer for that shifted probe.

Reversing a parameterization, \(U^{\rm rev}(r)=U(1-r)\), \(w^{\rm rev}(r)=w(1-r)\), preserves its positive measure and its Cauchy transform. In the simple-root formula, \(r_j\mapsto1-r_j\), \(A_j\mapsto-A_j\), and \(\mathcal L(1-r_j)=-\mathcal L(r_j)\), so the invariance holds term by term. For the inverted physical panel in (9),

\[
C_{\rm inv}(Z)=-C(-Z).
\tag{34}
\]

These identities preserve orientation and inversion without introducing a sign choice for the positive weights.

To use the exact transform in the full force, subtract the close logarithmic poles explicitly. For a chosen \(L_c\), write

\[
k_\tau(u)=\frac2u+
\sum_{n=1}^{L_c}\left(\frac1{u-na}+\frac1{u+na}\right)
+R_{\tau,L_c}(u).
\tag{35}
\]

The residue at each retained vector pole is one. The remainder is the complete kernel minus these displayed terms; it is holomorphic on the required pair-difference region only when every other divisor is outside that region. In the proposed first-contact computation, the first two vector translates are extracted this way. The other retained rational vector factors and the complete far-vector and chiral source remain in the remainder, using (22). If another divisor approaches the panels, it must also be extracted or the chart changed.

At \(U=U_e(r)\), the exact close-pole contribution to the force is then

\[
\begin{aligned}
F_e(r)={}&2C_e^{\rm PV}(U)+2\sum_{f\ne e}C_f(U)\\
&+\sum_{n=1}^{L_c}\sum_f
\bigl[C_f(U-na)+C_f(U+na)\bigr]\\
&+\sum_f\int_0^1w_f(s)
R_{\tau,L_c}\bigl(U-U_f(s)\bigr)\,ds.
\end{aligned}
\tag{36}
\]

Every transform in (36) is the same actual positive panel transform (27). Only the regular remainder is left to quadrature. At the assigned contact vertices, the endpoint cancellations described above give the finite limiting Cauchy values. This formula directly addresses a narrow translated pole that raw quadrature fails to resolve while preserving the full physical source and the common positive current.

## Construction step supplied by this chart

A computation can now select the observed contact pairing, use the last positive contour to initialize its five physical pieces, and project those pieces onto (13)–(17). The projection must impose the new perpendicular tangents and cubic mass laws; merely retaining the old analytic density is not this construction. The positive masses, contact amplitude, endpoint, contact center, tangent phase, and shape coefficients are then solved jointly using the complete residual (19)–(22).

Acceptance requires the actual residual on additional positive-mass probes, stable corner quadrature, nonzero endpoint and contact coefficients, and absence of unassigned translated contacts or self-intersections. If a panel collapses, a new contact appears, or its tangent becomes singular away from the specified vertices, this chart has reached its boundary and the graph must be changed. Increasing a polynomial degree alone does not repair such a topology change.

The new contribution is the explicit positive five-panel coordinate, its bounded residual and derivative, and its exact polynomial-panel evaluation of the close Cauchy factors. No existence or convergence claim follows from writing this system. In particular it does not establish a continuation below the accepted Batch 62 point, a solution at \(\tau=0\), or original-cycle participation.
