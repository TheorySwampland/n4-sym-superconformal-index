# Antipodal aggregate and the omitted nome split

Date: 2026-10-23. The highest antipodal coefficient of the fixed-root closed component is not, in general, the highest coefficient of the actual transported scalar contour. This distinction already appears at rank two, where the complete scalar pinch has an exact finite sum over \(2a+1\) nome splits. The closed coefficient retains only its central split.

The rank-two identity below gives a concrete correction to the proposed aggregate premise in [rotated contact projection](scalar-rotated-contact-projection-33.md). At depth \(a=1\), its zero-second-nome specialization has an explicit ratio different from one, including at \(u=iU\); the difference persists for small positive second nome. At larger rank, captured horizontal-row strata can also have pole order larger than the closed coefficient's order. Their inter-deficit completion remains essential.

## Actual rank-two contour

Use the original physical pair and Cartan factors

\[
\mathfrak K(z;t,u)=
\frac{\Gamma(tz)\Gamma(t/z)\Gamma(uz)\Gamma(u/z)}
{\Gamma(z)\Gamma(1/z)\Gamma(tuz)\Gamma(tu/z)},
\qquad
\mathfrak c(t,u)=
\varkappa\frac{\Gamma(t)\Gamma(u)}{\Gamma(tu)},
\tag{1}
\]

with \(\Gamma=\Gamma_e(\,\cdot\,;p,q)\), \(\varkappa=(p;p)_\infty(q;q)_\infty\), and the original balance \(w=pq/(tu)\). In the normalized \(U(2)\) convention, common gauge rotation integrates out and leaves

\[
I_2^{\mathrm{ac}}(t,u)
=\frac{\mathfrak c(t,u)^2}{2}
\int_{\mathcal C(t,u)}
\mathfrak K(z;t,u)\,\frac{dz}{2\pi iz}.
\tag{2}
\]

Initially all physical scalar flavors lie in the usual inside domain. The contour is then continued while preserving the original separation of the incoming and outgoing pole families. The original \(U\)-to-\(SU\) scalar division can be applied once to both sides; it does not change the comparison below.

Fix

\[
t_0=-p^{-a},\qquad
h=1-p^{2a}t^2,\qquad a\ge1,
\tag{3}
\]

and take generic nomes and remaining flavor. In particular, assume multiplicative independence of \(p,q\) and exclude other scalar divisor coincidences at this point. These hypotheses isolate the pure-\(t\) pinches. They permit the usual local contour continuation along paths avoiding the other scalar discriminants.

The incoming poles of \(\Gamma(t/z)\) are \(z=t p^r q^s\), and the outgoing poles of \(\Gamma(tz)\) are \(z=t^{-1}p^{-r'}q^{-s'}\). At (3), a collision requires

\[
r+r'=2a,\qquad s=s'=0.
\tag{4}
\]

Thus the actual contour has the distinct pinch nodes

\[
\boxed{
z_r^0=t_0p^r=-p^{r-a},
\qquad r=0,1,\ldots,2a.
}
\tag{5}
\]

The central node \(r=a\) is the unit-circle antipode \(z=-1\). Every other node is a genuine radial nome split. Their absence from the fixed unit circle does not remove them from the transported physical contour.

## Exact highest aggregate

Define the physical gamma residue

\[
\mathfrak r_j=
\lim_{x\to p^{-j}}(1-p^jx)\Gamma(x)
=\frac1{\varkappa\prod_{\ell=1}^j\theta(p^{-\ell};q)},
\qquad j\ge0,
\tag{6}
\]

with the empty product equal to one. Keep the full remaining factor

\[
F(z;t,u)=
\frac{\Gamma(uz)\Gamma(u/z)}
{\Gamma(z)\Gamma(1/z)\Gamma(tuz)\Gamma(tu/z)}.
\tag{7}
\]

It is regular at the nodes (5) under the stated genericity assumptions. Near the incoming pole \(z_r(t)=tp^r\),

\[
\operatorname*{Res}_{z=z_r(t)}
\Gamma(t/z)\frac{dz}{z}
=\mathfrak r_r.
\tag{8}
\]

Its companion factor has

\[
\Gamma(tz_r(t))
=\Gamma(t^2p^r)
=\frac{\mathfrak r_{2a-r}}h+O(1),
\tag{9}
\]

because \(1-p^{2a-r}t^2p^r=h\).

The incoming pole retains winding one and the outgoing pole winding zero from the original contour. On a small neighborhood of each distinct node, their separation contributes the incoming residue with positive incidence. Removing these finitely many local neighborhoods leaves a contour and integrand regular in \(h\). This is the elementary one-variable pinch-residue argument, applied to every actual collision in (5), rather than to the central collision alone.

Equations (2), (8), and (9) consequently give the exact full rank-two highest coefficient

\[
\boxed{
\widehat H_2(p,q,u)
:=
\lim_{h\to0}h\,I_2^{\mathrm{ac}}(t,u)
=\frac{\mathfrak c(t_0,u)^2}{2}
\sum_{r=0}^{2a}
\mathfrak r_r\mathfrak r_{2a-r}
F(-p^{r-a};t_0,u).
}
\tag{10}
\]

All terms in (10) contain the original physical gamma factors. The formula is first obtained away from other pole collisions and then continues meromorphically in the remaining parameters. In particular it continues from a generic inward remaining flavor to \(u=iU\) along paths avoiding its divisors. No new source is introduced by that continuation.

In contrast, the completed fixed-unit-root contact has only the central Poisson pinch. The physical coefficient already used in the polygon calculation is

\[
\boxed{
H_2(p,q,u)
=\frac{\mathfrak c(t_0,u)^2}{2}
\mathfrak r_a^2 F(-1;t_0,u).
}
\tag{11}
\]

This normalization agrees with the \(N=2\) case of the completed all-two-cycle formula. Equations (10), (11) locate the exact missing contribution at rank two:

\[
\widehat H_2-H_2
=\frac{\mathfrak c(t_0,u)^2}{2}
\sum_{\substack{0\le r\le2a\\r\ne a}}
\mathfrak r_r\mathfrak r_{2a-r}
F(-p^{r-a};t_0,u).
\tag{12}
\]

The maximal number of two-cycles alone does not eliminate these terms. They are different radial realizations of the same scalar two-cycle condition.

The same identity retains an original collective insertion. For rank two its statistic is \(Q_2(z)=(2-z-z^{-1})/4\). Multiplying every summand in (10) by \(B_2(z_r^0)\) gives the aggregate with the original filter \(B_2=C_K(Q_2)\) or \(D_K(Q_2)\), with its degree and threshold unchanged. At the central node \(Q_2(-1)=1\), the diffuse filter is one and the central filter is zero. At a noncentral radial split,
\[
Q_2(-p^{r-a})=\frac{2+p^{r-a}+p^{a-r}}4>1
\]
for real \(p\), so its continued polynomial filter must be kept literally. The unfiltered formula (10) is the sum of the original central and diffuse identities and is the one used in the explicit comparison below.

## Explicit depth-one specialization

Set \(a=1\) and take the analytic \(q\to0\) specialization, for which \(\theta(x;0)=1-x\). All expressions below have regular small-\(q\) limits at generic \(p,u\). Put

\[
T(x)=
\frac{\Gamma_e(px;p,0)\Gamma_e(p^{-1}x;p,0)}
{\Gamma_e(x;p,0)^2}
=\frac{1-x}{1-x/p}.
\tag{13}
\]

The two noncentral nodes are reciprocal and give equal terms. Their residue-factor ratio to the central node is

\[
\frac{\mathfrak r_0\mathfrak r_2}{\mathfrak r_1^2}
=\frac{1-p^{-1}}{1-p^{-2}}
=\frac p{1+p},
\tag{14}
\]

and their remaining physical-factor ratio is

\[
\frac{F(-p;t_0,u)}{F(-1;t_0,u)}
=\frac{T(-u)}{T(-1)T(u/p)}.
\tag{15}
\]

Since \(T(-1)=2p/(1+p)\), the full aggregate ratio is exactly

\[
\boxed{
\left.\frac{\widehat H_2}{H_2}\right|_{a=1,q=0}
=1+\frac{T(-u)}{T(u/p)}
=1+\frac{(1+u)(p^2-u)}{p^2-u^2}.
}
\tag{16}
\]

At the rotated flavor \(u=iU\), \(U>1\), this becomes

\[
\boxed{
\left.\frac{\widehat H_2}{H_2}\right|_{a=1,q=0,u=iU}
=2-i\,\frac{U(1-p^2)}{p^2+U^2}.
}
\tag{17}
\]

Its real part is two, so it is nonzero and is not one. By continuity, the same distinction holds on a nonempty open set with sufficiently small positive \(q\), \(pU<1\), and \(qU<p^2\). This is an explicit physical finite-rank failure of the proposed identity \(\widehat H_N=H_N\); it is not a counterexample built by adding an arbitrary analytic remainder.

The calculation does not show that a large-rank aggregate has a smaller exponential rate than \(H_N\). It shows that the aggregate must be computed, and cannot be identified with the central closed component merely from the number of resonant two-cycles.

## Captured higher-rank stratum

There is a second, separate issue with assigning the full aggregate pole order \(N/2\). The existing [even-depth calculation](double-scalar-even-nome-depth-pinch.md) proves that the complete \(N=4,D=2\) Young current has a nonzero \(h^{-3}\) coefficient, whereas the uncaptured closed current has order two.

For the general even-rank continuation, the equal horizontal-row family has \(N=2m\), two original anchors, and deficit \(D=N-2\). Its literal full row–row interaction is

\[
\mathfrak R_{m,m}(z;t,u)
=\prod_{\epsilon=\pm1}\prod_{j=1}^m
\frac{\Gamma(t^jz^\epsilon)\Gamma(ut^{j-m}z^\epsilon)}
{\Gamma(t^{j-m}z^\epsilon)\Gamma(ut^jz^\epsilon)}.
\tag{18}
\]

At the antipodal anchor ratio \(z=-1\), every positive odd \(j\le m\) supplies one paired pinch. There are \(\lceil m/2\rceil\) such pairs. The two row activities have total internal order \(2\lfloor m/2\rfloor\). The local anchor integral of the paired denominator product has order \(2\lceil m/2\rceil-1\). Thus this actual captured stratum has total order

\[
\boxed{
2\lfloor m/2\rfloor+
2\lceil m/2\rceil-1=N-1.
}
\tag{19}
\]

Its leading coefficient and original filter are retained in [the complete captured-stratum derivation](double-scalar-two-row-antipodal-top-33.md). That note proves a nonzero full-period coefficient \(\mathfrak a_m^2g_mJ_m/2\), with every gamma factor and the positive one-dimensional scaling integral displayed. At the pinch the two row alphabets are exact negatives of one another, so their full original-slot first and inverse-first moments vanish. The original diffuse filter is therefore one and the central filter is zero at the leading contact.

Equation (19) is a statement about an actual captured stratum, not the pole order of the fully assembled index. Other strata and deficit sectors can cancel it. In particular, a proof that the total scalar function has only order \(N/2\) at this wall would itself require an inter-stratum cancellation identity. The all-two-cycle bound for the regular fixed-root source does not provide that identity.

## Minimal remaining aggregate obligation

The exact rank-two identity supplies the smallest aggregate that a general construction must reproduce: all radial splits (5), with their physical incidence and source, are present. At higher rank, disjoint paired pinches carry these radial colors, their cross interactions, and their inherited anchor contours. Intersecting captured strata such as (18) additionally require a completed joint contact. They cannot be inserted as regular source factors in the closed all-two-cycle theorem.

Accordingly, the needed aggregate theorem must first specify the transported root cycle and every same-wall captured component, then sum their normal principal parts before selecting a highest coefficient. It must establish both the total pole order and the resulting top coefficient. Neither statement follows from the already proved \(H_N\) asymptotic.

The [rotated coefficient projection](scalar-rotated-contact-projection-33.md) remains a theorem for that closed \(H_N\). The independent [full-index near-facet estimate](macdonald-cycle.md) forces cancellation of its small-\(q\) excess somewhere in the actual assembly: the projected transverse charge \(C\) tends to zero while the closed-contact entropy stays positive, whereas the exact-index upper rate tends uniformly to zero on bounded charge boxes approaching that facet. This does not identify which radial splits, captured strata, or remaining contour terms perform the cancellation. Equations (10) and (19) identify concrete physical places where the missing aggregation begins.

The [rotated normal-pressure note](double-scalar-rotated-normal-pressure-33.md) separately confirms that the complete antipodal closed-component upper bound survives at \(u=iU\): its odd source has strictly negative real part. Cubic and quartic full-normal bounds also survive in the rotated small-nome box. Those closed-component estimates do not change the aggregate identities or remove the captured strata above.
