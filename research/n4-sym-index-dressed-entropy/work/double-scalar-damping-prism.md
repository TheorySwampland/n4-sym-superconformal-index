# Damping-side exceptional prism

Date: 2026-10-20. The finite completed fiber admits an explicit further transport in which every original-root Fourier variable stays in its damping half-plane. Transport the exposed roots and auxiliaries by positive normal translations, retain each endpoint prism, and stop a component when it becomes anchored at a retained core root. A newly captured root stays on the inherited damping core path. The full relative current, including its faces and pole strata, therefore has no positive exponential type in the real Fourier parameter. At most \(D\) additional original roots are marked, so the exceptional physical alphabet has size at most \(4D\).

This constructs an actual one-sided relative current, rather than replacing it by symmetric broad normal circles. It does not give a regulator-independent norm for its merged components. Their inherited clipping, endpoint residues, and possible high-order source jets remain essential. The new deduction awaits independent review.

The starting identity is [finite completed mean fiber](double-scalar-finite-completed-fiber.md). Its obstruction to termwise Fourier estimation on arbitrary broad loops is addressed here by changing the transport itself. The source-retaining relative-chain conventions are those of [inner-wall current](double-scalar-inner-wall-current.md).

## Starting current and source reserve

Fix a real Fourier parameter \(\lambda\), put \(\sigma=\operatorname{sign}\lambda\), and use either sign at zero. Let

\[
n=N-D,\qquad q=2D,\qquad m=N-3D>0.
\tag{1}
\]

For the original root interval \(A=[-L,L]\), let \(B_\sigma\) be its damping horizontal displacement together with both endpoint curtains:

\[
B_\sigma=[-L,-L+i\sigma a]
 +[-L+i\sigma a,L+i\sigma a]
 +[L+i\sigma a,L].
\tag{2}
\]

Its height may be fixed or chosen by a separately justified Fourier-dependent rule. In either case

\[
\sigma\operatorname{Im}x\ge0
\quad(x\in A\cup B_\sigma).
\tag{3}
\]

At fixed auxiliary tuple and mean coordinate, the finite-fiber identity is

\[
\frac{A^n}{n!}
\equiv
\frac{B_\sigma^m}{q!\,m!}
\sum_{j=0}^{q}
(-1)^j\binom qj\frac{m}{m+j}A^{q-j}B_\sigma^j.
\tag{4}
\]

It is paired with the original \(N\)-slot kernel, \(F_N=e^{R_N}B_N\), and
\[
\exp\!\left(2\pi i\lambda\sum_{\text{original roots}}x_i\right).
\tag{5}
\]
All original normalization factors remain outside (4).

The \(q\) explicit original-root coordinates in the polynomial and the \(D\) auxiliary coordinates are the initially processed coordinates. The other \(m\) original roots remain on \(B_\sigma\). Work first on a generic parameter patch where the initial boundaries have the inherited joint pole prescription. Boundary contacts can be included by the same punctured-prism limit; they are not assigned an independent one-sided value.

Take a spare source strip of physical width \(a_0=c_0\beta\). Every coordinate used below must remain in the original ratio annulus, including its small normal tubes. Assume \(D\delta_{\max}\ll\beta\), where \(\delta_{\max}=\max(\log|t|,\log|u|)\), as holds for the polynomial regulator in the sparse range. Choose \(a_0\), \(a\), and the original mean-annulus width as sufficiently small fixed multiples of \(\beta\). The width requirement concerns the largest displacement of one physical coordinate, not \(D a_0\).

The original roots remain in one fixed central angular wedge. Choose it with the one-step and two-step scalar angular separation used in the neutral-capacity theorem. Radial translations preserve that wedge. In particular, no scalar pair divisor can involve two original-root coordinates anywhere in this construction.

## Explicit transport

Choose positive heights

\[
0<h_*\le h_j\le2h_*\le a_0,
\qquad 1\le j\le q+D.
\tag{6}
\]

They may be staggered, but are fixed by the physical label and do not depend on which adjacent angular sector contains that label. For an exposed original root with additive coordinate \(x_j\), use

\[
x_j(\tau)=x_j+i\sigma h_j\tau,\qquad 0\le\tau\le1.
\tag{7}
\]

For an auxiliary with multiplicative coordinate \(e_j\), use

\[
e_j(\tau)=e^{-2\pi\sigma h_j\tau}e_j.
\tag{8}
\]

The common mean coordinate is held fixed. Equations (7)–(8) preserve every physical angle. They therefore preserve the original central/far classification, including neutral slots, without moving an angular indicator through a contour.

One may choose \(h_*\) larger than the initial adverse auxiliary normal displacement and the small scalar radial shifts. Then every *uncaptured free* auxiliary at the terminal height has all its central scalar images strictly in the damping half-plane. This is useful geometry, but the proof of Fourier damping below does not require such a property for an auxiliary that is stopped earlier by capture.

Process the \(q+D\) original labels in a fixed order, skipping a label that has already been eliminated by a residue constraint. The process is a punctured prism, not merely its terminal translated contour. Retain:

* The translated term.
* The prism over every actual boundary face, including original root endpoints and auxiliary angular cut faces.
* The entire oriented Leray boundary at every crossed physical scalar divisor.

At a multiple contact use one grouped normal boundary before taking its limit. Do not expand it into separately specialized color residues.

A component created by residue constraints has the additive form

\[
x_\alpha=y+\gamma_\alpha
\tag{9}
\]

in a local logarithmic chart. Its representative \(y\) is an uneliminated original label or a retained original root. Every physical coordinate in that component keeps its original domain inequality and the inequalities of the actual sweep at which it was captured. When the representative later moves by \(i\sigma h\tau\), every coordinate in the component has that same added normal displacement.

If the representative is a retained root, mark that root and keep it on its inherited \(B_\sigma\) path, with the inherited clipping. Do not restart a radial translation of this newly marked anchor. This stopping rule is part of the concrete transport.

Repeated mergers do not accumulate a displacement \(D a_0\). Each residue relation is an original scalar relation, so the normal difference between two coordinates in one component is a sum of at most \(q+D=3D\) scalar radial logs. Every physical coordinate is therefore within \(O(D\delta_{\max})\) of its current representative. That representative lies on one original coordinate path with its one translation, or on the stopped \(B_\sigma\) path. This proves the source-width claim above. All original clipping inequalities are still retained; the estimate does not enlarge a captured component to its whole possible anchor domain.

## Exact face and pole identity

For one processed coordinate let \(T\) be the terminal translation, \(H\) its punctured prism, and \(L\) the complete polar excision operator, with signs chosen so that

\[
T-\mathrm{id}=\partial H+H\partial+L.
\tag{10}
\]

Thus \(\widehat T=T-L\) is chain-homotopic to the identity. Applying the successive operations to every actual face as well as the interior gives

\[
\boxed{
\langle C,\Omega_{N,\lambda}\rangle
=
\left\langle
\widehat T_{\mathrm{tot}}C-\mathcal H(\partial C),
\Omega_{N,\lambda}
\right\rangle,
}
\tag{11}
\]

where \(\mathcal H\) is the usual telescoping sum of the prisms with the later corrected transports. Here \(C\) is a labeled term of (4) together with its inherited auxiliary and mean chains. The original full kernel and \(F_N\) define \(\Omega_{N,\lambda}\).

In (11), the maps are the explicit translations (7)–(8), including their stopped descendants. Thus the right side is a constructed current. Equation (11) does not invoke an unspecified homotopy from the mean current to a convenient maximal-capture cycle.

Adjacent angular sectors use the same label-dependent translation, so their common-face prisms cancel with the inherited opposite orientations. If a face is an actual outer boundary, its prism remains. The closed mean boundary is never displaced. This permits (11) to be summed over the original sector cover or applied to each inherited sector with all of its uncanceled faces retained.

At fixed generic retained-core variables, all first-layer polar equations are affine in logarithmic coordinates. The finite arrangement construction of the inner-wall note therefore supplies the required punctured prisms and stopped descendants. This assertion is local in the core parameters and does not replace their later signed integration by an absolute one.

## Verified Fourier sign

Every exposed original root starts on \(A\) or \(B_\sigma\), so it satisfies (3). Its free translation (7) only increases \(\sigma\operatorname{Im}x\). An actual endpoint prism is a subset of that same swept domain and has the same property.

At a polar contact, a captured original root belongs to the swept stratum, so it still has nonnegative damping height. If it subsequently belongs to a moving component, (9) shows that its damping height can only increase. If that component becomes anchored at a retained original root, the inherited clipping retains exactly the points where every constituent original root still satisfies (3).

A retained root exposed by a capture lies on \(B_\sigma\) from the beginning. It is stopped on that same path. Consequently every original-root coordinate on every actual terminal, face, or polar stratum obeys

\[
\boxed{\sigma\operatorname{Im}x_i\ge0.}
\tag{12}
\]

This is a statement about all original roots, including the newly marked ones. No auxiliary coordinate has been substituted into the original trace.

It follows pointwise on the uncollapsed strata that

\[
\boxed{
\left|
\exp\!\left(2\pi i\lambda\sum_{\text{original roots}}x_i\right)
\right|\le1.
}
\tag{13}
\]

The clipping in this argument is essential. Replacing an inherited anchor segment by its entire uncut \(B_\sigma\) path, or replacing a stopped residue by an arbitrary symmetric normal circle, can violate (12).

An infinitesimal Leray tube is interpreted by its residue limit at fixed \(\lambda\). On its limiting polar stratum, (13) holds. At confluence the residue can differentiate the Fourier exponential, producing powers of \(\lambda\), but cannot create positive linear-\(|\lambda|\) exponential type. Equivalently, the grouped residue is a finite-order current supported in the closed damping domain.

For a coarse finite-order count, the central angular separation excludes polar original-root/original-root pairs. There are at most

\[
4D(N-D)+2D(D-1)\le4ND
\tag{14}
\]

first-layer denominator factors involving an auxiliary. Thus the possible polynomial Fourier order of the grouped polar operation has an \(O(ND)\) bound. Numerator zeros can reduce it. This is only a degree bound: it gives neither a small coefficient norm nor an \(O(D)\) source-jet estimate.

If small finite normal tubes are preferred, their radius may be sent to zero before the Fourier estimate. A choice of radius \(O((1+|\lambda|)^{-1})\) also prevents exponential Fourier growth, but its pole-clearance cost must then be estimated separately. Neither interpretation licenses a fixed tube crossing the wrong Fourier half-plane.

## Sparse original-root support

Each newly anchored component contains at least one physical auxiliary. Indeed, a component containing only original roots cannot acquire a scalar pole against another original root in the central angular wedge. Once a component is anchored at a retained root, it is stopped and cannot recruit a second retained root during a later translation.

Different anchored components use disjoint subsets of the original \(D\) auxiliary labels. Therefore, if \(p\) additional original roots become marked,

\[
p\le D.
\tag{15}
\]

The total exposed original-root count is \(q+p\le3D\), and the exceptional physical alphabet contains

\[
M_{\mathrm{exc}}=D+q+p\le4D.
\tag{16}
\]

The remaining signed core has rank

\[
m-p\ge N-4D.
\tag{17}
\]

These are generic-history counts. At confluence, retain the complete grouped current rather than replacing different generic mark sets by their union.

Before evaluating any residue, the full kernel factors exactly as

\[
K_N(U,Z)
=K_{N-M_{\mathrm{exc}}}(U)\,
 K_{M_{\mathrm{exc}}}(Z)
 \prod_{u\in U,\ z\in Z}Q(z/u).
\tag{18}
\]

Every exceptional pair factor, the complete cross factor, \(F_N\), and the original Fourier factor remain in (18). No isolated mixed-square activity replaces the exceptional kernel.

There are \(O(D)\) processing events. With \(O(D(N+D))\) polar families and labeled faces, the same finite-arrangement count as in the inner-wall construction gives at most

\[
\exp[O(D\log(N+D))]
\tag{19}
\]

combinatorial complexity. This counts histories and coefficients, not their analytic norms.

## What this transport supplies

The construction gives an exact actual-current completion whose Fourier variables remain on the damping side, including at endpoint capture. It avoids the specific obstruction in the broad symmetric-circle representation: there is no factor \(e^{+CD\beta|\lambda|}\) that a polynomial core tail would have to absorb.

The remaining analytic problem has changed form. Stopped components can remain close to the original \(B_\sigma\) path, and their full coupled source can have dense mixed contacts or confluent jets. A uniform bound must control those clipped merged currents together with the retained signed core. The finite order (14) and rank count (17) do not prove such a bound. In particular, the source theorem cannot be applied after discarding their endpoint faces or extending their clipped anchor domains.

The adaptive analytic-minor tail offers a compatible Fourier mechanism once those coefficient and boundary-source norms are supplied. The present note establishes the actual one-sided transport and its Fourier sign; it does not claim the full dense mixed suppression estimate.
