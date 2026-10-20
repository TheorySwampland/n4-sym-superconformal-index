# A period and first jet formula for the continuous trace

Date: 2026-10-20. The canonical rank-three continuous-component trace admits a concrete expression consisting of one elliptic period and two finite residue sums. One sum uses the first normal derivative of an explicit scalar elliptic reference form; the other measures the first normal difference between the actual elliptic-gamma source and that reference. The formula retains the physical period transitions. In particular, the restriction of the source to the continuous curve is not used as a substitute for its normal derivative.

The compact-component statement below assumes the reduced, isolated, rank-one normal hypothesis of [continuous adjunction](finite-beta-continuous-koszul-adjunction.md). The ordinary physical curve and its six isolated three-point base charts have the required local mechanism. This note does not assert that those local checks alone exclude every other component or exceptional intersection of a chosen global resolution. Simple branching is additionally assumed when identifying the finite pole set with six distinct points. The new deductions await independent review.

Subsequent result: [the actual rank-three certificate](finite-beta-rank-three-nonzero-continuous-group.md) establishes these component and branching hypotheses at the physical regulator. [The scalar-reference torsion formula](finite-beta-scalar-reference-torsion.md) evaluates the reference residue sum, and [the actual period calculation](finite-beta-continuous-period-evaluation.md) supplies the period, source jets, and lift corrections. The general formula below retains its stated hypotheses away from that certified parameter.

## Convention

Use additive coordinates \(P,Q\) of period lattice \(\mathbb Z+\tau\mathbb Z\), with \(z_1=e^{2\pi iP}\), \(z_2=e^{2\pi iQ}\), and \(z_3=1\). Write \(W(q)\) and \(\mathcal R(q)\) for the physical multiplicative functions evaluated at \(e^{2\pi iq}\). Thus

$$
W(q+\tau)=\mathcal R(q)W(q),\qquad
\mathcal R(q+\tau)=\mathcal R(q),\qquad
\mathcal R(-q)=\mathcal R(q)^{-1}.
\tag{1}
$$

To keep the physical logarithmic differential normalization, put

$$
\begin{aligned}
\mathscr W(P,Q)&=(2\pi i)^2W(P)W(Q)W(P-Q),\\
\Omega&=\mathscr W(P,Q)\,dP\wedge dQ,\\
A_1&=\mathcal R(P)\mathcal R(P-Q),&
A_2&=\mathcal R(Q)/\mathcal R(P-Q),\\
f_i&=1-A_i.
\end{aligned}
\tag{2}
$$

All traces in this note use the target frame \(d\log A_1\wedge d\log A_2\), as in [Koszul source descent](finite-beta-koszul-source-descent.md). At \(A_1=A_2=1\), this equals \(df_1\wedge df_2\). Omitting the factor \((2\pi i)^2\) in (2) divides every source, period, residue, and trace below by that same constant.

Let \(C\) be the compact normalization of the ordered-fiber branch

$$
\mathcal R(q_1)=\mathcal R(q_2)=\mathcal R(q_3)=\lambda,
\qquad q_1+q_2+q_3=0,
\qquad Q=q_1,\quad P=-q_3.
\tag{3}
$$

Assume a resolved neighborhood of \(C\) is smooth, contains no other part of the special fiber, and satisfies

$$
(f_1,f_2)=\mathcal I_C.
\tag{4}
$$

Locally \(f_i=h b_i\), where \(b_1,b_2\) have no common zero on \(C\). The trace assigned to this component by the descended cocycle \(M\exp\Theta\) is denoted \(\mathfrak T_C\).

## Elliptic reference

The exact physical norm in [continuous-branch grouping](finite-beta-continuous-branch-grouping.md) gives

$$
\mathscr W|_C=G(\lambda),
\qquad
G(\lambda)=(2\pi i)^2C_0\frac{(\lambda+1)^2}{\lambda},
\qquad C_0\ne0.
\tag{5}
$$

Choose the scalar elliptic two-form

$$
\boxed{\Omega_{\mathrm{ref}}
=G(\mathcal R(Q))\,dP\wedge dQ.}
\tag{6}
$$

It agrees with every physical period representative on \(C\), because its period character \(A_1^{m_1}A_2^{m_2}\) is one there. It is a genuine scalar meromorphic form on the elliptic surface, rather than a choice of local physical lifts.

The only poles of (6) are above \(\mathcal R(Q)=0,\infty\). At the relevant base configurations, the [physical resolution](finite-beta-physical-base-resolution.md) has coordinates \(u=w^2q\), with \(q\) a nonzero unit. If \(Q\) is the simple root in the zero or pole fiber, the possible pole of \(G(\mathcal R(Q))\) is \(u^{-1}\). If \(Q\) is the double root, it is \(w^{-2}\). The pulled-back volume contributes \(w^2\) in either case. Consequently (6) is holomorphic in these finite-target base charts, as well as on the ordinary part of \(C\). Under the neighborhood hypothesis (4), it supplies a scalar holomorphic reference near the component.

Its scalar proper trace is denoted \(\mathfrak T_{\mathrm{ref}}\). A finite residue formula for that number is given below, so it need not be left as an unevaluated proper trace.

## Adjunction differential

Put

$$
d_i=\left.\partial_q\log\mathcal R(q)\right|_{q=q_i}.
\tag{7}
$$

Differentiation of (3) gives \(d_1^{-1}+d_2^{-1}+d_3^{-1}=0\). On the chart \(h=f_1\), write \(f_2=h\phi(h,q)\), and put \(\phi_0=\phi|_C\). The normal relation and the adjunction differential are

$$
\phi_0=\frac{d_1}{d_3},
\qquad
\alpha=\operatorname{Res}_C\frac{\Omega_{\mathrm{ref}}}{f_1}
=-\frac{G(\lambda)}{d_2+d_3}\,dQ
=\frac{G(\lambda)}{\lambda d_2d_3}\,d\lambda.
\tag{8}
$$

The last expression is invariant under \(q_2\leftrightarrow q_3\). Hence \(\alpha\) descends through the degree-two map \(Q:C\to E\):

$$
\boxed{\alpha=Q^*\omega_E.}
\tag{9}
$$

This is a scalar elliptic differential, so there is no residual source character on its period edges.

Let \(D\subset C\) be the zero divisor of \(b_1\), equivalently the pole divisor of \(\phi_0=b_2/b_1\). For a simply branched degree-three multiplier, \(D\) consists of the six points at which \(q_2=q_3\), including the two resolved points over \(\lambda=0,\infty\). The projection \(Q:C\to E\) is simply ramified there. Both \(\phi_0\) and \(\alpha\) have at most simple poles at these points. This also follows directly from the local form \(f_2=k\), \(f_1=k\psi(k,t)\), where \(\psi(0,t)\) has a simple zero: if \(\Omega_{\mathrm{ref}}=V(k,t)\,dk\wedge dt\), then \(\alpha=V(0,t)\,dt/\psi(0,t)\).

An explicit elliptic expression is available without choosing the other two inverse branches. Let the four finite nonzero critical values be \(\lambda_c\), set \(F_4(\lambda)=\prod_c(\lambda-\lambda_c)\), and define the nonzero constant \(K\) by

$$
\prod_{i=1}^3d_i=K\frac{F_4(\lambda)}{\lambda^2}.
\tag{10}
$$

The divisor on both sides agrees: there is a simple zero at each of those four critical values, a double pole at zero, and quadratic growth at infinity. Thus

$$
\boxed{
\omega_E
=\frac{G(\mathcal R(Q))\,\mathcal R(Q)^2
\bigl(\partial_Q\log\mathcal R(Q)\bigr)^2}
{K F_4(\mathcal R(Q))}\,dQ.
}
\tag{11}
$$

Its poles are the six simple companion roots in the corresponding branch fibers. Formula (11), or equivalently (8), makes the period below an ordinary elliptic period of a specified meromorphic differential.

## First normal difference

Choose local physical period lifts. Since \(\Omega-\Omega_{\mathrm{ref}}\) vanishes on \(C\), the meromorphic differential

$$
\boxed{
j=\operatorname{Res}_C
\frac{\Omega-\Omega_{\mathrm{ref}}}{f_1f_2}
}
\tag{12}
$$

is defined on each such lift. It is the first normal difference, rather than the difference of restricted weights. Near \(p\in D\), use the regular chart \(k=f_2\), \(f_1=k\psi\), and write

$$
\Omega-\Omega_{\mathrm{ref}}
=k\,a(k,t)\,dk\wedge dt.
$$

Then

$$
j=\frac{a(0,t)}{\psi(0,t)}\,dt,
\qquad
\operatorname{Res}_p j
=\frac{a(0,0)}{\partial_t\psi(0,0)}.
\tag{13}
$$

Thus the correction at each simple point of \(D\) is an explicit first derivative and a one-variable residue. The resolved base chart must be used at \(\lambda=0,\infty\); no derivative of a singular unreduced coordinate expression is intended there.

Away from that base set, an equally explicit formula uses \(q=Q\) and \(F=\partial_P f_1\):

$$
\boxed{
j=\frac{\partial_P\mathscr W}{F^2\phi_0}\,dQ
=
\frac{G(\lambda)\bigl[
\partial_q\log W(q_2)-\partial_q\log W(q_3)
\bigr]d_3}
{(d_2+d_3)^2d_1}\,dQ.
}
\tag{14}
$$

All factors in (14) are the full physical gamma or theta functions. The expression extends meromorphically to the resolved points through (12).

For example, at an ordinary branch point with equal local lifts \(q_2=q_3=r\), \(\lambda_c=\mathcal R(r)\ne0,\infty\), and a regular nonzero \(W(r)\), expansion of (14) gives

$$
\operatorname{Res}_p j
=-\frac{2G(\lambda_c)\,\partial_q^2\log W(r)}
{\bigl(\partial_q^2\log\mathcal R(r)\bigr)^2}.
\tag{15}
$$

This shortcut is not applied at the two physical base points.

## Period correction

Take smooth period coordinates \(\rho_1,\rho_2\), increasing by one under \(P\mapsto P+\tau\), \(Q\mapsto Q+\tau\), respectively, and put \(\beta_i=\bar\partial\rho_i\). On the \(h=f_1\) chart write

$$
\Omega=\omega(h,q)\,dh\wedge dq,\qquad
\Omega_{\mathrm{ref}}=\omega^{\mathrm{ref}}(h,q)\,dh\wedge dq.
$$

Their zeroth coefficients coincide; denote that coefficient by \(\omega_0\). Set

$$
\Delta\omega_1=
\left.\partial_h(\omega-\omega^{\mathrm{ref}})\right|_C,
\qquad
J=\Delta\omega_1+\omega_0(\rho_1+\phi_0\rho_2),
\qquad B=1+|\phi_0|^2.
\tag{16}
$$

Under a period change \(m=(m_1,m_2)\), the first normal coefficient changes by \(-\omega_0(m_1+m_2\phi_0)\). Therefore \(J\) is single-valued, and

$$
\bar\partial J=\omega_0(\beta_1+\phi_0\beta_2).
\tag{17}
$$

Apply the compact homotopy \(H=\sigma(1+\bar\partial\sigma)^{-1}\) of [the seam comparison](finite-beta-koszul-seam-comparison.md), with \(\sigma=(\overline f_1e_1+\overline f_2e_2)/(|f_1|^2+|f_2|^2)\), and shrink its normal cutoff to \(C\). The complete normal localization is recorded in [the rank-three continuous-trace calculation](finite-beta-rank-three-continuous-trace.md). Subtracting the scalar reference removes the common zeroth-order and normal-map terms. The remaining Serre integrand is

$$
\begin{aligned}
\eta_{\mathrm{diff}}
&=\omega_0\,dq\wedge
\frac{\beta_2-\overline{\phi_0}\beta_1}{B}
-J\,dq\wedge\frac{\bar\partial\overline{\phi_0}}{B^2}\\
&=\alpha\wedge\beta_2+
\bar\partial\left[
\frac{J\overline{\phi_0}}{B}\,dq
\right].
\end{aligned}
\tag{18}
$$

The second equality follows directly from (17); in particular \(\bar\partial(F\,dq)=-dq\wedge\bar\partial F\). The trace convention is
\(\mathfrak T_C-\mathfrak T_{\mathrm{ref}}=(2\pi i)^{-1}\int_C\eta_{\mathrm{diff}}\).

Delete small disks around \(D\). Their boundary orientation is clockwise. Near such a point, \(\overline{\phi_0}/B=1/\phi_0+o(1)\), and the residue of the boundary form in (18) is
\(\operatorname{Res}_p j+\rho_2(p)\operatorname{Res}_p\alpha\).
Consequently

$$
\mathfrak T_C-\mathfrak T_{\mathrm{ref}}
=\frac1{2\pi i}\int_C\alpha\wedge\beta_2
-\sum_{p\in D}
\left[
\operatorname{Res}_p j+\rho_2(p)\operatorname{Res}_p\alpha
\right].
\tag{19}
$$

The simple-pole property established above justifies evaluating \(\rho_2\) at the pole. For a degeneration with higher poles, retain the actual small-circle integrals in this step instead of this shorthand.

Choose a period parallelogram for \(Q=x+\tau y\), with no pole on its edges, and use physical lifts compatible with it. Put \(\rho_2=y\), and let \(\mathcal A_E\) be its lower edge, oriented from \(Q_0\) to \(Q_0+1\). For a scalar elliptic differential,

$$
\int_E\omega_E\wedge\bar\partial y
=\int_{\mathcal A_E}\omega_E
+2\pi i\sum_{s}y(s)\operatorname{Res}_s\omega_E.
\tag{20}
$$

For instance, \(\omega_E\wedge\bar\partial y=f(Q)\,dx\wedge dy\) when \(\omega_E=f(Q)dQ\); the horizontal period jumps by minus \(2\pi i\) times the enclosed residue as its height increases. Pulling (20) back by the degree-two map \(Q\) cancels the weighted residues in (19). The result is

$$
\boxed{
\mathfrak T_C
=\mathfrak T_{\mathrm{ref}}
+\frac{2}{2\pi i}\int_{\mathcal A_E}\omega_E
-\sum_{p\in D}\operatorname{Res}_p j.
}
\tag{21}
$$

The lift convention matters for the separate terms. Changing a \(Q\)-lift by \(m_2\tau\) changes the polar part of \(j\) by \(-m_2\alpha\); the matching change of period cut compensates it. A \(P\)-lift change adds a differential regular at \(D\). Equation (19), and therefore the combined expression (21), is invariant.

## Finite reference evaluation

There is no need to determine \(\mathfrak T_{\mathrm{ref}}\) through a separate limiting current. Choose a generic complex number \(\mu\), so that the finite set \(\phi_0^{-1}(\mu)\) avoids the base charts, the poles of \(\phi_0\), and ramification of \(\phi_0\). Write

$$
\phi(h,q)=\phi_0(q)+h\phi_1(q)+O(h^2),
\qquad
\omega^{\mathrm{ref}}(h,q)=\omega_0(q)+h\omega_1(q)+O(h^2).
\tag{22}
$$

The scalar proper trace on the nearby target \(f_1=h,\ f_2=\mu h\) is

$$
\frac1h
\sum_{\phi(h,q)=\mu}
\operatorname{Res}_q
\frac{\omega^{\mathrm{ref}}(h,q)}{\phi(h,q)-\mu}\,dq.
\tag{23}
$$

The coefficient of \(h^{-1}\) vanishes. Indeed \(\alpha/(\phi_0-\mu)\) is a global meromorphic differential on \(C\). Its poles can occur only at \(\phi_0=\mu\): the simple poles of \(\alpha\) at \(D\) are canceled by the poles of \(\phi_0\). The sum of its residues is zero.

Differentiating the finite residue sum in (23) now gives the promised evaluation:

$$
\boxed{
\mathfrak T_{\mathrm{ref}}
=
\sum_{q\in\phi_0^{-1}(\mu)}
\operatorname{Res}_q
\left[
\frac{\omega_1}{\phi_0-\mu}
-\frac{\phi_1\omega_0}{(\phi_0-\mu)^2}
\right]dq.
}
\tag{24}
$$

The minus sign follows from differentiating the denominator in (23). Scalar holomorphic proper trace makes (24) independent of the generic direction \(\mu\). Grouped one-variable residues extend it across a non-generic direction when the corresponding group stays in the chosen component.

Every coefficient in (24) is explicit. On an ordinary chart with \(q=Q\), put \(F=\partial_Pf_1\), and evaluate the following expressions on \(C\):

$$
\begin{aligned}
\omega_0&=\frac{G(\mathcal R(Q))}{F},\\
\omega_1&=-\frac{G(\mathcal R(Q))\,\partial_PF}{F^3},\\
\phi_1&=
\frac{(\partial_P^2f_2)F-(\partial_Pf_2)(\partial_PF)}
{2F^3}.
\end{aligned}
\tag{25}
$$

These follow from \(\partial_h=F^{-1}\partial_P\), \(f_2=h\phi\), and (6). They require only derivatives of the specified elliptic multiplier. Under the conditional genus-four conormal model in the adjunction note, \(\phi_0\) has degree six, so a generic (24) has six terms.

Substituting (24) into (21) is the full period and first jet formula. It contains one specified elliptic period, a finite sum of scalar-reference residues, and a finite sum of actual-source jet residues. It contains no unspecified inverse-Jacobian grouping or free trace constant.

## Scope

The expression evaluates the canonical continuous-component trace under (4), with the physical source automorphy retained. It is not merely the additional \(H^1(C,K_C)\) coordinate in an unspecified splitting: the reference is fixed by (6), and its contribution is evaluated by (24). The six-point display assumes simple branching; collision limits require grouped residues.

No numerical value or rank-uniform bound is asserted here. Identification with a separately assigned contribution to the original gauge integral still uses the global physical trace comparison and the classification of the remaining special fiber. Those tasks are separate from the local-to-global period calculation above.
