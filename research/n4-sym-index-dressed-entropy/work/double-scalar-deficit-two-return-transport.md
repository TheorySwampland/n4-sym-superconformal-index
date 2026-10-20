# Deficit-two return transport

Date: 2026-10-20. The one-positive, one-negative marked block at deficit two has residual projector \(P_0=1\). Its selected pure-color return projection is exactly the initial paired Cauchy operator. A common radial translation of its two original roots transfers that entire projection to actual inverse-slot crossing tubes and the four original-root endpoint curtains. The final fixed-slot-contour branch has zero selected return projection. Thus the transported sum inherits the initial operator bound collectively, without a norm for a further auxiliary projector.

This is one specified polar component of the actual deficit-two current. Its nonreturn residue remainder, the zero-positive block, and the two-positive block remain explicit. The source hookup to the original zero-exposed-entry determinant component is given separately in [deficit-two closed return](double-scalar-deficit-two-closed-return.md). Both selected original anchors must be exposed before the remaining core is cleared.

The local coefficients are those of [simultaneous inverse transport](double-scalar-simultaneous-inverse-transport.md), the marked normalization is [marked inner return](double-scalar-marked-inner-return.md), and the initial estimate is [paired return Cauchy current](double-scalar-paired-return-cauchy-current.md).

## Exact polynomial block

The normalized deficit-two polynomial is
\[
\frac12P_2(A-\rho)
=\frac12P_2(A)-\rho A_1+\frac12\rho^2,
\qquad
P_2(A)=2A_1A_2-A_2^2.
\tag{1}
\]
Since \(A_1=C_1-b\), its one-positive block is
\[
-\rho A_1=\rho b-\rho C_1.
\tag{2}
\]
The coefficients are \(+1\) on the initial inner circle and \(-1\) on the outer circle. Equivalently,
\[
\partial_b\partial_\rho\frac{P_2(C-b-\rho)}{2!}=P_0=1.
\tag{3}
\]
There is no remaining auxiliary operator in this marked block. The two auxiliary roles are ordered by their positive and negative patches, so no extra \(1/2\) is inserted.

Fix two distinct original labels \(v,w\), write \(z=v/w\), and take the positive capture \(x=sv\), \(s\in\{t,u\}\). After this capture the exact remaining slot form is
\[
\begin{aligned}
G_s(q;v,w)
={}&R_sQ(z)Q(sz)
Q(q/v)Q(q/(sv))Q(q/w)\\
&\times F(v,sv,q,w;\mathcal X)\,d\mu(q),
\qquad d\mu(q)=\frac{dq}{2\pi i q}.
\end{aligned}
\tag{4}
\]
Here \(F\) is the inherited non-Fourier source after the remaining core has been cleared, with both \(v,w\) still explicit. The three displayed \(q\)-interaction factors have not been absorbed into \(F\). The marked negative-patch contribution to (2) is the difference of the actual \(b\)- and \(C_1\)-periods of (4). Closed-sector side chains are included in these periods when the negative patch is described by sectors.

At the inverse and pure outgoing nodes the residues are
\[
\begin{aligned}
\mathscr I_{sc}
&=-R_sR_cQ(z)Q(sz)Q(cz)Q(sc z)
F(v,sv,w/c,w;\mathcal X),\\
\mathscr O_s
&=R_s^2Q(s^2)Q(z)Q(sz)Q(s^2z)
F(v,sv,s^2v,w;\mathcal X).
\end{aligned}
\tag{5}
\]
They come from \(q=w/c\) and \(q=s^2v\), respectively. The candidate mixed outgoing node \(q=tu\,v\) has zero residue because of \(Q(tu)=0\).

Let \(\Pi_3\) select the pure-color root-return poles \(s^3z=1\) of the meromorphic amplitude, with the raw Fourier phase outside the projection. Define
\[
\mathscr P_s(v,w)
=A_{4,s}\frac{F_{4,s}(v;\mathcal X)}{s^3z-1},
\qquad
A_{4,s}=R_s^3Q(s^2)^2Q(s^3),
\tag{6}
\]
where \(F_{4,s}(v)=F(v,sv,s^2v,s^3v;\mathcal X)\) retains the two original marks. At generic parameters,
\[
\Pi_3\mathscr I_{ss}=\mathscr P_s,
\qquad
\Pi_3\mathscr O_s=-\mathscr P_s,
\qquad
\Pi_3\mathscr I_{so}=0\quad(o\ne s).
\tag{7}
\]
The grouped continuation defines the color-confluent case. No fixed-width separation of the other core divisors is inferred from this algebraic projection.

## Initial real-root operator

For any actual slot contour \(C\), let \(n_C(p)\) be its winding relative to a common cleared reference contour. The reference cancels in
\[
\nu(p)=n_b(p)-n_{C_1}(p).
\tag{8}
\]
On a root-parameter cell avoiding the actual crossing faces, the projected coefficient of the period difference in (2) is
\[
k_s(v,w)=\nu(w/s)-\nu(s^2v).
\tag{9}
\]
The other residues of (4) have zero \(\Pi_3\)-projection at generic parameters; their complete periods and crossing jumps are retained in the nonreturn remainder.

Initially take \(|s|=e^\delta\), \(|v|=|w|=1\), \(b_0=e^{-\delta/2}\), and \(C_1\) outside both negative node levels. Then
\[
\nu(w/s)=0,\qquad \nu(s^2v)=-1,\qquad k_s=1.
\tag{10}
\]
Thus the same return can be represented either by the inner inverse history, or by the negative of the outgoing history after the inner and outer inverse histories cancel. The complete outer pool has zero selected return projection. This keeps the opposite outgoing history in the exact contour identity.

Write \(v=e^{2\pi i x}\), \(w=e^{2\pi i y}\), \(I=[a,b]\), \(d=x-y\), and
\[
r_s=1-\frac{3\log s}{2\pi i},
\qquad
\mathcal K_{r_s}(d)=\frac{1}{e^{2\pi i(d-r_s)}-1}.
\tag{11}
\]
For one unordered pair of original labels, both ordered role assignments give precisely
\[
\boxed{
\begin{aligned}
\mathcal R_2^0[F;\lambda]
=\int_{I^2}e^{-i\lambda(x+y)}
\sum_{s=t,u} A_{4,s}
\bigl[
F_{4,s}(v)\mathcal K_{r_s}(d)
+F_{4,s}(w)\mathcal K_{r_s}(-d)
\bigr]\,dx\,dy .
\end{aligned}
}
\tag{12}
\]
Since \(A_{4,t}=\Xi(t;t,u)/(t-u)\) and \(A_{4,u}=\Xi(u;t,u)/(u-t)\), (12) is exactly the paired color current already estimated in the paired-Cauchy note. All inherited scalar and root normalizations multiply (12) unchanged. The phase \(e^{-i\lambda(x+y)}\) is evaluated at the original real coordinates; it is not substituted at a complex return when constructing (6).

## Fixed-contour crossing tube

Translate both original roots by the same logarithmic radius \(h\):
\[
v_h=e^h e^{2\pi i x},\qquad
w_h=e^h e^{2\pi i y},\qquad 0\le h\le H.
\tag{13}
\]
The positive residue loop moves with its own original parent, \(x_{\rm aux}=s v_h\). Keep the negative slot contours \(b,C_1\) fixed. The actual guarded radius in [radial level reduction](double-scalar-radial-level-projector.md), equation (1), is \(R_1=e^{16\delta}\) at equal scalar moduli. Take \(H=\delta\). Every moved outgoing node has modulus at most \(e^{3\delta}<R_1\); the homotopy fits within the original source tube because \(\delta\ll\rho\). Thus the fixed outer contour already has the required clearance. The root ratio stays fixed throughout (13), so this homotopy crosses no divisor \(s^3v/w=1\).

The inverse slot crosses the initial inner circle at
\[
|w_h/s|=b_0,
\qquad h_*= \log|s|+\log b_0=\delta/2.
\tag{14}
\]
The outgoing node \(s^2v_h\) stays outside \(b\) and inside \(C_1\). Consequently
\[
k_s(h)=
\begin{cases}
1,&h<h_*,\\
0,&h>h_*,
\end{cases}
\qquad dk_s=-\delta(h-h_*)\,dh.
\tag{15}
\]
The swapped role has the same conclusion, with its actual crossing at \(q=v_h/s\). At unequal scalar moduli the crossings have their respective values \(\log|s|+\log b_0\), provided the initial and final separation conditions hold.

For the full form (4), not just its projection, the inverse-pole exit has jump
\[
\Delta\!\int_bG_s=-\mathscr I_{sc}.
\tag{16}
\]
Under the common root motion, \(q=v_h/s\) exits at the same height. Its residue is
\[
\mathscr D_s
=-R_s^2Q(s^2)Q(z)Q(sz)Q(z/s)
F(v,sv,v/s,w;\mathcal X).
\tag{16a}
\]
Therefore the full negative-patch jump at equal scalar moduli is \(-\mathscr D_s-\mathscr I_{st}-\mathscr I_{su}\), with coincident nodes interpreted by their grouped contour limit. The selected return part is \(-\mathscr P_s\), since \(\Pi_3\mathscr D_s=0\). The self-inverse history, mixed inverse history, and return-regular part of the same-color history remain on the full crossing tube. The tube carrying the selected projection is the normal circle around \(q=w_h/s\), over the root chain at (14), with the corresponding swapped tube for the other role. Its normalized residue carries coefficient one from (3).

After (14), the fixed \(b\)-branch contains neither of these two pure-history nodes, while \(C_1\) contains both. Their opposite return residues cancel in the outer branch. The final fixed-contour difference therefore has zero selected return projection. This is a statement about the actual final chamber, not analytic continuation with the initial winding frozen.

## Complete root boundary identity

Let \(\mathcal C_h\) be the oriented two-root square in (13), and let \(\mathcal H\) be its homotopy chain with orientation \(dh\wedge dx\wedge dy\). Use
\[
\partial\mathcal H
=\mathcal C_H-\mathcal C_0+\mathcal E,
\qquad
\mathcal E=-[0,H]\times\partial(I^2),
\tag{17}
\]
where the maps into the complex root coordinates are understood. The original boundary is
\[
\partial(I^2)
=\{x=b\}\times I-\{x=a\}\times I
-I\times\{y=b\}+I\times\{y=a\}.
\tag{18}
\]
Thus \(\mathcal E\) contains all four original endpoint curtains. The positive residue loop is restricted to the same endpoint parent on each curtain.

Let \(\omega_{s,vw}\) be the holomorphic two-form whose initial pullback is the corresponding ordered summand of (12), including the unchanged original Fourier phase. Define
\[
\mathcal E_2
=\sum_{s,\,(v,w),(w,v)}
\int_{\mathcal E} k_s\,\omega_{s,vw},
\qquad
\mathcal B_2
=-\sum_{s,\,(v,w),(w,v)}
\int_{\mathcal H}dk_s\wedge\omega_{s,vw}.
\tag{19}
\]
The first expression uses each role's own winding function. The second is exactly the selected projection of the inverse-slot crossing tube, by (16). With (15), it has the positive sign
\[
\mathcal B_2
=\sum_{s,\,(v,w),(w,v)}
\int_{\mathcal C_{h_*}}\omega_{s,vw}.
\tag{20}
\]
Equation (20) describes the projected tube; the full tube still contains the nonreturn terms specified after (16).

Stokes' identity on each parameter chamber, with the jumps included, gives
\[
\boxed{
\mathcal R_2^0
=\mathcal R_2^H+\mathcal E_2+\mathcal B_2
=\mathcal E_2+\mathcal B_2.
}
\tag{21}
\]
The second equality uses \(k_s(H)=0\). There is no missing root-return residue in (21): the root ratio is constant on the chosen homotopy. If a different root deformation crosses a return divisor, its positively oriented Leray tube is subtracted on the right side of the first equality, in accordance with (17). Transporting a crossing tube farther is likewise a new relative-chain identity with its own boundary and residue terms.

For a nonconstant sector-height prescription, replace (15) by the full pullback
\[
dk_s=(w/s)^*d\nu-(s^2v)^*d\nu
\tag{22}
\]
and its swapped version. Every initial, terminal, angular, and height-transition face is then included in the second integral of (19). The constant-height homotopy above meets only (14). Shared subdivision faces cancel with the same source and physical-label prescription; the four outer curtains in (18) remain. Intersections use the inherited boundary orientations, rather than additional capture coefficients.

The phase in \(\omega\) is the same function of the original marked root coordinates throughout the actual homotopy. Its analytic continuation along (13) is part of transport. It is never replaced by the trace of the four physical slots. Individual complex-path terms need not have the initial real-phase bound; (21) is the collective identity that supplies that bound.

## Finite closure and retained remainder

For the actual zero-exposed-entry source component with both \(v,w\) explicit, (12) and (21) establish
\[
\boxed{
\left|\mathcal E_2[F;\lambda]+\mathcal B_2[F;\lambda]\right|
=|\mathcal R_2^0[F;\lambda]|
\le B_{\rm paired}(F,\lambda).
}
\tag{23}
\]
Here \(B_{\rm paired}\) is the already established paired-Cauchy bound, with the inherited physical source norm. This is a bound on the transported sum, not the sum of the absolute values of its tube and curtain terms. The zero-exposed-entry source construction supplies the source hypotheses; no new postwall auxiliary source is postulated. The original Fourier integration can consequently be applied to the same grouped operator.

For completeness, (4) has other exact slot histories. With \(o\) the other color and \(P_a(q)=q/(q-a)\),
\[
\begin{aligned}
Q(q/v)Q(q/(sv))
={}&1+R_sQ(s^2)\bigl(P_{s^2v}-P_{v/s}\bigr)\\
&+R_oQ(o/s)\bigl(P_{ov}-P_{sv/o}\bigr),\\
Q(q/w)
={}&1+\sum_{c=t,u}R_c\bigl(P_{cw}-P_{w/c}\bigr).
\end{aligned}
\tag{24}
\]
Thus the eight generic nodes are
\[
s^2v,\ v/s,\ ov,\ sv/o,\ tw,\ uw,\ w/t,\ w/u.
\tag{25}
\]
The nodes outside the negative patch remain in their own phase components. Inside that patch, \(v/s\), the mixed inverse history, and the nonreturn portions of the displayed histories remain in the exact remainder. Some approach core divisors near the cubic limit, so they are not assigned a uniform holomorphic bound by (23). Products in (24) can be kept as finite source Cauchy moments using
\[
P_aP_b=\frac{aP_a-bP_b}{a-b},
\tag{26}
\]
with its derivative limit at \(a=b\). This keeps their coefficients without identifying them with the selected return.

Finally, (1) also contains \(P_2(A)/2\) and \(\rho^2/2\). In the latter, two different positive colors at one parent have the fork coefficient \(R_tR_uQ(t/u)\); its two label orders already cancel the factor \(1/2!\). Neither that fork nor captures at distinct positive parents belong to (2). Their subsequent root incidences are not removed by (21). A square from two positive children and an additional free inverse auxiliary requires a third auxiliary and therefore is absent from this one-positive deficit-two block; this does not remove fork-root incidences in the separate two-positive block.

The result is a closed transported representation and bound for one actual polar finite operator with \(P_0=1\). It does not claim a bound for the full deficit-two sector or its nonreturn core walls.
