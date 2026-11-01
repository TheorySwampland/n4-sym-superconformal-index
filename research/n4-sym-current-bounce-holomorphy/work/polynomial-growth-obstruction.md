# Polynomial growth obstructs a singular classical limit

A common holomorphic continuation, local polynomial growth in the inverse small parameter, and a complete local asymptotic expansion on the physical strip cannot coexist with a singular leading coefficient on that common domain. The proof uses finite Richardson extrapolation and quantitative propagation of smallness. No analyticity in the coupling parameter is required.

Applied conditionally to the current, this means that an affirmative common-neighborhood answer together with an exact all-orders strong-coupling strip expansion would force superpolynomial growth on some compact subset of the continuation domain. The problem supplies neither an all-orders remainder theorem nor a polynomial growth bound, so this result does not decide its proposition.

## Statement

Let \(\Omega\subset\mathbb C\) be a connected domain and \(S\subset\Omega\) a nonempty open subdomain. Let

\[
F_h\in\operatorname{Hol}(\Omega),
\qquad 0<h<h_*.
\]

Assume local polynomial growth:

\[
\forall L\Subset\Omega\quad
\exists C_L<\infty,\ M_L\geq0,\ h_L>0:
\quad
\|F_h\|_L\leq C_Lh^{-M_L}
\quad(0<h<h_L).
\tag{1}
\]

Assume a full Poincaré expansion on \(S\), locally uniformly:

\[
F_h|_S\sim\sum_{k=0}^\infty h^kf_k,
\qquad f_k\in\operatorname{Hol}(S).
\tag{2}
\]

Precisely, for every compact \(B\Subset S\) and every integer \(q\geq1\),

\[
\left\|F_h-\sum_{k=0}^{q-1}h^kf_k\right\|_B
\leq C_{B,q}h^q
\tag{3}
\]

for sufficiently small \(h\), with the constant and threshold allowed to depend on \(B,q\).

Then \(f_0\) has a unique holomorphic extension to \(\Omega\). In fact every \(f_k\) extends, and the complete expansion (2) holds locally uniformly on \(\Omega\) with those extensions.

The exponents \(M_L\) in (1) may vary with the compact set and can be arbitrarily large. No bound uniform in expansion order is imposed on the constants in (3).

## Propagation estimate

Choose a bounded connected domain \(D\Subset\Omega\) with smooth boundary and a closed disk \(B\Subset S\cap D\). Let \(\omega\) be harmonic on \(D\setminus B\), with boundary values one on \(\partial B\) and zero on \(\partial D\), extended as one on \(B\). For each \(K\Subset D\),

\[
\theta_K:=\min_K\omega>0.
\]

If \(g\) is holomorphic near \(\overline D\), and

\[
\|g\|_B\leq m\leq M,\qquad
\|g\|_{\overline D}\leq M,
\]

the subharmonic maximum principle applied to \(\log|g|\) gives

\[
|g(z)|\leq m^{\omega(z)}M^{1-\omega(z)},
\qquad
\|g\|_K\leq m^{\theta_K}M^{1-\theta_K}.
\tag{4}
\]

Zeros of \(g\) cause no difficulty; if \(m=0\), the identity theorem gives \(g=0\). The exponent \(\theta_K\) depends only on the fixed geometry \(B,D,K\), not on \(h\), the extrapolation order, or the particular function.

Consequently, the two estimates

\[
\|g_h\|_B=O(h^q),\qquad
\|g_h\|_{\overline D}=O(h^{-M})
\]

imply

\[
\|g_h\|_K
=O\!\left(h^{q\theta_K-M(1-\theta_K)}\right).
\tag{5}
\]

Constants may depend on \(q\), but the exponent uses the same \(M\).

## Richardson filter

Fix \(q\). Choose constants \(c_1,\ldots,c_q\) satisfying

\[
\sum_{j=1}^qc_j=1,\qquad
\sum_{j=1}^qc_jj^{-k}=0
\quad(1\leq k<q).
\tag{6}
\]

The Vandermonde system is nonsingular. One explicit choice is

\[
c_j=\frac{(-1)^{q-j}j^{q-1}}{(j-1)!(q-j)!}.
\]

Define the holomorphic family

\[
P_q(h,z)=\sum_{j=1}^qc_jF_{h/j}(z).
\tag{7}
\]

The strip expansion gives

\[
P_q(h)|_S=f_0+O(h^q)
\tag{8}
\]

locally uniformly. On the fixed outer compact \(\overline D\), equation (1) gives

\[
\|P_q(h)\|_{\overline D}
\leq C_{\overline D}h^{-M_{\overline D}}
\sum_{j=1}^q|c_j|j^{M_{\overline D}}.
\tag{9}
\]

Thus changing \(q\) changes a constant but does not change the polynomial growth exponent \(M_{\overline D}\). This is the point that allows arbitrary extrapolation order to overcome any fixed polynomial growth bound.

Set

\[
Q_q(h)=P_q(h)-P_q(h/2).
\]

Equations (8)–(9) imply

\[
\|Q_q(h)\|_B=O(h^q),
\qquad
\|Q_q(h)\|_{\overline D}
=O(h^{-M_{\overline D}}).
\]

By (5),

\[
\|Q_q(h)\|_K
=O(h^\delta),
\qquad
\delta=q\theta_K-M_{\overline D}(1-\theta_K).
\tag{10}
\]

Since \(\theta_K>0\), a sufficiently large fixed \(q\) makes \(\delta>0\).

## Holomorphic limit

Choose a connected domain \(D'\Subset D\) containing \(B\), and apply (10) with \(K=\overline{D'}\). For sufficiently small fixed \(h_0\), put \(h_n=2^{-n}h_0\). Then

\[
\sum_{n=0}^\infty
\|P_q(h_n)-P_q(h_{n+1})\|_{\overline{D'}}
\leq C h_0^\delta\sum_{n=0}^\infty2^{-n\delta}
<\infty.
\tag{11}
\]

The dyadic sequence therefore converges uniformly on \(\overline{D'}\) to a function holomorphic on \(D'\). By (8), its restriction to \(B\) is \(f_0\).

Take a nested connected exhaustion of \(\Omega\) by such relatively compact domains, all containing \(B\). For each member choose its own outer domain and sufficiently large extrapolation order. The resulting limits agree on the smaller domains by the identity theorem, since they agree with \(f_0\) on \(B\). They therefore define a holomorphic extension \(\widetilde f_0\) throughout \(\Omega\).

This construction uses only the family values at positive real \(h\). Continuity or analyticity with respect to \(h\) is unnecessary.

## Extension of the complete expansion

Once \(\widetilde f_0,\ldots,\widetilde f_{k-1}\) are known, apply the same leading-coefficient argument to

\[
h^{-k}\left(F_h-\sum_{j=0}^{k-1}h^j\widetilde f_j\right).
\tag{12}
\]

It is holomorphic on \(\Omega\), still has local polynomial growth, and has leading strip coefficient \(f_k\). Induction extends every coefficient.

To propagate the remainder, fix \(K\Subset D\Subset\Omega\) and a target order \(q\). For an arbitrarily long partial sum, put

\[
\mathcal R_N(h)
=F_h-\sum_{k=0}^{N-1}h^k\widetilde f_k.
\]

Its outer-domain bound still has exponent \(M_{\overline D}\), independent of \(N\), because the subtracted finite sum is bounded as \(h\to0\). Its seed-disk bound is \(O(h^N)\). Choose \(N\geq q\) large enough that

\[
N\theta_K-M_{\overline D}(1-\theta_K)\geq q.
\]

Equation (5) gives \(\|\mathcal R_N(h)\|_K=O(h^q)\). Adding back the finitely many terms of orders \(q,\ldots,N-1\) proves

\[
\left\|F_h-\sum_{k=0}^{q-1}h^k\widetilde f_k\right\|_K
=O(h^q).
\tag{13}
\]

Thus the original, unfiltered family has the full expansion on \(\Omega\), not merely a convergent extrapolated subsequence.

## Finite order criterion

A finite amount of asymptotic information can suffice if a growth exponent and propagation geometry are already controlled. Suppose

\[
F_h|_B=f_0+O(h^p),
\qquad
\|F_h\|_{\overline D}=O(h^{-M}).
\]

Then \(F_h-F_{h/2}\) is \(O(h^p)\) on \(B\). Applying the same dyadic argument directly gives an extension to \(D'\Subset D\) whenever

\[
p\theta_{\overline{D'}}>M(1-\theta_{\overline{D'}}).
\tag{14}
\]

Without a bound on \(M\), no fixed finite value of \(p\) can guarantee this inequality. Richardson extrapolation is what allows the all-orders hypothesis to overcome arbitrary finite \(M\).

## Fractional power and logarithm

The leading-coefficient conclusion also holds for a complete controlled expansion

\[
F_h|_S\sim f_0+
\sum_{\alpha>0}\sum_{m=0}^{m_\alpha}
h^\alpha(\log h)^m f_{\alpha,m},
\tag{15}
\]

provided the real positive exponents form a locally finite set tending to infinity, each logarithmic degree is finite, and truncations give remainders to arbitrarily high positive algebraic orders. A remainder \(O(h^Q|\log h|^r)\) is sufficient when a slightly larger cutoff is used to reach a desired lower power.

Fix \(0<b<1\), and let \(T_bF(h)=F(bh)\). Then

\[
(T_b-b^\alpha)^{m+1}
\left[h^\alpha(\log h)^m\right]=0.
\]

For a finite cutoff \(Q\), the filter

\[
\mathcal P_Q=
\prod_{0<\alpha<Q}
\left(\frac{T_b-b^\alpha}{1-b^\alpha}\right)^{m_\alpha+1}
\tag{16}
\]

preserves the constant coefficient and removes every displayed term below the cutoff. It is a finite linear combination of dilated families \(F_{b^\ell h}\). As in (9), it preserves each compact's polynomial growth exponent exactly. After allowing slack to absorb the remainder's logarithm, the proof above applies unchanged to \(f_0\).

The stated version assumes a finite leading strip limit \(f_0\). Inverse-logarithmic asymptotic scales or an accumulation of positive exponents at zero are not covered.

## Sharpness of the scale requirement

\[
a(z)=i(z-z_b)=1+i(z-\tfrac12),\qquad
F_h(z)=\frac{1-h^{A a(z)}}{a(z)},
\qquad A>2p>0.
\tag{17}
\]

This is an analytic example, not a SYM correlator. The removable value at \(z_b\) is \(-A\log h\), so \(F_h\) is entire. The representation \(F_h(z)=\int_0^{-A\log h}e^{-s a(z)}ds\) gives local polynomial bounds in \(h^{-1}\). On the physical strip, \(\operatorname{Re}a>1/2\), hence \(F_h=1/a+O_K(h^p)\), although \(1/a\) has a pole at \(z_b\). Since the error is smaller than every inverse power of \(|\log h|\), the same example has a complete inverse-logarithmic expansion with all correction coefficients zero. Thus arbitrary finite algebraic accuracy, or all-orders accuracy on that weaker logarithmic scale, cannot replace (3) or (15).

## Consequence for the current proposition

For the planar string expansion, a natural parameter is

\[
h=\lambda^{-1/2};
\]

the first known higher-derivative correction is of order \(h^3=\lambda^{-3/2}\). Higher terms need not be integer powers of \(\lambda^{-3/2}\). Either a full integer-power expansion in \(h\), or a controlled expansion of the form (15), would be an additional dynamical hypothesis. The problem's physical-strip existence assumptions and the inspected finite-order calculations do not establish either one.

Suppose nevertheless that:

* The proposition supplies \(F_h\in\operatorname{Hol}(\Omega_\epsilon)\) for every sufficiently small positive \(h\), with one common \(\epsilon>0\).
* Their restrictions to \(S\) possess the all-orders expansion required above.
* The leading coefficient is the exact classical benchmark \(C_\infty\).

The benchmark has a nonremovable third-order pole at \(z_b=1/2+i\), reached on the continuation prescribed by \(\Omega_\epsilon\); see [the classical derivation](classical-benchmark.md). Therefore the family cannot also obey local polynomial bounds (1).

The precise consequence is that some compact \(K\Subset\Omega_\epsilon\) satisfies

\[
\boxed{
\limsup_{h\downarrow0}
h^M\|F_h\|_K=\infty
\qquad\text{for every }M\geq0.}
\tag{18}
\]

The compact \(K\) is independent of \(M\). Equivalently, a diagonal sequence can be chosen on which its supremum grows faster than every fixed inverse power. This does not assert such growth at a fixed point, for every small \(h\), or on every compact set. In particular, a polynomial or logarithmic value at the old bounce point alone is compatible with (18). The growth can occur elsewhere on the common continuation domain, including the connecting corridor.

The common-domain proposition explicitly imposes no coupling-uniform amplitude bound. The theorem therefore gives a conditional growth requirement for an affirmative answer, not a refutation. Establishing an actual polynomial off-strip bound together with adequate strip asymptotics would instead provide a route to a negative answer.

An exact example of how coupling-dependent entire continuation can coexist with a singular classical limit is analyzed in [the cigar coupling-growth calibration](cigar-coupling-growth.md). It is a calibration of this analytic distinction, not evidence that the SYM current obeys the same dynamics.
