# Two-row nome contact

Date: 2026-10-20. The actual two-row kernel has a bounded paired-pole normal form before its nome wall is reached. Its first normal jet as an original-root current contains a diagonal contact term that is absent from the pointwise theta expansion. Including the row–core contacts gives an explicit first-order current with at most one additional exposed core root. The original Fourier marks and relative boundary are retained.

This controls the isolated diagonal normal operator. It does not bound the remaining theta factors uniformly through successive layers, compute the lower Young classes in the complete scalar principal part, or establish summability over nome walls.

The physical normalization and row formulas are [first nome row](double-scalar-first-nome-row.md) and [successive nome layer](double-scalar-nome-layer-row.md). The central and diffuse filters are paired on the same current as in [nome filter recombination](double-scalar-nome-filter-recombination.md); their sum is exactly one, including every normal jet.

## Actual diagonal normal form

Fix a primitive pure wall

$$
t_0^\ell=p^{-A},\qquad A\ge1,\qquad \ell\ge2,
\qquad
x=p^At^\ell=1-h.
\tag{1}
$$

The transposed pure-\(q\) formula is identical. Approach this wall on the side \(0<x<1\), and then use the analytic sheet determined by that approach. Other scalar and nome coincidences are excluded from the local patch. They remain separate strata of the continuation.

For two \(\ell\)-slot rows with anchor ratio \(z=v_1/v_2\), the full cross product can be written before specialization as

$$
\begin{aligned}
\mathfrak R_{\ell,\ell}(z;t,u)
=\prod_{j=1}^{\ell}
&\frac{\Gamma(t^jz)\Gamma(ut^{j-\ell}z)}
{\Gamma(t^{j-\ell}z)\Gamma(ut^jz)}\\
&\times
\frac{\Gamma(t^j/z)\Gamma(ut^{j-\ell}/z)}
{\Gamma(t^{j-\ell}/z)\Gamma(ut^j/z)}.
\end{aligned}
\tag{2}
$$

At \((z,h)=(1,0)\), the \(j=\ell\) factors contain the two nome poles \(\Gamma(t^\ell z)\), \(\Gamma(t^\ell/z)\) and the two reciprocal vector factors \(\Gamma(z)^{-1}\), \(\Gamma(1/z)^{-1}\). Their local zero and pole factors give the exact factorization

$$
\boxed{
\mathfrak R_{\ell,\ell}(z;t,u)
=U(z,h)\,Q_x(z),
\qquad
Q_x(z)=
\frac{(1-z)(1-z^{-1})}
{(1-xz)(1-x/z)}.
}
\tag{3}
$$

Here \(U\) is holomorphic and nonzero on a sufficiently small isolated diagonal patch. This uses the simple physical gamma pole at \(p^{-A}\), rather than a rational approximation to the heavy source.

On the wall, \(Q_1(z)=1\) away from its removable diagonal. Therefore

$$
U(z,0)=R(z),\qquad
U(1,0)=V_{\ell;A,0}(u)^2,
\tag{4}
$$

where \(R,V\) are the exact theta expressions in the successive-layer note. The nonzero value in (4) does not mean that the vector zero was absent before the limit. In logarithmic variables, (3) has the divisorial form

$$
\frac{a^2}{a^2-h^2}\times\text{a holomorphic unit}.
\tag{5}
$$

The two nome sheets coalesce with the diagonal as \(h\to0\).

For a row and a retained core root with ratio \(z=v_a/y_j\), the same physical gamma factorization gives

$$
\boxed{
\mathfrak S_\ell(z;t,u)
=S_{\mathrm{reg}}(z,h)\,B_x(z),
\qquad
B_x(z)=\frac{1-z}{1-xz}.
}
\tag{6}
$$

The regular factor is holomorphic and nonzero on its isolated diagonal patch, and \(S_{\mathrm{reg}}(z,0)=S(z)\), the exact theta spectator factor. All other physical factors remain in \(U\) and \(S_{\mathrm{reg}}\).

For fixed generic parameters and fixed \(\ell,A\), one can apply these factorizations simultaneously to the diagonal charts of the original unit-root chain, provided its other nome sheets do not meet that chain. No uniform width in \(\ell,A\) is asserted. Where another sheet meets the chain, its intersection current must be included separately.

## First jet of the paired normal factor

Use normalized angular measure \(dz/(2\pi iz)=d\theta/(2\pi)\), \(z=e^{i\theta}\), and let \(\delta_1\) denote unit mass at \(z=1\). Define the Poisson kernel

$$
P_x(z)=\frac{1-x^2}{(1-xz)(1-x/z)}.
\tag{7}
$$

An exact identity is

$$
\boxed{
Q_x(z)
=\frac1x-\frac{h}{x(1+x)}P_x(z).
}
\tag{8}
$$

On an original root arc containing the diagonal in its interior, \(P_x\) tends to \(\delta_1\) on the specified side. Hence, as a current,

$$
\boxed{
Q_{1-h}
=1+h\left(1-\frac12\delta_1\right)+o(h).
}
\tag{9}
$$

For a smooth physical amplitude \(F(z,h)=F_0(z)+hF_1(z)+O(h^2)\), this means

$$
\begin{aligned}
\int_C Q_{1-h}(z)F(z,h)\frac{dz}{2\pi iz}
={}&
\int_C F_0(z)\frac{dz}{2\pi iz}\\
&+h\left[
\int_C(F_1+F_0)\frac{dz}{2\pi iz}
-\frac12F_0(1)
\right]+o(h).
\end{aligned}
\tag{10}
$$

The contact term comes from the shrinking normal layer around the two poles. Differentiating at fixed \(z\ne1\) gives only \(F_1+F_0\) and misses it.

The one-sided factor in (6) has the different current jet

$$
B_{1-h}(z)=1-h\,\mathcal C_+(z)+o(h),
\tag{11}
$$

where

$$
\boxed{
\mathcal C_+(z)
=\lim_{x\uparrow1}\frac{z}{1-xz}
=\operatorname{PV}\frac{z}{1-z}+\frac12\delta_1.
}
\tag{12}
$$

The convention in (12) is fixed by the convergent Fourier series
\(\frac{z}{1-xz}=\sum_{m\ge1}x^{m-1}z^m\).
Multiplying two separate distributional versions of (11) at the same diagonal would give an incorrect contact coefficient for (9). Their paired kernel must be kept as (8).

## Full two-row contribution

Set

$$
n=N-2\ell,\qquad D=2\ell-2.
\tag{13}
$$

After pairing the filters, the actual two-minimal-row contribution has the full physical density

$$
\mathfrak A_\ell(t,u)^2\,\mathfrak c(t,u)^n
\prod_{i<j}\mathfrak K(y_i/y_j;t,u)\,
\mathfrak R_{\ell,\ell}(v_1/v_2;t,u)
\prod_{a=1}^2\prod_{j=1}^n
\mathfrak S_\ell(v_a/y_j;t,u).
\tag{14}
$$

Its original root normalization is \(1/(2!\,n!)\). Define the literal regular amplitude

$$
\begin{aligned}
H(V,h)
={}&h^2\mathfrak A_\ell(t,u)^2\,
\mathfrak c(t,u)^n
\prod_{i<j}\mathfrak K(y_i/y_j;t,u)\\
&\times U(v_1/v_2,h)
\prod_{a=1}^2\prod_{j=1}^n
S_{\mathrm{reg}}(v_a/y_j,h).
\end{aligned}
\tag{15}
$$

The complete physical exponential source is already in (15). No additional copy of it and no independently chosen smaller-rank source is inserted. Write \(H=H_0+hH_1+O(h^2)\).

Let \(\Omega\) be the actual compact original-root chart, with its inherited relative faces and orientation. Keep the original Fourier factor

$$
\exp\!\left(2\pi i\lambda
\left(\xi_{v_1}+\xi_{v_2}+\sum_{j=1}^n\xi_{y_j}\right)\right)
\tag{16}
$$

inside its pairing. In particular, normal differentiation does not add row offsets to this trace.

On a stationary original-root chart, (9)–(12) give the following first-order current for the normalized two-row period:

$$
\begin{aligned}
J(h)
:={}&
\left\langle\Omega,\,
H(V,h)Q_{1-h}(v_1/v_2)
\prod_{a,j}B_{1-h}(v_a/y_j)
\right\rangle\\
={}&J_0+hJ_1+o(h),
\end{aligned}
\tag{17}
$$

with

$$
\boxed{
J_0=\langle\Omega,H_0\rangle,
}
\tag{18}
$$

$$
\boxed{
\begin{aligned}
J_1={}&
\langle\Omega,H_1+H_0\rangle
-\frac12\langle\Omega\cap\Delta_{12},H_0\rangle\\
&-\sum_{a=1}^2\sum_{j=1}^n
\langle\Omega,\mathcal C_+(v_a/y_j)H_0\rangle.
\end{aligned}
}
\tag{19}
$$

Here each diagonal current uses the measure induced by unit mass in the indicated original angle difference. Distinct diagonal intersections have codimension at least two and do not add a first-order contact term when the remaining amplitude is smooth there. If another retained polar divisor is present at such an intersection, it lies outside that smooth patch and must be treated as a joint stratum.

The two-row period is \(h^{-2}J(h)/(2!\,n!)\). Since

$$
\frac{dt}{t}=-\frac{dh}{\ell(1-h)},
\tag{20}
$$

its logarithmic polar coefficient is

$$
\boxed{
-\frac{J_1+J_0}{2!\,n!\,\ell}.
}
\tag{21}
$$

In particular, the row–row diagonal contributes

$$
+\frac{1}{2!\,n!}\frac{1}{2\ell}
\langle\Omega\cap\Delta_{12},H_0\rangle
\tag{22}
$$

to this coefficient. It is generically nonzero locally: the internal coefficient at that diagonal contains \(V_{\ell;A,0}^4\), and the remaining spectator factor is the unchanged product \(S(v/y_j)^2\).

Equation (21) is the polar coefficient of this two-row contribution. At deficit \(2\ell-2\), other Young classes of smaller frozen-root nome order also contribute to the complete scalar residue. They have not been computed here. Equation (21) must not be called the complete fixed-deficit residue.

## Mark and boundary

The diagonal in (22) identifies the positions of two original roots. Both marks survive. The factor (16) restricts to \(e^{2\pi i\lambda(2\xi_v+\sum_j\xi_{y_j})}\), and the physical alphabet contains two copies of the full row. No physical slot has been removed.

Likewise, the delta part of a row–core term in (19) identifies one original core root with one original row anchor and gives that anchor two original Fourier marks. It exposes one additional core root and leaves a retained kernel of rank \(n-1\). The principal-value part is a Cauchy current on the same pair of original variables. Thus the first normal jet does not require a growing number of simultaneously exposed core roots.

For the actual permutation-invariant central chart, the principal-value operator admits an exact antisymmetrization. If \(v=e^{i\alpha}\), \(y=e^{i\gamma}\), then

$$
\operatorname{PV}\frac{v/y}{1-v/y}
=-\frac12+\frac{i}{2}\operatorname{PV}
\cot\frac{\alpha-\gamma}{2}.
\tag{23}
$$

The cotangent part paired with a physical amplitude \(F(v,y,\ldots)\) equals the ordinary integral with numerator

$$
\frac{i}{4}\cot\frac{\alpha-\gamma}{2}
\bigl[F(v,y,\ldots)-F(y,v,\ldots)\bigr].
\tag{24}
$$

The numerator vanishes on the diagonal. The swap preserves the original root chart, its faces, and (16). It does not exchange physical row roles inside one source value: the two terms in (24) are the two literal evaluations of the same physical amplitude. Factoring out the core kernel on the other \(n-1\) roots keeps that signed core intact.

On a compact central angular chart, (24) is bounded by one derivative in the angle-difference direction. That direction preserves the original trace, so it introduces no factor of \(\lambda\). This is a bounded normal current, rather than a claim that its partial root integral is holomorphic across an endpoint.

No endpoint path has been discarded. In (10), a contact in the interior of the arc has the displayed unit delta mass; at a boundary the inherited one-sided prescription fixes its boundary fraction. Integrating over the other original root retains the associated corner. Relative arcs can also leave logarithmic terms at the next order, for example from a shrinking difference interval near the corner of a two-root box. Such terms do not change the first-order coefficients (18)–(19), but they prevent an automatic claim that the entire relative period is meromorphic.

If the chosen representation has an \(h\)-dependent clipped chain \(\Omega(h)\), (19) acquires the literal additional face term

$$
\langle\partial_h\Omega(0),H_0\rangle.
\tag{25}
$$

This term belongs to the original completed current. It cannot be assigned to a derivative of a holomorphic source or omitted by using a fixed-arc model.

## Normal bound and remaining layer problem

For \(0<x<1\) and \(|z|=1\),

$$
|B_x(z)|\le x^{-1/2},\qquad
|Q_x(z)|\le x^{-1}.
\tag{26}
$$

Consequently the full singular normal multiplier in (17) has the bound

$$
\left|Q_x(v_1/v_2)\prod_{a,j}B_x(v_a/y_j)\right|
\le x^{-(n+1)}.
\tag{27}
$$

For \(h(n+1)\) bounded, this bound is uniform. The first current jet consists of one paired diagonal, \(2n\) one-sided Cauchy currents, and the literal first jet of \(H\). Equations (23)–(24) bound each Cauchy current by a first normal derivative after one core root is exposed. Thus the normal operator itself produces neither an extra inverse power of \(h\) nor a derivative order proportional to \(N\).

The bound (27) is a bound for the singular multiplier. Taking absolute values of the whole retained core would lose the required signed-core estimate; no such replacement is made here.

At the first pure-\(p\) wall, the theta spectator factors in \(H_0\) have the fixed central holomorphic neighborhood established in the first-nome note. The row–row regular factor still contains the off-diagonal theta contacts. At successive pure layers, additional spectator theta poles also enter the fixed source annulus.

The boundary-row source algebra can clear finitely many such poles with a Laurent polynomial, exposing a number of rows proportional to its degree. Its separate analytic-source hypothesis remains necessary: the cleared remainder must have a quantitative fixed-width holomorphic and Fourier norm, with the original physical source fields retained. A count of theta poles does not prove that hypothesis.

The present result therefore supplies the actual diagonal contact and the lower polar coefficient that a pointwise nome expansion misses. Uniform bounds for the remaining theta contact currents, their original-root endpoint completion, all lower Young contributions, and the sum over successive nome layers remain open.
