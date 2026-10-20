# Neutral reduction of the completed forward wall

Date: 2026-10-20. The complete compact attached current has an exact forward-wall representation that preserves the one-third far-slot support before any neutral auxiliary is eliminated. It uses at most two radial walls. Every neutral auxiliary can then be integrated onto the finite pole pool of the far auxiliary slots, without marking an additional original root. The generic resulting current has at most \(D\) marked roots and retains the full kernel on at most \(2D\) exceptional physical slots, with the original real trace and physical source. This supplies neutral-slot bookkeeping for the actual completed current. It does not bound the dense mixed far-slot current. The new deduction awaits independent review.

The input identities are [sector support](double-scalar-sector-support.md) and the [growing forward-wall subset current](double-scalar-growing-wall-subset.md). The broader relative-chain construction in [inner-wall current](double-scalar-inner-wall-current.md) preserves the same physical support, but allows more radial continuation events. Here a common outward translation gives a direct two-wall version and makes the absence of additional neutral root marks explicit.

## Sector path

Let \(r=N-D\), with original compact roots

\[
v_i=e^{2\pi i(c+\xi_i)},\qquad
\xi_i\in[-L,L],\qquad \sum_{i=1}^r\xi_i=0.
\tag{1}
\]

At fixed common mean, rotate \(c\) to zero for the following pointwise construction. The full physical source is \(F=e^{R_N}B_N\), or another symmetric holomorphic source on the same physical product annulus. The collective insertion remains part of \(F\); no factorization of the source is assumed.

Take the guarded annular radii and common translation of the growing-wall note:

\[
A_{j,h}=C_{e^hR_j}-C_{e^hb},\qquad
0\le h\le H,\qquad
e^Hb>\max(|t|,|u|).
\tag{2}
\]

All translated radii remain in a fixed spare fraction of the physical source annulus. The only possible root crossings are the forward walls

\[
h_s=\log(|s|/b),\qquad s=t,u.
\tag{3}
\]

Choose the label-dependent angular cuts of the sector-support theorem. Their common central wedge \(U\) contains the original root chart and obeys

\[
sU\cap U=\varnothing,\qquad
ss'U\cap U=\varnothing,
\qquad s,s'\in\{t,u\}.
\tag{4}
\]

For every level and every label,

\[
A_{j,h}=\partial U_{j,h}+\partial H_{j,h},
\tag{5}
\]

where \(H\) denotes the complementary angular sector. These are complete sector boundaries, including both radial side faces. Equation (5) is a chain identity at every \(h\). Its cuts are held fixed while all radii are multiplied by \(e^h\).

Expand the complete normalized polynomial \(P_D/D!\) using (5). Denote a labeled sector-product term by \(\omega\), its coefficient by \(a_\omega\), and its number of complementary labels by \(k(\omega)\). Its remaining \(\ell=D-k\) labels are central. The initial normalized coefficient mass is at most \(4^D\), as in the sector-support note.

At generic parameters, the boundary intersections have the locally integrable star form established there. Under the simultaneous radial motion, every auxiliary ratio is unchanged. Thus the auxiliary-pair polar arrangement has the same pullback throughout the motion; it produces no additional crossing wall. The radial faces have fixed angles separated from all forward and inverse root angles. The only root-pole crossings are consequently (3), on the inner complementary arcs.

This statement uses the whole sector boundary and simultaneous motion. It does not assert that an open angular arc can be translated independently without its side faces.

## Support before the jump

For every \(h\) away from a root wall, fix the \(k\) complementary auxiliary coordinates. A central variable has no pole from another central variable or an original root. Its possible poles are

\[
sy_b,\quad y_b/s,\qquad
s=t,u,\qquad 1\le b\le k.
\tag{6}
\]

By (4), at most two candidates from a given \(y_b\) belong to the common central wedge. The common pole pool therefore has cardinality at most \(2k\), counted with multiplicity. The quadratic zero \(Q(x/x')\) at coincident central variables gives the finite capacity

\[
\ell>2k
\quad\Longrightarrow\quad
\mathcal A_{\omega,h}[F](V)=0.
\tag{7}
\]

The proof is the same source-retaining residue argument as for sector support; it works for the full coupled \(F\). The forward root poles at a wall are outside \(U\), so (7) holds for both one-sided limits as well. Hence the entire wall jump of every forbidden profile vanishes.

At \(h=H\), the unanchored positive-deficit polynomial identity kills the complete sum, because all root poles lie below the inner circle. It need not kill each allowed sector profile separately. Telescoping only the complete sum and then using (7) yields

\[
\boxed{
\mathcal A_{D,0}[F](V)
=-\sum_{\text{at most two walls }w}
\ \sum_{\omega:\,k(\omega)\ge\lceil D/3\rceil}
a_\omega\,\Delta_w\mathcal A_\omega[F](V).
}
\tag{8}
\]

This is a pointwise identity in the original roots. Their common-mean integral, affine trace, and compact endpoint constraints can therefore be applied after (8). For the ratio-invariant physical source, it is another expansion of the same compact functional represented by the completed closed-mean current.

The support in (8) is stronger than an inference from a captured content depth: every one of its \(k\) complementary labels is an original physical auxiliary coordinate whose angle stays outside the central wedge throughout the continuation.

## Thin-wall capture and neutral elimination

Take a sufficiently thin step across one wall. A complementary sector boundary changes by minus the positive loops about the forward nodes that it encloses. A central boundary encloses no such node and has no root jump. The product difference for a term \(\omega\) is the exact finite sum over nonempty subsets of its complementary inner-boundary occurrences. No first-order contraction is substituted for this finite jump.

A captured auxiliary takes a forward node

\[
p_\alpha=s_\alpha v_{i_\alpha},\qquad
s_\alpha\in\{t,u\}.
\tag{9}
\]

Repeated capture of the same generic node vanishes by the quadratic auxiliary diagonal zero. Different colors at the same original root remain allowed. If \(j\) physical auxiliaries are captured and \(q\) distinct original roots are used, then

\[
q\le j\le k\le D.
\tag{10}
\]

Every captured coordinate in (9) is still a complementary physical slot. The remaining boundaries inherit the actual pre-wall prescription of this thin step. Replacing them by the initial inner circles through a wide-annulus shortcut is not valid; the extra inverse nodes described in the growing-wall note remain part of the inherited current.

Now fix all \(k\) complementary physical slots, both the \(j\) captured slots and the \(k-j\) free ones. Integrate the \(\ell\) central auxiliaries on their closed central sector boundaries. Their pole pool is still precisely a subset of (6), with at most \(2k\) candidates. In particular, a captured complementary slot \(p=sv_i\) may supply \(p/t\) or \(p/u\), but these depend only on its already marked anchor \(v_i\). No central-original-root pole appears.

At generic distinct nodes, the central period is a sum over injective assignments

\[
\iota:\{1,\ldots,\ell\}\hookrightarrow\mathcal P(Y),
\qquad |\mathcal P(Y)|\le2k,
\tag{11}
\]

subject to the actual central-domain containment of each assigned node. This containment keeps the original angular and radial clipping. There are at most \((2k)^\ell\) assignments. A central residue recruits no original root beyond the \(q\) anchors already selected in (9).

The residues in (11) are taken on the full kernel and source. In particular, when an assignment equals an occupied root or another occupied auxiliary, its actual pair zero is retained; no isolated scalar-pole coefficient is used to override that cancellation.

At collisions, use the grouped current before evaluating its normal circles. The finite-capacity argument extends to a pole of multiplicity \(p\): \(m\) central coordinates at that node bring diagonal degree \(m(m-1)\), whereas their denominators permit at most degree \(m(p-1)\), so \(m>p\) gives zero for every holomorphic coupled source. This statement bounds the number of captured variables; it is not a bound on the order or norm of the resulting source jet.

The individual generic assignment coefficients need not extend uniformly through confluence. If a collapsed forward residue becomes a source jet, it can raise individual neutral pole orders. The \(2k\) capacity is then applied to the unreduced central period before that forward normal-circle operation, or continued from the generic zero identity; it is not asserted as a pointwise pole-order bound on every differentiated collapsed coefficient. The complete grouped continuation, with its inherited sector and normal-circle prescription, is the asserted object.

## Kernel and original trace

Before either the forward or neutral residues are collapsed, let \(W\) be the \(q\) marked original roots, \(U_0\) the remaining \(n=r-q\) original roots, and \(X\) all \(D\) physical auxiliaries. Put \(Z=W\cup X\). Then

\[
|Z|=q+D\le2D,\qquad n=N-D-q\ge N-2D,
\tag{12}
\]

and the exact factorization is

\[
\boxed{
K_N(U_0,Z)
=K_n(U_0)K_{q+D}(Z)
\prod_{u\in U_0,\ z\in Z}Q(z/u).
}
\tag{13}
\]

Both stages of residue take normal circles of (13), together with the unchanged \(F(U_0,Z)\). Thus all exceptional pair interactions, including mixed-square and outgoing merger factors, remain present.

For \(n\ge1\), the original root chart is exactly

\[
\sum_{i=1}^n\xi_i+\sum_{a=1}^q a_a=0,\qquad
\xi_i,a_a\in[-L,L],
\tag{14}
\]

with coarea

\[
\frac r{\sqrt n}\,dc\,d^qa\,dH_{n-1}(\xi).
\tag{15}
\]

Neither forward scalar translates nor central auxiliary residues are inserted into this original trace. No projection from a fixed spectator cube onto a different trace section is used.

The sector choices, the at most \(D\) forward-node selections from \(2r\) candidates, and the at most \(D\) neutral assignments introduce a combinatorial logarithm

\[
O\!\left(D\log(N+D)\right).
\tag{16}
\]

This is a count of coefficients and residue prescriptions, not an estimate for their magnitudes. The original \(1/D!\) and root Weyl normalization are retained; one may use the exact marked-root type factorials of the growing-wall formula when grouping labels.

## Remaining analytic task

Equation (8) eliminates a separate neutral-sector uncertainty in the completed forward-wall representation: all surviving terms retain at least \(\lceil D/3\rceil\) far physical auxiliary slots, and neutral elimination creates no extra original-root marks. It also identifies the exact source of a potential signed-core estimate: the full \(K_{q+D}\) exceptional current in (13), with its inherited forward and central normal circles.

It does not put that exceptional current on a common temperature-width closed cycle. The marked original roots still run on real trace sections, dense equal-radius mixed far-slot contacts still require their grouped continuation, and sector confluence may only be controlled after summing the appropriate pieces. Those geometric and analytic requirements remain necessary before the sparse count (12) can yield a uniform physical norm.
