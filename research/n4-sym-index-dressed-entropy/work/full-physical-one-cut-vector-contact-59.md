# Full-source one-cut continuation and vector contact

Date: 2026-10-27. Batch 59, baseline `d809b33`. The exploration entry was reread in full. The complete physical one-cut equation was evaluated at the two selected scale-one phase points, retaining the full correlated bath. The direct continuation encounters actual retained vector-zero contacts. Two new outward certificates prove these contacts independently of the finite density solve. A small curved-cut attempt remains unresolved under a targeted resolution increase, so none of its nominal actions is an index-pressure estimate.

The useful new analytic result is an exact quadratic test for vector contacts on the complete straight cut, together with the [positive-filling and inherited-residue interface](full-physical-one-cut-positive-filling-59.md). No pure-mode rank calculation, old certificate, phase scan, report edit, or commit is performed.

## Physical source and continuation

Both points have

\[
P=e^{-1/17},\qquad X=e^{-1},\qquad
p=Pe^{i\alpha},\quad x_j=Xe^{i\beta},\quad q=x_1x_2x_3/p.
\tag{1}
\]

The gravity-targeted phases are

\[
\alpha=-0.3209109977740862961,\qquad
\beta=1.6732632256093569164,
\]
\[
f_1=3.873762398264022\ldots+3.269507911915588\ldots i.
\tag{2}
\]

The second point uses the exact radian phases

\[
\alpha=-1/10,\qquad\beta=17/10,\qquad
f_1=6.641777178200018\ldots+11.050407155083826\ldots i.
\tag{3}
\]

These select two points of the original four-phase torus; they do not substitute an equal-flavor norm for the original norm.

The [new discovery driver](full-physical-one-cut-discovery-59.py) uses the exact rational vector kernel and complete chiral-source tails from [the full one-cut equation](full-physical-one-cut-equation-58.md). It follows the auxiliary source path

\[
f_1^{(\lambda)}=f_1,\qquad
f_m^{(\lambda)}=\lambda f_m\quad(m\ge2),\qquad 0\le\lambda\le1.
\tag{4}
\]

Only \(\lambda=1\) is the original physical source. At a fixed endpoint \(d\), the finite density equation is linear; its soft-edge condition determines \(d\). The initial branch is the exact first-mode identity

\[
d_0=\frac1{f_1+\sqrt{f_1}\sqrt{f_1-1}},\qquad q_0(t)=1+t.
\tag{5}
\]

The calculation starts from this algebraic identity, not a new rank experiment. The physical factor cutoffs are 480 vector factors and 80 nonvector source orders. Geometric tails are included as analytic formula values; root, quadrature, density approximation, and logarithmic branch continuation remain numerical discovery.

## Whole-cut contact criterion

Let \(x(t)=1-d+dt\), \(-1\le t\le1\). The two unfolded coordinates obey \(z+z^{-1}=2x\). The exact maximal modulus of either coordinate on the whole straight cut is

\[
\boxed{\displaystyle
B_0=S+\sqrt{S^2-1},\qquad S=|d|+|1-d|.
}
\tag{6}
\]

Indeed, \(|x-1|+|x+1|=|z|+|z|^{-1}\), and the left side is convex along the segment, with its maximum at \(x=1-2d\). Thus \(XB_0^2<1\) is a whole-cut chiral guard, not a node sample. Every vector factor with \(P^nB_0^2<1\) is automatically zero-free on every paired ratio of the cut, so only finitely many factors can cause contact.

For \(v=p^n\), the folded vector denominator is

\[
\mathcal D_v(x,y)
=(1-v^2)^2+4v^2(x^2+y^2)-4v(1+v^2)xy.
\tag{7}
\]

Write

\[
r=\frac{t+s}{2},\qquad h=\frac{t-s}{2},\qquad
k=\left(\frac{1-v}{1+v}\right)^2.
\]

Direct factorization gives the exact equivalence

\[
\boxed{\displaystyle
\mathcal D_v(x(t),x(s))=0
\quad\Longleftrightarrow\quad
h^2=Z_v(r):=
kr^2+2k\frac{1-d}{d}r+
k\left(\frac{1-d}{d}\right)^2-\frac{(1-v)^2}{4vd^2}.
}
\tag{8}
\]

Consequently, in the nondegenerate case, every contact is found by the real quadratic equation

\[
\operatorname{Im}Z_v(r)=0,
\qquad
Z_v(r)\in\mathbb R_{\ge0},
\qquad |r|+\sqrt{Z_v(r)}\le1.
\tag{9}
\]

There are at most two candidate values of \(r\) per factor. A vanishing quadratic coefficient is handled as a lower-degree equation; if the imaginary polynomial vanishes identically, the remaining real inequality must be treated directly. No such degeneracy occurs in the certificates below.

This criterion tests the complete parameter square and can detect a contact missed by every quadrature node. The vector contact is a zero of the original pair weight, not a pole of the original integrand. It obstructs an ordinary analytic logarithmic-force kernel on that cut; it does not by itself forbid a deformation of the original gauge cycle through the zero.

## Outward contact certificate

The [256-bit Arb certificate](full-physical-one-cut-vector-zero-59.py), with [saved output](full-physical-one-cut-vector-zero-59.json), evaluates (8)–(9) outward.

At the gravity-targeted phase (2), every endpoint in the explicit complex box

\[
\left|\operatorname{Re}d-0.1025933664\right|\le10^{-7},\qquad
\left|\operatorname{Im}d+0.0384408397\right|\le10^{-7}
\tag{10}
\]

has a \(v=p^2\) contact with

\[
0.74617<t<0.79350,\qquad
0.15360<s<0.20093.
\tag{11}
\]

The contact stays more than \(0.2065\) from the parameter boundary. The box surrounds an unresolved finite-matrix root; the certificate asserts the geometric obstruction for every endpoint in the box, not the existence of a physical saddle there.

At the exact strong phase (3), use the exact endpoint (5), evaluated outward from the physical source. Its \(v=p\) contact satisfies

\[
t=0.4001155504141408\ldots,\qquad
s=-0.4092802956053078\ldots,
\tag{12}
\]

with distance greater than \(0.5907\) from the parameter boundary. Thus the pure first-mode seed already crosses a vector-zero surface of the full source. A regular perturbation in an analytic, zero-free one-cut kernel cannot be presumed when the bath is switched on.

The same new certificate proves that this contact is isolated and transverse. For the contacting pole \(y_+(x)\), it gives
\[
\operatorname{Im}y_+'(x_*)=
0.01068035206957556\ldots>0,\qquad
q_0(s_*)=1+s_*=0.590719704394692\ldots>0.
\]
All other pole branches for factors \(1\le n\le6\) are separated from the real inner parameter interval at this outer point; every factor \(n\ge7\) is excluded by the whole-cut bound \(P^7B_0^2<0.989119<1\). The chiral source is analytic on the same protected annulus. Thus the hypotheses of the [local force-jump lemma](full-physical-one-cut-positive-filling-59.md), equations (32)–(36), hold at this exact physical phase and exact seed cut.

It follows that an ordinary one-cut bath perturbation with analytic density, omitting inherited sheet/contact terms, cannot satisfy stationarity on both sides of the contact. Its first-order vector force has the nonzero jump \(-\pi i\,y_+'(x_*)w_0(y_*)\); variations of the pure Haar-plus-first-mode force are continuous there. Transversality makes the contact persist under every sufficiently small analytic support deformation. This excludes that specific regular continuation mechanism, including a mere small analytic bending of the seed cut. It does not exclude a continuation with the required sheet correction, a density with a contact singularity, a different support topology, or the original finite-rank integral.

## Actual full-source discovery

The first gravity run used density degree 24 and 64 quadrature nodes. At \(\lambda=0.1\), it gave

\[
d=0.0953408838635526-0.0518183667498208i,
\tag{13}
\]

with last-four density coefficients below \(2.4\times10^{-5}\). At \(\lambda=0.2\), the whole-cut test already finds both \(p\) and \(p^2\) contacts. The later algebraic roots are therefore not a protected continuation. The saved [straight-cut record](full-physical-one-cut-discovery-59-gravity-j24-q64.json) and [contact locations](full-physical-one-cut-vector-zero-59-gravity.json) retain this failed attempt.

The [strong-phase attempt](full-physical-one-cut-discovery-59-strong-j24-q64.json) accepts no positive bath step. Attempts down to \(\lambda=0.003125\) continue to encounter retained vector contacts, consistent with the exact seed certificate (12).

One curved-cut attempt starts from (13) and uses the auxiliary integration path
\[
t=\cos(v-i\sin v/10),\qquad0\le v\le\pi.
\tag{14}
\]
The source kernel and its tails are unchanged. The curve is an integration-path proposal, not a certified positive filling or inherited cycle. Its nominal full-source matrix root does not converge under the one targeted resolution increase:

| Density degree / quadrature | Nominal \(d\) | Last-four coefficient maximum | Matrix condition number | Nominal \(\operatorname{Re}\mathcal F\) |
| --- | --- | ---: | ---: | ---: |
| [24 / 64](full-physical-one-cut-discovery-59-gravity-j24-q64-bendm0p1.json) | \(0.10657454-0.04016600i\) | \(1.3490\) | \(62.7\) | \(-1.3025\) |
| [48 / 128](full-physical-one-cut-discovery-59-gravity-j48-q128-bendm0p1.json) | \(0.10580049-0.04070768i\) | \(1.8599\) | \(3071.7\) | \(-0.1291\) |

These nominal actions are discarded as pressure evidence. In both rows, the complete omitted physical kernel-tail formula is approximately \(2.2\times10^{-11}\); the unresolved error is in the continuum density, near-divisor quadrature, and contour continuation, not the omitted physical source. The four main discovery runs used about nineteen seconds total on one computation thread. No larger phase or rank computation was launched.

## Positive filling before contact

The complementary [positive-filling theorem](full-physical-one-cut-positive-filling-59.md) uses

\[
F(u)=\frac u\pi+\frac2\pi\sum_{n\ge1}
\frac{(-1)^nc_n}{n}\sin(nu),\qquad
F(u(s))=s,\quad0\le s\le1,
\tag{15}
\]

after factoring the endpoint density as \(q(t)=(1+t)h(t)\). It regularizes the soft endpoint by \(s=r^3\), with inherited initial slope
\[
\frac{du}{dr}(0)=\left(\frac{6\pi}{q'(-1)}\right)^{1/3}.
\tag{16}
\]

The [small inverse-cumulative calculation](full-physical-one-cut-filling-discovery-59.py), with [saved output](full-physical-one-cut-filling-discovery-59-gravity-lambda0p1.json), applies this only to the last protected gravity proposal (13), at \(\lambda=0.1\). The numerical inverse branch connects \(0\) to \(\pi\), with maximum cumulative residual below \(1.4\times10^{-16}\), maximum imaginary displacement below \(0.012\), and sampled \(|h|>0.9799\). These are diagnostics for a truncated density, not a completed contour certificate and not a result for the full \(\lambda=1\) source.

A final filling curve avoiding zeros cannot retroactively justify a straight-cut solve after its vector crossing. The integration path and its inherited sheet must be continued before the crossing, or the explicit residue correction must be included.

## Required continuation data

For a vector factor \(v\), the two poles in the inner integration variable are
\[
y_\pm(x)=\frac{(1+v^2)x\pm(1-v^2)\sqrt{x^2-1}}{2v}.
\]
The exact residue formula is
\[
\operatorname{Res}_{y=y_\pm(x)}
\mathcal K_v(x,y)w(y)\,dy
=-\frac12y_\pm'(x)w(y_\pm(x)).
\tag{17}
\]

If the inherited contour differs from a reference contour by \(\kappa_\pm\) counterclockwise loops, the full force correction is
\[
-\pi i\sum_\pm\kappa_\pm y_\pm'(x)w(y_\pm(x)).
\tag{18}
\]

The integers, their possible dependence on \(x\), and pinch limits are part of the actual continuation. The companion note gives the equivalent shifted-resolvent equation and the confluent midpoint formula. No winding sign is inferred from the endpoint coordinates alone.

The present result therefore identifies a concrete obstacle and the missing continuation datum. It does not produce a contributing full-source saddle or an upper/lower bound for the exceptional-region signed norm. In particular neither the large straight-cut matrix action nor the smaller curved-cut action can be compared to the gravitational pressure band.
