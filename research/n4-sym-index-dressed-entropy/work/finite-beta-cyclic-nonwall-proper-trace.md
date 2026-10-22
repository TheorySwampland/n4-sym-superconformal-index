# Proper trace of every nonwall cyclic family

Date: 2026-10-22. The actual source action, all-height nonwall Fourier spectrum, and resolved nonwall atlas give a uniform upper bound for the complete cyclic three-packet trace at every nonwall slope. At bounded height the grouping includes the precisely specified nearby three-torsion companion when necessary. In the deep cusp the continuous group is already separated from those companions.

This is a signed proper-group upper bound, with the determinant enhancement retained in its exponent. It is not a nonzero asymptotic or a bound on every Bethe component. The new deduction and its companion inputs await independent review.

## Statement

Use

$$
N=3k,\qquad
H_{k,s}=\left\langle\frac{\tau+s}{k}\right\rangle,\qquad
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
\beta=\frac{\pi}{\sqrt{15}},\qquad
\delta_k=\frac{\beta}{9k^2}.
\tag{1}
$$

Choose the shortest quotient period as in [the uniform source action](finite-beta-cyclic-source-height.md):

$$
\omega=\frac{w}{k},\qquad
w=m\tau+r,\qquad m>0,\qquad r\equiv ms\pmod k,
$$
$$
R=|w|^2,\qquad x=\operatorname{Re}w,\qquad
H=\frac{k\,\operatorname{Im}\tau}{R}.
\tag{2}
$$

Assume \(5\nmid m\). Let \(H_*\) be a sufficiently large fixed height for the nonwall cusp atlas. For \(H\le H_*\), use the complete group \(\mathcal G_{k,s}\) of [the thick grouped theorem](finite-beta-cyclic-thick-grouped-trace.md), with its explicit \(k^{-A}\) merger windows. For \(H\ge H_*\), let \(\mathcal G_{k,s}\) be the complete continuous packet group, including its physical zero and pole bases and its complete coincident-packet orbit. The threshold can be chosen so that the definitions agree in their overlap: the deep atlas excludes both critical coalescences.

Then, uniformly over all these nonwall slopes and all sufficiently large \(k\),

$$
\boxed{
\left|\mathcal I_{3k}(\mathcal G_{k,s})\right|
\le
\exp\!\left[9k^2\,\mathcal R_{m,r}
+O(k\log(k+1))\right],
}
\tag{3}
$$

where

$$
\boxed{
\mathcal R_{m,r}=
\begin{cases}
-\dfrac{\beta(15R+x)}{1125R^2},&m\equiv1\pmod5,\\[6pt]
-\dfrac{7\beta(5R-x)}{1125R^2},&m\equiv2\pmod5,\\[6pt]
-\dfrac{7\beta(5R+x)}{1125R^2},&m\equiv3\pmod5,\\[6pt]
-\dfrac{\beta(15R-x)}{1125R^2},&m\equiv4\pmod5.
\end{cases}
}
\tag{4}
$$

Every displayed rate is negative. In particular,

$$
\boxed{
\left|\mathcal I_{3k}(\mathcal G_{k,s})\right|
\le \exp[-\gamma kH+O(k\log(k+1))],
\qquad
\gamma=\frac{2\pi}{125}(15-\sqrt{15})>0.
}
\tag{5}
$$

The weaker uniform bound is \(\exp[O(k\log k)]\). For a fixed cusp vector \(w\), (3) retains its strictly negative quadratic rate. For a sequence with \(|w|\to\infty\), the rate in (4) tends to zero from below; no fixed negative quadratic gap is asserted for all slopes simultaneously.

## Exact scalar before the trace

The full source and nonzero-mode determinant have the exact restrictions

$$
\mathcal W_{3k}|_C=K_{k,s}F(\lambda)^k,\qquad
\Delta_{k,s}|_C=C_{\perp,k,s}F(\lambda)^{k-1},
\qquad F(\lambda)=\frac{(\lambda+1)^2}{\lambda}.
\tag{6}
$$

Their constants retain the complex phase. In the actual center coordinates, the regular-factor source is

$$
\Omega^{\mathrm{red}}
=\frac{k\mathcal W_{3k}}{\Delta_{k,s}}\,
d\log x_1\wedge d\log x_2,\qquad
B_{k,s}=\frac{kK_{k,s}}{C_{\perp,k,s}}.
\tag{7}
$$

The exact [source theorem](finite-beta-cyclic-source-height.md) and [physical nonwall spectrum](finite-beta-cyclic-nonwall-spectrum.md) give

$$
\log|K_{k,s}|=9k^2\mathcal A_{m,r}+O(k\log k),
\tag{8}
$$
$$
\log|C_{\perp,k,s}|
=-\frac{\pi\,\operatorname{Im}\tau\,\kappa_m}{R}k^2
+O(k\log k),
\qquad
\kappa_m=
\begin{cases}
2/5,&m\equiv\pm1\pmod5,\\
0,&m\equiv\pm2\pmod5.
\end{cases}
\tag{9}
$$

Thus

$$
\boxed{
\log|B_{k,s}|=9k^2
\left(\mathcal A_{m,r}+\frac{\beta\kappa_m}{18R}\right)
+O(k\log k)
=9k^2\mathcal R_{m,r}+O(k\log k).
}
\tag{10}
$$

The soft-spectrum term in (9) is of quadratic size at a fixed cusp. It has been subtracted exactly once in (10). It must not be introduced a second time by multiplying norms of all the inverse Fourier blocks.

For a fixed bounded height \(H\le H_*\), one has \(R\asymp k\). Hence \(9k^2\mathcal R_{m,r}=O(k)\). The thick theorem's bound \(\exp[O(k\log k)]\) therefore already implies (3) in that region. It remains to control the completed trace at \(H\ge H_*\) relative to the actual scalar \(B_{k,s}\).

## Deep marked chart

The [nonwall curve atlas](finite-beta-cyclic-nonwall-curve-atlas.md) uses

$$
P=T^5,\qquad
A=T^\nu u,\qquad \nu\in\{1,2\},\qquad
u=e^\eta,\qquad \eta=-\frac{\beta}{18kw}.
\tag{11}
$$

The root \(T\) and every fractional power use the actual flavor lift. The other two nonwall radial classes are obtained by the exact flavor inversion and period shift. In particular, these are the physical balanced parameters, with arbitrary complex phases retained. The estimates are uniform in those phases and in \(u=1+O(k^{-1})\).

The six branch values have spherical separation at least \(\exp(-C H)\). The ordinary branch points remain separate from the physical bases in their prescribed scaled charts; the zero and pole ramification points themselves are retained in those base charts. A simple inverse companion supplies a nonzero effective normal derivative at each ordinary branch point. The resulting complete resolved curve has a quantitative atlas whose coordinate and target transitions, inverses, and needed fixed derivatives cost at most

$$
k^C e^{CH}.
\tag{12}
$$

The radial-one chart has a low ordinary branch at size \(T\), its reciprocal high branch, and a neck pair separated at size \(T^{1/2}\). The radial-two chart has its low pair separated at size \(T^{3/2}\), with the reciprocal pair at the other end. These are actual all-phase branch estimates; a generic smoothness assertion does not supply (12).

At a zero base, if \(c_0\) is the double-zero coefficient and \(c_t\) the simple-pole coefficient of the dual multiplier, the balanced physical blowup uses \(g=c_0c_t\), with

$$
g=Tu(1+O(T))\quad(\nu=1),\qquad
g=1+O(T)\quad(\nu=2).
\tag{13}
$$

The scaling of the exceptional coordinate by this \(g\) is part of the atlas. It cannot be omitted in the radial-one family. The complete physical source has its pole canceled by the actual coordinate Jacobian. After the exact normal determinant product is retained, only the one residual two-dimensional scaling factor remains; no artificial factor \(g^{\pm k}\) is introduced.

The physical base and full pair-collision constructions are those of [base extension](finite-beta-packet-base-extension.md), [the full collision mode](finite-beta-packet-collision-full-mode.md), and [the quotient normal jet](finite-beta-packet-quotient-normal-jet.md). The atlas supplies their uniform estimates in the family (11).

## Full source and the finite jet

Only a fixed number of derivatives is required. In an ordinary residual chart, the two-equation class uses the source and its first normal derivative, the map's first two normal coefficients, and the period coordinates with their first derivatives. Reconstructing those coefficients through the physical base and pair quotient requires source derivatives through order four and target derivatives through order five in the original local pair variables. It suffices to take the atlas estimates at any fixed \(J\ge6\). No derivative order grows with \(k\).

The atlas bounds fixed-order logarithmic derivatives of the regularized physical source units and divided targets by \(k^{C_J}e^{C_JH}\). The individual spectral estimate is

$$
c\,k^3|w|^{-7}e^{-2\pi q_mH/5}
\le |c_{k,\chi}|
\le C\,k^3|w|^{-2}e^{-2\pi q_mH/5},
\tag{14}
$$
$$
q_m=1\ \text{for }m\equiv\pm1\pmod5,\qquad
q_m=0\ \text{for }m\equiv\pm2\pmod5.
$$

Together with the actual block entries and fixed-size adjugates, it gives (12) for the inverse block in every resolved chart. At a pair collision the divided block determinant contains the additional factor \(F_0(1)^2\), and the atlas retains

$$
F_0(1)=\omega^{-1}(1+O(T)).
\tag{15}
$$

Thus no hidden vanishing collision factor remains.

The absolute zeroth-order source size is fixed by (6)–(7). At an ordinary point it is \(B_{k,s}F\); at a base it is the actual regularization of this expression by the physical Jacobian; and at a pair collision it is the comparison coefficient of the complete weighted square quotient. That last comparison contains the known \(2^{k-1}\) labeled-branch factor from the quotient-normal-jet calculation. It is kept once in the chosen complete-orbit frame. The finite canonical trace and physical orbit normalization are the ones in [full class transport](finite-beta-packet-full-class-transport.md); no additional \(2^k\) is attached afterwards.

For the first normal jet one uses the actual formula

$$
\partial\log U
-\sum_{\chi\ne1}
\operatorname{tr}\!\left(
\overline M_\chi^{-1}\partial\overline M_\chi
\right).
\tag{16}
$$

Here \(U\) is the complete regularized physical source unit and \(\overline M_\chi\) is the appropriate ordinary, base, or divided collision block. The determinant product is already included in \(B_{k,s}\), so (16) is a sum of \(k-1\) fixed-size terms. At a zero, use the undivided holomorphic jet. The same procedure applies to the finite further derivatives needed for coordinate and target transitions.

At a pair collision, the punctured comparison uses the actual matrix \(M_\chi-LP_{\mathrm o}\) from the quotient-normal-jet identity. Its \(L\) vanishes only on the curve. Differentiation in (16) is performed before that restriction, so the off-curve correction and its first normal derivative remain present.

It follows that every normalized resolved two-dimensional chart has actual source coefficients

$$
\Omega^{\mathrm{red}}
=(\omega_0+h\omega_1+\cdots)\,dh\wedge dq,
\qquad
|\omega_0|+|\omega_1|
\le |B_{k,s}|\,\exp[C H+Ck\log(k+1)].
\tag{17}
$$

The \(O(k\log k)\) allowance includes only the retained fixed Fourier, target-frame, gauge, and complete-orbit comparison factors; the explicit \(2^{k-1}\) contributes \(O(k)\) within it. The \(e^{CH}\) allowance includes the geometric scales of the resolved cusp. Equation (17) is obtained from a normalized source value and its relative derivatives; it is not a product of estimates for \(k\) independent small determinants.

## Period and target transport

Use the actual logarithmic source unit

$$
u_\ell=\prod_{i=1}^{3k-1}\frac{\ell_i}{1-e^{\ell_i}}
=(-1)^{3k-1}
\left(1-\frac12\sum_i\ell_i+O(\ell^2)\right).
\tag{18}
$$

Every target-basis determinant and its first normal derivative is included with (18). The exact complementary Koszul comparison of [full class transport](finite-beta-packet-full-class-transport.md) transports every Dolbeault component, not only the source restriction. The needed fixed derivative bounds for these units follow from (12) and the polynomial number of original target entries.

In the original quotient basis \(1,\eta_s=(\tau+s)/k\), the packet source character is trivial on \(1\) and is the effective Bethe multiplier on \(\eta_s\). If the normalized quotient basis is

$$
\omega=m\eta_s-n,\qquad
\omega Z=a\eta_s+b,
\tag{19}
$$

the source characters are \(A_j^m\) and \(A_j^a\). The integers \(m,a\) are polynomially bounded in \(k\). The residual period coordinate is consequently

$$
r_j=m\rho_{1,j}+a\rho_{Z,j}.
\tag{20}
$$

The atlas supplies period and cutoff representatives with the bounds (12). Local period flattening in a collision chart is made with the exact homotopy

$$
\alpha(\rho+\sigma)-\alpha(\rho)
=D\!\left[
-\int_0^1(\sigma\cdot e)\alpha(\rho+t\sigma)\,dt
\right].
\tag{21}
$$

Its transition annulus lies in the full unramified normal neighborhood of the pair quotient; its inner region is the holomorphic quotient source. Thus the finite quotient has the complete physical period class, with the source and target units in (18), and the physical zero and pole bases are included as well.

After the regular directions have been eliminated, (18)–(21) involve only the residual two-equation class and its transported overlaps. There is no use of exterior powers of an exponentially large original inverse matrix to estimate the pairing. That would repeat a determinant cost already contained in (10).

## Complete pairing

On an ordinary normal chart write

$$
f_1=h,\qquad
f_2=h(\phi_0(q)+h\phi_1(q)+\cdots).
\tag{22}
$$

The explicit continuous Koszul representative is linear in \(\omega_0,\omega_1\), with a fixed number of factors consisting of \(\phi_0,\phi_1\), their first derivatives, and the period coefficients (20). Its metric denominators are powers of \(1+|\phi_0|^2\), bounded below by one. The base and collision charts carry exactly the transported source from the preceding section, and their overlap homotopies (21) have the same quantitative scale. Equations (12) and (17) bound every such local coefficient by

$$
|B_{k,s}|\,\exp[C H+Ck\log(k+1)].
\tag{23}
$$

Equivalently, one may use a compact collar on the resolved two-dimensional neighborhood and the full Koszul contraction

$$
s=\frac{\overline f_1e_1+\overline f_2e_2}
{|f_1|^2+|f_2|^2},
\qquad
\mathcal H=s-s\bar\partial s.
\tag{24}
$$

The normal-minor bounds in the deep atlas permit collar radii at least \(k^{-C}e^{-CH}\). They give the same estimate for the localized complete class \(\chi\alpha+(\bar\partial\chi)\mathcal H\alpha\). Its dimension and exterior degree are two. The number and area of normalized charts, and every fixed cutoff derivative, have logarithm \(O(H+\log k)\).

Thus, for the complete local packet orbit with the prescribed physical class,

$$
\boxed{
|\mathfrak T_{k,s}(\mathcal G_{k,s})|
\le |B_{k,s}|\,\exp[O(H+k\log(k+1))].
}
\tag{25}
$$

The shortest nonzero vector of the original fixed lattice has positive length, so \(H=O(k)\). The complete physical normalization

$$
\frac{(-1)^{3k-1}I_1^{3k-1}}{(3k)!}
\tag{26}
$$

and the complete labeling and center orbit change the logarithm by at most \(O(k\log k)\). Substituting (10) into (25) therefore proves (3) in the deep region. The bounded-height argument following (10) proves it in the remaining region.

## Negative height term

Since \(R=x^2+m^2(\operatorname{Im}\tau)^2\),

$$
\frac{|x|}{R}\le
\frac1{2m\operatorname{Im}\tau}
=\frac{\sqrt{15}}m.
\tag{27}
$$

For \(m\equiv1,4\pmod5\), the coefficient in (4) therefore obeys \(15\pm x/R\ge15-\sqrt{15}\). For \(m\equiv2,3\pmod5\), one has \(m\ge2\), and \(7(5\pm x/R)\ge7(5-\sqrt{15}/2)>15-\sqrt{15}\). Finally,

$$
\frac{\beta k^2}{125R}
=\frac{2\pi}{125}kH.
\tag{28}
$$

Equations (4), (27), and (28) prove (5). As a consistency check, \(m=1,r=1\) gives the already obtained slope-one rate \(-133\beta/7688\), while \(m=1,r=0\) gives the vertical rate \(-3\beta/8\).

## Sum over the nonwall family

The [group-disjointness calculation](finite-beta-cyclic-merged-group-disjointness.md) proves that the bounded-height merger groups are eventually disjoint. Its support argument also shows that distinct continuous cyclic packet groups cannot meet at any height once the actual uniform ramification theorem applies: a shared configuration would be an order-\(3k\) subgroup and hence a forbidden triple effective fiber. The same argument excludes a thick added companion from any other continuous cyclic group. Deep groups acquire no extra companions. Therefore the groups used in (3) are eventually disjoint across all nonwall slopes.

There are at most \(k\) actual slopes. Taking absolute values only after forming each complete signed group, (5) gives

$$
\boxed{
\left|
\mathcal I_{3k}\left(
\bigcup_{\substack{0\le s<k\\5\nmid m_s}}\mathcal G_{k,s}
\right)
\right|
\le \exp[O(k\log(k+1))].
}
\tag{29}
$$

The chosen shortest-vector convention in (2) fixes \(m_s\); each actual subgroup is counted once. Formula (29) is a bound on this disjoint complete union. It is not inferred from overlapping signed partial sums.

## Scope

The theorem retains the full signed source class, including its first normal jet, periods, target units, and complete base and collision groups. It covers all nonwall shortest-vector labels, including growing \(m,r\) and growing height. It does not cover the deep wall class \(5\mid m\). The bounded-height portion has the explicit merger specified in the thick theorem; separate estimates on nearly coalescing summands do not follow from (3). No statement about unrelated continuous Bethe structures or the full complementary trace is inferred from the cyclic-family union bound (29).
