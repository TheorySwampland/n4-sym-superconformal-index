# Three-axis star

Date: 2026-10-20. The smallest pair of opposite-axis returns sharing one axis is a six-slot star with three original roots and three auxiliaries. Its designated eight-colour packet has zero generic double-return residues but retains a nonzero return–core branching residue. Completing the local positive-auxiliary period adds two fork assignments per inverse colour, making twelve terms. Those forks cancel the entire core residue, including the branching residue, with identical source values and opposite coefficients. The exact algebra below retains all three pair interactions and the original three-root trace. The common-contour interpretation has explicit local guards; a full affine current norm and sector completion remain unproved. The deduction awaits independent review.

The two-axis return coefficient and affine face identity are in [double-scalar-two-axis-return-current.md](double-scalar-two-axis-return-current.md). The present calculation first keeps the outer-axis interaction inside the designated eight-colour packet, then includes the two fork assignments required by a common positive-auxiliary period.

## Marked packet

Use the full rational interaction

$$
Q(Z)=
\frac{(1-Z)(1-Z^{-1})(1-tuZ)(1-tu/Z)}
{(1-tZ)(1-uZ)(1-t/Z)(1-u/Z)},
\tag{1}
$$

and its logarithmic scalar residues

$$
R_s=\operatorname*{Res}_{Z=s}Q(Z)\frac{dZ}{Z},
\qquad s\in\{t,u\}.
\tag{2}
$$

Set

$$
C=\frac{(t-1)(u-1)}{tu-1},
\qquad
f(s)=\frac{tu\,s-1}{s+1}.
\tag{3}
$$

Then

$$
R_t=-C\frac{f(t)}{t-u},
\qquad
R_u=-C\frac{f(u)}{u-t}.
\tag{4}
$$

Choose the three axes

$$
A=\{v,av\},\qquad
B=\{w/b,w\},\qquad
C_{\mathrm{axis}}=\{r,cr\},
\qquad a,b,c\in\{t,u\}.
\tag{5}
$$

The marked original roots are \(v,w,r\); \(av,w/b,cr\) are auxiliary slots. The activity of these three attached edges is

$$
R_a(-R_b)R_c=-R_aR_bR_c.
\tag{6}
$$

Write

$$
z=\frac vw,\qquad h=\frac rw,\qquad U=\frac zh=\frac vr.
\tag{7}
$$

Define the opposite-axis cross kernel

$$
K_{ab}(z)=Q(z)Q(az)Q(bz)Q(abz)
\tag{8}
$$

and the positive–positive cross kernel

$$
L_{ac}(U)=Q(U)Q(aU)Q(U/c)Q(aU/c).
\tag{9}
$$

These are respectively the four \(A\)–\(B\), four \(C_{\mathrm{axis}}\)–\(B\), and four \(A\)–\(C_{\mathrm{axis}}\) pair interactions. The full ordered packet is therefore

$$
\boxed{
W(z,h;t,u)=
-\sum_{a,b,c\in\{t,u\}}
R_aR_bR_c\,
K_{ab}(z)K_{cb}(h)L_{ac}(z/h)\,
F_{abc}.
}
\tag{10}
$$

Here

$$
F_{abc}=
F(v,av,w/b,w,r,cr;\mathcal X)
\tag{11}
$$

is the inherited symmetric physical source, with all its remaining slots and fields \(\mathcal X\) retained. Any sector normalization or Weyl factor remains outside (10). The twelve cross factors, together with the three captured internal edge residues, account for the complete pairwise six-slot interaction.

If \(v=e^{2\pi ix}\), \(w=e^{2\pi iy}\), and \(r=e^{2\pi i\xi}\), the original Fourier factor is

$$
e^{-i\ell(x+y+\xi)}.
\tag{12}
$$

The auxiliary slots do not enter this trace. Every polar projection below acts on the amplitude in (10) while (12) remains at the raw original roots.

## Exact colour grouping

Let \(a,b,c\) be free node variables inside the expression in braces, with \(Q\) and \(f\) still using the physical parameters \(t,u\). Then (4) gives the exact identity

$$
\boxed{
W=
C^3[t,u]_a[t,u]_b[t,u]_c
\left\{
f(a)f(b)f(c)
K_{ab}(z)K_{cb}(h)L_{ac}(z/h)F_{abc}
\right\}.
}
\tag{13}
$$

In particular, confluence must be taken after this grouping. Away from its spatial divisors, the exact equal-colour amplitude is

$$
W(z,h;p,p)=
\left(\frac{p-1}{p+1}\right)^3
\left.
\partial_a\partial_b\partial_c
\left\{
f(a)f(b)f(c)
K_{ab}(z)K_{cb}(h)L_{ac}(z/h)F_{abc}
\right\}
\right|_{\substack{a=b=c=p\\t=u=p}}.
\tag{14}
$$

This is a finite three-jet expression in the unchanged source. It is not obtained by substituting \(t=u\) separately into the eight singular activities.

The pair factors used in (10) are

$$
K_{tt}(z)=
\frac{(z-u)(z-tu)(tz-1)^2(t^2uz-1)(t^3uz-1)}
{(z-t)(tz-u)(t^2z-u)(t^3z-1)(uz-1)(tuz-1)}
\tag{15}
$$

and

$$
K_{tu}(z)=K_{ut}(z)=
\frac{(z-1)(z-tu)(tuz-1)(t^2u^2z-1)}
{(uz-t)(tz-u)(t^2z-1)(u^2z-1)}.
\tag{16}
$$

The exact outer-axis factors are

$$
L_{tt}(U)=
-\frac{(tu-U)(t^2u-U)(U-1)^2(Utu-1)(Ut^2u-1)}
{(t^2-U)(u-U)(Ut-u)(Ut^2-1)(t-Uu)(Uu-1)}
\tag{17}
$$

and

$$
L_{tu}(U)=
-\frac{(u-U)(tu^2-U)(Ut-1)(Ut^2u-1)}
{(t-U)(Ut-u^2)(Ut^2-u)(Uu-1)}.
\tag{18}
$$

The remaining formulae follow by interchanging \(t,u\). Notice that \(L_{ut}(U)\) is obtained by that colour interchange; it also equals \(L_{tu}(U^{-1})\), as required by exchange of the two outer axes.

## Double-return cancellation

On the positive return chart, the first opposite-axis pair has a return pole only when \(a=b=s\), at

$$
s^3z=1.
\tag{19}
$$

The second has a return pole only when \(c=b=s\), at

$$
s^3h=1.
\tag{20}
$$

Mixed adjacent colours kill the candidate return through the wheel zero in (16). Consequently, a term containing both return denominators must have \(a=b=c=s\).

At their simultaneous contact, \(z=h=s^{-3}\) and \(U=1\): the two positive axes coincide. For generic \(t\ne u\), (17) supplies a double zero there. To see its exact effect without taking a residue, put

$$
X=t^3z-1,\qquad Y=t^3h-1.
\tag{21}
$$

Then

$$
U-1=\frac{X-Y}{1+Y}
\tag{22}
$$

and

$$
\boxed{
\frac{(U-1)^2}{XY}
=\frac{1}{(1+Y)^2}
\left(\frac XY+\frac YX-2\right).
}
\tag{23}
$$

Thus the \(ttt\) term has an exact decomposition into terms containing at most one of its two return denominators. The same is true of \(uuu\). The other six colour terms are classified as follows.

| Colour condition | Return divisor | Outer-axis divisor near \(U=1\) |
| --- | --- | --- |
| \(a=b=c\) | Both before (23), at most one after (23) | Present |
| \(a=b\ne c\) | \(z\)-return only | Absent in \(L_{ac}\) |
| \(c=b\ne a\) | \(h\)-return only | Absent in \(L_{ac}\) |
| \(a=c\ne b\) | None | Present |

In particular, every generic iterated double-return residue vanishes, including the mixed pair \(z=t^{-3},h=u^{-3}\), where no single term carries both divisors.

The coefficient of (23) is not uniformly holomorphic near the shared endpoint. Equation (17) retains

$$
\frac{1}{(tU-u)(t-uU)},
\qquad
U=\frac ut,\ \frac tu,
\tag{24}
$$

and these two outer-axis poles approach \(U=1\) at colour confluence. The two colour terms with \(a=c\ne b\), despite having no return poles, carry these divisors and must remain in the same packet.

This also explains why the generic overlap zero cannot simply be extended to \(t=u\). In the equal-colour kernel, each scalar pole of \(Q\) doubles; in (17), the two factors in (24) then cancel the displayed double zero. Formula (14), with its derivatives of the complete expression, is the appropriate confluent object.

## First return with the full remaining row

The logarithmic residue of the first pure \(t\)-return is the four-axis coefficient

$$
A_{4,t}=R_t^3Q(t^2)^2Q(t^3).
\tag{25}
$$

At \(z=t^{-3}\), the merged \(A\)–\(B\) slots are \(v\{1,t,t^2,t^3\}\), while \(C_{\mathrm{axis}}\) remains \(\{r,cr\}\). Its full interaction with the merged row is

$$
M_{4t,2c}(U)=
\prod_{i=0}^{3}\prod_{j=0}^{1}Q(t^iU/c^j),
\qquad U=\frac vr.
\tag{26}
$$

Consequently

$$
\begin{aligned}
\operatorname*{Res}_{z=t^{-3}}W\,\frac{dz}{z}
=A_{4,t}\bigl[
&R_tM_{4t,2t}(U)
F(v,tv,t^2v,t^3v,r,tr;\mathcal X)\\
{}+&R_uM_{4t,2u}(U)
F(v,tv,t^2v,t^3v,r,ur;\mathcal X)
\bigr].
\end{aligned}
\tag{27}
$$

The logarithmic residue here is taken at fixed \(h\), after which \(U=t^{-3}/h\). The two remaining row factors telescope to

$$
M_{4t,2t}(U)=
\frac{(tu-U)(t^2u-U)(U-1)(Ut^2-1)(Ut^3u-1)(Ut^4u-1)}
{(t^2-U)(Ut^2-u)(Ut^3-u)(Ut^4-1)(t-Uu)(Uu-1)}
\tag{28}
$$

and

$$
M_{4t,2u}(U)=
-\frac{(u-U)(tu^2-U)(Ut^3-1)(Ut^4u-1)}
{(t-U)(Ut^3-u^2)(Ut^4-u)(Uu-1)}.
\tag{29}
$$

The same-colour row has a simple overlap zero at \(U=1\), as expected after taking one return residue. It also retains the pole \(U=t/u\). The mixed row has no pole on that locus for generic parameters.

## Surviving branching residue

Take the first return and then the remaining outer-axis pole:

$$
z=t^{-3},\qquad U=t/u.
\tag{30}
$$

The six physical slots become

$$
v\{1,t,t^2,t^3,u/t,u\}.
\tag{31}
$$

The original-root marks are on \(v,t^3v,(u/t)v\). Multiplication of the whole alphabet by \(t\) identifies the box pattern with the connected skew diagram \((5,2)/(1)\): one four-box row and a shifted two-box row. It is not a six-slot pure axis.

Define the scalar iterated coefficient in the logarithmic coordinates \((z,U)\) by

$$
\mathcal B(t,u)=
A_{4,t}R_t
\operatorname*{Res}_{U=t/u}
M_{4t,2t}(U)\frac{dU}{U}.
\tag{32}
$$

Direct substitution into (28) gives

$$
\boxed{
\mathcal B(t,u)=
-\frac{
(t-1)^5(u-1)^5(u+1)(tu^2-1)(t^2u-1)^2
(t^3u-1)(t^4u-1)(t^4+t^3+t^2+t+1)}
{
(t+1)(t-u)(t^2-u)^2(t^2+u)(t^3-u^2)
(t^5-u)(tu-1)^5
}.
}
\tag{33}
$$

This is generically nonzero. Only the \(ttt\) term has both divisors in (30), so the other seven colour terms cannot cancel this generic local iterated residue. Its source is exactly

$$
\mathcal B(t,u)
F(v,tv,t^2v,t^3v,(u/t)v,uv;\mathcal X).
\tag{34}
$$

The coordinate orientation matters:

$$
d\log z\wedge d\log h
=-d\log z\wedge d\log U.
\tag{35}
$$

Thus (33) uses the \((z,U)\) orientation; the ordered two-form coefficient in \((z,h)\) carries the opposite sign. No orientation is supplied by the unordered box picture alone.

The colour-flipped branch has coefficient \(\mathcal B(u,t)\). Exchanging the two outer axes gives the corresponding branch based on the \(h\)-return. All these branches belong to the same eight-colour source packet.

## Branch confluence

The coefficient (33) has one colour pole. Let \(T=tu\), and, after cancelling its explicit difference factor, define the common-node function

$$
\Psi(s;t,u)=
\left(s-\frac Ts\right)
\mathcal B\!\left(s,\frac Ts\right).
\tag{36}
$$

Then

$$
\mathcal B(t,u)=\frac{\Psi(t;t,u)}{t-u},
\qquad
\mathcal B(u,t)=\frac{\Psi(u;t,u)}{u-t}.
\tag{37}
$$

On a chart with clearance from the other denominators in (33), \(\Psi\) is holomorphic near the scalar diagonal. The corresponding local colour-paired branch projection can be written

$$
\boxed{
[t,u]_s
\left\{
\frac{
\Psi(s;t,u)
F(v,sv,s^2v,s^3v,(T/s^2)v,(T/s)v;\mathcal X)}
{(s^3z-1)(TU/s^2-1)}
\right\}.
}
\tag{38}
$$

Equation (38) records the two moving divisors and their exact generic iterated residues. It is one component of a local meromorphic decomposition; it does not replace the full packet by this branch alone.

At \(t=u=p\), its derivative contains a return-wall derivative and an outer-axis-wall derivative, together with source and coefficient derivatives. The generic double-return zero therefore does not remove the need for an intersecting-current calculation. In particular, (38) has a return divisor \(p^3z=1\) meeting the outer-axis divisor \(U=1\), rather than two copies of the isolated two-axis return.

The source in (38) retains all six physical slots, even when two pairs of slots coincide at confluence. The marked original roots remain on \(v,s^3v,(T/s^2)v\), and the phase (12) remains at the unprojected raw roots until an actual residue operation evaluates it.

## Leaf exchange before an estimate

Put \(b=T/s\), \(q=b/s=T/s^2\), \(X=s^3z-1\), and \(Y=s^3h-1\). The branch in (38) and its exchange of the two original outer roots have the same amplitude sign:

$$
\mathcal B(s,b)
\left[
\frac{F_L(v;s,b)}{X(qU-1)}
+
\frac{F_R(r;s,b)}{Y(q/U-1)}
\right],
\tag{39}
$$

where

$$
\begin{aligned}
F_L(v;s,b)&=F(v,sv,s^2v,s^3v,qv,bv;\mathcal X),\\
F_R(r;s,b)&=F(r,sr,s^2r,s^3r,qr,br;\mathcal X).
\end{aligned}
\tag{40}
$$

The logarithmic \(U\)-residue of the second core denominator changes sign under \(U\mapsto U^{-1}\); that orientation reversal does not put a minus sign in the amplitude (39). The four branches consisting of two colours and two outer-root choices are the divided difference of the bracket in (39), multiplied by \(\Psi(s;t,u)\).

At \(q=1\), the identity \(U=(1+X)/(1+Y)\) gives

$$
\frac{1}{X(U-1)}
+
\frac{1}{Y(U^{-1}-1)}
=-\frac{1+X+Y}{XY}.
\tag{41}
$$

For the inherited source, the exact identity is

$$
\frac{F_L}{X(U-1)}
+
\frac{F_R}{Y(U^{-1}-1)}
=
-\frac{(1+X+Y)F_R}{XY}
+
\frac{F_L-F_R}{X(U-1)}.
\tag{42}
$$

The last source quotient is holomorphic at \(U=1\): there \(v=r\) and the two six-slot source evaluations coincide. The homogeneous part of (41) is the affine resolvent identity \(-1/(XY)\).

At finite \(q\), the two same-colour core divisors are distinct, \(U=q^{-1}\) and \(U=q\). On the common divisor \(U=t/u\), the left \(t\)-branch instead meets the right \(u\)-branch, whose return is \(h=u^{-3}\), or \(z=t/u^4\). That differs from the left return \(z=t^{-3}\). Moreover, \(\mathcal B(t,u)\) and \(\mathcal B(u,t)\) are not equal coefficients. One cannot differentiate (41) as though it held for nearby \(q\). For example,

$$
\left.
\partial_q
\left[
\frac{1}{X(qU-1)}
+
\frac{1}{Y(q/U-1)}
\right]\right|_{q=1}
=
-\frac{U}{(U-1)^2}\left(\frac1X+\frac1Y\right).
\tag{43}
$$

The remaining core jet in (43) motivates keeping the complete auxiliary assignment, not merely the four branch projections.

## Full core residue of the designated packet

For \(U_0=t/u\), let

$$
E_t=\operatorname*{Res}_{U=U_0}L_{tt}(U)\frac{dU}{U},
\qquad
E_u=\operatorname*{Res}_{U=U_0}L_{uu}(U)\frac{dU}{U}.
\tag{44}
$$

Only the terms with \(a=c\) contribute. The full core residue of (10), including both choices of the inverse colour, is

$$
\boxed{
\operatorname*{Res}_{U=t/u}W\frac{dU}{U}
=
-\sum_{s=t,u}R_s^2E_s
\sum_{b=t,u}R_b
K_{sb}(z)K_{sb}\!\left(\frac utz\right)
F\!\left(v,sv,w/b,w,\frac utv,\frac{su}{t}v;\mathcal X\right).
}
\tag{45}
$$

It does not vanish within these eight terms. For \(\epsilon=t-u\to0\) with \(t,u\to p\), the two coefficients have the same leading limit:

$$
\lim\epsilon R_t^2E_t
=\lim\epsilon R_u^2E_u
=A_0(p),
\qquad
A_0(p)=\frac{(p^3-1)^4}{2p^3(p+1)^4}.
\tag{46}
$$

With \(C_p=(p-1)/(p+1)\) and \(f_p(b)=(p^2b-1)/(b+1)\), define

$$
G_0(z)=
-C_p\left.
\partial_b\left[
f_p(b)K_{pb}(z)^2
F(v,pv,w/b,w,v,pv;\mathcal X)
\right]\right|_{\substack{b=p\\t=u=p}}.
\tag{47}
$$

Then, away from the other divisors,

$$
\operatorname*{Res}_{U=t/u}W\frac{dU}{U}
=-\frac{2A_0(p)G_0(z)}{\epsilon}+O(1).
\tag{48}
$$

This coefficient is generically nonzero. For example, with constant source, \(G_0(z)\to-(p-1)(p^2+1)/(p+1)^3\) as \(z\to\infty\). The two core poles at \(U=t/u\) and \(U=u/t\) therefore merge into a genuine double core divisor in the designated eight-term confluence. Its highest coefficient is

$$
-\frac{4A_0(p)}pG_0(z)
=
\frac{2(p-1)(p^3-1)^4}{p^4(p+1)^5}
\left.
\partial_b\left[
f_p(b)K_{pb}(z)^2
F(v,pv,w/b,w,v,pv;\mathcal X)
\right]\right|_{b=p}.
\tag{49}
$$

The nonzero result in (49) is a property of the designated attachment history. It does not imply a pole in a completed auxiliary period.

## Twelve-term attachment completion

Suppose the two positive auxiliaries share a contour enclosing the four original-root nodes

$$
tv,\ uv,\ tr,\ ur,
\tag{50}
$$

and excluding every other pole image, including positive auxiliary-to-auxiliary images. Take the contour away from the moving poles first; subsequent identities are meromorphic continuations with the inherited prescription. The symmetric two-auxiliary integral has factor \(1/2!\). Its six unordered selections of distinct nodes are the four cross assignments already in (10), together with

$$
\{tv,uv\},\qquad \{tr,ur\}.
\tag{51}
$$

Selections in which both auxiliaries occupy the same generic simple root node vanish because their mutual \(Q\) factor has a double zero. The two added selections are the fork at \(v\) and the fork at \(r\). There is no extra factor of two: the unordered description has already used \(1/2!\).

Let

$$
P_{\mathrm{fork}}=R_tR_uQ(t/u)
=-\frac{(t-1)^2(u-1)^2(tu^2-1)(t^2u-1)}
{(t-u^2)(t^2-u)(tu-1)^2},
\tag{52}
$$

and define

$$
\begin{aligned}
O_v(U)&=Q(U)Q(tU)Q(uU),\\
O_r(U)&=Q(U)Q(U/t)Q(U/u),\\
I_{v,b}(z,U)&=
\prod_{\alpha\in\{1,t,u,U^{-1}\}}Q(\alpha z)Q(\alpha bz),\\
I_{r,b}(z,U)&=
\prod_{\alpha\in\{1,U^{-1},tU^{-1},uU^{-1}\}}
Q(\alpha z)Q(\alpha bz).
\end{aligned}
\tag{53}
$$

The complete local twelve-term amplitude is

$$
\boxed{
\begin{aligned}
W_{12}=W-P_{\mathrm{fork}}\sum_{b=t,u}R_b\bigl[
&O_v(U)I_{v,b}(z,U)
F(v,tv,uv,r,w/b,w;\mathcal X)\\
{}+&O_r(U)I_{r,b}(z,U)
F(v,r,tr,ur,w/b,w;\mathcal X)
\bigr].
\end{aligned}
}
\tag{54}
$$

Every term has the same three marked original roots \(v,w,r\) and the same raw phase (12).

The exact core identities are particularly short:

$$
\boxed{
E_t=-R_uQ(t/u)^2Q(t^2/u),
\qquad
E_u=R_tQ(t/u)^2Q(t/u^2).
}
\tag{55}
$$

At \(U=t/u\), the pole \(tr=uv\) can be interpreted using either original anchor. The cross \(tt\) assignment selects \(\{tv,tr\}\); the fork at \(v\) selects \(\{tv,uv\}\). Their physical slots, source values, and interactions with the inverse axis agree exactly at the core divisor. The fork has

$$
\operatorname*{Res}_{U=t/u}O_v(U)\frac{dU}{U}
=R_tQ(t/u)Q(t^2/u),
\tag{56}
$$

so its positive-axis coefficient is

$$
R_t^2R_uQ(t/u)^2Q(t^2/u)=-R_t^2E_t.
\tag{57}
$$

The same common factor \(-R_b\) multiplies both histories, hence their residues cancel for each inverse colour separately.

Likewise, the cross \(uu\) selection \(\{uv,ur\}\) coincides with the fork at \(r\), \(\{tr,ur\}\). Its outer coefficient obeys

$$
\operatorname*{Res}_{U=t/u}O_r(U)\frac{dU}{U}
=-R_uQ(t/u)Q(t/u^2),
\tag{58}
$$

and the fork coefficient is

$$
-R_tR_u^2Q(t/u)^2Q(t/u^2)=-R_u^2E_u.
\tag{59}
$$

Again the sources and the full inverse-axis interaction coincide. Combining (55)–(59) proves the meromorphic identity

$$
\boxed{
\operatorname*{Res}_{U=t/u}W_{12}\frac{dU}{U}=0.
}
\tag{60}
$$

The residue at \(U=u/t\) vanishes by exchange of the outer axes. Since those divisors are generically simple before confluence, they are removable in the twelve-term amplitude. The cancellation holds as a meromorphic identity in the remaining root ratio \(z\), so it also cancels the branch residue (33) when the return is subsequently taken.

On the guarded common-contour representation, colour confluence is taken in the auxiliary period itself. It therefore cannot recreate the removed core divisor by separately differentiating the branch term (38). More strongly, before the positive residues the integrand contains the original-root factor \(Q(U)\). The remainder of that contour integral is holomorphic at \(U=1\), away from other return divisors. Thus the completed local period restores a double original-root zero there, also at colour confluence. At a return intersection this statement is read meromorphically, retaining its return denominators; it is not a uniform bound obtained by dropping those divisors.

The common-contour guards are part of this conclusion. Equation (60) is exact rational cancellation with the full source. Identifying (54) with a particular complete sector current additionally requires its contour, coefficient and boundary-incidence assignments to supply precisely this local period.

## Scope of the reduction

The exact algebra establishes the following facts about the shared-axis packet.

* Its full eight-colour sum is the three-node divided difference (13), including all twelve cross interactions and the unchanged source.
* Its pure double-return principal coefficient vanishes, with the exact single-return decomposition (23).
* The designated eight terms contain a nonzero return–core branch, with the skew six-slot source (31) and coefficient (33); its colour pair has the single divided-difference form (38).
* Completing the two positive auxiliaries over the four root nodes adds two fork assignments per inverse colour. In that twelve-term local period, the entire core residue and its return–core branch cancel exactly with the unchanged source, as shown in (55)–(60).

These facts distinguish a colour-complete designated history from the auxiliary assignment needed to remove its apparent core pole. They do not provide a uniform norm after integrating every affine boundary face, establish that an arbitrary sector is exhausted by this local period, or justify reconstruction of the original real affine trace. Those questions require the shared-endpoint geometry, its full boundary incidence and the actual sector normalization.
