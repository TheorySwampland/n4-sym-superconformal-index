# RR scalar equation frame

The canonical RR image frame admits an explicit all-momentum derivative reduction. In the timelike patch $q=-p^2>0$, the scalar compression of the raw background operator has first-derivative coefficient $-2Ap/q$. The equation similarity $F=(m/\sqrt q)\varphi$ removes this coefficient exactly. Its differential part then agrees with the minimal scalar kinetic perturbation in the same TT coordinates, while its multiplication part changes by

\[
\boxed{\Delta Z=\frac{\operatorname{tr}_\eta A}{q}
+\frac{A(p,p)}{q^2}.}
\tag{1}
\]

For either self-null background, this change is $-4\mu^2$ at rest. The canonical local RR frame contribution $62\mu^2/9$ in [the self-null calculation](rr-self-null-frame.md) consequently becomes $26\mu^2/9$ in this equation frame. These are two representations of the same differential equation. Neither number alone is a physical mass correction.

## Fixed-dual overlap at arbitrary momentum

Let $u(p)$ be the canonical RR image ket and $v(p)$ its canonical preimage dual, with $v(p)u(p)=1$. The construction uses the analytic rest family and rotationless boost of [the projected-state calculation](projected-state-shift.md), including the physical AdS/sphere reflection. Define

\[
a^P(p)=v(p)\partial^Pu(p),\qquad
b^{PM}(p)=v(p)\mathsf J^{PM}_{\rm tot}u(p),
\qquad \partial^P=\frac{\partial}{\partial p_P}.
\tag{2}
\]

At rest, the inverse-picture dual selects the $B\otimes B$ component of the ket. The raw closed polarization contributes one power of the invariant rest energy $\sqrt q$, and the two image factors contribute one power each. The canonical factor $m^2/q$ leaves that ket component homogeneous of degree one in $\sqrt q$. The canonical preimage dual is homogeneous of degree minus one. Thus the radial fixed-dual overlap is

\[
a_{\rm radial}=d\log\sqrt q=\frac{dq}{2q}.
\tag{3}
\]

There is no tangent contribution to (3). Every first Lorentz-current overlap vanishes at rest: spatial generators are traceless on each chiral physical representation, while a boost has zero vector diagonal and zero spinor trace. Lorentz covariance transports this statement to the boosted section. The physical reflection changes along a conjugacy orbit. Its additional overlap is proportional to

\[
\operatorname{Tr}\bigl(\rho(R)^{-1}d\rho(R)\bigr)
=d\log\det\rho(R)=0.
\tag{4}
\]

The argument includes both chiral factors and the canonical preimage; it is not based on a raw Ramond norm. Equations (3)–(4) give

\[
\boxed{a^P=-\frac{p^P}{q},\qquad b^{PM}=0.}
\tag{5}
\]

The normalized NSNS scalar sections instead have zero radial degree and satisfy $a^P=0$, $b^{PM}=0$. Their first-derivative frame contribution vanishes without a radial change.

## Compressed differential operator

Write the prescribed raw operator as

\[
\mathsf U=A_{PQ}\partial^P\partial^Q+B_Q\partial^Q+W,
\qquad B_Q=-H_{PQMN}p^N\mathsf J^{PM}_{\rm tot}.
\tag{6}
\]

Its scalar compression on $u(p)F(p)$ is

\[
v\mathsf U(uF)
=A_{PQ}\partial^P\partial^QF
+\bigl(2A_{PQ}a^P+vB_Qu\bigr)\partial^QF+ZF,
\tag{7}
\]

where $Z=v(A\partial\partial u+B\partial u+Wu)$ retains all multiplication terms. The coefficient of the principal symbol is one because the full canonical ket/preimage pairing is normalized; a scalar Gram factor must not be inserted again outside this pairing. By (5),

\[
\boxed{\mathcal U_R=A_{PQ}\partial^P\partial^Q
-\frac{2}{q}(Ap)_Q\partial^Q+Z.}
\tag{8}
\]

This identity determines the two derivative orders globally on the timelike patch. It does not determine the whole function $Z(p)$ from its rest value. In particular, the anisotropic second boost overlap calculated in [rr-directional-frame.md](rr-directional-frame.md) is extra information not contained in the first overlap (5).

## Equation similarity

Put $t(q)=m/\sqrt q$ and $F=t\varphi$. The transformed equation is $t^{-1}\mathcal U_Rt\varphi=0$. Its new first-derivative coefficient is

\[
-\frac{2Ap}{q}+2A\partial\log t=0,
\qquad \partial^P\log t=\frac{p^P}{q}.
\tag{9}
\]

The Hessian and the original derivative term give

\[
t^{-1}\partial^P\partial^Qt
=\frac{\eta^{PQ}}q+\frac{3p^Pp^Q}{q^2},
\qquad
-\frac{2}{q}(Ap)_Q\partial^Q\log t
=-\frac{2A(p,p)}{q^2}.
\tag{10}
\]

Together these prove

\[
\boxed{t^{-1}\mathcal U_Rt
=A_{PQ}\partial^P\partial^Q+Z
+\frac{\operatorname{tr}_\eta A}{q}
+\frac{A(p,p)}{q^2}.}
\tag{11}
\]

For the mixed TT metric, $\operatorname{tr}_\eta A=4kT$ and $A(p,p)=-2kqT/7$, with $T=p\cdot Jp$. Hence the shift in (11) is $26kT/(7q)$, which vanishes at rest. For a self-null plane wave, $A^{ij}=-\mu^2m^2\delta^{ij}/2$ for $i,j=1,\ldots,8$ at rest and $A^{0P}=0$. Thus $\operatorname{tr}_\eta A=-4\mu^2m^2$, $A(p,p)=0$, and (1) gives $-4\mu^2$.

The scalar factor here is $q^{-1/2}$, whereas the prior raw-to-canonical Gram factor was $q^{-1}$. They serve different operations. Equation (11) is a similarity of an already compressed equation, not another quadratic-form conjugation of the raw background insertion.

## Scalar kinetic comparison

For a minimally coupled scalar in a trace-free, divergence-free metric perturbation $h_{MN}$, the linearized mass-shell operator in flat measure is

\[
K_{\rm scalar}=p^2+M^2-h_{MN}(X)p^Mp^N,
\qquad X^P=i\partial^P.
\tag{12}
\]

There is no determinant-density term at this order because $h^M{}_M=0$, and no first-derivative divergence term because $\partial^Mh_{MN}=0$. With $h_{MN}=H_{PQMN}X^PX^Q/2$, its background perturbation is precisely $A_{PQ}\partial^P\partial^Q$ in the established TT normal ordering. Therefore (11) matches both derivative orders of this scalar reference operator.

This comparison is a global derivative identity on the timelike momentum patch, improving on the previous single-point comparison. It leaves a momentum-dependent multiplication function and the component outside the scalar packet. Showing that the complete fluctuation equation is a local covariant scalar equation requires those pieces as well. In particular, a nonzero rest multiplication term cannot be labelled a mass before this identification.

## Action pairing and mixed component

The similarity changes the equation variable but is not unitary in the canonical action pairing. Starting with canonical scalar pairing one, the new action metric is

\[
G_{\rm eq}=t^\dagger t=\frac{m^2}{q}.
\tag{13}
\]

The transformation is analytic and invertible near $q=m^2>0$, but it is a momentum function, hence generally nonlocal in spacetime. Equality of the derivative expression in (12) is therefore insufficient by itself to identify the local spacetime field appearing in a covariant scalar action.

For the complete $(44,84,R)$ packet, apply $T=\operatorname{diag}(1,1,x^{-1})$, $x=\sqrt q/m$. The earlier canonical cubic entries were $C_{44,R}=a/x$ and $C_{84,R}=bx$, with $a=\sqrt{22}\zeta_B$, $b=\sqrt{42}\zeta_B$. Under $C\mapsto T^{-1}CT$, they become

\[
C_{44,R}^{\rm eq}=a/x^2,\quad C_{R,44}^{\rm eq}=a,
\qquad C_{84,R}^{\rm eq}=b,\quad C_{R,84}^{\rm eq}=bx^2.
\tag{14}
\]

Their apparent asymmetry is exactly compensated by $G_{\rm eq}=\operatorname{diag}(1,1,x^{-2})$; the quadratic action remains paired consistently. This supplies an explicit dictionary for using (11) together with the first-order mixing, rather than changing only the background constant and retaining an incompatible off-shell cubic.

## NSNS component and full frame subtotal

The same self-null CM/spin calculation on the NSNS scalar sections is shorter. Their radial ket derivative vanishes in the established rest-energy continuation. Their shell and fixed-energy boost Hessians therefore agree and equal the isotropic constants $g_{44}=4/9$, $g_{84}=2/3$ already derived in [momentum-polarization-frame.md](momentum-polarization-frame.md). A rotation followed by one boost leaves a temporal tensor index, so its overlap with the transverse rest dual is zero. The physical reflection's mixed second jets again have zero contraction with the diagonal principal symbol.

For either null background the principal and spin terms are $-4g_R\mu^2$ and $+8g_R\mu^2$, respectively. Thus the local frame contributions, excluding the intrinsic oscillator interaction, are

\[
\delta U_{44,\rm frame}^{\rm null}=\frac{16}{9}\mu^2,
\qquad
\delta U_{84,\rm frame}^{\rm null}=\frac83\mu^2.
\tag{15}
\]

Summing the two null backgrounds with $\mu^2=k/2$ and the mixed frame contribution gives the following diagonal local **frame** matrix at rest:

\[
\boxed{\delta U_{\rm frame}^{\rm full,can}
=k\operatorname{diag}\left(\frac{16}{9},\frac83,\frac{886}{135}\right)_{44,84,R}.}
\tag{16}
\]

In the equation frame (11), the corresponding matrix is

\[
\boxed{\delta U_{\rm frame}^{\rm full,eq}
=k\operatorname{diag}\left(\frac{16}{9},\frac83,\frac{346}{135}\right)_{44,84,R}.}
\tag{17}
\]

The difference is $-4k$ on the RR component, exactly the sum of the two shifts (1). The NSNS background and Lorentz currents preserve the distinct worldsheet oscillator sectors, so this frame matrix has no $44$–$84$ or NSNS–RR off-diagonal entry. Equations (16)–(17) do not include the intrinsic current/quadrupole insertion, the first-order RR state correction, or the modified four-point component. They must not be substituted for the completed quadratic fluctuation operator.

## Next calculation

The remaining kinetic matching is now a definite multiplication-and-projection problem: compute $Z(p)$ and the off-packet image for the complete background in the same equation frame, combine the consistently transformed RR interactions, and identify the resulting local scalar action. The self-null and mixed local numbers are available; they do not determine these all-momentum quantities. No mass coefficient, external spectrum value, or thermal remainder has been used as an input.
