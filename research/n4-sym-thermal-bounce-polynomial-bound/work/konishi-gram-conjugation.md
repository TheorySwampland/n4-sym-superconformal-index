# Covariant RR Gram conjugation

The scalar RR field-frame conversion gives **zero finite multiplication term at rest for the mixed TT background**. For each specified self-null plane-wave representative it instead gives $-8\mu^2=-4k$ in the RR component, where $\mu^2=k/2$ and $k=f^2/16$. These are contributions of a field-frame change to a specified raw differential operator, not additional physical curvature interactions or a determination of the Konishi mass.

## Covariant frame

Write $q=-p^2>0$ near the first massive shell, $m^2=4/\alpha'$. Boosting the rest image family of [the projected-state calculation](projected-state-shift.md) at invariant rest energy $\sqrt q$ gives the covariant radial extension

\[
G_R(p)=\frac{q^2}{m^4},\qquad s(p)=G_R(p)^{-1/2}=\frac{m^2}{q}.
\tag{1}
\]

This specifies the scalar part of a local frame on the massive physical-state bundle. The momentum-dependent polarization and boost frame must still be differentiated separately. On the shell $s=1$, but its first and second derivatives are nonzero:

\[
\partial^Ps=\frac{2s}{q}p^P,\qquad
\partial^P\partial^Qs=s\left(\frac{2\eta^{PQ}}q+\frac{8p^Pp^Q}{q^2}\right),
\tag{2}
\]

where $\partial^P=\partial/\partial p_P$ and $X^P=i\partial^P$. Coordinate derivatives in the Hessian below instead carry lower indices.

## Raw differential operator

Let $H_{PQMN}=\partial_P\partial_Qh_{MN}$ denote the coordinate-space Hessian of a real quadratic TT metric. The raw center-of-mass and spin-transport terms, with coordinates to the left of momenta, are

\[
U_{\rm CM+spin}
=-h_{MN}(X)p^Mp^N
+i\partial_Ph_{MN}(X)p^N\mathsf J^{PM},
\tag{3}
\]

where $\mathsf J=\mathsf J_L+\mathsf J_R$ acts only on internal polarizations. In momentum space this becomes

\[
U_{\rm CM+spin}=A_{PQ}\partial^P\partial^Q+B_Q\partial^Q,
\qquad
A_{PQ}=\frac12H_{PQMN}p^Mp^N,
\quad B_Q=-H_{PQMN}p^N\mathsf J^{PM}.
\tag{4}
\]

Transversality gives $\partial^PA_{PQ}=0$ and $\partial^QB_Q=0$. It also removes the multiplication term that could otherwise arise when moving momenta past the derivatives in (3). The scalar canonical conversion is the quadratic-form conjugation $sUs$, not a one-sided substitution.

The exact normally ordered result is

\[
\begin{aligned}
sUs={}&s^2A_{PQ}\partial^P\partial^Q
+s^2\left(B_Q+\frac4qA_{PQ}p^P\right)\partial^Q+Z_s,\\
Z_s={}&s^2\left[
\frac2q\eta^{PQ}A_{PQ}
+\frac8{q^2}p^Pp^QA_{PQ}
-\frac2qH_{PQMN}p^Qp^N\mathsf J^{PM}\right].
\end{aligned}
\tag{5}
\]

The two orbital contractions are $\operatorname{tr}_\eta A$ and $A(p,p)$. The intrinsic current-current and tidal oscillator terms contain no center-of-mass derivatives; their scalar conjugation is multiplication by $s^2$, and hence leaves their on-shell value unchanged.

The adjoint is retained in (5). The orbital part is

\[
\partial^P(s^2A_{PQ}\partial^Q)+sA_{PQ}\partial^P\partial^Qs.
\tag{6}
\]

In a compatible polarization pairing with anti-adjoint current matrices, the spin part is $\tfrac12\{s^2B_Q,\partial^Q\}$. Its normal-order multiplication term is precisely $sB_Q\partial^Qs$, the last term in (5). Thus no extra adjoint residue is omitted. The spin multiplication term need not be separately self-adjoint away from rest; its derivative partner is part of the same operator.

## Mixed TT result

Use the representative of [the quadratic combination](konishi-quadratic-combination.md):

\[
h_{MN}=\frac{k}{70}\left[
Q\eta_{MN}+29X^2J_{MN}
-5\bigl(X_M(JX)_N+X_N(JX)_M\bigr)\right],
\quad
J=\operatorname{diag}(0,1,1,1,1,-1,-1,-1,-1,0).
\tag{7}
\]

Put $T=p\cdot Jp$. Its principal symbol is

\[
A=\frac{k}{70}\left[p^2J+29T\eta
-5\bigl(p\otimes Jp+Jp\otimes p\bigr)\right].
\tag{8}
\]

Direct contractions give

\[
\operatorname{tr}_\eta A=4kT,\qquad
A(p,p)=-\frac{2k}{7}qT,
\qquad
H_{PQMN}p^Qp^N\mathsf J^{PM}
=\frac{4k}{5}p_P(Jp)_M\mathsf J^{PM}.
\tag{9}
\]

Consequently the two normally ordered finite terms are

\[
Z_{\rm orbital}=\frac{40k}{7}\frac{s^2T}{q},
\qquad
Z_{\rm spin}=-\frac{8k}{5}\frac{s^2}{q}
p_P(Jp)_M\mathsf J^{PM}.
\tag{10}
\]

At $p^M=(m,0,\ldots,0)$, $Jp=0$ and

\[
A_{ij}=-\frac{km^2}{70}J_{ij},\quad A_{0P}=0,
\qquad
\boxed{Z_{\rm orbital}=Z_{\rm spin}=0.}
\tag{11}
\]

The new first-derivative coefficient from the scalar factor also vanishes there. The zero in (11) follows from the traceless transverse mixed source, including spin transport; it is not an assumption that the full momentum-polarization contribution vanishes.

## Self-null result

For either standard plane wave,

\[
h=-\mu^2X_\perp^2(dx^\pm)^2,
\qquad
U_{\rm CM}=-\mu^2(p^\pm)^2\Delta_{p_\perp}.
\tag{12}
\]

At rest $p^\pm=m/\sqrt2$, and each of the eight transverse second derivatives of $s$ is $2/m^2$. Therefore

\[
\boxed{Z_{{\rm orbital},\pm}=-8\mu^2=-4k,
\qquad Z_{{\rm spin},\pm}=0.}
\tag{13}
\]

The two self-null scalar contributions sum to $-8k$ in the RR component. On a normalized bright packet $(B\pm R)/\sqrt2$, their scalar Gram part consequently has expectation $-4k$. No self-null term is included in the mixed zero (11).

There is a useful geometric check within these representatives. TT implies $\operatorname{tr}_\eta A=-R_{MN}p^Mp^N$, and $A(p,p)=0$ at rest. Hence $Z_{{\rm orbital},{\rm rest}}=-2R_{00}$. The mixed source has $R_{00}=0$, whereas each null source has $R_{00}=4\mu^2$.

## Endpoint qualification

Equations (5)–(13) conjugate the specified raw operator (3). A raw endpoint Gram or polarization factor already included in an operator must not be inserted a second time. In particular, if an operator has already been written as $s^{-1}U_{\rm can}s^{-1}$, conjugating it returns $U_{\rm can}$; one must not add (13) once more as an independent interaction. The separate derivatives of the boosted physical polarization and of its off-shell image representative still belong to the full background calculation. These results fix the scalar Gram contribution and its adjoint ordering; they do not fix the complete covariant mass coefficient.
