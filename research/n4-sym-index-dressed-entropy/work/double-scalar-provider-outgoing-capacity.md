# Provider outgoing capacity

Date: 2026-10-20. This note gives exact capacity and normalization statements for the full outgoing auxiliary product current. For fixed, unanchored positive providers, the negative outgoing capacity is \(q\le 2p\). Its saturated coefficient has no inverse scalar-gap loss. After the positive root-capture periods are included, the actual capacity improves to \(q\le\lfloor3p/2\rfloor\), and the entire \(q=2p\) current vanishes for \(p>0\). A nonzero six-slot triangle realizes \(p=2,q=3\), so positive forks cannot be replaced by a matching rule.

The full pair kernel, the unchanged physical source, all original marks, and every contour boundary face remain present. The deduction awaits independent review. The product-contour geometry is the growing-\(p,q\) version of [deficit-three outgoing block](double-scalar-deficit-three-outgoing-block.md). This note supplies algebraic identities and capacity; the analytic norm of the general nonsaturated current is a separate argument.

## Full physical current

Let \(V=(v_1,\ldots,v_r)\) be the original roots, \(X=(x_1,\ldots,x_p)\) the positive providers and \(Y=(y_1,\ldots,y_q)\) the negative outgoing variables. Use

$$
Q(Z)=
\frac{(1-Z)(1-Z^{-1})(1-tuZ)(1-tu/Z)}
{(1-tZ)(1-uZ)(1-t/Z)(1-u/Z)},
\qquad
R_s=\operatorname*{Res}_{Z=s}Q(Z)\frac{dZ}{Z}.
\tag{1}
$$

The full auxiliary kernel is

$$
\begin{aligned}
K_{p,q\mid r}(X,Y;V)
={}&
\prod_{i<j}Q(x_i/x_j)
\prod_{\alpha<\beta}Q(y_\alpha/y_\beta)
\prod_{i,\alpha}Q(y_\alpha/x_i)\\
&\times
\prod_{i,j}Q(x_i/v_j)
\prod_{\alpha,j}Q(y_\alpha/v_j).
\end{aligned}
\tag{2}
$$

The original-original factor \(\mathscr Q_r(V)\) remains outside (2). With \(d\mu(z)=dz/(2\pi iz)\), the normalized auxiliary current is

$$
\mathcal J_{p,q}(V)
=\frac1{p!\,q!}
\int_{\Gamma_+^p\times(\Gamma_-^{\mathrm{out}})^q}
K_{p,q\mid r}(X,Y;V)
F_N(V,X,Y)\,d\mu(X)\,d\mu(Y).
\tag{3}
$$

The actual primitive coefficient, original-root normalization and abelian divisor multiply (3) unchanged. The source \(F_N=e^{R_N}B_N\), including its original collective statistic, is evaluated on all its original \(N\) physical slots. No factorization of this source is assumed.

Use the actual phase components and radial levels

$$
\begin{aligned}
D_+:\quad&
\left|\theta-\frac13\right|<L_0+E+\tau,
&\frac{3\delta}{4}<\varrho<\frac{5\delta}{4},\\
A_-:\quad&
\left|\theta-\frac23\right|<L_0+2E+2\tau,
&-\frac{\delta}{2}<\varrho<3\delta,
\end{aligned}
\tag{4}
$$

with \(\Gamma_+=\partial D_+\), \(\Gamma_-^{\mathrm{out}}=\partial A_-\), \(z=e^{\varrho+2\pi i\theta}\), and \(|t|=|u|=e^\delta\). Small radial perturbations preserve the same conclusions. The angular widths are small enough to keep the three phase components disjoint.

Then \(t\overline D_+,u\overline D_+\) lie strictly inside \(A_-\). The inverse original-root nodes \(v_j/t,v_j/u\), at radial level \(-\delta\), lie outside \(A_-\). The mixed product wall \(y=x/(tu)\), at radial levels between \(-5\delta/4\) and \(-3\delta/4\), also lies outside. Negative-negative and positive-positive scalar poles have the wrong phase for their respective product components.

Every contour in (3) is its complete four-sided boundary. No radial side or product corner is omitted in the identities below.

## Cauchy–Vandermonde identity

The pure mutual factor in the first line of (2) has an exact factorization that retains both same-phase Vandermonde zeros and the mixed product-wall zero. Put \(T=tu\), and define

$$
\begin{aligned}
h(a,b)&=
-\frac{(b-Ta)(a-Tb)}
{(b-ta)(b-ua)(a-tb)(a-ub)},\\
a(x,y)&=
\frac{T(x-y)^2(y-Tx)}
{(x-ty)(x-uy)}.
\end{aligned}
\tag{5}
$$

Then

$$
Q(a/b)=(a-b)^2h(a,b),
\qquad
Q(y/x)=
a(x,y)\frac{y-x/T}{(y-tx)(y-ux)}.
\tag{6}
$$

Consequently, with \(\Delta(X)=\prod_{i<j}(x_j-x_i)\),

$$
\boxed{
K_{p,q}^{\mathrm{mut}}
=A_{\mathrm{reg}}(X,Y)
\frac{\Delta(X)^2\Delta(Y)^2
\prod_{i,\alpha}(y_\alpha-x_i/T)}
{\prod_{i,\alpha}(y_\alpha-tx_i)(y_\alpha-ux_i)},
}
\tag{7}
$$

where

$$
A_{\mathrm{reg}}
=\prod_{i<j}h(x_i,x_j)
\prod_{\alpha<\beta}h(y_\alpha,y_\beta)
\prod_{i,\alpha}a(x_i,y_\alpha).
\tag{8}
$$

All denominators in (8) are separated by the phase components in (4). The mixed numerator \(\prod(y_\alpha-x_i/T)\) has not been discarded or inverted.

For completeness, let \(M_s^{p,q}\) have size \(\max(p,q)\). If \(q\ge p\), its first \(p\) rows are \((y_\alpha-sx_i)^{-1}\), followed by the monomial rows \(y_\alpha^k\), \(0\le k<q-p\). If \(p\ge q\), its first \(q\) columns are \((y_\alpha-sx_i)^{-1}\), followed by the monomial columns \((sx_i)^k\), \(0\le k<p-q\). The Cauchy–Vandermonde determinant formula gives

$$
\det M_t^{p,q}\det M_u^{p,q}
=T^{p(p-1)/2}
\frac{\Delta(X)^2\Delta(Y)^2}
{\prod_{i,\alpha}(y_\alpha-tx_i)(y_\alpha-ux_i)}.
\tag{9}
$$

The individual determinants have the same convention-dependent sign, which cancels in the product. Equation (9) follows by clearing the denominators: the remaining polynomial is alternating in each node set, its degree fixes the Vandermonde product, and the leading coefficient is the displayed scalar power. Thus (7) is an exact two-determinant identity at every \(p,q\), including \(q>p\). It is not a replacement of the full mixed pair kernel by its pole part.

## Fixed-provider subset and normalization

Fix generic providers \(X\in\Gamma_+^p\). The only negative poles in \(A_-\) are

$$
z_{i,s}=s x_i,\qquad i=1,\ldots,p,\quad s=t,u.
\tag{10}
$$

Define

$$
\begin{aligned}
P(X;V)&=
\prod_{i<j}Q(x_i/x_j)
\prod_{i,j}Q(x_i/v_j),\\
\rho_{i,s}(X;V)&=
R_s
\left(\prod_{j\ne i}Q(sx_i/x_j)\right)
\left(\prod_{j=1}^rQ(sx_i/v_j)\right).
\end{aligned}
\tag{11}
$$

The residue coefficient has sign \(+R_s\): \(y=sx_i\) is the forward scalar pole in the negative variable. There is no additional minus sign from a cycle subtraction in the outgoing annulus (3).

For any \(q\), the complete negative period is

$$
\boxed{
\begin{aligned}
&\frac1{q!}
\int_{(\Gamma_-^{\mathrm{out}})^q}
K_{p,q\mid r}(X,Y;V)F_N(V,X,Y)\,d\mu(Y)\\
&\quad=
P(X;V)
\sum_{\substack{A\subset\{1,\ldots,p\}\times\{t,u\}\\|A|=q}}
\left(\prod_{(i,s)\in A}\rho_{i,s}\right)
\left(\prod_{\{(i,s),(j,c)\}\subset A}
Q\!\left(\frac{s x_i}{c x_j}\right)\right)
F_N\!\left(V,X,(s x_i)_{(i,s)\in A}\right).
\end{aligned}
}
\tag{12}
$$

Each unordered pair is used once in the second product. The \(q!\) orders of each distinct subset cancel exactly the negative \(1/q!\). The positive \(1/p!\) in (3) remains outside this identity. No additional choice of distinguished auxiliary, colour assignment factorial or attachment multiplicity is introduced.

A repeated node has two scalar residues and the double zero of \(Q(y_\alpha/y_\beta)\), so its multiple residue is zero. Hence

$$
\boxed{q>2p\quad\Longrightarrow\quad
\text{the fixed-provider negative period is zero}.}
\tag{13}
$$

The full source stays inside each subset evaluation. The result is proved first at distinct nodes; the grouped contour period gives its continuation through colour and provider collisions. Repeating singular terms of (12) individually at a collision would not be that continuation.

## Unanchored saturation

At \(q=2p\), the subset in (12) contains every node. For each provider the internal three-slot activity is

$$
P_f=R_tR_uQ(t/u)
=-\frac{(t-1)^2(u-1)^2(tu^2-1)(t^2u-1)}
{(t-u^2)(t^2-u)(tu-1)^2}.
\tag{14}
$$

The full cross interaction of two saturated provider triples
\(\{x_i,tx_i,ux_i\}\), \(\{x_j,tx_j,ux_j\}\) is

$$
\begin{aligned}
K_{ff}(Z)
&=\prod_{\alpha,\beta\in\{1,t,u\}}Q(\alpha Z/\beta)\\
&=
Q(Z)^3Q(tZ)Q(uZ)Q(Z/t)Q(Z/u)
Q(tZ/u)Q(uZ/t).
\end{aligned}
\tag{15}
$$

Exact cancellation gives

$$
\boxed{
K_{ff}(Z)=
-\frac{
(tu-Z)(tu^2-Z)(t^2u-Z)(Z-1)^2
(Ztu-1)(Ztu^2-1)(Zt^2u-1)}
{
(t-Z)(u-Z)(Zt-1)(Zt-u^2)(Zt^2-u)
(t^2-Zu)(Zu-1)(t-Zu^2)
}.
}
\tag{16}
$$

Every denominator in (16) stays away from \(Z\approx1\) in the actual provider phase component, uniformly through \(t=u\) and \(\delta\downarrow0\). The double provider zero \((Z-1)^2\) survives. The full pure-mutual saturation coefficient is therefore

$$
P_f^p\prod_{i<j}K_{ff}(x_i/x_j),
\tag{17}
$$

with no inverse scalar-gap or colour-gap power. On a fixed sufficiently small phase component its modulus is at most \(C^{p^2+p}\). This statement concerns the pure mutual coefficient; it does not absorb the original-root factors into a bounded source.

Let

$$
S(Z)=Q(Z)Q(tZ)Q(uZ).
\tag{18}
$$

Restoring those original-root factors, the exact saturated negative period is

$$
\boxed{
\begin{aligned}
&\frac1{(2p)!}
\int_{(\Gamma_-^{\mathrm{out}})^{2p}}
K_{p,2p\mid r}(X,Y;V)F_N(V,X,Y)\,d\mu(Y)\\
&\quad=
P_f^p
\prod_{i<j}K_{ff}(x_i/x_j)
\prod_{i,j}S(x_i/v_j)\,
F_N(V,X,tX,uX).
\end{aligned}
}
\tag{19}
$$

This includes every slot and every pair interaction of the saturated configuration.

## Saturated current vanishes

The two forward poles \(Z=t,u\) cancel in \(S(Z)\). Its only positive-phase poles are

$$
Z=t^{-2},\qquad (tu)^{-1},\qquad u^{-2},
\tag{20}
$$

at radial level \(-2\delta\); its additional poles \(Z=t/u,u/t\) have original-root phase. Thus \(S(x_i/v_j)\) has no pole inside \(D_+\). These exterior poles can approach the contour as \(\delta\) decreases, so no regulator-uniform pointwise bound on the original-root product is asserted.

By (16), \(K_{ff}(x_i/x_j)\) has no provider-pair pole in \(D_+^p\). The unchanged physical source in (19), evaluated at \(X,tX,uX\), is holomorphic on this product inside the original source tube. Therefore (19) is holomorphic in every positive variable throughout its actual contour interior. Applying the complete positive periods yields

$$
\boxed{p>0\quad\Longrightarrow\quad
\mathcal J_{p,2p}(V)=0.}
\tag{21}
$$

This is an identity for the actual full source current. It uses all four sides of each \(\Gamma_+\); deleting an angular side would not justify the contour vanishing. It requires no pointwise estimate of the nearby exterior poles in (20).

## Actual capacity after positive capture

There is a stronger capacity bound obtained by integrating the positive variables first. On the product boundaries (4), their only poles are the original-root forward nodes \(tv_j,uv_j\). Repeating a positive node vanishes by the positive-positive double zero. For generic original roots, a surviving positive attachment therefore chooses at most the two colours at each root.

Let \(f\) be the number of original roots supporting both positive colours, and let \(s\) be the number supporting one. Then

$$
p=s+2f.
\tag{22}
$$

The negative factor contributed by one root with positive occupancy \(A\subset\{t,u\}\) is

$$
G_A(Z)=Q(Z)\prod_{b\in A}Q(Z/b),
\qquad Z=y/v.
\tag{23}
$$

Its outgoing pole count in \(A_-\) is exact:

| Positive occupancy at \(v\) | Outgoing negative node | Count |
| --- | --- | --- |
| None | None | \(0\) |
| \(tv\) only | \(t^2v\) | \(1\) |
| \(uv\) only | \(u^2v\) | \(1\) |
| \(tv,uv\) | \(t^2v,tuv,u^2v\) | \(3\) |

For a single positive \(tv\), the possible wrong-colour node \(tuv\) is canceled by the wheel zero \(Q(tu)\) from the original root. For a positive fork, two scalar poles meet that one zero, leaving the mixed node \(tuv\) as a genuine simple pole. Inverse original-root poles remain below the annulus.

Thus a positive attachment with \(f\) forks supplies exactly

$$
s+3f=p+f
\tag{24}
$$

generic outgoing nodes. Negative-negative double zeros still prohibit repeats. Summing all positive attachments gives the actual full-current vanishing

$$
\boxed{
q>\left\lfloor\frac{3p}{2}\right\rfloor
\quad\Longrightarrow\quad
\mathcal J_{p,q}(V)=0.
}
\tag{25}
$$

Also \(\mathcal J_{p,q}=0\) if \(p>2r\). Both conclusions are identities of grouped periods and extend through collisions while the product-boundary prescription remains valid. The proof keeps all root-negative factors in (23); dropping them would miss the wrong-colour zero and would give only the weaker \(2p\) bound.

## Sharp fork witness

The smallest branch beyond the matching count is \(p=2,q=3\) at one original root:

$$
\{v;\ tv,uv;\ t^2v,tuv,u^2v\}.
\tag{26}
$$

The positive \(1/2!\) gives \(P_f\). Its full negative factor is

$$
Q(Z)Q(Z/t)Q(Z/u)=S(1/Z).
\tag{27}
$$

If \(r_{20},r_{11},r_{02}\) are the logarithmic residues of \(S\) at \(t^{-2},(tu)^{-1},u^{-2}\), inversion gives outgoing residues \(-r_{20},-r_{11},-r_{02}\). The negative \(1/3!\) is canceled by the six orders of the distinct three-node set. Including all negative pair factors, the exact branch coefficient is

$$
\mathcal A_{\triangle}^{+}
=-P_f r_{20}r_{11}r_{02}
Q(t/u)^2Q((t/u)^2).
\tag{28}
$$

Equivalently,

$$
\boxed{
\mathcal A_{\triangle}^{+}
=-
\frac{
(t-1)^5(t+1)(u-1)^5(u+1)(tu+1)
(tu^2-1)(tu^3-1)(t^2u-1)(t^3u-1)}
{
(t-u^2)^2(t^2-u)^2(t^2-u^3)(t^3-u^2)(tu-1)^3
}.
}
\tag{29}
$$

Its source is exactly \(F_N(V,tv,uv,t^2v,tuv,u^2v)\), with the remaining physical slots retained. The coefficient is generically nonzero, has no colour-gap pole, and has no inverse scalar-gap loss near the cubic phase. This is the mirror of the inverse triangle in [two-inverse outgoing pool](double-scalar-two-inverse-outgoing-pool.md).

Several such fork branches on generic distinct original roots realize the node count \(p=2k,\ q=3k\); an additional single-colour axis realizes \(p=2k+1,\ q=3k+1\). Their mutual full \(Q\) factors remain present and are generically nonzero. This establishes sharpness of the algebraic capacity mechanism. It does not claim that a particular subsequent signed original-root integral is nonzero.

## Original mark and face

The original real Fourier factor is unchanged:

$$
\exp\!\left(2\pi i\lambda\sum_{j=1}^r\xi_j\right),
\qquad v_j=e^{2\pi i\xi_j}.
\tag{30}
$$

The providers and outgoing variables remain auxiliary physical slots; none is added to this trace. Identities (12), (19), (21) and (25) may be inserted into the original real-root pairing at fixed \(\lambda\), with the original coarea, hard endpoint domain and full source.

All outer and inner arcs, radial sides, and their product intersections are included in (3). At finite positive regulator the clear product boundaries justify either order of integration. Shared provider nodes and squares are taken as grouped contour limits, so their faces and source evaluations are not lost. The general current with \(q\le\lfloor3p/2\rfloor\) can still be dense; its quantitative signed-core norm is not established by capacity alone.
