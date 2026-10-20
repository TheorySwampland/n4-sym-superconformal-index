# Two-inverse outgoing pool

Date: 2026-10-20. Two inverse auxiliaries attached to the same original root in different colours produce three positive outgoing nodes. The mixed node survives because two scalar poles cancel only one root wheel zero. Its residue is the connected four-slot inverse square. The full outgoing pool permits three distinct captures, so its positive captures are not a matching of size at most two. The calculation below keeps the full \(Q\) interaction, source, orientation and inverse \(1/2!\) normalization. It identifies a local outgoing block, not a complete affine current or a nonzero contribution after all contour terms have been combined. The deduction awaits independent review.

## Inverse fork and normalization

Use

$$
Q(Z)=
\frac{(1-Z)(1-Z^{-1})(1-tuZ)(1-tu/Z)}
{(1-tZ)(1-uZ)(1-t/Z)(1-u/Z)},
\qquad
R_s=\operatorname*{Res}_{Z=s}Q(Z)\frac{dZ}{Z}.
\tag{1}
$$

The inverse scalar residue is \(-R_s\). Let \(v\) be one marked original root and capture two inverse auxiliaries at

$$
q_1=v/t,\qquad q_2=v/u.
\tag{2}
$$

The negative-auxiliary normalization \(1/2!\) combines the two ordered assignments into one unordered fork. For an inherited source symmetric in these two auxiliary labels, its coefficient is exactly

$$
\boxed{
P_f=R_tR_uQ(t/u)
=-\frac{(t-1)^2(u-1)^2(tu^2-1)(t^2u-1)}
{(t-u^2)(t^2-u)(tu-1)^2}.
}
\tag{3}
$$

There is no further factor of two or one half. The two inverse signs multiply to \(+\), and the inverse–inverse interaction is \(Q(q_1/q_2)=Q(u/t)=Q(t/u)\).

The original source becomes

$$
F(v,v/t,v/u,X;\mathcal X).
\tag{4}
$$

Every remaining physical slot and its interactions stay present. Only \(v\), together with any other original roots in \(\mathcal X\), enters the original-root Fourier trace.

## Exact positive factor

For one further positive auxiliary \(x=vZ\), its interaction with the three captured slots is

$$
S(Z)=Q(Z)Q(tZ)Q(uZ).
\tag{5}
$$

Direct cancellation gives

$$
\boxed{
S(Z)=
\frac{(tu-Z)(tZ-1)(uZ-1)(tu^2Z-1)(t^2uZ-1)}
{(tZ-u)(t^2Z-1)(t-uZ)(u^2Z-1)(tuZ-1)}.
}
\tag{6}
$$

On the positive phase patch, the outgoing pole pool is

$$
\zeta_{20}=t^{-2},
\qquad
\zeta_{11}=(tu)^{-1},
\qquad
\zeta_{02}=u^{-2}.
\tag{7}
$$

The factors \(tZ-u\) and \(t-uZ\) describe additional poles near the original-root phase. They lie outside the stated positive patch and must not be discarded if that phase separation fails.

The root-positive node \(Z=t\) is canceled: its pole from \(Q(Z)\) meets the zero \(Q(uZ)=Q(tu)=0\). The same cancellation removes \(Z=u\). Thus this inverse fork has no remaining root-positive node at \(tv\) or \(uv\).

At \(Z=(tu)^{-1}\), however,

$$
Q(tZ)=Q(1/u),\qquad Q(uZ)=Q(1/t)
\tag{8}
$$

both have scalar poles, whereas \(Q(Z)=Q(1/(tu))\) has only one wheel zero. Their complete product therefore has a simple pole. Dropping either “wrong-colour” outgoing node before combining the two inverse factors would miss this residue.

## Residue and inverse square

Let

$$
r_{ab}=
\operatorname*{Res}_{Z=\zeta_{ab}}S(Z)\frac{dZ}{Z}.
\tag{9}
$$

Their exact values are

$$
\begin{aligned}
r_{20}&=
\frac{(t-1)(t-u^2)(t^2-u)(u-1)(t^3u-1)}
{(t-u)^2(t+u)(t^3-u)(tu-1)},\\
r_{11}&=
\frac{(t-1)(u-1)(tu-1)(tu+1)}
{(t+1)(t-u)^2(u+1)},\\
r_{02}&=
-\frac{(t-1)(t-u^2)(t^2-u)(u-1)(tu^3-1)}
{(t-u)^2(t+u)(t-u^3)(tu-1)}.
\end{aligned}
\tag{10}
$$

In particular, the full mixed-node activity is

$$
\boxed{
A_{\square}=P_fr_{11}
=
-\frac{(t-1)^3(u-1)^3(tu+1)(tu^2-1)(t^2u-1)}
{(t+1)(t-u)^2(t-u^2)(t^2-u)(u+1)(tu-1)}.
}
\tag{11}
$$

Its source is exactly

$$
A_{\square}
F\!\left(v,\frac vt,\frac vu,\frac v{tu};\mathcal X\right).
\tag{12}
$$

This is the full four-slot inverse square, with \(v\) still its only marked original root. Equation (11) is generically nonzero. Its two colour poles are part of a complete three-node pool and cannot be bounded as independent singular activities at \(t=u\).

The signs in (10) are logarithmic residues of positively oriented local \(x\)-cycles. If a contour identity uses \(\gamma_+=\Gamma_+-O\), each outgoing capture additionally receives the minus sign from that cycle difference. This contour sign is separate from the scalar residue signs already included in (3) and (10).

## Full pair interaction and capacity

For distinct nodes \(\zeta_i,\zeta_j\) in (7), the exact double-outgoing coefficient, before the unchanged remaining source factors, is

$$
\boxed{
P_f\,r_i r_j\,Q(\zeta_i/\zeta_j).
}
\tag{13}
$$

The source is evaluated on

$$
\left\{v,\frac vt,\frac vu,v\zeta_i,v\zeta_j\right\}.
\tag{14}
$$

Thus the cross interaction of the two positive captures is retained. For adjacent nodes it is \(Q(t/u)\); for the two outer nodes it is \(Q((t/u)^2)\). Neither is generically zero.

More generally, after the symmetric positive normalization \(1/k!\), an outgoing pole-cycle integral equals the unordered subset sum

$$
\boxed{
\frac{1}{k!}O^k
\ \longmapsto\
\sum_{\substack{J\subset\{20,11,02\}\\|J|=k}}
\left(\prod_{i\in J}r_i\right)
\left(\prod_{\substack{i,j\in J\\i<j}}
Q(\zeta_i/\zeta_j)\right)
F\!\left(v,\frac vt,\frac vu,(v\zeta_i)_{i\in J};\mathcal X\right),
}
\tag{15}
$$

with the common inverse coefficient \(P_f\) outside. If unintegrated positive variables remain, every interaction with the captured nodes stays in the displayed inherited source factor; it is not replaced by a constant.

Equation (15) assumes the positive patch excludes positive auxiliary-to-auxiliary pole images. Under that guard, selecting a simple node twice is killed by the mutual factor \(Q(x_i/x_j)\), which has a double zero at equality. Distinct selections of all three nodes are allowed. In particular, the saturated coefficient is

$$
A_{\triangle}
=P_fr_{20}r_{11}r_{02}\,
Q(t/u)^2Q((t/u)^2),
\tag{16}
$$

or explicitly

$$
\boxed{
A_{\triangle}=
\frac{
(t-1)^5(t+1)(u-1)^5(u+1)(tu+1)
(tu^2-1)(tu^3-1)(t^2u-1)(t^3u-1)}
{
(t-u^2)^2(t^2-u)^2(t^2-u^3)(t^3-u^2)(tu-1)^3
}.
}
\tag{17}
$$

It is generically nonzero and has no explicit colour pole. Its six physical slots are

$$
v\{1,t^{-1},u^{-1},t^{-2},(tu)^{-1},u^{-2}\}.
\tag{18}
$$

For \(k\ge4\), every selection repeats one of the three simple nodes, so the outgoing integral vanishes. The exact capacity of this generic fork pool is therefore three.

At \(t=u=p\), the three nodes in (7) merge. In (5), the two factors \(Q(pZ)\) supply a fourth-order pole and \(Q(Z)\) removes one order, leaving a third-order pole. The complete pole-cycle integral gives its confluent continuation. One must take that continuation before discarding repeated nodes or estimating separate terms of (10). The vanishing for \(k\ge4\) extends meromorphically from distinct colours.

## Comparison with separated inverse anchors

For two different original anchors \(v,w\), inverse captures \(v/b,w/c\), and their pure outgoing captures \(v/b^2,w/c^2\), the source consists of two length-three inverse axes. Their internal activities are

$$
C_{3,b}=R_b^2Q(b^2),\qquad
C_{3,c}=R_c^2Q(c^2),
\tag{19}
$$

and their complete mutual interaction is

$$
\boxed{
K_{33}^{bc}(v/w)
=\prod_{i=0}^{2}\prod_{j=0}^{2}
Q\!\left(b^{-i}c^j\,\frac vw\right).
}
\tag{20}
$$

The exact coefficient is \(C_{3,b}C_{3,c}K_{33}^{bc}\), with the full six-slot source and the original marks on \(v,w\). Each isolated inverse anchor has one allowed outgoing colour at generic positions because its other colour is killed by a wheel zero.

The same-anchor fork is a different attachment history: it has only one original root and the inverse–inverse factor in (3). It cannot be obtained by duplicating that original root in (20). Its common mixed outgoing node is precisely why a capacity-one argument for each separated inverse anchor does not prove a matching rule after inverse forks are admitted.

## Mirrored positive fork

For a positive fork \(x_1=tv,\ x_2=uv\), the normalized parent coefficient is again \(P_f=R_tR_uQ(t/u)\). An outgoing inverse variable \(q=vZ\) sees

$$
T(Z)=Q(Z)Q(Z/t)Q(Z/u)=S(1/Z),
\tag{21}
$$

using \(Q(Z)=Q(Z^{-1})\). Hence inversion of the logarithmic coordinate gives

$$
\operatorname*{Res}_{Z=tu}T(Z)\frac{dZ}{Z}=-r_{11}.
\tag{22}
$$

The full mirrored-square activity is therefore

$$
\boxed{
A_{\square}^{\mathrm{mirror}}
=-A_{\square}
=
\frac{(t-1)^3(u-1)^3(tu+1)(tu^2-1)(t^2u-1)}
{(t+1)(t-u)^2(t-u^2)(t^2-u)(u+1)(tu-1)}.
}
\tag{23}
$$

Its unchanged physical source is

$$
A_{\square}^{\mathrm{mirror}}
F(v,tv,uv,tuv;\mathcal X),
\tag{24}
$$

with only \(v\) marked as an original root. The positive-parent \(1/2!\) has already combined the two ordered fork assignments, just as for (3). Any minus sign from a subsequent \(\Gamma_--O\) cycle difference remains separate from the logarithmic residue sign in (22).

The shared outgoing node is \(q=ux_1=tx_2=tuv\). Its two scalar poles from \(Q(q/x_1)\) and \(Q(q/x_2)\) meet only one zero from \(Q(q/v)=Q(tu)\). Thus the mirrored square is generically nonzero, and a single-parent wrong-colour wheel argument cannot eliminate this shared node.

## Scope

The two-inverse calculation proves a nonzero connected mixed outgoing block and its exact three-node capacity. It also fixes its source evaluations, inverse \(1/2!\) normalization, positive pair interactions and contour-versus-residue signs.

It does not assert that the outgoing block survives unchanged after the regular contour terms are recombined. If this fork is the only available original-root cluster, its root-positive pool is empty. For \(m>0\), the root-positive period therefore vanishes, and the regular \(\Gamma_+\) term and outgoing terms cancel in the complete \((\Gamma_+-O)^m/m!\) expansion. In a larger physical sector the remaining roots, source and boundary incidence determine the resulting current.

The original Fourier trace always counts original roots only. The captured inverse and positive slots in (12), (14) and (18) remain source evaluations inside that representation. Establishing the phase-patch guards, endpoint completion and final real-trace norm is outside this local algebra.
