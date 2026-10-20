# End-to-end axis packet

Date: 2026-10-20. The end-to-end contact of two opposite pure axes has an exact full-\(Q\) color reduction at arbitrary axis lengths. Every mixed-color end-to-end residue vanishes by a retained distance-two wheel zero. Only the two complete pure axes survive, and their coefficients have one color-confluence pole. The polar packet therefore uses one color divided difference, rather than the two derivatives suggested by multiplying the separate axis activities. A trace-tangent integration by parts transfers that one wall derivative to the complete source and all four original endpoint faces, leaving only a logarithmic regulator cost.

This is a local statement with explicit incidence and separation hypotheses. It handles one interacting pair of axes, including lengths that grow with the deficit. It does not estimate simultaneous interior mergers of several axes or identify every stratum of the global clipped current with this packet.

The explicit four-slot coefficient and completed boundary calculation are in [double-scalar-two-axis-return-current.md](double-scalar-two-axis-return-current.md). The general corner-jet criterion and the same trace-tangent transfer are recorded in [double-scalar-affine-corner-jet.md](double-scalar-affine-corner-jet.md).

## Actual local current

Use

$$
Q_{t,u}(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-uz)(1-t/z)(1-u/z)},
\qquad
R_s=\operatorname*{Res}_{z=s}Q_{t,u}(z)\frac{dz}{z},
\quad s\in\{t,u\}.
\tag{1}
$$

Write the complete labeled \(L\)-slot axis coefficient as

$$
C_{L,s}
=R_s^{L-1}\prod_{h=2}^{L-1}Q_{t,u}(s^h)^{L-h}.
\tag{2}
$$

The scalar Cartan factor and the original Weyl factors stay outside this notation. The insertion is the original \(F_N=e^{R_N}B_N\), with all spectator interactions retained.

Let \(A,B\ge2\), \(M=A+B\), and consider the two opposite axis alphabets

$$
\mathcal A_s(v)=\{v,sv,\ldots,s^{A-1}v\},
\qquad
\mathcal I_q(w)=\{w,q^{-1}w,\ldots,q^{1-B}w\}.
\tag{3}
$$

For the endpoint estimate below, \(v,w\) are two original root labels and the other \(M-2\) displayed labels are auxiliary labels. Their original-root Fourier factor is therefore a function of the two original coordinates only. There is no Fourier trace over the full alphabet (3).

The full mutual kernel is

$$
K_{A,B}^{s,q}(z)
=\prod_{i=0}^{A-1}\prod_{j=0}^{B-1}Q_{t,u}(s^iq^jz),
\qquad z=v/w.
\tag{4}
$$

The inverse axis has orientation \((-1)^{B-1}\). Thus the complete four-color local density is

$$
\Pi_{A,B}
=(-1)^{B-1}
\sum_{s,q\in\{t,u\}}
C_{A,s}C_{B,q}K_{A,B}^{s,q}(v/w)
F_N\bigl(\mathcal A_s(v),\mathcal I_q(w),Z\bigr),
\tag{5}
$$

with every pair interaction involving the spectator alphabet \(Z\) included in the displayed source factor.

Equation (5) applies to a local grouped Leray component containing both scalar colors of each axis. In an actual punctured prism, this requires that the two color branches have the same inherited coefficient, that their small normal cycles lie inside the same swept region, and that no auxiliary cut or stopping face enters the local chart. Original root endpoints are retained. These are local incidence conditions on the original contours; they are not asserted for every captured component. At a boundary where one of these conditions changes, the corresponding additional face current must be included before using (5).

## Exact mixed-color telescope

For opposite colors the entire rectangle telescopes:

$$
\boxed{
\begin{aligned}
K_{A,B}^{t,u}(z)
={}&
\frac{(1-z)(1-t^Au^Bz)}
{(1-t^Az)(1-u^Bz)}
\\
&\times
\frac{(1-t^{1-A}u^{1-B}/z)(1-tu/z)}
{(1-tu^{1-B}/z)(1-t^{1-A}u/z)}.
\end{aligned}
}
\tag{6}
$$

This follows by writing \(Q(z)=W(z)W(z^{-1})\), with

$$
W(z)=\frac{(1-z)(1-tu z)}{(1-tz)(1-uz)},
$$

and summing the two finite differences over the \(A\times B\) rectangle. The transposed formula gives \(K_{A,B}^{u,t}\).

There are only four denominator factors in (6), independently of \(A,B\). In particular, neither mixed end-to-end node

$$
z=(t^{A-1}c\,u^{B-1})^{-1},
\qquad c\in\{t,u\},
\tag{7}
$$

is a pole at generic parameters.

For equal colors, telescoping one axis gives

$$
\prod_{i=0}^{A-1}W(t^ix)
=\frac{(1-x)(1-ut^Ax)}{(1-t^Ax)(1-ux)},
$$

$$
\prod_{i=0}^{A-1}W(t^{-i}x)
=\frac{(1-t^{1-A}x)(1-tu x)}
{(1-tx)(1-ut^{1-A}x)}.
\tag{8}
$$

Multiplying these expressions over the other axis leaves at most \(4\min(A,B)\) denominator factors. Thus the complete mutual interaction of this two-axis packet has a linear, rather than quadratic, scalar-factor count after cancellation. This fact does not assert a linear factor count for a general skew cluster.

## End-to-end residue

The proposed last scalar edge is

$$
q^{1-B}w=c\,s^{A-1}v,
\qquad c\in\{t,u\}.
\tag{9}
$$

At this node the complete alphabet is the positive lattice path

$$
v,sv,\ldots,s^{A-1}v,\;
c s^{A-1}v,\;
q c s^{A-1}v,\ldots,
q^{B-1}c s^{A-1}v.
\tag{10}
$$

If the consecutive colors are not all equal, some two-step segment has product \(tu\). Its distance-two pair contributes the exact zero \(Q(tu)=0\). At generic parameters the last scalar edge is the only new pole: distinct nonadjacent points on the positive path cannot differ by a single scalar monomial. Hence the wheel zero cancels the proposed pole.

It follows that the only end-to-end residues are the all-\(t\) and all-\(u\) paths. For either \(s\),

$$
\operatorname*{Res}_{z=s^{1-M}}
\left[
(-1)^{B-1}C_{A,s}C_{B,s}
K_{A,B}^{s,s}(z)
F_N
\right]\frac{dz}{z}
=(-1)^B C_{M,s}\,
F_N(v,sv,\ldots,s^{M-1}v,Z).
\tag{11}
$$

The sign changes if \(w\), rather than \(z=v/w\), is used as the residue variable. Formula (11) follows either by counting every distance along the joined axis or by taking its \(M-1\) adjacent residues at once. All nonadjacent pair factors, the original source and all spectator interactions remain present.

The pole chart must exclude other scalar returns. At color confluence \(t=u=s_0\), require the return \(z=s_0^{1-M}\) to be separated from the other denominator nodes in (6)–(8). This includes the finite relevant scalar-root resonances. No such exclusion is made silently.

## One complete color difference

Use logarithmic scalar coordinates \(\alpha=\log t\), \(\beta=\log u\). The complete axis coefficient has only one color pole:

$$
b_M(\alpha,\beta)
=(\alpha-\beta)C_{M,e^\alpha}
\quad\text{is holomorphic at }\alpha=\beta,
\tag{12}
$$

away from the other stated resonances. This follows from the retained distance-two factors in (2), or from the one-row hook formula. The corresponding \(u\)-axis coefficient is

$$
C_{M,e^\beta}
=-\frac{b_M(\beta,\alpha)}{\alpha-\beta}.
$$

By (11), the entire end-to-end polar contribution of (5) is consequently a single divided difference

$$
\boxed{
\frac{
b_M(\alpha,\beta)\,\mathcal J_\alpha
-b_M(\beta,\alpha)\,\mathcal J_\beta}
{\alpha-\beta},
}
\tag{13}
$$

up to the common orientation sign. Here \(\mathcal J_\gamma\) is the simple return-pole current with the full \(M\)-slot source evaluated on its complete axis.

The rest of (5) is holomorphic in the return coordinate on this chart. It has a holomorphic color continuation as well. Indeed, away from a return pole, the four terms in (5) are the mixed divided difference of a coupled function of the two axis parameters. Their second-order color denominator is canceled by that mixed difference. Subtracting (13) leaves a function holomorphic in the return coordinate and away from the color divisor; removability extends it through their intersection. This does not discard the regular remainder or assign a value to separate divergent color terms.

For the actual source, (13) differentiates its complete captured evaluation once. It does not replace it by a product of separate one-axis sources. Higher color jets that remain in the regular four-color remainder act on a holomorphic return amplitude, rather than on the singular endpoint pole.

## Trace-tangent endpoint transfer

Let \(x,y\in I=[a,b]\) be the two original additive root coordinates. After exact local separation of the multiplicative Cauchy pole from its holomorphic remainder, write its singular period at fixed real Fourier variable \(\ell\) as

$$
J(r;H)
=\int_{I^2}
e^{-i\ell(x+y)}
\frac{H(x,y;r)}{x-y-r}\,dx\,dy,
\qquad \operatorname{Im}r>0.
\tag{14}
$$

The actual contact parameter is a branch of

$$
r_\gamma=-\frac{M-1}{2\pi i}\gamma
\quad\bmod \mathbb Z.
\tag{15}
$$

Its imaginary part is \((M-1)\operatorname{Re}\gamma/(2\pi)>0\) in the exterior scalar chamber. The source \(H\) includes the complete physical insertion, all other interactions, and any signed-core Banach value. The Fourier exponential contains the original roots only.

Put

$$
V=\frac12(\partial_x-\partial_y),
\qquad
V(x+y)=0,\qquad
V(x-y)=1.
\tag{16}
$$

Since \(\partial_r(x-y-r)^{-1}=-V(x-y-r)^{-1}\), integration by parts gives the exact identity

$$
\boxed{
\partial_r J
=
\int_{I^2}e^{-i\ell(x+y)}
\frac{\partial_rH+VH}{x-y-r}\,dx\,dy
-
\int_{\partial I^2}
e^{-i\ell(x+y)}
\frac{H}{x-y-r}\,(V\cdot n)\,dS.
}
\tag{17}
$$

All four original endpoint faces occur in the last term. In the positive end-to-end chart, the faces \(x=b\) and \(y=a\) can be singular; the other two remain part of the identity. The vector field preserves the real original-root trace exactly, so no derivative of the displayed Fourier factor is generated.

For components with \(k_{\mathrm L},k_{\mathrm R}\) original roots, the wall-transfer identity instead uses

$$
V=\frac{k_{\mathrm R}\partial_x-k_{\mathrm L}\partial_y}
{k_{\mathrm L}+k_{\mathrm R}}.
\tag{17a}
$$

It still satisfies \(V(x-y)=1\), annihilates \(k_{\mathrm L}x+k_{\mathrm R}y\), and has coefficients of modulus at most one. If both multiplicities vanish, use (16). Thus the wall derivative itself adds no Fourier power for any original-root multiplicities. Parameter derivatives of captured scalar offsets in the full trace remain explicit, as do every inherited moving endpoint and clipping face; they are not removed by (17a).

The same identity applies to the actual completed relative period. A roof, its two endpoint curtains and its complete capture current represent the same original interval. Internal faces cancel in Stokes' formula, while the four original faces in (17) remain. The estimate is applied to that grouped period, not to the absolute sum of separately moved pieces. If an additional inherited clipping face enters the chart, it supplies an additional boundary integral and must be estimated separately.

For \(\epsilon=\operatorname{Im}r>0\) and \(\operatorname{Re}r\) in a fixed neighborhood of \(b-a\), every remaining bulk or face kernel in (17) is simple. Direct one-dimensional integration along the difference coordinate gives

$$
|J(r;H)|+|\partial_rJ(r;H)|
\le
C_I\left(\|H\|_\infty+
\|\partial_rH\|_\infty+\|VH\|_\infty\right)
\left[1+\log(1+C_I/\epsilon)\right].
\tag{18}
$$

The bound is uniform as the return moves from outside the rectangle, through the endpoint, and into its interior. A direct absolute estimate of the squared kernel in \(\partial_rJ\) would lose a power of \(\epsilon\) in the interior. Equation (17) avoids that loss by keeping the signed derivative and its actual boundary terms.

Use the logarithmic interpolation

$$
\alpha_\theta=(1-\theta)\beta+\theta\alpha,\qquad
\beta_\theta=(1-\theta)\alpha+\theta\beta.
\tag{19}
$$

Both real parts remain positive. The derivative of (13) along this path acts on the complete holomorphic coefficient and source, and at most once on the contact (15). Thus (18) bounds its polar endpoint contribution by one logarithm, times the coefficient and first-source-derivative norms. The contact derivative costs \(O(M)\), not a regulator power.

This estimate is made before the remaining real Fourier integral. The retained signed core supplies its integrability. It is not an estimate obtained by imposing \(x+y=0\) on these two variables alone; that restriction changes the endpoint dimension and is not the original many-root coarea operation.

## Growing-length allowance and limit

The exact telescopes (6)–(8), the one-row activity and the single color difference show what is required for a growing-length application. If every nonreturn scalar factor in this chart has polynomial clearance \(N^{-c}M^{-c'}\), the scalar coefficient cost is \(O(M\log N+M\log M)\). The source and regular full-kernel contribution retain their existing fixed-temperature allowance. Only finitely many normalized color derivatives are used for this pair, so differentiating the complete axis alphabet adds polynomial factors in \(M\), rather than a factor \(M^{O(M^2)}\).

For \(\log|t|,\log|u|\asymp N^{-2}\), the endpoint factor in (18) is \(O(\log N)\). This is compatible with the allowed sparse-current budget. The normalization is still the inherited labeled normalization; no Weyl factor has been inserted to improve the estimate.

The result covers an actual locally complete four-color end-to-end packet under the stated incidence conditions. Internal original-root marks inside longer axes use the weighted transfer (17a), but their inherited moving endpoints and scalar trace offsets still need their complete affine treatment. Active auxiliary clipping faces, intersecting return contacts and higher connected merger graphs likewise require their own full boundary completion. In particular, the theorem does not infer a Vandermonde square for fused anchors and does not turn a dense collection of these pairwise bounds into a bound for the full clipped current.
