# Independent flavor defect and positive chain coefficient rate

Batch 63, starting from 8597c34. The closed even-chain estimates of batch 62 retain the entire physical transverse source \(z\) on the terminating slice \(u=p^2\). They do not retain \(u\) as an independent flavor. The distinction is substantive: away from that slice, one actual full forward-chain current already has a positive quadratic coefficient rate, even at \(u=z=0\). Thus a subquadratic estimate for every individual chain cannot extend uniformly to the independent-flavor problem.

The result is an exact full-source defect formula and a positive coefficient rate for a specified captured current, including the literal unmarked diffuse filter and the complete \(SU\) quotient. It is not an index lower bound, a Ward-assembled history lower bound, or a counterexample to the original entropy assertion. Other captured currents and other contour pieces can cancel this contribution.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the exact physical single letter in the [source-support calculation](macdonald-transverse-charge-support-36.md), the [specialized physical current](macdonald-direct-specialized-source-reduction-47.md), the [full-chain scalar](macdonald-paired-chain-cubic-band-52.md), and the original filters in the [assembled Fourier estimate](macdonald-compact-fourier-filter-bound-53.md). No numerical calculation, old rerun, or independent review was performed.

## Exact independent-flavor defect

Use independent physical coordinates \((t,u,z,p)\), so the second nome is \(q=tuz/p\). Put

\[
u=p^2v,\qquad \tau=pt,\qquad q_0=\tau z,
\qquad q=vq_0.
\tag{1}
\]

For the \(n\)-th Adams operation, the physical single letter is

\[
f_n(v)=1-
\frac{(1-t^n)(1-p^{2n}v^n)(1-z^n)}
{(1-p^n)(1-q_0^nv^n)}.
\tag{2}
\]

Subtracting its value at \(v=1\) gives the exact identity

\[
\boxed{
\Delta f_n(v):=f_n(v)-f_n(1)
=\frac{(1-t^n)(1-z^n)}{1-p^n}
\frac{(p^{2n}-q_0^n)(v^n-1)}
{(1-q_0^n)(1-q_0^nv^n)}.
}
\tag{3}
\]

Let \(X_n^U(Z)=p_n(Z)p_{-n}(Z)\). The ratio of the complete unitary gauge integrands, including all diagonal scalar factors, is consequently

\[
\boxed{
\mathcal D_N(v;Z)
=\exp\!\left(\sum_{n\ge1}
\frac{\Delta f_n(v)}nX_n^U(Z)\right).
}
\tag{4}
\]

The Haar measure and the original insertion are unchanged. Equation (4) is first an identity in the physical convergence chamber, then an identity of the corresponding continued integrands. The abelian ratio is

\[
\frac{\mathcal A(t,p^2v,z;p)}{\mathcal A(t,p^2,z;p)}
=\exp\!\left(\sum_{n\ge1}\frac{\Delta f_n(v)}n\right),
\tag{5}
\]

and must be divided out once for \(SU\). In particular the second nome on the left is \(vq_0\); it has not been held artificially fixed while changing the original flavor.

## Antipodal collapse of the entire defect

Take an even-chain wall configuration

\[
t=-p^{-1},\qquad
Z_{i,a}=(-1)^aY_i,\qquad
k_i=2a_i,
\qquad N=\sum_i k_i.
\tag{6}
\]

Every odd gauge mode vanishes. For an even mode,

\[
X_{2m}^U(Z)=
\sum_{i,j}k_i k_j(Y_i/Y_j)^{2m},
\qquad
\Delta f_{2m}(v)
=\frac{(p^{2m}-p^{-2m}z^{2m})(1-v^{2m})}
{1-(zv)^{2m}}.
\tag{7}
\]

Thus the potentially troublesome \(1-p^{2m}\) cancels exactly at the wall before any absolute value. Define \((a;r)_\infty=\prod_{b\ge0}(1-ar^b)\), and

\[
\mathcal H(x;u,z,p)
=\frac{(u^2x/p^2;R)_\infty(z^2x/p^2;R)_\infty}
{(p^2x;R)_\infty(Rx/p^2;R)_\infty},
\qquad R=\frac{u^2z^2}{p^4}.
\tag{8}
\]

Expanding the four logarithms in (8) gives

\[
\log\mathcal H(x;u,z,p)
=\sum_{m\ge1}
\frac{(p^{2m}-p^{-2m}z^{2m})(1-v^{2m})}
{m(1-(zv)^{2m})}\,x^m.
\tag{9}
\]

Consequently the complete unitary wall defect is

\[
\boxed{
\mathcal D_N\big|_{(6)}
=\prod_{i,j}
\mathcal H\bigl((Y_i/Y_j)^2;u,z,p\bigr)^{k_i k_j/2}.
}
\tag{10}
\]

The exponents are nonnegative integers. Their total is \(N^2/2\). At \(u=p^2\), every factor in (8) equals one; at independent \(u\), (10) is generally a dense wall weight. At zero transverse source,

\[
\boxed{
\mathcal H(x;u,0,p)=
\frac{1-u^2x/p^2}{1-p^2x}.
}
\tag{11}
\]

The statement concerns the complete wall integrand. In a many-root period, it does not authorize exchanging the wall limit with a pinching endpoint cycle. The single full chain below has no remaining relative root period, so that exchange is unnecessary.

## Actual full-chain pole

Let \(N=2m\), and take the ordinary full forward chain

\[
Z_a=\tau^aY,\qquad 0\le a<N,
\qquad \tau=-\sqrt{1-h}.
\tag{12}
\]

Its successive \(pt\) poles are poles of the original first-scalar elliptic-gamma factors and remain present at independent \(u\). The physical second nome changes according to (1), but these specified pole equations do not. At a generic small nonzero \(h\), multiplying the specialized integrand by (4) therefore multiplies its complete ordinary internal residue by the restriction of (4), provided that restriction is regular. This holds first in a nonempty neighborhood of \(u=z=0\), with \(0<|p|<1\), and then by meromorphic continuation.

More explicitly, near \(h=0\), the arguments in the logarithmic series (4) have gauge moduli tending to one. For sufficiently small \(|u|,|z|\), (3) decays geometrically in \(n\) there. The resulting defect is holomorphic in the gauge variables and \(h\), including all coincidences \(Z_a/Z_b=\pm1\). It may therefore be multiplied through the already completed residue, and its wall value is (10). This argument retains the original vector zeros; it does not take residues of individually split factors.

Write \(G_N^{\rm gen}(t,u,z;p)\) for this actual scalar internal current, with the same label ordering and residue orientation as the specialized \(G_N\). Its only remaining cycle is the common rotation circle, of winding one. The known specialized coefficient is

\[
[h^{-1}]G_N
=\frac{(-1)^{N/2+1}}{N/2}\,p^{N^2}.
\tag{13}
\]

There is only one root in (10), so the exact independent-flavor leading coefficient is

\[
\boxed{
[h^{-1}]G_N^{\rm gen}
=\frac{(-1)^{N/2+1}}{N/2}\,p^{N^2}
\mathcal H(1;u,z,p)^{N^2/2}.
}
\tag{14}
\]

This is a full physical \((u,z)\)-source formula for the selected current. In particular,

\[
\boxed{
[h^{-1}u^0z^0]G_N^{\rm gen}
=\frac{(-1)^{N/2+1}}{N/2}
\frac{p^{N^2}}{(1-p^2)^{N^2/2}}.
}
\tag{15}
\]

The original flag incidence and \(1/N!\) multiply (14)--(15) once. They do not change the quadratic coefficient rate computed below.

## Positive coefficient rate in a quadratic nome window

Put \(M_N=N^2/2\) and \(r_N=\lfloor\alpha N^2\rfloor\), with fixed \(\alpha>0\). Formula (15) gives the exact coefficient magnitude

\[
\boxed{
\left|[h^{-1}u^0z^0p^{N^2+2r_N}]G_N^{\rm gen}\right|
=\frac2N\binom{M_N+r_N-1}{r_N}.
}
\tag{16}
\]

The elementary factorial asymptotic yields

\[
\begin{aligned}
\lim_{N\to\infty}\frac1{N^2}
\log\binom{M_N+r_N-1}{r_N}
&=\mathfrak s(\alpha),\\
\mathfrak s(\alpha)
&=(\alpha+\tfrac12)\log(\alpha+\tfrac12)
-\alpha\log\alpha-\tfrac12\log(\tfrac12)>0.
\end{aligned}
\tag{17}
\]

Thus for every fixed window constant \(L>1\), choosing \(0<\alpha<(L-1)/2\) puts this positive-rate coefficient inside \(0\le a\le LN^2\). The Weyl factor costs \(\log N!=O(N\log N)\), and the nonzero unit incidence changes only the sign.

This rules out a uniform subquadratic finite-window bound for these independent-flavor chain currents. It is already a failure at their first normal coefficient; a larger normal packet cannot restore such a bound on each separate current.

## Literal filter and complete special-unitary quotient

On the full forward chain, the original normalized first-mode statistic has \(x_N=0\) at \(h=0\). For the original complementary binomial filters with \(J_0<K\),

\[
C_K(1-x_N)\big|_{h=0}=0,
\qquad
D_K(1-x_N)\big|_{h=0}=1.
\tag{18}
\]

Consequently the literal unmarked diffuse-filter current retains (14)--(17), with its original rank, degree, and threshold. The raw central filter removes this simple pole. No claim is made for a positive mark that vanishes at the wall. An original Ward history acts on the filter before chain restriction and may change its wall value; the raw value one in (18) is not inserted after that operator.

For \(SU\), divide the entire current by the complete physical abelian factor \(\mathcal A(t,u,z;p)\), then take its simple pole. At \(u=z=0\), this inverse is

\[
\mathcal A(-p^{-1},0,0;p)^{-1}
=2p^{-1}(1+p)\frac{(-p;p)_\infty}{(p;p)_\infty}.
\tag{19}
\]

Every coefficient in the product on the right is nonnegative, and its constant term after removing \(2p^{-1}\) is one. The selected special-unitary coefficient therefore satisfies

\[
\left|[h^{-1}u^0z^0p^{N^2+2r_N-1}]
\bigl(G_N^{\rm gen}/\mathcal A\bigr)\right|
\ge\frac4N\binom{M_N+r_N-1}{r_N}.
\tag{20}
\]

The same strictly positive lower rate follows for this captured \(SU\) current. Equation (19) is the full abelian inverse at the relevant coefficient, obtained after the physical quotient. No exterior source value or independent abelian factor for each chain is substituted.

## Consequence for assembly

The earlier specialized theorem is unchanged: at \(u=p^2\), (8) is identically one and the dense defect disappears. Its phrase “complete source” refers to all powers of the physical \(z\) source on that slice. Equation (14) supplies the independent-flavor information that was absent from that statement.

The obstruction is stronger than an unproved norm estimate. The proposed per-chain independent-flavor extension is false, because (16) supplies explicit exponentially large coefficients in its stated window. This is compatible with the exact subquadratic complete Macdonald-face aggregate and its known cancellations. It points to signed assembly across different captures, or to another grouping that retains those cancellations, as a necessary part of any full independent-flavor argument.

No noncancellation with the remaining currents, no lower bound for the complete original index, and no four-charge entropy mismatch are inferred. The [backward-forest conjugacy](macdonald-backward-forest-conjugacy-63.md) and the [growing odd-core estimate](macdonald-growing-odd-chain-core-bound-63.md) instead enlarge the controlled family while keeping the specialization explicit.
