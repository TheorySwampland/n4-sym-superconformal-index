# Scalar pole rank reduction

Date: 2026-10-18. The complete contribution of a scalar root of order \(d\) uses only polynomial grand coefficients of rank at most \(N-d\). Keeping that rank deficit while estimating its Laurent jets gives much better conditioning than a single \(e^{O(N\log N)}\) bound. In particular, the leading rank-\(N-d\) term has no jet cost. This note supplies the uniform algebraic estimate; the sharp charge-extracted bounds and nonzero amplitude needed to apply it to the index remain additional inputs.

## Exact rank cutoff

Use the \(U(N)\) convention and the polynomial grand coefficients \(Q_r\) from [scalar-cycle.md](scalar-cycle.md):

\[
b_n=\frac{n(n-1)}2,\qquad
\Xi(s,t)=\sum_{n\ge0}s^nt^{b_n}I_n(t),
\qquad
\frac{\Xi(s,t)}{\prod_{j\ge0}(1+st^j)}
=\sum_{r\ge0}s^rQ_r(t).
\]

All identities are coefficientwise in the transverse fugacities. The exact convolution is

\[
I_N(t)=\sum_{r=0}^N
\frac{t^{-A_{N,r}}Q_r(t)}{(t;t)_{N-r}},
\qquad
A_{N,r}=b_N-b_{N-r}.
\tag{1}
\]

Fix a transverse label \(\beta\) of degree \(H\). Its coefficient \(Q_{r,\beta}\) is a polynomial, with

\[
\deg Q_{r,\beta}\le (r+1)H-r
\tag{2}
\]

whenever it is nonzero; the vacuum is treated separately. The harmless upper bound \((r+1)(H+1)\) will suffice.

Let \(\zeta\) be a primitive \(d\)-th root, \(1\le d\le N\), and let \(\operatorname{PP}_\zeta\) mean the complete principal part at \(t=\zeta\). Since the denominator in the \(r\)-th term of (1) has a pole there only if \(N-r\ge d\),

\[
\boxed{
\operatorname{PP}_\zeta I_{N,\beta}
=\sum_{r=0}^{N-d}
\operatorname{PP}_\zeta
\frac{t^{-A_{N,r}}Q_{r,\beta}(t)}{(t;t)_{N-r}}.
}
\tag{3}
\]

This cutoff concerns every Laurent coefficient, not only the leading residue. The separate Laurent poles at \(t=0\) in individual terms of (1) are irrelevant to (3); they cancel in the full index.

## Scalar denominator near a root

Write

\[
\ell=N-r=kd+a,\qquad 0\le a<d,\qquad k\ge1,
\qquad u=1-t/\zeta,
\]

and define

\[
V_a(\zeta)=\prod_{j=1}^a(1-\zeta^j),
\qquad V_0=1.
\]

The product of the nontrivial \(d\)-th roots gives
\(\prod_{j=1}^{d-1}(1-\zeta^j)=d\). Therefore the pole-cleared scalar denominator has the exact value

\[
\left.\frac{u^k}{(t;t)_\ell}\right|_{t=\zeta}
=\frac{1}{d^{2k}k!\,V_a(\zeta)}.
\tag{4}
\]

The residual product satisfies the elementary bounds

\[
|V_a(\zeta)|^{-1}
\le \min\{d^a,2^d\}.
\tag{5}
\]

For the first bound, every nonzero factor has modulus at least \(2\sin(\pi/d)\ge 4/d\) when \(d\ge2\), and the weaker \(d^{-1}\) lower bound is sufficient. For the second, multiply the omitted factors, each at most two, and use the complete product \(d\). The case \(d=1,a=0\) is immediate.

There are absolute constants \(c,C>0\) such that, with

\[
\varepsilon=
\frac{c}{N\{H+N\log(N+1)+N+1\}},
\tag{6}
\]

the disk \(|u|\le\varepsilon\) contains no other scalar root and

\[
\sup_{|u|=\varepsilon}
\left|\frac{u^k}{(t;t)_\ell}\right|
\le \frac{C}{d^{2k}k!\,|V_a(\zeta)|}.
\tag{7}
\]

Here is the uniform variation estimate. For a resonant factor \(j\equiv0\pmod d\),
\((1-(1-u)^j)/(ju)=1+O(j|u|)\). For the other factors, the logarithmic variation is bounded by

\[
C|u|\sum_{\substack{1\le j\le\ell\\d\nmid j}}
\frac{j}{|1-\zeta^j|}
\le C|u|N(N+d)\log(d+1).
\tag{8}
\]

The last inequality groups complete \(d\)-blocks and uses
\(\sum_{j=1}^{d-1}|1-\zeta^j|^{-1}\le Cd\log(d+1)\); primitivity merely permutes this complete sum. Formula (6) bounds (8), the resonant variation, and the individual relative variations by fixed constants. Reducing \(c\) proves (7). It also ensures separation from the other roots of orders at most \(N\).

## Complete coefficient bound

Put

\[
\mathcal Q_{r,\beta}=\sum_j|[t^j]Q_{r,\beta}(t)|,
\qquad
M=\max\{\varepsilon^{-1},L+N+1\},
\tag{9}
\]

where \(L\ge0\) is the scalar coefficient to be extracted. On the circle in (6), equations (2) and \(A_{N,r}\le N^2/2\) give

\[
|t^{-A_{N,r}}Q_{r,\beta}(t)|
\le C\mathcal Q_{r,\beta}.
\tag{10}
\]

Expand the principal part of this rank term as
\(\sum_{j=1}^k A_j(1-t/\zeta)^{-j}\).
Cauchy's inequality applied after pole removal gives

\[
|A_j|
\le
\frac{C\mathcal Q_{r,\beta}}
{d^{2k}k!\,|V_a(\zeta)|}
\varepsilon^{-(k-j)}.
\tag{11}
\]

Since
\([t^L](1-t/\zeta)^{-j}=\zeta^{-L}\binom{L+j-1}{j-1}\),
the derivative and scalar-extraction powers add to \(k-1\), rather than \(2k\). Consequently

\[
\boxed{
\left|[t^L]\operatorname{PP}_\zeta
\frac{t^{-A_{N,r}}Q_{r,\beta}(t)}{(t;t)_\ell}\right|
\le
\frac{C\,M^{k-1}}
{d^{2k}(k-1)!\,|V_a(\zeta)|}
\mathcal Q_{r,\beta}.
}
\tag{12}
\]

For \(H,L=O(N^2)\), \(M=N^{O(1)}\), uniformly in \(r,d,\zeta\). Thus the jet cost is polynomial to the number \(k-1\) of additional resonant blocks. In particular it is not necessary to charge an \(e^{O(N\log N)}\) factor to the leading core.

For \(\ell=d\), the exact contribution is especially simple:

\[
\boxed{
[t^L]\operatorname{PP}_\zeta
\frac{t^{-A_{N,N-d}}Q_{N-d,\beta}(t)}{(t;t)_d}
=\frac{\zeta^{-L-A_{N,N-d}}}{d^2}
Q_{N-d,\beta}(\zeta).
}
\tag{13}
\]

The terms \(d<\ell<2d\) also have no derivative; they carry the additional factor \(V_{\ell-d}(\zeta)^{-1}\). Every derivative term has lost at least \(2d\) ranks.

All estimates remain valid after summing a finite set of transverse labels of degree at most \(H_{\max}\), using (6) with \(H_{\max}\), and a finite scalar window, at the cost of its cardinality. A polynomial-sized window has zero exponential cost at scale \(N^2\).

## Conditional rank comparison

The following statement makes the missing analytic input explicit. Suppose that, for the chosen extracted transverse sector, numbers \(B_N,\gamma>0\) satisfy

\[
\mathcal Q_{N-\ell,\beta}
\le B_N e^{-\gamma N(\ell-d)}
\qquad(d\le\ell\le N).
\tag{14}
\]

The same formulation can use a summed transverse norm. Assume \(H,L=O(N^2)\), so \(M\) is polynomial. Keep the factor \(d^a\) in (5), rather than replacing it everywhere by \(2^d\). Summing (12) over \(\ell=kd+a\ne d\) then gives

\[
\left|
[t^L]\operatorname{PP}_\zeta I_{N,\beta}
-\frac{\zeta^{-L-A_{N,N-d}}}{d^2}Q_{N-d,\beta}(\zeta)
\right|
\le
C B_N\left(d e^{-\gamma N}+M e^{-\gamma Nd}\right),
\tag{15}
\]

for all sufficiently large \(N\), uniformly in \(1\le d\le N\). Indeed the residual-\(a\) sum is geometric in \(d e^{-\gamma N}\), and the extra-block sum is bounded by the exponential series in \(M e^{-\gamma Nd}\). Dropping the useful factors \(d^{-2k}(k-1)!^{-1}\) only enlarges this bound.

For a fixed \(d\), if in addition

\[
|Q_{N-d,\beta}(\zeta)|\ge b_N,
\qquad B_N/b_N=N^{O(1)},
\tag{16}
\]

then the complete selected-root contribution is (13) with relative error \(e^{-\gamma N+O(\log N)}\). Equations (14) and (16), especially the actual signed lower bound in (16), are hypotheses here. Polynomial degree alone proves neither.

More generally, an envelope proportional to \(e^{r^2P}\) supplies the rank loss in (14) on any range \(d\le\nu N\), \(\nu<1\), because

\[
(N-d)^2-(N-\ell)^2
=(\ell-d)(2N-\ell-d)
\ge (1-\nu)N(\ell-d).
\tag{17}
\]

The common transverse extraction factor must be retained on both sides of that comparison. This is the point where the sharp inward estimates and polynomial extrapolation being developed separately can enter. Equation (17) does not establish their hypotheses.

## Residual scope

Equations (3) and (12) give an explicit reduction of high-order-root principal parts to lower-rank \(Q_r\). They complement the low-order-root transfer certificate in [scalar-pole-transfer.md](scalar-pole-transfer.md). Unlike a generic full-order recurrence estimate, the bound retains the relation between jet order and lost rank.

The \(SU(N)\) index is obtained by multiplying by the inverse abelian factor. Coefficientwise that factor is analytic at the scalar unit roots, so it introduces no new root and cannot invalidate the rank cutoff before the finite transverse convolution is performed. Its own Taylor and transverse norms must be included when using (12) for a summed \(SU(N)\) sector; no uniform relative estimate for them is silently omitted here.

Finally, the unit-root principal parts are only the proper rational component. The polynomial quotient of \(I_{N,\beta}\) is absent from (3), and remains a separate term in the actual coefficient. The selected-root estimate also does not exclude cancellation with other roots. The explicit zero-block construction in [scalar-pole-observation.md](scalar-pole-observation.md) shows why those further comparisons cannot be inferred from pole existence alone.
