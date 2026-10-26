# Earlier admissible outer plateau

Date: 2026-10-27. Batch 54. The new phase profile agrees with \(\psi_{53}\) through \(r=71/100\), joins smoothly to the same constant-height phase on \([71/100,3/4]\), and follows that phase for every \(r\ge3/4\). This is an admissible deformation of the same complete physical center cycle. It preserves the previously established origin, interior-shell, and \(r=0.7\) band estimates, every outer estimate on \(r\ge4/5\), the exact \(r=9/10\) reference point, and the boundary Jacobian bound.

The construction below proves admissibility. The companion [earlier-plateau support proof](one-nome-earlier-plateau-positive-moment-cover-54.md) and its completed [circle certificate](one-nome-earlier-plateau-circle-taylor-54-r0p75-0p8.json) establish the actual support extension over the whole newly flat interval \([3/4,4/5]\). Their largest vertex upper bound is \(-0.14079355370244637<-9/64\), and their largest auxiliary-cell upper bound is \(-0.015793553702446363<-1/64\).

Neither this admissibility construction nor that support certificate estimates the interior of the joining annulus \([71/100,3/4]\). It remains an unresolved support region. No earlier batch file, numerical certificate, or profile history is modified here.

## Definition

Retain the exact base point and height from [the batch-53 fixed-height construction](one-nome-fixed-height-positive-moment-transfer-53.md):

\[
 c_0=c_{47}(9/10),\qquad
 Y_0=\frac{2\operatorname{Im}c_0}{1-|c_0|^2},
 \qquad
 \frac{97}{200}<Y_0<\frac{49}{100}.
 \tag{1}
\]

For \(r\ge71/100\), define

\[
 \psi_{\rm flat}(r)
 =\arcsin\!\left(\frac{Y_0(1-r^2)}{2r}\right).
 \tag{2}
\]

The argument is positive and decreases with \(r\). On this whole interval it is bounded by

\[
 \frac{49}{100}\frac{1-(71/100)^2}{2(71/100)}
 =\frac{242991}{1420000}<\frac15.
 \tag{3}
\]

Thus (2) is a smooth real phase, with \(0<\psi_{\rm flat}<\pi/4\). Its image-circle height is exactly \(Y_0\).

Use the explicit smooth step

\[
 \eta(t)=
 \begin{cases}e^{-1/t},&t>0,\\0,&t\le0,\end{cases}
 \qquad
 \mathfrak s(t)=\frac{\eta(t)}{\eta(t)+\eta(1-t)},
 \qquad
 \chi(r)=\mathfrak s\!\left(25\left(r-\frac{71}{100}\right)\right).
 \tag{4}
\]

The function \(\mathfrak s\) is identically zero for \(t\le0\), identically one for \(t\ge1\), and flat to every order at both endpoints. The established bound \(|\mathfrak s'|\le8\) gives \(|\chi'|\le200\).

Define the new single global profile by

\[
 \boxed{
 \psi_{54}(r)=
 \begin{cases}
 \psi_{53}(r),&0\le r\le71/100,\\
 (1-\chi(r))\psi_{53}(r)+\chi(r)\psi_{\rm flat}(r),
       &71/100<r<3/4,\\
 \psi_{\rm flat}(r),&3/4\le r<1.
 \end{cases}}
 \tag{5}
\]

Because the step is flat, all derivatives match at \(71/100\) and \(3/4\). The earlier profile \(\psi_{53}\) already equals \(\psi_{\rm flat}\) for \(r\ge4/5\), so (5) changes the previous cycle only inside the compact radial annulus \(71/100<r<4/5\).

## Height and exact transport

For any center phase \(\psi\), its common image circle has height

\[
 Y(r,\psi)=\frac{2r\sin\psi}{1-r^2}.
 \tag{6}
\]

The two phases interpolated in (5) lie in \([0,\pi/2)\). The old phase has height below \(49/100\), and (2) has height \(Y_0<49/100\). Since sine is increasing on this phase range, every interpolated phase also satisfies

\[
 0\le Y(r,\psi_{54}(r))<\frac{49}{100}.
 \tag{7}
\]

The original local phase cap is retained as well: \(\psi_{\rm flat}<\pi/4<\psi_0\), while \(\psi_{53}\le\psi_0\). Here \(\psi_0\) is the unchanged physical local phase from the global center construction.

The same argument applies pointwise to the homotopy

\[
 \psi_\lambda=(1-\lambda)\psi_{53}+\lambda\psi_{54},
 \qquad 0\le\lambda\le1.
 \tag{8}
\]

It is smooth, supported in the same compact radial annulus, and keeps the uniform height cap. In particular, the full vector nesting condition remains valid because

\[
 \frac{49}{100}
 <\frac{273}{550}
 <\frac{\sinh(13/340)}{\sin(5\pi/204)}.
 \tag{9}
\]

The chiral physical products remain away from their poles, since their common-circle logarithmic radial span is at most

\[
 2\operatorname{arsinh}(49/100)<\frac{98}{100}<\frac{13}{10}.
 \tag{10}
\]

Consequently the complete nested physical domain used in [the global center transport theorem](one-nome-global-center-transport-45.md) contains (8). The exact homotopy applies to the full factor product and all centered shapes, including both collective first-mode directions and the exact center Jacobian. It creates no boundary cap at \(r=1\), because the profiles coincide for \(r\ge4/5\). The new phase therefore defines the same actual physical integral.

## Jacobian bound

The center Jacobian multiplier is

\[
 J(r)=|1+ir\psi'(r)|.
 \tag{11}
\]

On the joining interval, the old phase is still the batch-45 phase, since \(\psi_{53}=\psi_{47}=\psi_{45}\) there. Use its established bound \(|\psi_{45}'|<32\). From (2)–(3), \(r^{-2}<2\) and \(\cos\psi_{\rm flat}>24/25\), so

\[
 |\psi_{\rm flat}'(r)|
 =\frac{Y_0(1+r^{-2})}{2\cos\psi_{\rm flat}(r)}
 <\frac{49}{64}<1
 \qquad(r\ge71/100).
 \tag{12}
\]

Thus, on \(71/100\le r\le3/4\),

\[
 |\psi_{54}'|
 \le32+200\,|\psi_{\rm flat}-\psi_{53}|
 <32+100\pi,
 \qquad
 J(r)<1+\frac34(32+100\pi)<261.
 \tag{13}
\]

On the plateau \(r\ge3/4\), one has \(r+r^{-1}\le25/12\), giving the simpler estimate

\[
 |r\psi_{\rm flat}'(r)|
 =\frac{Y_0(r+r^{-1})}{2\cos\psi_{\rm flat}(r)}
 <\frac{1225}{2304}<\frac35,
 \qquad
 J(r)<\frac65<2.
 \tag{14}
\]

Below \(71/100\), the established global bound \(J<500\) is unchanged. Equations (13)–(14) therefore give a finite global bound \(J<500\) for the new cycle. In particular, the safe outer-boundary bound \(J_\sharp=2\) remains valid. The profile is exactly the old one throughout \(r\ge4/5\), so its previously proved boundary-annulus estimate, including its chosen boundary width, transfers without changing any boundary constant.

## Certificate scope

The origin interval through \(r=1/20\), the shell around \(r=\sqrt{13}/12\), and the complete band \([0.6999,0.7001]\) lie below \(71/100\); their actual profiles and integrands are identical to those previously certified. Every outer interval with \(r\ge4/5\) is also identical to its batch-53/54 version. In particular, the unchanged \(r=9/10\) base retains the same physical operator, scalar, source, rational rank-one direction, and complete analytic residuals.

For every \(r\ge3/4\), the reference height is the same \(Y_0\), so the fixed-reference support construction applies with only its real centering parameter changing. The completed support certificate on \([3/4,4/5]\) uses this existing physical base and the existing trial vectors. Together with the unchanged outer certificates, it places the new interval on one admissible actual cycle.

The new joining annulus \([71/100,3/4]\) has no support estimate from this construction. Its interior remains part of the unresolved radial gap, together with any earlier uncovered intervals. Smooth admissibility and the Jacobian bounds above do not imply suppression there.
