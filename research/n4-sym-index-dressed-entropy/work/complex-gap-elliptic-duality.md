# Exact complementary-modulus duality of the soft connection

Date: 2026-10-20. A Möbius change of the endpoint-cover coordinate takes the soft connection at \((q,h)\) to the same family at \((q^\vee,-h)\). The marked monodromy tuple rotates cyclically; its character action includes a trace flip, not just an exchange of two entries. Canonical determinant functions obey two exact interchange identities. This supplies an analytic diagnostic and a change of spectral description for the remaining sheet classes, but no further soft-gap exclusion.

The connection and reference paths are those of [the matching note](complex-gap-soft-matching.md) and [the sheet braid note](complex-gap-sheet-braid.md). The new derivation awaits independent review.

## Parameter and coordinate

For

$$
\mathcal Q=\{q:0<|q|<1,\ -\pi<\arg q<\pi\},
$$

put

$$
s=\sqrt q,\qquad
r=\frac{1-s}{1+s},\qquad
q^\vee=r^2,\qquad
v=r\,\frac{u-s}{u+s},
\tag{1}
$$

with the principal square root. Since \(\operatorname{Re}s>0\) and \(|s|<1\), one has

$$
\operatorname{Re}r>0,\qquad 0<|r|<1.
$$

Thus \(q^\vee\in\mathcal Q\) and \(\sqrt{q^\vee}=r\) on the same branch. The parameter transformation is an involution:

$$
(q^\vee)^\vee=q.
\tag{2}
$$

For the elliptic parameter in the right boundary problem,

$$
k=\frac{1-q}{1+q},\qquad m=k^2,
$$

the exact transformation is

$$
k^\vee=\frac{2\sqrt q}{1+q},\qquad
m^\vee=1-m.
\tag{3}
$$

The pole map, retaining labels, is

$$
\begin{array}{c|rrrr}
u&1&-q&q&-1\\
\hline
v&q^\vee&-1&-q^\vee&1.
\end{array}
\tag{4}
$$

The map is regular as a map of spheres. Its pole \(u=-s\) and the image \(v=r\) of the old infinity are ordinary points of the connection.

## One-form identity and constant gauge

Write

$$
F_1(u;q)=\frac1{u-1}-\frac1{u+q},\qquad
F_2(u;q)=\frac1{u-q}-\frac1{u+1}.
$$

The logarithmic derivatives of the corresponding ratios give

$$
\boxed{
F_1(u;q)\,du=F_2(v;q^\vee)\,dv,\qquad
F_2(u;q)\,du=-F_1(v;q^\vee)\,dv.}
\tag{5}
$$

These identities can also be checked by inserting (1); no pole is left over at the Möbius denominator. Thus the \(h\)-gauge system becomes

$$
\frac{d\phi}{dv}
=
\begin{pmatrix}
0&F_2(v;q^\vee)\\
-hF_1(v;q^\vee)&0
\end{pmatrix}\phi.
$$

For \(h\ne0\), use

$$
H_h=\begin{pmatrix}0&1\\-h&0\end{pmatrix},
\qquad
\phi^\vee=H_h\phi.
$$

Then

$$
\boxed{
\frac{d\phi^\vee}{dv}
=
\begin{pmatrix}
0&F_1(v;q^\vee)\\
-hF_2(v;q^\vee)&0
\end{pmatrix}\phi^\vee.}
\tag{6}
$$

The exact family duality is consequently

$$
\boxed{(q,h)\longmapsto(q^\vee,-h).}
\tag{7}
$$

In the symmetric \(g\)-gauge, one may take \(g^\vee=ig\) and the constant matrix
\(\left(\begin{smallmatrix}0&-i\\1&0\end{smallmatrix}\right)\).
The alternative sign of \(g^\vee\) is another constant diagonal gauge.

The two successive coordinate changes give

$$
u\longmapsto-\frac qu,
\qquad
H_{-h}H_h=-h\,\operatorname{diag}(1,-1).
\tag{8}
$$

This is the existing third Klein-four symmetry of the four-pole configuration. Thus the duality is involutive on parameters and characters, although its coordinate action squares to that nontrivial sphere involution. The gauge is constant and invertible for \(h\ne0\), so it introduces no logarithmic twist or change of the local trace \(+2\).

## Based path and tuple

First let \(0<q<1\). The Möbius determinant is \(2rs>0\), so the map preserves the upper half-plane and cyclic orientation on the real projective line. Its pole \(-s\) lies strictly between \(-1\) and \(-q\).

Write the original reference tuple as

$$
(A,B,C,D)=(M_{-1},M_{-q},M_q,M_1),
\qquad DCBA=I.
$$

The new increasing real order \((-1,-q^\vee,q^\vee,1)\) corresponds to the old cyclic order \((B,C,D,A)\). This statement must include the peripheral stems. Use the upper-detour convention of the matching notes. The new reference basepoint

$$
b^\vee=\frac{1+q^\vee}{2}
$$

pulls back to \(u=-1/s<-1\). Transport the old basepoint \(b=(1+q)/2\) along the real projective arc to \(-1/s\), taking an upper detour past \(u=1\) and passing through ordinary infinity. Its image has the corresponding upper detour past \(v=q^\vee\).

These are value-space monodromies with the literal upper stems. Successive path transports act on vectors in reverse traversal order, which accounts for the displayed sphere relation. In this convention a half twist has the matrix action \((A,B)\mapsto(B,BAB^{-1})\). The change of peripheral order is represented by three such moves carrying \(A\) past \(B,C,D\):

$$
(A,B,C,D)
\longmapsto
\bigl(B,C,D,(DCB)A(DCB)^{-1}\bigr)
=(B,C,D,A),
\tag{9}
$$

where \(DCB=A^{-1}\) removes the last conjugation. A change of the common transport path conjugates the entire tuple simultaneously. Equation (9) therefore fixes the marked action up to precisely the simultaneous conjugacy allowed in matching.

This is more than an exchange of unordered pole partitions. The old right interval \([q,1]\) maps to the new central interval \([-q^\vee,q^\vee]\). The old central interval maps to the new left outer interval \([-1,-q^\vee]\). The new right pair is the complementary old outer pair, with its route through infinity included.

The principal parameter map and all these paths extend analytically throughout the simply connected reference domain \(\mathcal Q\). The transported identity (9) therefore holds there as well; a fresh reset of stems would instead append an additional braid.

## Character action

Use

$$
x=\operatorname{tr}(AB),\qquad
y=\operatorname{tr}(BC),\qquad
z=\operatorname{tr}(AC).
$$

The first two traces under (9) are \(y,x\). The third is the crossed trace \(\operatorname{tr}(BD)\). With all four local traces equal to two and \(DCBA=I\), the elementary \(SL_2\) identity gives

$$
\operatorname{tr}(BD)=8-xy-z.
$$

Hence the full marked character transformation is

$$
\boxed{
\mathcal R(x,y,z)
=(y,x,8-xy-z).}
\tag{10}
$$

It preserves the Fricke relation and obeys \(\mathcal R^2=1\), as also follows from (8). Omitting the last trace flip would misidentify the two higher sheet targets.

## Canonical determinant interchange

Let \(f_j\) denote the normalized analytic vectors of the \(h\)-gauge system. Under (6), their transformed normalizations at the four image poles are

$$
\begin{array}{c|c}
\text{old vector after }H_h&\text{new normalized vector}\\
\hline
H_h f_{-q}&-h f^\vee_{-1}\\
H_h f_q&f^\vee_{-q^\vee}\\
H_h f_1&-h f^\vee_{q^\vee}\\
H_h f_{-1}&f^\vee_1.
\end{array}
\tag{11}
$$

Since \(\det H_h=h\), the map of the old right interval directly gives

$$
D_{\rm c}(q^\vee,-h)=-D_{\rm r}(q,h).
\tag{12}
$$

The old central interval gives minus \(D_{\rm c}(q,h)\) as the determinant of the new left analytic pair. That left determinant equals the new right determinant. Indeed, reflection \(u\mapsto-u\) gives, for any nonzero \(h\),

$$
f_{-q}(u)=H_h f_q(-u),\qquad
f_{-1}(u)=-\frac1hH_h f_1(-u),
$$

and therefore

$$
\det[f_{-1},f_{-q}]=\det[f_q,f_1]=D_{\rm r}
$$

on the corresponding left and right interval paths. Consequently

$$
\boxed{
D_{\rm r}(q^\vee,-h)=-D_{\rm c}(q,h),\qquad
D_{\rm c}(q^\vee,-h)=-D_{\rm r}(q,h).}
\tag{13}
$$

The proof starts on real \(q\) with the displayed paths and extends holomorphically to \(\mathcal Q\). Both determinants are entire in \(h\), so (13) also holds at \(h=0\) by continuation, despite the singular normalization of \(H_0\). It agrees there with \(D_{\rm r}=-1\), \(D_{\rm c}=1\).

Together with the exact trace formulas, (13) independently exhibits the first two coordinates in (10). At the positive self-dual parameter \(q=3-2\sqrt2\), it reduces to \(D_{\rm r}(q,-h)=-D_{\rm c}(q,h)\), a particularly simple exact diagnostic.

## Remaining sheet condition

The three physical targets from the [sheet braid](complex-gap-sheet-braid.md) transform as follows:

$$
\begin{array}{c|c|c}
n\bmod3&\text{physical reference character}&\text{dual character}\\
\hline
0&(2,1,3)&(1,2,3)\\
1&(3,1,3)&(1,3,2)\\
2&(3,1,2)&(1,3,3).
\end{array}
\tag{14}
$$

Thus the two remaining classes are exchanged with problems having right-pair trace one and central trace three, distinguished by their crossed trace. Neither is the analytic-right-pair condition used in the coercivity theorem. Local residue exchange does not turn either into an excluded physical target.

More explicitly, the unchanged physical central condition \(y=1\) becomes dual right-pair trace one. For either unresolved class, \(x=3\) becomes dual central trace three. If \(h^\vee=-h\), their dual determinants must satisfy

$$
4\pi^2h^\vee(D_{\rm r}^\vee)^2=1,\qquad
4\pi^2h^\vee(D_{\rm c}^\vee)^2=1,
\tag{15}
$$

with the additional crossed-trace choice \(z^\vee=2\) or \(3\). These are an exact equivalent diagnostic, not a new existence or nonexistence theorem.

The duality concerns the necessary Fuchsian family. It does not assert a transformation law for the mass-normalized potential, the intercept \(B(a)\), the soft-endpoint function \(\mathcal S(a)\), or a physical contour. In particular, its transformed monodromy need not be the moment target on any sheet.
