# Outgoing packet defect

Date: 2026-10-20. This note gives an exact finite packet expansion for the complete outgoing product current, then localizes a deficit from the maximum outgoing capacity to a small residual packet population. It also records every central zero and pole of a complete triangle against any residual packet. These are algebraic reductions of the full physical current. They do not by themselves prove the norm of its signed original-root integral. The deduction awaits independent review.

The starting current, contour geometry, original source and normalization are those of [provider outgoing capacity](double-scalar-provider-outgoing-capacity.md). The even maximum-capacity sector and its complete triangle factors are also developed in [outgoing top triangle](double-scalar-outgoing-top-triangle.md).

## Complete packet expansion

Write

$$
Q(Z)=\frac{(1-Z)(1-Z^{-1})(1-tuZ)(1-tu/Z)}{(1-tZ)(1-uZ)(1-t/Z)(1-u/Z)},
\qquad
R_s=\operatorname*{Res}_{Z=s}Q(Z)\frac{dZ}{Z}.
\tag{1}
$$

An original root can carry a positive set \(A\subset\{t,u\}\). Its available outgoing negative set is

$$
\mathcal B_\varnothing=\varnothing,
\qquad
\mathcal B_{\{t\}}=\{t^2\},
\qquad
\mathcal B_{\{u\}}=\{u^2\},
\qquad
\mathcal B_{\{t,u\}}=\{t^2,tu,u^2\}.
\tag{2}
$$

A packet type is \(P=(A,B)\), with \(B\subset\mathcal B_A\), and its physical content set is

$$
C(P)=\{1\}\cup A\cup B.
\tag{3}
$$

There are exactly thirteen types: one bare root, four types with one positive colour and an optional same-colour outgoing child, and eight fork types. The complete triangle is

$$
\Delta=(\{t,u\},\{t^2,tu,u^2\}),
\qquad
C(\Delta)=\{1,t,u,t^2,tu,u^2\}.
\tag{4}
$$

For generic parameters define

$$
\begin{aligned}
G_A(Z)&=Q(Z)\prod_{a\in A}Q(Z/a),\\
r_b(A)&=\operatorname*{Res}_{Z=b}G_A(Z)\frac{dZ}{Z},\\
a_P&=\left[\prod_{a\in A}R_a\prod_{\{a,a'\}\subset A}Q(a/a')\right]
\left[\prod_{b\in B}r_b(A)\prod_{\{b,b'\}\subset B}Q(b/b')\right],\\
K_{P,P'}(U)&=\prod_{c\in C(P)}\prod_{c'\in C(P')}Q(Uc/c').
\end{aligned}
\tag{5}
$$

The unordered products in (5) are unambiguous because \(Q(Z)=Q(Z^{-1})\). In particular, \(a_{\varnothing,\varnothing}=1\), the positive fork coefficient is \(R_tR_uQ(t/u)\), and the triangle coefficient is the full six-slot activity of the linked notes.

Let \(V=(v_1,\ldots,v_r)\) be the original roots. For a packet assignment \(\pi=(P_1,\ldots,P_r)\), put

$$
|\pi|_+=\sum_i|A_i|,
\qquad
|\pi|_-=\sum_i|B_i|.
\tag{6}
$$

Then the original-original factor times the normalized auxiliary current has the exact expansion

$$
\boxed{
\mathscr Q_r(V)\,\mathcal J_{p,q}(V)
=
\sum_{\substack{\pi:\ |\pi|_+=p\\ |\pi|_-=q}}
\left(\prod_i a_{P_i}\right)
\left(\prod_{i<j}K_{P_i,P_j}(v_i/v_j)\right)
F_N\!\left(V;\{a v_i:a\in A_i\};\{b v_i:b\in B_i\}\right).
}
\tag{7}
$$

Every physical slot of \(F_N=e^{R_N}B_N\), including its original collective statistic, remains present. The physical source is symmetric in each auxiliary list; equivalently, one can first apply precisely the auxiliary symmetrizations already implemented by the normalized current. No product decomposition of \(F_N\) is used.

To obtain (7), integrate the positive variables first. Their only enclosed poles are \(tv_i,uv_i\), and their pair double zeros prohibit repeated nodes. At each root the complete negative factor is \(G_{A_i}(y/v_i)\). The wheel zero removes the wrong-colour node of a single positive attachment and leaves exactly (2). The negative pair double zeros again prohibit repeats. The \(p!\) positive orders and \(q!\) negative orders cancel the two normalizing factorials. Factoring the physical pair kernel into interactions internal to a packet and interactions between packets gives exactly (5) and (7), with no extra factorial.

Equation (7) initially holds when all relevant nodes are distinct. Its continuation is the grouped product-contour current. Individual summands are not assigned independent prescriptions at coincident colour or root nodes.

## Capacity defect

Write

$$
p=2k+\varepsilon,
\qquad
q=3k+\varepsilon-d,
\qquad
\varepsilon\in\{0,1\},
\qquad
0\le d\le k.
\tag{8}
$$

Thus \(d\) is the deficit from \(\lfloor3p/2\rfloor\). Suppose a surviving assignment has \(f=k-a\) positive forks. The number of single-positive roots is \(2a+\varepsilon\). Its full outgoing pool has size

$$
3f+(2a+\varepsilon)=3k+\varepsilon-a,
\tag{9}
$$

so exactly \(h=d-a\) pool nodes are absent and \(0\le a\le d\). Every incomplete fork consumes at least one of these missing nodes. Consequently the number \(m(\pi)\) of complete triangle packets obeys

$$
\boxed{m(\pi)\ge f-h=k-d.}
\tag{10}
$$

Peeling any \(L=k-d\) of those triangles leaves the exact residual auxiliary count

$$
\boxed{p_{\mathrm{def}}=q_{\mathrm{def}}=2d+\varepsilon.}
\tag{11}
$$

In particular, at most \(2d+\varepsilon\) remaining roots carry positive auxiliaries, and those roots together with their auxiliaries contain at most \(6d+3\varepsilon\) physical slots. The remaining bare original roots are still present and can be numerous.

There is a simple exact way to choose the peeled triangles without overcounting. If \(W(\pi)\) denotes a complete summand in (7), and \(T(\pi)\) its triangle-anchor set, then

$$
\sum_\pi W(\pi)
=
\sum_{\substack{I\subset\{1,\ldots,r\}\\|I|=L}}
\sum_{\pi:\ I\subset T(\pi)}
\binom{m(\pi)}{L}^{-1}W(\pi).
\tag{12}
$$

This is a packet identity with the original grouped-contour continuation. It is not an identification of the inner sum with an unrestricted auxiliary product contour in a source that has already been fused: such a contour can acquire additional poles from the inserted triangles. That distinction matters for any subsequent norm estimate.

For \(d=0\) and even \(p\), every occupied packet is a complete triangle. For \(d=0\) and odd \(p\), the residual auxiliary count is \((1,1)\), and the residual packet is one of the two complete length-three axes \(\{1,t,t^2\}\), \(\{1,u,u^2\}\). For fixed \(d\), all departures from complete triangles occupy only \(O(d+1)\) roots.

## Central divisor

Assume \(t,u=\omega e^{\delta+iO(\beta)}\), \(\omega=e^{2\pi i/3}\), and that all original roots belong to the common small phase-zero arc. The detunings may have general size \(O(\beta)\); they are not restricted to \(O(\delta)\). For a monomial \(z=t^a u^b\), call its divisor central if \(a+b\equiv0\pmod3\). The other divisors remain in the two other phase components and form a holomorphic unit bounded above and below on a sufficiently small fixed phase-zero neighbourhood.

Use

$$
c=t^2u,
\qquad e=tu^2,
\qquad z=u/t.
\tag{13}
$$

The table lists the complete central divisor of \(K_{\Delta,P}(U)\). Entries are roots in the variable \(U\), counted with multiplicity. The abbreviation \(Z_\mathrm f\) denotes the four zeros \(\{c^{-1},e^{-1},c,e\}\); a repeated entry is a repeated factor.

| Packet content \(C(P)\) | Central zero | Central pole |
| --- | --- | --- |
| \(\{1\}\) | \(1\) | \(t^{-3},c^{-1},e^{-1},u^{-3}\) |
| \(\{1,t\}\) | \(c\) | \(t^{-3},z,z^{-1},z^{-2}\) |
| \(\{1,u\}\) | \(e\) | \(u^{-3},z^2,z,z^{-1}\) |
| \(\{1,t,t^2\}\) | \(1,c\) | \(t^{-3},z\) |
| \(\{1,u,u^2\}\) | \(1,e\) | \(u^{-3},z^{-1}\) |
| \(\{1,t,u\}\) | \(Z_\mathrm f\) | \(z^2,z,z,1,z^{-1},z^{-1},z^{-2}\) |
| \(\{1,t,u,t^2\}\) | \(Z_\mathrm f\) | \(z^2,z,z,z^{-1}\) |
| \(\{1,t,u,tu\}\) | \(Z_\mathrm f\) | \(z^2,z,z^{-1},z^{-2}\) |
| \(\{1,t,u,u^2\}\) | \(Z_\mathrm f\) | \(z,z^{-1},z^{-1},z^{-2}\) |
| \(\{1,t,u,t^2,tu\}\) | \(1,Z_\mathrm f\) | \(z^2,z\) |
| \(\{1,t,u,t^2,u^2\}\) | \(1,Z_\mathrm f\) | \(z,z^{-1}\) |
| \(\{1,t,u,tu,u^2\}\) | \(1,Z_\mathrm f\) | \(z^{-1},z^{-2}\) |
| \(C(\Delta)\) | \(1,1,Z_\mathrm f\) | None |

The table follows directly from the divisor of (1),

$$
D_Q=2[1]+[tu]+[(tu)^{-1}]-[t]-[u]-[t^{-1}]-[u^{-1}],
\tag{14}
$$

and the exact translated sum

$$
D_{\Delta,P}
=\sum_{a\in C(\Delta)}\sum_{b\in C(P)}(b/a)D_Q.
\tag{15}
$$

This supplies a short reproducible derivation without expanding a large rational numerator.

Several features are useful for a subsequent signed-period argument.

* A triangle against a triangle has no central poles, but has six central zeros. Its central factor is proportional to

    $$
    (U-1)^2(e-U)(c-U)(Ue-1)(Uc-1).
    \tag{16}
    $$

    The four shifted zeros must be retained alongside the double zero at \(U=1\).

* A triangle against any other packet has at most seven central poles. Its nonzero radial-degree poles are among \(t^{-3},c^{-1},e^{-1},u^{-3}\), all at radial level \(-3\delta\). There are no radial-degree \(+3\) poles in this orientation.

* The remaining poles lie at \(z^j\), \(-2\le j\le2\), on the original-root radial circle. These are colour or root collision poles of the packet decomposition. For example, a triangle against a length-three \(t\)-axis retains the pole \(U=u/t\). Thus the odd maximum-capacity sector cannot be bounded term by term merely by quoting triangle-triangle regularity.

For fixed finite positive \(\delta\), the original product contour is holomorphic as the original roots pass through those degree-zero collision divisors within a small common radial tube. Every original-root forward node remains in the positive domain, every original-root inverse node remains outside the outgoing negative annulus, and the product boundaries retain their guards. Consequently the degree-zero packet poles cancel in the complete sum (7), acting on the full analytic source. A selected summand, or an arbitrary incomplete grouping in (12), need not exhibit that cancellation. This observation proves removability in the complete operator; it does not provide a quantitative bound for its derivatives or endpoint traces.

## Quantitative scope

Let \(L=k-d\) triangles be peeled as in (12). Their mutual interaction has no central denominator. Their interaction with the at most \(2d+\varepsilon\) occupied residual roots has at most

$$
7L(2d+\varepsilon)
\tag{17}
$$

central denominator factors before grouping. Interactions internal to those residual packets involve only \(O((d+1)^2)\) packet pairs. Therefore the possible quadratic-in-\(k\) polar complexity of the occupied packet population is absent near capacity; the occupied defect interaction has complexity \(O(k(d+1)+(d+1)^2)\).

The interaction with the many bare original roots remains the full triangle-spectator factor from the first table row. There are four one-sided cubic return poles per such pair, together with its central zero. The triangle-triangle shifted zeros in (16), the bare-root pair zeros, and every original-root source coupling remain available in that joint kernel. Taking absolute values of the triangle-spectator denominators before using those zeros would restore an unjustified dense loss. Hence (17) is a reduction of the defect complexity, not a bound for the signed physical current.

The original real Fourier factor, coarea normalization, abelian divisor, hard endpoint domain and original-root mark are unchanged. Auxiliary slots are never added to the Fourier trace. All outer arcs, inner arcs, radial sides and their product intersections are inherited from the exact product contour preceding (7). No endpoint face is removed by the packet expansion or the capacity argument.
