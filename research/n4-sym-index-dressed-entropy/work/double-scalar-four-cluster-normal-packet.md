# Four-cluster normal packet

Date: 2026-10-20. The four-cluster occupancy \((m,2m,2m,m)\) responsible for the full-kernel total-variation obstruction has a different closed-normal-cycle scale. At exact color confluence, its connected normal residue uses a homogeneous source jet of order \(2m^2+1\). The full scalar kernel supplies a factor of order \(|1-t^3|^{2m^2}\), however. Choosing the normal radius proportional to \(|1-t^3|\) cancels that quadratic loss and leaves one inverse resonance factor. A small finite color split obeys the same bound on a coherently grouped packet.

This is an analytic norm for an interior, fully grouped normal packet of the actual prism, with its tree-history coefficient mass retained. It is not a bound for a clipped endpoint packet or an assertion that every affine residue cycle can be enlarged to the grouped packet. Its application to the Fourier-dependent physical source additionally requires the supplied source-jet estimate; an absolute estimate on symmetric normal tori alone does not preserve the pointwise Fourier damping estimate.

The complete kernel is the one in [phase scale of the complete scalar kernel](double-scalar-kernel-phase-scale.md). The actual relative transport and its coefficient count are in [damping-side exceptional prism](double-scalar-damping-prism.md).

## Local configuration

Let \(\omega\) be a primitive cube root, take \(a\) in a sufficiently small neighborhood of \(\omega\), and put

\[
t=a,\qquad u=ae^\varepsilon,\qquad
\tau=|1-a^3|>0,\qquad M=6m.
\tag{1}
\]

The logarithm \(\varepsilon=\log(u/t)\) is the small local one. The physical slots have four content levels

\[
z_{r,j}=v\,a^r e^{x_{r,j}},
\qquad
(k_0,k_1,k_2,k_3)=(m,2m,2m,m).
\tag{2}
\]

Fix one slot of level zero as the anchor, set its normal coordinate to zero, and write the other \(s=M-1\) normal coordinates as \(x_1,\ldots,x_s\). The anchor \(v\) and all unaffected physical slots remain tangent parameters. All original source factors and unaffected pair factors belong to the source \(H(x)\); any claimed norm for \(H\) must therefore be supplied on this physical chart.

Use

\[
Q_{t,u}(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\qquad
K_M(Z)=\prod_{i<j}Q_{t,u}(z_i/z_j).
\tag{3}
\]

On a normal polydisc \(|x_i|\le c\tau\), with \(|\varepsilon|\le c\tau\), the only polar families are the two affine divisors between consecutive levels. Up to signs of the difference coordinate, these are

\[
x_i-x_j=0,\qquad x_i-x_j=\varepsilon.
\tag{4}
\]

The other direction of either scalar denominator at a consecutive pair stays uniformly separated from zero. The scalar denominators at a gap-two pair have size comparable with \(\tau\); all remaining scalar denominators stay uniformly separated from zero. These statements follow by substituting \(z=a^h e^x\), \(h=0,1,2,3\), into (3). Choosing the numerical \(c\) sufficiently small makes the comparisons uniform in \(m\), \(a\), and \(\varepsilon\).

## Exact quadratic jet at color confluence

First set \(\varepsilon=0\). For a pair with content-level gap \(h\), the leading local factor is

\[
\begin{array}{c|c|c}
h&Q_{a,a}(a^h e^x)\text{ at }x=0&
\text{number of pairs}\\ \hline
0&C_0(a)x^2(1+O(x))&5m^2-3m\\
1&C_1(a)x^{-2}(1+O(x))&8m^2\\
2&C_2(a)x(1+O(x))&4m^2\\
3&C_3(a)(1+O(x))&m^2.
\end{array}
\tag{5}
\]

Here the analytic units are understood on a sufficiently small neighborhood of zero, and

\[
\begin{aligned}
C_0(a)&=-\frac{(1-a^2)^2}{(1-a)^4},\\
C_1(a)&=
\frac{(1-a)^2(1-a^{-1})(1-a^3)}
{(1-a^2)^2},\\
C_2(a)&=
\frac{(1-a^2)(1-a^{-2})(1-a^4)}
{(1-a^3)^2(1-a^{-1})^2},\\
C_3(a)&=Q_{a,a}(a^3).
\end{aligned}
\tag{6}
\]

In particular,

\[
|C_0|\asymp1,\qquad
|C_1|\asymp\tau,\qquad
|C_2|\asymp\tau^{-2},\qquad
|C_3|\asymp\tau^2.
\tag{7}
\]

The product of the constants in (5) consequently satisfies

\[
e^{-CM^2}\tau^{2m^2}
\le
\left|C_0^{5m^2-3m}C_1^{8m^2}
C_2^{4m^2}C_3^{m^2}\right|
\le e^{CM^2}\tau^{2m^2}.
\tag{8}
\]

The homogeneous rational factor in the normal variables is, with harmless orientation signs suppressed,

\[
R(x)=
\frac{
\displaystyle\prod_{r=0}^3\Delta(x_r)^2
\prod_{\substack{r=0,1\\i\in r,\ j\in r+2}}(x_j-x_i)}
{\displaystyle
\prod_{\substack{r=0,1,2\\i\in r,\ j\in r+1}}(x_j-x_i)^2}.
\tag{9}
\]

It has degree

\[
\deg R=
2(5m^2-3m)+4m^2-16m^2
=-2m^2-6m.
\tag{10}
\]

Let \(\Gamma\) be a closed \(s\)-dimensional central normal cycle for this polar arrangement, and let \(V(x;a)\) denote the analytic unit remaining after (5) is factored from the exact kernel. Dilation of \(\Gamma\) is a homotopy through the central arrangement complement. Therefore

\[
\int_\Gamma R(x)\,[V(x;a)H(x)]_d\,dx_1\cdots dx_s=0
\quad\text{unless}\quad
d=2m^2+1.
\tag{11}
\]

The subscript \(d\) is the total homogeneous Taylor degree. Thus the exact local residue is the functional of the normalized homogeneous jet

\[
\boxed{J=2m^2+1}
\tag{12}
\]

of \(VH\). This statement identifies the degree on which the functional can act; it does not assert that every chosen normal cycle has a nonzero value on that degree. In particular, a uniform linear jet-order bound is not an available consequence of the full-kernel degree count.

The multiplication by the analytic unit matters: (11) is not a claim that the current annihilates every physical source \(H\) of degree less than \(J\). Derivatives of the exact regular kernel can contribute to the degree-\(J\) Taylor coefficient of \(VH\).

## Full-kernel norm on a broad normal torus

Choose a normal radius satisfying

\[
0<\rho\le c\min(\beta,\tau),\qquad
|\varepsilon|\le c\frac{\rho}{M}.
\tag{13}
\]

For any ordering of the \(s\) nonanchor coordinates, use the concentric normal radii

\[
r_j=\rho\left(\frac12+\frac{j}{2s}\right),
\qquad 1\le j\le s,
\tag{14}
\]

in that order. The anchor has radius zero. Between distinct nonanchor coordinates, each denominator in (4) has modulus at least

\[
c\rho\,\frac{|i-j|}{M};
\tag{15}
\]

between a coordinate and the anchor, the lower bound is \(c\rho\). These estimates use the reverse triangle inequality and the finite-split condition in (13).

The complete numerator, including the zeros that are lost by a denominator-only estimate, has the following bounds on this torus:

\[
\begin{array}{c|c|c}
\text{gap}&\text{numerator factors relevant to small scale}
&\text{other small denominators}\\ \hline
0&C\rho^2&\text{none}\\
1&C\tau&\text{the two factors in (4)}\\
2&C\rho&\ge c\tau^2\\
3&C\tau^2&\text{none}.
\end{array}
\tag{16}
\]

Every omitted factor is bounded above or below by a fixed constant as appropriate. A gap-two mixed numerator has size at most \(C(|\varepsilon|+\rho)\), so the same \(C\rho\) bound holds at finite split.

The weighted product of the losses in (15) costs only \(e^{CM^2}\). Indeed,

\[
\sum_{i<j}\log\frac{M}{j-i}
=\sum_{d=1}^{s-1}(s-d)\log\frac{M}{d}
\le CM^2.
\tag{17}
\]

Restricting the sum to consecutive-level pairs only decreases it. Since there are two polar factors per such pair, the fixed multiplicity is absorbed by \(C\). Equations (16) and (17) give the exact-kernel estimate

\[
|K_M(Z)|
\le
e^{CM^2}\,
\tau^{2m^2}\rho^{-2m^2-6m}.
\tag{18}
\]

Each logarithmic normal measure is \(dx_j/(2\pi i)\). Its absolute mass is \(r_j\), so the product contributes at most \(\rho^{M-1}\). Consequently the corresponding normal functional obeys

\[
\boxed{
\left|
\int_{\Gamma_{\rm star}}K_M(Z)H(x)
\prod_{j=1}^{s}\frac{dx_j}{2\pi i}
\right|
\le
e^{CM^2}\,
\tau^{2m^2}\rho^{-(2m^2+1)}
\sup_{|x_j|\le\rho}|H(x)|.
}
\tag{19}
\]

The scalar factor \(c(t,u)^M\), if present in the original normalization, changes only \(e^{CM^2}\), because \(c(t,u)\) remains bounded near the specified cubic scalar phases.

For \(\rho=c\min(\beta,\tau)\), (19) becomes

\[
\begin{cases}
e^{CM^2}\tau^{-1}\|H\|_\beta,&\tau\le\beta,\\[2mm]
e^{CM^2}\tau^{2m^2}\beta^{-(2m^2+1)}
\|H\|_\beta,&\tau>\beta.
\end{cases}
\tag{20}
\]

All powers of the fixed numerical \(c\) are included in \(e^{CM^2}\). If \(t\) is exterior and \(0<\beta\le1\), then \(\tau\ge |t|^3-1\ge3\log|t|\). Since \(\tau\) stays bounded above in the fixed cubic neighborhood, the two cases imply

\[
\boxed{
\|\mathcal L_{\rm star}\|
\le
\frac{
\exp\!\left[CM^2\left(1+\log\frac1\beta\right)\right]}
{\log|t|}.
}
\tag{21}
\]

For the regulator \(\log|t|\asymp N^{-2}\), the regulator cost in (21) is \(O(\log N)\), not \(O(M^2\log N)\).

## Actual interior-packet scope

The following is a sufficient geometric situation for applying the calculation to the punctured-prism construction.

* A connected full-rank collision packet contains precisely the four content groups (2), with the chosen anchor retained as a tangent coordinate.
* The entire small affine collision packet is included in one normal excision, rather than selecting individual colored residues inside it.
* That excision and its normal deformation are a distance at least \(c\rho\) from every inherited clipping face, actual endpoint face, and other polar family.
* On taking color confluence, the grouped normal fiber is the sum of the ordinary tree Leray cycles arising from its actual generic residue histories. Write \(A\) for the sum of their absolute coefficients.

The first three conditions concern the actual prism, not a proposed replacement cycle. They make its grouped normal fiber closed: the boundary of the polar excision cannot end on an inherited face inside this neighborhood. The full relative current can still have boundaries elsewhere. The local assertion does not close those global boundaries.

An ordinary nested tree-coordinate torus can be chosen to avoid every additional diagonal of the complete central braid arrangement. Its expansion in the radius-ordered star tori has coefficients \(0,\pm1\), with total coefficient mass at most \(2^{s-1}\). One way to compute these coefficients is to pair with the Hamilton-path logarithmic forms

\[
\frac{1}{(2\pi i)^s}
d\log x_{\sigma(1)}
\wedge d\log(x_{\sigma(2)}-x_{\sigma(1)})
\wedge\cdots\wedge
d\log(x_{\sigma(s)}-x_{\sigma(s-1)}).
\tag{22}
\]

On a tree torus with strongly ordered edge radii, each logarithmic difference selects the unique largest edge on its tree path. The pairing is the determinant of this edge-selection matrix, hence \(0\) or \(\pm1\). Recursively cutting the largest tree edge bounds the number of nonzero path selections by \(2^{s-1}\). The radius-ordered star tori and (22) pair as the identity. This is a statement about the ordinary central tree cycles used here, not an unrestricted coefficient bound for every affine arrangement cycle.

At finite \(\varepsilon\), (19) applies if the coherent grouped excision is transported from this central cycle while the broad tori stay fixed. Condition (13) ensures that no affine divisor meets those broad tori. The grouping hypothesis is indispensable: a selected affine residue cycle is not determined by its central specialization. Even in one variable, small loops around two separated poles cannot individually be replaced by their common outer loop.

For the stated interior packet, summing (19) therefore gives

\[
\boxed{
\|\mathcal L_{\rm packet}\|
\le
A\exp(CM^2)\,
\tau^{2m^2}\rho^{-(2m^2+1)}.
}
\tag{23}
\]

If the relevant histories are part of the actual finite prism and inherit its coefficient bound \(A\le\exp[O(D\log(N+D))]\), then \(M\le4D\) and (21) give

\[
\|\mathcal L_{\rm packet}\|
\le
\exp\!\left[
CD^2\left(1+\log\frac1\beta\right)
+CD\log N
\right].
\tag{24}
\]

No Young-diagram identity is required for this local cycle estimate. The occupancy profile happens to equal the diagonal profile of \(m\) copies of the rectangle \((3,3)\), but that combinatorial observation does not identify an arbitrary clipped prism component with a Young cycle.

## Remaining region and boundary

At \(t=u\), condition (13) imposes no extra color restriction, and (21) holds for every exterior \(a\) in the stated cubic neighborhood. With \(t=e^{\eta+i\psi}\), \(u=e^{2\eta+i\psi}\), the finite-split condition is available when

\[
|1-t^3|\ge CM\eta,
\qquad M\eta\ll\beta.
\tag{25}
\]

Thus it includes the phase-drift regime \(|\psi-2\pi/3|\gg M\eta\), where the four-cluster absolute norm has its quadratic regulator loss. It does not by itself cover the intermediate region \(|1-t^3|\lesssim M|\varepsilon|\). There the four-level packet can approach additional cubic pole families, and a larger coherent grouping is needed before a central-cycle basis can be invoked.

The endpoint restriction is separate. If an inherited inequality cuts through the normal packet, its normal fiber is relative and can have boundary. Completing the translation prism preserves that relative boundary; it does not, by itself, produce the closed \(\Gamma\) used in (11) or (23). Adjacent artificial sector faces may cancel in the global current, while actual root endpoints remain. Their contributions require a relative-current estimate or a specified endpoint completion.

Finally, (23) is a norm on holomorphic normal sources. For a real Fourier parameter, the actual damped current retains its verified sign, but the star-torus representative can leave the damping half-plane. Applying (23) directly to the entire Fourier exponential can therefore introduce a positive exponential type. The valid use is as an analytic coefficient or normalized-jet estimate, combined with a separately established Fourier-compatible source bound. This note supplies the four-cluster coefficient cancellation on its stated interior class; it does not prove the complete dense mixed suppression theorem.
